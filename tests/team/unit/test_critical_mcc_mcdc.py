"""T1.3 Critical Module Testing: Multiple Condition Coverage (MCC) & MC/DC Pairs.
System Under Test:
  - is_cfp_open (src/pretalx/submission/rules.py:51) [3 conditions: C1, C2, C3]
  - can_be_reviewed (src/pretalx/submission/rules.py:135) [2 conditions: A, B]

Full theoretical analysis is documented in docs/mcc-mcdc.md.
"""
import datetime as dt
import pytest
from django.utils.timezone import now
from django_scopes import scopes_disabled

from pretalx.submission.enums import SubmissionStates
from pretalx.submission.rules import is_cfp_open, can_be_reviewed


@pytest.mark.django_db
class TestIsCfpOpenMCCandMCDC:
    """Critical Module: is_cfp_open(user, obj)
    Decision Formula: Outcome = C1 and C2 and C3
      C1: event is not None
      C2: event.is_public == True
      C3: event.cfp.is_open == True

    MC/DC Independence Pairs:
      - For C1: (Row 1, Row 5)
      - For C2: (Row 1, Row 3)
      - For C3: (Row 1, Row 2)
    """

    def test_mcc_row_1_mcdc_baseline(self, synthetic_event, synthetic_speaker):
        """Row 1 (T, T, T -> True): Used for MC/DC pairs of C1, C2, and C3."""
        with scopes_disabled():
            synthetic_event.is_public = True
            synthetic_event.cfp.deadline = now() + dt.timedelta(days=10)
            synthetic_event.cfp.save()
            synthetic_event.save()
            assert is_cfp_open(synthetic_speaker, synthetic_event) is True

    def test_mcc_row_2_mcdc_c3_pair(self, synthetic_event, synthetic_speaker):
        """Row 2 (T, T, F -> False): MC/DC Pair with Row 1 for C3 (cfp.is_open)."""
        with scopes_disabled():
            synthetic_event.is_public = True
            synthetic_event.cfp.deadline = now() - dt.timedelta(days=2)
            synthetic_event.cfp.save()
            synthetic_event.save()
            assert is_cfp_open(synthetic_speaker, synthetic_event) is False

    def test_mcc_row_3_mcdc_c2_pair(self, synthetic_event, synthetic_speaker):
        """Row 3 (T, F, T -> False): MC/DC Pair with Row 1 for C2 (is_public)."""
        with scopes_disabled():
            synthetic_event.is_public = False
            synthetic_event.cfp.deadline = now() + dt.timedelta(days=10)
            synthetic_event.cfp.save()
            synthetic_event.save()
            assert is_cfp_open(synthetic_speaker, synthetic_event) is False

    def test_mcc_row_4(self, synthetic_event, synthetic_speaker):
        """Row 4 (T, F, F -> False): Event private and CfP closed."""
        with scopes_disabled():
            synthetic_event.is_public = False
            synthetic_event.cfp.deadline = now() - dt.timedelta(days=2)
            synthetic_event.cfp.save()
            synthetic_event.save()
            assert is_cfp_open(synthetic_speaker, synthetic_event) is False

    def test_mcc_row_5_mcdc_c1_pair(self, synthetic_speaker):
        """Row 5 (F, T, T -> False): MC/DC Pair with Row 1 for C1 (event is None)."""
        res = is_cfp_open(synthetic_speaker, None)
        assert bool(res) is False


@pytest.mark.django_db
class TestCanBeReviewedMCCandMCDC:
    """Critical Module: can_be_reviewed(user, obj)
    Decision Formula: Outcome = A and B
      A: obj.state == 'submitted'
      B: active_review_phase.can_review == True

    MC/DC Independence Pairs:
      - For A: (Row 1, Row 3)
      - For B: (Row 1, Row 2)
    """

    def test_row_1_mcdc_baseline(self, synthetic_submission, synthetic_reviewer, synthetic_review_phase):
        """Row 1 (T, T -> True): Baseline for A and B."""
        with scopes_disabled():
            synthetic_submission.state = SubmissionStates.SUBMITTED
            synthetic_submission.save()
            synthetic_review_phase.can_review = True
            synthetic_review_phase.save()
            assert can_be_reviewed(synthetic_reviewer, synthetic_submission) is True

    def test_row_2_mcdc_b_pair(self, synthetic_submission, synthetic_reviewer, synthetic_review_phase):
        """Row 2 (T, F -> False): MC/DC Pair with Row 1 for B (can_review)."""
        with scopes_disabled():
            synthetic_submission.state = SubmissionStates.SUBMITTED
            synthetic_submission.save()
            synthetic_review_phase.can_review = False
            synthetic_review_phase.save()
            assert can_be_reviewed(synthetic_reviewer, synthetic_submission) is False

    def test_row_3_mcdc_a_pair(self, synthetic_submission, synthetic_reviewer, synthetic_review_phase):
        """Row 3 (F, T -> False): MC/DC Pair with Row 1 for A (state == submitted)."""
        with scopes_disabled():
            synthetic_submission.state = SubmissionStates.ACCEPTED
            synthetic_submission.save()
            synthetic_review_phase.can_review = True
            synthetic_review_phase.save()
            assert can_be_reviewed(synthetic_reviewer, synthetic_submission) is False

    def test_row_4(self, synthetic_submission, synthetic_reviewer, synthetic_review_phase):
        """Row 4 (F, F -> False): Neither condition satisfied."""
        with scopes_disabled():
            synthetic_submission.state = SubmissionStates.REJECTED
            synthetic_submission.save()
            synthetic_review_phase.can_review = False
            synthetic_review_phase.save()
            assert can_be_reviewed(synthetic_reviewer, synthetic_submission) is False
