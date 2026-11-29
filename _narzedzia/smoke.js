const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:450,height:800}})).newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text().slice(0,200))});
const t0=Date.now();await p.goto('http://localhost:8753/index.html?debug=1&reset=1');await p.waitForFunction(()=>window.__cc&&window.__cc.H.ready,null,{timeout:90000});
console.log('ready',(Date.now()-t0)+'ms');
console.log(await p.evaluate(async()=>{const A=await (await fetch('svgatlas.json')).json();return 'atlas '+A.h+' gra '+window.__SVGX.svgHash()}));
await p.waitForTimeout(1500);await p.evaluate(()=>window.__t.closeModal());await p.waitForTimeout(500);await p.screenshot({path:'/home/claude/tests/smoke.png'});console.log(JSON.stringify(errs));await b.close()})();
