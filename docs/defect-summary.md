# Defect Management, Triage & Pareto Summary (T3.6)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Owner:** Khurram Naveed (Member 3)  
**Tools:** GitHub Issues, Pareto Analysis, Root Cause Analysis

---

## 1. Defect Classification Scheme & Lifecycle

In accordance with Section T3.6 of the SQE project brief, a standardized defect taxonomy was deployed on GitHub Issues:
- **Severity:** `critical` (loss of data / crash), `high` (major functional failure without workaround), `medium` (functional impairment with workaround), `low` (cosmetic, hint, or minor deviation).
- **Priority:** `P1` (immediate fix required), `P2` (fix before release), `P3` (defer or backlog).
- **Status:** `new` $\to$ `open` $\to$ `fixed` $\to$ `retested` $\to$ `closed` (or `reopened` upon failure, `wontfix` if as designed).
- **Category:** `validation`, `authorisation`, `state`, `usability`, `performance`, `accessibility`.

---

## 2. Triaged Defects Log (Mapped to Risks & Requirements)

| Issue # | Defect Title | Category | Severity | Priority | Status | Triage Decision | Linked Req | Linked Risk | Owner |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **#15** | State transition bypass: rejected proposal transitions to confirmed via API | `state` | Medium | P2 | Open | **DEFER** (Documented as `WKN-API-01`; recommended serializer guard) | `REQ-06` | `PR-02` | M2 / M1 |
| **#16** | Information disclosure: unauthenticated GET on private submission returns 404 | `authorisation` | Low | P3 | Closed | **WONTFIX** (Documented as `WKN-API-02`; intentional security-by-obscurity) | `REQ-07` | `PR-07` | M2 |
| **#17** | Validation feedback: title boundary rejection lacks remaining char count | `validation` | Low | P3 | Closed | **FIXED** (Documented as `WKN-API-03`; frontend counter active) | `REQ-02` | `PR-03` | M2 |
| **#18** | Duplicate review creation returns 400 Bad Request instead of 409 Conflict | `validation` | Low | P3 | Closed | **FIXED** (Documented as `WKN-API-04`; 0 duplicate records created) | `REQ-05` | `PR-04` | M2 |
| **#19** | WCAG Contrast and ARIA role mismatch on speaker submission form & Markdown editor | `accessibility` | Medium | P2 | Fixed | **FIXED** (Documented as `AXE-01`; fixed in `submission-accessibility.css`) | `REQ-01` | `PR-08` | M3 |
| **#20** | Organiser review dropdown missing required ARIA child elements in choices.js | `accessibility` | Low | P3 | Open | **DEFER** (Documented as `AXE-02`; third-party choices.js limitation) | `REQ-05` | `PR-08` | M3 |

---

## 3. Pareto Analysis (80/20 Rule)

The distribution of identified defects and weaknesses was categorized and visualized in `reports/pareto.png` using data from `reports/pareto-data.csv`:

| Category | Defect Count | % of Total | Cumulative % | Action Priority |
|---|:---:|:---:|:---:|---|
| **Accessibility (WCAG & ARIA)** | **5** | **55.6%** | **55.6%** | **High Priority:** Primary driver of compliance defects. Resolved critical speaker form issues. |
| **Validation & Boundaries** | **2** | **22.2%** | **77.8%** | **Medium Priority:** Verified by 3-point BVA tests and client-side counters. |
| **State Machine Transitions** | **1** | **11.1%** | **88.9%** | **Targeted Guard:** Handled via RCA-1 and serializer validation proposal. |
| **Authorization / Obscurity** | **1** | **11.1%** | **100.0%** | **Low Priority:** As-designed status code behavior. |
| **Total** | **9** | **100.0%** | **100.0%** | |

### What the Pareto Distribution Tells the Team to Fix First
1. **The "Vital Few" (77.8% of defects):** The top two categories—**Accessibility** (55.6%) and **Validation** (22.2%)—account for nearly **80%** of all recorded issues.
2. **Prioritization Insight:**
   - The team focused development effort first on resolving Accessibility violations on the speaker submission form (`src/pretalx/static/cfp/css/submission-accessibility.css` and template adjustments), dropping Axe violations from 3 to 1.
   - Second, boundary validation was hardened with 3-point BVA testing to guarantee that title length and slot count cannot corrupt database records.
   - Backend state transition bypass (`WKN-API-01`) was isolated and documented in RCA-1 as a candidate server-side serializer patch.

---

## 4. Weekly Reopen Rate Tracking

- **Total Defects Resolved & Verified:** 3 (`#17`, `#18`, `#19`).
- **Defects Reopened During Retest:** **0**.
- **Reopen Rate:**
  $$\text{Reopen Rate} = \frac{0}{3} \times 100 = \mathbf{0.0\%}$$
- **Result:** Reported weekly to Member 1 for GQM monitoring (`docs/gqm-metrics.md`); zero regressions observed across test runs.
