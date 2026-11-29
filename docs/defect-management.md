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

## 7. Current evidence status
The repository contains test suites and security/accessibility observations. These are not automatically equivalent to confirmed product defects. Populate the defect register only after reviewing relevant issue/test evidence and agreeing on classification with the project team.

Member 2 risk IDs are not available in this repository snapshot. Keep risk references pending until the actual risk register is supplied; never invent IDs.
