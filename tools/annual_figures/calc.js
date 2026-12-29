const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1280,height:900} }); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 await p.goto('https://ilhealthagents.com/insurance-news/employee-benefits-tax-savings-calculator/?nc='+Date.now(),{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(1500);
 await p.fill('#wages','60000'); await p.fill('#ret','3000'); await p.fill('#s125','3000'); await p.dispatchEvent('#wages','input'); await p.dispatchEvent('#wages','change');
 const btn = await p.$('form button, form input[type=submit]'); if (btn) await btn.click(); await p.waitForTimeout(800);
 const t = await p.evaluate(()=>{const f=document.querySelector('#wages').closest('form'); const box=f.parentElement; return box.innerText.replace(/\s+/g,' ').slice(0,1400)});
 console.log(t); console.log('errors:',errs); await b.close(); })();
