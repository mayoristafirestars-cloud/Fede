// PDF de estudios médicos a partir de estudios.json (lo escribe el médico).
const fs = require('fs');
const path = require('path');
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const D = path.resolve(__dirname, '..') + '/';
const P = JSON.parse(fs.readFileSync(D + 'estudios.json', 'utf8'));
const esc = (t) => String(t == null ? '' : t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const lista = (xs) => '<ul class="list">' + (xs || []).map((x) => `<li>${esc(x)}</li>`).join('') + '</ul>';
const PR = { 1: ['p1', 'Esta semana'], 2: ['p2', 'Este mes'], 3: ['p3', '3 meses'] };
const prio = (n) => { const [c, t] = PR[n] || PR[3]; return `<span class="prio ${c}">${n} · ${t}</span>`; };
const todos = (P.grupos || []).flatMap((g) => (g.estudios || []).map((e) => ({ ...e, grupo: g.nombre })));

let H = `<section class="page cover"><div class="band"><div class="eyebrow">Plan personal · Fede · Para llevar al médico</div>
<h1>${esc(P.titulo)}</h1><p>${esc(P.subtitulo)}</p></div>
<div class="grid2"><div class="box hot"><b class="t">Prioridad 1 · antes de seguir subiendo la intensidad</b><ul class="list">${todos.filter((e) => e.prioridad === 1).map((e) => `<li><span class="check"></span><b>${esc(e.nombre)}</b>${e.destraba ? ' — destraba: ' + esc(e.destraba) : ''}</li>`).join('')}</ul></div>
<div class="box soft"><b class="t">Por qué estos estudios</b>${lista(P.por_que)}</div></div>
<div class="box soft"><b class="t">Orden sugerido</b><ol class="list">${(P.orden_sugerido || []).map((x) => `<li>${esc(x)}</li>`).join('')}</ol></div></section>`;

for (const g of P.grupos || []) {
  H += `<section class="page"><div class="eyebrow">${esc(g.donde || '')}</div><h2>${esc(g.nombre)}</h2>
${g.preparacion_general ? `<div class="box hot" style="margin-bottom:8pt"><b class="t">Preparación</b>${esc(g.preparacion_general)}</div>` : ''}
<table class="est"><thead><tr><th>Estudio</th><th>Para qué (en tu caso)</th><th>Preparación</th><th>Prioridad</th></tr></thead><tbody>
${(g.estudios || []).sort((a, b) => (a.prioridad || 9) - (b.prioridad || 9)).map((e) => `<tr><td><span class="check"></span>${esc(e.nombre)}</td><td>${esc(e.para_que)}${e.destraba ? `<small>Destraba: ${esc(e.destraba)}</small>` : ''}</td><td>${esc(e.preparacion || '—')}</td><td class="c">${prio(e.prioridad)}</td></tr>`).join('')}
</tbody></table></section>`;
}

H += `<section class="page"><div class="eyebrow">En la consulta</div><h2>Qué pedirle al médico</h2>
<div class="box hot"><b class="t">Para leérselo tal cual</b><ul class="list">${(P.pedido_para_el_medico || []).map((x) => `<li><span class="check"></span>${esc(x)}</li>`).join('')}</ul></div>
<h3>Mientras tanto</h3>${lista(P.mientras_tanto)}
<p class="foot">${esc(P.aviso)}</p></section>`;

const html = `<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>${esc(P.titulo)}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Inter:wght@400;500;600;700&display=swap">
<style>${fs.readFileSync(__dirname + '/estilos.css', 'utf8')}</style></head><body>${H}</body></html>`;
fs.writeFileSync(D + 'estudios.html', html);
console.log('estudios', todos.length, 'prioridad 1:', todos.filter((e) => e.prioridad === 1).length);

(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await (await b.newContext({ ignoreHTTPSErrors: true })).newPage();
  await p.goto('file://' + D + 'estudios.html', { waitUntil: 'networkidle' });
  let ok = false;
  for (let i = 0; i < 10 && !ok; i++) {
    ok = await p.evaluate(async () => { await document.fonts.load('700 20px "Barlow Condensed"'); return document.fonts.check('700 20px "Barlow Condensed"'); });
    if (!ok) { await p.waitForTimeout(1500); await p.reload({ waitUntil: 'networkidle' }); }
  }
  console.log('fuente', ok);
  await p.pdf({ path: D + 'Plan-Fede-Estudios-Medicos.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  await p.setViewportSize({ width: 794, height: 1123 }); await p.emulateMedia({ media: 'print' });
  const secs = p.locator('section'); const k = await secs.count();
  for (let i = 0; i < k; i++) await secs.nth(i).screenshot({ path: D + 'sec' + i + '.png' });
  console.log('secciones', k);
  await b.close();
})();
