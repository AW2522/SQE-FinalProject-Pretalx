"""Shared fixtures for Member 2 API & integration tests (tests/team/api/)."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import pytest
import requests

REPO_ROOT = Path(__file__).resolve().parents[3]
GENERATED_DIR = REPO_ROOT / "generated"

BASE_URL = os.environ.get("PRETALX_BASE_URL", "http://localhost:8000").rstrip("/")
EVENT_SLUG = os.environ.get("PRETALX_EVENT", "sqe-conf")


def load_generated(schema_name: str) -> dict[str, Any]:
    path = GENERATED_DIR / f"{schema_name}.json"
    return json.loads(path.read_text(encoding="utf-8"))


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture(scope="session")
def event_slug() -> str:
    return EVENT_SLUG


@pytest.fixture(scope="session")
def api_root(base_url: str, event_slug: str) -> str:
    return f"{base_url}/api/events/{event_slug}"


@pytest.fixture(scope="session")
def orga_token() -> str:
    token = os.environ.get("PRETALX_ORGA_TOKEN", "")
    if not token:
        pytest.skip("PRETALX_ORGA_TOKEN not set; run with seeded tokens")
    return token


@pytest.fixture(scope="session")
def reviewer_token() -> str:
    token = os.environ.get("PRETALX_REVIEWER_TOKEN", "")
    if not token:
        pytest.skip("PRETALX_REVIEWER_TOKEN not set; run with seeded tokens")
    return token


@pytest.fixture(scope="session")
def speaker_token() -> str:
    token = os.environ.get("PRETALX_SPEAKER_TOKEN", "")
    if not token:
        pytest.skip("PRETALX_SPEAKER_TOKEN not set; run with seeded tokens")
    return token


@pytest.fixture(scope="session")
def orga_headers(orga_token: str) -> dict[str, str]:
    return {"Authorization": f"Token {orga_token}", "Content-Type": "application/json"}


@pytest.fixture(scope="session")
def reviewer_headers(reviewer_token: str) -> dict[str, str]:
    return {"Authorization": f"Token {reviewer_token}", "Content-Type": "application/json"}


@pytest.fixture(scope="session")
def speaker_headers(speaker_token: str) -> dict[str, str]:
    return {"Authorization": f"Token {speaker_token}", "Content-Type": "application/json"}


@pytest.fixture(scope="session")
def submission_type_id(api_root: str, orga_headers: dict[str, str]) -> int:
    resp = requests.get(f"{api_root}/submission-types/", headers=orga_headers, timeout=10)
    assert resp.status_code == 200, f"Failed to fetch submission types: {resp.text}"
    results = resp.json().get("results", [])
    assert results, "No submission types found in seeded event"
    return int(results[0]["id"])


@pytest.fixture
def make_submission(api_root: str, orga_headers: dict[str, str], submission_type_id: int):
    """Factory fixture to create a fresh submission in 'submitted' state."""
    def _create(title: str = "SQE Test Proposal") -> dict[str, Any]:
        resp = requests.post(
            f"{api_root}/submissions/",
            headers=orga_headers,
            json={
                "title": title,
                "submission_type": submission_type_id,
                "abstract": "Automated SQE test proposal abstract.",
                "content_locale": "en",
            },
            timeout=10,
        )
        assert resp.status_code == 201, f"Create submission failed: {resp.status_code} {resp.text}"
        return resp.json()

    return _create
