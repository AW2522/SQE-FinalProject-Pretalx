# API Coverage Report (T2.4)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Suite:** `tests/team/api/` (`./scripts/run_api_tests.sh`)  
**Latest clean run:** **106 passed, 0 failed** (`reports/api/report.html`, `reports/api/junit.xml`)  
**Owner:** Muhammad Abdul Wadood (24i-3055, Member 2)

---

## 1. API Coverage Criteria Verification

| Criterion (from `docs/test-plan.md`) | Target | Achieved | Evidence |
|---|---|---|---|
| **Endpoint & Operation Coverage** | 100% of `api/openapi.yaml` operations (11 operations across submissions, state actions, reviews) | **100% (11 / 11)** | `GET/POST .../submissions/`, `GET/PATCH .../submissions/{code}/`, `POST accept/reject/confirm/cancel/make-submitted`, `GET/POST .../reviews/` |
| **Documented Status Codes** | `200`, `201`, `400`, `401`, `403`, `404` | **100% (6 / 6)** | Asserted across `test_submissions_generated.py`, `test_state_transitions_and_roles.py`, `test_reviews_and_cross_workflow.py` |
| **Parameter & Field Coverage (EP + 3-point BVA)** | All required/optional fields, path params, query params (`state`, `search`, `page_size`) | **100%** | 94 parametrised EP + 3-point BVA cases (`SubmissionCreateRequest` 51, `SubmissionPatchRequest` 43) from `generated/*.json`, one invalid value per test |
| **Auth & Role Matrix** | Organiser, Reviewer, Speaker, Invalid token, Anonymous | **100% (5 / 5)** | `test_state_change_role_permission_matrix` (`200`, `403`, `401`, `401`, `404`) |
| **State Transitions & Rule Rejections** | Every allowed transition + disallowed transition probe + `is_featured` clearing + `pending_state` rule | **100%** | `test_allowed_state_transitions_and_readback`, `test_disallowed_transition_from_rejected_to_confirmed_weakness`, `test_is_featured_cleared_on_reject_and_cancel` |
| **Repeated Requests (Idempotency)** | No duplicate records on repeat state-change POST | **100%** | `test_repeated_state_change_is_idempotent_no_duplicate` |
| **Read-Back & Cross-Workflow** | `GET` read-back after every accept/reject + Workflow 1 -> Workflow 2 -> Workflow 1 check | **100%** | Asserted in all generated & cross-workflow tests |
