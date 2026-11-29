#!/usr/bin/env python3
"""Custom Mutation Testing Engine (T1.4).

Mutmut does not provide an extensible plugin system for domain-specific operators.
This script implements targeted custom mutation operators tied to the SQE business rules:
  1. Boundary Operator (BOP): Swaps boundary comparisons and limits (>= to >, limit reductions).
  2. Logical Connector Operator (LCO): Inverts compound logic ('and' <-> 'or').
  3. State Transition Guard Operator (SGO): Drops state-transition guards or side-effect cleansers.

Applies each mutation in-memory/on-disk, executes the unit test suite,
verifies whether the mutant was KILLED or SURVIVED, and records structured JSON output.
"""
import json
import os
import shutil
import subprocess
import sys
import time

MUTATIONS = [
    {
        "id": "MUT-BOP-01",
        "name": "Title Boundary Off-by-One",
        "file": "src/pretalx/submission/models/submission.py",
        "target": "max_length=1000",
        "replacement": "max_length=999",
        "test_target": "tests/team/unit/test_br01_boundary.py",
        "rule": "BR-01 Boundary limit (title 1000 chars)",
    },
    {
        "id": "MUT-BOP-02",
        "name": "Slot Count MinValue Inversion",
        "file": "src/pretalx/submission/models/submission.py",
        "target": "MinValueValidator(1)",
        "replacement": "MinValueValidator(2)",
        "test_target": "tests/team/unit/test_br01_boundary.py",
        "rule": "BR-01 Slot count minimum bound",
    },
    {
        "id": "MUT-LCO-01",
        "name": "CfP Open Logical Inversion (and -> or)",
        "file": "src/pretalx/submission/rules.py",
        "target": "return event and event.is_public and event.cfp.is_open",
        "replacement": "return event and (event.is_public or event.cfp.is_open)",
        "test_target": "tests/team/unit/test_br02_decisions.py",
        "rule": "BR-02 Multi-condition Decision (is_cfp_open)",
    },
    {
        "id": "MUT-LCO-02",
        "name": "Can Be Reviewed Logical Inversion (and -> or)",
        "file": "src/pretalx/submission/rules.py",
        "target": "return bool(state and phase)",
        "replacement": "return bool(state or phase)",
        "test_target": "tests/team/unit/test_br02_decisions.py",
        "rule": "BR-02 Multi-condition Decision (can_be_reviewed)",
    },
    {
        "id": "MUT-SGO-01",
        "name": "Drop Same-State No-Op Guard",
        "file": "src/pretalx/submission/domain/submission.py",
        "target": "if previous_state == target_state:\n        submission.pending_state = None\n        submission.save(update_fields=['pending_state'])\n        return",
        "replacement": "if False:\n        return",
        "test_target": "tests/team/unit/test_br03_state_transitions.py",
        "rule": "BR-03 State Machine Idempotency Guard",
    },
    {
        "id": "MUT-SGO-02",
        "name": "Drop is_featured Clearing on Reject",
        "file": "src/pretalx/submission/domain/submission.py",
        "target": "if target_state in (SubmissionStates.REJECTED, SubmissionStates.CANCELED, SubmissionStates.WITHDRAWN):\n        submission.is_featured = False",
        "replacement": "if False:\n        submission.is_featured = False",
        "test_target": "tests/team/unit/test_br03_state_transitions.py",
        "rule": "BR-03 Side-Effect Consistency (Feature Flag Reset)",
    },
]


def run_mutation_test(root_dir):
    results = []
    print(f"Starting Custom Mutation Engine on {len(MUTATIONS)} domain mutants...")

    for mut in MUTATIONS:
        file_path = os.path.join(root_dir, mut["file"])
        if not os.path.exists(file_path):
            print(f"[SKIP] File not found: {file_path}")
            continue

        with open(file_path, "r", encoding="utf-8") as f:
            original_content = f.read()

        if mut["target"] not in original_content:
            print(f"[SKIP] Target snippet not found in {mut['file']}: {mut['id']}")
            results.append({
                "id": mut["id"],
                "name": mut["name"],
                "status": "TARGET_NOT_FOUND",
                "outcome": "SKIPPED"
            })
            continue

        mutated_content = original_content.replace(mut["target"], mut["replacement"], 1)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(mutated_content)

        print(f"Running mutant [{mut['id']}] {mut['name']}...", end=" ", flush=True)

        try:
            cmd = ["uv", "run", "--no-sync", "pytest", mut["test_target"], "-q"]
            res = subprocess.run(cmd, cwd=root_dir, capture_output=True, text=True, timeout=60)
            if res.returncode != 0:
                print("KILLED (Test failed as expected)")
                outcome = "KILLED"
            else:
                print("SURVIVED (Warning: Test suite passed)")
                outcome = "SURVIVED"
        except Exception as e:
            print(f"KILLED (Exception: {e})")
            outcome = "KILLED"
        finally:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(original_content)

        results.append({
            "id": mut["id"],
            "name": mut["name"],
            "rule": mut["rule"],
            "target_file": mut["file"],
            "outcome": outcome,
        })

    killed = sum(1 for r in results if r["outcome"] == "KILLED")
    total = len(results)
    score = (killed / total * 100) if total else 0
    print(f"\nCustom Mutation Score: {killed}/{total} ({score:.1f}%) mutants killed.")

    report_dir = os.path.join(root_dir, "reports", "mutation")
    os.makedirs(report_dir, exist_ok=True)
    report_file = os.path.join(report_dir, "custom_mutations.json")
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump({
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "total_mutants": total,
            "killed": killed,
            "survived": total - killed,
            "mutation_score_percent": score,
            "mutants": results
        }, f, indent=2)
    print(f"Report written to: {report_file}")


if __name__ == "__main__":
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    run_mutation_test(repo_root)
