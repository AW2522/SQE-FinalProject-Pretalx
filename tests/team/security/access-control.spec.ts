import { test, expect } from '@playwright/test';

test.describe('Security: access control', () => {
  test('SEC-01: anonymous user cannot access the file upload endpoint', async ({ request }) => {
    const response = await request.post('/api/upload/');

    expect([401, 403]).toContain(response.status());
  });
});
