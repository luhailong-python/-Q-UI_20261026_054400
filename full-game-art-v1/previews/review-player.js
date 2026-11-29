'use strict';
(async () => {
  const data=window.DAO_REVIEW_CATALOG, mode=document.body.dataset.review, $=id=>document.getElementById(id);
  let running=true,speed=1,selected=0,portrait=false,last=performance.now(),changes=0,previous='',clocks=[],specs=[],ready=false;
  const cache=new Map();
  function load(file){if(!cache.has(file)){const im=new Image();const promise=new Promise((resolve,reject)=>{im.onload=()=>resolve(im);im.onerror=()=>reject(Error('缺图 '+file));});im.src='../'+file;cache.set(file,{im,promise});}return cache.get(file).promise;}
  const image=file=>cache.get(file).im;
  const assetFile=suffix=>{const a=data.assets.find(a=>a.file.endsWith(suffix)||a.baselineFile?.endsWith(suffix));if(!a)throw Error('清单缺项 '+suffix);return a.file;};
  function total(s){return s.durations.reduce((a,b)=>a+b,0);}
  function at(s,t){let q=t%total(s);for(let i=0;i<s.durations.length;i++){q-=s.durations[i];if(q<0)return i;}return s.durations.length-1;}
  function advance(now=performance.now()){const dt=Math.max(0,now-last);if(ready&&running)clocks=clocks.map(t=>t+dt*speed);last=now;}
  function frames(){return specs.map((s,i)=>at(s,clocks[i]));}
  function setRunning(value){advance();running=value;$('toggle').textContent=running?'暂停':'继续';render();}
  function step(delta){advance();const f=frames();clocks=specs.map((s,k)=>{const next=(f[k]+delta+s.frames.length)%s.frames.length;return s.durations.slice(0,next).reduce((a,b)=>a+b,0)+.001;});running=false;$('toggle').textContent='继续';render();}
  const walkSpecs=data.clips.map(c=>({name:c.name,actor:c.actor,frames:c.frames.map(f=>f.file),durations:c.frames.map(f=>f.durationMs),anchor:c.outputAnchorTopLeftXY}));
  let ground,props=[];
  try {
    if(mode==='walk'){
      specs=[walkSpecs[0]];$('walk-stages').hidden=false;
      for(let i=0;i<walkSpecs.length;i++)$('actor').add(new Option(walkSpecs[i].name,i));
      $('actor').onchange=()=>{advance();selected=Number($('actor').value);specs=[walkSpecs[selected]];clocks=[0];previous='';render();};
      await Promise.all(walkSpecs.flatMap(s=>s.frames.map(load)));
    }else{
      $('actor-label').hidden=true;$('canvas-stages').hidden=false;
      if(mode==='composite'){
        specs=walkSpecs;ground=assetFile('/env_battle_ground_01.png');$('orientation').hidden=false;
        const names=['proj_wind_blade','proj_jade_bolt','enemy_paper_dart','enemy_return_disc','enemy_lob_orb_pending','xp_white_1','xp_blue_2','xp_green_10','xp_red_50','money_bronze_1','money_silver_2','money_gold_5','money_pouch_30','money_bag_50'];
        props=names.map(n=>assetFile('/'+n+'.png'));
        await Promise.all([...specs.flatMap(s=>s.frames),ground,...props].map(load));
      }else{
        specs=['fx_explosion','fx_firefield'].map((name,k)=>({name,frames:Array.from({length:6},(_,i)=>assetFile('/'+name+'_'+String(i).padStart(2,'0')+'.png')),durations:k===0?[60,70,90,100,110,470]:[110,110,110,110,110,110]}));
        props=[assetFile('/fx_gravity_well.png')];$('board').width=768;$('board').height=280;$('board-dark').hidden=false;
        await Promise.all([...specs.flatMap(s=>s.frames),...props].map(load));
      }
    }
    clocks=specs.map(()=>0);ready=true;last=performance.now();
    $('status').textContent=mode==='walk'?'11组 / 44张采用帧已载入 · 既有审片状态 '+data.clips.filter(c=>c.playbackAccepted).length+'/11通过':'实际图片全部载入 · 横竖画幅与浅深底仅用于美术检查';
    $('toggle').onclick=()=>setRunning(!running);$('prev').onclick=()=>step(-1);$('next').onclick=()=>step(1);
    $('restart').onclick=()=>{advance();clocks=specs.map(()=>0);running=true;$('toggle').textContent='暂停';render();};
    $('speed').onchange=()=>{advance();speed=Number($('speed').value);render();};
    $('orientation').onclick=()=>{portrait=!portrait;$('board').width=portrait?760:1152;$('board').height=portrait?1152:760;$('orientation').textContent=portrait?'查看横向画幅':'查看竖向画幅';render();};
    window.DAO_REVIEW_PLAYER={getState:()=>({running,speed,elapsedMs:clocks[0],frames:frames(),actor:mode==='walk'?specs[0].actor:null,acceptedClips:data.clips.filter(c=>c.playbackAccepted).length,ready})};
    document.body.dataset.ready='true';render();requestAnimationFrame(tick);
  }catch(e){$('status').textContent=e.message;document.body.dataset.error=e.message;}
  function render(){
    if(!ready)return;const f=frames(),key=f.join(',')+'_'+selected;if(key!==previous){changes++;previous=key;}
    document.body.dataset.frame=f[0];document.body.dataset.frames=f.join(',');document.body.dataset.running=running;
    $('info').textContent=(mode==='walk'?specs[0].name+' · ':'')+'当前帧 '+f.map(n=>n+1).join('/')+' · '+(running?'播放中':'已暂停')+' · '+speed+'× · 实际切帧 '+changes+' 次';
    if(mode==='walk'){
      for(const id of ['light','dark'])$(id).src=image(specs[0].frames[f[0]]).src;
      document.body.dataset.actor=specs[0].actor;
      for(const root of document.querySelectorAll('.root')){root.style.left=specs[0].anchor[0]/1024*100+'%';root.style.top=specs[0].anchor[1]/1024*100+'%';}
    }else if(mode==='composite'){
      const c=$('board'),ctx=c.getContext('2d'),tile=626,offset=clocks[0]/16000*tile%tile;ctx.clearRect(0,0,c.width,c.height);ctx.save();ctx.translate(-offset,-offset);const p=ctx.createPattern(image(ground),'repeat');p.setTransform(new DOMMatrix().scale(tile/image(ground).width));ctx.fillStyle=p;ctx.fillRect(offset,offset,c.width,c.height);ctx.restore();
      specs.forEach((s,i)=>{const cols=portrait?3:6,x=(i%cols+.5)*c.width/cols,y=portrait?235+Math.floor(i/cols)*220:240+Math.floor(i/cols)*280,px=s.actor.startsWith('orig_boss')?270:s.actor.startsWith('hero')?205:170;ctx.drawImage(image(s.frames[f[i]]),x-px/2,y-px*.875,px,px);ctx.font='14px DaoBody, sans-serif';const w=ctx.measureText(s.name).width;ctx.fillStyle='#fff3da';ctx.fillRect(x-w/2-5,y+px*.125+2,w+10,22);ctx.fillStyle='#174b3c';ctx.fillText(s.name,x-w/2,y+px*.125+18);});
      props.forEach((file,i)=>{const x=i<5?(i+.5)*c.width/5-27:(i-5+.5)*c.width/9-27,y=i<5?25:c.height-85;ctx.drawImage(image(file),x,y,55,55);});
    }else{
      for(const id of ['board','board-dark']){const c=$(id),ctx=c.getContext('2d');ctx.fillStyle=id==='board'?'#fff3da':'#123b33';ctx.fillRect(0,0,768,280);ctx.drawImage(image(specs[0].frames[f[0]]),0,12,256,256);ctx.drawImage(image(specs[1].frames[f[1]]),256,12,256,256);ctx.drawImage(image(props[0]),512,12,256,256);}
    }
  }
  function tick(now){advance(now);render();requestAnimationFrame(tick);}
})();
