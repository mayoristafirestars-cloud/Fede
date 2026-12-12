const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + __dirname + '/cal.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: __dirname + '/../../../Plan-Fede-Calistenia-Militar.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  for (let i of [1]) { await p.setViewportSize({width: 794, height: 1123}); await p.screenshot({ path: __dirname + '/prev.png', fullPage: true }); }
  await b.close();
})();
