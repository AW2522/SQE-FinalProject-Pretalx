import { test, expect } from './fixtures/roles';
import { ReviewerPage } from './pages/ReviewerPage';

test.describe('Reviewer workflow', () => {
  test('reviewer can open an assigned proposal review form', async ({ reviewerPage }) => {
    const reviewer = new ReviewerPage(reviewerPage);

    await reviewer.goto('AZQBYH');
    await reviewerPage.locator('#edit-review').click();

    await expect(reviewerPage.locator('label[for="id_score_1_1"]')).toBeVisible();
    await expect(reviewerPage.locator('label[for="id_score_1_2"]')).toBeVisible();
    await expect(reviewerPage.locator('label[for="id_score_1_3"]')).toBeVisible();
    await expect(reviewer.reviewText).toBeVisible();
    await expect(reviewer.saveButton).toBeVisible();
  });

  test('reviewer can skip a proposal for now', async ({ reviewerPage }) => {
    const reviewer = new ReviewerPage(reviewerPage);

    await reviewer.goto('AZQBYH');
    await expect(reviewer.skipButton).toBeVisible();
    await reviewer.skipForNow();

    await expect(reviewerPage).not.toHaveURL(/AZQBYH\/reviews\/$/);
  });

  test('reviewer can abstain from reviewing a proposal', async ({ reviewerPage }) => {
    const reviewer = new ReviewerPage(reviewerPage);

    await reviewer.goto('AZQBYH');
    await expect(reviewer.abstainButton).toBeVisible();
    await reviewer.abstain();

    await expect(reviewerPage).not.toHaveURL(/AZQBYH\/reviews\/$/);
  });
});

