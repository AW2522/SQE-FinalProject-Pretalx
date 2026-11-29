
import { Page, Locator } from '@playwright/test';

export class SubmissionPage {
  readonly page: Page;

  // General proposal fields
  readonly titleInput: Locator;
  readonly abstractInput: Locator;
  readonly descriptionInput: Locator;
  readonly notesInput: Locator;

  // Speaker profile fields
  readonly nameInput: Locator;
  readonly biographyInput: Locator;

  // Proposal actions
  readonly saveDraftButton: Locator;
  readonly continueButton: Locator;
  readonly finalSubmitButton: Locator;
  readonly dedraftButton: Locator;
  readonly saveChangesButton: Locator;

  // Existing proposal actions
  readonly withdrawLink: Locator;
  readonly discardLink: Locator;

  constructor(page: Page) {
    this.page = page;

    this.titleInput = page.locator('input#id_title');
    this.abstractInput = page.locator('textarea#id_abstract');
    this.descriptionInput = page.locator('[name="description"]');
    this.notesInput = page.locator('[name="notes"]');

    this.nameInput = page.locator('[name="name"]');
    this.biographyInput = page.locator('[name="biography"]');

    this.saveDraftButton = page.locator(
      'button[name="action"][value="draft"]'
    );

    this.continueButton = page.locator(
      'button[name="action"][value="submit"]'
    );

    this.finalSubmitButton = page.locator(
      'button[name="action"][value="submit"]'
    );

    this.dedraftButton = page.locator(
      'button[name="action"][value="dedraft"]'
    );

    this.saveChangesButton = page.locator(
      'button[name="action"][value="submit"]'
    );

    this.withdrawLink = page.getByRole('link', { name: 'Withdraw' });
    this.discardLink = page.getByRole('link', { name: 'Discard' });
  }

  async goto(path: string): Promise<void> {
    await this.page.goto(path);
  }

  async fillProposal(data: {
    title: string;
    abstract: string;
    description?: string;
    notes?: string;
  }): Promise<void> {
    await this.titleInput.fill(data.title);
    await this.abstractInput.fill(data.abstract);

    if (data.description !== undefined) {
      await this.descriptionInput.fill(data.description);
    }

    if (data.notes !== undefined) {
      await this.notesInput.fill(data.notes);
    }
  }

  async saveDraft(): Promise<void> {
    await this.saveDraftButton.click();
  }

  async continueToProfile(): Promise<void> {
    await this.continueButton.click();
  }

  async fillProfile(data: {
    name?: string;
    biography?: string;
  }): Promise<void> {
    if (data.name !== undefined) {
      await this.nameInput.fill(data.name);
    }

    if (data.biography !== undefined) {
      await this.biographyInput.fill(data.biography);
    }
  }

  async submitNewProposal(): Promise<void> {
    await this.finalSubmitButton.click();
  }

  async submitExistingDraft(): Promise<void> {
    await this.dedraftButton.click();
  }

  async saveChanges(): Promise<void> {
    await this.saveChangesButton.click();
  }
}
