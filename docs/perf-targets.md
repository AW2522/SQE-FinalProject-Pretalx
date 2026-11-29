# Performance Test Targets

## System under test
- Application: Pretalx
- Event: sqe-conf
- Operation: authenticated organiser submission list
- Method: GET
- Route: /orga/event/sqe-conf/submissions/
- Test type: read-only HTTP load test using k6

## Acceptance thresholds
| Workload | Virtual users | p95 response time | Unexpected failure rate |
|---|---:|---:|---:|
| Low load | 1 | <= 1,000 ms | <= 1% |
| Concurrent load | 5 | <= 2,000 ms | <= 1% |

These are project targets, not measured results.

## Execution protocol
Run the script four times: 1 VU twice and 5 VUs twice. Each run uses a 10-second ramp-up and at least 60 seconds of steady load. Use the same application build, database snapshot, machine and network for all runs.

The script requires an authenticated Pretalx session cookie supplied through the SESSION_COOKIE environment variable. Do not commit credentials or session cookies.

Example (Bash):
```bash
export BASE_URL=http://127.0.0.1:8000
export SESSION_COOKIE='your-session-cookie-value'
mkdir -p reports/perf
k6 run -e VUS=1 -e DURATION=60s --summary-export=reports/perf/1vu-run1.json tests/team/perf/submissions-list.js
k6 run -e VUS=1 -e DURATION=60s --summary-export=reports/perf/1vu-run2.json tests/team/perf/submissions-list.js
k6 run -e VUS=5 -e DURATION=60s --summary-export=reports/perf/5vu-run1.json tests/team/perf/submissions-list.js
k6 run -e VUS=5 -e DURATION=60s --summary-export=reports/perf/5vu-run2.json tests/team/perf/submissions-list.js
```

Record host, CPU, memory, Python version, database type, commit SHA, timestamp and whether the application was otherwise idle.

## Safety
The test only issues GET requests. It does not invoke scripts/reset.sh and does not delete application data or flush Redis. Use a disposable test database and isolated Redis instance for repeatable runs. Never run destructive reset commands against a developer's working database without explicit approval.

## Reporting
Record each run separately in docs/perf-results.md. Include p95, request rate, failure rate and the threshold decision. Do not report a pass until the raw output supports it. No measured performance result is asserted by this target document.
