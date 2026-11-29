# OpenAPI Specification Notes & Mismatches (T2.2)

**Spec file:** `api/openapi.yaml` (OpenAPI 3.0.3)  
**Validator:** `openapi-spec-validator` (passed: `OPENAPI_VALID_OK`, logged in `reports/openapi-validation.log`)  
**Owner:** Muhammad Abdul Wadood (24i-3055, Member 2)

---

## Mismatches Between Pretalx Code / Docs and Real Server Behaviour

1. **Create Submission (`POST /api/events/{event}/submissions/`) Status Code & Auth:**
   - `extend_schema` on `SubmissionViewSet.create` (`src/pretalx/api/views/submission.py:137-142`) declares `responses={200: SubmissionOrgaSerializer}`.
   - In reality, DRF `ModelViewSet.create` returns **HTTP 201 Created** on success, not 200. `api/openapi.yaml` documents `201` accurately.
   - Speaker accounts cannot call this endpoint with an API token (returns HTTP 401/403); an Organiser token with `can_change_submissions` is required.

2. **State-Change Endpoints (`accept`, `reject`, `confirm`, `cancel`, `make-submitted`):**
   - `extend_schema` only provides a summary without listing state-transition guards or 403/404 responses.
   - Unauthenticated requests to detail actions return **HTTP 404** (`No Submission matches the given query`) rather than 401 when `get_queryset()` filters out submissions for anonymous users (`docs/api-gate-check.md`).
   - `SubmissionViewSet._set_state` does not enforce UI guard predicates (`can_be_confirmed`, `can_be_withdrawn`), allowing transitions like `rejected -> confirmed` (HTTP 200). Documented in `docs/api-weaknesses.md` and `docs/risk-register.csv` (`PR-02`).

3. **Live-Server Schema Corrections (`abstract`, `content_locale`, `slot_count`, `duration`, `submission_type`):**
   - `SubmissionSerializer.__init__` (`src/pretalx/api/serializers/submission.py:215-232`) dynamically sets `required` based on `event.cfp.require_<field>`. Testing `POST /api/events/sqe-conf/submissions/` against the live server returned HTTP 400 `{"abstract": ["This field is required."], "content_locale": ["This field is required."]}` when omitted, while accepting `abstract: null` or `""` when present.
   - `slot_count` is capped at `1` (`"Slot count may only be 1 in this event."`) when multi-slot is not enabled on `sqe-conf`.
   - `duration` uses `PositiveIntegerField` (`minimum: 0`, `nullable: false`, no upper bound).
   - `abstract`, `description`, `notes` use `MarkdownField` with no `maxLength` enforced by the serializer.
   - `pending_state` cannot be set to the submission's current `state` (`"A proposal's pending state cannot be the same as its current state."`).
   - `api/openapi.yaml` was updated to match all live-server constraints and `generated/*.json` was regenerated.
