# AI-use record: Member 3

**Student Name:** Khurram Naveed  
**Roll Number:** 24i-3186  
**Role:** Member 3 — Use cases, usability, accessibility, defensive security, performance, recovery & defect management

| Date | Tool | Purpose | Output Generated | What I Checked, Tested, or Changed |
|---|---|---|---|---|
| 22 Nov 2026 | ChatGPT (OpenAI) | Initial workflow definitions and role descriptions | `docs/workflows.md` drafts | Checked against pretalx documentation and seed accounts; validated against Workflow 1 and Workflow 2 requirements. |
| 28 Nov 2026 | Claude / Antigravity | Usability, accessibility & defensive security assessment | `tests/team/e2e/usability/*`, `tests/team/security/*`, `docs/attack-surface.md`, `docs/access-matrix.md`, `docs/accessibility-findings.md`, `docs/security-findings.md`, `reports/axe/*`, `reports/lighthouse/*`, `reports/pip-audit.json` | Executed Playwright and Axe scans locally; confirmed contrast improvements in `submission-accessibility.css`; checked ZAP passive review against cookie attributes. |
| 29 Nov 2026 | Antigravity Agent | Performance benchmarking, recovery testing, defect management, RCAs & Pareto analysis | `tests/team/perf/k6-script.js`, `reports/perf/k6-*.json`, `docs/perf-targets.md`, `docs/perf-results.md`, `tests/team/perf/test_recovery.py`, `docs/rca-1.md`, `docs/rca-2.md`, `reports/pareto-data.csv`, `reports/pareto.png`, `docs/defect-summary.md`, `docs/use-cases.md`, GitHub Issues #15-#20 and labels | Verified k6 p95 response times under 1 and 5 VUs across four 60s runs; automated atomic rollback and recovery in `test_recovery.py` with zero duplicate records; verified 5 Whys and fishbone diagrams; validated Pareto 80/20 findings. |
