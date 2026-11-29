"""
UC-M2b: Organiser changes the submission decision (accept / reject).

Test Cases
----------
TC-M2b-01  Main Flow  – Organiser accepts a submitted proposal → state = accepted
TC-M2b-02  Alt Flow 1 – Organiser rejects a submitted proposal → state = rejected
TC-M2b-03  Alt Flow 2 – Organiser accepts then rejects → state = rejected
TC-M2b-04  Exc Flow 1 – Reviewer cannot change submission state (controls absent/403)
TC-M2b-05  Exc Flow 2 – Unauthenticated access to orga page → redirect to login

Pre-conditions
--------------
- pretalx server running at BASE_URL with sqe-conf seeded
- API_TOKEN set to a valid organiser token (by run_e2e_tests.sh)
- Organiser: organiser@sqe.test / SqeTest-2026!
- Reviewer: reviewer@sqe.test / SqeTest-2026!
"""

import requests
import pytest

from conftest import (
    BASE_URL,
    EVENT_SLUG,
    make_submission_via_api,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _orga_submission_list_url() -> str:
    return f"{BASE_URL}/orga/event/{EVENT_SLUG}/submissions/"


def _orga_submission_url(code: str) -> str:
    return f"{BASE_URL}/orga/event/{EVENT_SLUG}/submissions/{code}/"


def _api_get_submission(code: str, headers: dict) -> dict:
    r = requests.get(
        f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
        headers=headers,
    )
    assert r.status_code == 200, f"GET submission failed: {r.text}"
    return r.json()


def _api_set_state(code: str, state: str, headers: dict) -> None:
    r = requests.patch(
        f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
        headers=headers,
        json={"pending_state": state},
    )
    assert r.status_code in (200, 204), f"State transition failed: {r.text}"


# ---------------------------------------------------------------------------
# TC-M2b-01: Main Flow — Organiser accepts a submitted proposal
# ---------------------------------------------------------------------------

def test_organiser_accepts_submission(orga_context, api_headers):
    """Organiser finds a submitted proposal and clicks Accept via the UI."""
    sess = requests.Session()
    sub = make_submission_via_api(sess, BASE_URL, EVENT_SLUG, api_headers,
                                  title="Accept Test TC-M2b-01")
    code = sub["code"]

    page = orga_context.new_page()
    try:
        # Navigate directly to the submission detail page
        page.goto(_orga_submission_url(code))
        page.wait_for_load_state("networkidle")

        # Click Accept
        accept_btn = page.locator(
            "a:has-text('Accept'), button:has-text('Accept'), "
            "input[value='Accept']"
        ).first
        accept_btn.click()
        page.wait_for_load_state("networkidle")

        # Confirm if a confirmation dialog appears
        confirm = page.locator(
            "button:has-text('Confirm'), button:has-text('Yes, accept'), "
            "button:has-text('Yes'), input[type='submit']"
        ).first
        if confirm.is_visible():
            confirm.click()
            page.wait_for_load_state("networkidle")

        # Page should now show "accepted" badge or text
        content = page.content().lower()
        assert "accepted" in content, \
            f"'accepted' not found on page after organiser acceptance: {page.url}"

        # Cross-check via API
        api_data = _api_get_submission(code, api_headers)
        assert api_data["state"] == "accepted", \
            f"API reports state = {api_data['state']!r} instead of 'accepted'"

    finally:
        page.close()
        requests.delete(
            f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
            headers=api_headers,
        )


# ---------------------------------------------------------------------------
# TC-M2b-02: Alt Flow 1 — Organiser rejects a submitted proposal
# ---------------------------------------------------------------------------

def test_organiser_rejects_submission(orga_context, api_headers):
    """Organiser finds a submitted proposal and clicks Reject via the UI."""
    sess = requests.Session()
    sub = make_submission_via_api(sess, BASE_URL, EVENT_SLUG, api_headers,
                                  title="Reject Test TC-M2b-02")
    code = sub["code"]

    page = orga_context.new_page()
    try:
        page.goto(_orga_submission_url(code))
        page.wait_for_load_state("networkidle")

        reject_btn = page.locator(
            "a:has-text('Reject'), button:has-text('Reject'), "
            "input[value='Reject']"
        ).first
        reject_btn.click()
        page.wait_for_load_state("networkidle")

        confirm = page.locator(
            "button:has-text('Confirm'), button:has-text('Yes, reject'), "
            "button:has-text('Yes'), input[type='submit']"
        ).first
        if confirm.is_visible():
            confirm.click()
            page.wait_for_load_state("networkidle")

        content = page.content().lower()
        assert "rejected" in content, \
            f"'rejected' not found on page after rejection: {page.url}"

        api_data = _api_get_submission(code, api_headers)
        assert api_data["state"] == "rejected", \
            f"API reports state = {api_data['state']!r} instead of 'rejected'"

    finally:
        page.close()
        requests.delete(
            f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
            headers=api_headers,
        )


# ---------------------------------------------------------------------------
# TC-M2b-03: Alt Flow 2 — Accept then Reject
# ---------------------------------------------------------------------------

def test_organiser_accepts_then_rejects(orga_context, api_headers):
    """Organiser accepts via API (shortcut), then rejects via UI."""
    sess = requests.Session()
    sub = make_submission_via_api(sess, BASE_URL, EVENT_SLUG, api_headers,
                                  title="Accept-Reject TC-M2b-03")
    code = sub["code"]

    # Accept via API so we can test the Reject transition via UI
    _api_set_state(code, "accepted", api_headers)
    pre = _api_get_submission(code, api_headers)
    assert pre["state"] == "accepted", "Pre-condition: state should be accepted"

    page = orga_context.new_page()
    try:
        page.goto(_orga_submission_url(code))
        page.wait_for_load_state("networkidle")

        reject_btn = page.locator(
            "a:has-text('Reject'), button:has-text('Reject'), "
            "input[value='Reject']"
        ).first
        reject_btn.click()
        page.wait_for_load_state("networkidle")

        confirm = page.locator(
            "button:has-text('Confirm'), button:has-text('Yes, reject'), "
            "button:has-text('Yes'), input[type='submit']"
        ).first
        if confirm.is_visible():
            confirm.click()
            page.wait_for_load_state("networkidle")

        api_data = _api_get_submission(code, api_headers)
        assert api_data["state"] == "rejected", \
            f"API reports state = {api_data['state']!r} after accept→reject"

    finally:
        page.close()
        requests.delete(
            f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
            headers=api_headers,
        )


# ---------------------------------------------------------------------------
# TC-M2b-04: Exc Flow 1 — Reviewer cannot change submission state
# ---------------------------------------------------------------------------

def test_reviewer_cannot_change_state(reviewer_context, api_headers):
    """
    Reviewer logs in and navigates to a submission detail page.
    Accept/Reject action controls should not be present (or action returns 403).
    """
    sess = requests.Session()
    sub = make_submission_via_api(sess, BASE_URL, EVENT_SLUG, api_headers,
                                  title="Reviewer Block TC-M2b-04")
    code = sub["code"]

    page = reviewer_context.new_page()
    try:
        page.goto(_orga_submission_url(code))
        page.wait_for_load_state("networkidle")

        current_url = page.url
        status = page.evaluate("() => document.title")

        # Either: reviewer is redirected to login/403, OR the page loads but
        # the Accept/Reject buttons are absent for reviewer role.
        is_redirected = (
            "/login" in current_url
            or "403" in current_url
            or "forbidden" in current_url.lower()
        )

        accept_btn = page.locator(
            "a:has-text('Accept'), button:has-text('Accept'), input[value='Accept']"
        )
        reject_btn = page.locator(
            "a:has-text('Reject'), button:has-text('Reject'), input[value='Reject']"
        )

        if not is_redirected:
            # Must not have Accept / Reject controls
            accept_visible = accept_btn.count() > 0 and accept_btn.first.is_visible()
            reject_visible = reject_btn.count() > 0 and reject_btn.first.is_visible()
            assert not accept_visible, \
                "Reviewer should not see Accept button on submission detail"
            assert not reject_visible, \
                "Reviewer should not see Reject button on submission detail"

    finally:
        page.close()
        requests.delete(
            f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
            headers=api_headers,
        )


# ---------------------------------------------------------------------------
# TC-M2b-05: Exc Flow 2 — Unauthenticated access to orga page → login redirect
# ---------------------------------------------------------------------------

def test_unauthenticated_redirected_to_login(anon_context):
    """Unauthenticated browser accessing orga submissions is redirected to login."""
    page = anon_context.new_page()
    try:
        # Try to access a known orga page without logging in
        page.goto(f"{BASE_URL}/orga/event/{EVENT_SLUG}/submissions/")
        page.wait_for_load_state("networkidle")

        final_url = page.url
        assert "/login" in final_url or "/auth" in final_url, \
            f"Expected redirect to login, but landed at: {final_url}"

    finally:
        page.close()
