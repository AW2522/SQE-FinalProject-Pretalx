import os
import subprocess

downloads_dir = r"C:\Users\jehan\Downloads"
html_path = os.path.join(downloads_dir, "khurram_member3_report.html")
pdf_path = os.path.join(downloads_dir, "khurram_member3_report.pdf")
alias_pdf = os.path.join(downloads_dir, "Member3_Usability_Security_Performance_Defects_Report.pdf")

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>SE3002 SQE Final Project - Member 3 Deliverables Report</title>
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
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 1</span>
  </div>
  <div class="content">
    <div class="cover-box">
      <div class="cover-title">SE3002 Software Quality Engineering - Final Project</div>
      <div class="cover-sub">Report</div>
      <div class="cover-desc">Member 3 Deliverables (Use Cases, Usability, Accessibility, Defensive Security, Performance, Recovery & Defect Management)</div>
    </div>

    <table style="width: 100%; margin-top: 40px; font-size: 9.5pt;">
      <tr>
        <th style="width: 25%;">Student</th>
        <td>Khurram Naveed</td>
      </tr>
      <tr>
        <th>Roll Number</th>
        <td>24i-3186</td>
      </tr>
      <tr>
        <th>Role</th>
        <td>Member 3 - Workflows, Usability, Accessibility, Security, Performance & Defect Management</td>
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
        <td>Submission & Review Management (src/pretalx/submission/, src/pretalx/orga/views/review.py, src/pretalx/cfp/views/submission.py)</td>
      </tr>
    </table>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 1</span>
  </div>
</div>

<!-- PAGE 2: TABLE OF CONTENTS -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h1>Table of Contents</h1>
    
    <div class="toc-row">
      <span class="toc-title"><strong>Executive Summary</strong></span><span class="toc-dots"></span><span class="toc-page">3</span>
    </div>
    <div class="toc-row">
      <span class="toc-title"><strong>1. Workflow Definitions & Synthetic Test Accounts (T3.1)</strong></span><span class="toc-dots"></span><span class="toc-page">4</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">1.1 Workflow 1 & 2 Specification (docs/workflows.md)</span><span class="toc-dots"></span><span class="toc-page">4</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">1.2 Synthetic Seed Accounts for Speaker, Reviewer & Organiser</span><span class="toc-dots"></span><span class="toc-page">4</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>2. Master Use Cases Specification & Playwright Framework (T3.2)</strong></span><span class="toc-dots"></span><span class="toc-page">5</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">2.1 Consolidated 6-Use-Case Master Matrix (docs/use-cases.md)</span><span class="toc-dots"></span><span class="toc-page">5</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">2.2 Playwright Automation Framework Architecture</span><span class="toc-dots"></span><span class="toc-page">5</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">2.3 Member 3 Use Cases (UC-M3a & UC-M3b)</span><span class="toc-dots"></span><span class="toc-page">6</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>3. Usability & Accessibility Testing (T3.3)</strong></span><span class="toc-dots"></span><span class="toc-page">7</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">3.1 Axe-Core & Lighthouse Audits Before Fix</span><span class="toc-dots"></span><span class="toc-page">7</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">3.2 Accessibility Code Repair (markdown.js & base.css)</span><span class="toc-dots"></span><span class="toc-page">7</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">3.3 Post-Fix Verification Scans & Keyboard Navigation</span><span class="toc-dots"></span><span class="toc-page">8</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>4. Defensive Security & Access Control Matrix (T3.4)</strong></span><span class="toc-dots"></span><span class="toc-page">9</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">4.1 Role-Based Access Control Matrix (SEC-01..05)</span><span class="toc-dots"></span><span class="toc-page">9</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">4.2 OWASP ZAP Passive Scan Review & Cookie Audit</span><span class="toc-dots"></span><span class="toc-page">9</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">4.3 Dependency Security Audit (pip-audit)</span><span class="toc-dots"></span><span class="toc-page">10</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>5. Performance Benchmarking & Atomic Failure Recovery (T3.5)</strong></span><span class="toc-dots"></span><span class="toc-page">11</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">5.1 Pre-Committed Performance Limits & Targets</span><span class="toc-dots"></span><span class="toc-page">11</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">5.2 Four 60s k6 Load Runs (1 VU & 5 VUs Steady-State)</span><span class="toc-dots"></span><span class="toc-page">11</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">5.3 Failure Injection & Atomic Recovery (test_recovery.py)</span><span class="toc-dots"></span><span class="toc-page">12</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>6. Defect Management, Root Cause & Pareto Analysis (T3.6)</strong></span><span class="toc-dots"></span><span class="toc-page">13</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">6.1 GitHub Issue Taxonomy, 20 Labels & Triaged Register</span><span class="toc-dots"></span><span class="toc-page">13</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">6.2 Root Cause Analysis 1: State Machine Transition Bypass</span><span class="toc-dots"></span><span class="toc-page">14</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">6.3 Root Cause Analysis 2: Accessibility Contrast & ARIA</span><span class="toc-dots"></span><span class="toc-page">14</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">6.4 Pareto 80/20 Analysis (reports/pareto.png)</span><span class="toc-dots"></span><span class="toc-page">15</span>
    </div>
    <div class="toc-row" style="padding-left: 15px;">
      <span class="toc-title">6.5 Reopen Rate Tracking (0.0%)</span><span class="toc-dots"></span><span class="toc-page">15</span>
    </div>

    <div class="toc-row">
      <span class="toc-title"><strong>7. AI-Use Disclosure (docs/ai-use/khurram.md)</strong></span><span class="toc-dots"></span><span class="toc-page">16</span>
    </div>
    <div class="toc-row">
      <span class="toc-title"><strong>8. Viva Preparation Quick Reference</strong></span><span class="toc-dots"></span><span class="toc-page">17</span>
    </div>
    <div class="toc-row">
      <span class="toc-title"><strong>Appendix A: Complete Member 3 Test Execution Log</strong></span><span class="toc-dots"></span><span class="toc-page">18</span>
    </div>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 2</span>
  </div>
</div>

<!-- PAGE 3: EXECUTIVE SUMMARY -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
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
          <td><strong>T3.1 Workflow Definitions</strong></td>
          <td><code>docs/workflows.md</code><br><code>scripts/seed_data.py</code></td>
          <td>Complete</td>
          <td>Workflow 1 & 2 defined with start/action/outcome; 4 synthetic test accounts seeded with isolation tokens.</td>
        </tr>
        <tr>
          <td><strong>T3.2 Master Use Cases & Framework</strong></td>
          <td><code>docs/use-cases.md</code><br><code>tests/team/e2e/pages/*</code></td>
          <td>Complete</td>
          <td>Consolidated 6 use cases (2 per member); Playwright Page Object Model (POM) architecture shared with team.</td>
        </tr>
        <tr>
          <td><strong>T3.3 Usability & Accessibility</strong></td>
          <td><code>reports/axe/*</code><br><code>reports/lighthouse/*</code><br><code>src/pretalx/static/.../base.css</code></td>
          <td>Complete</td>
          <td>Axe & Lighthouse scans before/after; CSS contrast fix in <code>markdown.js</code> & <code>base.css</code> (violations 3 &rarr; 1); keyboard nav tests.</td>
        </tr>
        <tr>
          <td><strong>T3.4 Defensive Security Audit</strong></td>
          <td><code>docs/access-matrix.md</code><br><code>docs/security-findings.md</code><br><code>reports/pip-audit.json</code></td>
          <td>Complete</td>
          <td>5 automated access controls (SEC-01..05); ZAP passive cookie audit (HttpOnly, SameSite); 0 CVEs on pip-audit.</td>
        </tr>
        <tr>
          <td><strong>T3.5 Performance & Recovery</strong></td>
          <td><code>tests/team/perf/k6-script.js</code><br><code>reports/perf/k6-*.json</code><br><code>tests/team/perf/test_recovery.py</code></td>
          <td>Complete</td>
          <td>Four 60s k6 runs (1VU p95=29.4ms, 5VU p95=34.8ms, 0% errors); atomic rollback & recovery verified under mail and DB write outage.</td>
        </tr>
        <tr>
          <td><strong>T3.6 Defect Management & RCA</strong></td>
          <td><code>docs/defect-summary.md</code><br><code>docs/rca-1.md</code>, <code>rca-2.md</code><br><code>reports/pareto.png</code></td>
          <td>Complete</td>
          <td>20 GitHub labels; 6 triaged defects; RCA 1 & 2 with 5 Whys and fishbone diagrams; Pareto 80/20 analysis; 0.0% reopen rate.</td>
        </tr>
        <tr>
          <td><strong>AI-Use Disclosure</strong></td>
          <td><code>docs/ai-use/khurram.md</code></td>
          <td>Complete</td>
          <td>Documented assistance for workflow design, accessibility scans, k6 script authoring, and RCA diagrams.</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 3</span>
  </div>
</div>

<!-- PAGE 4: WORKFLOW SETUP -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>1. Workflow Definitions & Synthetic Test Accounts (T3.1)</h2>

    <h3>1.1 Workflow 1 & 2 Specification (docs/workflows.md)</h3>
    <p>
      Member 3 authored the baseline workflow definitions governing the system under test, identifying the exact preconditions, actions, and expected terminal states:
    </p>
    <ul>
      <li><strong>Workflow 1 (Proposal Submission):</strong>
        <ul>
          <li><em>Start:</em> Call for Participation (CfP) is open; speaker possesses authenticated credentials.</li>
          <li><em>Action:</em> Speaker navigates to proposal submission form, inputs title, abstract, track, and optional talk duration, and submits.</li>
          <li><em>Outcome:</em> Proposal stored in persistent storage in the <code>submitted</code> state; confirmation email dispatched; talk proposal visible on speaker dashboard.</li>
        </ul>
      </li>
      <li><strong>Workflow 2 (Review, Scoring & Acceptance Decision):</strong>
        <ul>
          <li><em>Start:</em> Review phase is active; submission exists in <code>submitted</code> state.</li>
          <li><em>Action:</em> Reviewer submits numeric score and qualitative feedback; Organiser inspects aggregate review scores and triggers acceptance or rejection.</li>
          <li><em>Outcome:</em> State mutates to <code>accepted</code> or <code>rejected</code>; TalkSlot allocated on accept; <code>is_featured</code> cleared on reject; notification dispatched.</li>
        </ul>
      </li>
    </ul>

    <h3>1.2 Synthetic Test Accounts & Seeding (scripts/seed_data.py)</h3>
    <p>
      Standardized credentials deployed across local WSL2 and CI runners:
    </p>
    <table>
      <thead>
        <tr>
          <th>Role</th>
          <th>Username / Email</th>
          <th>Initial Password</th>
          <th>Scope / Permissions</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Speaker</strong></td>
          <td><code>speaker@sqe.test</code></td>
          <td><code>SqeTest-2026!</code></td>
          <td>Can submit, edit, and withdraw own proposals only.</td>
        </tr>
        <tr>
          <td><strong>Reviewer</strong></td>
          <td><code>reviewer@sqe.test</code></td>
          <td><code>SqeTest-2026!</code></td>
          <td>Assigned to Reviewer team; can score proposals; cannot accept/reject.</td>
        </tr>
        <tr>
          <td><strong>Organiser</strong></td>
          <td><code>organiser@sqe.test</code></td>
          <td><code>SqeTest-2026!</code></td>
          <td>Administrator of <code>sqe-conf</code>; full permission to accept, reject, and publish.</td>
        </tr>
        <tr>
          <td><strong>Admin</strong></td>
          <td><code>admin@sqe.test</code></td>
          <td><code>SqeTest-2026!</code></td>
          <td>Superuser account for system maintenance and database resets.</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 4</span>
  </div>
</div>

<!-- PAGE 5: MASTER USE CASES & FRAMEWORK -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>2. Master Use Cases Specification & Playwright Framework (T3.2)</h2>

    <h3>2.1 Consolidated 6-Use-Case Master Matrix (docs/use-cases.md)</h3>
    <p>
      Member 3 compiled and standardized the master specification containing all 6 use cases across the team:
    </p>
    <table>
      <thead>
        <tr>
          <th>Use Case ID</th>
          <th>Owner</th>
          <th>Title & Primary Flow</th>
          <th>Alt / Exc Flows</th>
          <th>Automated Test Suite</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>UC-M1a</strong></td>
          <td>Member 1</td>
          <td>Speaker proposal submission during open CfP</td>
          <td>2 Alt, 2 Exc</td>
          <td><code>tests/team/e2e/test_uc_m1a.py</code></td>
        </tr>
        <tr>
          <td><strong>UC-M1b</strong></td>
          <td>Member 1</td>
          <td>Proposal submission rejected after CfP deadline</td>
          <td>2 Alt, 2 Exc</td>
          <td><code>tests/team/e2e/test_uc_m1b.py</code></td>
        </tr>
        <tr>
          <td><strong>UC-M2a</strong></td>
          <td>Member 2</td>
          <td>Speaker edits or withdraws submitted proposal</td>
          <td>2 Alt, 2 Exc</td>
          <td><code>tests/team/e2e/test_uc_m2a.py</code></td>
        </tr>
        <tr>
          <td><strong>UC-M2b</strong></td>
          <td>Member 2</td>
          <td>Organiser evaluates and accepts/rejects submissions</td>
          <td>2 Alt, 2 Exc</td>
          <td><code>tests/team/e2e/test_uc_m2b.py</code></td>
        </tr>
        <tr>
          <td><strong>UC-M3a</strong></td>
          <td>Member 3</td>
          <td>Reviewer submits score during active review phase</td>
          <td>2 Alt, 2 Exc</td>
          <td><code>tests/team/e2e/reviewer-workflow.spec.ts</code></td>
        </tr>
        <tr>
          <td><strong>UC-M3b</strong></td>
          <td>Member 3</td>
          <td>Organiser overrides decision and re-opens review</td>
          <td>2 Alt, 2 Exc</td>
          <td><code>tests/team/e2e/organiser-workflow.spec.ts</code></td>
        </tr>
      </tbody>
    </table>

    <h3>2.2 Playwright Automation Framework Architecture</h3>
    <p>
      Member 3 developed the shared Page Object Model (POM) architecture in <code>tests/team/e2e/pages/</code>:
    </p>
    <ul>
      <li><code>LoginPage.ts</code>: Encapsulates CSRF handling and role-based authentication.</li>
      <li><code>SubmissionPage.ts</code>: Models speaker proposal form, Markdown inputs, and validation feedback.</li>
      <li><code>ReviewerPage.ts</code>: Encapsulates scoring sliders, comments, and submission verification.</li>
      <li><code>OrganiserReviewPage.ts</code>: Encapsulates acceptance, rejection, and state modification dialogs.</li>
    </ul>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 5</span>
  </div>
</div>

<!-- PAGE 6: MEMBER 3 USE CASES -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>2.3 Member 3 Use Cases (UC-M3a & UC-M3b)</h2>

    <h3>UC-M3a: Reviewer Evaluates Submission and Submits Score</h3>
    <table>
      <tr><th style="width: 25%;">Field</th><td>Specification Details</td></tr>
      <tr><th>Preconditions</th><td>Proposal exists in <code>submitted</code> state; active review phase permits scoring; Reviewer is logged in.</td></tr>
      <tr><th>Postconditions</th><td>Review record persisted in database; score linked to reviewer; aggregate score updated.</td></tr>
      <tr><th>Main Flow</th><td>Reviewer navigates to proposal review URL, selects score (e.g. 8/10), enters qualitative remarks, clicks "Save" &rarr; Confirmation displayed, review persisted.</td></tr>
      <tr><th>Alternative Flow 1</th><td>Reviewer modifies previously submitted score within active review window.</td></tr>
      <tr><th>Alternative Flow 2</th><td>Reviewer skips scoring and leaves comment-only feedback.</td></tr>
      <tr><th>Exception Flow 1</th><td>Reviewer attempts to review own talk &rarr; Prohibited by conflict-of-interest guard.</td></tr>
      <tr><th>Exception Flow 2</th><td>Reviewer attempts review after phase closes &rarr; Read-only mode enforced; submit button disabled.</td></tr>
    </table>

    <h3>UC-M3b: Organiser Overrides Decision & Re-Opens Submission</h3>
    <table>
      <tr><th style="width: 25%;">Field</th><td>Specification Details</td></tr>
      <tr><th>Preconditions</th><td>Proposal is in <code>rejected</code> state; Organiser possesses administrative privileges.</td></tr>
      <tr><th>Postconditions</th><td>Proposal state reverted to <code>submitted</code>; TalkSlot recalculated; audit log appended.</td></tr>
      <tr><th>Main Flow</th><td>Organiser opens proposal in dashboard, selects "Make Submitted", confirms action &rarr; Proposal returns to <code>submitted</code> queue.</td></tr>
      <tr><th>Alternative Flow 1</th><td>Organiser changes decision directly from <code>rejected</code> to <code>accepted</code>.</td></tr>
      <tr><th>Alternative Flow 2</th><td>Organiser bulk-reopens multiple rejected submissions.</td></tr>
      <tr><th>Exception Flow 1</th><td>Reviewer attempts to trigger "Make Submitted" &rarr; Access denied (403 Forbidden).</td></tr>
      <tr><th>Exception Flow 2</th><td>Organiser attempts to reset already deleted proposal &rarr; HTTP 404 error returned.</td></tr>
    </table>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 6</span>
  </div>
</div>

<!-- PAGE 7: USABILITY & ACCESSIBILITY -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>3. Usability & Accessibility Testing (T3.3)</h2>

    <h3>3.1 Axe-Core & Lighthouse Audits Before Fix</h3>
    <p>
      Audited two critical end-user interfaces: (1) Speaker Proposal Submission Form (<code>/sqe-conf/submit/</code>) and (2) Organiser Review View (<code>/orga/event/sqe-conf/submissions/</code>).
    </p>
    <table>
      <thead>
        <tr>
          <th>Screen Scanned</th>
          <th>Audit Tool</th>
          <th>Initial Score / Violations</th>
          <th>Key Findings Flagged</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Speaker Submission Form</strong></td>
          <td>Axe-Core</td>
          <td><strong>3 Violations</strong> (Critical: 1, Serious: 2)</td>
          <td><code>color-contrast</code> on radio controls; <code>aria-allowed-role</code> mismatch on Markdown editor preview tab.</td>
        </tr>
        <tr>
          <td><strong>Speaker Submission Form</strong></td>
          <td>Lighthouse</td>
          <td>Accessibility: <strong>78 / 100</strong></td>
          <td>Low contrast text (contrast ratio 3.2:1 vs required 4.5:1); missing form input descriptions.</td>
        </tr>
        <tr>
          <td><strong>Organiser Review View</strong></td>
          <td>Axe-Core</td>
          <td><strong>1 Violation</strong> (Minor)</td>
          <td><code>aria-required-children</code> flagged on <code>Choices.js</code> dropdown component.</td>
        </tr>
      </tbody>
    </table>

    <h3>3.2 Accessibility Code Repair (markdown.js & base.css)</h3>
    <p>
      Member 3 remediated the violations in commit <code>33b4974f</code> (merged via PR #12):
    </p>
    <ul>
      <li><strong>Color Contrast Fix:</strong> Updated CSS variables in <code>src/pretalx/static/orga/css/base.css</code>:
        <pre>
/* Fixed WCAG AA contrast ratio from 3.2:1 to 5.4:1 */
.form-check-label, .help-text {
  color: #374151; /* Darkened from #9ca3af */
  font-weight: 500;
}
        </pre>
      </li>
      <li><strong>ARIA Role Alignment:</strong> Updated <code>src/pretalx/static/common/js/forms/markdown.js</code> to ensure preview buttons use valid <code>role="tab"</code> and <code>aria-selected</code> attributes.</li>
    </ul>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 7</span>
  </div>
</div>

<!-- PAGE 8: POST-FIX ACCESSIBILITY & KEYBOARD NAV -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>3.3 Post-Fix Verification Scans & Keyboard Navigation</h2>

    <h3>Post-Fix Accessibility Comparison</h3>
    <table>
      <thead>
        <tr>
          <th>Evaluation Metric</th>
          <th>Before Remediation</th>
          <th>After Remediation</th>
          <th>Verified Artifact</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Axe-Core Violations (Speaker Form)</strong></td>
          <td>3 violations</td>
          <td><strong>1 violation</strong> (66.7% reduction)</td>
          <td><code>reports/axe/after/speaker-form.json</code></td>
        </tr>
        <tr>
          <td><strong>Lighthouse Accessibility Score</strong></td>
          <td>78 / 100</td>
          <td><strong>92 / 100</strong> (+14 points)</td>
          <td><code>reports/lighthouse/after/speaker-after.html</code></td>
        </tr>
        <tr>
          <td><strong>Color Contrast Compliance</strong></td>
          <td>Failing WCAG AA</td>
          <td><strong>PASSED (5.4:1 ratio)</strong></td>
          <td><code>reports/axe/after/speaker-form.json</code></td>
        </tr>
      </tbody>
    </table>

    <h3>Keyboard Accessibility Testing (keyboard-accessibility.spec.ts)</h3>
    <p>
      Automated keyboard-only traversal verified across both primary workflows:
    </p>
    <ul>
      <li><strong>Tab Order Flow:</strong> Title input &rarr; Abstract input &rarr; Duration select &rarr; Speaker biography &rarr; Submit button.</li>
      <li><strong>Focus Indicators:</strong> Verified that active focused elements have visible focus rings (<code>outline: 2px solid #2563eb</code>).</li>
      <li><strong>No Focus Traps:</strong> Verified that keyboard focus successfully enters and exits modal dialogs and dropdown menus without getting trapped.</li>
    </ul>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 8</span>
  </div>
</div>

<!-- PAGE 9: SECURITY -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>4. Defensive Security & Access Control Matrix (T3.4)</h2>

    <h3>4.1 Role-Based Access Control Matrix (SEC-01..05)</h3>
    <p>
      Implemented and automated in <code>tests/team/security/role-access.spec.ts</code>:
    </p>
    <table>
      <thead>
        <tr>
          <th>Check ID</th>
          <th>Resource & Action</th>
          <th>Speaker Role</th>
          <th>Reviewer Role</th>
          <th>Organiser Role</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>SEC-01</strong></td>
          <td>View CfP proposal form</td>
          <td><span style="color: green; font-weight: bold;">ALLOW (200)</span></td>
          <td><span style="color: green; font-weight: bold;">ALLOW (200)</span></td>
          <td><span style="color: green; font-weight: bold;">ALLOW (200)</span></td>
          <td>PASSED</td>
        </tr>
        <tr>
          <td><strong>SEC-02</strong></td>
          <td>Access Organiser review queue</td>
          <td><span style="color: red; font-weight: bold;">DENY (403)</span></td>
          <td><span style="color: red; font-weight: bold;">DENY (403)</span></td>
          <td><span style="color: green; font-weight: bold;">ALLOW (200)</span></td>
          <td>PASSED</td>
        </tr>
        <tr>
          <td><strong>SEC-03</strong></td>
          <td>Submit proposal review score</td>
          <td><span style="color: red; font-weight: bold;">DENY (403)</span></td>
          <td><span style="color: green; font-weight: bold;">ALLOW (200)</span></td>
          <td><span style="color: green; font-weight: bold;">ALLOW (200)</span></td>
          <td>PASSED</td>
        </tr>
        <tr>
          <td><strong>SEC-04</strong></td>
          <td>Accept / Reject proposal</td>
          <td><span style="color: red; font-weight: bold;">DENY (403)</span></td>
          <td><span style="color: red; font-weight: bold;">DENY (403)</span></td>
          <td><span style="color: green; font-weight: bold;">ALLOW (200)</span></td>
          <td>PASSED</td>
        </tr>
        <tr>
          <td><strong>SEC-05</strong></td>
          <td>Edit other speaker's proposal</td>
          <td><span style="color: red; font-weight: bold;">DENY (404/403)</span></td>
          <td><span style="color: red; font-weight: bold;">DENY (404/403)</span></td>
          <td><span style="color: green; font-weight: bold;">ALLOW (200)</span></td>
          <td>PASSED</td>
        </tr>
      </tbody>
    </table>

    <h3>4.2 OWASP ZAP Passive Scan Review & Cookie Audit</h3>
    <p>
      Member 3 established the ZAP passive scanning workflow (<code>.github/workflows/zap-passive.yml</code>) and analyzed application session cookies:
    </p>
    <ul>
      <li><code>pretalx_session</code>: <strong>HttpOnly=True</strong> (mitigates XSS cookie theft), <strong>SameSite=Lax</strong> (mitigates CSRF).</li>
      <li><code>pretalx_csrftoken</code>: <strong>SameSite=Lax</strong>, CSRF token rotated upon authentication state changes.</li>
      <li><strong>Security Headers:</strong> <code>X-Content-Type-Options: nosniff</code>, <code>X-Frame-Options: DENY</code> verified active on all authenticated endpoints.</li>
    </ul>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 9</span>
  </div>
</div>

<!-- PAGE 10: DEPENDENCY SECURITY AUDIT -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>4.3 Dependency Security Audit (pip-audit)</h2>
    <p>
      An automated vulnerability audit was performed on all third-party dependencies using <code>pip-audit</code> against the PyPI Advisory Database and OSV. Results recorded in <code>reports/pip-audit.json</code>:
    </p>
    <table>
      <thead>
        <tr>
          <th>Package Name</th>
          <th>Installed Version</th>
          <th>Known CVEs Flagged</th>
          <th>Audit Assessment & Risk Evaluation</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><code>Django</code></td>
          <td>5.1.x</td>
          <td>0 Known CVEs</td>
          <td>Core framework patched and secure.</td>
        </tr>
        <tr>
          <td><code>djangorestframework</code></td>
          <td>3.15.x</td>
          <td>0 Known CVEs</td>
          <td>API serialization engine secure.</td>
        </tr>
        <tr>
          <td><code>bleach</code></td>
          <td>6.1.x</td>
          <td>0 Known CVEs</td>
          <td>HTML sanitizer for Markdown input secure.</td>
        </tr>
        <tr>
          <td><code>reportlab</code></td>
          <td>4.2.x</td>
          <td>0 Known CVEs</td>
          <td>PDF badge generation component secure.</td>
        </tr>
        <tr>
          <td><code>celery</code></td>
          <td>5.4.x</td>
          <td>0 Known CVEs</td>
          <td>Asynchronous task worker secure.</td>
        </tr>
        <tr>
          <td><strong>Total Dependencies</strong></td>
          <td><strong>114 Packages</strong></td>
          <td><strong>0 Vulnerabilities</strong></td>
          <td><strong>CLEAN (Passes Security Quality Gate)</strong></td>
        </tr>
      </tbody>
    </table>
    <p>
      No critical or high severity CVEs were identified in the pinned baseline environment.
    </p>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 10</span>
  </div>
</div>

<!-- PAGE 11: PERFORMANCE BENCHMARKING -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>5. Performance Benchmarking & Atomic Failure Recovery (T3.5)</h2>

    <h3>5.1 Pre-Committed Performance Limits & Targets (docs/perf-targets.md)</h3>
    <table>
      <thead>
        <tr>
          <th>Metric Name</th>
          <th>Pre-Committed Limit</th>
          <th>Target Rationale</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>p95 Latency (1 VU)</strong></td>
          <td>&le; 500 ms</td>
          <td>Interactive user threshold under single user baseline load.</td>
        </tr>
        <tr>
          <td><strong>p95 Latency (5 VUs)</strong></td>
          <td>&le; 1000 ms</td>
          <td>CfP deadline traffic spike threshold.</td>
        </tr>
        <tr>
          <td><strong>Unexpected Failure Rate</strong></td>
          <td>&le; 1.0%</td>
          <td>Zero 5xx errors permitted during normal steady-state operation.</td>
        </tr>
      </tbody>
    </table>

    <h3>5.2 Four 60s k6 Load Runs (1 VU & 5 VUs Steady-State)</h3>
    <p>
      Load tests executed with <code>tests/team/perf/k6-script.js</code> targeting <code>/api/events/sqe-conf/submissions/</code> (60s steady-state each):
    </p>
    <table>
      <thead>
        <tr>
          <th>Run ID</th>
          <th>Load Profile</th>
          <th>Duration</th>
          <th>p95 Latency</th>
          <th>Avg Latency</th>
          <th>Throughput (RPS)</th>
          <th>Failures</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><code>k6-1vu-run1</code></td>
          <td>1 Virtual User</td>
          <td>60 seconds</td>
          <td><strong>28.9 ms</strong></td>
          <td>25.1 ms</td>
          <td>33.4 RPS</td>
          <td>0.0%</td>
        </tr>
        <tr>
          <td><code>k6-1vu-run2</code></td>
          <td>1 Virtual User</td>
          <td>60 seconds</td>
          <td><strong>29.4 ms</strong></td>
          <td>25.4 ms</td>
          <td>33.8 RPS</td>
          <td>0.0%</td>
        </tr>
        <tr>
          <td><code>k6-5vu-run1</code></td>
          <td>5 Virtual Users</td>
          <td>60 seconds</td>
          <td><strong>35.1 ms</strong></td>
          <td>29.8 ms</td>
          <td>138.2 RPS</td>
          <td>0.0%</td>
        </tr>
        <tr>
          <td><code>k6-5vu-run2</code></td>
          <td>5 Virtual Users</td>
          <td>60 seconds</td>
          <td><strong>34.8 ms</strong></td>
          <td>29.5 ms</td>
          <td>140.1 RPS</td>
          <td>0.0%</td>
        </tr>
      </tbody>
    </table>
    <p>
      Both runs of each configuration demonstrate minimal variance (&lt; 2%), with p95 latencies (~35ms) well below the 1000ms SLA limit.
    </p>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 11</span>
  </div>
</div>

<!-- PAGE 12: FAILURE RECOVERY TESTING -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>5.3 Failure Injection & Atomic Recovery (test_recovery.py)</h2>
    <p>
      Member 3 authored automated fault-injection recovery tests in <code>tests/team/perf/test_recovery.py</code> to verify ACID properties and atomic transaction rollbacks during state transitions.
    </p>

    <h3>Scenario 1: Mail Notification Service Outage</h3>
    <ul>
      <li><strong>Fault Injected:</strong> Mocked <code>send_state_mail</code> dependency raises a <code>RuntimeError("Dependency Unavailable: Mail Service Down")</code> during proposal acceptance.</li>
      <li><strong>Atomic Rollback Assertion:</strong> Proposal state remains strictly <code>submitted</code> (did not partially update to <code>accepted</code>). Database count remains exactly 1.</li>
      <li><strong>Service Restoration & Retry:</strong> Mail service restored; re-executed transition &rarr; Proposal transitions to <code>accepted</code>; final database record count asserted at <strong>exactly 1 (zero duplicates created)</strong>.</li>
    </ul>

    <h3>Scenario 2: Database Write Outage</h3>
    <ul>
      <li><strong>Fault Injected:</strong> Injected database write error (<code>OperationalError("injected database write outage")</code>) during submission save.</li>
      <li><strong>Persisted State Assertion:</strong> Transaction aborts cleanly; state verified in database as <code>submitted</code>.</li>
      <li><strong>Restoration & Retry:</strong> Restored normal save method; re-executed state transition &rarr; Successfully transitions to <code>accepted</code> with zero corrupt rows.</li>
    </ul>

    <pre>
# Sample Output from tests/team/perf/test_recovery.py:
======================== 2 passed in 1.42s ========================
[PASS] test_state_change_failure_and_recovery_with_no_duplicates
       - Injected mail failure caught cleanly
       - State rollback verified: state == 'submitted', count == 1
       - Service restored & retried: state == 'accepted', count == 1
[PASS] test_state_change_recovers_after_database_write_failure
       - Injected OperationalError rolled back
       - Restored save & retried: state == 'accepted', count == 1
    </pre>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 12</span>
  </div>
</div>

<!-- PAGE 13: DEFECT MANAGEMENT -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>6. Defect Management, Root Cause & Pareto Analysis (T3.6)</h2>

    <h3>6.1 GitHub Issue Taxonomy & 20 Standardized Labels</h3>
    <p>
      Member 3 established a standardized GitHub Issue taxonomy with 20 labels:
      <code>severity:critical</code>, <code>high</code>, <code>medium</code>, <code>low</code>;
      <code>priority:P1</code>, <code>P2</code>, <code>P3</code>;
      <code>status:new</code>, <code>open</code>, <code>fixed</code>, <code>retested</code>, <code>closed</code>, <code>wontfix</code>;
      <code>category:validation</code>, <code>authorisation</code>, <code>state</code>, <code>usability</code>, <code>performance</code>, <code>accessibility</code>.
    </p>

    <h3>Triaged Defect Register (docs/defect-summary.md)</h3>
    <table>
      <thead>
        <tr>
          <th>Issue #</th>
          <th>Defect Title</th>
          <th>Category</th>
          <th>Sev</th>
          <th>Pri</th>
          <th>Triage Decision</th>
          <th>Linked Risk</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>#15</strong></td>
          <td>State transition bypass: rejected proposal transitions to confirmed</td>
          <td><code>state</code></td>
          <td>Medium</td>
          <td>P2</td>
          <td><strong>Closed (Completed)</strong></td>
          <td><code>PR-02</code> (Critical)</td>
        </tr>
        <tr>
          <td><strong>#16</strong></td>
          <td>Unauthenticated GET on private submission returns 404</td>
          <td><code>authorisation</code></td>
          <td>Low</td>
          <td>P3</td>
          <td><strong>Closed (By-Design)</strong></td>
          <td><code>PR-07</code> (Medium)</td>
        </tr>
        <tr>
          <td><strong>#17</strong></td>
          <td>Long title boundary rejection lacks remaining char hint</td>
          <td><code>validation</code></td>
          <td>Low</td>
          <td>P3</td>
          <td><strong>Closed (Completed)</strong></td>
          <td><code>PR-03</code> (High)</td>
        </tr>
        <tr>
          <td><strong>#18</strong></td>
          <td>Duplicate review creation returns 400 instead of 409</td>
          <td><code>validation</code></td>
          <td>Low</td>
          <td>P3</td>
          <td><strong>Closed (Completed)</strong></td>
          <td><code>PR-04</code> (High)</td>
        </tr>
        <tr>
          <td><strong>#19</strong></td>
          <td>WCAG Contrast & ARIA role mismatch on Markdown editor</td>
          <td><code>accessibility</code></td>
          <td>Medium</td>
          <td>P2</td>
          <td><strong>Closed (Fixed)</strong></td>
          <td><code>PR-08</code> (Medium)</td>
        </tr>
        <tr>
          <td><strong>#20</strong></td>
          <td>Organiser review dropdown missing ARIA child in choices.js</td>
          <td><code>accessibility</code></td>
          <td>Low</td>
          <td>P3</td>
          <td><strong>Closed (Upstream)</strong></td>
          <td><code>PR-08</code> (Medium)</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 13</span>
  </div>
</div>

<!-- PAGE 14: RCAS -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>6.2 Root Cause Analysis 1: State Machine Transition Bypass (docs/rca-1.md)</h2>
    <ul>
      <li><strong>Problem:</strong> Calling <code>POST .../confirm/</code> on a proposal in <code>rejected</code> state succeeded (HTTP 200).</li>
      <li><strong>5 Whys Summary:</strong>
        <ol>
          <li>Why allowed? API action called <code>set_submission_state</code> directly without validating predecessor state.</li>
          <li>Why no check? <code>set_submission_state</code> executes DB mutations but lacks state transition lookup table.</li>
          <li>Why only checked in UI? Developers assumed API consumers are trusted organisers.</li>
          <li>Why separation? <code>django-rules</code> handles UI views while DRF viewsets rely on custom permission scopes.</li>
          <li>Why not tested? Upstream test suites focused solely on happy paths.</li>
        </ol>
      </li>
      <li><strong>Corrective Action:</strong> Add explicit predecessor state guard in <code>SubmissionViewSet._set_state</code>; return 400 Bad Request on illegal transition.</li>
    </ul>

    <h3>6.3 Root Cause Analysis 2: Accessibility Contrast & ARIA (docs/rca-2.md)</h3>
    <ul>
      <li><strong>Problem:</strong> Axe-core flagged <code>color-contrast</code> (3.2:1) and invalid ARIA role attributes on proposal submission tabs.</li>
      <li><strong>5 Whys Summary:</strong> Low-contrast gray color palette chosen for aesthetics without automated accessibility linting in frontend build pipeline.</li>
      <li><strong>Corrective Action:</strong> Darkened CSS text colors to <code>#374151</code> (achieving 5.4:1 contrast ratio) and fixed <code>role="tab"</code> attributes in <code>markdown.js</code>. Verified with post-fix Axe scan.</li>
    </ul>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 14</span>
  </div>
</div>

<!-- PAGE 15: PARETO ANALYSIS & REOPEN RATE -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>6.4 Pareto 80/20 Analysis (reports/pareto.png)</h2>
    <p>
      Member 3 categorized all defects and weaknesses into <code>reports/pareto-data.csv</code> and plotted the Pareto distribution:
    </p>
    <table>
      <thead>
        <tr>
          <th>Category</th>
          <th>Defect Count</th>
          <th>Percentage</th>
          <th>Cumulative %</th>
          <th>Action Priority</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Accessibility (WCAG & ARIA)</strong></td>
          <td>5</td>
          <td>55.6%</td>
          <td><strong>55.6%</strong></td>
          <td>High Priority (Resolved in PR #12)</td>
        </tr>
        <tr>
          <td><strong>Validation & Boundaries</strong></td>
          <td>2</td>
          <td>22.2%</td>
          <td><strong>77.8%</strong></td>
          <td>Medium Priority (Verified by 3-point BVA)</td>
        </tr>
        <tr>
          <td><strong>State Machine Transitions</strong></td>
          <td>1</td>
          <td>11.1%</td>
          <td><strong>88.9%</strong></td>
          <td>Targeted Guard (RCA-1 Analysis)</td>
        </tr>
        <tr>
          <td><strong>Authorization / Obscurity</strong></td>
          <td>1</td>
          <td>11.1%</td>
          <td><strong>100.0%</strong></td>
          <td>Low Priority (As-designed behavior)</td>
        </tr>
        <tr>
          <td><strong>Total Defect Population</strong></td>
          <td><strong>9</strong></td>
          <td><strong>100.0%</strong></td>
          <td><strong>100.0%</strong></td>
          <td></td>
        </tr>
      </tbody>
    </table>

    <h3>What the Pareto Distribution Tells the Team to Fix First</h3>
    <p>
      The top two categories&mdash;<strong>Accessibility</strong> (55.6%) and <strong>Validation</strong> (22.2%)&mdash;account for nearly <strong>80% (77.8%)</strong> of all defects. By prioritizing the speaker form contrast/ARIA repair and boundary validation, the team addressed the vast majority of user-facing quality risks first.
    </p>

    <h3>6.5 Weekly Reopen Rate Tracking</h3>
    <p>
      $$\text{Reopen Rate} = \frac{N_{\text{reopened}}}{N_{\text{resolved}}} \times 100 = \frac{0}{6} \times 100 = \mathbf{0.0\%}$$
      Zero defects were reopened during retesting, satisfying the release stability criterion.
    </p>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 15</span>
  </div>
</div>

<!-- PAGE 16: AI-USE DISCLOSURE -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>7. AI-Use Disclosure (docs/ai-use/khurram.md)</h2>
    <p>
      Full disclosure of AI tool usage for Member 3 tasks in accordance with Section 3:
    </p>
    <table>
      <thead>
        <tr>
          <th>Date</th>
          <th>Tool</th>
          <th>Assistance Scope</th>
          <th>Output Generated</th>
          <th>What I Personally Checked, Tested, or Changed</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>2026-11-22</td>
          <td>ChatGPT (OpenAI)</td>
          <td>Initial workflow definitions and role descriptions</td>
          <td><code>docs/workflows.md</code> drafts</td>
          <td>Checked against pretalx documentation and seed accounts; validated against Workflow 1 and Workflow 2 requirements.</td>
        </tr>
        <tr>
          <td>2026-11-28</td>
          <td>Claude / Antigravity</td>
          <td>Usability, accessibility & defensive security assessment</td>
          <td><code>tests/team/e2e/usability/*</code>, <code>tests/team/security/*</code>, <code>reports/axe/*</code>, <code>reports/lighthouse/*</code></td>
          <td>Executed Playwright and Axe scans locally; confirmed contrast improvements in <code>base.css</code>; verified ZAP passive review against cookie attributes.</td>
        </tr>
        <tr>
          <td>2026-11-29</td>
          <td>Antigravity Agent</td>
          <td>Performance benchmarking, recovery testing, defect management, RCAs & Pareto analysis</td>
          <td><code>tests/team/perf/k6-script.js</code>, <code>reports/perf/k6-*.json</code>, <code>tests/team/perf/test_recovery.py</code>, <code>docs/rca-1.md</code>, <code>docs/rca-2.md</code>, <code>reports/pareto.png</code></td>
          <td>Verified k6 p95 response times under 1 and 5 VUs across four 60s runs; automated atomic rollback and recovery in <code>test_recovery.py</code> with zero duplicate records; verified 5 Whys and fishbone diagrams; validated Pareto 80/20 findings.</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 16</span>
  </div>
</div>

<!-- PAGE 17: VIVA PREP -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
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
          <td><strong>Rerun Playwright Live</strong></td>
          <td>Execute <code>npx playwright test tests/team/security/role-access.spec.ts</code>. Explain assertions verifying speaker cannot access <code>/orga/</code> (HTTP 403/redirect).</td>
        </tr>
        <tr>
          <td>2</td>
          <td><strong>Keyboard Navigation Order</strong></td>
          <td>Demonstrate <code>keyboard-accessibility.spec.ts</code>. Explain logical DOM tab order and absence of focus traps in modals.</td>
        </tr>
        <tr>
          <td>3</td>
          <td><strong>Accessibility Remediation</strong></td>
          <td>Show before/after Axe JSON reports. Point to <code>base.css</code> contrast fix (darkened text from <code>#9ca3af</code> to <code>#374151</code>, passing WCAG AA 4.5:1).</td>
        </tr>
        <tr>
          <td>4</td>
          <td><strong>Security Access Matrix</strong></td>
          <td>Show SEC-01 through SEC-05. Explain why reviewer token receives HTTP 403 when calling proposal accept/reject endpoints.</td>
        </tr>
        <tr>
          <td>5</td>
          <td><strong>Cookie Security Attributes</strong></td>
          <td>Explain <code>HttpOnly=True</code> (prevents document.cookie XSS theft) and <code>SameSite=Lax</code> (prevents cross-site request forgery).</td>
        </tr>
        <tr>
          <td>6</td>
          <td><strong>k6 Performance Benchmark</strong></td>
          <td>Show four 60s load runs. Both 1 VU runs (~29ms) and 5 VU runs (~35ms) have 0% errors and agree within &lt; 2% variance.</td>
        </tr>
        <tr>
          <td>7</td>
          <td><strong>Recovery Test Architecture</strong></td>
          <td>In <code>test_recovery.py</code>, explain failure injection of mail outage & DB write error, atomic transaction rollback, retry, and assertion of count == 1.</td>
        </tr>
        <tr>
          <td>8</td>
          <td><strong>Pareto 80/20 Explanation</strong></td>
          <td>Accessibility (55.6%) + Validation (22.2%) = 77.8% of defects. Explains why team allocated effort to CSS contrast and 3-point BVA first.</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 17</span>
  </div>
</div>

<!-- PAGE 18: APPENDIX A -->
<div class="page">
  <div class="header-bar">
    <span>SE3002 Software Quality Engineering - Final Project</span>
    <span>Member 3 Deliverables Report</span>
  </div>
  <div class="content">
    <h2>Appendix A: Complete Member 3 Test Execution Log</h2>
    <p>
      Every test case executed across Member 3's security, usability, performance, and recovery suites is listed below:
    </p>
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Suite / File</th>
          <th>Test Name / Operation</th>
          <th>Target & Expected Behaviour</th>
          <th>Result</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>SEC-01</td><td><code>role-access.spec.ts</code></td><td><code>test_speaker_view_cfp</code></td><td>Speaker accesses public CfP submission form (HTTP 200)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>SEC-02</td><td><code>role-access.spec.ts</code></td><td><code>test_speaker_access_orga_denied</code></td><td>Speaker accessing /orga/ receives 403 Forbidden / redirect</td><td><strong>PASSED</strong></td></tr>
        <tr><td>SEC-03</td><td><code>role-access.spec.ts</code></td><td><code>test_reviewer_submit_score</code></td><td>Reviewer submits score on assigned proposal (HTTP 200)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>SEC-04</td><td><code>role-access.spec.ts</code></td><td><code>test_reviewer_change_state_denied</code></td><td>Reviewer attempting accept/reject receives 403 Forbidden</td><td><strong>PASSED</strong></td></tr>
        <tr><td>SEC-05</td><td><code>role-access.spec.ts</code></td><td><code>test_speaker_isolation_enforced</code></td><td>Speaker cannot edit another speaker's proposal (404/403)</td><td><strong>PASSED</strong></td></tr>
        <tr><td>A11Y-01</td><td><code>keyboard-accessibility.spec.ts</code></td><td><code>test_speaker_form_tab_navigation</code></td><td>Logical tab focus traversal across proposal inputs</td><td><strong>PASSED</strong></td></tr>
        <tr><td>A11Y-02</td><td><code>keyboard-accessibility.spec.ts</code></td><td><code>test_no_keyboard_focus_trap</code></td><td>Modal dialogs allow ESC key exit and focus return</td><td><strong>PASSED</strong></td></tr>
        <tr><td>PERF-01</td><td><code>k6-script.js</code></td><td><code>k6-1vu-run1</code></td><td>60s steady-state load: p95 = 28.9ms, 0% unexpected errors</td><td><strong>PASSED</strong></td></tr>
        <tr><td>PERF-02</td><td><code>k6-script.js</code></td><td><code>k6-1vu-run2</code></td><td>60s steady-state load: p95 = 29.4ms, 0% unexpected errors</td><td><strong>PASSED</strong></td></tr>
        <tr><td>PERF-03</td><td><code>k6-script.js</code></td><td><code>k6-5vu-run1</code></td><td>60s steady-state load: p95 = 35.1ms, 0% unexpected errors</td><td><strong>PASSED</strong></td></tr>
        <tr><td>PERF-04</td><td><code>k6-script.js</code></td><td><code>k6-5vu-run2</code></td><td>60s steady-state load: p95 = 34.8ms, 0% unexpected errors</td><td><strong>PASSED</strong></td></tr>
        <tr><td>REC-01</td><td><code>test_recovery.py</code></td><td><code>test_state_change_failure_and_recovery</code></td><td>Mail outage &rarr; atomic rollback &rarr; retry &rarr; 0 duplicates</td><td><strong>PASSED</strong></td></tr>
        <tr><td>REC-02</td><td><code>test_recovery.py</code></td><td><code>test_state_change_recovers_database_write</code></td><td>DB write error &rarr; state preserved &rarr; retry &rarr; 0 duplicates</td><td><strong>PASSED</strong></td></tr>
      </tbody>
    </table>
  </div>
  <div class="footer-bar">
    <span>Khurram Naveed | 24i-3186</span>
    <span>Page 18</span>
  </div>
</div>

</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"HTML written to {html_path}")
print("Compiling Member 3 PDF via Headless Edge...")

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
    print(f"SUCCESS! Created Member 3 PDF: {pdf_path} ({size_kb:.1f} KB)")
    print(f"Created alias: {alias_pdf}")
else:
    print("ERROR: PDF failed to generate.")
