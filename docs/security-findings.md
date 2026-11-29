# Pretalx Security Findings Report

## 1. Assessment Overview

**Project:** Pretalx  
**Assessment area:** Member 3 – T3.4 Defensive Security  
**Environment:** Local development instance with synthetic test accounts  
**Assessment methods:** Playwright access-control tests, source-code inspection, Django settings inspection and pip-audit.

The assessment focuses on authentication, authorisation, API access, session configuration and Python dependency vulnerabilities.

## 2. Summary of Results

| Assessment | Result |
|---|---|
| Playwright access-control tests | 4 passed in the recorded earlier run |
| API authentication and permission review | Controls identified |
| Session and CSRF cookie review | Local development configuration inspected |
| Python dependency audit | 142 packages audited; 0 known vulnerabilities |
| Skipped dependency | Pretalx 2026.3.0.dev0 |
| OWASP ZAP passive scan | Workflow and proxy configuration added; scan execution and report pending |

## 3. Findings and Verified Controls

### SEC-F01 — Session Cookie Secure Attribute

**Risk linkage:** PR-07 (security assurance context; this local cookie observation is not itself the API information-leak finding).

**Component:** Django session configuration

**Observation:** The inspected local Django settings returned:

| Setting | Observed value |
|---|---|
| SESSION_COOKIE_HTTPONLY | True |
| SESSION_COOKIE_SECURE | False |
| SESSION_COOKIE_SAMESITE | Lax |
| CSRF_COOKIE_SECURE | True |
| CSRF_COOKIE_SAMESITE | Lax |

**Impact:** HttpOnly helps prevent client-side JavaScript from reading the session cookie. SameSite=Lax provides some cross-site request protection. SESSION_COOKIE_SECURE=False means the session cookie is not restricted to HTTPS by this setting.

**Recommended correction:** Enable SESSION_COOKIE_SECURE=True in production deployments served over HTTPS. Confirm the value against the actual deployment configuration.

**Assessment:** Local configuration observation; not evidence of an exploited vulnerability or production misconfiguration.

### SEC-F02 — API Upload Authentication

**Risk linkage:** PR-01 (role/authorization control).

**Component:** POST /api/upload/

**Observation:** The upload endpoint uses IsAuthenticated and checks whether the API token has at least one write permission.

**Evidence:** src/pretalx/api/views/upload.py; Playwright test SEC-01; anonymous request denied with HTTP 401 or 403 in the recorded run.

**Impact:** These controls help prevent anonymous users and tokens without write permissions from uploading files through this endpoint.

**Recommended correction:** Retain authentication and write-permission checks. Continue testing endpoint permissions when upload functionality changes.

**Assessment:** Verified defensive control for the tested anonymous request. No malicious-file upload testing was performed.

### SEC-F03 — Speaker Access to Organiser Submission Management

**Risk linkage:** PR-01 (role/authorization control).

**Component:** Organiser submission-management route

**Observation:** A speaker account was denied access to the organiser submission-management page.

**Evidence:** Playwright test SEC-02; expected HTTP 404; test passed in the recorded run.

**Assessment:** Verified access-control decision for the tested route.

### SEC-F04 — Organiser Access to Submission Management

**Risk linkage:** PR-01 (role/authorization control).

**Component:** Organiser submission-management route

**Observation:** An authorised organiser successfully accessed submission management.

**Evidence:** Playwright test SEC-03; expected HTTP 200; test passed in the recorded run.

**Assessment:** Verified allowed access decision.

### SEC-F05 — Reviewer Access to Assigned Proposal

**Risk linkage:** PR-01 (reviewer authorization and assignment boundaries).

**Component:** Reviewer proposal review page

**Observation:** An authorised reviewer accessed assigned proposal AZQBYH and the review control was visible.

**Evidence:** Playwright test SEC-04; expected HTTP 200 and visible review control; test passed in the recorded run.

**Impact:** The assigned-proposal test confirms allowed access. A separate SEC-05 test now targets the unassigned proposal.

**Additional verification:** SEC-05 now attempts to open the deterministic unassigned proposal `UNASGN` during an active assignment-only review phase and expects HTTP 403 or 404. The test and fixture are committed; execution remains pending.

**Assessment:** Assigned-proposal access passed in the earlier run. Unassigned-proposal denial is implemented in SEC-05 but awaits a fresh CI result.

### SEC-F06 — Python Dependency Audit

**Risk linkage:** No dedicated dependency-vulnerability row exists in the current Member 2 risk register; this is recorded as an assurance control, not forced into an unrelated risk.

**Component:** Python project dependencies

**Observation:** reports/pip-audit.json records 142 packages with versions successfully audited, 0 known vulnerabilities among those audited packages, and one skipped package: Pretalx 2026.3.0.dev0.

The local Pretalx development version was skipped because it could not be found on PyPI.

**Impact:** No known vulnerabilities were reported for the 142 audited packages. The skipped local Pretalx package is outside the coverage of this audit result.

**Recommended correction:** Retain the audit report and repeat dependency checks as part of maintenance. Assess the local Pretalx source and its dependencies separately where applicable.

**Assessment:** No known vulnerabilities found in the successfully audited packages; one package excluded.

### SEC-F07 — OWASP ZAP Passive Assessment

**Risk linkage:** PR-07 (security / information disclosure assurance).

**Component:** Web application and browser-facing workflows

**Observation:** The assessment machine did not have Java or ZAP installed, so a local passive scan was not completed. A GitHub Actions workflow and Playwright proxy configuration have now been added to run the speaker and organiser workflows through the official ZAP stable container in passive-only mode.

**Evidence/configuration:**
- .github/workflows/zap-passive.yml
- playwright.zap.config.ts
- scripts/collect_zap_passive.py

**Impact:** The automation is configured, but no ZAP alert count or scan result can be claimed until the workflow executes successfully and the report artifact is reviewed.

**Recommended correction:** Run the ZAP Passive Security Scan workflow, review the generated alerts, and retain reports/zap/report.html, alerts.json and summary.json.

**Assessment:** Workflow implementation added; scan execution and findings remain pending.

## 4. Overall Conclusion

Four Playwright access-control tests passed in the earlier recorded run. A fifth test (SEC-05) has since been added for denial of an unassigned reviewer proposal, with deterministic assigned/unassigned synthetic proposal records in the seed script. SEC-05 has not yet been executed in a fresh CI run. Source-code inspection identified API authentication, token permission, reviewer assignment and organiser access controls.

The local Django cookie settings were inspected. The session cookie has HttpOnly=True and SameSite=Lax, while SESSION_COOKIE_SECURE=False in the inspected local configuration. Production configuration still requires confirmation.

The dependency audit found no known vulnerabilities among 142 audited packages. The local Pretalx development package was skipped.

A ZAP passive-scan workflow and proxy configuration have been added, but the workflow has not yet produced a verified report. The SEC-05 unassigned-reviewer denial test requires a fresh CI execution.

The assessment is partially complete. SEC-05 is implemented but awaits execution. The ZAP workflow is implemented but awaits a generated and reviewed report. Production cookie configuration still requires deployment confirmation.

## 5. Evidence Index

| Evidence | Location |
|---|---|
| Access-control tests | tests/team/security/ |
| Playwright configuration | playwright.security.config.ts |
| ZAP Playwright configuration | playwright.zap.config.ts |
| ZAP workflow | .github/workflows/zap-passive.yml |
| ZAP report collector | scripts/collect_zap_passive.py |
| Access matrix | docs/access-matrix.md |
| Attack-surface assessment | docs/attack-surface.md |
| Dependency audit | reports/pip-audit.json |
| Playwright HTML report | reports/playwright/security-html/ (recorded earlier run) |
| ZAP passive report | reports/zap/ (pending workflow execution)

## 6. ZAP Alert Triage and Remediation Record

The passive scan must be reviewed from the generated `reports/zap/alerts.json`
and `reports/zap/report.html`. Until those files are produced by a successful
workflow run, no alert, false-positive, or vulnerability count is asserted.

For each alert, record the ZAP plugin ID, alert name, risk, confidence,
affected URL and parameter, evidence, affected component, and the reviewer
decision.

### Classification rules

- **Genuine finding:** the request/response evidence demonstrates the reported
  weakness in the tested application and the affected behavior is not an
  intentional, documented control.
- **False positive:** the alert is contradicted by the captured evidence, or
  the flagged behavior is a scanner misinterpretation. Record the evidence and
  reason; do not dismiss an alert solely because it is informational.
- **Needs validation:** evidence is insufficient to confirm or dismiss the
  alert. Keep it open pending manual reproduction.

### Severity and remediation

Use ZAP's risk as the initial severity signal, then confirm business impact
and exploitability before assigning the final project severity.

| ZAP risk | Initial project severity | Required handling |
|---|---|---|
| High | Critical/High pending impact review | Reproduce promptly, identify affected code/configuration, remediate and retest |
| Medium | Medium | Validate exploitability, document impact, remediate or justify acceptance |
| Low | Low | Review configuration and exposure; fix where practical |
| Informational | Informational | Record useful hardening guidance; do not call it a vulnerability without evidence |

For each genuine finding, document: root cause, affected endpoint/component,
reproduction evidence, impact, recommended code/configuration change, owner,
priority, and retest result. For false positives, document the exact response
or configuration evidence supporting dismissal.

### Scan execution status

- Scan mode: passive only; active scanning is not part of this workflow.
- Target: isolated CI Pretalx instance at `http://127.0.0.1:8000`.
- Traffic source: synthetic speaker and organiser Playwright workflows routed
  through the ZAP proxy.
- Expected exports: `reports/zap/report.html`,
  `reports/zap/alerts.json`, and `reports/zap/summary.json`.
- Current status: execution and alert review pending a successful GitHub
  Actions run and artifact download.
