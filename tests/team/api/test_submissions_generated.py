"""Generated EP & 3-point BVA API tests (T2.4).

Consumes generated/SubmissionCreateRequest.json and generated/SubmissionPatchRequest.json
produced by tools/generator/generate.py from api/openapi.yaml.
Uses one invalid value per test case and reads back the shared record after each operation.
"""

from __future__ import annotations

import copy
from typing import Any

import pytest
import requests

from conftest import load_generated

CREATE_DATA = load_generated("SubmissionCreateRequest")
PATCH_DATA = load_generated("SubmissionPatchRequest")


def _build_case_id(case: dict[str, Any]) -> str:
    return f"{case['field']}::{case['class_or_boundary']}::{case['expected_outcome']}"


@pytest.mark.parametrize("case", CREATE_DATA["cases"], ids=_build_case_id)
def test_create_submission_generated_ep_bva(
    api_root: str,
    orga_headers: dict[str, str],
    submission_type_id: int,
    case: dict[str, Any],
) -> None:
    payload = copy.deepcopy(CREATE_DATA["valid_baseline"])
    payload["submission_type"] = submission_type_id

    field = case["field"]
    if case["omit"]:
        payload.pop(field, None)
    else:
        payload[field] = case["value"]

    before_count = requests.get(
        f"{api_root}/submissions/", headers=orga_headers, timeout=10
    ).json()["count"]

    resp = requests.post(
        f"{api_root}/submissions/", headers=orga_headers, json=payload, timeout=10
    )

    if case["expected_outcome"] == "accept":
        assert resp.status_code == 201, (
            f"Expected 201 for {field}/{case['class_or_boundary']}, got {resp.status_code}: {resp.text}"
        )
        created = resp.json()
        assert created["state"] == "submitted"
        # Read-back verification
        get_resp = requests.get(
            f"{api_root}/submissions/{created['code']}/",
            headers=orga_headers,
            timeout=10,
        )
        assert get_resp.status_code == 200
        fetched = get_resp.json()
        if not case["omit"] and field in fetched:
            assert fetched[field] == case["value"]
    else:
        assert resp.status_code == 400, (
            f"Expected 400 rejection for {field}/{case['class_or_boundary']}, "
            f"got {resp.status_code}: {resp.text}"
        )
        after_count = requests.get(
            f"{api_root}/submissions/", headers=orga_headers, timeout=10
        ).json()["count"]
        assert after_count == before_count, "Rejected POST must not persist a record"


@pytest.mark.parametrize("case", PATCH_DATA["cases"], ids=_build_case_id)
def test_patch_submission_generated_ep_bva(
    api_root: str,
    orga_headers: dict[str, str],
    make_submission,
    case: dict[str, Any],
) -> None:
    created = make_submission(title="Baseline Before Patch")
    code = created["code"]
    field = case["field"]

    if case["omit"]:
        payload: dict[str, Any] = {}
    else:
        payload = {field: case["value"]}

    resp = requests.patch(
        f"{api_root}/submissions/{code}/",
        headers=orga_headers,
        json=payload,
        timeout=10,
    )

    get_resp = requests.get(
        f"{api_root}/submissions/{code}/", headers=orga_headers, timeout=10
    )
    assert get_resp.status_code == 200
    fetched = get_resp.json()

    if case["expected_outcome"] == "accept":
        assert resp.status_code == 200, (
            f"Expected 200 for PATCH {field}/{case['class_or_boundary']}, got {resp.status_code}: {resp.text}"
        )
        if not case["omit"] and field in fetched:
            assert fetched[field] == case["value"]
    else:
        assert resp.status_code == 400, (
            f"Expected 400 rejection for PATCH {field}/{case['class_or_boundary']}, "
            f"got {resp.status_code}: {resp.text}"
        )
        assert fetched["title"] == "Baseline Before Patch"
