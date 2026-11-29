// Buduje svgatlas.json + svgatlas_N.webp z SVGS gry (2x), pakowanie półkowe na stronach 2048x2048
const {chromium}=require('/home/claude/tests/node_modules/playwright');const fs=require('fs');
const DIR=process.argv[2]||'/home/claude/work';
(async()=>{const b=await chromium.launch();const p=await b.newPage();
 await p.goto('http://localhost:8753/index.html?debug=1&reset=1');
 await p.waitForFunction(()=>window.__SVGX,null,{timeout:60000});
 const res=await p.evaluate(async()=>{const X=window.__SVGX,S=X.SVGS,keys=Object.keys(S);
  const ims={};await Promise.all(keys.map(k=>new Promise(r=>{const d=S[k],im=new Image();im.onload=()=>{const c=document.createElement('canvas');c.width=d.w*2;c.height=d.h*2;c.getContext('2d').drawImage(im,0,0,c.width,c.height);ims[k]=c;r()};im.onerror=()=>{ims[k]=null;r()};im.src=X.toDataURI(d.svg)})));
  const bad=keys.filter(k=>!ims[k]);
  const ks=keys.filter(k=>ims[k]).sort((a,b)=>ims[b].height-ims[a].height||ims[b].width-ims[a].width);
  const PW=2048,PH=2048,G=2;const pages=[];let pg=null,x=0,y=0,rowH=0;const f={};
  function newPage(){pg=document.createElement('canvas');pg.width=PW;pg.height=PH;pages.push(pg);x=0;y=0;rowH=0}
  newPage();
  for(const k of ks){const c=ims[k];if(x+c.width>PW){x=0;y+=rowH+G;rowH=0}if(y+c.height>PH){newPage()}pg.getContext('2d').drawImage(c,x,y);f[k]=[pages.length-1,x,y,c.width,c.height];x+=c.width+G;rowH=Math.max(rowH,c.height)}
  // ostatnia strona przycięta
  const last=pages[pages.length-1];const used=Math.min(PH,y+rowH);if(used<PH){const t=document.createElement('canvas');t.width=PW;t.height=used;t.getContext('2d').drawImage(last,0,0);pages[pages.length-1]=t}
  return {h:X.svgHash(),f,bad,pages:pages.map(c=>c.toDataURL('image/webp',0.9))}});
 for(const fn of fs.readdirSync(DIR))if(/^svgatlas_\d+\.webp$/.test(fn))fs.unlinkSync(DIR+'/'+fn);
 res.pages.forEach((u,i)=>fs.writeFileSync(DIR+'/svgatlas_'+i+'.webp',Buffer.from(u.split(',')[1],'base64')));
 fs.writeFileSync(DIR+'/svgatlas.json',JSON.stringify({h:res.h,pages:res.pages.length,ext:'.webp',f:res.f}));
 console.log('atlas',res.h,'pages',res.pages.length,'entries',Object.keys(res.f).length,'bad',JSON.stringify(res.bad));await b.close()})();
