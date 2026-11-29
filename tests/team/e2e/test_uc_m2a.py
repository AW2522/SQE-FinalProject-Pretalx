"""
UC-M2a: Speaker edits / withdraws a submitted proposal.

Test Cases
----------
TC-M2a-01  Main Flow    – Speaker edits title + abstract → save → verify persisted
TC-M2a-02  Alt Flow 1   – Speaker withdraws a submitted proposal → state = withdrawn
TC-M2a-03  Alt Flow 2   – Speaker withdraws an accepted proposal → state = withdrawn
TC-M2a-04  Exc Flow 1   – Save with empty title → validation error shown, DB unchanged
TC-M2a-05  Exc Flow 2   – Withdraw option absent for rejected proposals

Pre-conditions
--------------
- pretalx server running at BASE_URL with sqe-conf seeded
- API_TOKEN set to a valid organiser token (by run_e2e_tests.sh)
- Speaker account: speaker@sqe.test / SqeTest-2026!
"""

import requests
import pytest

from helpers import (
    BASE_URL,
    EVENT_SLUG,
    make_submission_via_api,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _api_get_submission(code: str, headers: dict) -> dict:
    r = requests.get(
        f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
        headers=headers,
    )
    assert r.status_code == 200, f"GET submission failed: {r.text}"
    return r.json()


def _api_set_state(code: str, state: str, headers: dict) -> None:
    """POST to pretalx action endpoint: state = 'accept', 'reject', or 'withdraw'."""
    r = requests.post(
        f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/{state}/",
        headers=headers,
    )
    assert r.status_code in (200, 204), f"State transition ({state}) failed: {r.text}"


def _speaker_submission_url(code: str) -> str:
    """In pretalx, this URL IS the submission edit form for the speaker."""
    return f"{BASE_URL}/{EVENT_SLUG}/me/submissions/{code}/"


def _speaker_withdraw_url(code: str) -> str:
    return f"{BASE_URL}/{EVENT_SLUG}/me/submissions/{code}/withdraw"


def _speaker_submission_list_url() -> str:
    return f"{BASE_URL}/{EVENT_SLUG}/me/submissions/"


# ---------------------------------------------------------------------------
# TC-M2a-01: Main Flow — Speaker edits title and abstract
# ---------------------------------------------------------------------------

def test_speaker_edit_title_and_abstract(speaker_context, api_headers):
    """Speaker navigates to their submission edit page, edits title + abstract, saves."""
    sess = requests.Session()
    sub = make_submission_via_api(sess, BASE_URL, EVENT_SLUG, api_headers,
                                  title="Original Title TC-M2a-01")
    code = sub["code"]

    page = speaker_context.new_page()
    try:
        # In pretalx, /{event}/me/submissions/{code}/ IS the edit form directly
        page.goto(_speaker_submission_url(code))
        page.wait_for_load_state("networkidle")

        # Title input is directly on the page
        title_input = page.locator("input[name='title']").first
        title_input.wait_for(state="visible", timeout=15000)
        title_input.fill("Updated Title TC-M2a-01")

        # Abstract field
        page.locator("textarea[name='abstract'], #id_abstract").first.fill(
            "Updated abstract for TC-M2a-01 automated test."
        )

        # Submit form
        page.locator("button[type='submit'], input[type='submit']").first.click()
        page.wait_for_load_state("networkidle")

        # Verify no error messages
        error_msgs = page.locator(".alert-danger, .errorlist, [class*='error']").all_text_contents()
        assert not any("title" in m.lower() for m in error_msgs), \
            f"Unexpected error after save: {error_msgs}"

        # Cross-check via API
        api_data = _api_get_submission(code, api_headers)
        assert api_data["title"] == "Updated Title TC-M2a-01", \
            f"API still returns old title: {api_data['title']}"

    finally:
        page.close()
        requests.delete(
            f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
            headers=api_headers,
        )


# ---------------------------------------------------------------------------
# TC-M2a-02: Alt Flow 1 — Withdraw a submitted proposal
# ---------------------------------------------------------------------------

def test_speaker_withdraw_submitted_proposal(speaker_context, api_headers):
    """Speaker withdraws a proposal that is in 'submitted' state."""
    sess = requests.Session()
    sub = make_submission_via_api(sess, BASE_URL, EVENT_SLUG, api_headers,
                                  title="Withdraw Test TC-M2a-02")
    code = sub["code"]

    page = speaker_context.new_page()
    try:
        # Navigate directly to the withdraw confirmation URL
        page.goto(_speaker_withdraw_url(code))
        page.wait_for_load_state("networkidle")

        # Submit the confirmation form
        confirm_btn = page.locator("button[type='submit'], input[type='submit']").first
        confirm_btn.wait_for(state="visible", timeout=10000)
        confirm_btn.click()
        page.wait_for_load_state("networkidle")

        # Cross-check via API
        api_data = _api_get_submission(code, api_headers)
        assert api_data["state"] == "withdrawn", \
            f"API reports state = {api_data['state']!r} instead of 'withdrawn'"

    finally:
        page.close()
        requests.delete(
            f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
            headers=api_headers,
        )


# ---------------------------------------------------------------------------
# TC-M2a-03: Alt Flow 2 — Withdraw an accepted proposal
# ---------------------------------------------------------------------------

def test_speaker_withdraw_accepted_proposal(speaker_context, api_headers):
    """Organiser accepts proposal via API; speaker then withdraws it via UI."""
    sess = requests.Session()
    sub = make_submission_via_api(sess, BASE_URL, EVENT_SLUG, api_headers,
                                  title="Accept-then-Withdraw TC-M2a-03")
    code = sub["code"]

    # Organiser accepts via API
    _api_set_state(code, "accept", api_headers)
    api_data = _api_get_submission(code, api_headers)
    assert api_data["state"] == "accepted", "Pre-condition: state should be accepted"

    page = speaker_context.new_page()
    try:
        page.goto(_speaker_withdraw_url(code))
        page.wait_for_load_state("networkidle")

        confirm_btn = page.locator("button[type='submit'], input[type='submit']").first
        confirm_btn.wait_for(state="visible", timeout=10000)
        confirm_btn.click()
        page.wait_for_load_state("networkidle")

        api_data = _api_get_submission(code, api_headers)
        assert api_data["state"] == "withdrawn", \
            f"API reports state = {api_data['state']!r} after withdraw"

    finally:
        page.close()
        requests.delete(
            f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
            headers=api_headers,
        )


# ---------------------------------------------------------------------------
# TC-M2a-04: Exc Flow 1 — Save with empty title → validation error
# ---------------------------------------------------------------------------

def test_speaker_edit_empty_title_shows_error(speaker_context, api_headers):
    """Submitting an empty title should show a validation error; DB unchanged."""
    sess = requests.Session()
    sub = make_submission_via_api(sess, BASE_URL, EVENT_SLUG, api_headers,
                                  title="Stable Title TC-M2a-04")
    code = sub["code"]

    page = speaker_context.new_page()
    try:
        # Edit form is at the submission URL directly
        page.goto(_speaker_submission_url(code))
        page.wait_for_load_state("networkidle")

        # Clear title
        title_input = page.locator("input[name='title']").first
        title_input.wait_for(state="visible", timeout=15000)
        title_input.fill("")

        page.locator("button[type='submit'], input[type='submit']").first.click()
        page.wait_for_load_state("networkidle")

        # Validation error should be shown
        content = page.content().lower()
        has_error = (
            "required" in content
            or "this field is required" in content
            or "errorlist" in content
            or "alert-danger" in content
            or "is-invalid" in content
        )
        assert has_error, "Expected a validation error for empty title but none found"

        # DB should still have original title
        api_data = _api_get_submission(code, api_headers)
        assert api_data["title"] == "Stable Title TC-M2a-04", \
            f"DB title was changed despite empty-title error: {api_data['title']!r}"

    finally:
        page.close()
        requests.delete(
            f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
            headers=api_headers,
        )


# ---------------------------------------------------------------------------
# TC-M2a-05: Exc Flow 2 — Withdraw option absent for rejected proposals
# ---------------------------------------------------------------------------

def test_withdraw_option_absent_for_rejected(speaker_context, api_headers):
    """Organiser rejects; speaker's view should NOT show a Withdraw button."""
    sess = requests.Session()
    sub = make_submission_via_api(sess, BASE_URL, EVENT_SLUG, api_headers,
                                  title="Reject No-Withdraw TC-M2a-05")
    code = sub["code"]

    # Organiser rejects via API
    _api_set_state(code, "reject", api_headers)
    api_data = _api_get_submission(code, api_headers)
    assert api_data["state"] == "rejected", "Pre-condition: state should be rejected"

    page = speaker_context.new_page()
    try:
        page.goto(_speaker_submission_url(code))
        page.wait_for_load_state("networkidle")

        # Positive control: verify the speaker's actual submission page loaded (not 404)
        page_text = page.content()
        assert "Reject No-Withdraw TC-M2a-05" in page_text, \
            f"Expected submission page to load for speaker, got title={page.title()!r}"

        # Withdraw button/link must NOT be visible
        withdraw_btn = page.locator(
            "a[href*='withdraw'], a:has-text('Withdraw'), button:has-text('Withdraw')"
        )
        assert withdraw_btn.count() == 0 or not withdraw_btn.first.is_visible(), \
            "Withdraw option should not be visible for a rejected submission"

    finally:
        page.close()
        requests.delete(
            f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
            headers=api_headers,
        )
