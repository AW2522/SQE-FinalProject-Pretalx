# Goal-Question-Metric (GQM) Framework & Weekly Monitoring (T1.6)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Role:** Shared Management Metric Owner  
**Owner:** Jehangir Ahmed (24i-3143, Member 1)

---

## 1. GQM Structure Overview

In accordance with Section T1.6 of the SQE project brief, Member 1 tracks and interprets three key metrics throughout testing phases:
1. **Requirements Coverage**
2. **Defect Density**
3. **Defect Reopen Rate**

```mermaid
graph TD
    subgraph G1 [Goal 1: Ensure High Functional & Contract Coverage]
        Q1[Question 1.1: What percentage of functional requirements are covered by automated tests?] --> M1[Metric 1.1: Requirements Coverage %]
        Q2[Question 1.2: What percentage of decision branches in critical modules are verified?] --> M2[Metric 1.2: Branch Coverage %]
    end
    subgraph G2 [Goal 2: Quantify and Minimize Defect Density]
        Q3[Question 2.1: What is the defect/weakness discovery rate across tested components?] --> M3[Metric 2.1: Defect Density per Requirement]
        Q4[Question 2.2: How many critical/high severity vulnerabilities exist in production code?] --> M4[Metric 2.2: Open High-Severity Defect Count]
    end
    subgraph G3 [Goal 3: Monitor Fix Stability & Test Regression]
        Q5[Question 3.1: How frequently do resolved defects recur during test reruns?] --> M5[Metric 3.1: Defect Reopen Rate %]
    end
```

---

## 2. Metric Formulations & Calculations

### Metric 1: Requirements Coverage (%)
- **Goal:** Ensure all 9 functional requirements across both workflows are verified by automated tests.
- **Question:** What proportion of requirements in the test basis have passing automated verification?
- **Formula:**
  $$\text{Requirements Coverage} = \frac{\text{Automated Verified Requirements}}{\text{Total Specified Requirements}} \times 100$$
- **Data Source:** `docs/traceability.csv` (maintained by Member 2).
- **Calculated Metric:**
  $$\frac{9}{9} \times 100 = \mathbf{100\%}$$
- **Contextual Reading:**  
  100% of functional requirements (`REQ-01` to `REQ-09`) are linked to executable test suites (106 API tests and E2E Playwright tests). No requirement has unverified criteria.

---

### Metric 2: Defect & Weakness Density
- **Goal:** Measure defect discovery yield to assess the risk of latent failures in production.
- **Question:** What is the concentration of defects and architectural weaknesses per functional requirement?
- **Formula:**
  $$\text{Defect Density} = \frac{\text{Total Logged Defects + Documented Weaknesses}}{\text{Total Functional Requirements}}$$
- **Data Source:** Member 2's `docs/api-weaknesses.md` (4 API findings) + Member 3's `docs/accessibility-findings.md` (5 Axe-core categories).
- **Calculated Metric:**
  $$\text{Total Findings} = 4 + 5 = 9 \implies \frac{9}{9} = \mathbf{1.0}\text{ findings per requirement}$$
- **Contextual Reading:**  
  A density of 1.0 findings per requirement reflects thorough boundary, access-control, and accessibility auditing. All findings have been assigned severity levels and risk mitigation plans.

---

### Metric 3: Defect Reopen Rate (%)
- **Goal:** Assess the effectiveness of defect fixes and protect against regressions.
- **Question:** What percentage of resolved defects were reopened due to unsuccessful fixes?
- **Formula:**
  $$\text{Defect Reopen Rate} = \frac{\text{Reopened Defects}}{\text{Total Closed/Resolved Defects}} \times 100$$
- **Data Source:** Issue tracker & fix verification logs.
- **Calculated Metric:**
  $$\frac{0}{1} \times 100 = \mathbf{0.0\%}$$
- **Contextual Reading:**  
  The UI accessibility fix on the Markdown editor and speaker CSS (`submission-accessibility.css`) resolved two Axe violations without introducing regressions upon retest, maintaining a 0% reopen rate.

---

## 3. Weekly Metric Tracking Log

| Week | Phase | Requirements Coverage | Defect Density | Reopen Rate | Status & Control Action |
|---|---|:---:|:---:|:---:|---|
| **Week 1** | Baseline Setup (T1.1) | 0% (0/9) | 0.00 | 0.0% | Pinned commit `887525d`; verified API gate check. |
| **Week 2** | Unit & Static Analysis (T1.2, T1.3) | 44.4% (4/9) | 0.22 | 0.0% | Business rule unit suites created; CFG complexity calculated. |
| **Week 3** | API & Contract Testing (T2.4) | 100.0% (9/9) | 0.67 | 0.0% | Full API suite merged; 4 endpoint weaknesses identified. |
| **Week 4** | E2E, Usability & Mutation (T1.4, T3.3) | 100.0% (9/9) | 1.00 | 0.0% | Axe scans performed; custom mutations killed; CI gate active. |
| **Week 5** | Regression & Release (T1.6) | 100.0% (9/9) | 1.00 | **0.0%** | Final reruns passed; exit criteria met; ready for release. |
