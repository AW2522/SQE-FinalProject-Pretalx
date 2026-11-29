# Master Use Case Specifications (T3.2 / All Team Members)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Framework:** Playwright (Chromium Headless) & API E2E Verification  
**Owner:** Khurram Naveed (Member 3 — Framework Lead) with Jehangir Ahmed (Member 1) & Muhammad Abdul Wadood (Member 2)

---

## Use Case Summary & Ownership

| ID | Title | Primary Actor | Workflow | Owner | Automated Test Suite |
|---|---|---|---|:---:|---|
| **UC-M1a** | Reviewer Evaluates and Scores a Proposal | Reviewer | Workflow 2 | Member 1 | `tests/team/e2e/test_uc_m1a.py` |
| **UC-M1b** | Speaker Confirms an Accepted Talk | Speaker | Cross-Workflow | Member 1 | `tests/team/e2e/test_uc_m1b.py` |
| **UC-M2a** | Speaker Edits or Withdraws a Proposal | Speaker | Workflow 1 | Member 2 | `tests/team/e2e/test_uc_m2a.py` |
| **UC-M2b** | Organiser Changes or Bulk-Accepts Decisions | Organiser | Workflow 2 | Member 2 | `tests/team/e2e/test_uc_m2b.py` |
| **UC-M3a** | Speaker Creates and Submits a Proposal | Speaker | Workflow 1 | Member 3 | `tests/team/e2e/speaker-workflow.spec.ts` |
| **UC-M3b** | Organiser Reviews and Accepts Proposal | Organiser | Workflow 2 | Member 3 | `tests/team/e2e/organiser-workflow.spec.ts` |

---

## 1. UC-M3a: Speaker Creates and Submits a Proposal (Member 3)

- **Actor:** Speaker (`speaker@sqe.test`)
- **Workflow:** Workflow 1 (Proposal Submission)
- **Preconditions:** Event `sqe-conf` is public, CfP is open (`deadline` in future), speaker has verified account.
- **Postconditions:** `Submission` record created in `state = "submitted"`, unique `code` assigned, visible on speaker dashboard.

| Flow Type | Flow Name | Steps & Inputs | Expected System Response & Postcondition Assertion |
|---|---|---|---|
| **Main Flow** | Standard Proposal Submission | 1. Navigate to `/sqe-conf/submit/`.<br>2. Enter valid title, abstract, submission type.<br>3. Advance to profile step and confirm speaker info.<br>4. Click "Submit proposal". | 1. Confirmation: "Your proposal has been submitted".<br>2. Read back: `state == "submitted"`.<br>3. Proposal appears in `/sqe-conf/me/submissions/`. |
| **Alt Flow 1** | Save Proposal as Draft | 1. Fill proposal form partially.<br>2. Click "Save as draft" instead of submit. | 1. Confirmation: "Draft saved".<br>2. Stored `state == "draft"`.<br>3. Proposal not visible to reviewers. |
| **Alt Flow 2** | Submit Proposal with Additional Speaker | 1. Fill proposal form.<br>2. Add co-speaker email address.<br>3. Submit proposal. | 1. Proposal submitted successfully.<br>2. Co-speaker invitation logged in `speakers` association. |
| **Exc Flow 1** | Title Exceeds 1000 Characters | 1. Enter title with 1001 characters.<br>2. Attempt submission. | 1. Error banner: "Ensure this value has at most 1000 characters".<br>2. No database record is created. |
| **Exc Flow 2** | Submission Attempt When CfP Closed | 1. Organiser closes CfP deadline.<br>2. Speaker attempts to submit form. | 1. Rejection notice: "The call for participation is closed".<br>2. HTTP 403 / redirect to info page. |

---

## 2. UC-M3b: Organiser Reviews and Accepts Proposal (Member 3)

- **Actor:** Organiser (`organiser@sqe.test`)
- **Workflow:** Workflow 2 (Review and Decision Management)
- **Preconditions:** A proposal exists in `state = "submitted"`; Organiser is authenticated with `can_change_submissions=True`.
- **Postconditions:** Proposal transitions to `accepted`; notification mail queued; visible in organiser list.

| Flow Type | Flow Name | Steps & Inputs | Expected System Response & Postcondition Assertion |
|---|---|---|---|
| **Main Flow** | Organiser Proposal Acceptance | 1. Organiser opens `/orga/event/sqe-conf/submissions/`.<br>2. Selects submitted proposal.<br>3. Clicks "Accept proposal". | 1. Status banner: "Submission accepted".<br>2. Stored `state == "accepted"`.<br>3. TalkSlot allocated. |
| **Alt Flow 1** | Organiser Proposal Rejection | 1. Organiser opens submitted proposal.<br>2. Clicks "Reject proposal". | 1. Status banner: "Submission rejected".<br>2. Stored `state == "rejected"`.<br>3. `is_featured` cleared to False. |
| **Alt Flow 2** | Organiser Resets Proposal to Submitted | 1. Organiser opens rejected proposal.<br>2. Clicks "Make submitted" action. | 1. Status banner: "Proposal restored to submitted".<br>2. Stored `state == "submitted"`. |
| **Exc Flow 1** | Reviewer Role Denied State Change | 1. Reviewer (`reviewer@sqe.test`) opens proposal.<br>2. Attempts to accept proposal. | 1. HTTP 403 Forbidden: "You do not have permission".<br>2. State remains strictly unchanged. |
| **Exc Flow 2** | Invalid State Transition Attempt | 1. Attempt to accept proposal already in terminal state. | 1. State change rejected or safe no-op.<br>2. No duplicate activity log entries created. |

---

## 3. UC-M1a: Reviewer Evaluates and Scores a Proposal (Member 1)

- **Actor:** Reviewer (`reviewer@sqe.test`)
- **Workflow:** Workflow 2
- **Preconditions:** Review phase is open with `can_review=True`; proposal is in `submitted` state.
- **Postconditions:** `Review` record persisted with score and text; submission remains in `submitted` state.

| Flow Type | Flow Name | Steps & Inputs | Expected System Response & Postcondition Assertion |
|---|---|---|---|
| **Main Flow** | Review with Score & Feedback | 1. Reviewer navigates to `/orga/event/sqe-conf/reviews/`.<br>2. Opens proposal.<br>3. Inputs score = 10 and text feedback.<br>4. Saves review. | 1. Confirmation: "Review saved successfully".<br>2. Read back: review score == 10.<br>3. Submission state remains `submitted`. |
| **Alt Flow 1** | Score-Only Review | 1. Leaves optional text feedback empty.<br>2. Submits score = 5. | 1. Review accepted without validation error.<br>2. Read back: score == 5, text == "". |
| **Alt Flow 2** | Update Existing Review | 1. Opens previously submitted review.<br>2. Modifies score from 5 to 8.<br>3. Saves changes. | 1. Review updated in-place.<br>2. Exactly 1 review record persists (no duplicates). |
| **Exc Flow 1** | Review When Phase Closed | 1. Organiser closes review phase.<br>2. Reviewer attempts review submission. | 1. HTTP 403 Forbidden / error notice.<br>2. No review record is persisted. |
| **Exc Flow 2** | Duplicate Review Submission | 1. Send repeated review POST for same proposal. | 1. HTTP 400 Bad Request: "Already reviewed".<br>2. Total reviews count remains 1. |

---

## 4. UC-M1b: Speaker Confirms an Accepted Talk (Member 1)

- **Actor:** Speaker (`speaker@sqe.test`)
- **Workflow:** Cross-Workflow
- **Preconditions:** Submission exists in `state = "accepted"`; speaker owns the proposal.
- **Postconditions:** Proposal transitions to `state = "confirmed"`.

| Flow Type | Flow Name | Steps & Inputs | Expected System Response & Postcondition Assertion |
|---|---|---|---|
| **Main Flow** | Speaker Confirms Attendance | 1. Speaker logs in and navigates to proposal.<br>2. Clicks "Confirm attendance". | 1. Success confirmation displayed.<br>2. Stored `state == "confirmed"`. |
| **Alt Flow 1** | Confirm and Update Bio | 1. Speaker confirms attendance.<br>2. Updates speaker bio text in profile. | 1. Proposal state == `confirmed`.<br>2. Speaker profile bio updated in DB. |
| **Alt Flow 2** | Speaker Withdraws Accepted Proposal | 1. Instead of confirming, clicks "Withdraw proposal". | 1. State transitions to `withdrawn`.<br>2. `is_featured` reset to False. |
| **Exc Flow 1** | Confirm Non-Accepted Proposal | 1. Proposal is still in `submitted` state.<br>2. Attempt to trigger confirm action. | 1. Action rejected; state remains `submitted`. |
| **Exc Flow 2** | Unauthorized Confirmation | 1. Non-owner attempts to confirm proposal. | 1. HTTP 403 / 401 Unauthorized rejection. |

---

## 5. UC-M2a: Speaker Edits or Withdraws a Proposal (Member 2)

- **Actor:** Speaker (`speaker@sqe.test`)
- **Workflow:** Workflow 1
- **Preconditions:** Speaker owns proposal; proposal is in `submitted` or `accepted` state.
- **Postconditions:** Field updates saved or state transitions to `withdrawn`.

| Flow Type | Flow Name | Steps & Inputs | Expected System Response & Postcondition Assertion |
|---|---|---|---|
| **Main Flow** | Speaker Edits Proposal | 1. Speaker opens proposal edit form.<br>2. Updates title and abstract.<br>3. Saves changes. | 1. Success notice displayed.<br>2. Updated title and abstract read back via API. |
| **Alt Flow 1** | Withdraw Submitted Proposal | 1. Speaker clicks "Withdraw proposal". | 1. State transitions to `withdrawn`. |
| **Alt Flow 2** | Withdraw Accepted Proposal | 1. Speaker withdraws proposal after acceptance. | 1. State transitions to `withdrawn`. |
| **Exc Flow 1** | Save with Empty Title | 1. Clears title and submits form. | 1. Validation error: "This field is required".<br>2. Database remains unchanged. |
| **Exc Flow 2** | Withdraw Rejected Proposal | 1. Speaker views rejected proposal. | 1. Withdraw button is disabled/absent. |

---

## 6. UC-M2b: Organiser Changes or Bulk-Accepts Decisions (Member 2)

- **Actor:** Organiser (`organiser@sqe.test`)
- **Workflow:** Workflow 2
- **Preconditions:** Submissions exist in `submitted` state; Organiser has admin rights.
- **Postconditions:** New states recorded and reflected in public schedule / speaker views.

| Flow Type | Flow Name | Steps & Inputs | Expected System Response & Postcondition Assertion |
|---|---|---|---|
| **Main Flow** | Bulk Acceptance | 1. Organiser selects multiple submissions in list.<br>2. Executes bulk accept action. | 1. Confirmation: "All selected proposals accepted".<br>2. Read back: all selected in `accepted` state. |
| **Alt Flow 1** | Change State from Accepted to Rejected | 1. Organiser opens accepted proposal.<br>2. Changes state to rejected. | 1. State transitions to `rejected`.<br>2. Slot unallocated. |
| **Alt Flow 2** | Repeated State Action Idempotency | 1. Call accept action on proposal already accepted. | 1. HTTP 200 no-op.<br>2. No duplicate activity logs or emails. |
| **Exc Flow 1** | Reviewer Denied Bulk Action | 1. Reviewer attempts bulk decision endpoint. | 1. HTTP 403 Forbidden. |
| **Exc Flow 2** | Disallowed State Transition | 1. Direct invalid transition call. | 1. Error returned; state preserved. |
