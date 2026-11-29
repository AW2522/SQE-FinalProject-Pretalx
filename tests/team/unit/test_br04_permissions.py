"""T1.3 White-Box Unit Tests: BR-04 Role & Permission Testing (REQ-07).
Technique: Equivalence Partitioning on User Roles and Permissions.
Tested Predicates:
  - orga_can_change_submissions (src/pretalx/submission/rules.py:38)
  - reviewer_can_change_submission_state (src/pretalx/submission/rules.py:168)
"""
import pytest
from django.contrib.auth.models import AnonymousUser
from django_scopes import scopes_disabled

from pretalx.person.models import User
from pretalx.submission.rules import (
    orga_can_change_submissions,
    reviewer_can_change_submission_state,
)


@pytest.mark.django_db
class TestBR04RolePermissions:
    """Tests authorization decisions across Organiser, Reviewer, Speaker, and Anonymous roles."""

    def test_organiser_can_change_submissions(self, synthetic_event, synthetic_organiser):
        with scopes_disabled():
            assert orga_can_change_submissions(synthetic_organiser, synthetic_event) is True

    def test_administrator_can_change_submissions(self, synthetic_event):
        with scopes_disabled():
            admin = User.objects.create(email="superadmin@sqe.test", is_administrator=True)
            assert orga_can_change_submissions(admin, synthetic_event) is True

    def test_reviewer_cannot_change_submissions_by_default(self, synthetic_event, synthetic_reviewer):
        with scopes_disabled():
            assert orga_can_change_submissions(synthetic_reviewer, synthetic_event) is False

    def test_speaker_cannot_change_submissions(self, synthetic_event, synthetic_speaker):
        with scopes_disabled():
            assert orga_can_change_submissions(synthetic_speaker, synthetic_event) is False

    def test_anonymous_user_denied(self, synthetic_event):
        anon = AnonymousUser()
        assert orga_can_change_submissions(anon, synthetic_event) is False

    def test_reviewer_change_state_with_phase_permission(
        self, synthetic_submission, synthetic_reviewer, synthetic_review_phase
    ):
        with scopes_disabled():
            synthetic_review_phase.can_change_submission_state = True
            synthetic_review_phase.can_review = True
            synthetic_review_phase.save()
            assert reviewer_can_change_submission_state(synthetic_reviewer, synthetic_submission) is True

    def test_reviewer_change_state_denied_when_phase_disallows(
        self, synthetic_submission, synthetic_reviewer, synthetic_review_phase
    ):
        with scopes_disabled():
            synthetic_review_phase.can_change_submission_state = False
            synthetic_review_phase.save()
            assert reviewer_can_change_submission_state(synthetic_reviewer, synthetic_submission) is False
