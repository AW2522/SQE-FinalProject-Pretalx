"""T1.3 White-Box Unit Tests: BR-03 State Transition & Idempotency Testing (REQ-06, REQ-08).
Technique: State Transition Testing.
Tested Functions:
  - set_submission_state (src/pretalx/submission/domain/submission.py:190)
  - can_be_withdrawn, can_be_confirmed (src/pretalx/submission/rules.py:71-76)
"""
import pytest
from django_scopes import scopes_disabled

from pretalx.submission.enums import SubmissionStates
from pretalx.submission.domain.submission import set_submission_state
from pretalx.submission.rules import can_be_withdrawn, can_be_confirmed


@pytest.mark.django_db
class TestBR03StateTransitions:
    """Tests all allowed and disallowed submission state transitions."""

    @pytest.mark.parametrize("from_state,to_state", [
        (SubmissionStates.SUBMITTED, SubmissionStates.ACCEPTED),
        (SubmissionStates.SUBMITTED, SubmissionStates.REJECTED),
        (SubmissionStates.SUBMITTED, SubmissionStates.CANCELED),
        (SubmissionStates.SUBMITTED, SubmissionStates.WITHDRAWN),
        (SubmissionStates.ACCEPTED, SubmissionStates.CONFIRMED),
        (SubmissionStates.ACCEPTED, SubmissionStates.REJECTED),
        (SubmissionStates.ACCEPTED, SubmissionStates.WITHDRAWN),
        (SubmissionStates.ACCEPTED, SubmissionStates.CANCELED),
        (SubmissionStates.CONFIRMED, SubmissionStates.ACCEPTED),
        (SubmissionStates.CONFIRMED, SubmissionStates.CANCELED),
        (SubmissionStates.REJECTED, SubmissionStates.SUBMITTED),
        (SubmissionStates.WITHDRAWN, SubmissionStates.SUBMITTED),
        (SubmissionStates.CANCELED, SubmissionStates.SUBMITTED),
    ])
    def test_allowed_state_transitions(self, synthetic_submission, synthetic_organiser, from_state, to_state):
        with scopes_disabled():
            synthetic_submission.state = from_state
            synthetic_submission.save()

            set_submission_state(
                submission=synthetic_submission,
                target_state=to_state,
                person=synthetic_organiser,
                force=True
            )
            synthetic_submission.refresh_from_db()
            assert synthetic_submission.state == to_state

    def test_same_state_is_idempotent_noop(self, synthetic_submission, synthetic_organiser):
        """Calling set_submission_state with the current state is a safe no-op."""
        with scopes_disabled():
            synthetic_submission.state = SubmissionStates.ACCEPTED
            synthetic_submission.save()

            set_submission_state(
                submission=synthetic_submission,
                target_state=SubmissionStates.ACCEPTED,
                person=synthetic_organiser
            )
            synthetic_submission.refresh_from_db()
            assert synthetic_submission.state == SubmissionStates.ACCEPTED

    @pytest.mark.parametrize("terminal_state", [
        SubmissionStates.REJECTED,
        SubmissionStates.CANCELED,
        SubmissionStates.WITHDRAWN,
    ])
    def test_clears_is_featured_on_rejection_or_cancellation(self, synthetic_submission, synthetic_organiser, terminal_state):
        """Transitioning to rejected, canceled, or withdrawn must clear is_featured."""
        with scopes_disabled():
            synthetic_submission.state = SubmissionStates.SUBMITTED
            synthetic_submission.is_featured = True
            synthetic_submission.save()

            set_submission_state(
                submission=synthetic_submission,
                target_state=terminal_state,
                person=synthetic_organiser,
                force=True
            )
            synthetic_submission.refresh_from_db()
            assert synthetic_submission.is_featured is False

    @pytest.mark.parametrize("state,expected_withdrawable", [
        (SubmissionStates.SUBMITTED, True),
        (SubmissionStates.ACCEPTED, True),
        (SubmissionStates.REJECTED, False),
        (SubmissionStates.WITHDRAWN, False),
        (SubmissionStates.CANCELED, False),
        (SubmissionStates.CONFIRMED, False),
    ])
    def test_can_be_withdrawn_guard(self, synthetic_submission, synthetic_speaker, state, expected_withdrawable):
        with scopes_disabled():
            synthetic_submission.state = state
            synthetic_submission.save()
            assert can_be_withdrawn(synthetic_speaker, synthetic_submission) is expected_withdrawable

    @pytest.mark.parametrize("state,expected_confirmable", [
        (SubmissionStates.ACCEPTED, True),
        (SubmissionStates.SUBMITTED, False),
        (SubmissionStates.REJECTED, False),
        (SubmissionStates.CONFIRMED, False),
        (SubmissionStates.WITHDRAWN, False),
    ])
    def test_can_be_confirmed_guard(self, synthetic_submission, synthetic_speaker, state, expected_confirmable):
        with scopes_disabled():
            synthetic_submission.state = state
            synthetic_submission.save()
            assert can_be_confirmed(synthetic_speaker, synthetic_submission) is expected_confirmable
