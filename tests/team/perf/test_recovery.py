"""T3.5 Failure and Recovery Testing.

State-Changing Operation Under Test:
  Transitioning a submission state from 'submitted' to 'accepted' with side effects.

Test Scenario:
  1. Inject dependency failure: Mock mail sender / database dependency raises an exception
     before write completion.
  2. Verify persisted state after failure: State remains 'submitted', no partial state mutation.
  3. Restore dependency: Remove test double / restore normal execution.
  4. Retry operation: Re-execute the state transition.
  5. Assert final state: Submission is in 'accepted' state with zero duplicate records or corrupt logs.
"""
import pytest
from unittest.mock import patch
from django.db import IntegrityError, transaction
from django_scopes import scopes_disabled

from pretalx.submission.models import Submission
from pretalx.submission.enums import SubmissionStates
from pretalx.submission.domain.submission import set_submission_state


@pytest.mark.django_db(transaction=True)
class TestFailureAndRecovery:
    """Automated failure and recovery test for state-changing operations."""

    def test_state_change_failure_and_recovery_with_no_duplicates(
        self, synthetic_submission, synthetic_organiser
    ):
        with scopes_disabled():
            submission = synthetic_submission
            code = submission.code
            initial_count = Submission.objects.filter(code=code).count()
            assert initial_count == 1
            assert submission.state == SubmissionStates.SUBMITTED

            # -------------------------------------------------------------
            # Step 1: Inject simulated dependency failure (e.g. Mail/Notification raises)
            # -------------------------------------------------------------
            with patch("pretalx.submission.domain.submission.send_state_mail", side_effect=RuntimeError("Dependency Unavailable: Mail Service Down")):
                with pytest.raises(RuntimeError) as exc_info:
                    with transaction.atomic():
                        set_submission_state(
                            submission=submission,
                            target_state=SubmissionStates.ACCEPTED,
                            person=synthetic_organiser,
                            force=True
                        )
                assert "Mail Service Down" in str(exc_info.value)

            # -------------------------------------------------------------
            # Step 2: Verify persisted state after failure
            # -------------------------------------------------------------
            submission.refresh_from_db()
            # Because atomic transaction rolled back, state MUST NOT be corruptly set to ACCEPTED
            assert submission.state == SubmissionStates.SUBMITTED
            assert Submission.objects.filter(code=code).count() == 1

            # -------------------------------------------------------------
            # Step 3 & 4: Restore dependency and Retry operation
            # -------------------------------------------------------------
            with patch("pretalx.submission.domain.submission.send_state_mail", return_value=True):
                set_submission_state(
                    submission=submission,
                    target_state=SubmissionStates.ACCEPTED,
                    person=synthetic_organiser,
                    force=True
                )

            # -------------------------------------------------------------
            # Step 5: Assert final state and verify NO duplicate records
            # -------------------------------------------------------------
            submission.refresh_from_db()
            assert submission.state == SubmissionStates.ACCEPTED
            final_count = Submission.objects.filter(code=code).count()
            assert final_count == 1, f"Expected exactly 1 submission, found {final_count} (duplicate detected!)"
