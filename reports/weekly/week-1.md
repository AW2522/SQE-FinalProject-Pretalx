# Weekly Progress Report — Week 1

**Reporting Period:** 22 Nov 2026 – 28 Nov 2026  
**Author:** Muhammad Abdul Wadood (24i-3055, Member 2)  
**Project:** SE3002 SQE Final Project — pretalx (`baseline-v1`)

---

## 1. Progress Against Plan
| Task | Owner | Planned Due | Status | Notes |
|---|---|---|---|---|
| T1.1 Repo baseline, scripts, seed data, API gate check | Member 1 | Day 3 | **Done** | Tagged `baseline-v1` (`f5dd332a6`); gate check passed. |
| T2.1 Requirements, business rules, roles, test basis | Member 2 | Day 7 | **Done** | `docs/requirements.md`, `docs/business-rules.md`, `docs/test-basis.md` created. |
| T2.2 OpenAPI 3 specification (v1) | Member 2 | Day 7 | **In Progress** | `api/openapi.yaml` authored; live server validation & `openapi-spec-validator` pending WSL `uv` setup. |
| T2.3 Test data generator (v1) | Member 2 | Day 14 | **In Progress** | `tools/generator/generate.py` written; generating `generated/*.json` next. |
| T2.5 Test plan, estimation, risk register, traceability | Member 2 | Day 7 | **Done (v1)** | All v1 planning artifacts created; 10 risks (8 product, 2 project) scored on 5×5 matrix. |

## 2. Metrics (Week 1)
- **Requirements defined:** 9 (`REQ-01`..`REQ-09`, covering both workflows)
- **Business rules documented:** 4 (`BR-01`..`BR-04`) with state diagram & 3 decision tables
- **Risks identified:** 10 (2 Critical, 8 High, 0 Medium, 0 Low)
- **GQM metrics (Defect density, Requirements coverage, Reopen rate):** Pending Member 1 SonarQube baseline & Week 2 test execution.

## 3. Blockers & Control Actions
- **Blocker 1:** Windows host lacks `uv` and Redis; WSL2 Ubuntu-22.04 is available.
  - **Control Action:** Installing `uv` and configuring pretalx + Redis in WSL2 Ubuntu-22.04 while keeping all repository files on the Windows filesystem (`/mnt/c/.../SQE-FinalProject-Pretalx`).
- **Blocker 2:** `POST .../confirm/` on `rejected` submission returned `200` in Member 1's gate check (`docs/api-gate-check.md`).
  - **Control Action:** Logged as Critical product risk `PR-02` in `docs/risk-register.csv` and scheduled for full state-transition testing and `docs/api-weaknesses.md`.
