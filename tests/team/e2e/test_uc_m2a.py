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

from conftest import (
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
    """PUT pending_state to transition via API (organiser only)."""
    r = requests.patch(
        f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
        headers=headers,
        json={"pending_state": state},
    )
    assert r.status_code in (200, 204), f"State transition failed: {r.text}"


def _speaker_submission_url(code: str) -> str:
    return f"{BASE_URL}/{EVENT_SLUG}/me/submissions/{code}/"


def _speaker_submission_list_url() -> str:
    return f"{BASE_URL}/{EVENT_SLUG}/me/submissions/"


# ---------------------------------------------------------------------------
# TC-M2a-01: Main Flow — Speaker edits title and abstract
# ---------------------------------------------------------------------------

def test_speaker_edit_title_and_abstract(speaker_context, api_headers):
    """Speaker navigates to their submission, edits title + abstract, saves."""
    # Setup: create a submission via API
    sess = requests.Session()
    sub = make_submission_via_api(sess, BASE_URL, EVENT_SLUG, api_headers,
                                  title="Original Title TC-M2a-01")
    code = sub["code"]

    page = speaker_context.new_page()
    try:
        # Navigate to speaker submissions list
        page.goto(_speaker_submission_list_url())
        page.wait_for_load_state("networkidle")

        # Find and click the submission link
        page.get_by_text("Original Title TC-M2a-01").first.click()
        page.wait_for_load_state("networkidle")

        # Click edit / "Change your submission" link
        edit_btn = page.locator("a:has-text('Edit'), a:has-text('Change'), button:has-text('Edit')").first
        edit_btn.click()
        page.wait_for_load_state("networkidle")

        # Update title field
        title_input = page.locator("input[name='title']")
        title_input.fill("Updated Title TC-M2a-01")

        # Update abstract field (may be a textarea)
        abstract_input = page.locator("textarea[name='abstract'], input[name='abstract']")
        abstract_input.fill("Updated abstract for TC-M2a-01 automated test.")

        # Submit the form
        page.get_by_role("button", name="Save").click()
        page.wait_for_load_state("networkidle")

        # Verify success: no error messages
        error_msgs = page.locator(".alert-danger, .errorlist, [class*='error']").all_text_contents()
        assert not any("title" in m.lower() for m in error_msgs), \
            f"Unexpected error after save: {error_msgs}"

        # Reload and verify persisted values
        page.reload()
        page.wait_for_load_state("networkidle")
        content = page.content()
        assert "Updated Title TC-M2a-01" in content, \
            "Updated title not found on page after reload"

        # Cross-check via API
        api_data = _api_get_submission(code, api_headers)
        assert api_data["title"] == "Updated Title TC-M2a-01", \
            f"API still returns old title: {api_data['title']}"

    finally:
        page.close()
        # Cleanup: delete submission via API (best-effort)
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
        page.goto(_speaker_submission_list_url())
        page.wait_for_load_state("networkidle")

        page.get_by_text("Withdraw Test TC-M2a-02").first.click()
        page.wait_for_load_state("networkidle")

        # Find and click the Withdraw button/link
        withdraw_btn = page.locator(
            "a:has-text('Withdraw'), button:has-text('Withdraw')"
        ).first
        withdraw_btn.click()
        page.wait_for_load_state("networkidle")

        # Confirm withdrawal if a confirmation dialog/page appears
        confirm = page.locator(
            "button:has-text('Confirm'), button:has-text('Yes'), input[type='submit']"
        ).first
        if confirm.is_visible():
            confirm.click()
            page.wait_for_load_state("networkidle")

        # Verify state shown on page
        content = page.content().lower()
        assert "withdrawn" in content, \
            f"'withdrawn' not found in page after withdrawal: {page.url}"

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
    _api_set_state(code, "accepted", api_headers)
    api_data = _api_get_submission(code, api_headers)
    assert api_data["state"] == "accepted", "Pre-condition: state should be accepted"

    page = speaker_context.new_page()
    try:
        page.goto(_speaker_submission_list_url())
        page.wait_for_load_state("networkidle")

        page.get_by_text("Accept-then-Withdraw TC-M2a-03").first.click()
        page.wait_for_load_state("networkidle")

        withdraw_btn = page.locator(
            "a:has-text('Withdraw'), button:has-text('Withdraw')"
        ).first
        withdraw_btn.click()
        page.wait_for_load_state("networkidle")

        confirm = page.locator(
            "button:has-text('Confirm'), button:has-text('Yes'), input[type='submit']"
        ).first
        if confirm.is_visible():
            confirm.click()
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
        page.goto(_speaker_submission_list_url())
        page.wait_for_load_state("networkidle")

        page.get_by_text("Stable Title TC-M2a-04").first.click()
        page.wait_for_load_state("networkidle")

        edit_btn = page.locator(
            "a:has-text('Edit'), a:has-text('Change'), button:has-text('Edit')"
        ).first
        edit_btn.click()
        page.wait_for_load_state("networkidle")

        # Clear title
        title_input = page.locator("input[name='title']")
        title_input.fill("")

        page.get_by_role("button", name="Save").click()
        page.wait_for_load_state("networkidle")

        # Validation error should be shown (browser HTML5 or Django form error)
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
    _api_set_state(code, "rejected", api_headers)
    api_data = _api_get_submission(code, api_headers)
    assert api_data["state"] == "rejected", "Pre-condition: state should be rejected"

    page = speaker_context.new_page()
    try:
        page.goto(_speaker_submission_list_url())
        page.wait_for_load_state("networkidle")

        page.get_by_text("Reject No-Withdraw TC-M2a-05").first.click()
        page.wait_for_load_state("networkidle")

        # Withdraw button/link must NOT be visible
        withdraw_btn = page.locator(
            "a:has-text('Withdraw'), button:has-text('Withdraw')"
        )
        assert withdraw_btn.count() == 0 or not withdraw_btn.first.is_visible(), \
            "Withdraw option should not be visible for a rejected submission"

    finally:
        page.close()
        requests.delete(
            f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/",
            headers=api_headers,
        )
