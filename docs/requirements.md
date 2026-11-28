# Functional Requirements (T2.1)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Module:** Submission and review management (`src/pretalx/submission/`, `src/pretalx/api/views/submission.py`, `src/pretalx/api/views/review.py`)  
**Owner:** Muhammad Abdul Wadood (24i-3055, Member 2)

---

## Workflow 1: Speaker Submits a Talk Proposal

**Starting condition:** Event `sqe-conf` is public (`is_public=True`), CfP is open (`event.cfp.is_open == True`), and the speaker has a verified account (`speaker@sqe.test`).  
**Outcome:** Submission is created and persisted in the `submitted` state with a unique `code`.

| ID | Requirement | Testable Acceptance Criteria | Source / Basis |
|---|---|---|---|
| **REQ-01** | **Create submission when CfP is open** | Given an open CfP and valid required fields (`title`, `submission_type`), submitting a proposal creates a `Submission` record in `state = "submitted"` and returns HTTP 201 (API) or confirmation page (UI). | `src/pretalx/submission/rules.py:51` (`is_cfp_open`), `src/pretalx/api/views/submission.py:138`, `src/pretalx/api/serializers/submission.py:396` |
| **REQ-02** | **Enforce submission title boundary and required fields** | A submission with an empty `title`, missing `title` (when `cfp.require_title=True`), or `title` > 1000 characters is rejected with HTTP 400 / form validation error; `title` of 1..1000 characters is accepted. | `src/pretalx/submission/models/submission.py:132`, `src/pretalx/api/serializers/submission.py:215-232` |
| **REQ-03** | **Enforce valid submission_type, slot_count, and content_locale** | A submission referencing a non-existent `submission_type`, `slot_count < 1`, or an invalid `content_locale` not in `event.content_locales` is rejected with HTTP 400 and no record is persisted. | `src/pretalx/submission/models/submission.py:186-190`, `src/pretalx/api/serializers/submission.py:209,374-390` |
| **REQ-04** | **Speaker edits or withdraws an active submission** | An authenticated speaker owning a `submitted` or `accepted` submission can edit allowed fields while `Submission.editable` is True, or withdraw it (`state -> "withdrawn"`); withdrawing a `rejected` or `withdrawn` submission is disallowed. | `src/pretalx/submission/rules.py:71` (`can_be_withdrawn`), `src/pretalx/submission/models/submission.py:353` (`editable`) |

---

## Workflow 2: Organiser or Reviewer Reviews and Accepts/Rejects Submission

**Starting condition:** A submission exists in `state = "submitted"`; an organiser (`organiser@sqe.test`) or reviewer (`reviewer@sqe.test`) has an authenticated account and API token with appropriate permissions.  
**Outcome:** Review is recorded and/or submission state transitions (`accepted`, `rejected`, `confirmed`, `canceled`, `submitted`) are persisted and visible via `GET /api/events/{event}/submissions/{code}/`.

| ID | Requirement | Testable Acceptance Criteria | Source / Basis |
|---|---|---|---|
| **REQ-05** | **Reviewer submits a review only when review phase is open and submission is submitted** | A reviewer with `has_reviewer_access` can `POST /api/events/{event}/reviews/` for a `submitted` submission during an active review phase (`can_review=True`); duplicate review by the same user for the same submission is rejected (HTTP 400). | `src/pretalx/submission/rules.py:135` (`can_be_reviewed`), `src/pretalx/api/serializers/review.py:118-135` |
| **REQ-06** | **Organiser changes submission state via API actions** | An organiser with `can_change_submissions` calling `POST .../accept/`, `.../reject/`, `.../confirm/`, `.../cancel/`, or `.../make-submitted/` transitions the submission to the target state, clears `pending_state`, updates `TalkSlot`s, and returns HTTP 200 with the updated `state`. | `src/pretalx/api/views/submission.py:301-331`, `src/pretalx/submission/domain/submission.py:190-265` |
| **REQ-07** | **Role-based permission enforcement on state changes** | A reviewer without `can_change_submissions` (and without `active_review_phase.can_change_submission_state`) receives HTTP 403 on state-change endpoints; a speaker token is rejected (HTTP 401/403); an unauthenticated caller cannot mutate state. | `src/pretalx/api/permissions.py:29-86`, `src/pretalx/submission/rules.py:38,168,179`, `docs/api-gate-check.md` |
| **REQ-08** | **Idempotent same-state transition & side-effect consistency** | Calling a state-change action with the submission's current state (e.g., `POST .../accept/` on an `accepted` submission) is a no-op (HTTP 200, state unchanged, no duplicate `ActivityLog` or mail). Transitioning to `rejected`, `canceled`, or `withdrawn` clears `is_featured = False`. | `src/pretalx/submission/domain/submission.py:207-210,227-233` |
| **REQ-09** | **Cross-workflow visibility of shared submission record** | State changes performed in Workflow 2 are immediately visible when reading back `GET /api/events/{event}/submissions/{code}/` and reflected in Workflow 1's view (e.g., `editable` and speaker confirmation/withdrawal eligibility). | `src/pretalx/api/views/submission.py:222-227`, `src/pretalx/submission/models/submission.py:353` |
