#!/usr/bin/env node
'use strict';
// Verifies this extracted package using only package-relative dependencies.
// Optional browser checks require Playwright and an installed Chrome/Chromium.
// No image, manifest, evidence or selection is rewritten by this verifier.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { pathToFileURL } = require('url');
const assert = require('assert/strict');

const args = process.argv.slice(2);
function option(name, fallback) {
  const i = args.indexOf(name);
  return i < 0 ? fallback : args[i + 1];
}
const root = fs.realpathSync(path.resolve(option('--root', path.join(__dirname, '..'))));
const outputFile = path.resolve(option('--output', path.join(root, 'qa', 'verification.json')));
const qaRoot = path.resolve(option('--screenshots', path.join(path.dirname(outputFile), 'screenshots')));
const report = {
  schemaVersion: 1,
  checkedAtUtc: new Date().toISOString(),
  method: 'Package-local SHA256/IHDR/reference/animation/font checks; optional real file:// Chrome decode and interaction checks.',
  sourceRoot: root,
  passed: false,
  technicalChecks: [],
  browserChecks: [],
  newVisualApprovalClaimed: false,
  gameplayVerified: false,
  physicalDevicesVerified: false,
};
const json = f => JSON.parse(fs.readFileSync(f, 'utf8').replace(/^\uFEFF/, ''));
const sha = data => crypto.createHash('sha256').update(data).digest('hex');
const checkedFiles = new Map();
function local(relative) {
  assert.equal(typeof relative, 'string', 'Package path must be a string');
  assert(relative.length > 0 && !relative.includes('\\'), `Not a POSIX relative path: ${relative}`);
  assert(!path.posix.isAbsolute(relative) && !/^[A-Za-z]:/.test(relative), `Absolute package dependency: ${relative}`);
  assert(!relative.split('/').some(s => s === '..' || s === '' || s === '.'), `Unsafe package path: ${relative}`);
  const absolute = path.resolve(root, ...relative.split('/'));
  assert(absolute.startsWith(root + path.sep), `Dependency escapes package: ${relative}`);
  assert(fs.statSync(absolute).isFile(), `Missing package file: ${relative}`);
  const real = fs.realpathSync(absolute);
  assert(real.startsWith(root + path.sep), `Symlink escapes package: ${relative}`);
  return absolute;
}
function hashed(relative, expected) {
  assert.match(expected, /^[a-f0-9]{64}$/, `Invalid SHA256: ${relative}`);
  const f = local(relative);
  const cached = checkedFiles.get(relative);
  const actual = cached || sha(fs.readFileSync(f));
  checkedFiles.set(relative, actual);
  assert.equal(actual, expected, `SHA256 mismatch: ${relative}`);
  return f;
}
function check(name, fn) {
  const details = fn();
  report.technicalChecks.push({ name, passed: true, ...details });
}

async function browserChecks(manifest, clips) {
  const moduleName = option('--playwright', process.env.PLAYWRIGHT_MODULE || 'playwright');
  const { chromium } = require(moduleName);
  const executablePath = option('--chrome', process.env.CHROME_PATH);
  const browser = await chromium.launch({ headless: true, ...(executablePath ? { executablePath } : {}) });
  const errors = [];
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 960 }, deviceScaleFactor: 1 });
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    await page.goto(pathToFileURL(local('index.html')).href, { waitUntil: 'load' });
    await page.waitForSelector('img.gallery-image');
    assert.equal(await page.locator('img.gallery-image').count(), 463, 'Gallery must expose all 463 picture entries');
    const galleryEntries = await page.locator('#grid article[data-asset-id]').evaluateAll(cards => cards.map(card => ({
      id: card.dataset.assetId, category: card.dataset.category,
      file: decodeURI(new URL(card.querySelector('img.gallery-image').getAttribute('src'), document.baseURI).pathname),
    })));
    assert.equal(galleryEntries.length, 463);
    assert.equal(new Set(galleryEntries.map(c => c.id)).size, 463);
    for (const entry of galleryEntries) {
      const selected = manifest.images.find(i => i.id === entry.id);
      assert(selected && selected.category === entry.category && entry.file.endsWith('/' + selected.file), `Gallery selection: ${entry.id}`);
    }
    const imageDecode = await page.evaluate(async files => {
      const rows = [];
      for (const file of files) {
        // Decode the selected files independently: animated gallery elements
        // intentionally change their src and do not represent static inventory.
        const img = new Image();
        img.src = new URL(file, document.baseURI).href;
        await img.decode();
        rows.push({ file, width: img.naturalWidth, height: img.naturalHeight });
        img.removeAttribute('src');
      }
      return rows;
    }, manifest.images.map(i => i.file));
    assert.equal(imageDecode.length, 463, 'Gallery must expose all 463 picture entries');
    const decodedRelative = new Set();
    for (const d of imageDecode) {
      const relative = d.file;
      const expected = manifest.images.find(i => i.file === relative);
      assert(expected, `Gallery image outside selected manifest: ${relative}`);
      assert.equal(d.width, expected.width, `Browser width: ${relative}`);
      assert.equal(d.height, expected.height, `Browser height: ${relative}`);
      decodedRelative.add(relative);
    }
    assert.equal(decodedRelative.size, 463, 'Gallery must show each selected image exactly once');
    report.browserChecks.push({ name: 'all-selected-pngs-browser-decoded', passed: true, decoded: 463 });
    const loadedFontFamilies = await page.evaluate(async fonts => {
      const families = [];
      for (let i = 0; i < fonts.length; i++) {
        const family = 'DeliveryQABundledFont' + i;
        const font = new FontFace(family, `url("${new URL(fonts[i].file, document.baseURI).href}")`);
        await font.load();
        document.fonts.add(font);
        if (font.status !== 'loaded') throw new Error('Bundled font failed to load: ' + fonts[i].file);
        families.push(fonts[i].family);
      }
      return families;
    }, manifest.fonts);
    assert.equal(loadedFontFamilies.length, 2);
    report.browserChecks.push({ name: 'both-bundled-fonts-browser-loaded', passed: true, families: loadedFontFamilies });

    const visibleArticles = () => page.locator('#grid article:visible').count();
    const allCategory = (await page.locator('#category option[value="all"]').count()) ? 'all' : '';
    for (const [value, count] of [['runtime', 242], ['ui', 131], ['library', 90], [allCategory, 463]]) {
      await page.selectOption('#category', value);
      await page.waitForTimeout(70);
      assert.equal(await visibleArticles(), count, `Category ${value || 'all'} count`);
      const countText = await page.locator('#count').innerText();
      assert.match(countText, new RegExp(`${count}\\s*[/／]\\s*463`), 'Filter count indicator');
      report.browserChecks.push({ name: 'category-filter', value: value || 'all', passed: true, visible: count });
    }
    await page.fill('#search', '__qa_no_matching_image_726839__');
    assert.equal(await visibleArticles(), 0, 'No-result search must hide all entries');
    await page.fill('#search', manifest.images[0].id);
    assert((await visibleArticles()) > 0, 'ID search must find selected entry');
    await page.fill('#search', '');
    assert.equal(await visibleArticles(), 463);
    report.browserChecks.push({ name: 'id-and-no-result-search', passed: true });

    const backgroundStates = [];
    for (const value of ['light', 'dark', 'checker']) {
      await page.selectOption('#background', value);
      const state = await page.locator('img.gallery-image').first().evaluate(img => {
        const p = img.parentElement;
        return { body: document.body.className, grid: document.querySelector('#grid').className,
          bg: getComputedStyle(p).background, imageBg: getComputedStyle(img).background,
          rootBg: getComputedStyle(document.documentElement).getPropertyValue('--stage-background') };
      });
      backgroundStates.push({ value, state });
    }
    assert(new Set(backgroundStates.map(s => JSON.stringify(s.state))).size > 1, 'Background control must change presentation');
    report.browserChecks.push({ name: 'background-control', passed: true, states: backgroundStates });

    const actorLocator = page.locator('img[data-clip-id]');
    assert.equal(await actorLocator.count(), 11, 'Exactly eleven animated gallery actors');
    const before = await actorLocator.evaluateAll(imgs => imgs.map(i => ({ clip: i.dataset.clipId, frame: i.dataset.frameIndex, src: i.getAttribute('src') })));
    const movingClips = new Set();
    for (let attempt = 0; attempt < 8 && movingClips.size < 11; attempt++) {
      await page.waitForTimeout(65);
      const after = await actorLocator.evaluateAll(imgs => imgs.map(i => ({ clip: i.dataset.clipId, frame: i.dataset.frameIndex, src: i.getAttribute('src') })));
      after.forEach((a, i) => { if (a.frame !== before[i].frame && a.src !== before[i].src) movingClips.add(a.clip); });
    }
    assert.equal(movingClips.size, 11, 'All eleven clips must actually change frame index and image source');
    await page.click('#animation-toggle');
    await page.waitForTimeout(50);
    const paused = await actorLocator.evaluateAll(imgs => imgs.map(i => i.getAttribute('src')));
    await page.waitForTimeout(350);
    assert.deepEqual(await actorLocator.evaluateAll(imgs => imgs.map(i => i.getAttribute('src'))), paused, 'Pause must hold all eleven actors');
    for (const [i, item] of (await actorLocator.evaluateAll(imgs => imgs.map(i => ({ clip: i.dataset.clipId, frame: Number(i.dataset.frameIndex), src: decodeURI(new URL(i.getAttribute('src'), document.baseURI).pathname) })))).entries()) {
      const clip = clips.find(c => c.id === item.clip);
      assert(clip, `Unknown animated clip ${item.clip}`);
      assert(item.frame >= 0 && item.frame < 4, `Invalid gallery frame ${i}`);
      assert(item.src.endsWith('/' + clip.frames[item.frame].file), `Animated source disagrees with clip ${item.clip}`);
    }
    const transformBefore = await actorLocator.first().evaluate(i => getComputedStyle(i).transform);
    await page.check('#mirror');
    const transformAfter = await actorLocator.first().evaluate(i => getComputedStyle(i).transform);
    assert.notEqual(transformAfter, transformBefore, 'Mirror control must change actor transform');
    await page.uncheck('#mirror');
    report.browserChecks.push({ name: 'eleven-clip-play-pause-frame-reference-and-mirror', passed: true });

    const layoutChecks = [];
    for (const width of [390, 1440]) {
      await page.setViewportSize({ width, height: 960 });
      await page.waitForTimeout(80);
      const overflow = await page.evaluate(() => ({ viewport: innerWidth, document: document.documentElement.scrollWidth,
        body: document.body.scrollWidth, grid: document.querySelector('#grid').getBoundingClientRect().toJSON() }));
      assert(overflow.document <= width + 1 && overflow.body <= width + 1, `Horizontal overflow at ${width}px`);
      const file = `gallery-${width}.png`;
      await page.screenshot({ path: path.join(qaRoot, file), fullPage: false });
      layoutChecks.push({ width, height: 960, overflow, screenshot: file });
    }
    assert.equal(errors.length, 0, `Browser errors: ${errors.join('; ')}`);
    report.browserChecks.push({ name: 'responsive-layout', passed: true, checks: layoutChecks });
    for (const category of ['ui', 'library']) {
      await page.selectOption('#category', category);
      await page.screenshot({ path: path.join(qaRoot, `gallery-${category}-1440.png`), fullPage: false });
    }
    report.browserChecks.push({ name: 'browser-page-and-console-errors', passed: true, errors });
    report.browserRuntime = await browser.version();
    report.renderingDependenciesOutsidePackage = false;
  } finally {
    await browser.close();
  }
}

async function main() {
  fs.mkdirSync(qaRoot, { recursive: true });
  const packageRecordPath = option('--package-record');
  if (packageRecordPath) check('all-archive-payload-sha256-and-bytes', () => {
    const packageRecord = json(path.resolve(packageRecordPath));
    assert.equal(packageRecord.archiveRoot, 'yifu_zhen_wanyao_art');
    assert.equal(packageRecord.entryCount, packageRecord.payload.length);
    const names = new Set();
    let totalBytes = 0;
    for (const row of packageRecord.payload) {
      assert(!names.has(row.file), `Duplicate payload path: ${row.file}`); names.add(row.file);
      const prefix = packageRecord.archiveRoot + '/';
      assert(row.file.startsWith(prefix), `Unexpected archive root: ${row.file}`);
      const f = hashed(row.file.slice(prefix.length), row.sha256);
      assert.equal(fs.statSync(f).size, row.bytes, `Payload byte count: ${row.file}`);
      totalBytes += row.bytes;
    }
    assert.equal(sha(fs.readFileSync(local('manifest.json'))), packageRecord.sourceManifestSha256);
    report.packageZipSha256 = packageRecord.sha256;
    return { entries: names.size, totalUncompressedBytes: totalBytes,
      archiveRecordFile: path.resolve(packageRecordPath), archiveByteValidation: 'The caller must also validate ZIP SHA256/CRC before extraction.' };
  });
  const manifest = json(local('manifest.json'));
  assert.equal(manifest.schemaVersion, 1);
  assert.equal(manifest.images.length, 463);
  const byId = new Map();
  const byFile = new Map();
  const categoryCounts = { runtime: 0, ui: 0, library: 0 };
  check('selected-image-hash-dimensions-and-acceptance', () => {
    for (const image of manifest.images) {
      assert(!byId.has(image.id), `Duplicate image id: ${image.id}`);
      assert(!byFile.has(image.file), `Duplicate image file: ${image.file}`);
      byId.set(image.id, image); byFile.set(image.file, image);
      assert(Object.hasOwn(categoryCounts, image.category), `Unknown category: ${image.category}`);
      categoryCounts[image.category]++;
      const bytes = fs.readFileSync(hashed(image.file, image.sha256));
      assert(bytes.subarray(0, 8).equals(Buffer.from([137,80,78,71,13,10,26,10])), `PNG signature: ${image.file}`);
      assert.equal(bytes.toString('ascii', 12, 16), 'IHDR');
      assert.equal(bytes.readUInt32BE(16), image.width, `IHDR width: ${image.file}`);
      assert.equal(bytes.readUInt32BE(20), image.height, `IHDR height: ${image.file}`);
      const modes = { 0: ['1','L','I;16','I'], 2: ['RGB'], 3: ['P'], 4: ['LA'], 6: ['RGBA'] };
      assert(modes[bytes[25]]?.includes(image.mode), `IHDR mode: ${image.file}`);
      assert.equal(image.userVisualAccepted, true, `Missing recorded adoption: ${image.file}`);
    }
    assert.deepEqual(categoryCounts, { runtime: 242, ui: 131, library: 90 });
    assert.deepEqual({ runtime: manifest.counts.runtime, ui: manifest.counts.ui, library: manifest.counts.library }, categoryCounts);
    assert.equal(manifest.counts.totalImages, 463);
    return { count: 463, categoryCounts, pngValidation: 'SHA256, PNG signature and IHDR; full pixel decoding is checked separately in real Chrome.' };
  });
  check('per-image-reference-records-and-local-evidence', () => {
    let links = 0;
    for (const image of manifest.images) {
      const referencePath = image.referenceSha256 ? hashed(image.referenceFile, image.referenceSha256) : local(image.referenceFile);
      const ref = json(referencePath);
      assert.equal(ref.outputFile, image.file, `Reference output file: ${image.referenceFile}`);
      assert.equal(ref.outputSha256, image.sha256, `Reference output SHA256: ${image.referenceFile}`);
      for (const evidence of ref.localEvidenceFiles || []) {
        hashed(evidence.file, evidence.sha256); links++;
      }
      if (ref.approvalEvidenceFile) json(local(ref.approvalEvidenceFile));
    }
    return { imageReferenceRecords: 463, localEvidenceLinks: links,
      historicalAbsolutePathsTreatedAsRuntimeDependencies: false,
      originalReferenceInputsRetroactivelyClaimed: false };
  });
  const animation = json(local(manifest.animationsFile));
  check('animation-clip-identity-and-selected-frame-references', () => {
    assert.equal(animation.clips.length, 11);
    const clipIds = new Set(), actors = new Set(), frames = new Set();
    for (const clip of animation.clips) {
      assert(!clipIds.has(clip.id)); clipIds.add(clip.id); actors.add(clip.actor);
      assert.equal(clip.frames.length, 4); assert.equal(clip.loop, true);
      let duration = 0;
      for (const frame of clip.frames) {
        const image = byFile.get(frame.file);
        assert(image && image.category === 'runtime', `Frame outside selected runtime: ${frame.file}`);
        assert.equal(image.id, frame.id); assert.equal(image.sha256, frame.sha256);
        assert(frame.durationMs > 0 && Number.isFinite(frame.durationMs));
        duration += frame.durationMs; frames.add(frame.file);
      }
      assert.equal(duration, clip.durationMs);
    }
    assert.equal(actors.size, 11); assert.equal(frames.size, 44);
    assert.equal(manifest.counts.actors, 11); assert.equal(manifest.counts.locomotionFrames, 44);
    return { clips: 11, actors: 11, uniqueFrames: 44, framesAlreadyIncludedInRuntimeCount: true };
  });
  check('bundled-fonts-and-complete-OFL-notices', () => {
    assert.equal(manifest.fonts.length, 2);
    for (const font of manifest.fonts) {
      const bytes = fs.readFileSync(hashed(font.file, font.sha256));
      assert(bytes.subarray(0, 4).equals(Buffer.from([0,1,0,0])) || bytes.toString('ascii',0,4) === 'OTTO', `Invalid font signature: ${font.file}`);
      const license = fs.readFileSync(hashed(font.licenseFile, font.licenseSha256), 'utf8');
      assert(/SIL\s+OPEN\s+FONT\s+LICENSE/i.test(license) && /1\.1/.test(license) && license.length > 3500, `Incomplete OFL: ${font.licenseFile}`);
      const notice = fs.readFileSync(hashed(font.noticeFile, font.noticeSha256), 'utf8');
      assert(notice.trim().length > 0, `Empty font notice: ${font.noticeFile}`);
    }
    return { fontFamilies: 2, licenseFiles: 2, noticeFiles: 2, fontInstallationPerformed: false };
  });
  if (args.includes('--browser')) await browserChecks(manifest, animation.clips);
  report.fullPngDecodeChecked = args.includes('--browser');
  report.browserChecksRequested = args.includes('--browser');
  report.uniqueHashedPackageFiles = checkedFiles.size;
  report.passed = true;
}

main().catch(error => {
  report.error = error.stack || String(error);
  process.exitCode = 1;
}).finally(() => {
  fs.mkdirSync(path.dirname(outputFile), { recursive: true });
  fs.writeFileSync(outputFile, JSON.stringify(report, null, 2) + '\n');
  console.log(JSON.stringify({ passed: report.passed, fullPngDecodeChecked: report.fullPngDecodeChecked,
    technicalChecks: report.technicalChecks.length, browserChecks: report.browserChecks.length,
    report: outputFile, error: report.error }));
});
