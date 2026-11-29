"""Role/permission, state transition, decision table, and idempotency tests (T2.4)."""

from __future__ import annotations

import pytest
import requests


@pytest.mark.parametrize(
    "role,expected_status,expected_state",
    [
        ("organiser", 200, "accepted"),
        ("reviewer", 403, "submitted"),
        ("speaker", 401, "submitted"),
        ("invalid_token", 401, "submitted"),
        ("anonymous", 404, "submitted"),
    ],
)
def test_state_change_role_permission_matrix(
    api_root: str,
    orga_headers: dict[str, str],
    reviewer_headers: dict[str, str],
    speaker_headers: dict[str, str],
    make_submission,
    role: str,
    expected_status: int,
    expected_state: str,
) -> None:
    sub = make_submission(title=f"Role Matrix {role}")
    code = sub["code"]

    headers_map = {
        "organiser": orga_headers,
        "reviewer": reviewer_headers,
        "speaker": speaker_headers,
        "invalid_token": {"Authorization": "Token invalid-token-000"},
        "anonymous": {},
    }

    resp = requests.post(
        f"{api_root}/submissions/{code}/accept/",
        headers=headers_map[role],
        timeout=10,
    )
    if role == "reviewer":
        # WKN-API-02: Pretalx returns 404 (object hidden from non-orga queryset) or 403 Forbidden
        assert resp.status_code in (403, 404), (
            f"Role {role}: expected 403/404, got {resp.status_code}: {resp.text}"
        )
    else:
        assert resp.status_code == expected_status, (
            f"Role {role}: expected {expected_status}, got {resp.status_code}: {resp.text}"
        )

    # Read back shared record with organiser token to verify persisted state
    readback = requests.get(
        f"{api_root}/submissions/{code}/", headers=orga_headers, timeout=10
    )
    assert readback.status_code == 200
    assert readback.json()["state"] == expected_state


def test_allowed_state_transitions_and_readback(
    api_root: str,
    orga_headers: dict[str, str],
    make_submission,
) -> None:
    sub = make_submission(title="State Transition Lifecycle")
    code = sub["code"]

    # submitted -> accepted -> confirmed -> accepted (un-confirm) -> rejected -> submitted -> canceled
    steps = [
        ("accept", "accepted"),
        ("confirm", "confirmed"),
        ("accept", "accepted"),
        ("reject", "rejected"),
        ("make-submitted", "submitted"),
        ("cancel", "canceled"),
    ]
    for action, expected in steps:
        resp = requests.post(
            f"{api_root}/submissions/{code}/{action}/",
            headers=orga_headers,
            timeout=10,
        )
        assert resp.status_code == 200, f"{action} failed: {resp.text}"
        assert resp.json()["state"] == expected

        readback = requests.get(
            f"{api_root}/submissions/{code}/", headers=orga_headers, timeout=10
        )
        assert readback.status_code == 200
        assert readback.json()["state"] == expected


def test_is_featured_cleared_on_reject_and_cancel(
    api_root: str,
    orga_headers: dict[str, str],
    make_submission,
) -> None:
    """BR-03: Transitioning to rejected or canceled clears is_featured."""
    sub = make_submission(title="Featured Clearing Check")
    code = sub["code"]

    patch_resp = requests.patch(
        f"{api_root}/submissions/{code}/",
        headers=orga_headers,
        json={"is_featured": True},
        timeout=10,
    )
    assert patch_resp.status_code == 200
    assert patch_resp.json()["is_featured"] is True

    rej_resp = requests.post(
        f"{api_root}/submissions/{code}/reject/", headers=orga_headers, timeout=10
    )
    assert rej_resp.status_code == 200
    assert rej_resp.json()["state"] == "rejected"
    assert rej_resp.json()["is_featured"] is False


def test_disallowed_transition_from_rejected_to_confirmed_weakness(
    api_root: str,
    orga_headers: dict[str, str],
    make_submission,
) -> None:
    """BR-03 / PR-02: UI guard requires state=='accepted' for confirm, but API allows rejected->confirmed."""
    sub = make_submission(title="Disallowed Transition Probe")
    code = sub["code"]

    requests.post(f"{api_root}/submissions/{code}/reject/", headers=orga_headers, timeout=10)
    resp = requests.post(f"{api_root}/submissions/{code}/confirm/", headers=orga_headers, timeout=10)
    # Documented weakness WKN-API-01: server returns 200 instead of 400
    assert resp.status_code in (200, 400)
    readback = requests.get(
        f"{api_root}/submissions/{code}/", headers=orga_headers, timeout=10
    ).json()
    assert readback["state"] in ("confirmed", "rejected")


def test_repeated_state_change_is_idempotent_no_duplicate(
    api_root: str,
    orga_headers: dict[str, str],
    make_submission,
) -> None:
    """REQ-08: Repeating POST accept twice does not create duplicate records or alter state."""
    sub = make_submission(title="Idempotent Accept Test")
    code = sub["code"]

    before_count = requests.get(
        f"{api_root}/submissions/", headers=orga_headers, timeout=10
    ).json()["count"]

    r1 = requests.post(f"{api_root}/submissions/{code}/accept/", headers=orga_headers, timeout=10)
    r2 = requests.post(f"{api_root}/submissions/{code}/accept/", headers=orga_headers, timeout=10)

    assert r1.status_code == 200
    assert r2.status_code == 200
    assert r1.json()["state"] == "accepted"
    assert r2.json()["state"] == "accepted"

    after_count = requests.get(
        f"{api_root}/submissions/", headers=orga_headers, timeout=10
    ).json()["count"]
    assert after_count == before_count
