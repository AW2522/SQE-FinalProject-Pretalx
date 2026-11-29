import { test, expect } from '../e2e/fixtures/roles';

test.describe('Security: role-based access control', () => {
  test('SEC-02: speaker cannot access organiser submission management', async ({
    speakerPage,
  }) => {
    const response = await speakerPage.goto(
      '/orga/event/sqe-conf/submissions/'
    );

    expect(response?.status()).toBe(404);
  });

  test('SEC-03: authorised organiser can access submission management', async ({
    organiserPage,
  }) => {
    const response = await organiserPage.goto(
      '/orga/event/sqe-conf/submissions/'
    );

    expect(response?.status()).toBe(200);
    await expect(organiserPage).toHaveURL(
      /\/orga\/event\/sqe-conf\/submissions/
    );
  });

  test('SEC-04: authorised reviewer can access an assigned proposal review', async ({
    reviewerPage,
  }) => {
    const response = await reviewerPage.goto(
      '/orga/event/sqe-conf/submissions/AZQBYH/reviews/'
    );

    expect(response?.status()).toBe(200);
    await expect(reviewerPage.locator('#edit-review')).toBeVisible();
  });
  test('SEC-05: reviewer cannot access an unassigned proposal', async ({
    reviewerPage,
  }) => {
    const response = await reviewerPage.goto(
      '/orga/event/sqe-conf/submissions/UNASGN/reviews/'
    );

    expect([403, 404]).toContain(response?.status());
  });
});
