#!/usr/bin/env bash
# Verify that Pretalx can recover after its development server process exits.
set -euo pipefail

BASE_URL="${BASE_URL:-http://127.0.0.1:8000}"
PID_FILE="${PRETALX_SERVER_PID_FILE:-${RUNNER_TEMP:-/tmp}/pretalx-server.pid}"
LOG_FILE="${PRETALX_RECOVERY_LOG:-${RUNNER_TEMP:-/tmp}/pretalx-recovery.log}"

if [[ ! -s "$PID_FILE" ]]; then
  echo "Missing server PID file: $PID_FILE" >&2
  exit 1
fi

server_pid="$(cat "$PID_FILE")"
kill "$server_pid"
for attempt in $(seq 1 30); do
  if ! kill -0 "$server_pid" 2>/dev/null; then break; fi
  sleep 1
done

bash scripts/start.sh > "$LOG_FILE" 2>&1 &
new_pid=$!
echo "$new_pid" > "$PID_FILE"

for attempt in $(seq 1 60); do
  if curl --fail --silent "$BASE_URL/sqe-conf/" >/dev/null; then
    echo "RECOVERY_PASS: Pretalx returned HTTP 200 after server restart."
    exit 0
  fi
  sleep 2
done

cat "$LOG_FILE"
echo "RECOVERY_FAIL: Pretalx did not recover within 120 seconds." >&2
exit 1
