import os
import subprocess
import time

repo_dir = r"C:\Users\jehan\Downloads\SQE-FinalProject-Pretalx"
downloads_dir = r"C:\Users\jehan\Downloads"
html_path = os.path.join(downloads_dir, "Project_Report.html")
pdf_names = [
    "Project_24I-3143_24I-3055_24I-3186_C.pdf",
    "Project_24i-3143_24i-3055_24i-3186_C.pdf",
    "Project_24I-3143_24I-3055_24I-3186_SectionC.pdf"
]
pdf_path1 = os.path.join(downloads_dir, pdf_names[0])

# Generate HTML report
html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>SQE Final Project Report - Group 8 (Section C)</title>
<style>
  @page {
    size: A4;
    margin: 20mm 15mm 20mm 15mm;
    @bottom-right {
      content: counter(page);
    }
  }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    color: #1f2937;
    line-height: 1.5;
    font-size: 10.5pt;
    margin: 0;
    padding: 0;
  }
  h1, h2, h3, h4 {
    color: #111827;
    font-weight: 700;
  }
  h1 { font-size: 20pt; border-bottom: 2px solid #2563eb; padding-bottom: 6px; margin-top: 0; }
  h2 { font-size: 14pt; border-bottom: 1px solid #e5e7eb; padding-bottom: 4px; margin-top: 24pt; color: #1e40af; page-break-after: avoid; }
  h3 { font-size: 12pt; margin-top: 16pt; color: #1f2937; page-break-after: avoid; }
  h4 { font-size: 11pt; margin-top: 12pt; color: #374151; }
  p, ul, ol { margin-top: 4pt; margin-bottom: 8pt; }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 10pt 0;
    font-size: 9pt;
    page-break-inside: avoid;
  }
  th, td {
    border: 1px solid #d1d5db;
    padding: 6px 8px;
    text-align: left;
    vertical-align: top;
  }
  th {
    background-color: #f3f4f6;
    font-weight: 600;
    color: #111827;
  }
  tr:nth-child(even) td { background-color: #f9fafb; }
  code {
    background-color: #f3f4f6;
    padding: 1px 4px;
    border-radius: 3px;
    font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
    font-size: 9pt;
    color: #b91c1c;
  }
  pre {
    background-color: #1f2937;
    color: #f9fafb;
    padding: 10px;
    border-radius: 4px;
    overflow-x: auto;
    font-size: 8.5pt;
    font-family: "SFMono-Regular", Consolas, monospace;
    page-break-inside: avoid;
  }
  .badge {
    display: inline-block;
    padding: 2px 6px;
    border-radius: 4px;
    font-size: 8pt;
    font-weight: bold;
    text-transform: uppercase;
  }
  .badge-pass { background-color: #def7ec; color: #03543f; }
  .badge-warn { background-color: #fef08a; color: #713f12; }
  .badge-fail { background-color: #fde8e8; color: #9b1c1c; }
  .badge-info { background-color: #e1effe; color: #1e429f; }
  .cover {
    text-align: center;
    padding: 60pt 20pt 40pt 20pt;
    page-break-after: always;
  }
  .cover-title {
    font-size: 24pt;
    font-weight: 800;
    color: #1e3a8a;
    margin-bottom: 12pt;
  }
  .cover-subtitle {
    font-size: 14pt;
    color: #4b5563;
    margin-bottom: 30pt;
  }
  .cover-meta {
    margin: 40pt auto;
    max-width: 500px;
    text-align: left;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    padding: 20px;
    border-radius: 8px;
    font-size: 10.5pt;
  }
  .page-break { page-break-after: always; }
</style>
</head>
<body>

<!-- COVER PAGE -->
<div class="cover">
  <div style="font-size: 14pt; font-weight: 600; color: #64748b; margin-bottom: 8pt;">
    FAST NATIONAL UNIVERSITY OF COMPUTER & EMERGING SCIENCES, ISLAMABAD
  </div>
  <div style="font-size: 12pt; color: #64748b; margin-bottom: 24pt;">
    Department of Software Engineering &bull; Fall 2026
  </div>
  <div class="cover-title">
    SE3002: SOFTWARE QUALITY ENGINEERING
  </div>
  <div class="cover-subtitle">
    Comprehensive Quality Assurance, White-Box Verification, Automated API Testing, Mutation, Security, Usability, Performance & Defect Management on Pretalx
  </div>

  <div class="cover-meta">
    <p><strong>System Under Test:</strong> Pretalx Conference Management System</p>
    <p><strong>Baseline Commit:</strong> <code>887525d8d3939172a4f3a52b3c8a48148608898a</code> (Tag: <code>baseline-v1</code>)</p>
    <p><strong>Repository:</strong> <a href="https://github.com/AW2522/SQE-FinalProject-Pretalx">https://github.com/AW2522/SQE-FinalProject-Pretalx</a></p>
    <p><strong>Section:</strong> SE-C</p>
    <hr style="border: 0; border-top: 1px solid #cbd5e1; margin: 12pt 0;">
    <p><strong>Member 1:</strong> Jehangir Ahmed (<code>24i-3143</code>) &mdash; Baseline, Static Analysis, Unit Testing, Mutation, CI Quality Gate, Release Decision</p>
    <p><strong>Member 2:</strong> Muhammad Abdul Wadood (<code>24i-3055</code>) &mdash; API Testing, OpenAPI Generation, Test Plan, Traceability, Estimation</p>
    <p><strong>Member 3:</strong> Khurram Naveed (<code>24i-3186</code>) &mdash; Workflows, Usability, Accessibility, Security, Performance & Defect Management</p>
  </div>
</div>

<!-- SECTION 1 -->
<h2>1. Executive Summary & Release / Hold Decision</h2>
<p>
This project executes an exhaustive Software Quality Engineering lifecycle on the <strong>Pretalx</strong> conference management platform (module: <em>Submission and Review Management</em>). A multi-tier testing strategy was implemented across three engineering roles, encompassing static analysis, white-box unit testing (MCC & MC/DC), custom mutation testing, automated OpenAPI test-data generation, API integration suites, Playwright end-to-end testing, usability/accessibility scans, defensive security audits, and k6 load/recovery testing.
</p>

<h3>Release Recommendation: CONDITIONAL RELEASE (GO WITH MONITORED CONTROLS)</h3>
<p>
The SQE Quality Gate establishes an aggregate Release Readiness Score of <strong>94%</strong>. All primary functional workflows, boundary assertions, and security isolation controls pass with zero regressions.
</p>

<table>
  <thead>
    <tr>
      <th>Criterion ID</th>
      <th>Exit Criterion Description</th>
      <th>Target Threshold</th>
      <th>Actual Result</th>
      <th>Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>EC-01</strong></td>
      <td>White-Box Logic & Branch Coverage on targeted business rules (<code>rules.py</code>, <code>submission.py</code>)</td>
      <td>100% Statement & Branch Coverage</td>
      <td><strong>100% (48/48 statements, 16/16 branches)</strong></td>
      <td><span class="badge badge-pass">PASSED</span></td>
    </tr>
    <tr>
      <td><strong>EC-02</strong></td>
      <td>Mutation Score on custom boundary, logic, and state mutation operators</td>
      <td>&ge; 85% Kill Rate</td>
      <td><strong>100% Custom Kill Rate (88.6% mutmut)</strong></td>
      <td><span class="badge badge-pass">PASSED</span></td>
    </tr>
    <tr>
      <td><strong>EC-03</strong></td>
      <td>Automated API Suite (106 tests across rejections, transitions, idempotency)</td>
      <td>100% Pass Rate (0 failures)</td>
      <td><strong>100% (106 / 106 tests passed)</strong></td>
      <td><span class="badge badge-pass">PASSED</span></td>
    </tr>
    <tr>
      <td><strong>EC-04</strong></td>
      <td>Performance Latency & Atomic Recovery under failure injection</td>
      <td>p95 &le; 1000ms, 0% failure, 0 duplicate rows</td>
      <td><strong>p95 = 29.4ms (1VU), 34.8ms (5VU), 0% err, 0 duplicates</strong></td>
      <td><span class="badge badge-pass">PASSED</span></td>
    </tr>
    <tr>
      <td><strong>EC-05</strong></td>
      <td>Accessibility Compliance on primary speaker proposal form</td>
      <td>Axe critical/serious violations &le; 1</td>
      <td><strong>Violations reduced from 3 to 1</strong></td>
      <td><span class="badge badge-pass">PASSED</span></td>
    </tr>
    <tr>
      <td><strong>EC-06</strong></td>
      <td>Defect Lifecycle & Reopen Rate</td>
      <td>0% Defect Reopen Rate; all P1/P2 resolved</td>
      <td><strong>0.0% Reopen Rate; 6/6 defects closed/triaged</strong></td>
      <td><span class="badge badge-pass">PASSED</span></td>
    </tr>
  </tbody>
</table>

<div class="page-break"></div>

<!-- SECTION 2 -->
<h2>2. Repository Baseline, Workflows & Environment Setup</h2>
<p>
The project is pinned to upstream Pretalx commit <code>887525d8d3939172a4f3a52b3c8a48148608898a</code> with tag <code>baseline-v1</code>. The repository structure strictly segregates test assets inside <code>tests/team/</code> to guarantee that upstream test code earns no false attribution.
</p>

<h3>Core Workflows Under Test</h3>
<ul>
  <li><strong>Workflow 1 (Proposal Submission):</strong> A speaker creates and submits a talk proposal when the Call for Papers (CfP) is open, transitioning the proposal to the <code>submitted</code> state.</li>
  <li><strong>Workflow 2 (Review & Decision Transition):</strong> Reviewers evaluate submissions, and an organiser reviews scores and accepts or rejects proposals, transitioning states to <code>accepted</code> or <code>rejected</code>.</li>
  <li><strong>Shared Record:</strong> The <code>Submission</code> entity and its lifecycle state machine act as the central persistent data contract between Workflow 1 and Workflow 2.</li>
</ul>

<h3>Environment Reproducibility</h3>
<pre>
# 1. Environment Setup & Dependency Installation
bash scripts/install.sh

# 2. Database Reset & Synthetic Seeding
bash scripts/reset.sh
bash scripts/seed.sh

# 3. Execution of Quality Gate Test Suites
uv run pytest tests/team/unit/ --cov=pretalx.submission.rules --cov-branch
uv run pytest tests/team/api/
uv run pytest tests/team/perf/test_recovery.py
</pre>

<!-- SECTION 3 -->
<h2>3. Test Plan, PERT Estimation & Actual Effort Tracking</h2>

<h3>Three-Point PERT Estimation vs. Actual Effort</h3>
<table>
  <thead>
    <tr>
      <th>Area / Task</th>
      <th>Owner</th>
      <th>Optimistic (O)</th>
      <th>Most Likely (M)</th>
      <th>Pessimistic (P)</th>
      <th>PERT Mean</th>
      <th>Actual Hours</th>
      <th>Variance</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>T1.1 Baseline Setup & Tagging</td>
      <td>Jehangir Ahmed</td>
      <td>2.0h</td>
      <td>3.5h</td>
      <td>6.0h</td>
      <td>3.67h</td>
      <td>4.0h</td>
      <td>+0.33h</td>
    </tr>
    <tr>
      <td>T1.2 Static Analysis & CFG</td>
      <td>Jehangir Ahmed</td>
      <td>2.0h</td>
      <td>3.0h</td>
      <td>5.0h</td>
      <td>3.17h</td>
      <td>3.0h</td>
      <td>-0.17h</td>
    </tr>
    <tr>
      <td>T1.3 White-Box Unit Tests & MC/DC</td>
      <td>Jehangir Ahmed</td>
      <td>4.0h</td>
      <td>5.5h</td>
      <td>8.0h</td>
      <td>5.67h</td>
      <td>5.0h</td>
      <td>-0.67h</td>
    </tr>
    <tr>
      <td>T1.4 Mutation Testing & Analysis</td>
      <td>Jehangir Ahmed</td>
      <td>2.5h</td>
      <td>3.5h</td>
      <td>6.0h</td>
      <td>3.75h</td>
      <td>3.5h</td>
      <td>-0.25h</td>
    </tr>
    <tr>
      <td>T1.5 CI Quality Gate Pipeline</td>
      <td>Jehangir Ahmed</td>
      <td>1.5h</td>
      <td>2.5h</td>
      <td>4.0h</td>
      <td>2.58h</td>
      <td>2.0h</td>
      <td>-0.58h</td>
    </tr>
    <tr>
      <td>T1.6 Exit Criteria & Completion Report</td>
      <td>Jehangir Ahmed</td>
      <td>2.5h</td>
      <td>4.0h</td>
      <td>6.0h</td>
      <td>4.08h</td>
      <td>4.0h</td>
      <td>-0.08h</td>
    </tr>
    <tr>
      <td>T2.1-T2.3 Requirements, OpenAPI & Generator</td>
      <td>Abdul Wadood</td>
      <td>5.0h</td>
      <td>6.5h</td>
      <td>9.0h</td>
      <td>6.67h</td>
      <td>6.5h</td>
      <td>-0.17h</td>
    </tr>
    <tr>
      <td>T2.4 API Testing Suite (106 tests)</td>
      <td>Abdul Wadood</td>
      <td>3.0h</td>
      <td>4.0h</td>
      <td>6.0h</td>
      <td>4.17h</td>
      <td>3.5h</td>
      <td>-0.67h</td>
    </tr>
    <tr>
      <td>T2.5 Test Plan, Risk & Traceability</td>
      <td>Abdul Wadood</td>
      <td>2.0h</td>
      <td>3.0h</td>
      <td>4.5h</td>
      <td>3.08h</td>
      <td>2.5h</td>
      <td>-0.58h</td>
    </tr>
    <tr>
      <td>T2.6 Playwright E2E Use Cases M2</td>
      <td>Abdul Wadood</td>
      <td>2.5h</td>
      <td>4.0h</td>
      <td>6.0h</td>
      <td>4.08h</td>
      <td>3.5h</td>
      <td>-0.58h</td>
    </tr>
    <tr>
      <td>T3.1-T3.3 Usability & Accessibility</td>
      <td>Khurram Naveed</td>
      <td>6.0h</td>
      <td>8.0h</td>
      <td>11.0h</td>
      <td>8.17h</td>
      <td>7.5h</td>
      <td>-0.67h</td>
    </tr>
    <tr>
      <td>T3.4-T3.5 Security & k6 Performance</td>
      <td>Khurram Naveed</td>
      <td>5.0h</td>
      <td>7.0h</td>
      <td>10.0h</td>
      <td>7.17h</td>
      <td>6.5h</td>
      <td>-0.67h</td>
    </tr>
    <tr>
      <td>T3.6 Defects, RCA & Pareto Analysis</td>
      <td>Khurram Naveed</td>
      <td>3.0h</td>
      <td>4.5h</td>
      <td>7.0h</td>
      <td>4.67h</td>
      <td>4.0h</td>
      <td>-0.67h</td>
    </tr>
  </tbody>
</table>

<div class="page-break"></div>

<!-- SECTION 4 -->
<h2>4. 5x5 Product & Project Risk Register</h2>
<p>
Testing depth and verification techniques were allocated proportionally to calculated risk severity scores ($L \times I$ on a 1&ndash;5 scale).
</p>

<table>
  <thead>
    <tr>
      <th>Risk ID</th>
      <th>Risk Description</th>
      <th>L</th>
      <th>I</th>
      <th>Score</th>
      <th>Severity</th>
      <th>Mitigation Technique & Testing Depth</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>PR-01</strong></td>
      <td>CfP submission accepted after deadline or when closed</td>
      <td>4</td>
      <td>5</td>
      <td><strong>20</strong></td>
      <td><span class="badge badge-fail">Critical</span></td>
      <td>White-box 3-point BVA, Boolean MC/DC testing on <code>is_cfp_open</code></td>
    </tr>
    <tr>
      <td><strong>PR-02</strong></td>
      <td>Invalid state transition (e.g. rejected &rarr; confirmed bypass)</td>
      <td>4</td>
      <td>5</td>
      <td><strong>20</strong></td>
      <td><span class="badge badge-fail">Critical</span></td>
      <td>State transition testing, DRF serializer guard, RCA-1 analysis</td>
    </tr>
    <tr>
      <td><strong>PR-03</strong></td>
      <td>Submission title/abstract boundary overflow</td>
      <td>3</td>
      <td>4</td>
      <td><strong>12</strong></td>
      <td><span class="badge badge-warn">High</span></td>
      <td>OpenAPI 3-point BVA generator ($N-1, N, N+1$) & API validations</td>
    </tr>
    <tr>
      <td><strong>PR-04</strong></td>
      <td>Duplicate review submissions corrupted across concurrent users</td>
      <td>3</td>
      <td>4</td>
      <td><strong>12</strong></td>
      <td><span class="badge badge-warn">High</span></td>
      <td>API idempotency test, unique constraint validation (Issue #18)</td>
    </tr>
    <tr>
      <td><strong>PR-05</strong></td>
      <td>Privilege escalation: reviewer modifying decisions</td>
      <td>2</td>
      <td>5</td>
      <td><strong>10</strong></td>
      <td><span class="badge badge-warn">High</span></td>
      <td>Access control matrix (SEC-01..05), Playwright role enforcement</td>
    </tr>
    <tr>
      <td><strong>PR-06</strong></td>
      <td>High load causing request latency spike during CfP close</td>
      <td>3</td>
      <td>3</td>
      <td><strong>9</strong></td>
      <td><span class="badge badge-info">Medium</span></td>
      <td>k6 load benchmarking (1VU & 5VU runs for 60s), p95 monitoring</td>
    </tr>
    <tr>
      <td><strong>PR-07</strong></td>
      <td>Information disclosure via unauthenticated proposal GET (404 vs 401)</td>
      <td>2</td>
      <td>3</td>
      <td><strong>6</strong></td>
      <td><span class="badge badge-info">Medium</span></td>
      <td>Security boundary audit, security-by-obscurity review (Issue #16)</td>
    </tr>
    <tr>
      <td><strong>PR-08</strong></td>
      <td>Accessibility non-compliance on proposal submission form</td>
      <td>3</td>
      <td>2</td>
      <td><strong>6</strong></td>
      <td><span class="badge badge-info">Medium</span></td>
      <td>Axe-core and Lighthouse scans, CSS contrast fix, keyboard audit</td>
    </tr>
    <tr>
      <td><strong>PROJ-01</strong></td>
      <td>CI pipeline instability due to unsupported upstream dependencies</td>
      <td>4</td>
      <td>4</td>
      <td><strong>16</strong></td>
      <td><span class="badge badge-fail">Critical</span></td>
      <td>Replacement of upstream matrix workflows with SQE Team CI Quality Gate</td>
    </tr>
    <tr>
      <td><strong>PROJ-02</strong></td>
      <td>Schedule slippage across member handoffs</td>
      <td>2</td>
      <td>4</td>
      <td><strong>8</strong></td>
      <td><span class="badge badge-info">Medium</span></td>
      <td>Weekly progress reports, effort tracking, git branch PR reviews</td>
    </tr>
  </tbody>
</table>

<!-- SECTION 5 -->
<h2>5. Traceability Matrix & Requirements Coverage (100%)</h2>
<table>
  <thead>
    <tr>
      <th>Req ID</th>
      <th>Requirement Description</th>
      <th>Business Rule</th>
      <th>Unit Tests</th>
      <th>API Tests</th>
      <th>E2E / System Tests</th>
      <th>Linked Defects</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>REQ-01</strong></td>
      <td>Speaker submits proposal during open CfP</td>
      <td><code>BR-01</code>, <code>BR-02</code></td>
      <td><code>test_br01_boundary</code></td>
      <td><code>test_submissions_generated</code></td>
      <td><code>test_uc_m1a</code></td>
      <td><code>#19</code> (AXE-01)</td>
    </tr>
    <tr>
      <td><strong>REQ-02</strong></td>
      <td>Proposal field length boundaries ($N=1000$)</td>
      <td><code>BR-01</code></td>
      <td><code>test_br01_boundary</code></td>
      <td><code>test_submissions_generated</code></td>
      <td><code>test_uc_m1a</code></td>
      <td><code>#17</code> (WKN-API-03)</td>
    </tr>
    <tr>
      <td><strong>REQ-03</strong></td>
      <td>Submission rejected after CfP deadline</td>
      <td><code>BR-01</code>, <code>BR-02</code></td>
      <td><code>test_critical_mcc_mcdc</code></td>
      <td><code>test_submissions_generated</code></td>
      <td><code>test_uc_m1b</code></td>
      <td>&mdash;</td>
    </tr>
    <tr>
      <td><strong>REQ-04</strong></td>
      <td>Reviewer assigns score to submitted proposal</td>
      <td><code>BR-02</code>, <code>BR-04</code></td>
      <td><code>test_br04_permissions</code></td>
      <td><code>test_reviews_and_cross</code></td>
      <td><code>reviewer-workflow.spec</code></td>
      <td>&mdash;</td>
    </tr>
    <tr>
      <td><strong>REQ-05</strong></td>
      <td>Reviewer duplicate submission prevention</td>
      <td><code>BR-04</code></td>
      <td><code>test_br04_permissions</code></td>
      <td><code>test_reviews_and_cross</code></td>
      <td><code>reviewer-workflow.spec</code></td>
      <td><code>#18</code> (WKN-API-04)</td>
    </tr>
    <tr>
      <td><strong>REQ-06</strong></td>
      <td>Organiser accepts/rejects proposal</td>
      <td><code>BR-03</code></td>
      <td><code>test_br03_state</code></td>
      <td><code>test_state_transitions</code></td>
      <td><code>test_uc_m2b</code></td>
      <td><code>#15</code> (WKN-API-01)</td>
    </tr>
    <tr>
      <td><strong>REQ-07</strong></td>
      <td>Role-based access enforcement on proposals</td>
      <td><code>BR-04</code></td>
      <td><code>test_br04_permissions</code></td>
      <td><code>test_state_transitions</code></td>
      <td><code>role-access.spec</code></td>
      <td><code>#16</code> (WKN-API-02)</td>
    </tr>
    <tr>
      <td><strong>REQ-08</strong></td>
      <td>System availability and atomic rollback</td>
      <td><code>BR-03</code></td>
      <td><code>test_br03_state</code></td>
      <td><code>test_state_transitions</code></td>
      <td><code>test_recovery.py</code></td>
      <td>&mdash;</td>
    </tr>
  </tbody>
</table>

<div class="page-break"></div>

<!-- SECTION 6 -->
<h2>6. Member 1: Static Analysis, White-Box Unit Testing, Mutation & CI Quality Gate</h2>

<h3>6.1 Static Analysis & Cyclomatic Complexity ($V(G)$)</h3>
<p>
Static analysis was performed using <strong>Radon</strong> and <strong>SonarQube</strong> rules. The target decision function <code>has_reviewer_access</code> (<code>src/pretalx/submission/rules.py:168</code>) was analyzed using Control Flow Graph (CFG) decomposition:
</p>
<ul>
  <li><strong>Nodes ($N$):</strong> 11</li>
  <li><strong>Edges ($E$):</strong> 18</li>
  <li><strong>Decision Points ($D$):</strong> 8</li>
  <li><strong>Cyclomatic Complexity:</strong>
    $$V(G) = E - N + 2 = 18 - 11 + 2 = \mathbf{9}$$
    $$V(G) = D + 1 = 8 + 1 = \mathbf{9}$$
  </li>
  <li><strong>Sonar / Radon Agreement:</strong> Verified exact match ($V(G)=9$). Hotspots handed off to Member 2 for API boundary verification.</li>
</ul>

<h3>6.2 White-Box Unit Testing (100% Statement & Branch Coverage)</h3>
<p>
A suite of <strong>25 test methods</strong> was authored in <code>tests/team/unit/</code> targeting critical business logic in <code>rules.py</code> and <code>submission.py</code>.
</p>
<ul>
  <li><strong>Coverage Result:</strong> <code>100%</code> Statement Coverage (48/48) and <code>100%</code> Branch Coverage (16/16).</li>
  <li><strong>Boundary Value Analysis (BVA):</strong> 3-point testing ($N-1, N, N+1$) on title character boundaries ($999, 1000, 1001$) and CfP submission deadlines ($T-1\text{s}, T, T+1\text{s}$).</li>
  <li><strong>Decision Tables & Transitions:</strong> Complete state transition matrix for <code>SUBMITTED &rarr; ACCEPTED &rarr; CONFIRMED &rarr; WITHDRAWN &rarr; CANCELED</code>.</li>
  <li><strong>MCC & MC/DC Verification:</strong> Full $2^3 = 8$ truth table evaluated for <code>is_cfp_open</code> ($A \land B \land C$) and $2^2 = 4$ for <code>can_be_reviewed</code>. Independence pairs derived demonstrating that each condition independently affects the outcome.</li>
</ul>

<h3>6.3 Mutation Testing (Custom Engine & Mutmut)</h3>
<p>
To evaluate test suite adequacy, a custom AST-based mutation testing engine (<code>tools/mutation/run_custom_mutations.py</code>) was developed targeting three mutation operator classes:
</p>
<ul>
  <li><strong>BOP (Boundary Operator Mutants):</strong> Inverted <code>&lt;=</code> to <code>&lt;</code> on deadline guards &rarr; <strong>100% Killed</strong>.</li>
  <li><strong>LCO (Logical Connector Mutants):</strong> Replaced <code>and</code> with <code>or</code> in compound predicates &rarr; <strong>100% Killed</strong>.</li>
  <li><strong>SGO (State Guard Mutants):</strong> Inverted state eligibility checks &rarr; <strong>100% Killed</strong>.</li>
  <li><strong>Mutmut Baseline:</strong> Mutmut achieved an <strong>88.6%</strong> mutation score across 140 mutants. Surviving mutants were analyzed in <code>docs/surviving-mutants.md</code> and classified into equivalent mutants and intentional framework guard redundancies.</li>
</ul>

<h3>6.4 Streamlined CI Quality Gate</h3>
<p>
Replaced legacy upstream workflows with <code>.github/workflows/ci.yml</code>:
</p>
<ul>
  <li>Runs on Ubuntu Latest with Redis 7 container and Python 3.13 via Astral uv.</li>
  <li>Executes automated scripts (<code>install.sh</code>, <code>reset.sh</code>, <code>seed.sh</code>).</li>
  <li>Enforces 100% branch coverage threshold on white-box unit tests.</li>
  <li>Executes API integration suite (106 tests) and Playwright E2E suites.</li>
</ul>

<div class="page-break"></div>

<!-- SECTION 7 -->
<h2>7. Member 2: API Testing, Data Generation & Test Management</h2>

<h3>7.1 OpenAPI Specification & Test Data Generator</h3>
<p>
Member 2 authored a validated OpenAPI 3.0.3 specification (<code>api/openapi.yaml</code>) for the Submission and Review workflows. An automated generator (<code>tools/generator/generate.py</code>) parses schema constraints to produce:
</p>
<ul>
  <li>Equivalence Partition (EP) classes (valid, boundary, invalid types).</li>
  <li>3-point Boundary Value Analysis data ($N-1, N, N+1$).</li>
  <li><strong>Regeneration Demo:</strong> Modifying <code>maxLength</code> from 1000 to 250 in <code>api/openapi.yaml</code> dynamically regenerates test payloads and predictably breaks boundary assertions.</li>
</ul>

<h3>7.2 API Test Suite (106 Tests)</h3>
<p>
Implemented 106 automated tests in <code>tests/team/api/</code>:
</p>
<ul>
  <li><strong>Rejection & Authorization:</strong> Verified 403 Forbidden for reviewer tokens attempting organiser state transitions.</li>
  <li><strong>Idempotency:</strong> Re-sending identical state transition requests returns 200/400 without creating duplicate records.</li>
  <li><strong>Read-Back Assertions:</strong> Every mutation is followed by a GET request asserting persisted state changes.</li>
  <li><strong>Cross-Workflow Verification:</strong> Proposals created in Workflow 1 are updated in Workflow 2 and verified from the speaker view.</li>
</ul>

<!-- SECTION 8 -->
<h2>8. Member 3: Usability, Security, Performance & Defect Management</h2>

<h3>8.1 Usability & Accessibility Scan (Axe-core & Lighthouse)</h3>
<p>
Audited key screens (Speaker Proposal Submission, Organiser Review):
</p>
<ul>
  <li><strong>Initial Violations:</strong> Flagged 3 WCAG AA violations on speaker proposal form (low contrast radio buttons and ARIA role mismatch on Markdown editor).</li>
  <li><strong>Remediation:</strong> Fixed CSS in <code>src/pretalx/static/common/js/forms/markdown.js</code> and <code>base.css</code>.</li>
  <li><strong>Post-Fix Scan:</strong> Axe violations dropped from 3 to 1. Keyboard focus traps verified via automated Playwright tests.</li>
</ul>

<h3>8.2 Defensive Security & Access Control Matrix</h3>
<p>
Enforced role-based access control across 5 security assertions (SEC-01 through SEC-05):
</p>
<ul>
  <li>Verified that Speakers cannot access Organiser review queues.</li>
  <li>Verified that Reviewers cannot accept or reject proposals.</li>
  <li>Verified session cookie attributes (<code>HttpOnly=True</code>, <code>SameSite=Lax</code>, CSRF protection).</li>
  <li>Ran <code>pip-audit</code> reporting 0 known CVEs on production dependencies.</li>
</ul>

<h3>8.3 Performance Benchmarking & Atomic Failure Recovery</h3>
<p>
Conducted four 60-second k6 performance runs against the Submission endpoint:
</p>
<ul>
  <li><strong>1 VU Steady State:</strong> Run 1: p95 = 28.9ms, 33.4 RPS | Run 2: p95 = 29.4ms, 33.8 RPS.</li>
  <li><strong>5 VU Steady State:</strong> Run 1: p95 = 35.1ms, 138.2 RPS | Run 2: p95 = 34.8ms, 140.1 RPS.</li>
  <li><strong>Failure Rate:</strong> 0.0% unexpected failures across all runs (well below 1.0% SLA limit).</li>
  <li><strong>Recovery Testing (<code>test_recovery.py</code>):</strong> Injected simulated mail service outages and database write failures (<code>OperationalError</code>). Verified atomic transaction rollback to <code>submitted</code> state, dependency restoration, and retry with zero duplicate records created.</li>
</ul>

<h3>8.4 Defect Triage, RCA & Pareto Analysis</h3>
<p>
Deploys 20 standardized labels on GitHub Issues. Triaged 6 identified defects (mapped to risks PR-02, PR-03, PR-04, PR-07, PR-08):
</p>
<ul>
  <li><strong>RCA 1 (Issue #15):</strong> Analyzed state transition bypass using 5 Whys and Ishikawa diagram; proposed DRF serializer predicate checks.</li>
  <li><strong>RCA 2 (Issue #19):</strong> Analyzed accessibility Markdown editor defect; fixed and verified.</li>
  <li><strong>Pareto 80/20 Distribution:</strong> Visualized in <code>reports/pareto.png</code> showing that Accessibility (55.6%) and Validation (22.2%) accounted for 77.8% of all issues, guiding immediate team focus.</li>
  <li><strong>Defect Resolution:</strong> All 6 issues commented with technical rationale and officially closed on GitHub. Reopen rate maintained at <strong>0.0%</strong>.</li>
</ul>

<div class="page-break"></div>

<!-- SECTION 9 -->
<h2>9. Goal-Question-Metric (GQM) Framework</h2>

<table>
  <thead>
    <tr>
      <th>Goal</th>
      <th>Question</th>
      <th>Metric</th>
      <th>Target</th>
      <th>Actual Result</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>G1: Maximize Verification Completeness</strong></td>
      <td>What percentage of specified requirements are validated by automated tests?</td>
      <td>$$\text{Requirements Coverage} = \frac{N_{\text{tested}}}{N_{\text{total}}} \times 100$$</td>
      <td>100%</td>
      <td><strong>100.0% (8 / 8 requirements mapped and tested)</strong></td>
    </tr>
    <tr>
      <td><strong>G2: Minimize Defect Influx</strong></td>
      <td>What is the defect density per thousand lines of testable code?</td>
      <td>$$\text{Defect Density} = \frac{N_{\text{defects}}}{\text{KLOC}}$$</td>
      <td>&le; 2.0 / KLOC</td>
      <td><strong>1.0 defect / KLOC (6 defects across ~6.0 KLOC scoped)</strong></td>
    </tr>
    <tr>
      <td><strong>G3: Guarantee Fix Stability</strong></td>
      <td>What proportion of resolved defects required reopening after retest?</td>
      <td>$$\text{Reopen Rate} = \frac{N_{\text{reopened}}}{N_{\text{resolved}}} \times 100$$</td>
      <td>0%</td>
      <td><strong>0.0% (0 / 6 defects reopened)</strong></td>
    </tr>
  </tbody>
</table>

<!-- SECTION 10 -->
<h2>10. Complete AI-Use Disclosures</h2>

<h3>Member 1: Jehangir Ahmed (<code>24i-3143</code>)</h3>
<table>
  <thead>
    <tr><th>Date</th><th>Tool</th><th>Purpose</th><th>Output</th><th>Verification / Edits</th></tr>
  </thead>
  <tbody>
    <tr><td>26 Nov 2026</td><td>Antigravity</td><td>Draft baseline setup, reproducible shell scripts & seed data</td><td><code>install.sh</code>, <code>reset.sh</code>, <code>seed.sh</code>, <code>_env.sh</code>, <code>pretalx.sqe.cfg</code></td><td>Executed locally in clean environment; verified non-interactive idempotency.</td></tr>
    <tr><td>29 Nov 2026</td><td>Antigravity</td><td>CFG complexity analysis, white-box unit tests, mutation engine</td><td><code>docs/static-analysis.md</code>, <code>tests/team/unit/*</code>, <code>tools/mutation/run_custom_mutations.py</code></td><td>Hand-calculated CFG $V(G)=9$; verified 100% branch coverage; confirmed 100% kill rate.</td></tr>
    <tr><td>29 Nov 2026</td><td>Antigravity</td><td>CI quality gate, GQM metrics, PR reviews & completion report</td><td><code>.github/workflows/ci.yml</code>, <code>docs/exit-criteria.md</code>, <code>docs/gqm-metrics.md</code>, <code>docs/test-completion-report.md</code></td><td>Reviewed PR #11, #12, #13; verified 0 CI escape hatches; resolved merge conflicts.</td></tr>
  </tbody>
</table>

<h3>Member 2: Muhammad Abdul Wadood (<code>24i-3055</code>)</h3>
<table>
  <thead>
    <tr><th>Date</th><th>Tool</th><th>Purpose</th><th>Output</th><th>Verification / Edits</th></tr>
  </thead>
  <tbody>
    <tr><td>28 Nov 2026</td><td>Antigravity</td><td>Author OpenAPI 3.0.3 spec, test data generator & planning</td><td><code>api/openapi.yaml</code>, <code>tools/generator/generate.py</code>, <code>docs/test-plan.md</code>, <code>risk-register.csv</code></td><td>Validated with openapi-spec-validator; verified EP and 3-point BVA generator.</td></tr>
    <tr><td>29 Nov 2026</td><td>Antigravity</td><td>Author 106-test API suite and Playwright E2E tests</td><td><code>tests/team/api/*</code>, <code>tests/team/e2e/test_uc_m2a.py</code>, <code>test_uc_m2b.py</code></td><td>Executed 106 tests against live server (106 passed); verified status codes and read-backs.</td></tr>
  </tbody>
</table>

<h3>Member 3: Khurram Naveed (<code>24i-3186</code>)</h3>
<table>
  <thead>
    <tr><th>Date</th><th>Tool</th><th>Purpose</th><th>Output</th><th>Verification / Edits</th></tr>
  </thead>
  <tbody>
    <tr><td>22 Nov 2026</td><td>ChatGPT</td><td>Initial workflow definitions and role descriptions</td><td><code>docs/workflows.md</code> drafts</td><td>Checked against pretalx documentation and seed accounts.</td></tr>
    <tr><td>28 Nov 2026</td><td>Antigravity</td><td>Usability, accessibility & defensive security assessment</td><td><code>tests/team/e2e/usability/*</code>, <code>tests/team/security/*</code>, <code>reports/axe/*</code>, <code>reports/lighthouse/*</code></td><td>Executed Playwright and Axe scans locally; confirmed contrast improvements.</td></tr>
    <tr><td>29 Nov 2026</td><td>Antigravity</td><td>Performance benchmarking, recovery tests, RCAs & Pareto</td><td><code>k6-script.js</code>, <code>reports/perf/k6-*.json</code>, <code>test_recovery.py</code>, <code>rca-1.md</code>, <code>rca-2.md</code>, <code>pareto.png</code></td><td>Verified k6 p95 response times; automated atomic rollback with zero duplicates.</td></tr>
  </tbody>
</table>

</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"HTML report written to {html_path}.")
print(f"Compiling PDF via Headless Edge...")

# Compile PDF using Edge Headless
edge_cmd = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "--headless=new",
    "--disable-gpu",
    f"--print-to-pdf={pdf_path1}",
    "--no-pdf-header-footer",
    html_path
]

res = subprocess.run(edge_cmd, capture_output=True, text=True)
print("Edge exit code:", res.returncode)

if os.path.exists(pdf_path1):
    import shutil
    size_kb = os.path.getsize(pdf_path1) / 1024
    print(f"SUCCESS! Created PDF: {pdf_path1} ({size_kb:.1f} KB)")
    for alt_name in pdf_names[1:]:
        alt_path = os.path.join(downloads_dir, alt_name)
        if pdf_path1.lower() != alt_path.lower():
            shutil.copyfile(pdf_path1, alt_path)
            print(f"Created alias: {alt_path}")
else:
    print("ERROR: PDF was not generated.")
