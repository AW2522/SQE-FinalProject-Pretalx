# AI-use record: Member 1

**Student Name:** Jehangir Ahmed  
**Roll Number:** 24i-3143  
**Section:** SE-C  
**Role:** Member 1 — Static analysis, white-box unit testing, mutation, CI quality gate, repo baseline & release management

| Date | Tool | Purpose | Output Generated | What I Checked, Tested, or Changed |
|---|---|---|---|---|
| 22 Nov 2026 | Claude / Antigravity | Baseline setup for pretalx: scripts, seed data, initial docs | `scripts/install.sh`, `start.sh`, `seed.sh`, `reset.sh`, `_env.sh`, `seed_data.py`, `docs/BASELINE.md`, `docs/SETUP.md`, `docs/TOOL_VERSIONS.md`, `docs/api-gate-check.md`, `docs/scope-proposal.md` | Verified commit hash `887525d` against upstream; corrected license from Apache-2.0 to AGPL-3.0-only; executed seed and reset scripts locally. |
| 26 Nov 2026 | Antigravity Agent | Repository setup, tagging, and initial push | Git baseline repository initialization, folder layout, `baseline-v1` tag, remote push to `AW2522/SQE-FinalProject-Pretalx` | Verified all subfolders created with `.gitkeep`; accepted collaborator invitation; verified remote branch `main` and tag `baseline-v1` on GitHub. |
| 29 Nov 2026 | Antigravity Agent | CI fix, PR review, GQM metrics, white-box unit tests, mutation testing, exit criteria, use cases, completion report | `.github/workflows/ci.yml`, `docs/ci-thresholds.md`, `docs/static-analysis.md`, `reports/sonar/sonar-report.json`, `tests/team/unit/*`, `docs/mcc-mcdc.md`, `docs/uncovered-justification.md`, `tools/mutation/run_custom_mutations.py`, `reports/mutation/*`, `docs/surviving-mutants.md`, `docs/exit-criteria.md`, `docs/gqm-metrics.md`, `docs/use-cases-m1.md`, `tests/team/e2e/test_uc_m1a.py`, `test_uc_m1b.py`, `docs/test-completion-report.md` | Diagnosed upstream CI failure; removed upstream workflows; verified unit test assertions and MC/DC independence pairs; reviewed and merged PR #11 and PR #12; checked all numbers in GQM and completion report against traceability matrix. |
