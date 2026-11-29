
import { Page, Locator, expect } from '@playwright/test';

export class LoginPage {
  readonly page: Page;
  readonly emailInput: Locator;
  readonly passwordInput: Locator;
  readonly loginButton: Locator;

  constructor(page: Page) {
    this.page = page;
    this.emailInput = page.locator('input[name="login_email"]');
    this.passwordInput = page.locator('input[name="login_password"]');
    this.loginButton = page.getByRole('button', { name: 'Log in' });
  }

  async goto(path: string): Promise<void> {
    await this.page.goto(path);
  }

  async login(email: string, password: string): Promise<void> {
    await this.emailInput.fill(email);
    await this.passwordInput.fill(password);
    await this.loginButton.click();
  }

  async expectLoggedIn(): Promise<void> {
    await expect(this.emailInput).toBeHidden();
  }
}
