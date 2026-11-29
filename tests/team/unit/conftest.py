"""Synthetic pytest fixtures for Member 1 White-box Unit Test Suite (T1.3).
Does not import upstream test factories; builds minimal synthetic models directly.
"""
import datetime as dt
import pytest
from django.utils.timezone import now
from django_scopes import scope, scopes_disabled

from pretalx.event.models import Event, Organiser, Team
from pretalx.event.domain.event import initialise_event
from pretalx.person.models import User
from pretalx.submission.models import Submission, SubmissionType, ReviewPhase
from pretalx.submission.enums import SubmissionStates


@pytest.fixture(autouse=True)
def enable_db_access_for_all_tests(db):
    """Enable database access for all unit tests."""
    pass


@pytest.fixture
def synthetic_org(db):
    org, _ = Organiser.objects.get_or_create(slug="sqe-org-unit", defaults={"name": "Unit Test Org"})
    return org


@pytest.fixture
def synthetic_event(db, synthetic_org):
    with scopes_disabled():
        event = Event.objects.filter(slug="sqe-unit-conf").first()
        if not event:
            today = dt.date.today()
            event = Event.objects.create(
                name="SQE Unit Conference",
                slug="sqe-unit-conf",
                organiser=synthetic_org,
                date_from=today + dt.timedelta(days=30),
                date_to=today + dt.timedelta(days=32),
                email="admin@sqe.test",
                is_public=True,
            )
            initialise_event(event)
            event.cfp.deadline = now() + dt.timedelta(days=180)
            event.cfp.save()
        return event


@pytest.fixture
def synthetic_speaker(db):
    user, _ = User.objects.get_or_create(
        email="speaker-unit@sqe.test",
        defaults={"name": "Synthetic Speaker", "is_active": True}
    )
    return user


@pytest.fixture
def synthetic_reviewer(db, synthetic_event):
    with scopes_disabled():
        user, _ = User.objects.get_or_create(
            email="reviewer-unit@sqe.test",
            defaults={"name": "Synthetic Reviewer", "is_active": True}
        )
        team, _ = Team.objects.get_or_create(
            organiser=synthetic_event.organiser,
            name="Unit Reviewers",
            defaults={"all_events": True, "is_reviewer": True, "can_change_submissions": False}
        )
        team.members.add(user)
        return user


@pytest.fixture
def synthetic_organiser(db, synthetic_event):
    with scopes_disabled():
        user, _ = User.objects.get_or_create(
            email="organiser-unit@sqe.test",
            defaults={"name": "Synthetic Organiser", "is_active": True}
        )
        team, _ = Team.objects.get_or_create(
            organiser=synthetic_event.organiser,
            name="Unit Organisers",
            defaults={
                "all_events": True,
                "can_change_submissions": True,
                "can_change_event_settings": True,
                "can_change_teams": True,
            }
        )
        team.members.add(user)
        return user


@pytest.fixture
def synthetic_submission(db, synthetic_event, synthetic_speaker):
    with scopes_disabled():
        sub_type = synthetic_event.submission_types.first()
        if not sub_type:
            sub_type = SubmissionType.objects.create(event=synthetic_event, name="Talk")
        sub = Submission.objects.create(
            event=synthetic_event,
            submission_type=sub_type,
            title="Valid Submission Title",
            state=SubmissionStates.SUBMITTED,
            slot_count=1,
            duration=30,
        )
        sub.speakers.add(synthetic_speaker)
        return sub


@pytest.fixture
def synthetic_review_phase(db, synthetic_event):
    with scopes_disabled():
        phase, _ = ReviewPhase.objects.get_or_create(
            event=synthetic_event,
            name="Standard Review Phase",
            defaults={
                "can_review": True,
                "can_change_submission_state": False,
                "proposal_visibility": "all",
            }
        )
        synthetic_event.active_review_phase = phase
        synthetic_event.save()
        return phase
