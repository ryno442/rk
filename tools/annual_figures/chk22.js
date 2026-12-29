const { chromium } = require('playwright'); const fs=require('fs');
const T = JSON.parse(fs.readFileSync(process.argv[2]));
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1280,height:900} }); let bad=0;
 const errs=[]; p.on('pageerror',e=>errs.push(e.message.slice(0,120)));
 for (const [id,url,must,not] of T) { errs.length=0; try { const r = await p.goto(url+'?nc='+Date.now(),{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(500);
  const o = await p.evaluate(([must,not])=>{const t=document.body.innerText; return {h1:document.querySelectorAll('h1').length,missing:must.filter(x=>!t.includes(x)),stale:not.filter(x=>t.includes(x)),over:document.documentElement.scrollWidth>document.documentElement.clientWidth}},[must,not]);
  const ok=r.status()==200&&o.h1==1&&!o.missing.length&&!o.stale.length&&!o.over&&!errs.length; if(!ok){bad++; console.log('PROBLEM',id,r.status(),JSON.stringify(o),errs.join('|'));} } catch(e){ bad++; console.log('ERR',id,e.message.slice(0,100)); } }
 console.log('checked',T.length,'problems',bad);
 // calculators
 for (const [id,url] of T.filter(x=>x[0]==15841||x[0]==15816)) { await p.goto(url+'?nc='+Date.now(),{waitUntil:'load',timeout:60000}); await p.waitForTimeout(800);
  const o=await p.evaluate(()=>{const f=document.querySelector('form'); const btn=f&&f.querySelector('button,[type=submit]'); if(btn) btn.click(); return {form:!!f}}); await p.waitForTimeout(600);
  const out=await p.evaluate(()=>{const e=document.querySelector('[class*=result],[id*=result],output'); return e?e.innerText.replace(/\s+/g,' ').slice(0,260):'no result element'});
  console.log('calc',id,JSON.stringify(o),out); }
 await b.close(); })();
