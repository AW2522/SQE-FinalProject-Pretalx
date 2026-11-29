import { test, expect } from '../fixtures/roles';
import { SubmissionPage } from '../pages/SubmissionPage';

test.describe('Speaker keyboard accessibility', () => {
  test('keyboard reaches required fields and submits in the correct order', async ({
    speakerPage,
  }) => {
    const submission = new SubmissionPage(speakerPage);
    const title = `Keyboard Test ${Date.now()}`;

    await submission.goto('/sqe-conf/submit/');

    await submission.titleInput.fill(title);
    await submission.abstractInput.fill(
      'A proposal submitted using keyboard navigation.'
    );

    await submission.titleInput.focus();
    await expect(submission.titleInput).toBeFocused();

    // Follow the real Tab sequence until the abstract field receives focus.
    let abstractReached = false;

    for (let i = 0; i < 20; i++) {
      await speakerPage.keyboard.press('Tab');

      if (await submission.abstractInput.evaluate(
        element => element === document.activeElement
      )) {
        abstractReached = true;
        break;
      }
    }

    expect(abstractReached).toBe(true);
    await expect(submission.abstractInput).toBeFocused();

    // Continue through the remaining controls to the Continue button.
    let continueReached = false;

    for (let i = 0; i < 20; i++) {
      await speakerPage.keyboard.press('Tab');

      if (await submission.continueButton.evaluate(
        element => element === document.activeElement
      )) {
        continueReached = true;
        break;
      }
    }

    expect(continueReached).toBe(true);
    await expect(submission.continueButton).toBeFocused();

    // Submit using the keyboard.
    await speakerPage.keyboard.press('Enter');

    await expect(submission.nameInput).toBeVisible();
  });
});
