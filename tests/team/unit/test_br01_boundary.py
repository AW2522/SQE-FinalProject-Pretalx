"""T1.3 White-Box Unit Tests: BR-01 Boundary & Limit Testing (REQ-02, REQ-03).
Techniques: Equivalence Partitioning (EP) and 3-point Boundary Value Analysis (BVA).
Rule: Exactly one invalid input value per negative test case.
"""
import pytest
from django.core.exceptions import ValidationError
from django_scopes import scopes_disabled

from pretalx.submission.models import Submission, SubmissionType


@pytest.mark.django_db
class TestBR01TitleBoundary:
    """Tests the length boundary on Submission.title (1 to 1000 characters)."""

    @pytest.mark.parametrize("title_len,expected_valid,description", [
        (0, False, "BVA just below lower bound (0 chars, empty)"),
        (1, True, "BVA exactly at lower bound (1 char)"),
        (2, True, "BVA just above lower bound (2 chars)"),
        (999, True, "BVA just below upper bound (999 chars)"),
        (1000, True, "BVA exactly at upper bound (1000 chars)"),
        (1001, False, "BVA just above upper bound (1001 chars)"),
    ])
    def test_title_3point_bva(self, synthetic_event, title_len, expected_valid, description):
        with scopes_disabled():
            sub_type = synthetic_event.submission_types.first() or SubmissionType.objects.create(
                event=synthetic_event, name="Talk"
            )
            title = "A" * title_len
            sub = Submission(
                event=synthetic_event,
                submission_type=sub_type,
                title=title,
                slot_count=1,
            )

            if expected_valid:
                sub.clean_fields(exclude=["code", "speakers"])
                assert len(sub.title) == title_len
            else:
                with pytest.raises(ValidationError) as exc_info:
                    sub.clean_fields(exclude=["code", "speakers"])
                assert "title" in exc_info.value.message_dict


@pytest.mark.django_db
class TestBR01SlotCountBoundary:
    """Tests the boundary on Submission.slot_count (MinValueValidator >= 1)."""

    @pytest.mark.parametrize("slots,expected_valid,description", [
        (0, False, "BVA just below minimum limit (0 slots)"),
        (1, True, "BVA exactly at minimum limit (1 slot)"),
        (2, True, "BVA just above minimum limit (2 slots)"),
    ])
    def test_slot_count_3point_bva(self, synthetic_event, slots, expected_valid, description):
        with scopes_disabled():
            sub_type = synthetic_event.submission_types.first() or SubmissionType.objects.create(
                event=synthetic_event, name="Talk"
            )
            sub = Submission(
                event=synthetic_event,
                submission_type=sub_type,
                title="Valid Title",
                slot_count=slots,
            )

            if expected_valid:
                sub.clean_fields(exclude=["code", "speakers"])
                assert sub.slot_count == slots
            else:
                with pytest.raises(ValidationError) as exc_info:
                    sub.clean_fields(exclude=["code", "speakers"])
                assert "slot_count" in exc_info.value.message_dict
