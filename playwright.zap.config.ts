import { defineConfig, devices } from '@playwright/test';

const proxyServer = process.env.ZAP_PROXY_SERVER || 'http://127.0.0.1:8080';

export default defineConfig({
  testDir: './tests/team/e2e',
  testMatch: ['**/speaker-workflow.spec.ts', '**/organiser-workflow.spec.ts'],
  fullyParallel: false,
  workers: 1,
  forbidOnly: true,
  retries: 0,
  reporter: [
    ['list'],
    ['html', { outputFolder: 'reports/playwright/zap-html', open: 'never' }],
  ],
  outputDir: 'reports/playwright/zap-results',
  use: {
    baseURL: process.env.BASE_URL || 'http://127.0.0.1:8000',
    headless: true,
    proxy: { server: proxyServer },
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
  projects: [{ name: 'chromium-zap', use: { ...devices['Desktop Chrome'] } }],
});
