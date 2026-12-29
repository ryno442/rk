const { chromium } = require('playwright'); const T=JSON.parse(require('fs').readFileSync(process.argv[2])).filter(x=>x[0]==15841||x[0]==15816);
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1280,height:900} }); const errs=[]; p.on('pageerror',e=>errs.push(e.message.slice(0,150)));
 for (const [id,url] of T) { await p.goto(url+'?nc='+Date.now(),{waitUntil:'load',timeout:60000}); await p.waitForTimeout(800);
  const o=await p.evaluate(()=>{const f=[...document.querySelectorAll('form')].find(f=>f.querySelector('input[type=number],input[inputmode]')); if(!f) return 'no form';
   const box=f.closest('div')||f.parentElement; const before=box.parentElement.innerText.length;
   f.dispatchEvent(new Event('submit',{bubbles:true,cancelable:true})); f.querySelectorAll('input').forEach(i=>i.dispatchEvent(new Event('input',{bubbles:true})));
   return {fields:[...f.querySelectorAll('input,select')].map(i=>i.name+'='+i.value).join(' '), text:box.parentElement.innerText.replace(/\s+/g,' ').slice(-700)}});
  console.log(id,JSON.stringify(o),'errors:',errs.length?errs.join('|'):'none'); }
 await b.close(); })();
