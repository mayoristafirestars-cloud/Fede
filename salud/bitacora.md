# Bitácora

> Diario general + registro de cambios que hacen los agentes.
> Entradas nuevas arriba.

## Formato
```
## YYYY-MM-DD
**Autor:** @agente (o yo)
**Qué:** cambio hecho / observación
**Por qué:** razón
**Impacto:** qué archivos se tocaron
```

## 2026-12-02 (lista completa y priorizada de estudios)
**Autor:** @medico
**Qué:** Fede pidió "los estudios que me tengo que hacer". Se armó la lista completa en 3 prioridades. Prioridad 1 (esta semana): consulta con clínico, TA domiciliaria 7 días, ECG + cardiólogo, ergometría máxima y laboratorio base en una sola extracción (hemograma, glucemia, insulina + HOMA-IR, HbA1c, lipidograma, función renal, orina, hepatograma, ionograma + magnesio, TSH + T4L, 25-OH D, ácido úrico). Prioridad 2 (este mes): laboratorio complementario (ferritina, Chagas, ApoB, Lp(a), PCR-us, testosterona), ecografía abdominal, DXA, poligrafía/polisomnografía, dermatólogo, y ecocardiograma, Holter o MAPA si el cardiólogo lo indica. Prioridad 3: colon, urología + PSA, oftalmología, odontología, serologías, vacunas y control de laboratorio a las 8-12 semanas. Los 4 suplementos no se empiezan hasta después de la extracción y el visto bueno del médico; el whey sigue.
**Por qué:** 7 meses sin ningún estudio, entrenamiento de 6 días con tope de FC autoimpuesto, riesgo cardiovascular y metabólico alto, 4 suplementos pendientes de validar y despertares de 3-4 am sostenidos. Plazo: ECG + cardiología antes del 14/12 (arranca la S5; sin ECG no se pasa de la S3).
**Impacto:** `salud/agenda.md` (nueva sección), `salud/bitacora/2026-12-02-medico.md`, `estudios.json` del scratchpad. Sin cambios en `perfil.md`, `lesiones.md` ni `suplementacion.md`. Guía informativa: la decisión final es del médico presencial.

---

## 2026-12-02 (dieta agresiva hacia el 10 % de grasa)
**Autor:** @nutricionista
**Qué:** Fede quiere llegar a 10 % de grasa (hoy ~30 % estimado, sin pesaje desde abril) y pidió "la dieta precisa y agresiva". Déficit de ~820 a ~985 kcal/día (promedio semanal 2.140 a 1.973 kcal; ~0,9 % del peso por semana). Ciclado de carbohidratos: altos martes, viernes y sábado; medios lunes y jueves; bajos miércoles; mínimos domingo. Totales (kcal / P): lun 1.959 / 208; mar 2.110 / 205; mié 1.816 / 210; jue 1.961 / 212; vie 2.106 / 208; sáb 2.117 / 207; dom 1.745 / 206 (antes 2.186 / 2.186 / 2.167 / 2.176 / 2.174 / 2.196 y 1.892 kcal). Menos grasa añadida (aceite 95 a 55 ml por semana, maní de la merienda-cena de 20 a 10 g, sin palta), sin papa en el almuerzo de lunes y jueves, más verdura (ensalada 300 g, zapallitos y brócoli 250 g), más proteína magra, cero extras y sin comida libre las 8 semanas. Se mantiene todo lo que Fede eligió (horarios, mini, huevos con tope de 3 yemas, pasta de maní, zapallo en freidora, sin cena, máximo 5 tomas, suplementos con su estado). Reglas de ajuste por peso promedio semanal y cintura (-100 kcal si baja menos de 0,4 kg/semana, +150 kcal si baja más de 1,2 kg/semana o hay señales), pisos (promedio semanal 1.900 kcal, ningún día de menos de 1.700, grasas 45 g, carbohidratos 100 g, proteína 190 g) y pausa de 7 días a mantenimiento (+715 kcal/día) como máximo cada 6 semanas, la primera del 04 al 10/01/2027 (descarga S8).
**Por qué:** meta explícita de Fede; el déficit no se lleva más abajo porque con 6 días de fuerza, bici diaria, 5-6 h de sueño, ECG y análisis pendientes y gasto estimado, más recorte pondría en riesgo músculo, rendimiento y adherencia. El 10 % (~81 kg) es una meta de septiembre a noviembre de 2027; a 8 semanas se esperan -7 a -9 kg.
**Impacto:** `salud/dieta-actual.md`, `salud/bitacora/2026-12-02-nutricionista.md`, `dieta.json` del scratchpad. El bot (`dieta_actual.json`) debe reemplazarse por el nuevo JSON. Pendiente: ECG, tensión y análisis (idealmente antes del 21/12); si el médico no avala el ritmo se vuelve a la dieta del 16/11. Adherencia marcada en 0 % desde el 16/11: sin marcar comidas ni pesarse no se puede ajustar.

---

## 2026-11-19 (2.º ajuste: despertar 06:00, desayuno liviano + segundo desayuno, suplementos)
**Autor:** @nutricionista
**Qué:** Fede se levanta a las 06:00 y pidió un desayuno liviano al levantarse y otro en el negocio, más todos los suplementos. Lun-jue: mini 06:00 (199 kcal, igual) y comida de huevos como segundo desayuno a las 09:00 en tupper; almuerzo 12:30 y merienda-cena 17:30 sin cambios. Viernes: desayuno liviano 06:00 (122 kcal, P 16), segundo desayuno 09:30 (402, P 28), almuerzo + pre-entreno 12:15 (la mini se fusiona con el almuerzo: 675, P 51), post-entreno 15:35 y merienda-cena 18:30 (5 tomas). Sábado: mini 07:00. Domingo: desayuno partido en 07:00 (152, P 24) y 10:00 (234, P 12), 4 tomas. Totales por día sin cambios (lun-sáb ~2.181 kcal / ~205 g P; dom 1.892 / 197). Suplementos dentro de la comida: whey 15 g (vie 20 g) y creatina 5 g con el shake, omega-3 1 g de EPA+DHA y vitamina D3 2.000 UI con el almuerzo, magnesio 300 mg con la merienda-cena. Omega-3 baja de 2-3 g a 1 g y D3 queda en 2.000 UI fija (antecedente paterno de arritmia, ECG y 25-OH D pendientes). Whey OK; creatina, omega-3, D3 y magnesio: validar con el médico antes. No se agregan psyllium, electrolitos, cafeína en cápsulas ni multivitamínico.
**Por qué:** pedido de Fede; más digestión antes del gym (mini 1 h antes) y suplementos asociados a una comida para que no se olviden, con dosis conservadoras hasta tener análisis.
**Impacto:** `salud/dieta-actual.md`, `salud/suplementacion.md`, `salud/bitacora/2026-11-19-nutricionista.md`, `dieta.json` del scratchpad. El bot debe actualizar horarios y los items de suplementos. Pendiente: una consulta médica para validar los 4 suplementos, 25-OH D, lipidograma, función renal, ECG y tensión.

---

## 2026-11-19 (ajuste: sin cena, merienda-cena adelantada)
**Autor:** @nutricionista
**Qué:** Pedido de Fede: "quiero dejar de cenar, pero sin perder la energía de entrenamiento". Se elimina la comida 4 (cena 19:30) y sus kcal se adelantan: la merienda post-bici (15:15) pasa a una merienda-cena a las 17:30 (viernes 18:30, después del post-entreno de las 15:35) con proteína real y verdura (merluza, salmón, pollo o peceto) más lo que ya tenía la merienda (yogur 300 g, maní 20 g, banana, 2 galletas) y chía y magnesio; el almuerzo suma el yogur de postre y un carbohidrato de la cena (papa, boniato o zapallo). Totales por día sin cambios: lun 2.186 kcal / P 207; mar 2.186 / 204; mié 2.167 / 205; jue 2.176 / 206; vie 2.174 / 204; sáb 2.196 / 207; dom 1.892 / 197. Mini, comida 1 de huevos, carbohidratos alrededor del gym y la bici y tope de 3 yemas, intactos. Después de la merienda-cena: solo agua o infusiones sin cafeína. Opción nocturna opcional (solo con hambre real o despertar a las 3 am con hambre): 150 g del lácteo de la merienda-cena con chía y magnesio a las 20:30, que no suma kcal porque es la misma comida partida en dos (no hay opción el viernes). Lista de compras sin cambios salvo infusiones; intercambios y reglas actualizados. Detalle por día en `salud/bitacora/2026-11-19-nutricionista.md`.
**Por qué:** adherencia y sueño sin perder energía de entreno: adelantar mantiene el déficit planeado y los carbohidratos pegados al gym y la bici; con sueño de 5-6 h y despertares a las 3-4 am se deja una salida mínima para el hambre real.
**Impacto:** `salud/dieta-actual.md`, `salud/bitacora/2026-11-19-nutricionista.md`, `dieta.json` del scratchpad. El bot (`dieta_actual.json`) debe reemplazarse por el nuevo JSON: desaparece el recordatorio de la cena de las 19:00 y aparece la merienda-cena. Pendiente: consulta al médico por los despertares de madrugada (descartar apnea) y por función renal con 75-90 g de proteína por toma.

---

## 2026-11-18 (ajuste: mini con maní + comida 1 de huevos)
**Autor:** @nutricionista
**Qué:** Mini pre-entreno pasa a banana 80 g + 2 galletas de arroz + 10 g de pasta de maní + café (199 kcal, 5 g P; también el viernes 13:20). La comida 1 post-entreno (lun-jue y sáb) deja el bowl de avena/whey/maní y pasa a huevos cocinados la noche anterior: tortilla de espinaca y boniato (lun), omelette de champiñones, morrón y papa (mar y jue), huevos duros con boniato y tomate (mié y sáb), todas con 2 huevos enteros + 3 claras + whey 15 g y creatina (400-422 kcal, 39-42 g P). Viernes: post-entreno 15:35 pasa a tortilla en tupper + shake de whey 20 g (442 kcal, 47 g P) y el desayuno cambia el huevo duro por 2 claras. Martes: cena con salmón 120 g, boniato 160 g y 3 claras para compensar grasa. Tope provisorio de yemas: 3 por día y unas 15 por semana (2 por día en la mayoría). Totales: lun 2.186 kcal / P 207; mar 2.186 / 204; mié 2.167 / 205; jue 2.176 / 206; vie 2.174 / 204; sáb 2.196 / 207; dom 1.892 / 197 sin cambios. Promedio lun-sáb 2.181 kcal y 205 g P. Lista de compras e intercambios actualizados (huevos, claras, espinaca, champiñones, boniato; avena solo el viernes).
**Por qué:** pedido de Fede: no quiere otro desayuno de avena después del gym, quiere mantener el pre-entreno que le gusta y no le cae pesado (con maní) y comer algo con huevos que deja listo antes de salir. Se sostienen kcal y proteína; sin lipidograma se limita la yema.
**Impacto:** `salud/dieta-actual.md`, `salud/bitacora/2026-11-18-nutricionista.md`, `dieta.json` del scratchpad. El bot (`recordatorios_plan_fede.py` y `dieta_actual.json`) debe actualizar la mini (199 kcal, 5 g P), la comida 1 y las kcal/proteína del viernes y de la cena del martes. Pendiente: lipidograma y consulta al médico por el tope de yemas.

---

## 2026-11-16 (ajuste: 4 comidas + mini)
**Autor:** @nutricionista
**Qué:** Dieta simplificada: de unas 10 tomas a 4 comidas grandes + 1 mini (lun-jue: mini 06:30, post-entreno 08:30, almuerzo 12:30, merienda post-bici 15:15, cena 19:30; viernes, sábado y domingo con horarios propios; domingo sin mini). Se agrega pasta de maní 100 % maní pesada (20 g en la comida 1 y 20 g en la comida 3). El arroz se reemplaza por zapallo anco en freidora de aire (400 g crudos en almuerzo de lunes y sábado, 300 g en cena de miércoles y viernes, 200 °C, 15-20 min, 3 ml de aceite en spray). El snack de las 21:30 queda como postre de la cena. Kcal: lun-sáb 2.185 en promedio (antes 2.170), domingo 1.892 (antes 1.926); proteína ~204 g; carbohidratos ~215 g; grasas ~62 g. Lista de compras e intercambios actualizados (sin arroz, con pasta de maní y zapallo).
**Por qué:** pedido de Fede: pasta de maní, zapallo en la freidora en vez de arroz y menos comidas ("me vas a volver loco"). Menos tomas facilita marcar todo en el bot.
**Impacto:** `salud/dieta-actual.md`, `salud/bitacora/2026-11-16-nutricionista.md`, `dieta.json` del scratchpad. El bot (`recordatorios_plan_fede.py`) debe pasar a 5 tomas marcables y actualizar OBJETIVO_KCAL (2185 / 1890) y OBJETIVO_PROT (204 / 197).

---

## 2026-11-16
**Autor:** @nutricionista
**Qué:** Dieta nueva de definición estricta (8 semanas). Lunes a sábado ~2.170 kcal (P ~205 g, C ~200 g, G ~64 g); domingo 1.926 kcal (P 199 g, C 116 g, G 77 g). 8 tomas con gramos exactos, galletas de arroz solo peri-entreno y peri-bici (pre-bici 13:30, bici Z2 14:00, post-bici 15:15). Viernes sin bici por el gym de las 14:00; miércoles bici corta; domingo caminata o bici. Alcohol 0, sin comida libre semanas 1-4. Ritmo esperado de 0,6 a 0,8 kg/semana desde la semana 2. La dieta Paleo + lácteos anterior queda en `dieta-actual-anterior.md`.
**Por qué:** pedido de Fede de dieta estricta para bajar bastante, con rutina de 6 días y bici diaria. Resuelve la discrepancia bot 1.800 kcal / 190 g vs dieta 2.250 kcal / 200 g: 1.800 era un déficit de ~1.200 kcal con este volumen y 2.250 estaba calculada para 4 días. Pendientes: pesaje inicial (último dato 105 kg del 17/04), ECG, análisis y validación médica del déficit y de los suplementos; el bot muestra 0 % de adherencia marcada.
**Impacto:** `salud/dieta-actual.md`, `salud/dieta-actual-anterior.md`, `salud/bitacora/2026-11-16.md`. El bot (`recordatorios_plan_fede.py`) debe actualizar OBJETIVO_KCAL/OBJETIVO_PROT y las comidas.

---

## 2026-11-13
**Autor:** @entrenador-fisico
**Qué:** Rutina pasa a 6 días/semana (pedido de Fede). El miércoles, antes Z2 de 60 min, es ahora la sesión F: brazos, deltoide lateral/posterior, core antiextensión/antirrotación, farmer carry liviano, cuello y antebrazos, más Z2 de 30-35 min; sin básicos ni carga axial, RIR 1-2. Se bajan a 3 rondas la superserie fondos + face pull del lunes y laterales + martillo del jueves (sin dropsets en hombro) para no pasar el volumen semanal. Regla nueva de autorregulación para 6 días (con poco sueño o agujetas fuertes se saca primero el miércoles, luego el sábado). Deloads en S4 y S8 también en F.
**Por qué:** "la idea del entrenamiento es hacerlo 6 días a la semana". El miércoles queda entre sentadilla y press militar/dominadas, por eso suma sin competir con los básicos. Restricciones médicas intactas (FC ≤121, picos ≤131, sin HIIT/1RM, RIR ≥1).
**Impacto:** `salud/rutina-actual.md`, `salud/bitacora/2026-11-13.md`, `plan.json` del scratchpad. Se pide al médico validar 6 días/semana y al nutricionista revisar kcal por el día extra.

---

## 2026-11-13
**Autor:** @entrenador-fisico
**Qué:** Rutina de 5 días endurecida (versión dura): 5 series en los básicos, back-off en banca y sentadilla, rest-pause/dropsets/tempo en aislados seguros, farmer y suitcase carry más pesados, más Z2 (miércoles 60 min, 11.000 pasos) y más volumen de estaciones el sábado. Agrega "Fase 2 – desbloqueo con ECG aprobado" (sin programar). Mismas 8 semanas, deloads en S4 y S8.
**Por qué:** Pedido de Fede de más intensidad. Se endurece dentro de los límites médicos (FC ≤121 lpm, picos ≤131, sin HIIT/1RM, RIR ≥1 en básicos) hasta tener el ECG; la dureza viene de lo muscular y el volumen, no del pulso.
**Impacto:** `salud/rutina-actual.md`, `salud/bitacora/2026-11-13.md`, `plan.json` del scratchpad. Sin ECG no se pasa de S3; nutricionista debe revisar kcal por el volumen nuevo.

---

## 2026-11-11
**Autor:** @entrenador-fisico
**Qué:** Nueva rutina de 5 días / 8 semanas (lunes torso, martes pierna, jueves torso, viernes pierna, sábado Hyrox base), desde el 16/11/2026, con calentamiento, activación y vuelta a la calma específicos por día.
**Por qué:** Pedido de Fede para bajar % de grasa con pesos variables y progresión proyectada; marcas nuevas (sentadilla 140x2, banca 80x5) que superan el bloque anterior. Se respetan FC ≤121 lpm, sin HIIT/1RM y el déficit calórico.
**Impacto:** `salud/rutina-actual.md`, `salud/bitacora/2026-11-11.md`. Pide al médico ECG antes de la S3 y al nutricionista alinear kcal (bot 1.800 vs dieta 2.250).

---

## 2026-09-11
**Autor:** @entrenador-fisico
**Qué:** Rediseño completo de la selección de ejercicios del bloque de fuerza a pedido explícito de Fede: "que el entrenamiento sea con cadena de movimientos, no músculos aislados". Se mantiene el split Torso-Pierna A/B (Superior A lunes, Inferior A martes, Superior B jueves, Inferior B viernes), la periodización de 12 semanas (Adaptación/Acumulación/Intensificación con deload en semanas 4/8/12) y todas las restricciones cardiovasculares vigentes (FC ≤121 lpm, sin HIIT/complexes, RIR nunca 0, exhalar en el esfuerzo). Lo que cambia es **qué ejercicios llenan cada slot**: se reorganiza cada sesión por patrones de movimiento fundamentales (empuje horizontal/vertical, tracción horizontal/vertical, sentadilla, bisagra, locomoción, loaded carry, anti-rotación, integrado full-body) con ejercicios multi-articulares.
**Qué sale:** todo el aislamiento puro — curl bíceps, curl martillo, extensión de tríceps, elevaciones laterales, curl femoral en máquina, elevación de talones (gemelo/soleo). El face pull se mueve del cuerpo principal al calentamiento de torso (activación de manguito rotador vía band pull-apart), conservando su función de profilaxis de hombro sin ocupar un slot de ejercicio principal.
**Qué entra:** farmer walk, suitcase carry y waiter carry (loaded carries), zancada caminando con mancuernas (locomoción), landmine press y push press ligero (empuje vertical integrado), kettlebell swing ruso en series cortas con descanso amplio (bisagra explosiva controlada, sin sostener FC alta — no es un complex, es una serie tradicional más), Turkish get-up progresivo/regresivo (integrado full-body, técnica ante todo, sin peso en mes 1), pallof press (anti-rotación). Press banca, remo, jalón, RDL, trap bar deadlift, goblet squat, zancada búlgara e hip thrust se mantienen (ya eran multi-articulares).
**Por qué:** el pedido de Fede se interpreta como movement pattern training / entrenamiento funcional por patrones (Cook, Boyle), no como "complexes" (que ya se descartó en agosto por sostener FC elevada de forma continua contra la restricción de 121 lpm — se aclara la distinción en el propio documento para que no se confundan ambos conceptos a futuro). Racional: mayor transferencia funcional real a la vida diaria (relevante para el objetivo de healthspan), mejor relación estímulo/costo articular con obesidad grado II, evidencia de bajo riesgo biomecánico en loaded carries (McGill & Marshall 2012) y en trabajo anti-rotación/TGU para prevención de lumbalgia (McGill 2015). No se sube volumen ni intensidad de partida respecto al bloque de agosto — se arranca de nuevo en fase de Adaptación (RIR 3-4) dado el contexto actual de sueño reducido (despertar precoz ~3am, ~5h efectivas, ver `estado-animo.md` 2026-09-09): con recuperación comprometida no corresponde subir exigencia en ningún frente, solo cambiar la naturaleza del estímulo.
**Impacto:** `salud/rutina-actual.md` reescrito completo. Sin cambios en `dieta-actual.md` (horarios de entreno no se modifican, volumen total similar). Pendiente: actualizar los 4 recordatorios de rutina completa en `recordatorios_plan_fede.py` (Lun 06:30, Mar 06:30, Jue 06:30, Vie 13:30) con la nueva lista de ejercicios — no editado directamente, se listan los textos nuevos para que el dueño del repo los aplique.
**Próximo paso:** primera revisión en semana 4 (≈12 de octubre 2026) — evaluar si los patrones nuevos (carries, swing, TGU) se consolidaron técnicamente, si la FC se mantuvo controlada en el swing, y si el sueño mejoró lo suficiente como para avanzar a mes 2 (Acumulación) sin ajustes.

---

## 2026-09-09
**Autor:** @psicologo
**Qué:** Fede reporta despertar precoz: se acuesta 22h, duerme bien, se despierta ~3am (5h totales) y no logra retomar el sueño. Se arma protocolo de manejo para esa misma noche (brain dump pre-sueño, regla de "3 noes" al despertar, respiración 4-7-8, regla de los 20 min si no vuelve a dormir) + ajustes estructurales de la semana (bajar arousal nocturno, anclaje horario fijo, no subir exigencia en gym/negocio mientras está con los hijos).
**Por qué:** Coincidencia de 3 factores en simultáneo — semana 2 de cambio grande de rutina de gym (arranca arousal nocturno típico de las primeras 2-3 semanas), semana con los hijos (cambio logístico/emocional aunque sea deseado), y corte reciente de alcohol sin reemplazo aún consolidado de la función de "apagador" nocturno que cumplía. Se suma que la adherencia real al journal 21:00 y meditación 21:45 del bot no está confirmada — si no se están haciendo, se perdió la única herramienta de descarga cognitiva pre-sueño ya diseñada. No hay reporte espontáneo de ánimo bajo ni pérdida de interés — se marca para vigilar, no se asume cuadro depresivo.
**Alertas levantadas:** se pide a @medico sumar perfil tiroideo si el patrón persiste 1-2 semanas o se suma fatiga diurna/aumento de peso/intolerancia al frío (el hipotiroidismo puede imitar bajón anímico y alterar sueño). Se marca además que sigue pendiente el screening completo (ECG/análisis) desde abril — sin eso, cualquier síntoma físico nocturno (sudoración, palpitaciones, ronquidos) debe ir directo a consulta médica, no quedarse en lo psicológico.
**Impacto:** `salud/estado-animo.md` — nueva fila en la tabla de ánimo, nota en "Temas recurrentes", y nueva sección completa "Protocolo despertar precoz (3 am)" con protocolo nocturno, ajustes de semana, señales de alarma y qué trackear.
**Próximo paso:** Fede registra en los próximos días hora de despertar, si logró volver a dormir, qué parte del protocolo usó, y ánimo/energía del día siguiente, para ver si el patrón cede al asentarse la rutina de gym o si se sostiene (ahí se prioriza turno médico).

---

## 2026-09-09
**Autor:** @medico
**Qué:** Fede reporta síntoma nuevo: **despertar precoz** — se acuesta 22:00, se duerme bien, pero se despierta ~03:00 y no logra volver a dormir. Sueño efectivo bajó de 6 h (ya insuficiente, registrado desde abril) a **~5 h**. Está en semana 2 del bloque de gym 4×/semana (arrancó 31/08) y esta semana además va a estar con los hijos (cambio de contexto emocional/logístico).

**Contexto revisado:** `perfil.md`, `historia-familiar.md`, `lesiones.md`, `mediciones.md`, `suplementacion.md`, `dieta-actual.md`, `estado-animo.md`, `agenda.md`, `salud/bitacora/2026-08-21` a `2026-08-28` (últimos datos disponibles del bot; no hay entradas de septiembre). Sigue sin existir ni un solo estudio en `salud/estudios/` — ECG, análisis de sangre y TA continúan pendientes desde abril (5 meses).

**Diagnóstico diferencial del despertar a las 3 am (ranked, sin poder confirmar sin más datos ni estudios):**

1. **Hipoglucemia nocturna funcional / contrarregulación (más probable dado el patrón dietario actual).** Cena (19:00, ~8 g carbohidratos) y snack ancla (22:00, yogur + chía, ~6 g carbohidratos) son ambos muy bajos en carbohidratos dentro de un esquema paleo + déficit calórico + entrenamiento de fuerza 4×/semana recién intensificado (semana 2). El nadir fisiológico de glucosa/cortisol de la madrugada (~3-4 h post-medianoche) puede gatillar una respuesta contrarreguladora (adrenalina) que despierta de golpe. Encaja con el timing casi exacto (~5 h después de acostarse / de la última ingesta real de las 22:00).
2. **Activación ansiosa / cortisol elevado (componente situacional + antecedente).** Estrés "medio" crónico ya registrado, antecedente paterno de ansiedad, semana de cambio de rutina (hijos) + inicio de exigencia física nueva. El despertar con imposibilidad de volver a dormir y "cabeza que arranca a pensar" es un patrón clásico de hiperactivación del eje HPA. Coexiste fácilmente con el punto 1.
3. **SAHOS (apnea obstructiva del sueño) no diagnosticado.** Obesidad grado II + cintura 102 cm son factores de riesgo fuertes; falta dato de circunferencia de cuello. El patrón típico de apnea es de múltiples micro-despertares no recordados más que un despertar único a hora fija, pero un evento de apnea/hipopnea que termina en arousal completo es compatible, sobre todo combinado con 1 o 2.
4. **Nicturia por TA no controlada.** Dato crítico: la tensión arterial de Fede **nunca fue medida** (ni en farmacia ni en casa) desde abril. Imposible descartar HTA no diagnosticada como factor.
5. **Reflujo gastroesofágico silente.** Cena con grasas (~28 g) 3 h antes de acostarse; margen razonable pero no descartable, sobre todo sin síntoma típico de ardor.
6. **Déficit de testosterona (a confirmar en labs, ya pendientes).** Contribuye a mala arquitectura de sueño en 47 años + obesidad, pero es más un factor de fragmentación general que causa específica de un despertar puntual a hora fija.
7. **Arritmia paroxística nocturna (antecedente paterno de marcapasos/arritmia).** Baja probabilidad estadística en ausencia de palpitaciones referidas, pero es el diagnóstico de mayor gravedad y el que más urge descartar por historia clínica antes de asumir benignidad — no se puede cerrar sin ECG (pendiente hace 5 meses).

**Preguntas pendientes de hacerle a Fede (checklist, sin respuesta aún):** ¿se despierta sudando? ¿ronca / alguien le notó pausas al respirar? ¿va al baño cuando se despierta? ¿palpitaciones al despertar? ¿sueños vívidos o pesadillas? ¿ardor/reflujo? ¿ansiedad o "pensamientos que giran"? ¿retomó alcohol nocturno o sigue cortado? ¿hora exacta y contenido real de la última comida/snack de las 22:00 (lo está haciendo)? ¿café o mate después de las 13:30? ¿hambre real al despertarse (a favor de hipoglucemia)? ¿el patrón arrancó junto con el gym 4×/semana (31/08) o es más reciente/independiente?

**Ajustes a probar YA (sin esperar labs):**
- Sumar carbohidrato de absorción algo más lenta al snack de las 22:00 (ej. fruta entera en vez de solo chía, o un puñado extra de frutos secos) para sostener mejor la glucemia nocturna — a instrumentar con @nutricionista, no cambiar la dieta por cuenta propia.
- Confirmar si el magnesio glicinato 300 mg nocturno (aparece "sumar AHORA" en el ajuste de `dieta-actual.md` del 27/08 pero sigue listado como "pendiente/a considerar" en `suplementacion.md`) se está tomando realmente — inconsistencia a resolver con @nutricionista.
- Higiene de sueño estándar: cortar pantallas 60-90 min antes de las 22:00, oscuridad total, temperatura fresca. Si se despierta y no vuelve a dormir en ~20 min, levantarse un rato (no quedarse dando vueltas mirando el reloj).
- Reforzar el corte de cafeína a las 13:30 (ya indicado, confirmar que se cumple).
- Usar el journal de las 21:00 (ya existe en el sistema del bot/psicólogo) para descargar pensamientos del negocio antes de acostarse — relevante por el componente ansioso.
- **NO** se recomienda melatonina ni ningún hipnótico sin consulta médica presencial. **NO** se recomienda bajar ni suspender el gym por ahora — solo evitar sumar más déficit o volumen hasta ver evolución.

**Screening adicional a sumar (mismo pedido de abril, ahora con más urgencia):**
- ECG + análisis de sangre completo (glucemia, HbA1c, insulina/HOMA-IR, perfil lipídico, hepatograma, TSH, **testosterona total + libre**, cortisol matinal) — ya estaban pedidos, siguen sin hacerse.
- TA en casa (comprar tensiómetro, ya en agenda) — medir también si se despierta de madrugada.
- Si el patrón se sostiene, considerar **polisomnografía / estudio de sueño domiciliario** dada la combinación obesidad grado II + cintura 102 cm + antecedente CV paterno.

**Red flags — guardia YA si aparece:** palpitaciones sostenidas o irregulares al despertar, dolor u opresión torácica, disnea desproporcionada, sudoración fría fuera de lo esperable, mareo/presíncope. Esto no cambia por tratarse de un despertar "solo por insomnio" — con este antecedente familiar cardíaco, cualquier síntoma cardíaco concurrente con el despertar se trata como urgencia, no como parte del cuadro de sueño.

**Impacto:** `bitacora.md` (esta entrada). `agenda.md` — se sube la prioridad del ECG/análisis/TA y se agrega polisomnografía condicional a la lista de estudios. No se tocó `perfil.md`, `lesiones.md` ni `dieta-actual.md` — los ajustes de snack/magnesio quedan derivados a @nutricionista, no prescriptos acá.

**Próximo paso:** que Fede responda el checklist de preguntas (ideal por el bot o directo). Sin ECG/análisis en mano, este diagnóstico sigue siendo orientativo — no reemplaza consulta presencial.

---

## 2026-08-27
**Autor:** @entrenador-fisico
**Qué:** Reemplazo completo del bloque de fuerza. Sale "Complexes A/B/A/B" (full body encadenado con barra, vigente desde 2026-04-21), entra bloque de 12 semanas **Torso-Pierna A/B** (Superior A lunes, Inferior A martes, Superior B jueves, Inferior B viernes), con periodización Adaptación (mes 1) → Acumulación (mes 2) → Intensificación (mes 3) y deload en semanas 4/8/12.
**Por qué:** Fede pidió una investigación profunda + rediseño del plan de gym 4x/semana con foco en composición corporal + longevidad + salud CV. El cambio de formato se fundamenta en: (1) permitir progresión de carga limpia por ejercicio (los complexes atan 5 movimientos a una sola carga), (2) reducir el tiempo sostenido en FC alta por sesión (relevante por la restricción vigente de FC ≤121 lpm hasta ECG), (3) frecuencia 2x/semana por grupo muscular con volumen dosificado según meta-análisis de hipertrofia/fuerza (Schoenfeld, Grgic, Baz-Valle), (4) ejercicios más amigables articularmente para 47 años + obesidad grado II (prensa en vez de sentadilla trasera pesada como principal, trap bar en vez de barra recta, sin Olympic lifting balístico).
**Alertas levantadas:** `mediciones.md` no se actualiza desde 2026-04-17 (sin dato de peso/cintura hace 4+ meses) — se pidió remedición antes del lunes 31/08. `agenda.md` sigue con ECG/análisis/TA sin tildar desde abril — restricción cardiovascular (FC ≤121, sin HIIT) se mantiene vigente en este bloque por falta de evidencia de que se haya levantado. Se escala a `@medico` como pedido urgente.
**Impacto:** `rutina-actual.md` reescrito completo (bloque nuevo, racional científico, progresión mensual, cool-down, coordinación, próximos pasos). Sin cambios en `dieta-actual.md` ni `suplementacion.md` (horarios de entreno no cambiaron). Pendiente: ajustar textos de `recordatorios_plan_fede.py` (nombres de sesión "gym A/B" → "Superior A/B, Inferior A/B") — no editado directamente, se le pasa el detalle al dueño del repo.

## 2026-08-27
**Autor:** @medico
**Qué:** Validación médica del plan de gym 4×/semana (Complexes A/B/A/B, hipertrofia) que se está formalizando con el entrenador. Screening preventivo pre-entreno.

**Contexto revisado:** perfil.md, historia-familiar.md, lesiones.md, mediciones.md (única fila, 17/04), suplementacion.md, plan-longevidad.md, agenda.md, carpeta estudios/ (vacía — sin ECG ni análisis todavía) y bitácora automática del bot (21/08 al 27/08).

**Hallazgo crítico:** a 4 meses de la evaluación inicial (17/04) sigue sin hacerse NINGÚN estudio de la lista de prioridad alta: sin ECG, sin análisis de sangre, sin TA registrada (ni en farmacia ni en casa), sin repetir cintura/mediciones desde el 17/04 (una sola fila cargada). Fede viene entrenando desde el 21/04 bajo el límite autoimpuesto de FC 121 lpm, pero esto es una aproximación, no un dato clínico real de FC máxima ni de respuesta cardíaca al esfuerzo.

**Nota sobre bitácora del bot (21/08–27/08):** todos los días muestran adherencia 0% y kcal/proteína en 0, con la columna "Estado" en "—" (sin respuesta) para prácticamente todos los recordatorios, salvo textos narrativos tipo "gym A hecho" dentro del recordatorio de post-entreno (que es el texto programado, no una confirmación real). Esto **no debe leerse como que Fede dejó de comer o de entrenar** — todo indica una falla de registro del bot (botones no capturados) más que un cambio real de conducta. Marcado para que el usuario corra `/sync` en Telegram o revise el servicio. No cambia la recomendación médica, pero impide usar estos 7 días como base objetiva de adherencia/déficit para evaluar fatiga o rendimiento.

**Diagnóstico:**
1. El plan de 4×/semana con complexes/hipertrofia **puede continuar**, pero bajo las mismas restricciones vigentes en `lesiones.md` (tope de FC 121 lpm = 70% de FC máx estimada, sin HIIT/Tabata/sprints, sin trabajo al fallo con Valsalva sostenida) hasta tener ECG.
2. FC máx estimada (fórmula Tanaka, más precisa que 220-edad en adultos con sobrepeso): 208 − (0,7×47) ≈ **174 lpm**. Zona de trabajo en fuerza/complexes hasta ECG: **≤ 70% (≈121 lpm)** sostenido, tolerando picos breves hasta 75% (≈131 lpm) en series cortas, nunca sostenido. Zona 2 (cardio): 60–70% = **105–122 lpm** (coincide con lo que ya usa el entrenador en bici, 105–118 lpm — correcto).
3. No se recomienda test de 1RM verdadero (esfuerzo máximo con Valsalva, obesidad grado II + riesgo CV sin ECG = mala combinación). Sí sirve un baseline de fuerza vía RM estimado a partir de series de 8–10 reps a RPE 8 (submáximo), más plancha/flexiones (ya en plan-longevidad.md) y opcionalmente dinamometría de mano (sin estrés cardiovascular, buen marcador de fuerza global y longevidad).
4. Señales de alarma — suspender el entreno YA y consultar guardia si aparecen: dolor u opresión en el pecho, dificultad respiratoria desproporcionada al esfuerzo, palpitaciones sostenidas o irregulares, mareo/presíncope, visión en túnel, sudoración fría fuera de lo esperable, dolor irradiado a brazo/mandíbula/espalda, taquicardia que no cede con el reposo.
5. Señales de sobreentrenamiento — bajar volumen si aparecen: FC de reposo matinal +5–7 lpm sostenida varios días sobre el basal, sueño que empeora (ya de por sí en 6 h, objetivo 7 h), irritabilidad/ánimo bajo, caída de rendimiento sesión a sesión, dolor articular persistente >48–72 h, apetito descontrolado o al revés inapetencia.

**Impacto:** `agenda.md` — nueva sección de alerta al tope marcando el bloqueo de progresión de intensidad hasta ECG + análisis + TA. No se tocaron `perfil.md`, `lesiones.md`, `rutina-actual.md` (restricciones ya vigentes desde 17/04 se mantienen sin cambios).

**Próximo paso:** turno con clínico esta semana para ECG + orden de análisis. Pedir al usuario que revise el bot de Telegram (posible falla de registro de adherencia).

---

## 2026-08-27
**Autor:** @nutricionista (via coordinador)
**Que:** Ajuste de la dieta como contraparte del plan de fuerza 4x/semana (Lun/Mar/Jue/Vie A/B/A/B) + bici Zona 2 3x/semana (Mie/Sab/Dom, ya presente en los recordatorios del bot pero no reflejada en el calculo calorico de "dias descanso"). Cambios: (1) dias de descanso suben de 2.050 a 2.100-2.150 kcal y de 55 a 65-70 g de carbohidrato para cubrir el gasto de la bici; (2) se suma 20-25 g de carbohidrato (banana/miel) al shake post-entreno de Lunes y Martes, dias de fuerza consecutivos, para favorecer resintesis de glucogeno y aprovechar la ventana de sensibilidad a la insulina post-ejercicio (relevante por sospecha de resistencia a la insulina); (3) se sube la proteina de la merienda de ~15-20 g a ~25-30 g en todos los dias para cruzar el umbral de leucina tambien en esa comida; (4) se evaluaron beta-alanina y citrulina malato como suplementos nuevos — NO se incorporan (evidencia no aplica al tipo de esfuerzo del complex, y no es prioridad frente al objetivo actual de perdida de grasa).
**Por que:** el requerimiento proteico (~1,9-2 g/kg) y el macro global ya estaban bien calibrados; el ajuste es de **distribucion y timing**, no de volumen total. Se detecto ademas que la bitacora automatica del bot (`salud/bitacora/2026-08-21` a `2026-08-27`) muestra 0% de adherencia registrada (0 kcal / 0 g proteina la mayoria de los dias) — no se pudo usar como evidencia de progreso real; se pide revisar si es un problema del bot (no llegan botones / no se togean) o desenganche real de Fede.
**Impacto:** `dieta-actual.md` (header + nueva seccion "AJUSTE 2026-08-27"). Cambios al bot `recordatorios_plan_fede.py` **NO aplicados por mi** — quedan listados para que el coordinador los implemente (ver detalle en respuesta del agente).
**Proxima revision:** pedir a Fede peso + cintura actualizados (mediciones.md no tiene registros desde 2026-04-17) antes de cualquier recalibracion calorica mayor.

---

## 2026-08-27
**Autor:** @psicologo
**Qué:** Diseño del sistema de adherencia para sostener el plan de gym 4×/semana (Complex A/B, Lun/Mar/Jue/Vie) durante 90 días: ritual pre-entreno, regla de mínimo viable ("nunca cero"), recompensa inmediata no-comida, streak físico (calendario en la cocina, NO delegado al bot), journal post-entreno de 3 preguntas, ritual de reencuadre ante sesión perdida, y bandera roja a los 3 días seguidos sin entrenar.
**Por qué:** Fede arranca el plan formal. Se detectó al revisar `salud/bitacora/2026-08-21.md` a `2026-08-27.md` que la adherencia registrada a los recordatorios del bot fue **0% durante 7 días seguidos** (solo eventos "sent", ningún botón "Hecho"). Se decidió NO sumar más recordatorios al bot hasta entender esa causa con Fede directamente (fatiga de notificaciones vs. no estar cumpliendo el plan), y diseñar el sistema de streak con baja fricción y fuera del celular como precaución.
**Impacto:** `salud/estado-animo.md` — nueva sección "Sistema de adherencia — Plan gym 4×/semana" + nota en "Temas recurrentes" sobre el patrón de 0% de interacción con el bot. No se tocó `recordatorios_plan_fede.py` (se dejan sugerencias para quien lo edite).
**Próximo paso:** preguntarle a Fede directo por qué no está tocando los botones del bot; coordinar con @entrenador-fisico versión regresiva de cada Complex para días de bajón; pedirle al bot (si se decide) un solo comando de check-in post-gym en vez de más pings.

---

## 2026-04-19 (noche 2)
**Autor:** coordinador (con Fede)
**Que:** Fede pidio cambiar de "low-carb mediterranea" a **PALEO + LACTEOS (Primal)** despues de mirar contenido sobre Marcos Llorente. Se acepto el cambio porque el 90% del plan actual ya cumplia (huevos, carne, pescado, verduras, tuberculos hervidos, frutos secos, palta, oliva, frutillas, banana, miel).
**Cambios concretos:**
- OUT: pan integral (los 4 desayunos de dias gym).
- Compensacion: +1 huevo duro en cada desayuno + mas palta + mas papa hervida en el post-entreno del viernes.
- Se descartan explicitamente los pilares no-evidence de Llorente: NO usar protector solar (riesgo cancer piel), NO gafas de sol (retina), excluir legumbres (contra la resistencia a insulina), excluir lacteos (Fede eligio mantenerlos).
- Se aceptan opcionales bajo-riesgo si le gustan: modo nocturno del celular 21:00, ducha fresca al final, caminar descalzo en el pasto al sol los fines de semana.
**Impacto:** `dieta-actual.md` renombrada a "Paleo + lacteos (Primal)". PDF Plan-Fede.pdf regenerado.

---

## 2026-04-19 (noche)
**Autor:** coordinador (con Fede)
**Que:** Fede consulto sobre usar GLOW GHK-CU (ALLUVI Healthcare) — blend inyectable subcutaneo de BPC-157 + TB-500 + GHK-Cu que le habian ofrecido. **Decision conjunta: NO usarlo por ahora.**
**Por que:** los 3 peptidos son "research use only", sin evidencia clinica seria en humanos. Riesgos especificos para el perfil de Fede:
- GHK-Cu sistemico puede sobrecargar higado (esteatosis pendiente de descartar por eco).
- BPC-157 + TB-500 son angiogenicos → riesgo teorico con antecedente familiar de cancer.
- Sin ECG basal ni analisis en mano.
- Mercado gris, pureza no garantizada.
**Condicion para reconsiderar:** tener labs completos + ECG + eco abdominal, y validacion presencial con medico clinico llevando la caja.
**Impacto:** `suplementacion.md` seccion nueva "FUERA DEL PLAN — no incluidos".

---

## 2026-04-19 (tarde)
**Autor:** @nutricionista (via coordinador)
**Que:** Menu semanal detallado dia por dia con variedad agregado al final de `dieta-actual.md`. Timing ajustado al entreno 08:00 AM (pre 06:30 liviano, post 09:15 batido, desayuno principal 10:30). Distribucion de hidratacion por franja horaria (3 L dias gym, 2,7 L descanso). Variedad completa de proteinas: pollo, pescado blanco, pescado graso, carne vacuna, huevos, atun, legumbres. Viernes cena = comida libre.
**Por que:** Fede pidio mayor granularidad: plato a plato, gramo a gramo, todos los dias con variedad, agua especifica, horarios ajustados a entreno 8 am.
**Impacto:** `dieta-actual.md` con seccion nueva "MENU SEMANAL DETALLADO" al final (7 dias completos con kcal y macros por comida).

---

## 2026-04-19
**Autor:** @nutricionista
**Que:** Plan alimentario inicial completo cargado en `dieta-actual.md`. Suplementacion inicial cargada en `suplementacion.md`.
**Por que:** Fede arranca gym el lunes 21/04/2026. Plan armado sobre TDEE 2.650–2.850 kcal (Apple Watch), deficit conservador 400–500 kcal = 2.250 kcal dias de entreno / 2.050 kcal dias de descanso. Macros dias entreno: P 190 g / C 210 g / G 65 g. Criterios aplicados: alta sospecha resistencia insulina (antecedente materno + obesidad grado II) → carbos orientados peri-entreno y manana, carga glucemica baja-media en el resto del dia; sueno 6 h → deficit conservador para no sumar estres fisiologico; corte reciente de alcohol → snack nocturno obligatorio como ancla anti-recaida; perfil comerciante → batch cooking dominical + comidas de 3 minutos.
**Impacto:** `dieta-actual.md` (creado completo), `suplementacion.md` (actualizado con creatina, omega-3, vitamina D y proteina en polvo — todos pendientes de validacion medica post-analisis).
**Proxima revision:** semana 3 (aprox. 12/05/2026) — revisar peso + cintura. Si no hay cambio, ajuste de -200 kcal.

---

## 2026-04-17 (noche)
**Autor:** @medico
**Qué:** Carga de hábitos, sueño y estado de ánimo inicial. Fede arranca gym el lunes 21/04.
**Por qué:** Autoeval del paciente. Datos clave que cambian el plan:
- **Sueño 6 h** (objetivo 7–8): el propio Fede lo identifica como su MAYOR problema.
- **Alcohol: corte voluntario declarado** ("no voy a tomar más") — lo usaba para relajarse. Requiere intervención del psicólogo.
- **No fuma**. Café por la mañana + mate siempre (revisar horario).
- **Estrés "medio"** crónico, perfil de comerciante + antecedente paterno de ansiedad.
- **Decisión del paciente:** arranca gym el lunes. Se mantiene la restricción de FC máx 121 lpm hasta ECG.
**Impacto:** `sueño.md`, `habitos.md`, `estado-animo.md`. 
**Próximo paso:** priorizar al psicólogo (sueño, alcohol, estrés) y al entrenador (rutina inicial conservadora para el lunes).

---

## 2026-04-17 (tarde 3)
**Autor:** @medico
**Qué:** Carga de actividad basal del Apple Watch. 748 kcal activas/día, 7,3 km/día, 25 min ejercicio/día. FC/FR "típico". Sueño y TA sin datos.
**Por qué:** Fede compartió screenshots de la app Salud.
**Impacto:** `perfil.md` con sección de actividad basal + implicancias para nutri/entrenador/psicólogo. Sigue pendiente TA (farmacia) y sueño (autoevaluación).

---

## 2026-04-17 (tarde 2)
**Autor:** @medico
**Qué:** Levantada restricción #2 (brazo derecho). Fede confirma dominancia diestra y funcionalidad plena.
**Por qué:** Asimetría explicada por dominancia, fractura sin secuela. El entrenador puede incluir press/dominadas/fondos sin precauciones extra por este motivo.
**Impacto:** `lesiones.md`, `perfil.md`.

---

## 2026-04-17 (tarde)
**Autor:** @medico
**Qué:** Carga de antropometría. Cintura 102 cm (umbral alarma), cadera 109, ICC 0.94 (riesgo aumentado), panza 107, pecho 111, brazo izq 36 / der 38 (posible dominancia), pierna pendiente.
**Por qué:** Fede pasó las medidas a pedido del médico.
**Impacto:** `mediciones.md` cargada primera fila. `perfil.md` actualizado con interpretación. TA sigue pendiente (el reloj no sirve).

---

## 2026-04-17
**Autor:** @medico
**Qué:** Evaluación médica inicial completa. Primera carga de datos del paciente.
**Por qué:** Fede cargó su perfil por primera vez. Se realizó screening de riesgo y planificación de estudios.
**Impacto:**
- `perfil.md` — agregada sección "Notas del médico" con evaluación inicial: IMC 35.9 (obesidad grado II), riesgo cardiovascular moderado-alto, datos faltantes críticos, restricciones para el equipo.
- `lesiones.md` — agregadas restricciones de entrenamiento vigentes: límite de FC, precaución brazo derecho, sin HIIT hasta estudios, monitoreo de presión.
- `agenda.md` — cargados estudios pendientes: análisis de sangre completo (prioridad alta), ECG basal (prioridad alta), tensión arterial basal, circunferencia de cintura, consulta clínico presencial, ecografía abdominal (media), ergometría (condicional).
**Datos de entrada registrados:** peso 105 kg, talla 171 cm, edad 47 años, 8000 pasos/día, sin medicación, fractura previa brazo derecho resuelta, padre con marcapasos/ansiedad, madre con diabetes tipo 2, abuela fallecida por cáncer.

---
