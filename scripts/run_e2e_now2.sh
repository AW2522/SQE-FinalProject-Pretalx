#!/usr/bin/env bash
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

echo "==> Provisioning token..."
cat > /tmp/prov_tok2.py << 'PYEOF'
from pretalx.person.models import User, UserApiToken
perms = {
    'submissions': ['list','retrieve','create','update','destroy','actions'],
    'reviews': ['list','retrieve','create','update','destroy','actions'],
    'submission-types': ['list','retrieve'],
}
for role, email in [('ORGA','organiser@sqe.test')]:
    u = User.objects.get(email=email)
    tok, _ = UserApiToken.objects.get_or_create(
        user=u, name='sqe-e2e-'+role.lower(),
        defaults={'all_events':True,'endpoints':perms}
    )
    print(role+'='+tok.token)
PYEOF

TOKENS_OUT=$($MANAGE shell --unsafe-disable-scopes < /tmp/prov_tok2.py 2>&1)
export API_TOKEN=$(echo "$TOKENS_OUT" | grep '^ORGA=' | cut -d= -f2)
export PRETALX_ORGA_TOKEN="$API_TOKEN"

if [[ -z "$API_TOKEN" ]]; then
  echo "ERROR: Token provisioning failed:"
  echo "$TOKENS_OUT"
  exit 1
fi
echo "    Token: ${API_TOKEN:0:8}..."

echo "==> Starting server..."
$MANAGE runserver 127.0.0.1:8000 --noreload > reports/e2e/server.log 2>&1 &
SERVER_PID=$!

for i in $(seq 1 25); do
  CODE=$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/orga/login/" 2>/dev/null || echo 000)
  echo "$CODE" | grep -qE "^(200|302)" && { echo "    Server up (${i}s)"; break; }
  sleep 1
done

echo "==> Running pytest..."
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
grep -E "passed|failed|error" reports/e2e/pytest.log | tail -5
exit $EXIT
