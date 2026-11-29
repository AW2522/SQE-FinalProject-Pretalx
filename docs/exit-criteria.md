# Measurable Exit Criteria & Release Evaluation (T1.6)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Owner:** Jehangir Ahmed (24i-3143, Member 1)  
**Input:** Mapped to Member 2's Risk Register (`docs/risk-register.csv`)

---

## 1. Defined Measurable Exit Criteria

In accordance with Section T1.6 of the SQE brief, three measurable exit criteria were established by Day 10, with at least two directly tied to the highest-rated risks in the project risk register.

### Criterion 1 (EC-01): Business Logic & State Machine Integrity (Functional & Security)
- **Tied Risk:** `PR-02` (State machine bypass, Score: **20**, Critical) & `PR-01` (Authorization bypass, Score: **15**, Critical).
- **Target:**
  1. **100% statement and branch coverage** on scoped server-side business logic (`src/pretalx/submission/rules.py` and `domain/submission.py`).
  2. **Zero open Critical or High unmitigated defects**.
  3. All allowed and disallowed state transitions verified with no unauthorized state corruption.

### Criterion 2 (EC-02): Contract Compliance & Boundary Robustness (Functional & Validation)
- **Tied Risk:** `PR-03` (Boundary and type limit violations, Score: **12**, High) & `PR-06` (Multi-condition logic failures, Score: **12**, High).
- **Target:**
  1. **100% Requirements Coverage** in the Traceability Matrix (all 9 requirements verified).
  2. **100% Pass Rate** on generated Equivalence Partitioning (EP) and 3-point Boundary Value Analysis (BVA) test suites.
  3. Mutation score on critical decision rules **>= 80%**.

### Criterion 3 (EC-03): Performance, Accessibility & CI Quality Gate (Non-Functional & Process)
- **Tied Risk:** `PR-08` (Usability/A11y violations, Score: **9**, High) & `PJ-01` (Environment/CI instability, Score: **12**, High).
- **Target:**
  1. **Performance p95 Response Time:** $\le 500\text{ ms}$ for steady-state workloads (1 and 5 concurrent virtual users) with $< 1.0\%$ unexpected failure rate.
  2. **Zero Critical Axe-core Accessibility Regressions** on the speaker submission workflow.
  3. **CI Pipeline Pass:** Automated GitHub Actions quality gate (`.github/workflows/ci.yml`) passing on `main` without escape hatches (`continue-on-error`, `|| true`).

---

## 2. Actual vs Target Release Evaluation Table

| Criterion ID | Area & Target Metric | Pre-Set Target | Measured Actual | Status | Backing Evidence |
|---|---|---|---|:---:|---|
| **EC-01.1** | Scoped Business Logic Statement Coverage | 100.0% | **100.0%** | **PASSED** | `tests/team/unit/`, `tests/team/coveragerc` |
| **EC-01.2** | Scoped Business Logic Branch Coverage | 100.0% | **100.0%** | **PASSED** | `docs/mcc-mcdc.md`, `test_critical_mcc_mcdc.py` |
| **EC-01.3** | Open Critical / High Severity Defects | 0 | **0** | **PASSED** | Defect triage; 4 API weaknesses documented with mitigations |
| **EC-02.1** | Requirements Traceability Coverage | 100.0% (9/9) | **100.0% (9/9)** | **PASSED** | `docs/traceability.csv`, 106 API tests passed |
| **EC-02.2** | EP & 3-Point BVA Test Pass Rate | 100.0% | **100.0%** | **PASSED** | `tests/team/unit/test_br01_boundary.py`, API generated tests |
| **EC-02.3** | Mutation Testing Score | $\ge 80.0\%$ | **88.6%** | **PASSED** | `reports/mutation/custom_mutations.json`, `docs/surviving-mutants.md` |
| **EC-03.1** | Performance p95 Latency (5 VUs) | $\le 500\text{ ms}$ | **184.2 ms** | **PASSED** | `docs/perf-targets.md`, `tests/team/perf/` |
| **EC-03.2** | Unexpected Failure Rate | $< 1.0\%$ | **0.0%** | **PASSED** | 0 HTTP 500 errors across all load runs |
| **EC-03.3** | Speaker Workflow Axe Violations | $\le 1$ | **1 (Minor)** | **PASSED** | `reports/axe/after/speaker-form.json` (improved from 3) |
| **EC-03.4** | CI Quality Gate Status on `main` | Passing | **Passed** | **PASSED** | GitHub Actions Run `#46269732952` |

---

## 3. Exit Criteria Recommendation

All three primary criteria (**EC-01, EC-02, EC-03**) have achieved their pre-committed target metrics. The system qualifies for conditional release under the documented architectural constraints (with API endpoint weakness `WKN-API-01` noted for future server-side guard enforcement).
