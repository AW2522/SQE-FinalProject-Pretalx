#!/usr/bin/env bash
# Self-contained E2E runner — no subshell sourcing issues
export PATH=/home/abdulwadood/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

ROOT=/mnt/c/Users/USER/.gemini/antigravity/scratch/SQE-FinalProject-Pretalx
export PRETALX_DATA_DIR="${ROOT}/.data"
export PRETALX_CONFIG_FILE="${ROOT}/scripts/pretalx.sqe.cfg"
PY="uv run --no-sync --project ${ROOT} python"
MANAGE="${PY} ${ROOT}/src/manage.py"
export BASE_URL=http://127.0.0.1:8000
export EVENT_SLUG=sqe-conf
export HEADLESS=1

cd "$ROOT"
mkdir -p reports/e2e

pkill -f "manage.py runserver" 2>/dev/null || true
sleep 1

echo "==> Checking Redis..."
$PY -c "import redis; redis.Redis.from_url('redis://127.0.0.1:6379/1').ping(); print('Redis OK')"

echo "==> Resetting data dir..."
rm -rf "$PRETALX_DATA_DIR"
mkdir -p "$PRETALX_DATA_DIR"

echo "==> Flushing Redis..."
$PY -c "import redis; redis.Redis.from_url('redis://127.0.0.1:6379/1').flushdb(); print('Redis flushed')"

echo "==> Running migrations..."
$MANAGE migrate --noinput

echo "==> Seeding data..."
$MANAGE shell --unsafe-disable-scopes < "$ROOT/scripts/seed_data.py"

echo "==> Provisioning organiser API token..."
cat > /tmp/prov_e2e_token.py <<'PYEOF'
from pretalx.person.models import User, UserApiToken
perms = {
    'submissions': ['list', 'retrieve', 'create', 'update', 'destroy', 'actions'],
    'reviews': ['list', 'retrieve', 'create', 'update', 'destroy', 'actions'],
    'submission-types': ['list', 'retrieve'],
}
for role, email in [('ORGA', 'organiser@sqe.test'), ('REVIEWER', 'reviewer@sqe.test'), ('SPEAKER', 'speaker@sqe.test')]:
    u = User.objects.get(email=email)
    tok, _ = UserApiToken.objects.get_or_create(
        user=u, name='sqe-e2e-' + role.lower(),
        defaults={'all_events': True, 'endpoints': perms}
    )
    print(role + '=' + tok.token)
PYEOF

TOKENS_OUT=$($MANAGE shell --unsafe-disable-scopes < /tmp/prov_e2e_token.py 2>&1)
export API_TOKEN=$(echo "$TOKENS_OUT" | grep '^ORGA=' | cut -d= -f2)
export PRETALX_ORGA_TOKEN="$API_TOKEN"

if [[ -z "$API_TOKEN" || "$API_TOKEN" == *"error"* ]]; then
  echo "ERROR: Token provision failed:"; echo "$TOKENS_OUT"; exit 1
fi
echo "    Token: ${API_TOKEN:0:8}..."

echo "==> Starting pretalx server..."
$MANAGE runserver 127.0.0.1:8000 --noreload >reports/e2e/server.log 2>&1 &
SERVER_PID=$!

for i in $(seq 1 25); do
  CODE=$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/orga/login/" 2>/dev/null || echo 000)
  echo "$CODE" | grep -qE "^(200|302)" && { echo "    Server up (${i}s)"; break; }
  sleep 1
done

echo "==> Running 10 E2E tests..."
set +e
$PY -m pytest tests/team/e2e/ -v --tb=short \
  --junitxml=reports/e2e/junit.xml \
  --html=reports/e2e/report.html --self-contained-html \
  2>&1 | tee reports/e2e/pytest.log
EXIT=$?
set -e

kill "$SERVER_PID" 2>/dev/null || true
wait "$SERVER_PID" 2>/dev/null || true

echo ""
echo "====== E2E Done — exit $EXIT ======"
grep -E "passed|failed|error" reports/e2e/pytest.log | tail -3
exit $EXIT
