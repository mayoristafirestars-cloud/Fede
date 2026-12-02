// Genera el PDF del plan de 5 días a partir de plan.json (lo escribe el entrenador).
const fs = require('fs');
const path = require('path');
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const D = path.resolve(__dirname, '..') + '/';
const P = JSON.parse(fs.readFileSync(D + 'plan.json', 'utf8'));
const esc = (t) => String(t == null ? '' : t).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const r25 = (x) => Math.max(0, Math.round(x / 2.5) * 2.5);
const r2 = (x) => Math.max(2, Math.round(x / 2) * 2);
const fmt = (x) => (Math.round(x * 10) / 10).toString().replace('.', ',');
const e1 = (par) => (Array.isArray(par) && par[0]) ? par[0] * (1 + Math.min(Math.max(par[1] || 1, 1), 10) / 30) : null;
const M = P.marcas || {};
const MAX = { sq: e1(M.sq), bp: e1(M.bp), dl: e1(M.dl), ohp: e1(M.ohp) };
if (!MAX.dl && MAX.sq) MAX.dl = MAX.sq * 1.1;
if (!MAX.ohp && MAX.bp) MAX.ohp = MAX.bp * 0.62;
const N = P.semanas;
const semanas = Array.from({ length: N }, (_, i) => i + 1);
const bloques = []; for (let i = 0; i < N; i += 4) bloques.push(semanas.slice(i, i + 4));
const lista = (xs) => '<ul class="list">' + (xs || []).map((x) => Array.isArray(x) ? `<li><b>${esc(x[0])}</b> — ${esc(x[1])}</li>` : `<li>${esc(x)}</li>`).join('') + '</ul>';
const pctTxt = (p) => p == null ? '' : (Math.round(p * 1000) / 10).toString().replace('.', ',') + ' %';
const problemas = [];

function celda(ej, w) {
  if (ej.tipo === 'carga') {
    const sc = (P.esquemas[ej.esquema] || {})[String(w)];
    if (!sc) { problemas.push(`${ej.nombre}: esquema ${ej.esquema} sin semana ${w}`); return { kg: '—', det: '' }; }
    const [series, reps, pct] = sc;
    const max = MAX[ej.base];
    if (pct == null) return { kg: 'test', det: `${series} × ${reps}` };
    if (!max) { problemas.push(`${ej.nombre}: base ${ej.base} sin máximo`); return { kg: '—', det: `${series} × ${reps}` }; }
    let kg = max * (ej.factor || 1) * pct;
    kg = ej.mancuerna ? r2(kg / 2) : r25(kg);
    return { kg: fmt(kg) + ' kg' + (ej.mancuerna ? ' c/u' : ''), det: `${series} × ${reps} · ${pctTxt(pct)}` };
  }
  const t = (ej.fijo || {})[String(w)];
  if (t == null) problemas.push(`${ej.nombre}: sin dosis semana ${w}`);
  return { kg: '', det: t || '' };
}

let H = '';
H += `<section class="page cover"><div class="band"><div class="eyebrow">Plan personal · Fede · ${N} semanas · 5 días por semana</div>
<h1>${esc(P.titulo)}</h1><p>${esc(P.subtitulo)}</p></div>
<div class="grid2"><div class="box soft"><b class="t">Semana tipo</b>${(P.semana_tipo || []).map((d) => `<div><b>${esc(d.dia)}</b>${d.clave && d.clave !== '-' ? ' · Día ' + esc(d.clave) : ''} — ${esc(d.nombre)}</div>`).join('')}</div>
<div class="box soft"><b class="t">Lo que tuve en cuenta</b>${lista(P.contexto_leido)}</div></div>
<div class="box hot"><b class="t">Tus máximos estimados</b>Sentadilla ${MAX.sq ? fmt(r25(MAX.sq)) + ' kg' : '—'} · Banca ${MAX.bp ? fmt(r25(MAX.bp)) + ' kg' : '—'} · Peso muerto ${MAX.dl ? fmt(r25(MAX.dl)) + ' kg' : '—'} · Press militar ${MAX.ohp ? fmt(r25(MAX.ohp)) + ' kg' : '—'}${M.pc ? ' · Peso corporal ' + M.pc + ' kg' : ''}${M.notas ? '<br><span class="muted">' + esc(M.notas) + '</span>' : ''}</div></section>`;

H += `<section class="page"><div class="eyebrow">Antes de empezar</div><h2>Cómo funciona</h2>${lista(P.principios)}
<h3>Escala de cargas por semana</h3><div class="tw"><table><thead><tr><th>Esquema</th>${semanas.map((w) => `<th>S${w}</th>`).join('')}</tr></thead><tbody>
${Object.entries(P.esquemas).map(([k, v]) => `<tr><td>${esc(k.replace(/_/g, ' '))}</td>${semanas.map((w) => { const s = v[String(w)]; return `<td>${s ? s[0] + '×' + s[1] + '<small>' + (s[2] != null ? pctTxt(s[2]) : 'test') + '</small>' : '—'}</td>`; }).join('')}</tr>`).join('')}
</tbody></table></div>
<p class="foot">Kilo de cada ejercicio = porcentaje × tu máximo estimado (máximo = peso × (1 + reps ÷ 30)), redondeado a 2,5 kg; en mancuernas, 2 kg por mano.</p>
<h3>Reglas de ajuste</h3>${lista(P.reglas_ajuste)}
<div class="grid2" style="margin-top:8pt"><div class="box soft"><b class="t">Fuera del gym</b>${lista(P.fuera_del_gym)}</div>${(P.coordinacion || []).length ? `<div class="box soft"><b class="t">Coordinación con tu equipo</b>${lista(P.coordinacion)}</div>` : ''}</div></section>`;

for (const d of P.dias) {
  H += `<section class="page"><div class="eyebrow">${esc(d.dia)} · Día ${esc(d.clave)} · ${esc(d.foco)}${d.duracion_min ? ' · ' + d.duracion_min + ' min' : ''}</div><h2>${esc(d.nombre)}</h2>
<div class="grid3"><div class="box soft"><b class="t">Calentamiento</b>${lista(d.calentamiento)}</div><div class="box soft"><b class="t">Movilidad</b>${lista(d.movilidad)}</div><div class="box soft"><b class="t">Activación</b>${lista(d.activacion)}</div></div>`;
  for (const ws of bloques) {
    H += `<h3>Semanas ${ws[0]}–${ws[ws.length - 1]}</h3><table><thead><tr><th>Ejercicio</th>${ws.map((w) => `<th>Sem ${w}</th>`).join('')}</tr></thead><tbody>`;
    d.ejercicios.forEach((ej, i) => {
      H += `<tr class="${i === 0 && ej.tipo === 'carga' ? 'main' : ''}"><td><b>${esc(ej.nombre)}</b>${ej.descanso ? '<small>descanso ' + esc(ej.descanso) + '</small>' : ''}</td>` +
        ws.map((w) => { const c = celda(ej, w); return `<td class="k">${esc(c.kg)}<small>${esc(c.det)}</small></td>`; }).join('') + '</tr>';
    });
    if (d.final) H += `<tr class="fin"><td><b>Final</b></td>${ws.map((w) => `<td><small>${esc(d.final[String(w)] || '')}</small></td>`).join('')}</tr>`;
    H += '</tbody></table>';
  }
  const notas = d.ejercicios.filter((e) => e.nota);
  if (notas.length) H += `<h3>Claves de técnica</h3>${lista(notas.map((e) => [e.nombre, e.nota]))}`;
  H += `<div class="box soft" style="margin-top:6pt"><b class="t">Vuelta a la calma</b>${lista(d.calma)}</div></section>`;
}

const cols = [0, 4, 8, N].filter((v, i, a) => a.indexOf(v) === i);
H += `<section class="page"><div class="eyebrow">Seguimiento</div><h2>Registro</h2><table><thead><tr><th>Medida</th>${cols.map((w) => `<th>Semana ${w}</th>`).join('')}</tr></thead><tbody>
${['Peso corporal (kg)', 'Cintura en el ombligo (cm)', 'Sentadilla (kg × reps)', 'Banca (kg × reps)', 'Peso muerto (kg × reps)', 'Press militar (kg × reps)', 'Pasos promedio por día', 'Horas de sueño promedio'].map((r) => `<tr><td>${r}</td>${cols.map(() => '<td class="blank"></td>').join('')}</tr>`).join('')}
</tbody></table><p class="foot">Pesate todos los días en ayunas y anotá el promedio de la semana. Medí la cintura una vez por semana, siempre igual.</p></section>`;

const html = `<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><title>${esc(P.titulo)}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Inter:wght@400;500;600;700&display=swap">
<style>${fs.readFileSync(__dirname + '/estilos.css', 'utf8')}</style></head><body>${H}</body></html>`;
fs.writeFileSync(D + 'plan.html', html);
if (problemas.length) console.log('PROBLEMAS:\n' + [...new Set(problemas)].join('\n'));

(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const p = await (await b.newContext({ ignoreHTTPSErrors: true })).newPage();
  await p.goto('file://' + D + 'plan.html', { waitUntil: 'networkidle' });
  let ok = false;
  for (let i = 0; i < 10 && !ok; i++) {
    ok = await p.evaluate(async () => { await document.fonts.load('700 20px "Barlow Condensed"'); return document.fonts.check('700 20px "Barlow Condensed"'); });
    if (!ok) { await p.waitForTimeout(1500); await p.reload({ waitUntil: 'networkidle' }); }
  }
  console.log('fuente', ok);
  await p.pdf({ path: D + 'Plan-Fede-5-dias-Quema-de-grasa.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  await p.setViewportSize({ width: 794, height: 1123 }); await p.emulateMedia({ media: 'print' });
  const secs = p.locator('section'); const n = await secs.count();
  for (let i = 0; i < n; i++) await secs.nth(i).screenshot({ path: D + 'sec' + i + '.png' });
  console.log('secciones', n);
  await b.close();
})();
