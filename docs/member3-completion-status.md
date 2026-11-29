# Member 3 Completion and Evidence Status

This tracker distinguishes repository implementation from evidence that still requires execution or team input. A file or workflow being present is not proof that a test has passed.

| Task | Current repository work | Status | Remaining acceptance evidence |
|---|---|---|---|
| T3.1 Workflow definitions and test-account setup | Workflow definitions and synthetic seed accounts are present | Implemented; verify shared-sheet registration separately | Screenshot or record of the shared sheet registration |
| T3.2 Playwright framework and workflows | Playwright configuration, speaker, organiser and reviewer workflow specs are present | Implemented; rerun on this branch | Fresh CI run and test report |
| T3.3 Usability and accessibility | Accessibility and usability tests, findings, Axe and Lighthouse reports are present | Partially evidenced | Rerun tests; review remaining Axe violations and compare equivalent Lighthouse pages |
| T3.4 Defensive security | Access matrix, attack-surface review, four role/access tests, pip-audit evidence, ZAP proxy config and passive-scan workflow are present | Partially implemented; ZAP workflow not yet executed here | Successful ZAP passive scan artifact; test unassigned reviewer access; confirm cookie settings in deployment; obtain Member 2 risk IDs |
| T3.5 Performance and recovery | k6 script, target thresholds and results template are present | Test harness implemented; measurements pending | Four measured runs (1 VU x2, 5 VU x2), raw JSON, environment details and recovery evidence |
| T3.6 Defect management | Defect triage process, blank register, RCA template, Pareto generator and generator tests are present | Process/tooling implemented; project-specific analysis pending | Actual issue/defect records, two evidence-backed major RCAs if two qualifying defects exist, generated Pareto from real records, requirement and risk traceability |

## Important limitations

- No performance figures are claimed until k6 is executed and raw results are committed.
- No ZAP alert count is claimed until the passive-scan workflow runs and produces artifacts.
- The existing four Playwright security tests do not include an unassigned-reviewer denial test.
- The current local cookie observation must not be presented as production configuration without checking the deployed environment.
- The risk register and Member 2 risk IDs were not available in this repository snapshot.
- Do not invent defects, root causes, Pareto frequencies, risk IDs, or test results to fill evidence gaps.

## Suggested final verification sequence

1. Run the existing Playwright E2E, usability and security suites on a clean disposable CI database.
2. Run the ZAP passive workflow and review all alerts manually.
3. Run four k6 performance workloads and attach raw summary JSON.
4. Review project issues and record only reproducible defects.
5. Complete RCAs for qualifying major defects and generate the Pareto chart from the populated register.
6. Obtain the shared-sheet registration evidence and Member 2 risk register.
7. Open a pull request from this personal repository to the original team repository for review.
