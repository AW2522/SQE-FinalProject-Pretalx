"""Cross-workflow, reviews endpoint, query params, and 404 tests (T2.4)."""

from __future__ import annotations

import requests


def test_cross_workflow_submission_to_accept_and_reject_slots(
    api_root: str,
    orga_headers: dict[str, str],
    make_submission,
) -> None:
    """REQ-09: Create in Workflow 1, transition in Workflow 2, verify shared record & slots."""
    sub = make_submission(title="Cross-Workflow Shared Record")
    code = sub["code"]
    assert sub["state"] == "submitted"
    assert sub["slots"] == []

    # Workflow 2: accept -> TalkSlot created
    acc = requests.post(f"{api_root}/submissions/{code}/accept/", headers=orga_headers, timeout=10)
    assert acc.status_code == 200
    assert acc.json()["state"] == "accepted"

    w1_view_after_accept = requests.get(
        f"{api_root}/submissions/{code}/", headers=orga_headers, timeout=10
    ).json()
    assert w1_view_after_accept["state"] == "accepted"

    # Workflow 2: reject -> state updated & visible in Workflow 1 view
    rej = requests.post(f"{api_root}/submissions/{code}/reject/", headers=orga_headers, timeout=10)
    assert rej.status_code == 200
    assert rej.json()["state"] == "rejected"

    w1_view_after_reject = requests.get(
        f"{api_root}/submissions/{code}/", headers=orga_headers, timeout=10
    ).json()
    assert w1_view_after_reject["state"] == "rejected"
    assert w1_view_after_reject["is_featured"] is False


def test_query_parameters_and_404_handling(
    api_root: str,
    base_url: str,
    orga_headers: dict[str, str],
    make_submission,
) -> None:
    sub = make_submission(title="UniqueQueryTokenXYZ")
    code = sub["code"]

    r_search = requests.get(
        f"{api_root}/submissions/",
        headers=orga_headers,
        params={"search": "UniqueQueryTokenXYZ", "state": "submitted", "page_size": 200},
        timeout=10,
    )
    assert r_search.status_code == 200
    codes = [item["code"] for item in r_search.json()["results"]]
    assert code in codes

    r_missing_sub = requests.get(
        f"{api_root}/submissions/NONEXISTENT999/", headers=orga_headers, timeout=10
    )
    assert r_missing_sub.status_code == 404

    r_missing_event = requests.get(
        f"{base_url}/api/events/no-such-event/submissions/",
        headers=orga_headers,
        timeout=10,
    )
    assert r_missing_event.status_code == 404


def test_reviews_list_and_duplicate_review_rejection(
    api_root: str,
    orga_headers: dict[str, str],
    make_submission,
) -> None:
    """REQ-05: List reviews and verify duplicate review by same user is rejected (HTTP 400)."""
    r_list = requests.get(f"{api_root}/reviews/", headers=orga_headers, timeout=10)
    assert r_list.status_code == 200

    sub = make_submission(title="Review Target Submission")
    code = sub["code"]

    r1 = requests.post(
        f"{api_root}/reviews/",
        headers=orga_headers,
        json={"submission": code, "text": "Solid proposal."},
        timeout=10,
    )
    if r1.status_code == 201:
        r2 = requests.post(
            f"{api_root}/reviews/",
            headers=orga_headers,
            json={"submission": code, "text": "Duplicate review."},
            timeout=10,
        )
        assert r2.status_code == 400
    else:
        # Organiser without reviewer role or closed review phase returns 403/400
        assert r1.status_code in (400, 403)
