import { Page, Locator, expect } from '@playwright/test';

export class OrganiserReviewPage {
  readonly page: Page;
  readonly stateDropdown: Locator;
  readonly stateLabel: Locator;
  readonly acceptLink: Locator;
  readonly rejectLink: Locator;
  readonly confirmationDialog: Locator;
  readonly confirmationForm: Locator;
  readonly confirmationSubmitButton: Locator;
  readonly cancelButton: Locator;

  constructor(page: Page) {
    this.page = page;

    this.stateDropdown = page.locator('details.submission-state-dropdown');
    this.stateLabel = this.stateDropdown.locator('summary');
    this.acceptLink = page.locator('a.submission-state-accepted');
    this.rejectLink = page.locator('a.submission-state-rejected');

    this.confirmationDialog = page.locator('#dialog-action-confirm');
    this.confirmationForm = this.confirmationDialog;
    this.confirmationSubmitButton =
      this.confirmationDialog.getByRole('button', { name: 'Do it' });
    this.cancelButton =
      this.confirmationDialog.locator('button.close-dialog');
  }

  async goto(path: string): Promise<void> {
    await this.page.goto(path);
  }

  async expectState(state: string): Promise<void> {
    await expect(this.stateLabel).toContainText(state);
  }

  async openStateDropdown(): Promise<void> {
    await this.stateDropdown.locator('summary').click();
  }

  async openAcceptConfirmation(): Promise<void> {
    await this.openStateDropdown();
    await this.acceptLink.click();
    await expect(this.confirmationDialog).toBeVisible();
  }

  async openRejectConfirmation(): Promise<void> {
    await this.openStateDropdown();
    await this.rejectLink.click();
    await expect(this.confirmationDialog).toBeVisible();
  }

  async confirmStateChange(): Promise<void> {
    await this.confirmationSubmitButton.click();
  }

  async acceptSubmission(): Promise<void> {
    await this.openAcceptConfirmation();
    await this.confirmStateChange();
    await this.expectState('accepted');
  }

  async rejectSubmission(): Promise<void> {
    await this.openRejectConfirmation();
    await this.confirmStateChange();
    await this.expectState('not accepted');
  }

  async cancelStateChange(): Promise<void> {
    await this.cancelButton.click();
    await expect(this.confirmationDialog).toBeHidden();
  }
}
