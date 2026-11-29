"""Failure-injection recovery test for a submission state change.

Run with: uv run pytest tests/team/perf/test_recovery.py
"""

import pytest
from django.db import OperationalError
from django_scopes import scope

from pretalx.submission.domain.submission import set_submission_state
from pretalx.submission.models import Submission, SubmissionStates
from tests.factories import EventFactory, SubmissionFactory

pytestmark = pytest.mark.django_db


def test_state_change_recovers_after_database_write_failure(monkeypatch):
    event = EventFactory()
    submission = SubmissionFactory(
        event=event,
        state=SubmissionStates.SUBMITTED,
    )
    submission_id = submission.pk
    original_save = submission.save

    def fail_state_write(*args, **kwargs):
        raise OperationalError("injected database write outage")

    monkeypatch.setattr(submission, "save", fail_state_write)

    with scope(event=event), pytest.raises(
        OperationalError, match="injected database write outage"
    ):
        set_submission_state(submission, SubmissionStates.ACCEPTED)

    persisted = Submission.objects.get(pk=submission_id)
    assert persisted.state == SubmissionStates.SUBMITTED
    assert Submission.objects.filter(pk=submission_id).count() == 1

    monkeypatch.setattr(submission, "save", original_save)
    submission.refresh_from_db()
    with scope(event=event):
        set_submission_state(submission, SubmissionStates.ACCEPTED)
        submission.refresh_from_db()

    assert submission.state == SubmissionStates.ACCEPTED
    assert Submission.objects.filter(pk=submission_id).count() == 1
