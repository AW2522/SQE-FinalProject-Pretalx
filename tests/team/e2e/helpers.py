"""Shared helpers and constants for E2E tests (importable module)."""
import os
import subprocess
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


def _shell_env():
    env = os.environ.copy()
    env.setdefault("PRETALX_DATA_DIR", f"{ROOT}/.data")
    env.setdefault("PRETALX_CONFIG_FILE", f"{ROOT}/scripts/pretalx.sqe.cfg")
    return env


def _run_django_shell(script: str, timeout: int = 30) -> str:
    """Execute a Python snippet in the Django shell and return stdout."""
    result = subprocess.run(
        [
            "uv", "run", "--no-sync", f"--project={ROOT}",
            "python", f"{ROOT}/src/manage.py",
            "shell", "--unsafe-disable-scopes",
        ],
        input=script,
        capture_output=True,
        text=True,
        timeout=timeout,
        env=_shell_env(),
    )
    return result.stdout + result.stderr


def make_submission_via_api(session, base_url: str, event_slug: str, headers: dict,
                             title: str = "E2E Test Proposal") -> dict:
    """POST a minimal submission via the organiser API, then link the speaker
    via the Django shell (the ``speakers`` API field is read-only on write)."""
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
    data = resp.json()
    code = data["code"]

    # Link speaker — the API ignores the ``speakers`` field on create because
    # it is a SerializerMethodField (read-only).  We use the Django ORM instead.
    script = (
        f"from pretalx.submission.models import Submission;\n"
        f"from pretalx.person.models import User, SpeakerProfile;\n"
        f"s = Submission.objects.get(code='{code}');\n"
        f"u = User.objects.get(email='speaker@sqe.test');\n"
        f"prof, _ = SpeakerProfile.objects.get_or_create(user=u, event=s.event);\n"
        f"s.speakers.add(prof);\n"
        f"print('linked', s.code)\n"
    )
    out = _run_django_shell(script)
    if f"linked {code}" not in out:
        # Non-fatal: test may still find the submission through the API even
        # without the speaker link (organiser can always read it).
        print(f"WARNING: speaker link for {code} may have failed: {out!r}")

    return data
