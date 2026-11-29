#!/usr/bin/env bash
set -e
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

pkill -9 -f "manage.py runserver" 2>/dev/null || true
sleep 2

echo "==> Provisioning organiser token..."
cat > /tmp/prov_final.py << 'PYEOF'
from pretalx.person.models import User, UserApiToken
perms = {
    'submissions': ['list','retrieve','create','update','destroy','actions'],
    'reviews': ['list','retrieve','create','update','destroy','actions'],
    'submission-types': ['list','retrieve'],
}
u = User.objects.get(email='organiser@sqe.test')
tok, _ = UserApiToken.objects.get_or_create(
    user=u, name='sqe-e2e-orga',
    defaults={'all_events': True, 'endpoints': perms}
)
print('ORGA=' + tok.token)
PYEOF

TOKENS=$($MANAGE shell --unsafe-disable-scopes < /tmp/prov_final.py 2>&1)
export API_TOKEN=$(echo "$TOKENS" | grep '^ORGA=' | cut -d= -f2)
export PRETALX_ORGA_TOKEN="$API_TOKEN"
if [ -z "$API_TOKEN" ]; then
  echo "Token failed: $TOKENS"; exit 1
fi
echo "    Token: ${API_TOKEN:0:8}..."

echo "==> Pre-seeding speaker-linked submissions (before server starts)..."
rm -f /tmp/e2e_speaker_fixtures.json
$MANAGE shell --unsafe-disable-scopes < "${ROOT}/scripts/preseed_e2e.py" 2>&1
if [ ! -f /tmp/e2e_speaker_fixtures.json ]; then
  echo "ERROR: preseed_e2e.py did not create /tmp/e2e_speaker_fixtures.json"; exit 1
fi
echo "    Speaker fixtures ready."

echo "==> Starting server..."
set +e
export PYTHONUNBUFFERED=1
$MANAGE runserver 127.0.0.1:8000 --noreload > reports/e2e/server.log 2>&1 &
SERVER_PID=$!
for i in $(seq 1 120); do
  curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/orga/login/" 2>/dev/null | grep -qE "^(200|302)" && { echo "    Server up (${i}s)"; break; }
  sleep 1
done

echo "==> Running 10 E2E tests (UC-M2a + UC-M2b only)..."
$PY -m pytest tests/team/e2e/test_uc_m2a.py tests/team/e2e/test_uc_m2b.py -v --tb=short \
  --junitxml=reports/e2e/junit.xml \
  --html=reports/e2e/report.html --self-contained-html \
  2>&1 | tee reports/e2e/pytest.log
PEXIT=$?
set -e

kill "$SERVER_PID" 2>/dev/null || true
echo "====== Done — pytest exit $PEXIT ======"
tail -3 reports/e2e/pytest.log
exit $PEXIT
