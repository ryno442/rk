const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1280,height:900} });
 const r = await p.goto(process.argv[2]+'?nc='+Date.now(),{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(500);
 const must=JSON.parse(process.argv[3]), not=JSON.parse(process.argv[4]);
 console.log(r.status(), JSON.stringify(await p.evaluate(([must,not])=>{const t=document.body.innerText; return {h1:document.querySelectorAll('h1').length,missing:must.filter(x=>!t.includes(x)),stale:not.filter(x=>t.includes(x)),over:document.documentElement.scrollWidth>document.documentElement.clientWidth}},[must,not])));
 await b.close(); })();
