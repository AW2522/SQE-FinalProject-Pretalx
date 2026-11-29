# Member 3 — Workflow Definitions

## Project information

| Item | Value |
|---|---|
| System under test | Pretalx |
| Repository | https://github.com/AW2522/SQE-FinalProject-Pretalx |
| Module | Submission and review management |
| Baseline commit | `887525d8d3939172a4f3a52b3c8a48148608898a` |
| Licence | AGPL-3.0-only with additional terms |
| Shared record | Submission and its state |

## Workflow 1 — Speaker submits a talk proposal

**Actor:** Speaker

**Starting conditions:**
- The event exists and is publicly accessible.
- The Call for Papers (CfP) is open.
- The speaker has an account and can access the submission form.

**Trigger:** The speaker completes and submits a talk proposal.

**Main flow:**
1. The speaker opens the event's CfP page.
2. The speaker accesses the submission form.
3. The speaker enters the required proposal information.
4. The speaker submits the proposal.
5. Pretalx processes and stores the submission.
6. The application displays the submission result.

**Expected outcome:**
- A submission record is created.
- Its initial state is `submitted`.
- The speaker receives confirmation through the application.

**Shared record:** The submission and its state.

## Workflow 2 — Organiser reviews and changes a submission's state

**Actor:** Organiser

**Supporting role:** Reviewer

**Starting conditions:**
- A speaker has already submitted a proposal.
- The submission exists in the system with state `submitted`.
- The organiser is authenticated and has permission to change submissions.

**Trigger:** The organiser reviews a submitted proposal and decides to accept or reject it.

**Main flow:**
1. The organiser opens the event's submission management area.
2. The organiser selects a submitted proposal.
3. The organiser reviews its information.
4. The organiser chooses to accept or reject the proposal.
5. Pretalx processes the requested state change.
6. The application displays the updated submission state.

**Expected outcomes:**
- If accepted, the submission state becomes `accepted`.
- If rejected, the submission state becomes `rejected`.
- The updated state is stored and visible in the application.

**Permission note:** The baseline seed configuration gives organisers permission to change submissions but does not give reviewers that permission. The reviewer can participate in reviewing but cannot perform the state-changing action under this configuration.

**Shared record:** The same submission created in Workflow 1 and its state.

## Relationship between the workflows

Workflow 1 creates the submission record in the `submitted` state.

Workflow 2 uses that same record and changes its state to `accepted` or `rejected`.

The submission is the shared record connecting both workflows.

## Synthetic test accounts

| Role | Email | Permission |
|---|---|---|
| Speaker | `speaker@sqe.test` | Submit proposals |
| Reviewer | `reviewer@sqe.test` | Review proposals; cannot change submission state |
| Organiser | `organiser@sqe.test` | Change submission state |
| Admin | `admin@sqe.test` | Administrator |

**Synthetic account password:** `SqeTest-2026!`

Accounts and deterministic reviewer test proposals are created by the `scripts/seed_data.py` seed process. The seed creates proposal `AZQBYH` assigned to the reviewer and proposal `UNASGN` not assigned to the reviewer, and configures an active assignment-only review phase for repeatable access-control tests.

## Verification status

These workflow definitions are based on the assignment requirements and the team's existing setup and API gate documentation.

Local end-to-end execution and independent verification of the expected outcomes remain pending.

The project registration in the shared Google Sheet and its screenshot must be maintained separately.