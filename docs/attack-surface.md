# Pretalx Security Attack-Surface Assessment

## 1. Purpose

This document identifies the main application components and interfaces that may introduce security risks in the Pretalx project.

The assessment is based on source-code inspection, application settings and security tests performed for Member 3.

## 2. Application Attack Surface

| Component | Entry Point | Potential Security Concern | Existing Control |
|---|---|---|---|
| Web authentication | `/orga/login/` | Unauthorised account access | Authentication and session handling |
| Speaker authentication | `/sqe-conf/login/` | Unauthorised speaker access | User authentication |
| Event management | `/orga/event/` | Unauthorised event administration | Event-level permissions |
| Submission management | `/orga/event/{event}/submissions/` | Unauthorised submission access | Permission checks and role restrictions |
| Review management | `/orga/event/{event}/submissions/{code}/reviews/` | Access to restricted reviews | Reviewer permissions, assignments and review phases |
| REST API | `/api/` | Unauthorised API operations | Token authentication and API permissions |
| API upload | `/api/upload/` | Unauthorised file uploads | `IsAuthenticated` and API token write-permission checks |
| Organiser teams API | `/api/organisers/{organiser}/teams/` | Access to another organiser's teams | Organiser-scoped queryset and permission checks |
| Feedback API | `/api/events/{event}/feedback/` | Unauthorised access to feedback data | Anonymous users receive an empty queryset; feature-flag check on creation |

## 3. Authentication and Session Security

### Web authentication

The application provides separate login entry points for organiser and speaker workflows.

Relevant routes inspected:

- `/orga/login/`
- `/sqe-conf/login/`

The application middleware includes Django's CSRF middleware and session-validity handling.

### API authentication

The inspected API configuration uses:

- `UserTokenAuthentication`
- `ApiPermission` as the default permission class
- An authenticated API throttle rate of 360 requests per minute

The token authentication implementation checks that the token is active and that its owner is an organiser.

API tokens can also be restricted by event and endpoint permissions.

## 4. Authorisation and Access Boundaries

### Organiser permissions

Organiser operations are protected through event and model permissions.

The inspected `ApiPermission` implementation checks the requested action against the user's permissions.

The team API also restricts its queryset to teams belonging to the current organiser.

### Reviewer permissions

Reviewer access is controlled by:

- Reviewer team membership.
- Active review phase.
- Proposal visibility configuration.
- Proposal assignments.
- Reviewer track restrictions.
- Restrictions on reviewing one's own submissions.

The inspected `submissions_for_reviewer` function applies these restrictions.

### Speaker permissions

The Playwright assessment verified that a speaker cannot access the organiser submission-management page.

The tested request returned HTTP 404.

## 5. File Upload Security

The API upload endpoint is:

`POST /api/upload/`

Source-code inspection identified the following controls:

1. The endpoint uses `IsAuthenticated`.
2. The upload handler checks `request.auth.has_any_write_permission()`.
3. The upload view defines allowed document upload types.

The anonymous upload test verified that an unauthenticated request is denied with HTTP 401 or 403.

No actual file upload or malicious-file test was performed during this assessment.

## 6. API Endpoint Groups Inspected

The API URL configuration includes the following groups:

- Events
- Submissions
- Schedules
- Slots
- Tags
- Submission types
- Tracks
- Mail templates
- Access codes
- Speakers
- Reviews
- Feedback
- Rooms
- Questions
- Answers
- Question options
- Speaker information
- Organiser teams
- Favourites
- Signups
- File upload

The API uses the configured authentication and permission classes unless an endpoint explicitly overrides them.

Some endpoints, including the event API root and event view, explicitly use `AllowAny`. These public endpoints should be considered separately from authenticated organiser operations.

## 7. Security Verification Evidence

| Evidence | Result |
|---|---|
| SEC-01: Anonymous API upload access | Passed |
| SEC-02: Speaker access to organiser submissions | Passed |
| SEC-03: Organiser access to submission management | Passed |
| SEC-04: Reviewer access to assigned proposal | Passed |
| Python dependency audit | 142 packages audited; no known vulnerabilities in audited packages; one package skipped |

Evidence files:

- `tests/team/security/access-control.spec.ts`
- `tests/team/security/role-access.spec.ts`
- `reports/pip-audit.json`
- `reports/playwright/security-html/`
- `reports/playwright/security-results/`

## 8. Areas Requiring Further Assessment

The following areas require additional verification:

1. **OWASP ZAP passive assessment:** The passive scan has not yet been performed. Browser traffic must be proxied through ZAP while both workflow tests run. The ZAP report must be saved under `reports/zap/`.
2. **Reviewer assignment enforcement:** Access to an unassigned proposal should be tested using Playwright. Current evidence verifies an assigned proposal and source-code restrictions, but not an actual denied unassigned-proposal request.
3. **Session cookie Secure attribute:** The inspected local configuration reports `SESSION_COOKIE_SECURE=False`. This is a configuration observation for the local HTTP environment. Production deployment over HTTPS should enable the Secure attribute.
4. **Dependency audit coverage:** `pip-audit` checked 142 packages and reported no known vulnerabilities. The local Pretalx development package `2026.3.0.dev0` was skipped because it could not be found on PyPI. This package is therefore not covered by that audit result.

## 9. Assessment Limitations

- The assessment uses a local Pretalx instance and synthetic test accounts.
- Only selected access-control decisions were tested.
- No active scanning, exploitation or malicious file-upload testing was performed.
- OWASP ZAP passive scanning remains pending.
- Source-code inspection does not replace runtime verification of every permission path.
- The dependency audit does not cover the skipped local Pretalx development package.

## 10. Conclusion

The security assessment verified four Playwright access-control decisions, inspected API authentication and authorisation controls, reviewed session and CSRF cookie settings, and audited 142 Python packages.

No known vulnerabilities were reported for the audited packages. However, the local Pretalx development package was excluded from the audit, and the OWASP ZAP passive assessment remains outstanding.

Further verification is required before the defensive security assessment can be considered complete.