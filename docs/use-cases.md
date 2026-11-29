# Member 3 use-case specification

System: Pretalx submission and review management. The workflows share one submission record and its state.

> Scope note: this file specifies Member 3's two required use cases. The brief asks for six use cases across all three members. Members 1 and 2 must author their own two use cases; their work is not attributed to Member 3 here.

## UC-M3-01 — Speaker submits a talk proposal

| Field | Specification |
|---|---|
| Primary actor | Speaker |
| Preconditions | Event exists; CfP is open; speaker is authenticated; required event fields are configured |
| Trigger | Speaker selects the option to submit a proposal |
| Main success flow | 1. Open the event CfP. 2. Open the submission form. 3. Enter a valid title, abstract and required speaker details. 4. Submit. 5. Application validates and stores the proposal. 6. Confirmation is displayed. |
| Postconditions | Exactly one submission is stored for the request; its initial state is `submitted`; the speaker can see the saved proposal. |

### Alternative flows

| ID | Condition and steps | Expected result |
|---|---|---|
| A1 | Speaker adds an optional co-speaker before submitting | Proposal is saved with both speakers; state is `submitted` |
| A2 | Speaker saves a valid proposal using the form's available draft/save path, then returns and submits it | Draft remains available before submission; final submit creates/updates the intended record and shows confirmation |

### Exception flows

| ID | Condition and steps | Expected result |
|---|---|---|
| E1 | Speaker submits with a required field missing or an over-limit value | Submission is rejected; field-level message identifies the field and constraint; no submitted record is created |
| E2 | CfP closes before the speaker submits | Submission is rejected; the application explains that submissions are closed; no new submitted record is created |

### Automation and evidence mapping

- Primary workflow: `tests/team/e2e/speaker-workflow.spec.ts`.
- Usability/business-rule workflow: `tests/team/e2e/usability/speaker-usability.spec.ts`.
- Evidence must include the displayed confirmation/error and a read-back of the persisted submission state. A test file existing is not proof it passed; use the linked GitHub Actions run and its Playwright report for execution evidence.
- A1/A2/E1/E2 require explicit assertions in the test suite before this use case can be marked fully automated. Do not infer coverage from the happy-path test.

## UC-M3-02 — Organiser reviews and changes a proposal decision

| Field | Specification |
|---|---|
| Primary actor | Organiser |
| Preconditions | Proposal exists in `submitted` state; organiser is authenticated for the event; review/decision phase is configured |
| Trigger | Organiser opens a proposal and chooses an outcome |
| Main success flow | 1. Open event submissions. 2. Select the proposal. 3. Inspect its details. 4. Choose accept or reject. 5. Confirm the decision. 6. Application stores and displays the new state. |
| Postconditions | The same submission record has the selected terminal decision state; the updated state is visible on the organiser's submission view. |

### Alternative flows

| ID | Condition and steps | Expected result |
|---|---|---|
| A1 | Organiser accepts the proposal | State changes to `accepted`; confirmation and updated state are displayed |
| A2 | Organiser rejects the proposal | State changes to `rejected`; confirmation and updated state are displayed |

### Exception flows

| ID | Condition and steps | Expected result |
|---|---|---|
| E1 | Speaker or reviewer without organiser decision permission attempts to open the organiser decision route | Request is denied (expected 403/404 according to Pretalx route policy); state remains unchanged |
| E2 | Organiser attempts a decision for a proposal that is no longer in a decision-eligible state | Transition is rejected; an explanatory validation response is shown; persisted state remains unchanged |

### Automation and evidence mapping

- Organiser workflow: `tests/team/e2e/organiser-workflow.spec.ts`.
- Reviewer access-control checks: `tests/team/security/role-access.spec.ts`.
- Every decision path must assert the visible confirmation and read back the stored state. The current access test covers role decisions; it does not by itself prove the accept/reject postcondition.
- A1/A2/E1/E2 require explicit assertions in the test suite before this use case can be marked fully automated.

## Cross-member use-case handoff

The assignment requires six total use cases: two per member. This document records the two owned by Member 3. Members 1 and 2 must add their own use cases to the same template and own their commits. Member 3's review checklist for each additional use case is:

1. Actor, preconditions and trigger are explicit.
2. Main flow identifies user action and system response.
3. At least two alternative and two exception flows are specified.
4. Each flow has a visible-result assertion and a persisted-state postcondition.
5. The test is headless, deterministic, resettable and stored under `tests/team/e2e/`.

## Execution status

The workflow specifications and automation files are present in the branch. Fresh execution evidence is tracked separately in `docs/member3-completion-status.md`; do not mark any flow passed without a current successful run and its report artifact.
