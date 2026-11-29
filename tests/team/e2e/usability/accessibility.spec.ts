import { test, expect } from '../fixtures/roles';
import AxeBuilder from '@axe-core/playwright';
import { Page } from '@playwright/test';
import { writeFileSync } from 'node:fs';
import { SubmissionPage } from '../pages/SubmissionPage';

async function saveAxeReport(page: Page, filename: string) {
  const clonedInputs = await page.locator('.choices__input--cloned').evaluateAll(
    elements => elements.map(element => element.outerHTML)
  );
  console.log('CLONED INPUT HTML:', JSON.stringify(clonedInputs, null, 2));
  const results = await new AxeBuilder({ page }).analyze();

  const report = {
    url: page.url(),
    generatedAt: new Date().toISOString(),
    violationCount: results.violations.length,
    violations: results.violations,
    passes: results.passes.length,
    incomplete: results.incomplete.length,
  };

  writeFileSync(
    `reports/axe/after/${filename}`,
    JSON.stringify(report, null, 2)
  );

  console.log(`${filename}: ${results.violations.length} violations`);
}

test.describe('Axe accessibility scans', () => {
  test('scan speaker proposal form', async ({ speakerPage }) => {
    const submission = new SubmissionPage(speakerPage);

    await submission.goto('/sqe-conf/submit/');
    await saveAxeReport(speakerPage, 'speaker-form.json');
  });

  test('scan organiser proposal review page', async ({
    speakerPage,
    organiserPage,
  }) => {
    const submission = new SubmissionPage(speakerPage);
    const title = `Axe Organiser Test ${Date.now()}`;

    await submission.goto('/sqe-conf/submit/');
    await submission.fillProposal({
      title,
      abstract: 'Proposal created for the organiser accessibility scan.',
    });
    await submission.continueToProfile();
    await submission.submitNewProposal();

    await expect(
      speakerPage.getByRole('link', { name: title, exact: true })
    ).toBeVisible();

    await organiserPage.goto('/orga/event/sqe-conf/submissions/?page_size=100&page=1');
    await organiserPage.getByRole('link', {
      name: title,
      exact: true,
    }).click();

    await saveAxeReport(organiserPage, 'organiser-review.json');
  });
});
