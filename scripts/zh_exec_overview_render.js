// Render the executive overview HTML to PDF and report how well each fixed-size page fits its content.
// Usage: node scripts/zh_exec_overview_render.js <overview.html> <out.pdf>   (prints JSON fit report)
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const [, , htmlPath, outPath] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(htmlPath), { waitUntil: 'load', timeout: 0 });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMedia({ media: 'print' });
  await page.evaluate(() => window.fitPages());
  const fit = await page.evaluate(() => [...document.querySelectorAll('.pg')].map((p) => {
    const b = p.querySelector('.bd');
    if (!b) return { id: p.id, over: Math.max(0, p.scrollHeight - p.clientHeight), free: 0 };
    const kids = [...b.children];
    const cs = getComputedStyle(b);
    const box = b.getBoundingClientRect();
    const need = kids[kids.length - 1].getBoundingClientRect().bottom - box.top;
    const have = p.querySelector('.ft').getBoundingClientRect().top - box.top;
    const used = kids.reduce((s, k) => s + k.getBoundingClientRect().height, 0);
    let wide = 0;
    b.querySelectorAll('*').forEach((e) => { const o = e.getBoundingClientRect().right - b.getBoundingClientRect().right; if (o > wide) wide = o; });
    return { id: p.id.slice(2), over: Math.max(0, Math.round(need - have), Math.round(used - have), Math.round(wide)), free: Math.max(0, Math.round(have - used - 8 * kids.length)), zoom: b.style.zoom };
  }));
  await page.pdf({ path: outPath, preferCSSPageSize: true, printBackground: true, tagged: false, timeout: 0 });
  await browser.close();
  console.log(JSON.stringify(fit));
})().catch((e) => { console.error(e); process.exit(1); });
