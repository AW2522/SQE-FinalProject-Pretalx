# Weekly Progress Report — Week 2

**Reporting Period:** 29 Nov 2026  
**Author:** Muhammad Abdul Wadood (24i-3055, Member 2)  
**Project:** SE3002 SQE Final Project — pretalx (`baseline-v1`)

---

## 1. Progress Against Plan
| Task | Owner | Status | Notes |
|---|---|---|---|
| T2.2 OpenAPI 3.0.3 spec & live-server validation | Member 2 | **Done** | Validated with `openapi-spec-validator` (`OPENAPI_VALID_OK`, `reports/openapi-validation.log`); documented mismatches in `docs/openapi-notes.md`. |
| T2.3 EP + 3-point BVA generator & regeneration demo | Member 2 | **Done** | Generated 94 cases (`51` create + `43` patch); documented two-constraint demo (`title.maxLength` 1000→250, `slot_count.maximum` 100→10) in `docs/regeneration-demo.md`. |
| T2.4 API & integration test suite | Member 2 | **Done** | **106 passed, 0 failed** (`reports/api/report.html`, `reports/api/junit.xml`); `docs/api-coverage.md` and `docs/api-weaknesses.md` (`WKN-API-01..04`) completed. |
| T2.5 Test plan, PERT estimation, risk register, traceability | Member 2 | **Done** | Reconciled `docs/effort-log.csv` (16.0h Member 2) with `docs/estimation.csv` (PERT mean 33.84h Member 2); linked `WKN-API-01..04` in `docs/traceability.csv`. |
| T2.6 Use-case specs & Playwright E2E suite | Member 2 | **Done** | Authored `docs/use-cases-m2.md` (with preconditions, postconditions, main/alt/exception flows) and achieved **10/10 passing** Playwright E2E tests in `tests/team/e2e/`. |

## 2. Metrics (Week 2)
- **API Test Pass Rate:** 100% (`106 / 106` passed)
- **E2E Test Pass Rate:** 100% (`10 / 10` passed across `UC-M2a` and `UC-M2b`)
- **Requirements API Coverage:** 100% (`9 / 9` requirements covered)
- **API Weaknesses Logged:** 4 (`WKN-API-01` High, `WKN-API-02` Medium, `WKN-API-03` Medium, `WKN-API-04` Low)
- **Logged Effort (Member 2):** 16.0 hours across T2.1–T2.6 (`docs/effort-log.csv`)

## 3. Blockers & Control Actions
- **Blocker 1:** `POST /api/events/{event}/submissions/` treats `speakers` as read-only (`SerializerMethodField`), and calling `manage.py shell` per-test while `runserver` holds SQLite caused lock timeouts.
  - **Control Action:** Added `scripts/preseed_e2e.py` to pre-seed speaker-linked submissions in `run_final.sh` before `runserver` starts, and fixed `/withdraw` URL + `:visible` submit selectors + positive controls in `test_uc_m2a.py` and `test_uc_m2b.py`, achieving **10/10 E2E pass**.
- **Blocker 2:** GitHub Issues for `WKN-API-01..04` awaiting Member 3 issue creation.
  - **Control Action:** Applied Member 3's `WKN-API-0X -> GitHub Issue #TBD` linkage format in `docs/traceability.csv`.
