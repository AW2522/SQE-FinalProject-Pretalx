
import { Page, Locator, expect } from '@playwright/test';

export class ReviewerPage {
  readonly page: Page;
  readonly scoreNo: Locator;
  readonly scoreMaybe: Locator;
  readonly scoreYes: Locator;
  readonly reviewText: Locator;
  readonly saveButton: Locator;
  readonly saveAndNextButton: Locator;
  readonly skipButton: Locator;
  readonly abstainButton: Locator;

  constructor(page: Page) {
    this.page = page;

    this.scoreNo = page.locator('input[name="score_1"][value="1"]');
    this.scoreMaybe = page.locator('input[name="score_1"][value="2"]');
    this.scoreYes = page.locator('input[name="score_1"][value="3"]');

    this.reviewText = page.locator('textarea[name="text"]');

    this.saveButton = page.locator(
      'button[name="review_submit"][value="save"]'
    );

    this.saveAndNextButton = page.locator(
      'button[name="review_submit"][value="save_and_next"]'
    );

    this.skipButton = page.locator(
      'button[name="review_submit"][value="skip_for_now"]'
    );

    this.abstainButton = page.locator(
      'button[name="review_submit"][value="abstain"]'
    );
  }

  async selectScore(score: 'no' | 'maybe' | 'yes'): Promise<void> {
    const scores = {
      no: this.scoreNo,
      maybe: this.scoreMaybe,
      yes: this.scoreYes,
    };

    await scores[score].check();
  }

  async writeReview(text: string): Promise<void> {
    await this.reviewText.fill(text);
  }

  async saveReview(): Promise<void> {
    await this.saveButton.click();
  }

  async saveAndNext(): Promise<void> {
    await this.saveAndNextButton.click();
  }

  async skipForNow(): Promise<void> {
    await this.skipButton.click();
  }

  async abstain(): Promise<void> {
    await this.abstainButton.click();
  }

  async goto(proposalCode: string): Promise<void> {
    await this.page.goto(`/orga/event/sqe-conf/submissions/${proposalCode}/reviews/`);
  }
}


