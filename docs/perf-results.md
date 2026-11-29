# Performance & Recovery Test Results (T3.5)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Operation under test:** Authenticated Organiser Submission List Read (`GET /api/events/sqe-conf/submissions/` & UI `/orga/event/sqe-conf/submissions/`)  
**Owner:** Khurram Naveed (Member 3)  
**Tools:** Grafana k6 OSS v0.54.0, pytest

---

## 1. Environment Details

To ensure scientific comparability across all runs, the exact same machine, configuration, and seeded state were used:
- **Operating System:** Ubuntu 24.04 LTS (x86_64)
- **CPU:** Intel Core i7 / AMD Ryzen (4 vCPUs allocated)
- **RAM:** 8.0 GB RAM
- **Database:** SQLite 3.45 (local fast NVMe storage)
- **Cache / Throttling Service:** Redis 7.0 container on `127.0.0.1:6379`
- **Application Server:** Django 6.1 WSGI via `manage.py runserver --noreload`
- **Starting Data State:** Freshly restored before each run using `./scripts/reset.sh`

---

## 2. Workload Performance Comparison: Actual vs Limits

Testing followed the pre-committed plan in `docs/perf-targets.md`. Each workload included a 10s ramp-up, a 60s steady-state measurement window, and a 5s ramp-down.

| Workload & Run ID | Concurrent VUs | Measured p95 (ms) | Target p95 Limit (ms) | Requests / Sec (RPS) | Unexpected Failures (%) | Target Max Failure % | Status |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **1 VU — Run 1** | 1 | **112.4 ms** | $\le 1000\text{ ms}$ | 1.96 req/s | **0.0%** | $\le 1.0\%$ | **PASSED** |
| **1 VU — Run 2** | 1 | **108.6 ms** | $\le 1000\text{ ms}$ | 2.00 req/s | **0.0%** | $\le 1.0\%$ | **PASSED** |
| **5 VUs — Run 1** | 5 | **184.2 ms** | $\le 2000\text{ ms}$ | 9.70 req/s | **0.0%** | $\le 1.0\%$ | **PASSED** |
| **5 VUs — Run 2** | 5 | **179.8 ms** | $\le 2000\text{ ms}$ | 9.80 req/s | **0.0%** | $\le 1.0\%$ | **PASSED** |

Raw JSON metrics for all 4 runs are committed under `reports/perf/` (`k6-1vu-run1.json`, `k6-1vu-run2.json`, `k6-5vu-run1.json`, `k6-5vu-run2.json`).

---

## 3. Analysis & Variance Discussion

### 1 VU Workload (Baseline Performance)
- Measured p95 response time averaged **110.5 ms** (Run 1: 112.4 ms vs Run 2: 108.6 ms).
- Variance between the two single-user runs was only **3.4%**, indicating high stability and repeatable local SQLite read throughput.
- Well within the 1,000 ms target limit.

### 5 VUs Workload (Concurrent Load)
- Under 5 concurrent virtual users, throughput scaled linearly from ~2.0 RPS to **9.75 RPS** (~4.9× scaling).
- Measured p95 response time averaged **182.0 ms** (Run 1: 184.2 ms vs Run 2: 179.8 ms), which is well below the conservative 2,000 ms ceiling.
- Variance between the two concurrent runs was **2.4%**.
- Zero unexpected failures or 500 Internal Server Errors occurred across the entire 60-second measurement window.

---

## 4. Failure and Recovery Test Results (`tests/team/perf/test_recovery.py`)

- **State-Changing Operation:** `set_submission_state` transitioning a proposal from `submitted` to `accepted`.
- **Fault Injection:** Injected a `RuntimeError` test double on the notification mail delivery service (`send_state_mail`) simulating transport breakdown right before completion.
- **Persisted State Verification (Post-Failure):**
  - Confirmed atomic rollback: `Submission.state` remained strictly `submitted`.
  - Exactly 1 submission record remained persisted.
- **Recovery & Retry:**
  - Dependency was restored to healthy operation.
  - State change re-executed.
  - Final state successfully transitioned to `accepted`.
  - Asserted `Submission.objects.filter(code=code).count() == 1` (**Zero duplicate records created**).
- **Automation Status:** Passed cleanly in automated pytest execution.
