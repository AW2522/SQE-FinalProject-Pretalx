# Security Access-Control Matrix

## 1. Purpose

This document describes the access-control rules reviewed for the Pretalx
project as part of the Member 3 security assessment.

It combines:
- Access decisions verified through Playwright tests.
- Permission rules inspected in the application source code.

## 2. Role-Based Access Matrix

| User / Role | Resource | Action | Expected Access | Verification |
|---|---|---|---|---|
| Anonymous | API file upload (`/api/upload/`) | POST | Denied | SEC-01 passed |
| Speaker | Organiser submission management | View submissions | Denied | SEC-02 passed |
| Organiser | Organiser submission management | View submissions | Allowed | SEC-03 passed |
| Reviewer | Assigned proposal review | View review form | Allowed | SEC-04 passed |
| Reviewer | Unassigned proposal review | View review form | Denied during assignment-only phase | SEC-05 automated test added; CI execution pending |

## 3. Playwright Verification Results

Five access-control decisions are now covered by the Playwright security suite; the fifth test was added after the earlier four-test run and still requires a fresh CI execution.

| Test ID | Test Description | Expected Result | Actual Result |
|---|---|---|---|
| SEC-01 | Anonymous user cannot access API upload endpoint | HTTP 401 or 403 | Passed |
| SEC-02 | Speaker cannot access organiser submission management | HTTP 404 | Passed |
| SEC-03 | Authorised organiser can access submission management | HTTP 200 | Passed |
| SEC-04 | Authorised reviewer can access assigned proposal review | HTTP 200 and review control visible | Earlier run passed; deterministic seed added |
| SEC-05 | Reviewer cannot access an unassigned proposal during assignment-only phase | HTTP 403 or 404 | Test added; execution pending |

The earlier recorded run passed SEC-01 through SEC-04. SEC-05 was added afterward and remains pending a fresh CI execution.

## 4. Source-Code Permission Controls

### API permissions

The application defines `ApiPermission` as its default REST framework
permission class.

The permission implementation checks:
- User permissions for the requested operation.
- Event access restrictions.
- API token event limitations.
- API token endpoint permissions.
- Object-level permissions where applicable.

### File upload

The API upload endpoint is:

`POST /api/upload/`

The upload view uses `IsAuthenticated`.

It also checks whether the API token has at least one write permission
before accepting an upload.

### Reviewer access

The submission query logic applies reviewer-specific restrictions.

The inspected implementation:
- Excludes submissions belonging to the reviewer.
- Checks the active review phase.
- Applies proposal assignment restrictions when visibility is set to
  `assigned`.
- Applies reviewer track restrictions when configured.

### Organiser team access

The inspected `TeamViewSet` limits its queryset to teams belonging to
the current organiser. Update and delete operations also perform
access-permission checks.

## 5. Limitations

- SEC-04 and SEC-05 use deterministic synthetic proposal records created by scripts/seed_data.py.
- SEC-05 now verifies denial for the unassigned synthetic proposal; its result remains pending until the CI run completes.
- These tests cover selected access decisions, not every application
  route or permission combination.
- A successful test run does not establish that the entire application
  is free of security vulnerabilities.

## 6. Evidence Locations

- `tests/team/security/access-control.spec.ts`
- `tests/team/security/role-access.spec.ts`
- `playwright.security.config.ts`
- `reports/playwright/security-html/`
- `reports/playwright/security-results/`

## 7. Assessment Summary

Four Playwright access-control tests passed in the earlier run; SEC-05 is implemented but not yet executed.

The source-code review identified additional controls for API
authentication, event restrictions, reviewer assignments, and
organiser team access.

Further testing is required for unassigned reviewer proposals and
other security-sensitive routes.