import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './tests/team/security',
  fullyParallel: false,
  workers: 1,
  reporter: [
    ['list'],
    ['html', { outputFolder: 'reports/playwright/security-html', open: 'never' }],
  ],
  outputDir: 'reports/playwright/security-results',
  use: {
    baseURL: process.env.BASE_URL || 'http://localhost:8000',
    headless: true,
    trace: 'retain-on-failure',
  },
  projects: [
    {
      name: 'chromium-security',
      use: { ...devices['Desktop Chrome'] },
    },
  ],
});
