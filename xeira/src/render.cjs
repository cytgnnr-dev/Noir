// usage: node render.js <html> <pdf>
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [,, src, out] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(src), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMedia({ media: 'print' });
  // overflow check: any content clipped inside a page body / opener / card?
  const problems = await page.evaluate(() => {
    const res = [];
    document.querySelectorAll('section.page').forEach((s, i) => {
      const b = s.querySelector('.body');
      if (b && b.scrollHeight > b.clientHeight + 1) res.push(`p${i + 1}: body overflow ${b.scrollHeight - b.clientHeight}px`);
      const pr = s.getBoundingClientRect();
      s.querySelectorAll('*').forEach(el => {
        const r = el.getBoundingClientRect();
        if (r.width && (r.bottom > pr.bottom + 0.5 || r.right > pr.right + 0.5)) res.push(`p${i + 1}: <${el.tagName.toLowerCase()} class="${el.className.baseVal ?? el.className}"> outside page`);
      });
      if (b) { const br = b.getBoundingClientRect();
        b.querySelectorAll('*').forEach(el => { const r = el.getBoundingClientRect();
          if (r.height && r.bottom > br.bottom + 1) res.push(`p${i + 1}: clipped <${el.tagName.toLowerCase()}> ${(el.textContent||'').slice(0,40)}`); }); }
      const ins = s.querySelector('.inside'), h = s.querySelector('.opener h1, .epi');
      if (ins) { const e = s.querySelector('.epi').getBoundingClientRect(); if (e.bottom > ins.getBoundingClientRect().top - 4) res.push(`p${i+1}: opener text collides with 'In this chapter'`); }
      const free = b ? b.clientHeight - b.scrollHeight : null;
      if (b) { // report fill ratio via last child bottom
        let maxB = 0; b.querySelectorAll('*').forEach(el => { const r = el.getBoundingClientRect(); if (r.height) maxB = Math.max(maxB, r.bottom); });
        const fill = (maxB - b.getBoundingClientRect().top) / b.clientHeight; res.push(`#fill p${i + 1}: ${(fill * 100).toFixed(0)}%`);
      }
    });
    return res;
  });
  console.log(problems.join('\n'));
  await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true, outline: true, tagged: true });
  await browser.close();
})();
