"""Shared helpers and constants for E2E tests (importable module)."""
import os
import requests

BASE_URL = os.environ.get("BASE_URL", "http://127.0.0.1:8000")
EVENT_SLUG = os.environ.get("EVENT_SLUG", "sqe-conf")

ORGA_EMAIL = os.environ.get("ORGA_EMAIL", "organiser@sqe.test")
ORGA_PASSWORD = os.environ.get("ORGA_PASSWORD", "SqeTest-2026!")
REVIEWER_EMAIL = os.environ.get("REVIEWER_EMAIL", "reviewer@sqe.test")
REVIEWER_PASSWORD = os.environ.get("REVIEWER_PASSWORD", "SqeTest-2026!")
SPEAKER_EMAIL = os.environ.get("SPEAKER_EMAIL", "speaker@sqe.test")
SPEAKER_PASSWORD = os.environ.get("SPEAKER_PASSWORD", "SqeTest-2026!")


def make_submission_via_api(session, base_url: str, event_slug: str, headers: dict,
                             title: str = "E2E Test Proposal") -> dict:
    """POST a minimal submission linked to the speaker account and return JSON."""
    resp = session.post(
        f"{base_url}/api/events/{event_slug}/submissions/",
        headers=headers,
        json={
            "title": title,
            "abstract": "E2E test abstract for automated testing.",
            "content_locale": "en",
            "submission_type": 1,
            "speakers": [{"email": SPEAKER_EMAIL, "name": "Test Speaker"}],
        },
    )
    assert resp.status_code == 201, f"Failed to create submission: {resp.text}"
    return resp.json()
