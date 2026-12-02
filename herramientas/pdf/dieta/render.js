// PDF de la dieta a partir de dieta.json (lo escribe el nutricionista).
const fs = require('fs');
const path = require('path');
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const D = path.resolve(__dirname, '..') + '/';
const P = JSON.parse(fs.readFileSync(D + 'dieta.json', 'utf8'));
const esc = (t) => String(t == null ? '' : t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const n = (x) => (x == null || x === '' ? '—' : Math.round(Number(x)).toLocaleString('es-AR'));
const lista = (xs) => '<ul class="list">' + (xs || []).map((x) => Array.isArray(x) ? `<li><b>${esc(x[0])}</b> — ${esc(x[1])}</li>` : `<li>${esc(x)}</li>`).join('') + '</ul>';
const O = P.objetivos || {};
const avisos = [];

let H = `<section class="page cover"><div class="band"><div class="eyebrow">Plan personal · Fede · Desde el lunes 16/11</div>
<h1>${esc(P.titulo)}</h1><p>${esc(P.subtitulo)}</p></div>
<div class="grid2"><div class="box hot"><b class="t">Objetivos diarios</b>
<div class="macros" style="margin-top:4pt">
<div class="macro hot"><b>${n(O.kcal_entreno)}</b><span>kcal día gym</span></div>
<div class="macro hot"><b>${n(O.kcal_descanso)}</b><span>kcal domingo</span></div>
<div class="macro"><b>${n(O.proteina_g)} g</b><span>proteína</span></div>
<div class="macro"><b>${n(O.carbos_g_entreno)} g</b><span>carbos gym</span></div>
<div class="macro"><b>${n(O.carbos_g_descanso)} g</b><span>carbos dom.</span></div>
<div class="macro"><b>${n(O.grasas_g)} g</b><span>grasas</span></div></div>
<p style="margin-top:8pt"><b>Ritmo esperado:</b> ${esc(O.ritmo_esperado)}</p><p><b>Control:</b> ${esc(O.control)}</p></div>
<div class="box soft"><b class="t">Lo que tuve en cuenta</b>${lista(P.contexto_leido)}</div></div>
<div class="box soft"><b class="t">La semana</b>${(P.dias || []).map((d) => `<div><b>${esc(d.dia)}</b> — ${esc(d.tipo)} · ${n(d.kcal)} kcal · ${n(d.prot)} g proteína</div>`).join('')}</div></section>`;

H += `<section class="page"><div class="eyebrow">Antes de empezar</div><h2>Cómo funciona</h2>${lista(P.principios)}
<h3>Reglas estrictas</h3>${lista(P.reglas_estrictas)}
<div class="grid2" style="margin-top:8pt"><div class="box soft"><b class="t">Hidratación</b>${lista(P.hidratacion)}</div>
<div class="box soft"><b class="t">Suplementos</b>${lista(P.suplementos)}</div></div></section>`;

for (const d of P.dias || []) {
  const sk = (d.comidas || []).reduce((a, c) => a + (Number(c.kcal) || 0), 0);
  const sp = (d.comidas || []).reduce((a, c) => a + (Number(c.prot) || 0), 0);
  if (d.kcal && Math.abs(sk - d.kcal) > 60) avisos.push(`${d.dia}: comidas suman ${sk} kcal y el total dice ${d.kcal}`);
  if (d.prot && Math.abs(sp - d.prot) > 8) avisos.push(`${d.dia}: comidas suman ${sp} g prot y el total dice ${d.prot}`);
  H += `<section class="page"><div class="dia-head"><div><div class="eyebrow">${esc(d.tipo)}</div><h2>${esc(d.dia)}</h2></div>
<div class="macros"><div class="macro hot"><b>${n(d.kcal)}</b><span>kcal</span></div><div class="macro"><b>${n(d.prot)} g</b><span>proteína</span></div>
<div class="macro"><b>${n(d.carb)} g</b><span>carbos</span></div><div class="macro"><b>${n(d.grasa)} g</b><span>grasas</span></div></div></div>
<table class="comidas"><thead><tr><th>Hora</th><th>Comida</th><th>Qué y cuánto</th><th style="text-align:right">kcal · prot</th></tr></thead><tbody>
${(d.comidas || []).map((c) => `<tr><td class="h">${esc(c.hora)}</td><td class="n">${esc(c.nombre)}</td><td><ul>${(c.items || []).map((i) => `<li><b>${esc(i[0])}</b> ${esc(i[1])}</li>`).join('')}</ul>${c.nota ? `<small class="muted">${esc(c.nota)}</small>` : ''}</td><td class="q">${n(c.kcal)} kcal<br><small>${n(c.prot)} g prot</small></td></tr>`).join('')}
</tbody></table></section>`;
}

H += `<section class="page"><div class="eyebrow">Para el súper</div><h2>Lista de compras semanal</h2><div class="grid-compras">
${(P.lista_compras || []).map((g) => `<div class="box soft"><b class="t">${esc(g.categoria)}</b>${lista(g.items)}</div>`).join('')}</div>
<h3>Intercambios</h3><table><thead><tr><th>Si no tenés</th><th>Usá</th></tr></thead><tbody>${(P.intercambios || []).map((x) => `<tr><td>${esc(x[0])}</td><td>${esc(x[1])}</td></tr>`).join('')}</tbody></table>
${(P.coordinacion || []).length ? `<div class="box soft" style="margin-top:8pt"><b class="t">Coordinación con tu equipo</b>${lista(P.coordinacion)}</div>` : ''}
<p class="foot">Pesá los alimentos con balanza de cocina, en el estado que indica cada uno (crudo o cocido). Pesate todos los días en ayunas y mirá el promedio semanal.</p></section>`;

const html = `<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>${esc(P.titulo)}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Inter:wght@400;500;600;700&display=swap">
<style>${fs.readFileSync(__dirname + '/estilos.css', 'utf8')}</style></head><body>${H}</body></html>`;
fs.writeFileSync(D + 'dieta.html', html);
if (avisos.length) console.log('AVISOS:\n' + avisos.join('\n'));

(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await (await b.newContext({ ignoreHTTPSErrors: true })).newPage();
  await p.goto('file://' + D + 'dieta.html', { waitUntil: 'networkidle' });
  let ok = false;
  for (let i = 0; i < 10 && !ok; i++) {
    ok = await p.evaluate(async () => { await document.fonts.load('700 20px "Barlow Condensed"'); return document.fonts.check('700 20px "Barlow Condensed"'); });
    if (!ok) { await p.waitForTimeout(1500); await p.reload({ waitUntil: 'networkidle' }); }
  }
  console.log('fuente', ok);
  await p.pdf({ path: D + 'Plan-Fede-Dieta-Estricta.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  await p.setViewportSize({ width: 794, height: 1123 }); await p.emulateMedia({ media: 'print' });
  const secs = p.locator('section'); const k = await secs.count();
  for (let i = 0; i < k; i++) await secs.nth(i).screenshot({ path: D + 'sec' + i + '.png' });
  console.log('secciones', k);
  await b.close();
})();
