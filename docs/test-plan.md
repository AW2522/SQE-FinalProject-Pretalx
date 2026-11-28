# Test Plan (T2.5)

**Project:** SE3002 Software Quality Engineering Final Project — pretalx  
**Repository:** `https://github.com/AW2522/SQE-FinalProject-Pretalx` (pinned upstream `887525d8d3939172a4f3a52b3c8a48148608898a`, tag `baseline-v1`)  
**Owner:** Muhammad Abdul Wadood (24i-3055, Member 2)  
**Version:** v1.0 (28 Nov 2026)

---

## 1. Scope
- **In Scope:** Module *Submission and review management* across two end-to-end workflows:
  1. **Workflow 1:** Speaker submits/edits/withdraws a talk proposal when CfP is open (`sqe-conf`).
  2. **Workflow 2:** Organiser/Reviewer reviews and transitions submission state (`submitted`, `accepted`, `confirmed`, `rejected`, `canceled`, `withdrawn`).
- **API Scope (Member 2):** `GET/POST /api/events/{event}/submissions/`, `GET/PATCH /api/events/{event}/submissions/{code}/`, state actions (`accept/`, `reject/`, `confirm/`, `cancel/`, `make-submitted/`), and `GET/POST /api/events/{event}/reviews/`.
- **Out of Scope:** Upstream tests in `src/tests/` (earn no marks), unrelated pretalx modules (schedule editor, billing, plugins).

## 2. Test Approach by Risk Level
| Risk Score (L × I) | Level | Testing Technique & Depth |
|---|---|---|
| **15–25** | **Critical** | 100% statement/branch coverage + MC/DC on critical predicates; full EP + 3-point BVA on all API inputs; exhaustive state-transition & role-permission matrix; E2E Playwright assertions with DB/API read-back. |
| **8–14** | **High** | Full EP + 3-point BVA on constrained fields; negative/rejection tests with read-back; OWASP ZAP passive scan + `pip-audit`. |
| **4–7** | **Medium** | Standard EP valid/invalid partitions; idempotency/repeat-request checks; Lighthouse/axe-core checks. |
| **1–3** | **Low** | Smoke verification against baseline seed data. |

## 3. Roles & Responsibilities
- **Member 1 (Jehangir Ahmed):** Repo baseline, static analysis (SonarQube), white-box unit testing, mutation testing, CI quality gate, GQM metrics, test completion report, final PDF assembly.
- **Member 2 (Muhammad Abdul Wadood, 24i-3055):** Requirements, business rules, test basis, OpenAPI 3 spec, EP/BVA data generator, API & integration suite (`tests/team/api/`), test plan, estimation, risk register, traceability matrix, weekly reports, use cases `UC-M2a` & `UC-M2b`.
- **Member 3:** Use case framework (Playwright), usability & accessibility (Lighthouse, axe-core), security (OWASP ZAP, `pip-audit`), performance & recovery (k6), defect management & RCA.

## 4. Test Environment & Test Data
- **OS / Runtime:** Ubuntu 22.04 (WSL2) & Windows, Python 3.13, Django 6.1.x, SQLite, Redis 7 (`127.0.0.1:6379`).
- **Seed Data:** `./scripts/reset.sh` resets `.data/` and Redis and runs `scripts/seed_data.py` (`sqe-conf`, accounts `admin@sqe.test`, `organiser@sqe.test`, `reviewer@sqe.test`, `speaker@sqe.test`).
- **Generated API Data:** `tools/generator/generate.py` parses `api/openapi.yaml` and emits `generated/*.json`. API tests consume generated cases via `pytest.mark.parametrize` (one invalid value per test case).

## 5. API Coverage Criteria Definition
"All API coverage criteria met" for Member 2 means:
1. **Endpoint & Operation Coverage:** 100% of endpoints and HTTP methods in `api/openapi.yaml` executed.
2. **Status Code Coverage:** Every documented status code (`200`, `201`, `400`, `401`, `403`, `404`) triggered and asserted.
3. **Parameter & Field Coverage:** Every required and optional field, path param, and query param exercised via generated EP + 3-point BVA cases.
4. **Auth & Role Coverage:** Organiser token, Reviewer token, Speaker token, invalid/missing token tested on state-changing and read endpoints.
5. **Rule, Transition & Idempotency Coverage:** All 4 business rules, all allowed transitions + disallowed transitions from each state, repeated-request no-duplicate checks, read-back (`GET`) after every mutation/rejection, and cross-workflow verification.

## 6. Schedule (5-Week Plan)
| Phase | Target | Key Deliverables |
|---|---|---|
| Week 1 (Days 1–7) | Baseline, Test Basis, OpenAPI v1, Planning v1 | `docs/requirements.md`, `docs/business-rules.md`, `docs/test-basis.md`, `api/openapi.yaml`, `docs/test-plan.md`, `docs/risk-register.csv`, `docs/traceability.csv` |
| Week 2 | Generator v1, initial EP/BVA API tests, Estimates | `tools/generator/generate.py`, `generated/*.json`, `tests/team/api/`, `docs/estimation.csv`, `reports/weekly/week-1.md` |
| Week 3 | Full API suite + Use case specs | State transitions, rejections, repeat requests, read-backs, `docs/api-coverage.md`, `UC-M2a`, `UC-M2b` |
| Week 4 | Regeneration demo, Weaknesses, E2E automation | `docs/regeneration-demo.md`, `docs/api-weaknesses.md`, automated `UC-M2a`/`UC-M2b` |
| Week 5 | Final reruns, Actuals, Residual risk, Viva prep | Final `reports/api/`, actual effort comparison, release/hold recommendation |

## 7. Entry, Exit, Suspension & Resumption Criteria
- **Entry Criteria:** Clean checkout of `baseline-v1`; Redis reachable on `127.0.0.1:6379`; `./scripts/reset.sh` succeeds; `api/openapi.yaml` passes `openapi-spec-validator`.
- **Exit Criteria (Measurable, >= 2 tied to highest risks):**
  1. **EC-01 (tied to PR-01, PR-02 — highest product risks):** 100% of API coverage criteria met, 100% of requirements (`REQ-01`..`REQ-09`) covered in `docs/traceability.csv`, and zero un-triaged Critical/High state-transition or authorisation defects.
  2. **EC-02 (tied to PR-03 — title/input validation risk):** 100% of generated EP and 3-point BVA test cases pass or have documented weakness findings linked to `docs/risk-register.csv`.
  3. **EC-03 (CI & Quality Gate):** All team test suites (`tests/team/`) run headless from clean checkout with one command after `./scripts/reset.sh` with 0 flaky failures, and SonarQube/mutation gates pass.
- **Suspension Criteria:** Redis service down, database migration failure, or blocking server crash (HTTP 500 on health/root) — pause test execution until environment is restored.
- **Resumption Criteria:** `./scripts/reset.sh` completes cleanly and smoke `GET /api/events/sqe-conf/` returns HTTP 200.

## 8. Change Log
| Version | Date | Author | Summary |
|---|---|---|---|
| v1.0 | 2026-11-28 | Muhammad Abdul Wadood (24i-3055) | Initial test plan created for pretalx baseline `887525d`. |
