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
| Playwright access-control tests | 4 passed |
| API authentication and permission review | Controls identified |
| Session and CSRF cookie review | Configuration inspected |
| Python dependency audit | 142 packages audited; 0 known vulnerabilities |
| Skipped dependency | Pretalx 2026.3.0.dev0 |
| OWASP ZAP passive scan | Pending |

## 3. Findings and Verified Controls

### SEC-F01 — Session Cookie Secure Attribute

**Risk ID:** RISK-ID-PENDING (obtain from Member 2)

**Component:** Django session configuration

**Observation:** The inspected Django settings returned:

| Setting | Observed value |
|---|---|
| SESSION_COOKIE_HTTPONLY | True |
| SESSION_COOKIE_SECURE | False |
| SESSION_COOKIE_SAMESITE | Lax |
| CSRF_COOKIE_SECURE | True |
| CSRF_COOKIE_SAMESITE | Lax |

**Evidence:** Django settings inspection using the project's management shell.

**Impact:** The HttpOnly attribute helps prevent client-side JavaScript from reading the session cookie. SameSite=Lax provides some cross-site request protection. However, SESSION_COOKIE_SECURE=False means the session cookie is not restricted to HTTPS by this setting.

**Recommended correction:** Enable SESSION_COOKIE_SECURE=True in production deployments served over HTTPS. Confirm the setting against the actual production deployment configuration.

**Assessment:** Configuration observation; not evidence of an exploited vulnerability. The observed value belongs to the local development environment.

### SEC-F02 — API Upload Authentication

**Risk ID:** RISK-ID-PENDING (obtain from Member 2)

**Component:** `POST /api/upload/`

**Observation:** The upload endpoint uses `IsAuthenticated` and checks whether the API token has at least one write permission.

**Evidence:**
- `src/pretalx/api/views/upload.py`
- Playwright test SEC-01
- Anonymous request denied with HTTP 401 or 403.

**Impact:** These controls help prevent anonymous users and tokens without write permissions from uploading files through this endpoint.

**Recommended correction:** Retain authentication and write-permission checks. Continue testing endpoint permissions when upload functionality changes.

**Assessment:** Verified defensive control. No malicious-file upload testing was performed.

### SEC-F03 — Speaker Access to Organiser Submission Management

**Risk ID:** RISK-ID-PENDING (obtain from Member 2)

**Component:** Organiser submission-management route

**Observation:** A speaker account was denied access to the organiser submission-management page.

**Evidence:**
- Playwright test SEC-02
- Expected HTTP 404; test passed.

**Impact:** The tested role boundary prevents a speaker from accessing this organiser-only management route.

**Recommended correction:** Maintain role-based restrictions and add tests for other sensitive organiser routes.

**Assessment:** Verified access-control decision for the tested route.

### SEC-F04 — Organiser Access to Submission Management

**Risk ID:** RISK-ID-PENDING (obtain from Member 2)

**Component:** Organiser submission-management route

**Observation:** An authorised organiser successfully accessed submission management.

**Evidence:**
- Playwright test SEC-03
- Expected HTTP 200; test passed.

**Impact:** The test confirms that an authorised organiser can access the required management functionality.

**Recommended correction:** Retain the existing permission checks and automated regression test.

**Assessment:** Verified allowed access decision.

### SEC-F05 — Reviewer Access to Assigned Proposal

**Risk ID:** RISK-ID-PENDING (obtain from Member 2)

**Component:** Reviewer proposal review page

**Observation:** An authorised reviewer accessed the assigned proposal `AZQBYH` and the review control was visible.

**Evidence:**
- Playwright test SEC-04
- Expected HTTP 200 and visible review control; test passed.
- Source-code inspection of reviewer assignment and review-phase restrictions.

**Impact:** The test confirms access to an assigned proposal. It does not prove that unassigned proposals are denied.

**Recommended correction:** Add a Playwright test that verifies an unassigned reviewer cannot access a proposal when assignment restrictions apply.

**Assessment:** Assigned-proposal access verified; unassigned-proposal denial remains unverified.

### SEC-F06 — Python Dependency Audit

**Risk ID:** RISK-ID-PENDING (obtain from Member 2)

**Component:** Python project dependencies

**Observation:** The pip-audit JSON report contains:

- 142 packages with versions successfully audited.
- 0 known vulnerabilities among those audited packages.
- 1 skipped package: Pretalx `2026.3.0.dev0`.

The local Pretalx development version was skipped because it could not be found on PyPI.

**Evidence:** `reports/pip-audit.json`

**Impact:** No known vulnerabilities were reported for the 142 audited packages. The skipped local Pretalx package is outside the coverage of this audit result.

**Recommended correction:** Retain the audit report and repeat dependency checks as part of maintenance. Assess the local Pretalx source and its dependencies separately where applicable.

**Assessment:** No known vulnerabilities found in the successfully audited packages; one package excluded.

### SEC-F07 — OWASP ZAP Passive Assessment

**Risk ID:** RISK-ID-PENDING (obtain from Member 2)

**Component:** Web application and browser-facing workflows

**Observation:** OWASP ZAP passive scanning has not yet been performed. Java and ZAP were not installed on the assessment machine during the environment check.

**Evidence:** Environment inspection showed Java and ZAP commands unavailable.

**Impact:** ZAP passive-scan findings have not been collected. This assessment therefore cannot claim that ZAP verified the application.

**Recommended correction:** Run OWASP ZAP in passive mode on the local application, proxy Playwright browser traffic through ZAP while both workflows run, review the alerts and save the genuine report under `reports/zap/`.

**Assessment:** Pending; no ZAP result is claimed.

## 4. Overall Conclusion

Four Playwright access-control tests passed. Source-code inspection identified API authentication, token permission, reviewer assignment and organiser access controls.

The Django cookie settings were inspected. The session cookie has HttpOnly=True and SameSite=Lax, while SESSION_COOKIE_SECURE=False in the inspected local configuration.

The dependency audit found no known vulnerabilities among 142 audited packages. The local Pretalx development package was skipped.

The OWASP ZAP passive assessment remains outstanding. The unassigned-reviewer denial also requires an additional automated test.

The assessment is therefore partially complete. Final completion requires the ZAP passive scan, any additional required access-control verification and linking each finding to the official team risk-register ID.

## 5. Evidence Index

| Evidence | Location |
|---|---|
| Access-control tests | `tests/team/security/` |
| Playwright configuration | `playwright.security.config.ts` |
| Access matrix | `docs/access-matrix.md` |
| Attack-surface assessment | `docs/attack-surface.md` |
| Dependency audit | `reports/pip-audit.json` |
| Playwright HTML report | `reports/playwright/security-html/` |
| ZAP passive report | `reports/zap/` (pending)