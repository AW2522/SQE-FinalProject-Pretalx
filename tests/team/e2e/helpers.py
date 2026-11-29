"""Shared helpers and constants for E2E tests (importable module)."""
import fcntl
import json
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

ROOT = os.environ.get(
    "ROOT",
    "/mnt/c/Users/USER/.gemini/antigravity/scratch/SQE-FinalProject-Pretalx",
)

_SPEAKER_FIXTURE_PATH = "/tmp/e2e_speaker_fixtures.json"


def make_submission_via_api(session, base_url: str, event_slug: str, headers: dict,
                             title: str = "E2E Test Proposal") -> dict:
    """POST a minimal submission via the organiser API (pure REST, no Django shell).

    The ``speakers`` field is a read-only SerializerMethodField on the pretalx
    API, so the returned payload will show speakers=[] even though the organiser
    can still access the submission via /orga/...

    For UC-M2b tests (organiser view) this is fine.
    For UC-M2a tests (speaker view) use ``pop_speaker_submission()`` instead.
    """
    resp = session.post(
        f"{base_url}/api/events/{event_slug}/submissions/",
        headers=headers,
        json={
            "title": title,
            "abstract": "E2E test abstract for automated testing.",
            "content_locale": "en",
            "submission_type": 1,
        },
    )
    assert resp.status_code == 201, f"Failed to create submission: {resp.text}"
    return resp.json()


def pop_speaker_submission() -> dict:
    """Return the next pre-seeded speaker-linked submission.

    Submissions are created by ``scripts/preseed_e2e.py`` (via Django shell)
    *before* the server starts, so there is no SQLite-lock contention.

    Returns a dict with at least ``{"code": str, "title": str}``.
    Raises RuntimeError if the fixture file is exhausted or missing.
    """
    if not os.path.exists(_SPEAKER_FIXTURE_PATH):
        raise RuntimeError(
            f"Pre-seed fixture not found at {_SPEAKER_FIXTURE_PATH}. "
            "Make sure run_final.sh ran scripts/preseed_e2e.py before the server."
        )
    with open(_SPEAKER_FIXTURE_PATH, "r+") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        entries = json.load(fh)
        if not entries:
            raise RuntimeError("Speaker fixture pool is empty — add more in preseed_e2e.py.")
        entry = entries.pop(0)
        fh.seek(0)
        json.dump(entries, fh)
        fh.truncate()
    return entry
