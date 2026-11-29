# Root Cause Analysis — API Weaknesses

**Evidence basis:** Member 2's live API test report in `docs/api-gate-check.md` and `docs/api-weaknesses.md`, on the original team's `wadood-member2-deliverables` branch. These are inherited, documented observations; Member 3 has not independently rerun the probes in this branch.

## RCA-01 — WKN-API-01: Invalid state transition accepted (High; PR-02)

**Observed behaviour:** Member 1's API gate probe submitted `POST .../confirm/` for a proposal in `rejected` state. The API returned HTTP 200 and changed the state to `confirmed`. Member 2 records WKN-API-01 and links it to PR-02 (Critical, score 20).

**Five Whys**
1. Why did a rejected proposal become confirmed? The API accepted the confirm action and persisted the requested state.
2. Why did the API accept the action? The API state-action handler delegates to the domain state setter without enforcing the UI eligibility predicate.
3. Why was the UI predicate not enforced? The server-side state setter has no explicit allowed-transition table, as documented by Member 2.
4. Why can the API bypass the UI guard? The same transition policy is not enforced at the shared domain boundary for every caller.
5. Why is this a systemic defect? State-transition invariants are split between UI/rules checks and the domain mutation path rather than being centrally enforced.

**Root cause (documented source analysis):** Missing server-side allowed-transition validation in the domain state-change path. The API handler calls `set_submission_state` without applying the `can_be_confirmed` guard.

**Impact:** Invalid workflow state can be persisted through the API, undermining the submission lifecycle and downstream workflow assumptions.

**Corrective action:** Define an explicit transition map in the domain layer; reject disallowed transitions with a domain exception mapped to HTTP 400; add API tests for every disallowed transition and verify state read-back is unchanged.

**Verification required:** Rerun the rejected-to-confirmed probe and complete state-transition matrix after a fix. No fix or closure is claimed here.

**Evidence:** `docs/api-gate-check.md`; `docs/api-weaknesses.md`; `docs/business-rules.md`; risk `PR-02`; requirement `REQ-06`.

## RCA-02 — WKN-API-02: Unauthenticated request returns 404 (Medium; PR-07)

**Observed behaviour:** Member 1's API gate check records an unauthenticated POST to a submission state action returning HTTP 404 ("No Submission matches the given query") rather than HTTP 401. Member 2 records WKN-API-02 and links it to PR-07.

**Five Whys**
1. Why did the unauthenticated request return 404? The requested submission was not present in the anonymous caller's filtered queryset.
2. Why was it filtered before authentication rejection? The view's object lookup operates on a user-filtered queryset.
3. Why did object lookup happen before an authentication response? The mutating detail action does not enforce authentication before retrieving the object.
4. Why does this affect the observable response? Django raises Http404 during object lookup before the caller reaches the expected authentication failure.
5. Why is this a security concern? The endpoint's authentication contract is inconsistent and can obscure whether a resource exists; the risk register tracks information disclosure/unauthenticated response behaviour.

**Root cause (documented source analysis):** Authentication is not enforced before the user-filtered object lookup in `SubmissionViewSet.get_queryset()` / the mutating detail action path.

**Impact:** Inconsistent 404/401 semantics and avoidable ambiguity in the API authentication boundary. The recorded result is not evidence of unauthorised mutation.

**Corrective action:** Enforce `IsAuthenticated` before object lookup on mutating detail actions, then test missing, invalid and valid tokens with read-back to confirm no mutation.

**Verification required:** Rerun anonymous, invalid-token and authorised requests after a fix. No fix or closure is claimed here.

**Evidence:** `docs/api-gate-check.md`; `docs/api-weaknesses.md`; risk `PR-07`; requirement `REQ-07`.

## RCA-03 — WKN-API-03: Abstract validation bypass (Medium; PR-03)

**Observed behaviour:** Member 2 records that `abstract: null` or `abstract: ""` is accepted with HTTP 201 even though omitting the abstract field returns HTTP 400 when `require_abstract=True`. The report also identifies unbounded text fields and duration.

**Five Whys**
1. Why can a required abstract be empty? The serializer accepts explicit null/blank values.
2. Why does it accept them? The serializer field does not disallow blank or null values for the conditional required-field case.
3. Why is the conditional CfP rule bypassed? Field presence/requiredness is not equivalent to non-empty content validation.
4. Why are other text constraints affected? Model Markdown fields have no maximum length and duration has no upper bound in the reviewed implementation.
5. Why does the API contract fail? Conditional business constraints are not fully represented in serializer-level validation and field bounds.

**Root cause (documented source analysis):** Incomplete serializer validation for conditional required fields, combined with missing maximum bounds on selected fields.

**Impact:** Invalid or excessively large submission content may be persisted, contrary to REQ-03 and the PR-03 input-validation risk.

**Corrective action:** Reject blank and null abstracts when required; introduce agreed field/duration limits; add boundary and null/blank API tests.

**Verification required:** Rerun generated EP/BVA tests and confirm rejected payloads create no records. No fix or closure is claimed here.

**Evidence:** `docs/api-weaknesses.md`; `docs/business-rules.md`; risk `PR-03`; requirement `REQ-03`.

## RCA limitations

These analyses use root causes documented by Member 2 and source references in the shared project artefacts. They are evidence-based desk RCAs, not independent reproductions by Member 3. Defects remain open pending owner review and fix verification. Only WKN-API-01 is High severity; WKN-API-02 and WKN-API-03 are Medium and are not relabelled as major.

## Fishbone evidence review

The categories below separate evidence in Member 2's source report from factors for which no evidence was supplied. "Not evidenced" means no conclusion is drawn; it is not an assertion that the factor played no role.

| Fishbone category | WKN-API-01 | WKN-API-02 | WKN-API-03 |
|---|---|---|---|
| People | Not evidenced | Not evidenced | Not evidenced |
| Process | Transition invariants are not enforced at the shared domain mutation boundary | Authentication is not enforced before object lookup on the mutating action path | Conditional required-field validation is incomplete at the serializer boundary |
| Technology | Domain state setter has no allowed-transition map; API action calls it directly | User-filtered queryset lookup can raise 404 before authentication rejection | Serializer permits blank/null values; selected model fields lack agreed upper bounds |
| Environment | Not evidenced | Not evidenced | Not evidenced |
| Measurement | Gate probe recorded rejected → confirmed returning HTTP 200 | Gate probe recorded anonymous request returning HTTP 404 | API weakness report records null/empty abstract accepted with HTTP 201 |
| Requirements | REQ-06 / BR-03 require valid state changes; PR-02 is Critical | REQ-07 / BR-04 require role/auth enforcement; PR-07 is High | REQ-03 / BR-01 require field validation; PR-03 is High |

## Major-RCA acceptance note

The documented severity scale classifies only WKN-API-01 as High among these three defects. WKN-API-02 and WKN-API-03 are Medium in Member 2's weakness report. Therefore, this evidence supports one major (High) RCA and two additional medium-severity RCAs; it does not support claiming two major defects. A second major RCA requires a separately confirmed Critical/High defect from the project team.
