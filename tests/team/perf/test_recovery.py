"""T3.5 Failure and Recovery Testing.

State-Changing Operation Under Test:
  Transitioning a submission state from 'submitted' to 'accepted' with side effects.

Test Scenarios:
  1. Mail Dependency Failure: Mock notification service raises an exception during acceptance;
     verifies atomic rollback, recovers dependency, retries, and asserts no duplicate records.
  2. Database Write Failure: Injected database write outage (OperationalError) during save;
     verifies persisted state remains submitted, restores save, retries, and asserts final state.
"""
import pytest
from unittest.mock import patch
from django.db import IntegrityError, OperationalError, transaction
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
            # Step 1: Inject simulated dependency failure (Mail Service Down)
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

    def test_state_change_recovers_after_database_write_failure(
        self, monkeypatch, synthetic_submission, synthetic_organiser
    ):
        """Injected database write outage recovery test."""
        with scopes_disabled():
            submission = synthetic_submission
            submission_id = submission.pk
            original_save = submission.save

            def fail_state_write(*args, **kwargs):
                raise OperationalError("injected database write outage")

            monkeypatch.setattr(submission, "save", fail_state_write)

            with pytest.raises(OperationalError, match="injected database write outage"):
                set_submission_state(
                    submission=submission,
                    target_state=SubmissionStates.ACCEPTED,
                    person=synthetic_organiser,
                    force=True
                )

            persisted = Submission.objects.get(pk=submission_id)
            assert persisted.state == SubmissionStates.SUBMITTED
            assert Submission.objects.filter(pk=submission_id).count() == 1

            monkeypatch.setattr(submission, "save", original_save)
            submission.refresh_from_db()
            set_submission_state(
                submission=submission,
                target_state=SubmissionStates.ACCEPTED,
                person=synthetic_organiser,
                force=True
            )
            submission.refresh_from_db()

            assert submission.state == SubmissionStates.ACCEPTED
            assert Submission.objects.filter(pk=submission_id).count() == 1
