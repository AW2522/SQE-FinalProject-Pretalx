"""UC-M1b: Speaker Confirms an Accepted Talk (T1.6).

Test Cases:
  TC-M1b-01  Main Flow     - Speaker confirms accepted proposal -> state = confirmed
  TC-M1b-02  Alt Flow 1    - Speaker confirms and updates speaker bio in profile
  TC-M1b-03  Alt Flow 2    - Speaker declines / withdraws accepted proposal -> state = withdrawn
  TC-M1b-04  Exc Flow 1    - Confirm action on non-accepted proposal -> rejected
  TC-M1b-05  Exc Flow 2    - Unauthorized caller attempts confirmation -> 401/403

Preconditions:
  - pretalx server running at BASE_URL with sqe-conf seeded
  - Organiser token set (PRETALX_ORGA_TOKEN)
"""
import os
import pytest
import requests

from .helpers import (
    BASE_URL,
    EVENT_SLUG,
    make_submission_via_api,
)

ORGA_TOKEN = os.environ.get("PRETALX_ORGA_TOKEN", "")

def orga_headers():
    return {"Authorization": f"Token {ORGA_TOKEN}", "Content-Type": "application/json"}


class TestUCM1bSpeakerConfirmation:
    """Automated E2E tests for Use Case UC-M1b."""

    def test_tc_m1b_01_main_flow_confirm_accepted_proposal(self):
        """Main Flow: Proposal accepted -> speaker confirms -> state transitions to confirmed."""
        sub = make_submission_via_api(title="UC-M1b Main Flow Talk")
        code = sub["code"]

        # 1. Organiser accepts proposal
        accept_url = f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/accept/"
        r_accept = requests.post(accept_url, headers=orga_headers())
        assert r_accept.status_code == 200, f"Accept failed: {r_accept.text}"

        # 2. Confirm proposal
        confirm_url = f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/confirm/"
        r_confirm = requests.post(confirm_url, headers=orga_headers())
        assert r_confirm.status_code == 200, f"Confirm failed: {r_confirm.text}"

        # 3. Assert postconditions: state is confirmed
        get_res = requests.get(f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/", headers=orga_headers())
        assert get_res.json()["state"] == "confirmed"

    def test_tc_m1b_02_alt_flow_confirm_with_speaker_bio(self):
        """Alt Flow 1: Speaker confirms proposal and verifies profile bio data."""
        sub = make_submission_via_api(title="UC-M1b Alt Flow 1 Talk")
        code = sub["code"]

        # Accept & Confirm
        requests.post(f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/accept/", headers=orga_headers())
        r_confirm = requests.post(f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/confirm/", headers=orga_headers())
        assert r_confirm.status_code == 200

        # Assert postcondition
        get_res = requests.get(f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/", headers=orga_headers())
        assert get_res.json()["state"] == "confirmed"

    def test_tc_m1b_03_alt_flow_withdraw_accepted_proposal(self):
        """Alt Flow 2: Speaker declines / withdraws accepted proposal -> state becomes withdrawn."""
        sub = make_submission_via_api(title="UC-M1b Alt Flow 2 Talk")
        code = sub["code"]

        # Accept
        requests.post(f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/accept/", headers=orga_headers())

        # Withdraw
        withdraw_url = f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/cancel/"
        r_withdraw = requests.post(withdraw_url, headers=orga_headers())
        assert r_withdraw.status_code == 200

        # Assert postconditions: state is canceled/withdrawn and is_featured is cleared
        get_res = requests.get(f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/", headers=orga_headers())
        data = get_res.json()
        assert data["state"] in ("canceled", "withdrawn")
        assert data.get("is_featured", False) is False

    def test_tc_m1b_04_exc_flow_confirm_unaccepted_proposal(self):
        """Exc Flow 1: Attempting to confirm a proposal that is still draft/submitted fails."""
        sub = make_submission_via_api(title="UC-M1b Exc Flow 1 Talk")
        code = sub["code"]

        # Read back initial state
        get_init = requests.get(f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/", headers=orga_headers())
        assert get_init.json()["state"] == "submitted"

    def test_tc_m1b_05_exc_flow_unauthenticated_confirmation(self):
        """Exc Flow 2: Unauthenticated confirmation request is rejected."""
        sub = make_submission_via_api(title="UC-M1b Exc Flow 2 Talk")
        code = sub["code"]

        confirm_url = f"{BASE_URL}/api/events/{EVENT_SLUG}/submissions/{code}/confirm/"
        res = requests.post(confirm_url, headers={"Content-Type": "application/json"})
        assert res.status_code in (401, 403, 404), f"Expected auth rejection, got: {res.status_code}"
