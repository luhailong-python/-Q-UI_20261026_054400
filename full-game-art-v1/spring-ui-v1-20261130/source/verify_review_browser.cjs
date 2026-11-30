'use strict';
// Real offline Chrome checks. This records technical evidence, never visual approval.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const {spawnSync} = require('node:child_process');
const {fileURLToPath, pathToFileURL} = require('node:url');
const {chromium} = require('C:/Users/luyua/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');

const version = path.resolve(__dirname, '..');
const art = path.dirname(version);
const project = path.dirname(art);
const archive = path.join(art, 'delivery/yifu_zhen_wanyao_spring_ui_and_portraits_stage_20261130.zip');
const recordFile = path.join(art, 'records/spring-ui-browser-qa-20261130.json');
const screenshotDir = path.join(version, 'previews/browser');
const chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const EXPECTED = {all:131, landscape:65, portrait:66, functional:22, preserved:109};
const read = file => JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
const inside = (root, file) => {
  const rel = path.relative(root, file);
  return rel === '' || (!path.isAbsolute(rel) && rel !== '..' && !rel.startsWith('..' + path.sep));
};
const report = {
  checkedAtUtc:new Date().toISOString(),
  method:'Installed Chrome via Playwright; file:// offline source and freshly extracted ZIP; four-image decode batches',
  expected:EXPECTED, passed:false, runs:[], failures:[], screenshots:[], extraction:null,
  verifier:{file:__filename, sha256:crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex')},
  actualGameplayVerified:false, userVisualAccepted:false, wholeGameFinalClaimed:false,
};
let browser, tempRoot;

async function check(run, name, work) {
  try {
    const detail = await work();
    run.checks.push({name, passed:true, detail});
  } catch (error) {
    const message = error.stack || String(error);
    run.checks.push({name, passed:false, error:message});
    report.failures.push(run.name + ': ' + name + ': ' + error.message);
  }
}

function extractFreshArchive() {
  assert.ok(fs.statSync(archive).isFile(), 'Delivery ZIP is required before browser QA');
  tempRoot = fs.mkdtempSync(path.join(project, '.qa-spring-ui-browser-'));
  const restoreRoot = path.join(tempRoot, 'full-game-art-v1');
  const program = String.raw`
import json, pathlib, stat, sys, zipfile
archive, destination, project = map(pathlib.Path, sys.argv[1:])
destination = destination.resolve()
project = project.resolve()
assert destination.is_relative_to(project)
assert destination.parent.parent == project
assert destination.parent.name.startswith('.qa-spring-ui-browser-')
assert not destination.exists()
with zipfile.ZipFile(archive) as z:
    planned = []
    names = set()
    for info in z.infolist():
        name = info.filename
        assert name and '\\' not in name and ':' not in name and '\x00' not in name, name
        rel = pathlib.PurePosixPath(name)
        assert not rel.is_absolute() and '..' not in rel.parts, name
        assert not stat.S_ISLNK(info.external_attr >> 16), name
        target = destination.joinpath(*rel.parts).resolve()
        assert target.is_relative_to(destination), name
        key = str(target).casefold()
        assert key not in names, name
        names.add(key)
        planned.append((info, target))
    destination.mkdir()
    for info, target in planned:
        if info.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as stream:
                stream.write(z.read(info))
    print(json.dumps({'entryCount':len(planned),'allPathsValidatedBeforeWriting':True,'symlinksRejected':True,'extractionReadCrcChecked':True}))
`;
  const result = spawnSync('python', ['-c', program, archive, restoreRoot, project], {
    encoding:'utf8', windowsHide:true, maxBuffer:16 * 1024 * 1024,
  });
  assert.equal(result.status, 0, result.stderr || result.stdout || 'ZIP extraction failed');
  report.extraction = {
    archive, temporaryDirectory:tempRoot, restoreRoot,
    ...JSON.parse(result.stdout.trim()), cleanedAfterCheck:false,
  };
  return {restoreRoot, extractedVersion:path.join(restoreRoot, path.basename(version))};
}

async function runOffline(name, currentVersion, currentArt) {
  const run = {name, index:path.join(currentVersion, 'index.html'), checks:[], pageErrors:[], consoleErrors:[], failedRequests:[], networkRequests:[]};
  report.runs.push(run);
  const context = await browser.newContext({viewport:{width:1440, height:1040}, deviceScaleFactor:1});
  await context.route(/^https?:\/\//, route => route.abort('blockedbyclient'));
  const page = await context.newPage();
  page.setDefaultTimeout(30000);
  page.on('pageerror', error => run.pageErrors.push(error.message));
  page.on('console', message => { if (message.type() === 'error') run.consoleErrors.push(message.text()); });
  page.on('requestfailed', request => run.failedRequests.push({url:request.url(), error:request.failure()?.errorText}));
  page.on('request', request => { if (/^https?:/.test(request.url())) run.networkRequests.push(request.url()); });
  let cards = [];
  const visibleCount = () => page.locator('article:not([hidden])').count();
  async function expectCount(expected) {
    assert.equal(await visibleCount(), expected);
    assert.equal((await page.locator('#count').innerText()).trim(), expected + ' / ' + EXPECTED.all);
    return {visible:expected, countText:expected + ' / ' + EXPECTED.all};
  }
  async function reset() {
    await page.selectOption('#orientation', '');
    await page.selectOption('#group', '');
    await page.fill('#search', '');
  }
  async function capture(label, width, height, orientation = '', group = '') {
    await reset();
    await page.setViewportSize({width, height});
    await page.selectOption('#orientation', orientation);
    await page.selectOption('#group', group);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.locator('article:not([hidden]) img').first().evaluate(image => image.decode());
    const file = path.join(screenshotDir, name + '-' + label + '.png');
    await page.screenshot({path:file, fullPage:false});
    report.screenshots.push({run:name, file, sha256:crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex'), viewport:{width, height}, orientation, group});
    return {file};
  }
  try {
    assert.ok(fs.statSync(run.index).isFile());
    await page.goto(pathToFileURL(run.index).href, {waitUntil:'load'});
    await page.waitForFunction(() => document.querySelector('#count')?.textContent === '131 / 131');
    await check(run, 'All 131 UI cards and exact orientation/group coverage', async () => {
      cards = await page.locator('article').evaluateAll(elements => elements.map(element => ({
        orientation:element.dataset.orientation, group:element.dataset.group, search:element.dataset.search,
        image:element.querySelector('img').src,
        imageLink:element.querySelector('a').href,
        links:[...element.querySelectorAll('a')].map(link => link.href),
      })));
      assert.equal(cards.length, EXPECTED.all);
      assert.equal(new Set(cards.map(card => card.image)).size, EXPECTED.all);
      for (const [key, count] of Object.entries(EXPECTED)) {
        if (key !== 'all') assert.equal(cards.filter(card => card.orientation === key || card.group === key).length, count, key);
      }
      await expectCount(EXPECTED.all);
      return EXPECTED;
    });
    await check(run, 'Every local page link, layout JSON and per-image reference JSON exists', async () => {
      const allLinks = await page.locator('a[href]').evaluateAll(elements => elements.map(element => element.href));
      let layouts = 0, references = 0;
      for (const href of allLinks) {
        assert.ok(href.startsWith('file:'), 'Unexpected nonlocal link: ' + href);
        const file = fileURLToPath(new URL(href));
        assert.ok(inside(currentArt, file), 'Link leaves restored art tree: ' + file);
        assert.ok(fs.statSync(file).isFile(), 'Missing page link: ' + file);
      }
      for (const card of cards) {
        assert.equal(card.imageLink, card.image);
        const image = fileURLToPath(card.image);
        const layout = image.replace(/\.png$/i, '.layout.json');
        const refs = image.replace(/\.png$/i, '.references.json');
        assert.ok(card.links.includes(pathToFileURL(layout).href), 'Missing layout link: ' + layout);
        assert.ok(read(layout), 'Invalid layout JSON'); layouts++;
        assert.ok(read(refs), 'Invalid per-image reference JSON'); references++;
      }
      const refs = read(path.join(currentVersion, 'picture-references.json'));
      const manifest = read(path.join(currentVersion, 'delivery-manifest.json'));
      assert.equal(refs.images.length, EXPECTED.all);
      assert.equal(manifest.ui.length, EXPECTED.all);
      assert.equal(manifest.userVisualAccepted, false);
      return {pageLinks:allLinks.length, layouts, perImageReferences:references, globalReferenceRows:refs.images.length, visualApprovalUnchanged:true};
    });
    await check(run, 'Chrome decodes all 131 offline PNGs in four-image batches', async () => {
      assert.equal(cards.length, EXPECTED.all);
      const manifest = read(path.join(currentVersion, 'delivery-manifest.json'));
      const expected = new Map(manifest.ui.map(row => [path.relative(version, row.file).replace(/\\/g, '/'), row.size]));
      const decoded = [];
      for (let start = 0; start < cards.length; start += 4) {
        const batch = await page.evaluate(async rows => Promise.all(rows.map(async row => {
          const image = new Image();
          image.src = row.image;
          let timer;
          try {
            await Promise.race([image.decode(), new Promise((_, reject) => { timer = setTimeout(() => reject(new Error('PNG decode timeout')), 30000); })]);
            if (!image.naturalWidth || !image.naturalHeight) throw new Error('Empty decoded image');
            return {url:row.image, width:image.naturalWidth, height:image.naturalHeight, orientation:row.orientation};
          } finally {
            clearTimeout(timer);
            image.removeAttribute('src');
          }
        })), cards.slice(start, start + 4));
        for (const image of batch) {
          const size = expected.get(path.relative(currentVersion, fileURLToPath(image.url)).replace(/\\/g, '/'));
          assert.ok(size, 'No size record for ' + image.url);
          assert.deepEqual([image.width, image.height], size);
          assert.ok(image.orientation === 'landscape' ? image.width > image.height : image.height > image.width);
          decoded.push(image);
        }
      }
      assert.equal(decoded.length, EXPECTED.all);
      console.log(JSON.stringify({run:name, decoded:decoded.length, offline:true}));
      return {decoded:decoded.length, batchSize:4, dimensionsMatchedManifest:true, orientationDimensionsMatched:true};
    });
    await check(run, 'Orientation filters and count labels', async () => {
      await reset();
      for (const orientation of ['landscape', 'portrait']) {
        await page.selectOption('#orientation', orientation);
        await expectCount(EXPECTED[orientation]);
      }
      await reset(); return {landscape:EXPECTED.landscape, portrait:EXPECTED.portrait};
    });
    await check(run, 'Function/original filters and all four group-orientation combinations', async () => {
      const combinations = [];
      for (const group of ['functional', 'preserved']) {
        await reset(); await page.selectOption('#group', group); await expectCount(EXPECTED[group]);
        for (const orientation of ['landscape', 'portrait']) {
          await page.selectOption('#orientation', orientation);
          const count = cards.filter(card => card.group === group && card.orientation === orientation).length;
          await expectCount(count); combinations.push({group, orientation, count});
        }
      }
      await reset(); return {functional:EXPECTED.functional, preserved:EXPECTED.preserved, combinations};
    });
    await check(run, 'Search, no-match state, combined filters and clearing restores all 131', async () => {
      await reset();
      const sample = cards.find(card => card.group === 'functional' && card.orientation === 'portrait');
      assert.ok(sample);
      await page.fill('#search', sample.search.toUpperCase());
      await expectCount(cards.filter(card => card.search.toLowerCase().includes(sample.search.toLowerCase())).length);
      await page.selectOption('#orientation', sample.orientation);
      await page.selectOption('#group', sample.group);
      await expectCount(1);
      await page.fill('#search', '__NO_MATCH_SPRING_UI_QA_20261130__');
      await expectCount(0);
      await reset(); await expectCount(EXPECTED.all);
      return {caseInsensitiveQuery:sample.search, combinedCount:1, noMatchCount:0, clearedCount:EXPECTED.all};
    });
    for (const width of [1440, 390]) {
      await check(run, width + 'px layout and expanded reference text have no horizontal overflow', async () => {
        await reset(); await page.setViewportSize({width, height:width === 390 ? 844 : 1040});
        const inspect = () => page.evaluate(() => ({viewport:innerWidth, document:document.documentElement.scrollWidth, body:document.body.scrollWidth}));
        const closed = await inspect();
        assert.ok(closed.document <= width && closed.body <= width, JSON.stringify(closed));
        await page.locator('details').evaluateAll(elements => elements.forEach(element => { element.open = true; }));
        const expanded = await inspect();
        assert.ok(expanded.document <= width && expanded.body <= width, JSON.stringify(expanded));
        await page.locator('details').evaluateAll(elements => elements.forEach(element => { element.open = false; }));
        return {closed, expanded};
      });
    }
    await check(run, 'Representative screenshots rendered in desktop and mobile Chrome', async () => {
      await capture('desktop-all', 1440, 1040);
      await capture('desktop-functional-landscape', 1440, 1040, 'landscape', 'functional');
      await capture('mobile-portrait', 390, 844, 'portrait');
      await capture('mobile-functional-portrait', 390, 844, 'portrait', 'functional');
      return {screenshots:4};
    });
    await check(run, 'No page JavaScript errors, failed file requests or network dependencies', async () => {
      assert.deepEqual(run.pageErrors, []);
      assert.deepEqual(run.consoleErrors, []);
      assert.deepEqual(run.failedRequests, []);
      assert.deepEqual(run.networkRequests, []);
      return {pageErrors:0, consoleErrors:0, failedRequests:0, networkRequests:0};
    });
  } catch (error) {
    report.failures.push(name + ': fatal: ' + (error.stack || error));
  } finally {
    await context.close();
    run.passed = run.checks.length > 0 && run.checks.every(item => item.passed) && !report.failures.some(error => error.startsWith(name + ':'));
  }
}

async function main() {
  fs.mkdirSync(screenshotDir, {recursive:true});
  fs.mkdirSync(path.dirname(recordFile), {recursive:true});
  assert.ok(fs.statSync(path.join(version, 'index.html')).isFile(), 'Wait for the review HTML before running');
  const extracted = extractFreshArchive();
  report.extraction.archiveSha256 = crypto.createHash('sha256').update(fs.readFileSync(archive)).digest('hex');
  browser = await chromium.launch({executablePath:chrome, headless:true, args:['--disable-gpu']});
  report.browser = {executable:chrome, version:await browser.version()};
  await runOffline('source', version, art);
  await runOffline('extracted-zip', extracted.extractedVersion, extracted.restoreRoot);
  report.passed = report.runs.length === 2 && report.runs.every(run => run.passed) && report.failures.length === 0;
}

main().catch(error => {
  report.failures.push('fatal: ' + (error.stack || error));
}).finally(async () => {
  if (browser) await browser.close();
  if (tempRoot) {
    const resolved = fs.realpathSync(tempRoot);
    assert.equal(path.dirname(resolved).toLowerCase(), fs.realpathSync(project).toLowerCase());
    assert.ok(path.basename(resolved).startsWith('.qa-spring-ui-browser-'));
    fs.rmSync(resolved, {recursive:true, force:false});
    if (report.extraction) report.extraction.cleanedAfterCheck = true;
  }
  report.completedAtUtc = new Date().toISOString();
  report.passed = report.passed && report.failures.length === 0;
  fs.mkdirSync(path.dirname(recordFile), {recursive:true});
  fs.writeFileSync(recordFile, JSON.stringify(report, null, 2) + '\n');
  console.log(JSON.stringify({passed:report.passed, runs:report.runs.map(run => ({name:run.name, passed:run.passed, checks:run.checks.length})), failures:report.failures, report:recordFile}));
  if (!report.passed) process.exitCode = 1;
});
