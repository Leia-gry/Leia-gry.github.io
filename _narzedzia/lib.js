const {chromium}=require('playwright');
exports.leiaSave=function(){const cells=[];for(let i=0;i<42;i++){cells.push(i%7===3?{t:'b',g:0,r:0}:(i%5===4?null:{t:'c',l:20+((i*7)%38),cr:i%9===0?1:0}))}
 const disc={},owned={};for(let l=1;l<=57;l++){disc[l]=1;owned[l]=[1,1,1,0,0,0]}
 return {v:3,t:Date.now(),coins:5e10,gems:800,pLevel:40,pExp:0,tapsLeft:3,boxCount:0,openCount:42,cells,discovered:disc,owned,names:{},hiddenAcc:{},secretOwn:{},secretShow:{},taskDone:{},secretReady:false,decorOwn:{bg:{0:1},shelf:{0:1},seat:{0:1},post:{0:1}},bg:0,shelfStyle:[],decorDefault:{shelf:0,seat:0,post:0},toys:{crown:1},adv:[]}};
exports.open=async function(opts={}){const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:opts.w||450,height:opts.h||800},deviceScaleFactor:opts.dpr||1});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push('PE '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text().slice(0,200))});
 if(opts.save){await p.goto('http://localhost:8753/sw.js');await p.evaluate(s=>{localStorage.clear();localStorage.setItem('catcondo_leia_save',JSON.stringify(s));localStorage.setItem('catcondo_leia_mgreset_e38b','1');localStorage.setItem('catcondo_leia_cloud_seen','1')},opts.save)}
 await p.goto('http://localhost:8753/index.html?debug=1'+(opts.q||'')+(opts.save?'':'&reset=1'));await p.waitForFunction(()=>window.__cc&&window.__cc.H.ready,null,{timeout:90000});await p.waitForTimeout(opts.wait||1500);
 return {b,p,errs}};
