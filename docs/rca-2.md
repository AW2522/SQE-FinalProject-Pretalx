# Root Cause Analysis 2: Markdown Editor & Speaker Form Accessibility Defect (T3.6)

**Defect ID:** `AXE-01` / Issue #19  
**Severity:** Medium | **Priority:** P2  
**Linked Risk:** `PR-08` (High, Score: 9) | **Requirement:** `REQ-01`  
**Owner:** Khurram Naveed (Member 3)

---

## 1. Problem Statement

Automated accessibility evaluation via `@axe-core/playwright` and Google Lighthouse on the speaker talk proposal submission screen (`/sqe-conf/submit/`) revealed 3 accessibility violations:
1. Low color contrast on helper pills (`.event-pill-meta`, `.event-pill-hint`) failing WCAG 2.1 AA (contrast ratio $< 4.5:1$).
2. Semantics mismatch on Markdown toolbar radio controls where button labels did not match ARIA accessible names.
3. Tab navigation sequence trap inside the Markdown preview switcher.

---

## 2. 5 Whys Analysis

1. **Why did the speaker submission form fail automated accessibility scans?**  
   *Because custom styles and third-party Markdown toolbar markup violated WCAG 2.1 AA contrast and role standards.*
2. **Why was the color contrast below the 4.5:1 ratio?**  
   *Because the CSS stylesheet used light gray text (`#888888`) over a light off-white background (`#f8f9fa`) to visually de-emphasize helper text.*
3. **Why did the Markdown editor toolbar controls have ARIA naming mismatches?**  
   *Because the toolbar was built using radio-input elements styled as buttons without providing explicit `aria-label` or `aria-labelledby` bindings.*
4. **Why weren't accessible UI libraries or WCAG tokens used originally?**  
   *Because upstream UI styling focused primarily on visual aesthetics and browser cross-compatibility without integrating automated accessibility checks in development.*
5. **Why wasn't this caught prior to deployment?**  
   *Because manual visual testing was performed without assistive technology (screen readers) or automated accessibility scanners like Axe-core in the upstream build pipeline.*

---

## 3. Fishbone (Ishikawa) Diagram

```mermaid
flowchart LR
    subgraph Design
        D1[Low contrast text colors chosen for visual hierarchy]
        D2[Focus styling suppressed on active inputs]
    end
    subgraph FrontendCode
        F1[Custom Markdown toolbar using unlabelled radios]
        F2[Missing aria-label attributes on icon buttons]
    end
    subgraph Tooling
        T1[Axe-core scanner missing in legacy pipeline]
        T2[Lighthouse audits not gated in CI]
    end
    subgraph Process
        P1[WCAG 2.1 AA not enforced in PR review]
        P2[No keyboard-only navigation testing]
    end

    D1 --> Problem([Defect: WCAG & ARIA Accessibility Failure])
    D2 --> Problem
    F1 --> Problem
    F2 --> Problem
    T1 --> Problem
    T2 --> Problem
    P1 --> Problem
    P2 --> Problem
```

---

## 4. Corrective and Preventive Actions

### Corrective Action (Implemented)
- Added dedicated accessible stylesheet `src/pretalx/static/cfp/css/submission-accessibility.css`:
  - Adjusted text contrast to high-contrast `#2c3e50` (contrast ratio $> 7.1:1$, exceeding AAA).
  - Added visible outline focus rings on keyboard tab navigation.
- Fixed template markup in `src/pretalx/common/templates/common/widgets/markdown.html` providing explicit accessible names.
- Reran Axe-core: violations dropped from 3 to 1 (minor library limitation).

### Preventive Action (Long-Term)
- Integrate `@axe-core/playwright` automated scans into the pull-request CI pipeline (`tests/team/e2e/usability/accessibility.spec.ts`).
- Establish a design system palette with pre-validated WCAG 2.1 AA color pairings.
- Mandate keyboard-only navigation verification as part of Definition of Done for all UI screens.
