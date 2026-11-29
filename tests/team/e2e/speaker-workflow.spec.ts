
import { test, expect } from './fixtures/roles';
import { SubmissionPage } from './pages/SubmissionPage';

test.describe('Speaker proposal workflows', () => {
  test('speaker creates and submits a proposal', async ({ speakerPage }) => {
    const submission = new SubmissionPage(speakerPage);
    const proposalTitle = `Automated Testing with Playwright ${Date.now()}`;

    await speakerPage.goto('/sqe-conf/submit/');
    await expect(submission.titleInput).toBeVisible();

    await submission.fillProposal({
      title: proposalTitle,
      abstract:
        'This session introduces browser automation using Playwright and demonstrates reliable end-to-end testing.',
    });

    await submission.continueToProfile();

    await expect(submission.nameInput).toHaveValue('Speaker Account');

    await submission.submitNewProposal();

    await expect(speakerPage.getByText('Your proposals')).toBeVisible();
    await expect(
      speakerPage.getByRole('link', {
        name: proposalTitle,
        exact: true,
      })
    ).toBeVisible();
  });

  test('speaker saves a proposal as a draft', async ({ speakerPage }) => {
    const submission = new SubmissionPage(speakerPage);
    const draftTitle = `Playwright Draft Workflow Test ${Date.now()}`;

    await speakerPage.goto('/sqe-conf/submit/');
    await expect(submission.titleInput).toBeVisible();

    await submission.fillProposal({
      title: draftTitle,
      abstract:
        'This proposal tests the draft-saving functionality of the Pretalx application.',
    });

    await submission.saveDraft();

    await expect(speakerPage.getByText('Your drafts')).toBeVisible();
    await expect(
      speakerPage.getByRole('link', {
        name: draftTitle,
        exact: true,
      })
    ).toBeVisible();
  });

  test('speaker can reopen a saved draft', async ({ speakerPage }) => {
    const submission = new SubmissionPage(speakerPage);
    const title = `Reopened Draft Test ${Date.now()}`;
    const abstract = 'This draft is reopened to verify that saved proposal information is preserved.';

    await speakerPage.goto('/sqe-conf/submit/');
    await submission.fillProposal({ title, abstract });
    await submission.saveDraft();

    const draftLink = speakerPage.getByRole('link', { name: title, exact: true });
    await expect(draftLink).toBeVisible();
    await draftLink.click();

    await expect(submission.titleInput).toHaveValue(title);
    await expect(submission.abstractInput).toHaveValue(abstract);
  });

  test('speaker cannot save a proposal without a title', async ({ speakerPage }) => {
    const submission = new SubmissionPage(speakerPage);

    await speakerPage.goto('/sqe-conf/submit/');
    await expect(submission.titleInput).toBeVisible();

    await submission.abstractInput.fill('Proposal without a required title.');
    await submission.saveDraft();

    await expect(submission.titleInput).toHaveJSProperty('validity.valid', false);
    await expect(submission.titleInput).toBeVisible();
  });
});
