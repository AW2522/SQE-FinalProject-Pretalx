# Performance Test Targets

## 1. Operation Under Test

**Operation:** Authenticated organiser submission-list page  
**HTTP method:** GET  
**Endpoint:** `/orga/event/sqe-conf/submissions/`  
**System:** Pretalx  
**Test type:** Read-only performance test

The test measures the response time and reliability of loading the organiser's submission list.

## 2. Workload Targets

| Workload | Virtual Users | Maximum p95 Response Time | Maximum Unexpected Failure Rate |
|---|---:|---:|---:|
| Low load | 1 | 1,000 ms | 1% |
| Concurrent load | 5 | 2,000 ms | 1% |

## 3. Rationale

- At one virtual user, the submission list should load within one second at the 95th percentile.
- At five concurrent virtual users, the p95 limit is two seconds to allow for additional server and database load.
- Unexpected failures must remain at or below 1% in both workloads.
- These are project acceptance targets, not claims about measured system performance.

## 4. Test Execution Plan

Each workload will be executed twice:

1. One virtual user — Run 1.
2. One virtual user — Run 2.
3. Five virtual users — Run 1.
4. Five virtual users — Run 2.

Each run must include a ramp-up period and at least 60 seconds of steady-state measurement.

The same application build, machine and starting test data must be used for all four runs. The project reset procedure must be executed before each run, as required by the task brief.

## 5. Evaluation Criteria

A run passes when both conditions are met:

- p95 response time does not exceed the applicable workload limit.
- Unexpected failure rate does not exceed 1%.

All four runs must be reported separately, including p95 response time, requests per second, unexpected failure percentage and environment details.

No performance result is claimed in this document. Results will be added to `docs/perf-results.md` after actual execution.
