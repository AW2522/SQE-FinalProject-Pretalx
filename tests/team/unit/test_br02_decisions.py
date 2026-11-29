"""T1.3 White-Box Unit Tests: BR-02 Multi-Condition Decisions (REQ-01, REQ-05).
Technique: Decision Table Testing.
Tested Functions:
  - is_cfp_open(user, obj) (src/pretalx/submission/rules.py:51)
  - can_be_reviewed(user, obj) (src/pretalx/submission/rules.py:135)
"""
import datetime as dt
import pytest
from django.utils.timezone import now
from django_scopes import scopes_disabled

from pretalx.submission.enums import SubmissionStates
from pretalx.submission.rules import is_cfp_open, can_be_reviewed


@pytest.mark.django_db
class TestBR02DecisionTableIsCfpOpen:
    """Decision Table 1: is_cfp_open(user, obj)
    Conditions:
      C1: event exists
      C2: event.is_public == True
      C3: event.cfp.is_open == True
    """

    def test_r1_all_conditions_true(self, synthetic_event, synthetic_speaker):
        with scopes_disabled():
            synthetic_event.is_public = True
            synthetic_event.cfp.deadline = now() + dt.timedelta(days=30)
            synthetic_event.cfp.save()
            synthetic_event.save()
            assert is_cfp_open(synthetic_speaker, synthetic_event) is True

    def test_r2_cfp_deadline_past(self, synthetic_event, synthetic_speaker):
        with scopes_disabled():
            synthetic_event.is_public = True
            synthetic_event.cfp.deadline = now() - dt.timedelta(days=1)
            synthetic_event.cfp.save()
            synthetic_event.save()
            assert is_cfp_open(synthetic_speaker, synthetic_event) is False

    def test_r3_event_private(self, synthetic_event, synthetic_speaker):
        with scopes_disabled():
            synthetic_event.is_public = False
            synthetic_event.cfp.deadline = now() + dt.timedelta(days=30)
            synthetic_event.cfp.save()
            synthetic_event.save()
            assert is_cfp_open(synthetic_speaker, synthetic_event) is False

    def test_r4_event_none(self, synthetic_speaker):
        assert is_cfp_open(synthetic_speaker, None) is None or is_cfp_open(synthetic_speaker, None) is False


@pytest.mark.django_db
class TestBR02DecisionTableCanBeReviewed:
    """Decision Table 2: can_be_reviewed(user, obj)
    Conditions:
      C1: obj is not None
      C2: obj.state == "submitted"
      C3: event.active_review_phase.can_review == True
    """

    def test_r1_all_conditions_true(self, synthetic_submission, synthetic_reviewer, synthetic_review_phase):
        with scopes_disabled():
            synthetic_submission.state = SubmissionStates.SUBMITTED
            synthetic_submission.save()
            synthetic_review_phase.can_review = True
            synthetic_review_phase.save()
            assert can_be_reviewed(synthetic_reviewer, synthetic_submission) is True

    def test_r2_phase_cannot_review(self, synthetic_submission, synthetic_reviewer, synthetic_review_phase):
        with scopes_disabled():
            synthetic_submission.state = SubmissionStates.SUBMITTED
            synthetic_submission.save()
            synthetic_review_phase.can_review = False
            synthetic_review_phase.save()
            assert can_be_reviewed(synthetic_reviewer, synthetic_submission) is False

    def test_r3_invalid_submission_state(self, synthetic_submission, synthetic_reviewer, synthetic_review_phase):
        with scopes_disabled():
            synthetic_submission.state = SubmissionStates.ACCEPTED
            synthetic_submission.save()
            synthetic_review_phase.can_review = True
            synthetic_review_phase.save()
            assert can_be_reviewed(synthetic_reviewer, synthetic_submission) is False

    def test_r4_both_false(self, synthetic_submission, synthetic_reviewer, synthetic_review_phase):
        with scopes_disabled():
            synthetic_submission.state = SubmissionStates.REJECTED
            synthetic_submission.save()
            synthetic_review_phase.can_review = False
            synthetic_review_phase.save()
            assert can_be_reviewed(synthetic_reviewer, synthetic_submission) is False

    def test_r5_obj_none(self, synthetic_reviewer):
        assert can_be_reviewed(synthetic_reviewer, None) is False
