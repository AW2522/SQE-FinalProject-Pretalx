# Test Basis, Roles & Shared Records (T2.1)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Owner:** Muhammad Abdul Wadood (24i-3055, Member 2)

---

## 1. Roles and Permission Summary

Based on `scripts/seed_data.py` and `src/pretalx/submission/rules.py`:

| Role | Synthetic Account | Team / Flags | Allowed Actions (Module Scope) | Denied Actions (Module Scope) | Source Citation |
|---|---|---|---|---|---|
| **Speaker** | `speaker@sqe.test` | Normal user (`SpeakerProfile` created on submission) | Submit proposals while CfP is open; edit own `submitted`/`accepted` proposal when `editable=True`; withdraw own `submitted`/`accepted` proposal; confirm own `accepted` proposal. | Cannot access organiser API (`/api/events/{event}/submissions/` write/state endpoints without team token); cannot review proposals; cannot accept/reject proposals. | `src/pretalx/submission/rules.py:63,71,76,86`, `docs/api-gate-check.md` |
| **Reviewer** | `reviewer@sqe.test` | Team `Reviewers` (`is_reviewer=True`, `can_change_submissions=False`) | List/retrieve visible submissions (subject to `can_view_speaker_names`); create/update/delete own `Review` on `submitted` proposals during active review phase (`can_review=True`). | Cannot call `POST .../accept/`, `.../reject/`, `.../confirm/`, `.../cancel/`, `.../make-submitted/` unless `active_review_phase.can_change_submission_state=True` (returns HTTP 403). | `src/pretalx/submission/rules.py:21,135,145,168`, `src/pretalx/api/permissions.py:46-49` |
| **Organiser** | `organiser@sqe.test` | Team `Organisers` (`can_change_submissions=True`, `all_events=True`) | Full CRUD on submissions via API (`POST`, `PUT`, `PATCH`); state transitions (`accept`, `reject`, `confirm`, `cancel`, `make-submitted`); view all reviews and speaker details. | Cannot `DELETE` submissions via API (`destroy` requires server administrator `is_administrator=True`). | `src/pretalx/submission/rules.py:38`, `src/pretalx/api/views/submission.py:153-156,204-219` |

---

## 2. Shared Records Read and Modified

| Shared Record | Model / Table | Workflow 1 (Speaker Submit/Edit) | Workflow 2 (Review & Accept/Reject) | Verification Method |
|---|---|---|---|---|
| **Submission** | `pretalx.submission.models.Submission` | **Creates** record (`title`, `submission_type`, `abstract`, `description`, `duration`, `slot_count`, `content_locale`, `code`); **reads/updates** fields. | **Reads** submission details; **updates** `state`, `pending_state`, `is_featured`. | `GET /api/events/sqe-conf/submissions/{code}/` |
| **Submission State** | `Submission.state`, `Submission.pending_state` | Initialised to `"submitted"` (API) or `"draft"` -> `"submitted"` (UI); speaker can transition to `"withdrawn"` or `"confirmed"`. | Organiser transitions via `accept`, `reject`, `confirm`, `cancel`, `make-submitted`. | Read back `state` and `pending_state` via `GET` after every mutation/rejection. |
| **Review** | `pretalx.submission.models.Review` | Not directly modified (triggers `can_be_reviewed` eligibility when `state="submitted"`). | **Creates/updates/deletes** review (`submission`, `user`, `text`, `scores`). | `GET /api/events/sqe-conf/reviews/` and `Submission.reviews` |
| **TalkSlot** | `pretalx.schedule.models.TalkSlot` | Indirectly affected on withdrawal (`deleted` when leaving `accepted_states`). | `update_talk_slots` creates slots on `accepted`/`confirmed` and deletes on `rejected`/`canceled`/`withdrawn`. | `slots` field on `GET /api/events/sqe-conf/submissions/{code}/` |
| **ActivityLog** | `pretalx.common.models.ActivityLog` | Logs creation/edit. | `set_submission_state` logs `.accept`, `.reject`, `.confirm`, `.cancel`, `.make_submitted` (skipped on same-state no-op). | `GET /api/events/sqe-conf/submissions/{code}/` / ORM log check |

---

## 3. Justified Assumptions

1. **API Submission Creation (`POST /api/events/sqe-conf/submissions/`)**: As documented in `SubmissionViewSet.create` (`src/pretalx/api/views/submission.py:139`), creating a submission via the REST API requires an organiser token (`SubmissionOrgaSerializer`), starts in `state="submitted"` without speakers, and skips notification emails. Speaker-initiated submission creation in Workflow 1 occurs via the CfP web UI (`/sqe-conf/cfp`), while API-level submission creation and field validation use the `submissions` endpoint.
2. **Baseline Event Configuration (`scripts/seed_data.py`)**: `sqe-conf` is seeded with `is_public=True`, CfP deadline +365 days, `use_tracks=False` by default, and `require_title=True`. Any optional CfP fields disabled by `cfp.request_<field> == False` are dynamically popped by `SubmissionSerializer.__init__` (`src/pretalx/api/serializers/submission.py:227-228`).
3. **API Version Header**: Requests target the default/current API version (`V1` / `CURRENT_VERSION`) configured in `pretalx.api.versions`.
