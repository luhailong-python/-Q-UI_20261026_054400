'use strict';
// Real Chrome rendering, image decoding and controls. No new formal art is made.
const fs = require('fs'), path = require('path'), assert = require('assert/strict'), http = require('http');
const {chromium} = require('C:/Users/luyua/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root = process.env.DAO_ART_ROOT ? path.resolve(process.env.DAO_ART_ROOT) : path.resolve(__dirname,'..'), out = path.join(root,'records/review-stage');
const images = path.join(root,'previews/review-stage');
let base = process.argv.find(x=>/^https?:/.test(x)), server;
const galleryOnly = process.argv.includes('--gallery-only');
fs.mkdirSync(out,{recursive:true}); fs.mkdirSync(images,{recursive:true});
(async () => {
  if (!base) {
    const types={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.otf':'font/otf','.ttf':'font/ttf'};
    server=http.createServer((req,res)=>{let file;try{file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));}catch{res.writeHead(400).end();return;}if(!file.startsWith(root+path.sep)){res.writeHead(403).end();return;}fs.stat(file,(e,stat)=>{if(e||!stat.isFile()){res.writeHead(404).end();return;}res.writeHead(200,{'Content-Type':types[path.extname(file)]||'text/plain','Content-Length':stat.size});const stream=fs.createReadStream(file);stream.on('error',()=>res.destroy());stream.pipe(res);});});
    await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));base='http://127.0.0.1:'+server.address().port;
  }
  const browser = await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true,args:['--disable-gpu']});
  const page = await browser.newPage({viewport:{width:1440,height:1040},deviceScaleFactor:1});
  const failures = [], checks = [], missing = [], exceptions = [];
  page.on('pageerror', e => exceptions.push(e.message));
  page.on('response', r => { if (r.status() >= 400) missing.push(r.url() + ' ' + r.status()); });
  async function check(name, fn) { try { const detail = await fn(); checks.push({name,passed:true,detail}); } catch(e) { failures.push(name + ': ' + e.message); checks.push({name,passed:false,error:e.message}); } }
  async function open(file) { await page.goto(base + '/previews/' + file); await page.waitForFunction(() => document.body.dataset.ready === 'true'); }
  try {
    await open('index.html');
    await check('All 242 formal assets are browseable',async()=>{assert.equal(await page.locator('.card').count(),242); const match = await page.evaluate(()=>{const shown=[...document.querySelectorAll('.card')].map(e=>e.dataset.file);return DAO_REVIEW_CATALOG.assets.every(a=>shown.includes(a.file));});assert.ok(match);return {cards:242};});
    await page.evaluate(()=>document.fonts.ready);
    await page.screenshot({path:path.join(images,'gallery-desktop.png'),fullPage:false});
    await check('21 abilities filter and empty search',async()=>{await page.selectOption('#kind','abilities');assert.equal(await page.locator('.card').count(),21);await page.fill('#search','no-such-art-file-xyz');assert.equal(await page.locator('.card').count(),0);assert.ok(await page.locator('#empty').isVisible());await page.fill('#search','');return {abilities:21,emptyState:true};});
    await check('All 131 original UI/state pictures are browseable',async()=>{await page.click('[data-group="screens"]');assert.equal(await page.locator('.card').count(),131);return {cards:131};});
    await check('Seven brand exports and large-image light/dark inspection',async()=>{await page.click('[data-group="branding"]');assert.equal(await page.locator('.card').count(),7);await page.selectOption('#background','dark');await page.locator('.thumb').first().click();assert.ok(await page.locator('#detail').isVisible());const color=await page.locator('#detail-stage').evaluate(e=>getComputedStyle(e).backgroundColor);assert.equal(color,'rgb(18, 59, 51)');await page.click('#close');return {cards:7,largeImage:true,darkBackground:color};});
    await check('Both packaged font files render and have license links',async()=>{await page.click('[data-group="fonts"]');await page.evaluate(()=>document.fonts.ready);assert.equal(await page.locator('.font-card').count(),2);assert.equal(await page.locator('.font-card a').count(),4);const loaded=await page.evaluate(()=>document.fonts.check('18px DaoBody')&&document.fonts.check('18px DaoTitle'));assert.ok(loaded);return {fonts:2,fontFaceLoaded:true};});
    await page.click('[data-group="assets"]'); await page.selectOption('#background','light');
    await page.setViewportSize({width:390,height:844});
    await check('390px gallery layout has no horizontal overflow',async()=>{const x=await page.evaluate(()=>({viewport:innerWidth,content:document.documentElement.scrollWidth}));assert.ok(x.content<=x.viewport);return x;});
    await page.screenshot({path:path.join(images,'gallery-mobile.png'),fullPage:false});
    await check('Actual browser decodes all 373 final images and verifies response hashes',async()=>{
      const result=await page.evaluate(async()=>{const rows=[...DAO_REVIEW_CATALOG.assets,...DAO_REVIEW_CATALOG.screens],errors=[];let cursor=0,decoded=0;async function worker(){while(cursor<rows.length){const a=rows[cursor++];try{const response=await fetch('../'+a.file);if(!response.ok)throw Error('HTTP '+response.status);const bytes=await response.arrayBuffer();const digest=[...new Uint8Array(await crypto.subtle.digest('SHA-256',bytes))].map(x=>x.toString(16).padStart(2,'0')).join('');if(digest!==a.sha256)throw Error('SHA mismatch');const bitmap=await createImageBitmap(new Blob([bytes],{type:'image/png'}));if(a.size&&(bitmap.width!==a.size[0]||bitmap.height!==a.size[1]))throw Error('Size mismatch');bitmap.close();decoded++;}catch(e){errors.push(a.file+': '+e.message);}}}await Promise.all([worker(),worker()]);return {decoded,errors};});assert.deepEqual(result.errors,[]);assert.equal(result.decoded,373);return result;
    });
    await check('Approved dagger has a traceable runtime override and comparison',async()=>{
      await page.setViewportSize({width:1320,height:960});
      await page.goto(base+'/candidates/reference-refresh-20261128/index.html');
      await page.waitForFunction(()=>[...document.images].every(im=>im.complete&&im.naturalWidth>0));
      assert.equal(await page.locator('.box').count(),3);
      assert.ok((await page.locator('.note').textContent()).includes('用户已明确确认采用'));
      await page.screenshot({path:path.join(images,'candidate-adopted-comparison-v2.png'),fullPage:false});
      await page.setViewportSize({width:390,height:844});
      const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth);
      assert.equal(overflow,false);const adopted=JSON.parse(fs.readFileSync(path.join(root,"runtime-overrides-v2/manifest.json"),"utf8")).assets[0]; assert.equal(adopted.userAdoptionApproved,true); const bytes=fs.readFileSync(path.join(root,adopted.file)); assert.equal(require("crypto").createHash("sha256").update(bytes).digest("hex"),adopted.sha256); return {threeWayComparison:true,frozenBaselineReplacement:false,runtimeOverrideAdopted:true,runtimeShaVerified:true,mobileFits:true};
    });
    if (!galleryOnly) {
      for (const file of ['playback.html','composite-playback.html','fx-playback.html']) {
        await page.setViewportSize({width:1280,height:960}); await open(file);
        await check(file+' pause preserves current frame and adjacent stepping',async()=>{
          await page.waitForFunction(()=>{const s=DAO_REVIEW_PLAYER.getState();return s.elapsedMs%400>225&&s.elapsedMs%400<255;});
          const paused=await page.evaluate(()=>{const before=DAO_REVIEW_PLAYER.getState();document.getElementById('toggle').click();return {before,after:DAO_REVIEW_PLAYER.getState()};});
          assert.deepEqual(paused.after.frames,paused.before.frames);
          await page.waitForTimeout(180);
          const held=await page.evaluate(()=>DAO_REVIEW_PLAYER.getState());assert.equal(held.elapsedMs,paused.after.elapsedMs);
          await page.click('#next');const next=await page.evaluate(()=>DAO_REVIEW_PLAYER.getState());
          const count=file==='fx-playback.html'?6:4;assert.deepEqual(next.frames,held.frames.map(f=>(f+1)%count));
          await page.click('#prev');const previous=await page.evaluate(()=>DAO_REVIEW_PLAYER.getState());assert.deepEqual(previous.frames,held.frames);
          return {before:paused.before.frames,paused:held.frames,next:next.frames,previous:previous.frames,pauseTimeHeld:true};
        });
        await check(file+' half speed uses continuous time',async()=>{
          await page.selectOption('#speed','0.5');await page.click('#toggle');
          const before=await page.evaluate(()=>DAO_REVIEW_PLAYER.getState());await page.waitForTimeout(240);await page.click('#toggle');
          const after=await page.evaluate(()=>DAO_REVIEW_PLAYER.getState());const advanced=after.elapsedMs-before.elapsedMs;
          assert.ok(advanced>85&&advanced<180,'half-speed advance '+advanced+' ms');
          await page.selectOption('#speed','1');await page.click('#toggle');return {observedAdvanceMs:advanced,wallWaitMs:240};
        });
        await check(file+' loads and animates',async()=>{const seen=new Set(); const start=await page.evaluate(()=>DAO_REVIEW_PLAYER.getState().elapsedMs); for(let n=0;n<8;n++){seen.add(await page.evaluate(()=>JSON.stringify(DAO_REVIEW_PLAYER.getState().frames))); await page.waitForTimeout(90);} const end=await page.evaluate(()=>DAO_REVIEW_PLAYER.getState().elapsedMs); assert.ok(seen.size>=2,'At least two actual frame states across the longest470ms hold'); assert.ok(end-start>500,'Playback clock advances'); return {sampledFrameStates:[...seen],observedAdvanceMs:end-start};});
        await page.screenshot({path:path.join(images,file.replace('.html','')+'-desktop.png'),fullPage:false});
        await page.setViewportSize({width:390,height:844});
        await check(file+' mobile fits',async()=>{const x=await page.evaluate(()=>({viewport:innerWidth,content:document.documentElement.scrollWidth}));assert.ok(x.content<=x.viewport);return x;});
      }
    }
    if (missing.length) failures.push('HTTP errors: '+missing.join(', '));
    if (exceptions.length) failures.push('Browser exceptions: '+exceptions.join(', '));
  } finally { await browser.close(); if(server){server.closeAllConnections();await new Promise(resolve=>server.close(resolve));} }
  const report={checkedAtUtc:new Date().toISOString(),method:'Installed Chrome via Playwright, real HTTP image decode/SHA and rendered controls',scope:galleryOnly?'gallery':'gallery-and-players',passed:failures.length===0,checks,failures,httpErrors:missing,browserExceptions:exceptions,realGameplayVerified:false};
  fs.writeFileSync(path.join(out,galleryOnly?'gallery-browser.json':'browser-validation.json'),JSON.stringify(report,null,2)+'\n');
  console.log(JSON.stringify(report)); if(failures.length)process.exitCode=1;
})().catch(e=>{if(server){server.closeAllConnections();server.close();}console.error(e);process.exitCode=1;});
