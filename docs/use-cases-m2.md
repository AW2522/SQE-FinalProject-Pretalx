# Use Case Specifications — Member 2 (T2.6)

**Owner:** Muhammad Abdul Wadood (24i-3055, Member 2)  
**Framework:** Playwright (Member 3's E2E framework in `tests/team/e2e/`)  
**Target Event:** `sqe-conf` (`http://localhost:8000/sqe-conf/`)

---

## UC-M2a: Speaker Edits or Withdraws a Submitted Proposal

- **Actor:** Speaker (`speaker@sqe.test`)
- **Preconditions:**
  1. Event `sqe-conf` is public and CfP is open (`is_cfp_open == True`).
  2. Speaker is logged in and owns at least one proposal in `state = "submitted"` (created via Workflow 1).
  3. `speakers_can_edit_submissions` feature flag is enabled.
- **Postconditions:**
  1. **On Edit:** Updated `title` and `abstract` are persisted in DB and visible when reloading the submission page and via `GET /api/events/sqe-conf/submissions/{code}/`.
  2. **On Withdraw:** `Submission.state == "withdrawn"`, `is_featured == False`, and the withdraw action is no longer available on the proposal page.

### Main Flow (Edit Submission)
1. Speaker logs in at `/sqe-conf/login/` and navigates to `/sqe-conf/me/submissions/`.
2. Speaker selects their `submitted` proposal.
3. Speaker updates the `title` and `abstract` with valid values (`1 <= len(title) <= 1000`) and clicks **Save**.
4. System validates the input, saves changes, displays a confirmation banner, and persists the updated fields (verified by page reload / API read-back).

### Alternative Flows
- **Alt 1 (Withdraw a `submitted` proposal):** At Step 3, speaker clicks **Withdraw** and confirms withdrawal. System transitions `state` to `withdrawn`, displays withdrawal confirmation, and hides edit/withdraw controls.
- **Alt 2 (Withdraw an `accepted` proposal):** For an `accepted` proposal (`can_be_withdrawn == True`), speaker clicks **Withdraw** and confirms. System transitions `state` to `withdrawn`, clears `TalkSlot`s, and displays confirmation.

### Exception Flows
- **Exc 1 (Empty or >1000-char title on edit):** Speaker clears `title` (or enters 1001 characters) and clicks **Save**. System rejects the form, displays an inline validation error explaining what to correct, and leaves the persisted `title` unchanged.
- **Exc 2 (Attempt to withdraw an already `rejected` or `withdrawn` proposal):** Speaker navigates to a `rejected` or `withdrawn` proposal (or submits a direct withdraw POST). System denies the action (`can_be_withdrawn == False`) and leaves `state` unchanged.

---

## UC-M2b: Organiser Changes Submission Decision or Bulk-Accepts

- **Actor:** Organiser (`organiser@sqe.test`)
- **Preconditions:**
  1. Organiser is logged in at `/orga/` with `can_change_submissions = True`.
  2. At least two proposals exist in `state = "submitted"` under `sqe-conf`.
- **Postconditions:**
  1. Selected submission(s) transition to `accepted`, `rejected`, or `confirmed` in DB.
  2. `TalkSlot`s are created for `accepted`/`confirmed` submissions and removed for `rejected` submissions.
  3. Updated state is visible on `/orga/event/sqe-conf/submissions/` and via `GET /api/events/sqe-conf/submissions/{code}/`.

### Main Flow (Accept Single Submission)
1. Organiser navigates to `/orga/event/sqe-conf/submissions/`.
2. Organiser opens a `submitted` proposal.
3. Organiser clicks **Accept** and confirms the state change.
4. System transitions `state` to `accepted`, displays a success notification, and updates the state badge (verified by reload / API read-back).

### Alternative Flows
- **Alt 1 (Reject a `submitted` or `accepted` proposal):** At Step 3, organiser clicks **Reject** and confirms. System transitions `state` to `rejected`, clears `is_featured`, removes any `TalkSlot`, and displays rejection confirmation.
- **Alt 2 (Bulk-accept multiple `submitted` proposals):** On the submissions list page, organiser selects multiple `submitted` proposals (or uses **Apply pending states**) and triggers bulk accept. System transitions all selected proposals to `accepted` and displays summary confirmation.

### Exception Flows
- **Exc 1 (Reviewer attempts to change submission state):** Logged in as `reviewer@sqe.test` (`can_change_submissions = False`), reviewer visits the submission page or attempts state-change URL. System hides state-change controls and returns HTTP 403 on direct POST.
- **Exc 2 (Unauthenticated access to organiser state-change URL):** An unauthenticated user requests `/orga/event/sqe-conf/submissions/{code}/accept/`. System redirects to login (HTTP 302) and leaves submission state unchanged.
