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
| Speaker invalid input | Passed | Empty required title was rejected by browser validation; valid information was then entered |
| Organiser workflow | Passed | Organiser proposal acceptance workflow completed |
| Keyboard navigation | Passed | Tab navigation and Enter submission were verified |

Limitation: The speaker invalid-input test verifies native HTML required-field validation. It does not independently establish that a custom application business rule was tested.

## 3. Axe accessibility results

Historical counts recorded during the original scans:

| Workflow | Before | After | Remaining |
|---|---:|---:|---:|
| Speaker submission | 3 | 1 | 1 |
| Organiser review | 4 | 4 | 4 |

The speaker scan improved from three violations to one. The remaining speaker issue is a minor `aria-allowed-role` violation involving `.choices__input--cloned`.

The organiser scan still reports four violation categories:

| Rule | Impact | Element | Proposed fix |
|---|---|---|---|
| aria-allowed-role | Minor | `.submission-state-dropdown` | Remove the unsupported menu role or use appropriate semantic markup |
| aria-required-children | Critical | `.submission-state-dropdown` | Correct the menu semantics and its child structure |
| aria-required-children | Critical | `.choices__list--single` | Correct the listbox structure and provide required option/group children |
| color-contrast | Serious | `.event-pill-meta`, `.event-pill-hint` | Apply and verify sufficiently contrasting text colours |
| label-content-name-mismatch | Serious | User menu summary | Include visible initials/text in the accessible name |
| label-content-name-mismatch | Serious | Emails link | Make the accessible name consistent with its visible content |

Note: The table lists individual affected elements. Axe reports four rule categories, not four individual affected elements.

The latest organiser scan completed successfully but still reported four violations. The CSS contrast overrides were attempted, but the scan did not show a reduction. These issues are therefore documented as unresolved.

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

The later organiser after screenshot was captured on `/orga/event/`, the event-list page, rather than the review route:

| Category | Later event-list audit |
|---|---:|
| Performance | 100 |
| Accessibility | 96 |
| Best Practices | 100 |
| SEO | 66 |

These organiser scores are from different pages and must not be treated as a valid before/after comparison. A same-route audit is still required for a direct comparison.

## 5. Improvements implemented

- Updated Markdown editor radio-control semantics and associated JavaScript/CSS selectors.
- Added speaker submission contrast improvements in `src/pretalx/static/cfp/css/submission-accessibility.css`.
- Added targeted organiser stylesheet contrast overrides in `src/pretalx/static/orga/css/base.css`.
- Added Playwright usability and keyboard accessibility tests.

## 6. Evidence files

### Axe reports
- `reports/axe/before/speaker-form.json`
- `reports/axe/before/organiser-review.json`
- `reports/axe/after/speaker-form.json`
- `reports/axe/after/organiser-review.json`

The original Axe baseline JSON files were overwritten during testing. The original counts above are based on previously recorded scan output; the current `before` files should not be treated as preserved original baselines.

### Lighthouse reports
- `reports/lighthouse/before/speaker-before.html`
- `reports/lighthouse/before/organiser-before.html`
- `reports/lighthouse/after/speaker-after.html`
- `reports/lighthouse/after/organiser-after.html`

### Playwright tests
- `tests/team/e2e/usability/speaker-usability.spec.ts`
- `tests/team/e2e/usability/organiser-usability.spec.ts`
- `tests/team/e2e/usability/keyboard-accessibility.spec.ts`
- `tests/team/e2e/usability/accessibility.spec.ts`

## 7. Remaining work

1. Track and, where feasible, fix the four remaining organiser Axe violations.
2. Capture an organiser Lighthouse audit on the same review route used for the baseline, with an account that has the required permissions.
3. Preserve original baseline reports separately in future test runs.
4. Add a test for an invalid application-level business rule; the current speaker test covers native HTML required-field validation only.

### Final Playwright usability run

The complete usability suite was rerun after correcting the organiser submissions-list pagination.

- Result: **5 passed, 0 failed**
- Duration: 21.4 seconds
- Tests included speaker and organiser Axe scans, keyboard navigation, organiser acceptance, and invalid required-title correction.
- Axe findings remain: 1 speaker violation and 4 organiser violations.
## 8. Conclusion

The speaker workflow achieved zero Lighthouse accessibility issues in the recorded audits and reduced its Axe violations from three to one. The organiser workflow still has four Axe violation categories requiring further attention. The organiser Lighthouse scores are not directly comparable because the two audits were performed on different pages.

Results are reported as observed; unresolved issues and evidence limitations are explicitly identified.
