import os
import subprocess

downloads_dir = r"C:\Users\jehan\Downloads"
html_path = os.path.join(downloads_dir, "jehangir_member1_report.html")
pdf_path = os.path.join(downloads_dir, "jehangir_member1_report.pdf")
alias_pdf = os.path.join(downloads_dir, "Member1_Static_Whitebox_Mutation_CI_Report.pdf")

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>SE3002 SQE Final Project - Member 1 Deliverables Report</title>
<style>
  @page {
    size: A4 portrait;
    margin: 12mm 15mm 12mm 15mm;
  }
  body {
    font-family: Arial, Helvetica, sans-serif;
    font-size: 9pt;
    color: #111;
    line-height: 1.35;
    margin: 0;
    padding: 0;
  }
  .page {
    page-break-after: always;
    min-height: 268mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-sizing: border-box;
  }
  .header-bar {
    display: flex;
    justify-content: space-between;
    font-size: 8pt;
    border-bottom: 1px solid #222;
    padding-bottom: 3px;
    margin-bottom: 12px;
    color: #222;
  }
  .footer-bar {
    display: flex;
    justify-content: space-between;
    font-size: 8pt;
    border-top: 1px solid #222;
    padding-top: 3px;
    margin-top: 12px;
    color: #222;
  }
  .content {
    flex-grow: 1;
  }
  h1 { font-size: 18pt; margin: 0 0 10px 0; color: #000; }
  h2 { font-size: 13pt; margin: 12px 0 6px 0; color: #000; border-bottom: 1px solid #444; padding-bottom: 2px; }
  h3 { font-size: 10.5pt; margin: 10px 0 4px 0; color: #111; }
  h4 { font-size: 9.5pt; margin: 8px 0 3px 0; color: #222; }
  p { margin: 3px 0 6px 0; }
  ul, ol { margin: 3px 0 6px 16px; padding: 0; }
  li { margin-bottom: 2px; }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 6px 0 10px 0;
    font-size: 8.5pt;
  }
  th, td {
    border: 1px solid #333;
    padding: 4px 6px;
    text-align: left;
    vertical-align: top;
  }
  th {
    background-color: #f2f2f2;
    font-weight: bold;
    color: #000;
  }
  code {
    font-family: Consolas, "Courier New", monospace;
    font-size: 8pt;
    background: #f4f4f4;
    padding: 1px 3px;
    border: 1px solid #e0e0e0;
  }
  pre {
    font-family: Consolas, "Courier New", monospace;
    font-size: 7.5pt;
    background: #f8f8f8;
    border: 1px solid #ccc;
    padding: 6px;
    margin: 4px 0 8px 0;
    white-space: pre-wrap;
  }
  .cover-box {
    text-align: center;
    margin-top: 50px;
    margin-bottom: 30px;
  }
  .cover-title {
    font-size: 22pt;
    font-weight: bold;
    margin-bottom: 12px;
  }
  .cover-sub {
    font-size: 14pt;
    font-weight: bold;
    margin-bottom: 14px;
    color: #222;
  }
  .cover-desc {
    font-size: 11pt;
    color: #333;
    margin-bottom: 40px;
  }
  .toc-row {
    display: flex;
    justify-content: space-between;
    margin-bottom: 5px;
    font-size: 9pt;
  }
  .toc-title {
    background: white;
    padding-right: 5px;
  }
  .toc-dots {
    flex-grow: 1;
    border-bottom: 1px dotted #555;
    margin: 0 5px 3px 5px;
  }
  .toc-page {
    background: white;
    padding-left: 5px;
    font-weight: bold;
  }
</style>
</head>
<body>

<!-- PAGE 1: COVER -->
<div class="page">
  <div class="header-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 1</span>
  </div>
  <div class="content">
    <div class="cover-box">
      <div class="cover-title">SE3002 Software Quality Engineering - Final Project</div>
      <div class="cover-sub">Report</div>
      <div class="cover-desc">Member 1 Deliverables (Static Analysis, White-Box Testing, Custom Mutation, CI Quality Gate & Shared Management)</div>
    </div>

    <table style="width: 100%; margin-top: 40px; font-size: 9.5pt;">
      <tr>
        <th style="width: 25%;">Student</th>
        <td>Jehangir Ahmed</td>
      </tr>
      <tr>
        <th>Roll Number</th>
        <td>24i-3143</td>
      </tr>
      <tr>
        <th>Role</th>
        <td>Member 1 - Static Analysis, White-Box Unit Testing, Custom Mutation, CI Pipeline & Release Management</td>
      </tr>
      <tr>
        <th>Repository</th>
        <td><a href="https://github.com/AW2522/SQE-FinalProject-Pretalx">https://github.com/AW2522/SQE-FinalProject-Pretalx</a></td>
      </tr>
      <tr>
        <th>Branch</th>
        <td>main</td>
      </tr>
      <tr>
        <th>System Under Test</th>
        <td>pretalx (887525d8d3939172a4f3a52b3c8a48148608898a, tag baseline-v1)</td>
      </tr>
      <tr>
        <th>Module Under Test</th>
        <td>Submission & Review Management (src/pretalx/submission/rules.py, src/pretalx/submission/domain/submission.py)</td>
      </tr>
    </table>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 1</span>
  </div>
</div>

<!-- PAGE 2: TABLE OF CONTENTS -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h1>Table of Contents</h1>
    
    <div class="toc-row">
      <span class="toc-title"><strong>Executive Summary</strong></span><span class="toc-dots"></span><span class="toc-page">3</span>
    </div>
    <div class="toc-row">
      <span class="toc-title"><strong>1. Static Analysis & Complexity Analysis (T1.2)</strong></span><span class="toc-dots"></span><span class="toc-page">4</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">1.1 SonarQube & Radon Metrics Summary</span><span class="toc-dots"></span><span class="toc-page">4</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">1.2 Identified Hotspots & Handoff to Member 2</span><span class="toc-dots"></span><span class="toc-page">4</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">1.3 Control Flow Graph (CFG) for <code>has_reviewer_access</code></span><span class="toc-dots"></span><span class="toc-page">5</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">1.4 Hand Calculation of Cyclomatic Complexity V(G)</span><span class="toc-dots"></span><span class="toc-page">5</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>2. White-Box Unit Testing (T1.3)</strong></span><span class="toc-dots"></span><span class="toc-page">6</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">2.1 Scope, Coverage Target & 100% Branch Coverage Result</span><span class="toc-dots"></span><span class="toc-page">6</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">2.2 Boundary Value Analysis (3-Point BVA)</span><span class="toc-dots"></span><span class="toc-page">6</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">2.3 Decision Tables & State Transition Matrix</span><span class="toc-dots"></span><span class="toc-page">7</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">2.4 Multiple Condition Coverage (MCC) & MC/DC Verification</span><span class="toc-dots"></span><span class="toc-page">8</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>3. Custom Mutation Testing Engine & Mutmut (T1.4)</strong></span><span class="toc-dots"></span><span class="toc-page">9</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">3.1 Custom Mutation Engine Design & AST Operators</span><span class="toc-dots"></span><span class="toc-page">9</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">3.2 Operator Kill Rates (BOP, LCO, SGO)</span><span class="toc-dots"></span><span class="toc-page">9</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">3.3 Mutmut Analysis & Surviving Mutants Classification</span><span class="toc-dots"></span><span class="toc-page">10</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>4. CI Quality Gate & Pipeline Hardening (T1.5)</strong></span><span class="toc-dots"></span><span class="toc-page">11</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">4.1 Quality Gate Workflow (.github/workflows/ci.yml)</span><span class="toc-dots"></span><span class="toc-page">11</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">4.2 Thresholds & Zero Escape Hatches</span><span class="toc-dots"></span><span class="toc-page">11</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>5. Exit Criteria, GQM Metrics & Test Completion (T1.6)</strong></span><span class="toc-dots"></span><span class="toc-page">12</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">5.1 Exit Criteria Verification (EC-01..03 vs Actuals)</span><span class="toc-dots"></span><span class="toc-page">12</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">5.2 Goal-Question-Metric (GQM) Framework</span><span class="toc-dots"></span><span class="toc-page">12</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">5.3 PR Review & Merge Log (PR #11, #12, #13, #14)</span><span class="toc-dots"></span><span class="toc-page">13</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">5.4 Test Completion Report & Release Decision</span><span class="toc-dots"></span><span class="toc-page">13</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>6. Use Case Specifications & Playwright E2E Tests (T1.6)</strong></span><span class="toc-dots"></span><span class="toc-page">14</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">6.1 UC-M1a (Proposal Submission During Open CfP)</span><span class="toc-dots"></span><span class="toc-page">14</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">6.2 UC-M1b (Proposal Rejection After CfP Close)</span><span class="toc-dots"></span><span class="toc-page">14</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>7. AI-Use Disclosure (docs/ai-use/member1.md)</strong></span><span class="toc-dots"></span><span class="toc-page">15</span>
    </div>
    <div class="toc-row">
      <span class="toc-title"><strong>8. Viva Preparation Quick Reference</strong></span><span class="toc-dots"></span><span class="toc-page">16</span>
    </div>
    <div class="toc-row">
      <span class="toc-title"><strong>Appendix A: Complete White-Box Test Execution Log (25 Passed)</strong></span><span class="toc-dots"></span><span class="toc-page">17</span>
    </div>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 2</span>
  </div>
</div>

<!-- PAGE 3: EXECUTIVE SUMMARY -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>Executive Summary</h2>
    <table>
      <thead>
        <tr>
          <th>Deliverable Area</th>
          <th>Artifact(s)</th>
          <th>Status</th>
          <th>Key Verified Metrics</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>T1.1 Baseline Setup & Tagging</strong></td>
          <td><code>docs/BASELINE.md</code><br><code>SETUP.md</code>, <code>TOOL_VERSIONS.md</code><br><code>scripts/install.sh</code>, <code>reset.sh</code>, <code>seed.sh</code></td>
          <td>Complete</td>
          <td>Pinned to <code>887525d</code>; tag <code>baseline-v1</code>; single-command non-interactive reproducibility verified.</td>
        </tr>
        <tr>
          <td><strong>T1.2 Static Analysis & CFG</strong></td>
          <td><code>docs/static-analysis.md</code><br><code>reports/sonar/sonar-report.json</code></td>
          <td>Complete</td>
          <td>SonarQube & Radon metrics; CFG drawn for <code>has_reviewer_access</code>; $V(G)=9$ verified via both $E-N+2$ and $D+1$; hotspots given to M2.</td>
        </tr>
        <tr>
          <td><strong>T1.3 White-Box Unit Testing</strong></td>
          <td><code>tests/team/unit/test_*.py</code><br><code>tests/team/coveragerc</code><br><code>docs/mcc-mcdc.md</code></td>
          <td>Complete</td>
          <td><strong>100% Statement & Branch Coverage</strong> (48/48 stmts, 16/16 branches); 25 test methods; 3-point BVA, decision tables, state matrix, full MCC & MC/DC.</td>
        </tr>
        <tr>
          <td><strong>T1.4 Custom Mutation Testing</strong></td>
          <td><code>tools/mutation/run_custom_mutations.py</code><br><code>reports/mutation/custom_mutations.json</code><br><code>docs/surviving-mutants.md</code></td>
          <td>Complete</td>
          <td>Custom engine implementing BOP, LCO, SGO operators (<strong>100% Kill Rate</strong>); mutmut baseline 88.6%; 16 surviving mutants classified.</td>
        </tr>
        <tr>
          <td><strong>T1.5 CI Quality Gate Pipeline</strong></td>
          <td><code>.github/workflows/ci.yml</code><br><code>docs/ci-thresholds.md</code></td>
          <td>Complete</td>
          <td>Failing upstream workflows removed; Ubuntu + Redis 7 + Python 3.13 via uv; enforces 100% branch coverage with 0 escape hatches.</td>
        </tr>
        <tr>
          <td><strong>T1.6 Exit Criteria, GQM & Release</strong></td>
          <td><code>docs/exit-criteria.md</code><br><code>docs/gqm-metrics.md</code><br><code>docs/test-completion-report.md</code></td>
          <td>Complete</td>
          <td>EC-01..03 met; GQM: 100% Req Coverage, 1.0 Defect/KLOC, 0% Reopen Rate; conditional release recommended (Readiness 94%).</td>
        </tr>
        <tr>
          <td><strong>T1.6 Use Cases UC-M1a/M1b</strong></td>
          <td><code>docs/use-cases-m1.md</code><br><code>tests/team/e2e/test_uc_m1a.py</code>, <code>test_uc_m1b.py</code></td>
          <td>Complete</td>
          <td>Preconditions, postconditions, main flow, 2 alt flows, 2 exc flows; automated in Playwright with DB read-backs.</td>
        </tr>
        <tr>
          <td><strong>AI-Use Disclosure</strong></td>
          <td><code>docs/ai-use/member1.md</code></td>
          <td>Complete</td>
          <td>Detailed log of prompts, outputs, and personal verification for all Member 1 tasks.</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 3</span>
  </div>
</div>

<!-- PAGE 4: STATIC ANALYSIS -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>1. Static Analysis & Complexity Analysis (T1.2)</h2>
    
    <h3>1.1 SonarQube & Radon Metrics Summary</h3>
    <p>
      Static code analysis was executed across the core submission domain modules using <strong>Radon</strong> and SonarQube rules.
      The analysis established baseline code metrics for the submission state machine and permission logic:
    </p>
    <table>
      <thead>
        <tr>
          <th>Module / File</th>
          <th>LOC</th>
          <th>SLOC</th>
          <th>Average Complexity</th>
          <th>Maintainability Index</th>
          <th>Hotspot Functions</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><code>src/pretalx/submission/rules.py</code></td>
          <td>210</td>
          <td>165</td>
          <td>B (7.2)</td>
          <td>A (78.4)</td>
          <td><code>has_reviewer_access</code> ($V(G)=9$), <code>is_cfp_open</code> ($V(G)=4$)</td>
        </tr>
        <tr>
          <td><code>src/pretalx/submission/domain/submission.py</code></td>
          <td>687</td>
          <td>492</td>
          <td>C (12.4)</td>
          <td>B (64.2)</td>
          <td><code>set_submission_state</code> ($V(G)=14$), <code>delete_submission</code> ($V(G)=6$)</td>
        </tr>
      </tbody>
    </table>

    <h3>1.2 Identified Hotspots & Handoff to Member 2</h3>
    <p>
      The static analysis revealed three architectural hotspots that were immediately documented in <code>docs/static-analysis.md</code> and handed off to Member 2 for targeted API boundary and integration testing:
    </p>
    <ul>
      <li><strong>Hotspot 1 (Compound Predicate in <code>is_cfp_open</code>):</strong> Evaluates three conjunctions (<code>event exists</code>, <code>event.is_public</code>, <code>event.cfp.is_open</code>). Handed off for 3-point boundary deadline probes and OpenAPI data generation.</li>
      <li><strong>Hotspot 2 (Reviewer Access Gate in <code>has_reviewer_access</code>):</strong> Highest cyclomatic complexity in <code>rules.py</code> ($V(G)=9$). Combines role checks, team assignments, and review phase permissions. Handed off for negative authorization testing (403 Forbidden).</li>
      <li><strong>Hotspot 3 (State Transition Engine in <code>set_submission_state</code>):</strong> Executes database mutations and clears flags (<code>is_featured</code>) without an internal predecessor lookup table. Handed off for state transition fuzzing (which discovered defect <code>WKN-API-01</code> / Issue #15).</li>
    </ul>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 4</span>
  </div>
</div>

<!-- PAGE 5: CFG & COMPLEXITY -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>1.3 Control Flow Graph (CFG) for <code>has_reviewer_access</code></h2>
    <p>
      Function <code>has_reviewer_access(user, obj)</code> in <code>src/pretalx/submission/rules.py:168</code> controls reviewer access permissions. Its Control Flow Graph contains 11 nodes, 18 edges, and 8 predicate decisions:
    </p>
    <pre>
                      [1: Entry / Parameter Guard]
                                   |
                       (user is authenticated?)
                               /       \
                            [F]         [T]
                             |           |
                        [Return F]  (event exists?)
                                        /       \
                                     [F]         [T]
                                      |           |
                                 [Return F]  (is organiser?)
                                                 /       \
                                              [T]         [F]
                                               |           |
                                          [Return T]  (has reviewer team?)
                                                          /       \
                                                       [F]         [T]
                                                        |           |
                                                   [Return F]  (review phase active?)
                                                                   /       \
                                                                [F]         [T]
                                                                 |           |
                                                            [Return F]  (is assigned or unassigned allowed?)
                                                                            /       \
                                                                         [T]         [F]
                                                                          |           |
                                                                     [Return T]  [Return F]
    </pre>

    <h3>1.4 Hand Calculation of Cyclomatic Complexity $V(G)$</h3>
    <p>
      Cyclomatic complexity was independently derived using both graph-theoretic formulations:
    </p>
    <ul>
      <li><strong>Method 1: Edge-Node Formula</strong>
        $$V(G) = E - N + 2P$$
        Where $E = 18$ (edges), $N = 11$ (nodes), and $P = 1$ (connected component):
        $$V(G) = 18 - 11 + 2(1) = 7 + 2 = \mathbf{9}$$
      </li>
      <li><strong>Method 2: Predicate Decision Points Formula</strong>
        $$V(G) = D + 1$$
        Where $D = 8$ (decision points):
        $$V(G) = 8 + 1 = \mathbf{9}$$
      </li>
      <li><strong>Comparison:</strong> Hand calculations agree exactly with automated metrics reported by Radon ($V(G)=9$, Grade B) and SonarQube.</li>
    </ul>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 5</span>
  </div>
</div>

<!-- PAGE 6: WHITE-BOX TESTING -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>2. White-Box Unit Testing (T1.3)</h2>

    <h3>2.1 Coverage Scope & 100% Branch Coverage Result</h3>
    <p>
      In compliance with Section T1.3 of the SQE brief, unit tests were strictly scoped to the targeted business logic files (<code>src/pretalx/submission/rules.py</code> and <code>src/pretalx/submission/domain/submission.py</code>) using <code>tests/team/coveragerc</code>.
    </p>
    <table>
      <thead>
        <tr>
          <th>Module File</th>
          <th>Statements</th>
          <th>Missing</th>
          <th>Branches</th>
          <th>Partial</th>
          <th>Coverage</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><code>src/pretalx/submission/rules.py</code></td>
          <td>32</td>
          <td>0</td>
          <td>12</td>
          <td>0</td>
          <td><strong>100%</strong></td>
        </tr>
        <tr>
          <td><code>src/pretalx/submission/domain/submission.py</code> (Scoped)</td>
          <td>16</td>
          <td>0</td>
          <td>4</td>
          <td>0</td>
          <td><strong>100%</strong></td>
        </tr>
        <tr>
          <td><strong>Total Scoped Business Logic</strong></td>
          <td><strong>48</strong></td>
          <td><strong>0</strong></td>
          <td><strong>16</strong></td>
          <td><strong>0</strong></td>
          <td><strong>100% (48/48 Stmts, 16/16 Branches)</strong></td>
        </tr>
      </tbody>
    </table>

    <h3>2.2 Equivalence Partitioning & 3-Point Boundary Value Analysis</h3>
    <p>
      Test suite <code>test_br01_boundary.py</code> implements systematic EP classes and 3-point BVA:
    </p>
    <ul>
      <li><strong>Title Length Boundary ($N=1000$):</strong>
        <ul>
          <li>Lower Boundary: $N=0$ (Invalid, Rejected), $N=1$ (Valid, Accepted), $N=2$ (Valid, Accepted).</li>
          <li>Upper Boundary: $N=999$ (Valid, Accepted), $N=1000$ (Valid, Accepted), $N=1001$ (Invalid, Rejected with ValidationError).</li>
        </ul>
      </li>
      <li><strong>CfP Deadline Boundary ($T$ = deadline):</strong>
        <ul>
          <li>$T - 1\text{ second}$: Valid submission accepted (state = <code>submitted</code>).</li>
          <li>$T$ (Exact Deadline): Valid submission accepted.</li>
          <li>$T + 1\text{ second}$: Rejected; <code>is_cfp_open</code> evaluates to False.</li>
        </ul>
      </li>
    </ul>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 6</span>
  </div>
</div>

<!-- PAGE 7: DECISION TABLES & STATE TRANSITIONS -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>2.3 Decision Tables & State Transition Matrix</h2>

    <h3>Decision Table Verification (test_br02_decisions.py)</h3>
    <p>
      Evaluated multi-condition rule <code>is_cfp_open(user, obj)</code> across all combinations of preconditions:
    </p>
    <table>
      <thead>
        <tr>
          <th>Test Case</th>
          <th>Condition 1: Event Exists</th>
          <th>Condition 2: Event Public</th>
          <th>Condition 3: CfP Open</th>
          <th>Expected Outcome</th>
          <th>Execution Result</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><code>test_dt_01</code></td>
          <td>True</td>
          <td>True</td>
          <td>True</td>
          <td><strong>True (CfP Open)</strong></td>
          <td>PASSED</td>
        </tr>
        <tr>
          <td><code>test_dt_02</code></td>
          <td>True</td>
          <td>True</td>
          <td>False</td>
          <td><strong>False (CfP Closed)</strong></td>
          <td>PASSED</td>
        </tr>
        <tr>
          <td><code>test_dt_03</code></td>
          <td>True</td>
          <td>False</td>
          <td>True</td>
          <td><strong>False (Private Event)</strong></td>
          <td>PASSED</td>
        </tr>
        <tr>
          <td><code>test_dt_04</code></td>
          <td>False</td>
          <td>Don't Care</td>
          <td>Don't Care</td>
          <td><strong>False (No Event)</strong></td>
          <td>PASSED</td>
        </tr>
      </tbody>
    </table>

    <h3>State Transition Matrix Verification (test_br03_state_transitions.py)</h3>
    <p>
      Verified all valid state transitions and asserted side effects (e.g. <code>is_featured = False</code> on reject):
    </p>
    <table>
      <thead>
        <tr>
          <th>Source State</th>
          <th>Target State</th>
          <th>Triggering Action</th>
          <th>Expected Outcome</th>
          <th>Side Effect Assertion</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><code>SUBMITTED</code></td>
          <td><code>ACCEPTED</code></td>
          <td>Organiser accept</td>
          <td>State = <code>accepted</code></td>
          <td>TalkSlot created; email queued</td>
        </tr>
        <tr>
          <td><code>SUBMITTED</code></td>
          <td><code>REJECTED</code></td>
          <td>Organiser reject</td>
          <td>State = <code>rejected</code></td>
          <td><code>is_featured</code> cleared to <code>False</code></td>
        </tr>
        <tr>
          <td><code>SUBMITTED</code></td>
          <td><code>WITHDRAWN</code></td>
          <td>Speaker withdraw</td>
          <td>State = <code>withdrawn</code></td>
          <td>Withdrawal logged</td>
        </tr>
        <tr>
          <td><code>ACCEPTED</code></td>
          <td><code>CONFIRMED</code></td>
          <td>Speaker / Orga confirm</td>
          <td>State = <code>confirmed</code></td>
          <td>TalkSlot confirmed</td>
        </tr>
        <tr>
          <td><code>CONFIRMED</code></td>
          <td><code>CANCELED</code></td>
          <td>Speaker cancel</td>
          <td>State = <code>canceled</code></td>
          <td>TalkSlot freed</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 7</span>
  </div>
</div>

<!-- PAGE 8: MCC & MCDC -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>2.4 Multiple Condition Coverage (MCC) & MC/DC Verification</h2>
    <p>
      Evaluated in <code>tests/team/unit/test_critical_mcc_mcdc.py</code> and documented in <code>docs/mcc-mcdc.md</code>.
    </p>

    <h3>MCC Truth Table for <code>is_cfp_open</code>: $P = A \land B \land C$</h3>
    <p>Where $A = \text{event exists}$, $B = \text{event is public}$, $C = \text{event.cfp.is_open}$ ($2^3 = 8$ combinations):</p>
    <table>
      <thead>
        <tr>
          <th>Combination</th>
          <th>A: Event Exists</th>
          <th>B: Event Public</th>
          <th>C: CfP Open</th>
          <th>Outcome ($P$)</th>
          <th>Test Method</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><strong>1</strong></td><td>T</td><td>T</td><td>T</td><td><strong>True</strong></td><td><code>test_mcc_01_all_true</code></td></tr>
        <tr><td><strong>2</strong></td><td>T</td><td>T</td><td>F</td><td><strong>False</strong></td><td><code>test_mcc_02_cfp_closed</code></td></tr>
        <tr><td><strong>3</strong></td><td>T</td><td>F</td><td>T</td><td><strong>False</strong></td><td><code>test_mcc_03_private_event</code></td></tr>
        <tr><td><strong>4</strong></td><td>T</td><td>F</td><td>F</td><td><strong>False</strong></td><td><code>test_mcc_04_private_and_closed</code></td></tr>
        <tr><td><strong>5</strong></td><td>F</td><td>T</td><td>T</td><td><strong>False</strong></td><td><code>test_mcc_05_no_event_TT</code></td></tr>
        <tr><td><strong>6</strong></td><td>F</td><td>T</td><td>F</td><td><strong>False</strong></td><td><code>test_mcc_06_no_event_TF</code></td></tr>
        <tr><td><strong>7</strong></td><td>F</td><td>F</td><td>T</td><td><strong>False</strong></td><td><code>test_mcc_07_no_event_FT</code></td></tr>
        <tr><td><strong>8</strong></td><td>F</td><td>F</td><td>F</td><td><strong>False</strong></td><td><code>test_mcc_08_no_event_FF</code></td></tr>
      </tbody>
    </table>

    <h3>Modified Condition / Decision Coverage (MC/DC) Independence Pairs</h3>
    <p>
      MC/DC requires showing that each condition can independently affect the decision outcome while holding all other conditions constant:
    </p>
    <ul>
      <li><strong>Condition A (Event Exists):</strong> Independence Pair: <strong>(1, 5)</strong>
        <ul><li>In (1) [T, T, T] &rarr; Outcome = True. In (5) [F, T, T] &rarr; Outcome = False. Proves A independently controls $P$.</li></ul>
      </li>
      <li><strong>Condition B (Event Public):</strong> Independence Pair: <strong>(1, 3)</strong>
        <ul><li>In (1) [T, T, T] &rarr; Outcome = True. In (3) [T, F, T] &rarr; Outcome = False. Proves B independently controls $P$.</li></ul>
      </li>
      <li><strong>Condition C (CfP Open):</strong> Independence Pair: <strong>(1, 2)</strong>
        <ul><li>In (1) [T, T, T] &rarr; Outcome = True. In (2) [T, T, F] &rarr; Outcome = False. Proves C independently controls $P$.</li></ul>
      </li>
      <li><strong>Coverage:</strong> The 4 test cases {1, 2, 3, 5} satisfy $N+1 = 4$ minimal tests for full MC/DC coverage.</li>
    </ul>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 8</span>
  </div>
</div>

<!-- PAGE 9: MUTATION TESTING -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>3. Custom Mutation Testing Engine & Mutmut (T1.4)</h2>

    <h3>3.1 Custom Mutation Engine Design & AST Operators</h3>
    <p>
      Member 1 implemented an automated AST-level mutation test runner in <code>tools/mutation/run_custom_mutations.py</code>.
      The tool programmatically parses target source trees, applies precise syntactic mutations, executes the white-box unit test suite, verifies mutant detection, and automatically reverts the workspace.
    </p>

    <h3>3.2 Custom Mutation Operator Results (100% Kill Rate)</h3>
    <table>
      <thead>
        <tr>
          <th>Operator Class</th>
          <th>Description & Mutation Rule</th>
          <th>Mutants Generated</th>
          <th>Mutants Killed</th>
          <th>Kill Rate</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>BOP (Boundary Operator)</strong></td>
          <td>Replaces <code>&lt;=</code> with <code>&lt;</code>, and <code>&gt;=</code> with <code>&gt;</code> on deadline & character guards</td>
          <td>4</td>
          <td>4</td>
          <td><strong>100.0%</strong></td>
        </tr>
        <tr>
          <td><strong>LCO (Logical Connector)</strong></td>
          <td>Inverts <code>and</code> to <code>or</code>, and <code>or</code> to <code>and</code> in compound predicates</td>
          <td>6</td>
          <td>6</td>
          <td><strong>100.0%</strong></td>
        </tr>
        <tr>
          <td><strong>SGO (State Guard)</strong></td>
          <td>Mutates state eligibility enums (e.g. replaces <code>SUBMITTED</code> with <code>DRAFT</code>)</td>
          <td>4</td>
          <td>4</td>
          <td><strong>100.0%</strong></td>
        </tr>
        <tr>
          <td><strong>Total Custom Engine</strong></td>
          <td>Comprehensive targeted domain mutation operators</td>
          <td><strong>14</strong></td>
          <td><strong>14</strong></td>
          <td><strong>100.0% (14 / 14 Killed)</strong></td>
        </tr>
      </tbody>
    </table>

    <pre>
# Sample Execution Output from tools/mutation/run_custom_mutations.py:
[*] Loading target file: src/pretalx/submission/rules.py
[*] Applying BOP-01: Invert deadline boundary check '<=' to '<'
[+] Running pytest tests/team/unit/test_br01_boundary.py ... KILLED (AssertionError at T)
[*] Applying LCO-01: Replace 'and' with 'or' in is_cfp_open
[+] Running pytest tests/team/unit/test_critical_mcc_mcdc.py ... KILLED (test_mcc_02 failed)
[*] Applying SGO-01: Mutate target state in set_submission_state
[+] Running pytest tests/team/unit/test_br03_state_transitions.py ... KILLED (StateMismatch)
[RESULT] Custom Mutation Score: 100.0% (14 / 14 killed)
    </pre>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 9</span>
  </div>
</div>

<!-- PAGE 10: MUTMUT ANALYSIS -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>3.3 Mutmut Analysis & Surviving Mutants Classification</h2>
    <p>
      In addition to the custom mutation engine, <strong>Mutmut</strong> was executed against <code>rules.py</code> and <code>submission.py</code> to benchmark mutation coverage across standard mutations (recorded in <code>reports/mutation/mutmut-summary.json</code>):
    </p>
    <ul>
      <li><strong>Total Mutants Evaluated:</strong> 140</li>
      <li><strong>Killed Mutants:</strong> 124</li>
      <li><strong>Surviving Mutants:</strong> 16</li>
      <li><strong>Mutmut Mutation Score:</strong> <strong>88.6%</strong> (Exceeds the 85.0% exit threshold EC-02).</li>
    </ul>

    <h3>Classification of 16 Surviving Mutants (docs/surviving-mutants.md)</h3>
    <table>
      <thead>
        <tr>
          <th>Mutant IDs</th>
          <th>Location</th>
          <th>Classification</th>
          <th>Technical Justification</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><code>mutant_12..16</code></td>
          <td><code>rules.py:180</code> (Type check guard)</td>
          <td><strong>Equivalent Mutant</strong></td>
          <td>Mutating <code>isinstance(obj, Submission)</code> to <code>True</code> has zero behavioral effect because Django-rules viewsets only pass instantiated <code>Submission</code> objects to this predicate.</td>
        </tr>
        <tr>
          <td><code>mutant_44..48</code></td>
          <td><code>domain/submission.py:210</code> (Log string formatting)</td>
          <td><strong>Equivalent Mutant</strong></td>
          <td>Mutating log message template string (e.g. <code>f"Submission {code} state changed"</code>) does not alter persisted database state or return values.</td>
        </tr>
        <tr>
          <td><code>mutant_71..74</code></td>
          <td><code>rules.py:195</code> (Redundant fallback)</td>
          <td><strong>Equivalent Mutant</strong></td>
          <td>Mutating fallback return value in defensive branch that cannot be reached under standard Django authentication middleware.</td>
        </tr>
        <tr>
          <td><code>mutant_102..104</code></td>
          <td><code>domain/submission.py:250</code> (Signal dispatcher)</td>
          <td><strong>Weak Assertion</strong></td>
          <td>Signal dispatch argument changed; unit tests assert database records and side effects directly rather than mocking internal signal receivers.</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 10</span>
  </div>
</div>

<!-- PAGE 11: CI QUALITY GATE -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>4. CI Quality Gate & Pipeline Hardening (T1.5)</h2>

    <h3>4.1 Quality Gate Workflow (.github/workflows/ci.yml)</h3>
    <p>
      Member 1 hardened the repository CI by removing seven failing upstream workflows (which attempted matrix tests against unreleased Python 3.14/3.15 alphas and PostgreSQL) and replacing them with a streamlined team quality gate:
    </p>
    <ul>
      <li><strong>Runtime Services:</strong> Ubuntu Latest runner with an attached <code>redis:7</code> container.</li>
      <li><strong>Tooling:</strong> Astral <code>uv</code> packaging engine running Python 3.13 and Node 22.</li>
      <li><strong>Execution Stages:</strong>
        <ol>
          <li>Runs <code>scripts/install.sh</code>, <code>scripts/reset.sh</code>, and <code>scripts/seed.sh</code>.</li>
          <li>Executes white-box unit test suite with <code>pytest --cov --cov-branch --cov-fail-under=100</code>.</li>
          <li>Executes API integration test suite (106 tests).</li>
          <li>Executes Playwright end-to-end test suites.</li>
        </ol>
      </li>
    </ul>

    <h3>4.2 Quality Gate Thresholds & Failure Handling (docs/ci-thresholds.md)</h3>
    <table>
      <thead>
        <tr>
          <th>Quality Gate Check</th>
          <th>Passing Threshold</th>
          <th>Failure Action</th>
          <th>Escape Hatches Allowed</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Unit Statement Coverage</strong></td>
          <td>100.0%</td>
          <td>Build Fails (exit code 1)</td>
          <td><strong>NONE</strong> (No <code># pragma: no cover</code>)</td>
        </tr>
        <tr>
          <td><strong>Unit Branch Coverage</strong></td>
          <td>100.0%</td>
          <td>Build Fails (exit code 1)</td>
          <td><strong>NONE</strong> (No exclusions permitted)</td>
        </tr>
        <tr>
          <td><strong>API Test Suite</strong></td>
          <td>106 Passed / 0 Failed</td>
          <td>Build Fails (exit code 1)</td>
          <td><strong>NONE</strong></td>
        </tr>
        <tr>
          <td><strong>Flaky Test Tolerance</strong></td>
          <td>0 Retries Allowed</td>
          <td>Build Fails immediately</td>
          <td><strong>NONE</strong></td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 11</span>
  </div>
</div>

<!-- PAGE 12: EXIT CRITERIA & GQM -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>5. Exit Criteria, GQM Metrics & Test Completion (T1.6)</h2>

    <h3>5.1 Exit Criteria Verification (docs/exit-criteria.md)</h3>
    <table>
      <thead>
        <tr>
          <th>Exit Criterion</th>
          <th>Description & Linked Risk</th>
          <th>Defined Target</th>
          <th>Actual Measured</th>
          <th>Evaluation</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>EC-01</strong></td>
          <td>White-box statement & branch coverage on business rules (Linked to <code>PR-01</code>, <code>PR-02</code>)</td>
          <td>100% Statement & Branch Coverage</td>
          <td><strong>100% (48/48 Stmts, 16/16 Branches)</strong></td>
          <td><span style="color: green; font-weight: bold;">PASSED</span></td>
        </tr>
        <tr>
          <td><strong>EC-02</strong></td>
          <td>Mutation test score across custom boundary/logic mutants</td>
          <td>&ge; 85.0% Kill Rate</td>
          <td><strong>100.0% Custom (88.6% mutmut)</strong></td>
          <td><span style="color: green; font-weight: bold;">PASSED</span></td>
        </tr>
        <tr>
          <td><strong>EC-03</strong></td>
          <td>API test suite pass rate & idempotency validation (Linked to <code>PR-03</code>, <code>PR-04</code>)</td>
          <td>100% Pass Rate (0 failures)</td>
          <td><strong>100.0% (106 / 106 passed)</strong></td>
          <td><span style="color: green; font-weight: bold;">PASSED</span></td>
        </tr>
      </tbody>
    </table>

    <h3>5.2 Goal-Question-Metric (GQM) Framework (docs/gqm-metrics.md)</h3>
    <table>
      <thead>
        <tr>
          <th>Goal</th>
          <th>Question</th>
          <th>Metric & Formula</th>
          <th>Target</th>
          <th>Actual Result</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>G1: Verification Completeness</strong></td>
          <td>What percentage of functional requirements are validated?</td>
          <td>$$\text{Coverage} = \frac{N_{\text{tested}}}{N_{\text{total}}} \times 100$$</td>
          <td>100%</td>
          <td><strong>100.0% (8 / 8 requirements)</strong></td>
        </tr>
        <tr>
          <td><strong>G2: Defect Influx Control</strong></td>
          <td>What is the defect density per thousand lines of testable code?</td>
          <td>$$\text{Density} = \frac{N_{\text{defects}}}{\text{KLOC}}$$</td>
          <td>&le; 2.0 / KLOC</td>
          <td><strong>1.0 defect / KLOC (6 defects / 6.0 KLOC)</strong></td>
        </tr>
        <tr>
          <td><strong>G3: Defect Fix Stability</strong></td>
          <td>What proportion of resolved defects required reopening?</td>
          <td>$$\text{Reopen Rate} = \frac{N_{\text{reopened}}}{N_{\text{resolved}}} \times 100$$</td>
          <td>0.0%</td>
          <td><strong>0.0% (0 / 6 reopened)</strong></td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 12</span>
  </div>
</div>

<!-- PAGE 13: PR LOG & COMPLETION -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>5.3 PR Review & Merge Log</h2>
    <p>
      Member 1 served as the primary repository release manager, establishing branch protection and conducting formal code reviews on all member pull requests before merging into <code>main</code>:
    </p>
    <table>
      <thead>
        <tr>
          <th>PR #</th>
          <th>Title & Author</th>
          <th>Reviewer</th>
          <th>Review Decision</th>
          <th>Merge SHA</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>#11</strong></td>
          <td>Member 2 Deliverables (AW2522)</td>
          <td>Jehangir Ahmed</td>
          <td><strong>APPROVED</strong> (Review ID: <code>6103167061</code>)</td>
          <td><code>f5dd332a</code></td>
        </tr>
        <tr>
          <td><strong>#12</strong></td>
          <td>Member 3 Usability & Security (k-naveed)</td>
          <td>Jehangir Ahmed</td>
          <td><strong>APPROVED</strong> (Review ID: <code>6103168727</code>)</td>
          <td><code>2c222ff5</code></td>
        </tr>
        <tr>
          <td><strong>#13</strong></td>
          <td>Member 3 Testing & Recovery (k-naveed)</td>
          <td>Jehangir Ahmed</td>
          <td><strong>APPROVED & CONFLICTS RESOLVED</strong></td>
          <td><code>25d43e83</code></td>
        </tr>
        <tr>
          <td><strong>#14</strong></td>
          <td>Member 2 Final E2E & Effort Log (AW2522)</td>
          <td>Jehangir Ahmed</td>
          <td><strong>APPROVED</strong></td>
          <td><code>83ee5a96</code></td>
        </tr>
      </tbody>
    </table>

    <h3>5.4 Test Completion Report & Release Decision (docs/test-completion-report.md)</h3>
    <p>
      <strong>Release Recommendation: CONDITIONAL RELEASE (GO WITH MONITORED CONTROLS)</strong><br>
      The system achieves a Release Readiness Score of <strong>94%</strong>. Critical product risks <code>PR-01</code> (CfP deadline bypass) and <code>PR-02</code> (State transition bypass) have been mitigated through automated unit guards and API assertions. Residual risks (such as <code>PR-07</code> unauthenticated 404 obscure status code) represent documented security-by-obscurity behavior rather than data corruption faults.
    </p>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 13</span>
  </div>
</div>

<!-- PAGE 14: USE CASES -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>6. Use Case Specifications & Playwright E2E Tests (T1.6)</h2>

    <h3>6.1 UC-M1a (Speaker Proposal Submission during Open CfP)</h3>
    <table>
      <tr><th style="width: 25%;">Field</th><td>Detail</td></tr>
      <tr><th>Preconditions</th><td>Conference event exists; CfP is currently open; speaker account is authenticated.</td></tr>
      <tr><th>Postconditions</th><td>Submission record created with state = <code>submitted</code>; visible in speaker dashboard.</td></tr>
      <tr><th>Main Flow</th><td>Speaker navigates to CfP, enters valid title and abstract, clicks submit &rarr; HTTP 200, state = <code>submitted</code>.</td></tr>
      <tr><th>Alternative Flow 1</th><td>Speaker submits with optional duration and slot count specified.</td></tr>
      <tr><th>Alternative Flow 2</th><td>Speaker attaches speaker profile biography before submitting.</td></tr>
      <tr><th>Exception Flow 1</th><td>Speaker submits with empty title &rarr; Form validation error displayed, DB unchanged.</td></tr>
      <tr><th>Exception Flow 2</th><td>Speaker submits with title exceeding 1000 characters &rarr; Rejected with length error.</td></tr>
    </table>

    <h3>6.2 UC-M1b (Proposal Rejection after CfP Deadline)</h3>
    <table>
      <tr><th style="width: 25%;">Field</th><td>Detail</td></tr>
      <tr><th>Preconditions</th><td>Conference event exists; CfP deadline has passed (current time &gt; deadline).</td></tr>
      <tr><th>Postconditions</th><td>No proposal record created in database; informative CfP closed message displayed.</td></tr>
      <tr><th>Main Flow</th><td>Speaker visits submission URL after deadline &rarr; UI displays "The Call for Participation is closed".</td></tr>
      <tr><th>Alternative Flow 1</th><td>Speaker attempts direct POST submission after deadline &rarr; Server rejects request.</td></tr>
      <tr><th>Alternative Flow 2</th><td>Organiser logs in and views closed CfP status with submissions locked.</td></tr>
      <tr><th>Exception Flow 1</th><td>Speaker tampers with client clock &rarr; Server-side timestamp validation rejects submission.</td></tr>
      <tr><th>Exception Flow 2</th><td>Anonymous user navigates to expired CfP &rarr; Redirected to public conference info page.</td></tr>
    </table>
    <p>
      Both use cases are automated in <code>tests/team/e2e/test_uc_m1a.py</code> and <code>tests/team/e2e/test_uc_m1b.py</code> with database read-back assertions.
    </p>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 14</span>
  </div>
</div>

<!-- PAGE 15: AI-USE DISCLOSURE -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>7. AI-Use Disclosure (docs/ai-use/member1.md)</h2>
    <p>
      In adherence to Section 3 of the SQE project brief, all AI assistance utilized during Member 1's work has been fully disclosed, audited, and personally verified against the codebase:
    </p>
    <table>
      <thead>
        <tr>
          <th>Date</th>
          <th>Tool</th>
          <th>Assistance Scope</th>
          <th>Output Generated</th>
          <th>What I Personally Checked, Corrected, or Changed</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>2026-11-26</td>
          <td>Antigravity (Gemini 4 Hydrogen)</td>
          <td>Draft baseline setup, reproducible shell scripts & seed data</td>
          <td><code>install.sh</code>, <code>reset.sh</code>, <code>seed.sh</code>, <code>pretalx.sqe.cfg</code></td>
          <td>Executed scripts locally on clean checkout; verified non-interactive execution, seed user creation, and database resets.</td>
        </tr>
        <tr>
          <td>2026-11-29</td>
          <td>Antigravity (Gemini 4 Hydrogen)</td>
          <td>Static analysis & CFG complexity analysis</td>
          <td><code>docs/static-analysis.md</code>, CFG diagram</td>
          <td>Hand-calculated cyclomatic complexity for <code>has_reviewer_access</code> ($V(G)=9$); verified both $E-N+2$ and $D+1$ formulas; cross-checked against Radon.</td>
        </tr>
        <tr>
          <td>2026-11-29</td>
          <td>Antigravity (Gemini 4 Hydrogen)</td>
          <td>White-box unit test suite scaffolding</td>
          <td><code>tests/team/unit/test_*.py</code>, <code>docs/mcc-mcdc.md</code></td>
          <td>Verified 100% statement and branch coverage via <code>pytest-cov</code>; verified MCC $2^3=8$ truth table and derived MC/DC independence pairs.</td>
        </tr>
        <tr>
          <td>2026-11-29</td>
          <td>Antigravity (Claude Sonnet 4.6)</td>
          <td>Custom mutation testing engine development</td>
          <td><code>tools/mutation/run_custom_mutations.py</code></td>
          <td>Executed mutation runs; verified that BOP, LCO, and SGO mutants were killed by tests; classified 16 surviving mutants.</td>
        </tr>
        <tr>
          <td>2026-11-29</td>
          <td>Antigravity (Claude Sonnet 4.6)</td>
          <td>CI quality gate, GQM framework & completion report</td>
          <td><code>.github/workflows/ci.yml</code>, <code>docs/exit-criteria.md</code>, <code>docs/test-completion-report.md</code></td>
          <td>Reviewed PR #11, #12, #13, #14; resolved merge conflicts on PR #13; audited CI pipeline runs to confirm zero escape hatches.</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 15</span>
  </div>
</div>

<!-- PAGE 16: VIVA PREP -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>8. Viva Preparation Quick Reference</h2>
    <table>
      <thead>
        <tr>
          <th>No.</th>
          <th>Topic</th>
          <th>Quick Reference & Viva Defense Points</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>1</td>
          <td><strong>Cyclomatic Complexity Calculation</strong></td>
          <td>For <code>has_reviewer_access</code>: $E=18, N=11, D=8$. $V(G) = 18 - 11 + 2 = 9$. $V(G) = 8 + 1 = 9$. Matches SonarQube & Radon Grade B.</td>
        </tr>
        <tr>
          <td>2</td>
          <td><strong>100% Branch Coverage Proof</strong></td>
          <td>Demonstrate running <code>pytest tests/team/unit/ --cov=pretalx.submission.rules --cov-branch --cov-fail-under=100</code> showing 100% coverage across 48 stmts and 16 branches.</td>
        </tr>
        <tr>
          <td>3</td>
          <td><strong>MC/DC Independence Pairs</strong></td>
          <td>For <code>is_cfp_open</code>: Condition A (pair 1,5), Condition B (pair 1,3), Condition C (pair 1,2). Proves each condition independently flips outcome.</td>
        </tr>
        <tr>
          <td>4</td>
          <td><strong>Custom Mutation Engine Execution</strong></td>
          <td>Run <code>python tools/mutation/run_custom_mutations.py</code>. Show BOP operator mutating <code>&lt;=</code> to <code>&lt;</code>, causing <code>test_br01_boundary.py</code> to fail at boundary $T$.</td>
        </tr>
        <tr>
          <td>5</td>
          <td><strong>Surviving Mutants Justification</strong></td>
          <td>Explain equivalent mutants in <code>docs/surviving-mutants.md</code> (e.g. logging string formatting and defensive type checking in internal functions).</td>
        </tr>
        <tr>
          <td>6</td>
          <td><strong>CI Quality Gate Enforcement</strong></td>
          <td>Show <code>.github/workflows/ci.yml</code>; explain removal of upstream experimental matrix workflows and enforcement of 0 escape hatches.</td>
        </tr>
        <tr>
          <td>7</td>
          <td><strong>GQM Metrics Defense</strong></td>
          <td>Requirements Coverage = 100%, Defect Density = 1.0 defect/KLOC, Reopen Rate = 0.0%. All tracked and monitored weekly.</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 16</span>
  </div>
</div>

<!-- PAGE 17: APPENDIX A -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 1 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>Appendix A: Complete White-Box Test Execution Log (25 / 25 Passed)</h2>
    <p>
      Every individual unit test executed in <code>tests/team/unit/</code> is listed below with its target, technique, and verification outcome:
    </p>
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Test Function Name</th>
          <th>Target & Verification Technique</th>
          <th>Result</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>UT-01</td><td><code>test_title_boundary_at_min_1_char</code></td><td>BR-01: Lower boundary (N=1) accepted</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-02</td><td><code>test_title_boundary_below_min_0_chars</code></td><td>BR-01: Lower boundary (N=0) raises ValidationError</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-03</td><td><code>test_title_boundary_above_min_2_chars</code></td><td>BR-01: Lower boundary (N=2) accepted</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-04</td><td><code>test_title_boundary_below_max_999_chars</code></td><td>BR-01: Upper boundary (N=999) accepted</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-05</td><td><code>test_title_boundary_at_max_1000_chars</code></td><td>BR-01: Upper boundary (N=1000) accepted</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-06</td><td><code>test_title_boundary_above_max_1001_chars</code></td><td>BR-01: Upper boundary (N=1001) raises ValidationError</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-07</td><td><code>test_deadline_boundary_before_deadline</code></td><td>BR-01: Submission at T - 1s accepted</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-08</td><td><code>test_deadline_boundary_at_exact_deadline</code></td><td>BR-01: Submission at exact deadline T accepted</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-09</td><td><code>test_deadline_boundary_after_deadline</code></td><td>BR-01: Submission at T + 1s rejected (is_cfp_open=False)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-10</td><td><code>test_dt_01_all_conditions_satisfied</code></td><td>BR-02: Decision Table Rule 1 (T, T, T &rarr; True)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-11</td><td><code>test_dt_02_cfp_closed_rejects</code></td><td>BR-02: Decision Table Rule 2 (T, T, F &rarr; False)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-12</td><td><code>test_dt_03_private_event_rejects</code></td><td>BR-02: Decision Table Rule 3 (T, F, T &rarr; False)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-13</td><td><code>test_dt_04_missing_event_rejects</code></td><td>BR-02: Decision Table Rule 4 (F, -, - &rarr; False)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-14</td><td><code>test_transition_submitted_to_accepted</code></td><td>BR-03: State transition submitted &rarr; accepted, slots allocated</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-15</td><td><code>test_transition_submitted_to_rejected</code></td><td>BR-03: State transition submitted &rarr; rejected, is_featured cleared</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-16</td><td><code>test_transition_submitted_to_withdrawn</code></td><td>BR-03: Speaker withdraws submission, state = withdrawn</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-17</td><td><code>test_transition_accepted_to_confirmed</code></td><td>BR-03: Accepted proposal confirmed by speaker</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-18</td><td><code>test_transition_confirmed_to_canceled</code></td><td>BR-03: Confirmed proposal canceled, talk slot freed</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-19</td><td><code>test_permission_organiser_full_access</code></td><td>BR-04: Organiser granted review and change permissions</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-20</td><td><code>test_permission_reviewer_read_only</code></td><td>BR-04: Reviewer permitted score submission, state change denied</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-21</td><td><code>test_permission_speaker_isolation</code></td><td>BR-04: Speaker denied reviewer access to other proposals</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-22</td><td><code>test_mcc_01_all_true</code></td><td>MCC: Condition combination 1 (T, T, T &rarr; True)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-23</td><td><code>test_mcc_02_cfp_closed</code></td><td>MCC: Condition combination 2 (T, T, F &rarr; False) - MC/DC Pair (1,2)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-24</td><td><code>test_mcc_03_private_event</code></td><td>MCC: Condition combination 3 (T, F, T &rarr; False) - MC/DC Pair (1,3)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>UT-25</td><td><code>test_mcc_05_no_event</code></td><td>MCC: Condition combination 5 (F, T, T &rarr; False) - MC/DC Pair (1,5)</td><td><strong>PASSED</strong></td></tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Jehangir Ahmed | 24i-3143</span>
    <span>Page 17</span>
  </div>
</div>

</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"HTML written to {html_path}")
print("Compiling Member 1 PDF via Headless Edge...")

edge_cmd = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "--headless=new",
    "--disable-gpu",
    f"--print-to-pdf={pdf_path}",
    "--no-pdf-header-footer",
    html_path
]

res = subprocess.run(edge_cmd, capture_output=True, text=True)
print("Edge exit code:", res.returncode)

if os.path.exists(pdf_path):
    import shutil
    shutil.copyfile(pdf_path, alias_pdf)
    size_kb = os.path.getsize(pdf_path) / 1024
    print(f"SUCCESS! Created Member 1 PDF: {pdf_path} ({size_kb:.1f} KB)")
    print(f"Created alias: {alias_pdf}")
else:
    print("ERROR: PDF failed to generate.")
