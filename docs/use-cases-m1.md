# Member 1 Use Case Specifications (T1.6)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Owner:** Jehangir Ahmed (24i-3143, Member 1)  
**Framework:** Playwright & API Postcondition Verification

---

## Use Case UC-M1a: Reviewer Evaluates and Scores a Submission

- **Actor:** Reviewer (`reviewer@sqe.test`)
- **Workflow:** Workflow 2 (Review and Decision Management)
- **Preconditions:**
  1. Event `sqe-conf` exists and is active.
  2. Active review phase exists with `can_review = True`.
  3. A proposal exists in `state = "submitted"`.
  4. The reviewer is authenticated and assigned review permissions.
- **Postconditions:**
  1. A `Review` record is persisted linked to the submission and reviewer.
  2. The review score and text are read back and match the submitted values.
  3. The submission remains in `submitted` state (ready for organiser acceptance).

### Flow Table

| Flow Type | Flow Name | Steps & Inputs | Expected System Response & Postcondition Assertion |
|---|---|---|---|
| **Main Flow** | Standard Scoring & Feedback | 1. Reviewer navigates to `/orga/event/sqe-conf/reviews/`.<br>2. Opens proposal.<br>3. Enters score = 10, text = "Strong proposal with clear methodology."<br>4. Submits review. | 1. Confirmation message: "Review saved successfully".<br>2. Read back review: score == 10.<br>3. Submission state remains `submitted`. |
| **Alternative Flow 1** | Score Submission Without Optional Comment | 1. Reviewer opens unreviewed proposal.<br>2. Leaves text comment empty.<br>3. Selects score = 5 and submits. | 1. Review is accepted.<br>2. Read back: score == 5, comment is empty string.<br>3. No validation error. |
| **Alternative Flow 2** | Update Existing Review Before Deadline | 1. Reviewer opens previously scored proposal.<br>2. Updates score from 5 to 8.<br>3. Appends comment.<br>4. Saves review. | 1. Review is updated in-place (no duplicate review created).<br>2. Total reviews for reviewer on this submission remains 1. |
| **Exception Flow 1** | Review Attempt While Review Phase Closed | 1. Organiser closes review phase (`can_review = False`).<br>2. Reviewer attempts to submit review via UI/API. | 1. HTTP 403 Forbidden or error: "Reviews are currently closed".<br>2. No review record is persisted. |
| **Exception Flow 2** | Duplicate Review Submission | 1. Reviewer sends repeated review creation request for the same submission. | 1. HTTP 400 Bad Request: "You have already reviewed this submission."<br>2. Exactly 1 review record persists. |

---

## Use Case UC-M1b: Speaker Confirms an Accepted Talk

- **Actor:** Speaker (`speaker@sqe.test`)
- **Workflow:** Workflow 1 & 2 Intersection (State Confirmation)
- **Preconditions:**
  1. Event `sqe-conf` exists.
  2. Submission exists in `state = "accepted"`.
  3. Speaker is authenticated and is registered as the proposal speaker.
- **Postconditions:**
  1. Submission transitions from `accepted` to `confirmed`.
  2. `Submission.state` is persisted as `confirmed`.
  3. Status badge on speaker dashboard updates to "Confirmed".

### Flow Table

| Flow Type | Flow Name | Steps & Inputs | Expected System Response & Postcondition Assertion |
|---|---|---|---|
| **Main Flow** | Speaker Confirms Proposal | 1. Speaker logs in and navigates to `/sqe-conf/me/submissions/<code>/`.<br>2. Observes proposal status "Accepted".<br>3. Clicks "Confirm attendance". | 1. Confirmation banner displayed.<br>2. Stored state transitions: `state == "confirmed"`.<br>3. TalkSlot state verified. |
| **Alternative Flow 1** | Speaker Confirms and Updates Bio | 1. Speaker opens confirmation page.<br>2. Clicks "Confirm" and updates speaker bio in profile.<br>3. Saves changes. | 1. Submission `state == "confirmed"`.<br>2. Profile bio updated and persisted. |
| **Alternative Flow 2** | Speaker Declines / Withdraws Accepted Proposal | 1. Speaker opens accepted proposal.<br>2. Instead of confirming, clicks "Withdraw proposal".<br>3. Confirms withdrawal dialog. | 1. Submission transitions to `withdrawn`.<br>2. `is_featured` cleared to False.<br>3. Stored state == `withdrawn`. |
| **Exception Flow 1** | Confirmation Attempt on Non-Accepted Proposal | 1. Proposal is in `submitted` or `rejected` state.<br>2. Caller attempts to POST confirmation action. | 1. Error: "Proposal cannot be confirmed in its current state".<br>2. State remains unchanged. |
| **Exception Flow 2** | Unauthorized Confirmation by Non-Owner | 1. Another authenticated user attempts to confirm the speaker's proposal. | 1. HTTP 403 Forbidden / Access Denied.<br>2. Proposal state remains untouched. |
