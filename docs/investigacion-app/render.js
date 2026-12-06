const fs = require('fs');
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const D = __dirname + '/';
const html = `<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>Composición corporal: la app</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Inter:wght@400;500;600;700&display=swap">
<style>${fs.readFileSync(D + 'estilos.css', 'utf8')}</style></head><body>${fs.readFileSync(D + 'cuerpo.html', 'utf8')}</body></html>`;
fs.writeFileSync(D + 'informe.html', html);
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await (await b.newContext({ ignoreHTTPSErrors: true })).newPage();
  await p.goto('file://' + D + 'informe.html', { waitUntil: 'networkidle' });
  let ok = false;
  for (let i = 0; i < 10 && !ok; i++) {
    ok = await p.evaluate(async () => { await document.fonts.load('700 20px "Barlow Condensed"'); return document.fonts.check('700 20px "Barlow Condensed"'); });
    if (!ok) { await p.waitForTimeout(1500); await p.reload({ waitUntil: 'networkidle' }); }
  }
  console.log('fuente', ok);
  await p.pdf({ path: D + 'Informe-App-Composicion-Corporal.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  await p.setViewportSize({ width: 794, height: 1123 }); await p.emulateMedia({ media: 'print' });
  const secs = p.locator('section'); const k = await secs.count();
  for (let i = 0; i < k; i++) await secs.nth(i).screenshot({ path: D + 'sec' + i + '.png' });
  console.log('secciones', k);
  await b.close();
})();
