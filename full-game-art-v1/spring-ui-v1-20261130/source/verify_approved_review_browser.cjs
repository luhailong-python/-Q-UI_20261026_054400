'use strict';
// Separate acceptance-time QA. The historical review-time verifier and records remain unchanged.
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
const recordFile = path.join(art, 'records/spring-ui-approved-browser-qa-20261130.json');
const screenshotDir = path.join(version, 'previews/browser-approved');
const restoreScript = path.join(__dirname, 'restore_approved_delivery.ps1');
const chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const read = p => JSON.parse(fs.readFileSync(p, 'utf8').replace(/^\uFEFF/, ''));
const sha = p => crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const inside = (root, p) => { const rel = path.relative(root,p); return rel === '' || (!path.isAbsolute(rel) && rel !== '..' && !rel.startsWith('..' + path.sep)); };
const stage = read(path.join(art,'records/spring-ui-and-portraits-package-20261130.json'));
const overlay = read(path.join(art,'records/spring-ui-approved-metadata-package-20261130.json'));
const payload = new Map(stage.payload.map(row => [row.file,row]));
for(const row of overlay.payload) payload.set(row.file,row);
const report = {
  checkedAtUtc:new Date().toISOString(), passed:false, failures:[], runs:[], screenshots:[], adoptionChecks:[],
  method:'Installed Chrome via Playwright; file:// source and a new project-local directory restored using the shipped PowerShell two-layer restoration script.',
  restoreEngine:'powershell.exe (Windows PowerShell; .NET SHA256 restores without PowerShell module dependencies)',
  priorAttempts:[{"engine": "powershell.exe (Windows PowerShell)", "failedBeforeBrowserChecks": true, "error": "Get-FileHash cmdlet unavailable in inherited legacy PowerShell environment.", "temporaryDirectoryCleaned": true, "frozenRestoreScriptChanged": false}, {"checkedAtUtc": "2026-11-30T13:08:33.567Z", "completedAtUtc": "2026-11-30T13:08:56.942Z", "engine": "pwsh.exe (PowerShell 7)", "overlaySha256": "8b545f414acdd2940b42d6387fdce58f8ed87bf24580a50a9712b1597ea880cc", "passed": false, "failures": ["source-fullbodies: All local href/src targets and package SHA values are valid: Not in package payload: candidates/classic-main-cast-30-v1-20261130/preview.css", "restored-stage-plus-overlay-fullbodies: All local href/src targets and package SHA values are valid: ENOENT: no such file or directory, stat 'E:\\work\\image\\道家Q版UI_20261026_054400\\.qa-spring-ui-approved-pzJ2jV\\full-game-art-v1\\candidates\\classic-main-cast-30-v1-20261130\\preview.css'", "restored-stage-plus-overlay-fullbodies: Desktop 1440px and mobile 390px layouts have no horizontal overflow: {\"viewport\":390,\"document\":796,\"body\":788}", "restored-stage-plus-overlay-fullbodies: No JavaScript, console, failed-file or network errors: Expected values to be strictly deep-equal:\n+ actual - expected\n\n+ [\n+   'Failed to load resource: net::ERR_FILE_NOT_FOUND'\n+ ]\n- []\n"], "restorationCompleted": true, "temporaryDirectoryCleaned": true, "rootFix": "Repacked overlay with unchanged preview.css and module-independent .NET restore hashing. No picture pixels changed."}, {"checkedAtUtc": "2026-11-30T13:14:00.408Z", "completedAtUtc": "2026-11-30T13:14:19.951Z", "engine": "powershell.exe (Windows PowerShell; .NET SHA256 restores without PowerShell module dependencies)", "overlaySha256": "dc40e0092a957acc7416979a76a0a180392160bd58e09d8793dffc4283d1ae78", "passed": false, "failures": ["source-fullbodies: All local href/src targets and package SHA values are valid: Not in package payload: candidates/classic-main-cast-30-v1-20261130/README.md", "restored-stage-plus-overlay-fullbodies: All local href/src targets and package SHA values are valid: ENOENT: no such file or directory, stat 'E:\\work\\image\\道家Q版UI_20261026_054400\\.qa-spring-ui-approved-CLLffm\\full-game-art-v1\\candidates\\classic-main-cast-30-v1-20261130\\README.md'"], "restorationCompleted": true, "temporaryDirectoryCleaned": true, "rootFix": "Added unchanged main-cast README after complete scan of all 463 static href/src targets. No picture pixels changed."}],
  scope:'Accepted pictures and offline galleries. This does not verify gameplay, Unity playback or software release.',
  expected:{ui:131,landscape:65,portrait:66,functional:22,preserved:109,fullbodies:30,portraits:30,cards:30},
  actualGameplayVerified:false, wholeGameSoftwareReleaseAccepted:false,
  verifier:{file:__filename,sha256:sha(__filename)},
  historicalReviewEvidence:{file:path.join(art,'records/spring-ui-browser-qa-20261130.json'),sha256:sha(path.join(art,'records/spring-ui-browser-qa-20261130.json')),unchanged:true},
  archives:[stage,overlay].map(r=>({file:r.file,sha256:r.sha256,bytes:r.bytes,entryCount:r.entryCount})),
};
let browser, tempRoot;
function packageFile(currentArt, original) { const rel=path.relative(art,original); assert.ok(inside(art,original)); return path.join(currentArt,rel); }
function verifyPackagedFile(file,currentArt) {
  assert.ok(inside(currentArt,file), 'File outside restored art tree: '+file);
  assert.ok(fs.statSync(file).isFile(), 'Missing local file: '+file);
  const rel=path.relative(currentArt,file).replace(/\\/g,'/');
  assert.ok(payload.has(rel),'Not in package payload: '+rel);
  assert.equal(sha(file),payload.get(rel).sha256,'Package SHA mismatch: '+rel);
  return rel;
}
async function check(run,name,work) {
  try { run.checks.push({name,passed:true,detail:await work()}); }
  catch(error) { run.checks.push({name,passed:false,error:error.stack||String(error)}); report.failures.push(run.name+': '+name+': '+error.message); }
}
function restoreFresh() {
  assert.equal(stage.sha256,'373b862eabe63e6d0e34eef85e17d7fa11060e43985869f7c23965f8f1fb18b1');
  assert.equal(overlay.sha256,'b52c0c326ef2b68c9f39a2bbb0fd72feb941b2affc0455e632d0c2a9c242c4d8');
  assert.equal(stage.entryCount,842); assert.equal(overlay.entryCount,13);
  assert.ok(stage.allEntryHashesVerified && stage.crcPassed && overlay.allEntryHashesVerified && overlay.crcPassed);
  verifyPackagedFile(restoreScript,art);
  tempRoot=fs.mkdtempSync(path.join(project,'.qa-spring-ui-approved-'));
  const destination=path.join(tempRoot,'full-game-art-v1');
  assert.ok(!fs.existsSync(destination));
  console.log(JSON.stringify({restore:'started',destination}));
  const result=spawnSync('powershell.exe',['-NoProfile','-ExecutionPolicy','Bypass','-File',restoreScript,'-DestinationArtRoot',destination],{cwd:project,encoding:'utf8',windowsHide:true,maxBuffer:16*1024*1024});
  assert.equal(result.status,0,result.stderr||result.stdout||'Restore process failed');
  assert.ok(fs.statSync(destination).isDirectory());
  report.restoration={script:restoreScript,scriptSha256:sha(restoreScript),destination,temporaryDirectory:tempRoot,explicitFreshDestination:true,exitCode:result.status,stdout:result.stdout.trim(),stderr:result.stderr.trim(),layers:[842,13],cleanedAfterCheck:false};
  console.log(JSON.stringify({restore:'completed',stdout:result.stdout.trim()}));
  return destination;
}
async function inspectAdoption(name,currentArt) {
  const record=path.join(currentArt,'records/visual-adoption-20261130.json');
  const selectionFile=path.join(currentArt,'records/picture-art-selection-v4-20261130.json');
  verifyPackagedFile(record,currentArt); verifyPackagedFile(selectionFile,currentArt);
  const receipt=read(record), selection=read(selectionFile);
  assert.equal(receipt.status,'explicit-user-visual-adoption-recorded');
  assert.equal(receipt.userApprovalEvidence.answer,'确认采用这批视觉（推荐）');
  for(const key of ['adoptedUiPictures','adoptedCharacterFullBodies','adoptedCharacterPortraits','adoptedCharacterGalleryCards']) assert.equal(receipt[key],key==='adoptedUiPictures'?131:30);
  assert.equal(receipt.currentSelection.sha256,sha(selectionFile));
  assert.equal(selection.userVisualAccepted,true);
  assert.equal(selection.configuredPictureFinalAcceptedForUserPictureOnlyScope,true);
  assert.equal(selection.configuredRuntimeImages,242); assert.equal(selection.runtimePictureOverrideCount,35);
  assert.equal(selection.ui.length,131); assert.equal(selection.literaryCharacterLibrary.length,30);
  assert.equal(selection.approvedAdditionalCharacterLibraryPictures,90);
  assert.equal(selection.wholeGameSoftwareReleaseAccepted,false);
  assert.equal(receipt.wholeGameSoftwareReleaseAccepted,false);
  assert.equal(receipt.imagePixelsChangedAfterApproval,false);
  let checkedUi=0, checkedCharacters=0;
  for(const row of selection.ui) {
    assert.equal(row.userVisualAdopted,true);
    const file=packageFile(currentArt,row.file), refs=packageFile(currentArt,row.referenceFile);
    verifyPackagedFile(file,currentArt); verifyPackagedFile(refs,currentArt);
    assert.equal(sha(file),row.sha256); assert.equal(sha(refs),row.referenceSha256); checkedUi++;
  }
  for(const person of selection.literaryCharacterLibrary) {
    assert.equal(person.outputs.length,3);
    for(const output of person.outputs) { assert.equal(output.userVisualAdopted,true); const file=packageFile(currentArt,output.file); verifyPackagedFile(file,currentArt); assert.equal(sha(file),output.sha256); checkedCharacters++; }
  }
  const historicalManifest=path.join(currentArt,'spring-ui-v1-20261130/delivery-manifest.json');
  assert.equal(read(historicalManifest).userVisualAccepted,false);
  verifyPackagedFile(historicalManifest,currentArt);
  report.adoptionChecks.push({name,record,recordSha256:sha(record),selectionFile,selectionSha256:sha(selectionFile),adoptedUiImagesHashChecked:checkedUi,adoptedCharacterImagesHashChecked:checkedCharacters,historicalProductionManifestUnmodified:true,configuredRuntimeSelectionRecorded:242,runtimeImagesNotBrowserTestedHere:true,runtimeOverridesRecorded:35,userVisualAdoptionRecorded:true,softwareReleaseNotClaimed:true});
  return selection;
}
async function decodeImages(page,rows) {
  const decoded=[];
  for(let start=0;start<rows.length;start+=4) {
    const batch=await page.evaluate(async rows=>Promise.all(rows.map(async row=>{
      const image=new Image(); image.src=row.url; let timer;
      try { await Promise.race([image.decode(),new Promise((_,reject)=>{timer=setTimeout(()=>reject(new Error('PNG decode timeout')),30000);})]); return {url:row.url,width:image.naturalWidth,height:image.naturalHeight}; }
      finally { clearTimeout(timer); image.removeAttribute('src'); }
    })),rows.slice(start,start+4));
    for(let i=0;i<batch.length;i++) {
      const result=batch[i],expected=rows[start+i].size;
      assert.ok(result.width&&result.height);
      if(expected) assert.deepEqual([result.width,result.height],expected);
      decoded.push(result);
    }
  }
  return {decoded:decoded.length,batchSize:4,dimensionsChecked:true};
}
async function runPage(name,kind,currentArt,selection) {
  const relative=kind==='ui'?'spring-ui-v1-20261130/index.html':kind==='fullbodies'?'candidates/classic-main-cast-30-v1-20261130/index.html':'candidates/classic-main-cast-30-v1-20261130/cards-v1/index.html';
  const index=path.join(currentArt,relative);
  const run={name:name+'-'+kind,kind,index,checks:[],pageErrors:[],consoleErrors:[],failedRequests:[],networkRequests:[]}; report.runs.push(run);
  const context=await browser.newContext({viewport:{width:1440,height:1040},deviceScaleFactor:1});
  await context.route(/^https?:\/\//,route=>route.abort('blockedbyclient'));
  const page=await context.newPage(); page.setDefaultTimeout(30000);
  page.on('pageerror',e=>run.pageErrors.push(e.message));
  page.on('console',m=>{if(m.type()==='error')run.consoleErrors.push(m.text());});
  page.on('requestfailed',r=>run.failedRequests.push({url:r.url(),error:r.failure()?.errorText}));
  page.on('request',r=>{if(/^https?:/.test(r.url()))run.networkRequests.push(r.url());});
  try {
    verifyPackagedFile(index,currentArt);
    await page.goto(pathToFileURL(index).href,{waitUntil:'load'});
    if(kind==='ui') await page.waitForFunction(()=>document.querySelector('#count')?.textContent==='131 / 131');
    if(kind==='fullbodies') await page.waitForFunction(()=>document.querySelectorAll('article[data-state="ready"]').length===30);
    await check(run,'Current page states user-confirmed adoption and links exact adoption receipt',async()=>{
      const header=await page.locator('header').innerText(); assert.ok(header.includes('已由用户确认采用'),'Missing adoption text');
      assert.ok(!header.includes('尚待用户视觉采用')&&!header.includes('待视觉验收')&&!header.includes('待视觉采用'));
      const link=page.locator('a').filter({hasText:'用户确认采用记录'}); assert.equal(await link.count(),1);
      const file=fileURLToPath(await link.getAttribute('href')?new URL(await link.getAttribute('href'),pathToFileURL(index)):null);
      assert.equal(file,path.join(currentArt,'records/visual-adoption-20261130.json')); verifyPackagedFile(file,currentArt);
      return {userConfirmedAdoptionVisible:true,adoptionRecord:file,productionSnapshotsRetained:true};
    });
    await check(run,'All local href/src targets and package SHA values are valid',async()=>{
      const resources=await page.locator('[href],[src]').evaluateAll(nodes=>nodes.flatMap(node=>['href','src'].filter(a=>node.hasAttribute(a)).map(attr=>({url:node[attr],attribute:attr}))));
      const files=new Set([index]); let anchors=0;
      for(const resource of resources) {
        assert.ok(resource.url.startsWith('file:'),'Nonlocal URL: '+resource.url);
        const url=new URL(resource.url),file=fileURLToPath(url); verifyPackagedFile(file,currentArt); files.add(file);
        if(url.hash && file===index){ const id=decodeURIComponent(url.hash.slice(1)); assert.equal(await page.locator('[id="'+id+'"]').count(),1); anchors++; }
      }
      if(kind==='ui') {
        const imageFiles=await page.locator('article img').evaluateAll(nodes=>nodes.map(n=>n.src));
        for(const image of imageFiles) for(const suffix of ['.layout.json','.references.json']) { const file=fileURLToPath(image).replace(/\.png$/i,suffix); verifyPackagedFile(file,currentArt); assert.ok(read(file));files.add(file); }
      }
      return {hrefAndSrcOccurrences:resources.length,uniqueFilesHashChecked:files.size,inPageAnchorsChecked:anchors};
    });
    await check(run,'Every displayed PNG decodes offline with expected count and dimensions',async()=>{
      const rows=await page.locator('article img').evaluateAll(nodes=>nodes.map(node=>({url:node.src})));
      assert.equal(rows.length,kind==='ui'?131:30); assert.equal(new Set(rows.map(r=>r.url)).size,rows.length);
      if(kind==='ui') {
        const manifest=read(path.join(currentArt,'spring-ui-v1-20261130/delivery-manifest.json'));
        const sizes=new Map(manifest.ui.map(row=>[path.relative(art,row.file).replace(/\\/g,'/'),row.size]));
        for(const row of rows)row.size=sizes.get(path.relative(currentArt,fileURLToPath(row.url)).replace(/\\/g,'/'));
        assert.ok(rows.every(row=>row.size));
      } else if(kind==='cards') for(const row of rows)row.size=[768,1024];
      const decoded=await decodeImages(page,rows); console.log(JSON.stringify({run:run.name,...decoded}));return decoded;
    });
    if(kind==='ui') await check(run,'UI orientation/group/search filters and counter remain correct',async()=>{
      const count=async n=>{assert.equal(await page.locator('article:not([hidden])').count(),n); assert.equal((await page.locator('#count').innerText()).trim(),n+' / 131');};
      const reset=async()=>{await page.selectOption('#orientation','');await page.selectOption('#group','');await page.fill('#search','');};
      await reset();await count(131);
      for(const [value,n] of [['landscape',65],['portrait',66]]){await page.selectOption('#orientation',value);await count(n);}
      for(const [group,n,l,p] of [['functional',22,11,11],['preserved',109,54,55]]){await reset();await page.selectOption('#group',group);await count(n);await page.selectOption('#orientation','landscape');await count(l);await page.selectOption('#orientation','portrait');await count(p);}
      await reset();await page.fill('#search','FUNCTIONAL / CHARACTER_SELECT_BUYABLE / PORTRAIT BUYABLE');await count(1);
      await page.selectOption('#orientation','portrait');await page.selectOption('#group','functional');await count(1);
      await page.fill('#search','__NO_MATCH_APPROVED_QA__');await count(0);await reset();await count(131);
      return {all:131,landscape:65,portrait:66,functional:22,preserved:109,combinedFilters:true,caseInsensitiveSearch:true,noMatch:0,reset:131};
    });
    if(kind==='fullbodies') {
      await check(run,'All 30 character backgrounds switch light/dark/checker and reload succeeds',async()=>{
        for(const background of ['dark','checker','light']) {await page.click('[data-all-background="'+background+'"]');assert.equal(await page.locator('.picture-stage[data-background="'+background+'"]').count(),30);}
        await page.click('#reload-images');await page.waitForFunction(()=>document.querySelectorAll('article[data-state="ready"]').length===30);
        assert.ok((await page.locator('#availability').innerText()).includes('30 / 30'));
        return {backgrounds:['light','dark','checker'],cards:30,reloadSucceeded:true};
      });
      await check(run,'30 adopted portrait PNGs also decode from the selected package paths',async()=>{
        const rows=selection.literaryCharacterLibrary.flatMap(p=>p.outputs.filter(o=>o.kind==='portrait').map(o=>({url:pathToFileURL(packageFile(currentArt,o.file)).href,size:[512,512]})));
        assert.equal(rows.length,30);return decodeImages(page,rows);
      });
    }
    if(kind==='cards') await check(run,'Card gallery light/dark button remains functional',async()=>{
      assert.equal(await page.locator('body').evaluate(n=>n.classList.contains('dark')),false);await page.click('#bg');assert.equal(await page.locator('body').evaluate(n=>n.classList.contains('dark')),true);await page.click('#bg');assert.equal(await page.locator('body').evaluate(n=>n.classList.contains('dark')),false);return {toggleWorks:true};
    });
    await check(run,'Desktop 1440px and mobile 390px layouts have no horizontal overflow',async()=>{
      const layouts=[];
      for(const width of [1440,390]) {
        await page.setViewportSize({width,height:width===390?844:1040});
        const inspect=()=>page.evaluate(()=>({viewport:innerWidth,document:document.documentElement.scrollWidth,body:document.body.scrollWidth}));
        const normal=await inspect();assert.ok(normal.document<=width&&normal.body<=width,JSON.stringify(normal));
        if(kind==='ui'){await page.locator('details').evaluateAll(nodes=>nodes.forEach(n=>n.open=true));const expanded=await inspect();assert.ok(expanded.document<=width&&expanded.body<=width,JSON.stringify(expanded));await page.locator('details').evaluateAll(nodes=>nodes.forEach(n=>n.open=false));layouts.push({width,normal,expanded});}
        else layouts.push({width,normal});
      }
      return layouts;
    });
    await check(run,'Accepted desktop/mobile screenshots render',async()=>{
      for(const width of [1440,390]) {
        await page.setViewportSize({width,height:width===390?844:1040});
        if(kind==='ui')await page.selectOption('#orientation',width===390?'portrait':'');
        await page.evaluate(()=>window.scrollTo(0,0));await page.locator('article:not([hidden]) img').first().evaluate(n=>n.decode());
        const file=path.join(screenshotDir,run.name+'-'+width+'.png');await page.screenshot({path:file,fullPage:false});
        report.screenshots.push({run:run.name,file,sha256:sha(file),viewport:{width,height:width===390?844:1040},openedForInspection:false});
      }
      return {screenshots:2};
    });
    await check(run,'No JavaScript, console, failed-file or network errors',async()=>{assert.deepEqual(run.pageErrors,[]);assert.deepEqual(run.consoleErrors,[]);assert.deepEqual(run.failedRequests,[]);assert.deepEqual(run.networkRequests,[]);return {pageErrors:0,consoleErrors:0,failedRequests:0,networkRequests:0};});
  } catch(error) {report.failures.push(run.name+': fatal: '+(error.stack||String(error)));}
  finally {await context.close();run.passed=run.checks.length>0&&run.checks.every(c=>c.passed)&&!report.failures.some(f=>f.startsWith(run.name+':'));}
}
async function main(){
  fs.mkdirSync(screenshotDir,{recursive:true});
  const restored=restoreFresh();
  browser=await chromium.launch({executablePath:chrome,headless:true,args:['--disable-gpu']});report.browser={executable:chrome,version:await browser.version()};
  for(const [name,currentArt] of [['source',art],['restored-stage-plus-overlay',restored]]) {
    const selection=await inspectAdoption(name,currentArt);
    for(const kind of ['ui','fullbodies','cards'])await runPage(name,kind,currentArt,selection);
  }
  assert.equal(sha(report.historicalReviewEvidence.file),report.historicalReviewEvidence.sha256,'Historical review evidence changed');
  report.userVisualAcceptedFromExplicitReceipt=true;
  report.passed=report.runs.length===6&&report.runs.every(r=>r.passed)&&report.adoptionChecks.length===2&&report.failures.length===0;
}
main().catch(error=>report.failures.push('fatal: '+(error.stack||String(error)))).finally(async()=>{
  if(browser)await browser.close();
  if(tempRoot){const resolved=fs.realpathSync(tempRoot);assert.equal(path.dirname(resolved).toLowerCase(),fs.realpathSync(project).toLowerCase());assert.ok(path.basename(resolved).startsWith('.qa-spring-ui-approved-'));fs.rmSync(resolved,{recursive:true,force:false});if(report.restoration)report.restoration.cleanedAfterCheck=true;}
  report.completedAtUtc=new Date().toISOString();report.passed=report.passed&&report.failures.length===0;
  fs.writeFileSync(recordFile,JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify({passed:report.passed,runs:report.runs.map(r=>({name:r.name,passed:r.passed,checks:r.checks.length})),failures:report.failures,recordFile}));if(!report.passed)process.exitCode=1;
});
