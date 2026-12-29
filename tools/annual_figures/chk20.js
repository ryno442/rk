const { chromium } = require('playwright');
const T = JSON.parse(process.argv[2]);
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1280,height:900} });
 for (const [slug,must,mustnot] of T) { try { const r = await p.goto('https://ilhealthagents.com/insurance-news/'+slug+'/?nc='+Date.now(),{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(400);
  const o = await p.evaluate(([must,mustnot])=>{const t=(document.querySelector('article')||document.body).innerText; return {h1:document.querySelectorAll('h1').length,h1t:(document.querySelector('h1')||{}).innerText,title:document.title.slice(0,60),desc:(document.querySelector('meta[name=description]')||{content:''}).content.length,missing:must.filter(x=>!t.includes(x)),stale:mustnot.filter(x=>t.includes(x)),over:document.documentElement.scrollWidth>document.documentElement.clientWidth}},[must,mustnot]);
  console.log(r.status(), slug, JSON.stringify(o)); } catch(e){ console.log('ERR',slug,e.message.slice(0,100)); } }
 await b.close(); })();
