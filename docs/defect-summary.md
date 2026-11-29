# Member 3 defect summary

## Current register

The current register contains three evidence-backed API observations transferred from Member 1/Member 2 source records. Member 3 has not independently reproduced them; all remain open pending owner triage and regression verification.

| Defect | Severity | Priority | Category | Requirement | Risk | Status |
|---|---|---|---|---|---|---|
| WKN-API-01 — invalid submission transition accepted by API | High | P1 | State machine | REQ-06 | PR-02 | Open; reproduction pending |
| WKN-API-02 — unauthenticated state-change request returns 404 rather than 401 | Medium | P2 | Authentication | REQ-07 | PR-07 | Open; intent/reproduction pending |
| WKN-API-03 — null/empty abstract and unbounded text fields accepted | Medium | P2 | Input validation | REQ-03 | PR-03 | Open; reproduction pending |

## Triage status

No issue-level triage decision, owner acceptance, fix commit or retest evidence is recorded in the current branch. These are not closed defects. The issue form is provided at `.github/ISSUE_TEMPLATE/defect.yml`; GitHub severity/priority/status/category labels still need to be created in the repository settings because the connected GitHub actions do not expose label creation.

## Root-cause analysis

The register contains one High-severity defect, WKN-API-01, and two Medium-severity findings. The assignment requires two RCAs for major defects. It would be misleading to invent a second Critical/High defect or a verified root cause for findings not independently reproduced. The first RCA can only be completed after an API owner reproduces the transition, confirms the expected state-transition policy and supplies implementation-level evidence. A second major RCA is blocked until a second qualifying major defect is confirmed.

## Pareto snapshot

The current register has one observation in each of three categories (State machine, Authentication, Input validation). The CSV/SVG under `reports/defects/` show this distribution. With only three unverified observations, the chart is descriptive only and must not be treated as a statistically stable priority ranking.

## Required next actions

1. Reproduce each observation against the pinned baseline and save request/response evidence.
2. Open or link a GitHub Issue for each confirmed defect; apply severity, priority, status and category labels.
3. Hold triage with the API owner; record fix/defer/reject and owner on each issue.
4. For each confirmed Critical/High defect, write a five-whys and fishbone RCA with verified cause and corrective/preventive actions.
5. Retest fixes and update status, reopen rate and requirement/risk traceability.
