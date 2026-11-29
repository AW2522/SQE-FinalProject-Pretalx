import { test, expect } from './fixtures/roles';
import { Page } from '@playwright/test';
import { SubmissionPage } from './pages/SubmissionPage';
import { OrganiserReviewPage } from './pages/OrganiserReviewPage';

async function createSubmittedProposal(page: Page): Promise<string> {
  const submission = new SubmissionPage(page);
  const title = `Organiser Workflow Test ${Date.now()}`;

  await page.goto('/sqe-conf/submit/');

  await submission.fillProposal({
    title,
    abstract:
      'This proposal is created automatically to test organiser submission state management.',
  });

  await submission.continueToProfile();
  await submission.submitNewProposal();

  await expect(
    page.getByRole('link', { name: title, exact: true })
  ).toBeVisible();

  return title;
}

async function openProposal(
  page: Page,
  title: string
): Promise<void> {
  await page.goto('/orga/event/sqe-conf/submissions/');

  const proposalLink = page.getByRole('link', {
    name: title,
    exact: true,
  });

  await expect(proposalLink).toBeVisible();
  await proposalLink.click();
}

test.describe('Organiser submission workflows', () => {
  test('organiser accepts a submitted proposal', async ({
    speakerPage,
    organiserPage,
  }) => {
    const title = await createSubmittedProposal(speakerPage);
    const organiser = new OrganiserReviewPage(organiserPage);

    await openProposal(organiserPage, title);
    await organiser.expectState('submitted');
    await organiser.acceptSubmission();
  });

  test('organiser rejects a submitted proposal', async ({
    speakerPage,
    organiserPage,
  }) => {
    const title = await createSubmittedProposal(speakerPage);
    const organiser = new OrganiserReviewPage(organiserPage);

    await openProposal(organiserPage, title);
    await organiser.expectState('submitted');
    await organiser.rejectSubmission();
  });

  test('organiser cancels a proposed state change', async ({
    speakerPage,
    organiserPage,
  }) => {
    const title = await createSubmittedProposal(speakerPage);
    const organiser = new OrganiserReviewPage(organiserPage);

    await openProposal(organiserPage, title);
    await organiser.expectState('submitted');

    await organiser.openAcceptConfirmation();
    await organiser.cancelStateChange();

    await organiser.expectState('submitted');
  });

  test('organiser confirms an accepted proposal', async ({ speakerPage, organiserPage }) => {
    const title = await createSubmittedProposal(speakerPage);
    const organiser = new OrganiserReviewPage(organiserPage);

    await openProposal(organiserPage, title);
    await organiser.acceptSubmission();

    await organiser.openStateDropdown();
    await organiserPage.locator('a.submission-state-confirmed').click();
    await expect(organiser.confirmationDialog).toBeVisible();
    await organiser.confirmStateChange();

    await organiser.expectState('confirmed');
  });

  test('organiser receives 404 for a nonexistent proposal', async ({ organiserPage }) => {
    const response = await organiserPage.goto(
      '/orga/event/sqe-conf/submissions/INVALID-CODE-999/'
    );

    expect(response?.status()).toBe(404);
  });
});
