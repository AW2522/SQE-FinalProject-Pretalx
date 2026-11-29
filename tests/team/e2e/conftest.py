"""
E2E test fixtures for UC-M2a and UC-M2b.
Uses playwright.sync_api directly (no external page-object framework required).

Environment variables (all have defaults matching Member 3's seed):
  BASE_URL          http://localhost:8000
  ORGA_EMAIL        organiser@sqe.test
  ORGA_PASSWORD     SqeTest-2026!
  REVIEWER_EMAIL    reviewer@sqe.test
  SPEAKER_EMAIL     speaker@sqe.test
  SPEAKER_PASSWORD  SqeTest-2026!
  API_TOKEN         set at runtime by conftest after Django shell provisioning
"""

import os
import sys
import subprocess
import pytest
from playwright.sync_api import sync_playwright, Page, BrowserContext

# Ensure the e2e directory itself is on sys.path so `helpers` is importable
sys.path.insert(0, os.path.dirname(__file__))

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

BASE_URL = os.environ.get("BASE_URL", "http://127.0.0.1:8000")
EVENT_SLUG = os.environ.get("EVENT_SLUG", "sqe-conf")

ORGA_EMAIL = os.environ.get("ORGA_EMAIL", "organiser@sqe.test")
ORGA_PASSWORD = os.environ.get("ORGA_PASSWORD", "SqeTest-2026!")

REVIEWER_EMAIL = os.environ.get("REVIEWER_EMAIL", "reviewer@sqe.test")
REVIEWER_PASSWORD = os.environ.get("REVIEWER_PASSWORD", "SqeTest-2026!")

SPEAKER_EMAIL = os.environ.get("SPEAKER_EMAIL", "speaker@sqe.test")
SPEAKER_PASSWORD = os.environ.get("SPEAKER_PASSWORD", "SqeTest-2026!")

ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "admin@sqe.test")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "SqeTest-2026!")

HEADLESS = os.environ.get("HEADLESS", "1") != "0"

# ---------------------------------------------------------------------------
# Playwright browser session
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance):
    b = playwright_instance.chromium.launch(headless=HEADLESS)
    yield b
    b.close()


# ---------------------------------------------------------------------------
# Per-test browser contexts (each test gets an isolated session)
# ---------------------------------------------------------------------------

@pytest.fixture()
def orga_context(browser) -> BrowserContext:
    ctx = browser.new_context()
    page = ctx.new_page()
    _login(page, "/orga/login/", ORGA_EMAIL, ORGA_PASSWORD)
    page.close()
    yield ctx
    ctx.close()


@pytest.fixture()
def reviewer_context(browser) -> BrowserContext:
    ctx = browser.new_context()
    page = ctx.new_page()
    _login(page, "/orga/login/", REVIEWER_EMAIL, REVIEWER_PASSWORD)
    page.close()
    yield ctx
    ctx.close()


@pytest.fixture()
def speaker_context(browser) -> BrowserContext:
    ctx = browser.new_context()
    page = ctx.new_page()
    _login(page, f"/{EVENT_SLUG}/login/", SPEAKER_EMAIL, SPEAKER_PASSWORD)
    page.close()
    yield ctx
    ctx.close()


@pytest.fixture()
def anon_context(browser) -> BrowserContext:
    ctx = browser.new_context()
    yield ctx
    ctx.close()


# ---------------------------------------------------------------------------
# API helper (organiser token) for setup/teardown
# ---------------------------------------------------------------------------

def _get_api_token() -> str:
    """Read organiser API token — set by run_e2e_now.sh as API_TOKEN or PRETALX_ORGA_TOKEN."""
    token = os.environ.get("API_TOKEN", "") or os.environ.get("PRETALX_ORGA_TOKEN", "")
    if not token:
        raise RuntimeError(
            "API_TOKEN (or PRETALX_ORGA_TOKEN) env var not set. "
            "Run tests via scripts/run_e2e_now.sh which provisions the token automatically."
        )
    return token


@pytest.fixture(scope="session")
def api_token() -> str:
    return _get_api_token()


@pytest.fixture()
def api_headers(api_token) -> dict:
    return {
        "Authorization": f"Token {api_token}",
        "Content-Type": "application/json",
    }


# ---------------------------------------------------------------------------
# Shared submission factory (creates via API so tests are independent)
# ---------------------------------------------------------------------------

def make_submission_via_api(session, base_url: str, event_slug: str, headers: dict,
                             title: str = "E2E Test Proposal") -> dict:
    """POST a minimal submission and return the JSON response."""
    import requests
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


# ---------------------------------------------------------------------------
# Private helpers
# ---------------------------------------------------------------------------

def _login(page: Page, path: str, email: str, password: str) -> None:
    """Navigate to login page and authenticate."""
    page.goto(f"{BASE_URL}{path}")
    page.wait_for_load_state("networkidle")
    # Pretalx uses name="login_email" and name="login_password" (not "email"/"password")
    email_input = page.locator("input[name='login_email'], #id_login_email").first
    email_input.wait_for(state="visible", timeout=15000)
    email_input.fill(email)
    page.locator("input[name='login_password'], #id_login_password").first.fill(password)
    # Button text is "Log in" (with space)
    page.locator("button.btn-success, button:has-text('Log in')").first.click()
    page.wait_for_load_state("networkidle")
