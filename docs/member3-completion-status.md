# Member 3 Completion and Evidence Status

This tracker distinguishes repository implementation from evidence that still requires execution or team input. A file or workflow being present is not proof that a test has passed.

| Task | Current repository work | Status | Remaining acceptance evidence |
|---|---|---|---|
| T3.1 Workflow definitions and test-account setup | Workflow definitions and synthetic seed accounts are present | Implemented; verify shared-sheet registration separately | Screenshot or record of the shared sheet registration |
| T3.2 Playwright framework and workflows | Playwright configuration, speaker, organiser and reviewer workflow specs are present | Implemented; rerun on this branch | Fresh CI run and test report |
| T3.3 Usability and accessibility | Accessibility and usability tests, findings, Axe and Lighthouse reports are present | Partially evidenced | Rerun tests; review remaining Axe violations and compare equivalent Lighthouse pages |
| T3.4 Defensive security | Access matrix, attack-surface review, five role/access tests, pip-audit evidence, ZAP proxy config and passive-scan workflow are present | Partially implemented; ZAP workflow not yet executed here | Successful ZAP passive scan artifact; test unassigned reviewer access; confirm cookie settings in deployment; review official Member 2 risk links and obtain production configuration confirmation |
| T3.5 Performance and recovery | k6 script, target thresholds and results template are present | Test harness implemented; measurements pending | Four measured runs (1 VU x2, 5 VU x2), raw JSON, environment details and recovery evidence |
| T3.6 Defect management | Defect register populated from Member 2's documented live API findings; three desk RCAs and fishbone evidence review; Pareto generator and tests | Evidence-based analysis added; Member 3 independent reproduction and fix verification pending | API-owner triage, regression verification, and second qualifying major RCA only if another Critical/High defect is confirmed |

## Important limitations

- No performance figures are claimed until k6 is executed and raw results are committed.
- No ZAP alert count is claimed until the passive-scan workflow runs and produces artifacts.
- SEC-05 now covers unassigned-reviewer denial, but its result is pending a fresh CI run.
- The current local cookie observation must not be presented as production configuration without checking the deployed environment.
- Member 2's official risk register is now copied to `docs/risk-register.csv`; WKN-API-01/02/03 are linked to PR-02/PR-07/PR-03 and REQ-06/REQ-07/REQ-03.
- Do not invent defects, root causes, Pareto frequencies, risk IDs, or test results to fill evidence gaps.

## Suggested final verification sequence

1. Run the existing Playwright E2E, usability and security suites on a clean disposable CI database.
2. Run the ZAP passive workflow and review all alerts manually.
3. Run four k6 performance workloads and attach raw summary JSON.
4. Review project issues and record only reproducible defects.
5. Complete RCAs for qualifying major defects and generate the Pareto chart from the populated register.
6. Obtain the shared-sheet registration evidence and Member 2 risk register.
7. Open a pull request from this personal repository to the original team repository for review.

## Member 2 source documents consulted

The following artefacts were read from the original repository branch `wadood-member2-deliverables` and used to ground Member 3 traceability: `docs/risk-register.csv`, `docs/api-gate-check.md`, `docs/api-weaknesses.md`, `docs/requirements.md`, `docs/business-rules.md`, `docs/traceability.csv`, and `docs/test-plan.md`. The risk register is copied into this branch at `docs/risk-register.csv`.

## Remaining external/team dependencies

- The original repository's `member3-testing` branch and PR #12 are not writable through the connected GitHub integration (GitHub returns 403 `Resource not accessible by integration`). The new work is committed to the personal fork branch `k-naveed:member3-testing`; it is not yet included in original PR #12. Creating a new PR from the fork to the original repository is also blocked by the same integration permission error.
- The shared registration sheet screenshot/record is not present in the GitHub repository and must be supplied by the team.
- ZAP and Playwright workflows must execute in GitHub Actions; the repository integration has not returned successful run artifacts yet.
- k6 requires an authenticated organiser session cookie and four measured runs; no cookie or performance numbers are committed.
- Only WKN-API-01 meets High defect severity in the evidence currently available. A second major RCA cannot be honestly claimed from the current Member 2 report.


## CI findings and corrective commits (29 November 2026)

The first PR validation run exposed repository-level issues that were corrected on this branch:

- Ruff reported formatting/import/lint issues in the new Pareto and ZAP scripts and their tests. The scripts now use standard logging, the ZAP API client restricts its URL scheme, the Python scripts package is explicit, and the test code follows the repository's lint rules.
- Biome reported formatting differences in the Markdown editor and speaker-search accessibility changes. Those formatting differences were corrected.
- REUSE reported missing metadata on new deliverables. A .reuse/dep5 file now records the documentation/report and source/test licensing; the licensing workflow subsequently passed.
- The source-distribution check reported the newly added SQE files were absent from the sdist. MANIFEST.in now includes the verification deliverables and the new API-mixin test.
- The full Pretalx test matrix reported 7,015 passing tests but failed the strict 100% coverage gate because two existing branches were uncovered: the agenda widget-visibility rule and API-version exception translation. Regression tests were added for both. Those tests have not yet been confirmed by a completed CI run.

A later validation attempt completed the licensing check and frontend lint successfully. Its test and packaging jobs were cancelled when the branch was updated; the code-style job still reported formatting/lint issues at the earlier commit. The fixes above were committed after that run. Do not treat those earlier failures or cancelled jobs as evidence of a passing final build. A fresh complete CI result is still required.


## Follow-up implementation (29 November 2026)

The following additional deliverables were committed after the original tracker snapshot:

- `docs/use-cases.md`: Member 3's two use cases, each with two alternative and two exception flows, plus explicit handoff guidance for Members 1 and 2. The document distinguishes specified flows from flows whose automation assertions still need verification.
- `.github/ISSUE_TEMPLATE/defect.yml`: structured defect intake including environment, reproduction, evidence, severity, priority, status, triage decision, category, requirement and risk.
- `tests/team/perf/test_recovery.py`: database-write failure injection at the submission-state persistence boundary; asserts the submitted state remains persisted after the injected failure, retries after restoring the save operation, and asserts one record with the accepted state.
- `.github/workflows/tests.yml`: runs the Member 3 recovery test in the existing SQLite/PostgreSQL CI matrix.
- `docs/defect-summary.md`: current evidence-backed defect register, triage status and explicit RCA limitations.

These are implementation additions, not pass evidence. The recovery test must pass in the new CI run. The two-major-defect RCA requirement remains blocked because the current evidence supports only one High-severity defect and the observations have not been independently reproduced. GitHub severity/priority/status/category labels still need to be created using repository label administration. The shared-sheet registration screenshot is still external.
