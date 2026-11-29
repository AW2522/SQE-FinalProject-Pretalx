# Accessibility and Usability Findings — T3.3

## 1. Scope

Accessibility and usability testing was performed on the Pretalx speaker submission workflow and organiser workflow.

Tools:
- Playwright for usability and keyboard tests
- axe-core through @axe-core/playwright for accessibility scans
- Google Chrome Lighthouse for performance, accessibility, best practices and SEO

## 2. Usability test results

| Test | Result | Notes |
|---|---|---|
| Speaker invalid input | Passed | Empty required title was rejected by browser validation |
| Organiser workflow | Passed | Organiser proposal acceptance workflow completed |
| Keyboard navigation | Passed | Tab navigation and Enter submission were verified |

Limitation: The speaker invalid-input test verifies native HTML required-field validation. It does not independently establish that a custom application business rule was tested.

## 3. Axe accessibility results

Previously recorded baseline/after counts:

| Workflow | Earlier before | Earlier after |
|---|---:|---:|
| Speaker submission | 3 | 1 |
| Organiser review | 4 | 4 |

A later scan stored under reports/axe/current was generated on 2026-11-29 and reports:
- Speaker submission: 2 violations (aria-allowed-role and color-contrast).
- Organiser review: 4 violation categories (aria-allowed-role, aria-required-children, color-contrast and label-content-name-mismatch).

The current speaker report therefore must not be described as having only one violation. The earlier one-violation result is historical evidence from a different scan. The organiser report still identifies four rule categories. Review the JSON node details before deciding whether a violation is a product issue, third-party widget issue or test-environment artifact.

### Organiser violation categories
| Rule | Impact | Element(s) | Follow-up |
|---|---|---|---|
| aria-allowed-role | Minor | .submission-state-dropdown | Remove unsupported menu role or use appropriate semantic markup |
| aria-required-children | Critical | .submission-state-dropdown; .choices__list--single | Correct menu/listbox semantics and required child structure |
| color-contrast | Serious | .event-pill-meta and other reported text | Adjust colors and verify with a fresh scan |
| label-content-name-mismatch | Serious | User menu and links | Align accessible names with visible labels |

The speaker current scan reports a cloned Choices search input with an unsupported textbox role and a contrast issue on the event header/account summary. These are unresolved.

## 4. Lighthouse results

### Speaker workflow
| Category | Before | After |
|---|---:|---:|
| Performance | 98 | 98 |
| Accessibility | 100 | 100 |
| Best Practices | 100 | 100 |
| SEO | 100 | 100 |

### Organiser workflow
Earlier organiser review-route audit:
| Category | Before |
|---|---:|
| Performance | 97 |
| Accessibility | 100 |
| Best Practices | 100 |
| SEO | 66 |

The earlier review-route audit displayed a message indicating that the organiser did not have reviewer permissions.

The later organiser after screenshot was captured on /orga/event/, the event-list page, rather than the review route:
| Category | Later event-list audit |
|---|---:|
| Performance | 100 |
| Accessibility | 96 |
| Best Practices | 100 |
| SEO | 66 |

These organiser scores are from different pages and must not be treated as a valid before/after comparison. A same-route audit is still required.

## 5. Improvements implemented

- Updated Markdown editor radio-control semantics and associated JavaScript/CSS selectors.
- Added speaker submission contrast improvements in src/pretalx/static/cfp/css/submission-accessibility.css.
- Added targeted organiser stylesheet contrast overrides in src/pretalx/static/orga/css/base.css.
- Added Playwright usability and keyboard accessibility tests.

## 6. Evidence files

Axe reports:
- reports/axe/before/speaker-form.json
- reports/axe/before/organiser-review.json
- reports/axe/after/speaker-form.json
- reports/axe/after/organiser-review.json
- reports/axe/current/speaker-form.json
- reports/axe/current/organiser-review.json

The original Axe baseline JSON files were overwritten during testing. The original counts are based on previously recorded scan output; the current before files should not be treated as preserved original baselines.

Lighthouse reports:
- reports/lighthouse/before/speaker-before.html
- reports/lighthouse/before/organiser-before.html
- reports/lighthouse/after/speaker-after.html
- reports/lighthouse/after/organiser-after.html

Playwright tests:
- tests/team/e2e/usability/speaker-usability.spec.ts
- tests/team/e2e/usability/organiser-usability.spec.ts
- tests/team/e2e/usability/keyboard-accessibility.spec.ts
- tests/team/e2e/usability/accessibility.spec.ts

## 7. Remaining work

1. Fix and re-scan the speaker Choices role and contrast findings.
2. Track and, where feasible, fix the organiser Axe violations.
3. Capture an organiser Lighthouse audit on the same review route used for the baseline, with an account that has the required permissions.
4. Preserve original baseline reports separately in future test runs.
5. Add a test for an invalid application-level business rule; the current speaker test covers native HTML required-title validation only.

### Historical Playwright usability run

The earlier complete usability suite reported 5 passed, 0 failed in 21.4 seconds. This is historical execution evidence and has not been rerun against the current personal branch after the recent documentation and automation additions.

## 8. Conclusion

The speaker workflow achieved a Lighthouse accessibility score of 100 in the recorded audits. Earlier Axe scans reported improvement from three violations to one, but the current report contains two violations. The organiser workflow still has four Axe violation categories requiring attention. The organiser Lighthouse scores are not directly comparable because the audits were performed on different pages.

Results are reported as observed; unresolved issues and evidence limitations are explicitly identified.
