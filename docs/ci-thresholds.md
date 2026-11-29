# CI Quality Gate Thresholds & Policy (T1.5)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Owner:** Jehangir Ahmed (24i-3143, Member 1)

---

## 1. Quality Gate Philosophy & No Escape Hatches Rule

In accordance with Section T1.5 of the SE3002 project brief:
- **No escape hatches:** `continue-on-error: true`, `|| true` on core test runs, and manual bypasses are forbidden for required gates.
- **Fail-closed:** Pull requests must pass all required gates before merging into `main`.
- **Reproducibility:** Pipeline steps execute headless via the exact commands documented in `SETUP.md` (`scripts/install.sh`, `scripts/reset.sh`, `scripts/start.sh`).

---

## 2. Defined Gate Thresholds

| Area | Tool | Threshold | Rationale |
|---|---|---|---|
| **Scoped Business Logic Statement Coverage** | `coverage.py` | **100%** | Scoped strictly to the 4 business rules and agreed submission/review domain logic (`src/pretalx/submission/`). Full path execution ensures no untested lines. |
| **Scoped Business Logic Branch Coverage** | `coverage.py` (`--cov-branch`) | **100%** | Derived from MCC and MC/DC analysis on critical decision predicates (`rules.py:51`, `rules.py:135`). Every branch condition must independently affect outcomes. |
| **Mutation Score** | `mutmut` + Custom Operators | **>= 80%** | Baseline mutation score for unit rules with all killable mutants killed. Surviving mutants must be classified as equivalent or justifiable. |
| **API & Contract Coverage** | `pytest` + `requests` | **100% (9/9 REQs)** | All documented endpoints, EP classes, and 3-point BVA values generated from `api/openapi.yaml` must pass with 0 unexpected HTTP errors. |
| **SonarQube Quality Gate** | SonarQube Scanner | **0 New Bugs, 0 Vulnerabilities, 0 Security Hotspots unreviewed** | New code must introduce zero new defects or vulnerabilities, and maintain maintainability rating **A**. |
| **Usability & Accessibility (E2E)** | `axe-core` + Playwright | **0 Critical/Serious new accessibility regressions** | Keyboard navigation and form submissions must pass without blocking violations. |

---

## 3. Workflow Trigger Configuration

- The workflow triggers on:
  - `push` to `main`
  - `pull_request` targeting `main`
- Concurrency controls prevent redundant pipeline runs by canceling in-progress runs when a new commit is pushed to an active branch.
