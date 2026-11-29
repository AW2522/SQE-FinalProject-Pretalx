import { test as base, expect, Page } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

type RoleFixtures = {
  speakerPage: Page;
  organiserPage: Page;
  reviewerPage: Page;
  adminPage: Page;
};

async function loginAs(
  page: Page,
  loginPath: string,
  email: string | undefined,
  password: string | undefined,
  role: string
): Promise<void> {
  if (!email || !password) {
    throw new Error(
      `Missing credentials for ${role}. Set the required environment variables.`
    );
  }

  const loginPage = new LoginPage(page);

  await loginPage.goto(loginPath);
  await loginPage.login(email, password);
  await loginPage.expectLoggedIn();
}

export const test = base.extend<RoleFixtures>({
  speakerPage: async ({ browser }, use) => {
    const context = await browser.newContext();
    const page = await context.newPage();

    try {
      await loginAs(
        page,
        '/sqe-conf/login/',
        process.env.SPEAKER_EMAIL,
        process.env.SPEAKER_PASSWORD,
        'speaker'
      );
      await use(page);
    } finally {
      await context.close();
    }
  },

  organiserPage: async ({ browser }, use) => {
    const context = await browser.newContext();
    const page = await context.newPage();

    try {
      await loginAs(
        page,
        '/orga/login/',
        process.env.ORGANISER_EMAIL,
        process.env.ORGANISER_PASSWORD,
        'organiser'
      );
      await use(page);
    } finally {
      await context.close();
    }
  },

  reviewerPage: async ({ browser }, use) => {
    const context = await browser.newContext();
    const page = await context.newPage();

    try {
      await loginAs(
        page,
        '/orga/login/',
        process.env.REVIEWER_EMAIL,
        process.env.REVIEWER_PASSWORD,
        'reviewer'
      );
      await use(page);
    } finally {
      await context.close();
    }
  },

  adminPage: async ({ browser }, use) => {
    const context = await browser.newContext();
    const page = await context.newPage();

    try {
      await loginAs(
        page,
        '/orga/login/',
        process.env.ADMIN_EMAIL,
        process.env.ADMIN_PASSWORD,
        'admin'
      );
      await use(page);
    } finally {
      await context.close();
    }
  },
});

export { expect };
