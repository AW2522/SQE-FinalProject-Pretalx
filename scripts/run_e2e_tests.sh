#!/usr/bin/env bash
# scripts/run_e2e_tests.sh
# Run Playwright E2E tests for UC-M2a and UC-M2b against a live pretalx server.
#
# Usage (from WSL):
#   bash scripts/run_e2e_tests.sh [--headed]
#
# Requirements:
#   - sqe-redis Docker container running (docker start sqe-redis)
#   - .venv with playwright installed (uv pip install playwright + playwright install chromium)
#   - Seeded pretalx DB (bash scripts/reset.sh)
#
# Environment variables (all optional — defaults shown):
#   BASE_URL          http://localhost:8000
#   HEADLESS          1  (set to 0 for headed mode / debugging)
#   REPORT_DIR        reports/e2e

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
VENV="$REPO_ROOT/.venv"
PYTHON="$VENV/bin/python"
MANAGE="$REPO_ROOT/src/manage.py"
SETTINGS="pretalx.settings"
REPORT_DIR="${REPORT_DIR:-$REPO_ROOT/reports/e2e}"
BASE_URL="${BASE_URL:-http://localhost:8000}"
HEADLESS="${HEADLESS:-1}"
EVENT_SLUG="${EVENT_SLUG:-sqe-conf}"

# Allow --headed flag
for arg in "$@"; do
  [[ "$arg" == "--headed" ]] && HEADLESS=0
done

export BASE_URL HEADLESS EVENT_SLUG

cd "$REPO_ROOT"

# ---------------------------------------------------------------------------
# 1. Install Playwright if not already installed
# ---------------------------------------------------------------------------
if ! "$PYTHON" -c "import playwright" 2>/dev/null; then
  echo "==> Installing playwright into .venv ..."
  "$VENV/bin/pip" install playwright
fi

if ! "$VENV/bin/playwright" show-trace --help >/dev/null 2>&1 && \
   ! test -f "$VENV/lib/python"*/site-packages/playwright/driver/node; then
  echo "==> Installing Chromium browser ..."
  "$VENV/bin/playwright" install chromium --with-deps || true
fi

# ---------------------------------------------------------------------------
# 2. Provision organiser API token via Django shell
# ---------------------------------------------------------------------------
echo "==> Provisioning organiser API token ..."
export DJANGO_SETTINGS_MODULE="$SETTINGS"
export PYTHONPATH="$REPO_ROOT/src"

API_TOKEN=$("$PYTHON" "$MANAGE" shell --unsafe-disable-scopes <<'PYEOF'
from django.contrib.auth import get_user_model
from pretalx.api.models import TeamAPIToken
User = get_user_model()
try:
    user = User.objects.get(email="organiser@sqe.test")
    tok, created = TeamAPIToken.objects.get_or_create(
        team=user.teams.first(),
        defaults={"description": "e2e-test-token"},
    )
    print(tok.token, end="")
except Exception as exc:
    # Fallback: list existing token if get_or_create fails
    tokens = TeamAPIToken.objects.filter(team__members__email="organiser@sqe.test")
    if tokens.exists():
        print(tokens.first().token, end="")
    else:
        raise exc
PYEOF
)

if [[ -z "$API_TOKEN" ]]; then
  echo "ERROR: Could not provision API token. Ensure the server is seeded and organiser@sqe.test exists."
  exit 1
fi

export API_TOKEN
echo "==> API_TOKEN provisioned (first 8 chars): ${API_TOKEN:0:8}..."

# ---------------------------------------------------------------------------
# 3. Start pretalx dev server in background
# ---------------------------------------------------------------------------
echo "==> Starting pretalx dev server on port 8000 ..."
"$PYTHON" "$MANAGE" runserver 8000 --noreload \
  --settings="$SETTINGS" \
  PYTHONPATH="$REPO_ROOT/src" \
  2>"$REPO_ROOT/reports/e2e/server.log" &
SERVER_PID=$!
echo "    Server PID: $SERVER_PID"

# Wait for server to be ready
echo "==> Waiting for server to accept connections ..."
for i in $(seq 1 30); do
  if curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/orga/login/" | grep -qE "^(200|302)"; then
    echo "    Server ready after ${i}s."
    break
  fi
  sleep 1
done

# ---------------------------------------------------------------------------
# 4. Run E2E tests
# ---------------------------------------------------------------------------
mkdir -p "$REPORT_DIR"

echo "==> Running E2E tests ..."
set +e
"$PYTHON" -m pytest \
  tests/team/e2e/ \
  -v \
  --tb=short \
  --junitxml="$REPORT_DIR/junit.xml" \
  --html="$REPORT_DIR/report.html" \
  --self-contained-html \
  2>&1 | tee "$REPORT_DIR/pytest.log"
EXIT_CODE=$?
set -e

# ---------------------------------------------------------------------------
# 5. Stop the server
# ---------------------------------------------------------------------------
echo "==> Stopping pretalx server (PID $SERVER_PID) ..."
kill "$SERVER_PID" 2>/dev/null || true
wait "$SERVER_PID" 2>/dev/null || true

echo ""
echo "======================================================================"
echo "E2E test run complete. Exit code: $EXIT_CODE"
echo "Report: $REPORT_DIR/report.html"
echo "JUnit:  $REPORT_DIR/junit.xml"
echo "======================================================================"

exit $EXIT_CODE
