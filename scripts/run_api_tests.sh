#!/usr/bin/env bash
# Reproducible one-command runner for Member 2 API & integration test suite.
# Resets DB + Redis, provisions seeded API tokens, starts pretalx, runs pytest,
# saves HTML + JUnit XML reports in reports/api/, and stops the server.
set -euo pipefail

source "$(dirname "$0")/_env.sh"
cd "$ROOT"
require_redis

if [[ "${1:-}" != "--no-reset" ]]; then
    "$ROOT/scripts/reset.sh"
fi

# Ensure pytest-html is available in .venv (best-effort)
uv pip install --quiet --python "$ROOT/.venv/bin/python" pytest-html 2>/dev/null || true

# Provision API tokens for seeded accounts
TOKENS_OUT="$($MANAGE shell --unsafe-disable-scopes -c "
from pretalx.person.models import User, UserApiToken
perms = {
    'submissions': ['list', 'retrieve', 'create', 'update', 'destroy', 'actions'],
    'reviews': ['list', 'retrieve', 'create', 'update', 'destroy', 'actions'],
    'submission-types': ['list', 'retrieve'],
}
for role, email in [('ORGA', 'organiser@sqe.test'), ('REVIEWER', 'reviewer@sqe.test'), ('SPEAKER', 'speaker@sqe.test')]:
    u = User.objects.get(email=email)
    tok, _ = UserApiToken.objects.get_or_create(
        user=u, name=f'sqe-{role.lower()}',
        defaults={'all_events': True, 'endpoints': perms}
    )
    print(f'{role}={tok.token}')
")"

export PRETALX_ORGA_TOKEN=$(echo "$TOKENS_OUT" | grep '^ORGA=' | cut -d= -f2)
export PRETALX_REVIEWER_TOKEN=$(echo "$TOKENS_OUT" | grep '^REVIEWER=' | cut -d= -f2)
export PRETALX_SPEAKER_TOKEN=$(echo "$TOKENS_OUT" | grep '^SPEAKER=' | cut -d= -f2)
export PRETALX_BASE_URL="http://127.0.0.1:8000"
export PRETALX_EVENT="sqe-conf"

mkdir -p "$ROOT/reports/api"

# Start pretalx server in background and clean up on exit
$MANAGE runserver 127.0.0.1:8000 --noreload > "$ROOT/reports/api/server.log" 2>&1 &
SERVER_PID=$!
trap 'kill $SERVER_PID 2>/dev/null || true' EXIT

# Wait for server readiness
for i in $(seq 1 30); do
    if $PY -c "import requests; r=requests.get('$PRETALX_BASE_URL/api/', timeout=2); exit(0 if r.status_code < 500 else 1)" 2>/dev/null; then
        break
    fi
    sleep 1
done

# Run Member 2 API test suite
$PY -m pytest -c "$ROOT/tests/team/api/pytest.ini" "$ROOT/tests/team/api" \
    --html="$ROOT/reports/api/report.html" --self-contained-html \
    --junitxml="$ROOT/reports/api/junit.xml"
