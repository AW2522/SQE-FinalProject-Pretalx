import { test, expect } from '../fixtures/roles';
import { SubmissionPage } from '../pages/SubmissionPage';

test.describe('Speaker usability workflow', () => {
  test('explains missing required title and allows correction', async ({
    speakerPage,
  }) => {
    const submission = new SubmissionPage(speakerPage);

    await submission.goto('/sqe-conf/submit/');

    await submission.titleInput.fill('');
    await submission.continueButton.click();

    await expect(submission.titleInput).toHaveJSProperty(
      'validity.valid',
      false
    );

    const validationMessage = await submission.titleInput.evaluate(
      (element: HTMLInputElement) => element.validationMessage
    );

    expect(validationMessage).toMatch(/required|fill out/i);

    const title = `Usability Test ${Date.now()}`;

    await submission.fillProposal({
      title,
      abstract: 'A proposal created to test the speaker usability workflow.',
    });

    await submission.continueToProfile();

    await expect(submission.nameInput).toHaveValue('Speaker Account');

    await submission.submitNewProposal();

    await expect(
      speakerPage.getByRole('link', { name: title, exact: true })
    ).toBeVisible();
  });
});
