"""
Pre-seed speaker-linked E2E test submissions BEFORE the server starts.
Run via: manage.py shell --unsafe-disable-scopes < scripts/preseed_e2e.py

Writes /tmp/e2e_speaker_fixtures.json  (array of {code, title})
for UC-M2a tests that need the speaker to be linked.
"""

import json

from pretalx.event.models import Event
from pretalx.submission.models import Submission, SubmissionType
from pretalx.person.models import User, SpeakerProfile

EVENT_SLUG = "sqe-conf"
SPEAKER_EMAIL = "speaker@sqe.test"
FIXTURE_PATH = "/tmp/e2e_speaker_fixtures.json"
NUM_FIXTURES = 6  # 5 M2a tests + 1 spare

event = Event.objects.get(slug=EVENT_SLUG)
speaker = User.objects.get(email=SPEAKER_EMAIL)
sub_type = SubmissionType.objects.filter(event=event).first()
prof, _ = SpeakerProfile.objects.get_or_create(user=speaker, event=event)

results = []
for i in range(1, NUM_FIXTURES + 1):
    s = Submission(
        event=event,
        title=f"PRE_M2A_{i:02d}",
        abstract="Pre-seeded E2E fixture for UC-M2a speaker tests.",
        content_locale="en",
        submission_type=sub_type,
    )
    s.save()
    s.speakers.add(prof)
    results.append({"code": s.code, "title": s.title})
    print(f"  seeded {s.code}")

with open(FIXTURE_PATH, "w") as fh:
    json.dump(results, fh)

print(f"PRESEED_OK: {len(results)} submissions → {FIXTURE_PATH}")
