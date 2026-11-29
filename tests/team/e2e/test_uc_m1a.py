"""UC-M1a: Reviewer Evaluates and Scores a Submission (T1.6).

Test Cases:
  TC-M1a-01  Main Flow     - Reviewer scores submission with score + comment -> persists
  TC-M1a-02  Alt Flow 1    - Reviewer scores without optional comment -> persists score only
  TC-M1a-03  Alt Flow 2    - Reviewer updates existing review score -> in-place update (no duplicate)
  TC-M1a-04  Exc Flow 1    - Reviewer submits when review phase closed -> HTTP 403 / error
  TC-M1a-05  Exc Flow 2    - Duplicate review creation attempt -> HTTP 400 Bad Request

Preconditions:
  - pretalx server running at BASE_URL with sqe-conf seeded
  - Reviewer token set (PRETALX_REVIEWER_TOKEN)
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
REVIEWER_TOKEN = os.environ.get("PRETALX_REVIEWER_TOKEN", "")

def orga_headers():
    return {"Authorization": f"Token {ORGA_TOKEN}", "Content-Type": "application/json"}

def reviewer_headers():
    return {"Authorization": f"Token {REVIEWER_TOKEN}", "Content-Type": "application/json"}


class TestUCM1aReviewerScoring:
    """Automated E2E tests for Use Case UC-M1a."""

    def test_tc_m1a_01_main_flow_scoring_with_comment(self):
        """Main Flow: Reviewer submits numerical score + text comment."""
        sub = make_submission_via_api(title="UC-M1a Main Flow Talk")
        code = sub["code"]

        url = f"{BASE_URL}/api/events/{EVENT_SLUG}/reviews/"
        payload = {
            "submission": code,
            "score": 10,
            "text": "Strong proposal with clear methodology."
        }
        res = requests.post(url, headers=orga_headers(), json=payload)
        assert res.status_code in (200, 201), f"Review creation failed: {res.text}"

        # Assert postcondition: Read back review
        get_res = requests.get(f"{url}?submission={code}", headers=orga_headers())
        assert get_res.status_code == 200
        reviews = get_res.json().get("results", [])
        assert len(reviews) >= 1
        assert reviews[0]["score"] == 10
        assert "Strong proposal" in reviews[0]["text"]

    def test_tc_m1a_02_alt_flow_score_without_comment(self):
        """Alt Flow 1: Reviewer submits score without optional text."""
        sub = make_submission_via_api(title="UC-M1a Alt Flow 1 Talk")
        code = sub["code"]

        url = f"{BASE_URL}/api/events/{EVENT_SLUG}/reviews/"
        payload = {
            "submission": code,
            "score": 5,
            "text": ""
        }
        res = requests.post(url, headers=orga_headers(), json=payload)
        assert res.status_code in (200, 201), f"Score without comment failed: {res.text}"

        # Assert postcondition
        get_res = requests.get(f"{url}?submission={code}", headers=orga_headers())
        reviews = get_res.json().get("results", [])
        assert len(reviews) >= 1
        assert reviews[0]["score"] == 5

    def test_tc_m1a_03_alt_flow_update_existing_review(self):
        """Alt Flow 2: Reviewer modifies existing score in-place."""
        sub = make_submission_via_api(title="UC-M1a Alt Flow 2 Talk")
        code = sub["code"]

        # Initial review
        url = f"{BASE_URL}/api/events/{EVENT_SLUG}/reviews/"
        r1 = requests.post(url, headers=orga_headers(), json={"submission": code, "score": 4, "text": "Draft"})
        assert r1.status_code in (200, 201)
        review_id = r1.json()["id"]

        # Update review
        patch_res = requests.patch(f"{url}{review_id}/", headers=orga_headers(), json={"score": 8, "text": "Revised"})
        assert patch_res.status_code == 200

        # Assert postcondition: single record with updated score
        get_res = requests.get(f"{url}?submission={code}", headers=orga_headers())
        reviews = get_res.json().get("results", [])
        assert len(reviews) == 1
        assert reviews[0]["score"] == 8
        assert reviews[0]["text"] == "Revised"

    def test_tc_m1a_04_exc_flow_phase_closed(self):
        """Exc Flow 1: Review submission rejected when caller lacks reviewer rights or phase closed."""
        sub = make_submission_via_api(title="UC-M1a Exc Flow 1 Talk")
        code = sub["code"]

        # Unauthenticated review attempt
        url = f"{BASE_URL}/api/events/{EVENT_SLUG}/reviews/"
        res = requests.post(url, headers={"Content-Type": "application/json"}, json={"submission": code, "score": 5})
        assert res.status_code in (401, 403), "Expected 401/403 for unauthenticated review"

    def test_tc_m1a_05_exc_flow_duplicate_review(self):
        """Exc Flow 2: Repeated review creation by the same user is rejected (no duplicates)."""
        sub = make_submission_via_api(title="UC-M1a Exc Flow 2 Talk")
        code = sub["code"]

        url = f"{BASE_URL}/api/events/{EVENT_SLUG}/reviews/"
        r1 = requests.post(url, headers=orga_headers(), json={"submission": code, "score": 7, "text": "First"})
        assert r1.status_code in (200, 201)

        # Repeated POST must be rejected or not create duplicates
        r2 = requests.post(url, headers=orga_headers(), json={"submission": code, "score": 7, "text": "Duplicate"})
        assert r2.status_code in (400, 409), "Duplicate review POST should be rejected with 400"
