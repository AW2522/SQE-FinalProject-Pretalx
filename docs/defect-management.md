# Defect Management, Root-Cause Analysis and Pareto Process

## 1. Purpose
This process records reproducible defects, prioritises remediation, and links each confirmed defect to its test evidence, requirement and project risk.

Do not create defect records from assumptions. A defect must have reproducible evidence or a clearly documented observation.

## 2. Defect record fields
Every defect should include a unique ID, title, affected component, environment/build, reproducible steps, expected and actual result, evidence, severity, priority, status, owner, target milestone, requirement ID, Member 2 risk ID, and resolution commit/PR.

## 3. Severity and priority
| Level | Meaning | Response |
|---|---|---|
| Critical | Data exposure/loss, privilege escalation or system-wide outage | Stop release; immediate triage |
| High | Core workflow blocked or major security control bypassed | Fix before release |
| Medium | Important feature impaired with a workaround | Schedule in current milestone |
| Low | Cosmetic or minor usability issue | Backlog and prioritise |

Priority is a scheduling decision and must not be confused with severity. Record both independently.

## 4. Weekly triage
1. Reproduce newly reported defects.
2. Reject duplicates and link them to the canonical defect.
3. Confirm severity and priority.
4. Assign an owner and target date.
5. Review blocked, reopened and overdue defects.
6. Verify fixes with regression tests before closure.

## 5. Root-cause analysis
Complete an RCA for each major (Critical or High) defect. Include incident summary, impact, timeline, detection method, evidence-backed Five Whys, fishbone categories (People, Process, Technology, Environment, Measurement and Requirements), verified root cause, corrective/preventive actions, owners and verification evidence.

Use docs/rca-template.md for each RCA. Do not invent root causes or claim an RCA is complete without an investigated defect.

## 6. Pareto analysis
Maintain confirmed defects in docs/defect-register.csv. The Pareto generator groups records by category, sorts categories by count, and calculates cumulative percentage. Generate the chart only after the register contains real, triaged defects.

Run: python scripts/generate_pareto.py

The script writes reports/defects/pareto.csv and reports/defects/pareto.svg. An empty register produces an explicit no-data report rather than invented values.

### Current Pareto snapshot

The three open evidence-backed records currently span three categories: State machine (1; 33.33%), Authentication (1; 33.33%), and Input validation (1; 33.33%). The cumulative percentages are 33.33%, 66.67%, and 100.00%. This is a small initial sample, not a stable trend. The generated snapshot is stored in `reports/defects/pareto.csv` and `reports/defects/pareto.svg`; regenerate it after triage changes.

## 7. Current evidence status
Member 2's original-team branch `wadood-member2-deliverables` contains `docs/api-gate-check.md`, `docs/api-weaknesses.md`, `docs/requirements.md`, and `docs/risk-register.csv`. The evidence-backed API weaknesses have been transferred into the Member 3 register:
- WKN-API-01 → REQ-06 / PR-02 (High defect severity; Critical project risk).
- WKN-API-02 → REQ-07 / PR-07 (Medium defect severity; High project risk).
- WKN-API-03 → REQ-03 / PR-03 (Medium defect severity; High project risk).

The source observations were recorded by Member 1/Member 2 and have not been independently reproduced by Member 3. All three remain open pending API-owner review and regression verification. The RCA report documents this limitation. Only WKN-API-01 currently meets the project's High/Critical major-RCA threshold; the two Medium findings are documented for completeness and are not falsely labelled major.

The official risk register is copied to `docs/risk-register.csv` for traceability. Do not change severity or close a record without new evidence.
