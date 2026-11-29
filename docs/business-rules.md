# Business Rules, State Diagram & Decision Tables (T2.1)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Agreed scope:** Confirmed against [scope-proposal.md](file:///C:/Users/USER/.gemini/antigravity/scratch/SQE-FinalProject-Pretalx/docs/scope-proposal.md)  
**Owner:** Muhammad Abdul Wadood (24i-3055, Member 2)

---

## Business Rules

### BR-01: Submission Field Boundaries and Limits (Boundary Rule)
- **Rule:** `Submission.title` must be a non-empty string of length **1 to 1000** characters (`max_length=1000` in `src/pretalx/submission/models/submission.py:132`, `required=True` when `cfp.require_title=True`). `Submission.slot_count` must be an integer **≥ 1** (`MinValueValidator(1)` in `src/pretalx/submission/models/submission.py:190`). `Submission.duration` (if provided) must be a positive integer (`PositiveIntegerField`).
- **3-point BVA targets:**
  - `title` length: `0` (reject), `1` (accept), `2` (accept), `999` (accept), `1000` (accept), `1001` (reject).
  - `slot_count`: `0` (reject), `1` (accept), `2` (accept).

### BR-02: Multi-Condition Boolean Decisions (Decision Rule)
Two core predicates govern eligibility with multiple Boolean conditions:

1. **`is_cfp_open(user, obj)`** (`src/pretalx/submission/rules.py:51-53`):
   `C1: event exists` **AND** `C2: event.is_public == True` **AND** `C3: event.cfp.is_open == True`
2. **`can_be_reviewed(user, obj)`** (`src/pretalx/submission/rules.py:135-141`):
   `C1: obj is not None` **AND** `C2: obj.state == "submitted"` **AND** `C3: (event.active_review_phase is not None and event.active_review_phase.can_review == True)`

### BR-03: Submission State Transition Rules (State-Change Rule)
- **States:** `draft`, `submitted`, `accepted`, `confirmed`, `rejected`, `canceled`, `withdrawn` (`src/pretalx/submission/enums.py:11-18`).
- **UI/Domain Guards** (`src/pretalx/submission/rules.py:71-82`):
  - `can_be_withdrawn`: `state in {"submitted", "accepted"}` -> `withdrawn`
  - `can_be_confirmed`: `state == "accepted"` -> `confirmed`
  - `can_be_removed`: `state != "draft"`
- **Domain Transition Function** (`set_submission_state` in `src/pretalx/submission/domain/submission.py:190-265`):
  - Same-state transition (`previous == new_state`): no-op (only clears `pending_state`).
  - Transition to `rejected`, `canceled`, or `withdrawn`: sets `is_featured = False`.
  - Transition to `accepted` (from non-`confirmed`) or `rejected`: triggers `send_state_mail(submission)`.
  - **Known API gap (documented in `docs/api-gate-check.md`):** `SubmissionViewSet._set_state` calls `set_submission_state` directly without enforcing UI guard predicates (`can_be_confirmed`, etc.), allowing transitions such as `rejected -> confirmed` via `POST .../confirm/`.

### BR-04: Role & Permission Rules (Access Control Rule)
- **Organiser (`orga_can_change_submissions`, `rules.py:38-44`):** Allowed if `user.is_authenticated` AND (`user.is_administrator` OR `"can_change_submissions" in user.get_permissions_for_event(event)`).
- **Reviewer (`reviewer_can_change_submission_state`, `rules.py:168-176`):** Allowed to change state ONLY if `event.active_review_phase` exists AND `active_review_phase.can_change_submission_state == True` AND `has_reviewer_access(user, obj)`.
- **API Token (`ApiPermission._has_permission`, `api/permissions.py:29-85`):** Token must be active, cover the event (`all_events` or `limit_events`), have endpoint permission for the action, and if `is_only_reviewer` then `can_view_speaker_names` must also be True.

---

## State Diagram (`Submission.state`)

```mermaid
stateDiagram-v2
    [*] --> draft : Create draft (UI)
    [*] --> submitted : Submit proposal (UI / API POST)
    draft --> submitted : Submit draft
    submitted --> accepted : Organiser accept
    submitted --> rejected : Organiser reject
    submitted --> withdrawn : Speaker withdraw
    submitted --> canceled : Organiser cancel
    accepted --> confirmed : Speaker/Organiser confirm
    accepted --> rejected : Organiser reject
    accepted --> withdrawn : Speaker withdraw
    accepted --> canceled : Organiser cancel
    confirmed --> accepted : Organiser accept (un-confirm)
    confirmed --> canceled : Organiser cancel
    rejected --> submitted : Organiser make-submitted
    withdrawn --> submitted : Organiser make-submitted
    canceled --> submitted : Organiser make-submitted
```

---

## Decision Tables

### Decision Table 1: `is_cfp_open` (`rules.py:51`)

| Rule | C1: `event` exists | C2: `event.is_public` | C3: `event.cfp.is_open` | Expected Outcome |
|---|---|---|---|---|
| R1 | T | T | T | **True** (CfP open) |
| R2 | T | T | F | **False** (CfP closed) |
| R3 | T | F | T | **False** (Event private) |
| R4 | F | - | - | **False** (No event) |

### Decision Table 2: `can_be_reviewed` (`rules.py:135`)

| Rule | C1: `obj` exists | C2: `obj.state == "submitted"` | C3: `active_review_phase.can_review` | Expected Outcome |
|---|---|---|---|---|
| R1 | T | T | T | **True** (Review allowed) |
| R2 | T | T | F | **False** (Review phase closed) |
| R3 | T | F | T | **False** (Invalid state for review) |
| R4 | T | F | F | **False** (Both false) |
| R5 | F | - | - | **False** (Null object) |

### Decision Table 3: State-Change API Permission (`orga_or_reviewer_can_change_submission`)

| Rule | C1: Authenticated & Valid Token | C2: `orga_can_change_submissions` | C3: `reviewer_can_change_submission_state` | Expected API Outcome |
|---|---|---|---|---|
| R1 | T | T | F | **200 OK** (Organiser allowed) |
| R2 | T | F | T | **200 OK** (Reviewer allowed when phase enables state change) |
| R3 | T | F | F | **403 Forbidden** (Reviewer/Speaker denied) |
| R4 | F | - | - | **401 / 404** (Unauthenticated / invalid token) |
