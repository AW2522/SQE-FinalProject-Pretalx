
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './tests/team/e2e',

  fullyParallel: false,
  workers: 1,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 1 : 0,

  reporter: [
    ['list'],
    [
      'html',
      {
        outputFolder: 'reports/playwright/html',
        open: 'never',
      },
    ],
  ],

  outputDir: 'reports/playwright/test-results',

  use: {
    baseURL: process.env.BASE_URL || 'http://localhost:8000',
    headless: true,
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },

  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
  ],
});
