import { test, expect } from '../fixtures/roles';
import { Page } from '@playwright/test';
import { SubmissionPage } from '../pages/SubmissionPage';
import { OrganiserReviewPage } from '../pages/OrganiserReviewPage';

async function createProposal(page: Page): Promise<string> {
  const submission = new SubmissionPage(page);
  const title = `Organiser Usability ${Date.now()}`;

  await submission.goto('/sqe-conf/submit/');
  await submission.fillProposal({
    title,
    abstract: 'A proposal created for the organiser usability test.',
  });

  await submission.continueToProfile();
  await submission.submitNewProposal();

  await expect(
    page.getByRole('link', { name: title, exact: true })
  ).toBeVisible();

  return title;
}

test.describe('Organiser usability workflow', () => {
  test('organiser accepts a proposal and sees confirmation', async ({
    speakerPage,
    organiserPage,
  }) => {
    const title = await createProposal(speakerPage);
    const organiser = new OrganiserReviewPage(organiserPage);

    await organiserPage.goto('/orga/event/sqe-conf/submissions/?page_size=100&page=1');

    await organiserPage.getByRole('link', {
      name: title,
      exact: true,
    }).click();

    await organiser.expectState('submitted');
    await organiser.acceptSubmission();

    await expect(organiser.stateLabel).toContainText('accepted');
  });
});
