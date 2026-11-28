/* Actual Chrome verification of the generated file:// candidate comparison. */
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('C:/Users/luyua/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root = path.resolve(__dirname, '..', 'candidates', 'reference-refresh-all-20261128');

(async () => {
  const checks = [];
  const errors = [];
  const requireCheck = (value, name) => {
    if (!value) throw new Error(name);
    checks.push(name);
  };
  const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  let report;
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 1100 }, deviceScaleFactor: 1 });
    page.on('pageerror', error => errors.push(String(error)));
    await page.goto(pathToFileURL(path.join(root, 'index.html')).href);
    await page.waitForFunction(() => Boolean(window.DAO_REFRESH_REVIEW));
    const state = await page.evaluate(() => window.DAO_REFRESH_REVIEW.getState());
    requireCheck(state.total === 26 && state.visible === 26, 'All26 source groups are visible with explicit pending slots');
    requireCheck(await page.locator('.group').count() === 26, 'DOM has exactly26 comparison cards');
    const images = await page.evaluate(async () => {
      const checks = [];
      for (const image of document.querySelectorAll('.compare img')) {
        image.loading = 'eager';
        await image.decode();
        checks.push({ src: image.getAttribute('src'), width: image.naturalWidth, height: image.naturalHeight });
      }
      return checks;
    });
    requireCheck(images.length === 26 + state.generated && images.every(i => i.width > 0 && i.height > 0), 'Every old source and every available candidate image actually decodes from file://');
    for (const [category, count] of [['characters', 8], ['combat', 7], ['ui-environment', 11]]) {
      await page.selectOption('#category', category);
      requireCheck(await page.locator('.group:visible').count() === count, `Category ${category} filters to ${count} groups`);
    }
    await page.selectOption('#category', 'all');
    await page.selectOption('#status', 'generated');
    requireCheck(await page.locator('.group:visible').count() === state.generated, 'Generated filter matches actual PNG count');
    await page.selectOption('#status', 'pending');
    requireCheck(await page.locator('.group:visible').count() === 26 - state.generated, 'Pending filter matches remaining source groups');
    await page.selectOption('#status', 'evidence-pending');
    requireCheck(await page.locator('.group:visible').count() === state.generated - state.recorded, 'Request-only evidence remains pending rather than claiming completed image inputs');
    await page.selectOption('#status', 'all');
    await page.fill('#search', 'no-such-group-9843');
    requireCheck(await page.locator('.group:visible').count() === 0 && await page.locator('#empty').isVisible(), 'Empty search is explicit');
    await page.fill('#search', '');
    await page.locator('.group').first().locator('summary').click();
    requireCheck(await page.locator('.group').first().locator('.references li').count() >= 1, 'Per-output absolute reference paths and purposes are exposed in details');
    await page.getByRole('button', { name: '深色', exact: true }).click();
    requireCheck((await page.evaluate(() => window.DAO_REFRESH_REVIEW.getState())).background === 'dark', 'Dark alpha review background works');
    await page.getByRole('button', { name: '浅色', exact: true }).click();
    requireCheck((await page.evaluate(() => window.DAO_REFRESH_REVIEW.getState())).background === 'light', 'Light alpha review background works');
    await page.locator('.group').first().locator('summary').click();
    await page.screenshot({ path: path.join(root, 'qa-desktop.png'), fullPage: false });
    requireCheck((await page.locator('#dagger-adoption').textContent()).includes('独立采用'), 'Approved dagger is explicitly separate from pending26 candidates');
    const pendingLabels = await page.locator('.group .badge').allTextContents();
    requireCheck(pendingLabels.every(v => v.includes('待目验') || v === '待生成'), 'No new candidate is presented as formally adopted');
    await page.setViewportSize({ width: 390, height: 844 });
    await page.screenshot({ path: path.join(root, 'qa-mobile.png'), fullPage: false });
    requireCheck(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), '390px mobile view has no horizontal overflow');
    requireCheck(errors.length === 0, 'No browser page exceptions');
    report = { passed: true, checkedAtUtc: new Date().toISOString(), method: 'Actual headless installed Google Chrome via Playwright, file:// with no local JSON fetch.', snapshot: state, all26Generated: state.generated === 26, all26ActualInputRecordsComplete: state.recorded === 26, checks, decodedImageCount: images.length, pageErrors: errors, limits: 'Current generated snapshot only; does not accept candidate art or prove gameplay/device behavior.' };
  } catch (error) {
    report = { passed: false, checkedAtUtc: new Date().toISOString(), checks, pageErrors: errors, failure: String(error) };
    process.exitCode = 1;
  } finally {
    await browser.close();
    fs.writeFileSync(path.join(root, 'browser-validation.json'), JSON.stringify(report, null, 2) + '\n');
    console.log(JSON.stringify(report));
  }
})();
