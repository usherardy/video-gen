import { chromium } from 'playwright';
const b = await chromium.launch();
const out = {};
for (const [name, w, h] of [['desktop',1440,900],['mobile',430,932]]) {
  const p = await (await b.newContext({ viewport:{width:w,height:h}, deviceScaleFactor:2 })).newPage();
  try {
    await p.goto('https://decru.co', { waitUntil:'networkidle', timeout:45000 });
    await p.waitForTimeout(2500);
    await p.screenshot({ path:`assets/site-live/${name}-fold.png` });
    await p.screenshot({ path:`assets/site-live/${name}-full.png`, fullPage:true });
    if (name==='desktop') out.info = await p.evaluate(() => ({
      title: document.title,
      colors: [...new Set([...document.querySelectorAll('*')].flatMap(e=>{const s=getComputedStyle(e);return [s.color,s.backgroundColor]}))].slice(0,20),
      fonts: [...new Set([...document.querySelectorAll('*')].map(e=>getComputedStyle(e).fontFamily))].slice(0,10),
      text: document.body.innerText.replace(/\s+/g,' ').slice(0,1500),
      imgs: document.images.length,
    }));
  } catch(e){ out[name]='ERR '+e.message.split('\n')[0]; }
}
console.log(JSON.stringify(out,null,1));
await b.close();
