import { chromium } from '@playwright/test';

const baseURL = process.env.BASE_URL || 'http://127.0.0.1:8000';
const email = process.env.ORGANISER_EMAIL;
const password = process.env.ORGANISER_PASSWORD;
if (!email || !password) throw new Error('Organiser credentials must be provided via environment variables.');
const browser = await chromium.launch({ headless: true });
try {
  const context = await browser.newContext();
  const page = await context.newPage();
  await page.goto(baseURL + '/orga/login/');
  await page.locator('input[name="login_email"]').fill(email);
  await page.locator('input[name="login_password"]').fill(password);
  await page.getByRole('button', { name: 'Log in' }).click();
  await page.locator('input[name="login_email"]').waitFor({ state: 'hidden', timeout: 15000 });
  const cookie = (await context.cookies(baseURL)).find((item) => item.name === 'sessionid');
  if (!cookie?.value) throw new Error('Authenticated session cookie was not issued.');
  process.stdout.write(cookie.value);
  await context.close();
} finally { await browser.close(); }
