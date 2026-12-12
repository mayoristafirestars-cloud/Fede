# Fede — Principios para todo lo que se construya acá

Este repositorio arrancó con Distribuidora Coronel Sur, pero la meta es una plataforma
para distribuidoras y mayoristas que dure muchos años y pueda usarse en cualquier país.
**Todo lo nuevo se piensa a largo plazo y a nivel mundial.** Coronel Sur es el primer
cliente, no el único.

## 1. Mentalidad a largo plazo

- **Bases sólidas antes que atajos.** Si algo "funciona hoy" pero hay que rehacerlo en un año, no sirve. Elegir la versión que aguanta crecer.
- **Nada se pierde ni se pisa.** Los datos se anulan o se revierten con un movimiento vinculado; no se borran. Todo cambio importante queda en la auditoría.
- **Cambios de base con migraciones versionadas** (`backend/db/migraciones/`) y respaldo previo. Nunca tocar la base a mano.
- **Pruebas para cada cosa nueva** (`tests/`). Lo que no tiene prueba se rompe sin que nadie se entere.
- **Decisiones escritas.** Cada decisión importante se documenta con el porqué (como `copiloto_caja/ANALISIS_Y_DECISIONES_HITO1.md`), para que dentro de años se entienda.
- **Código simple y legible**, con nombres claros. Que otra persona (o Claude en otra sesión) lo pueda seguir.
- **Sin depender de una sola cosa.** Proveedores, formatos de archivo y servicios externos se conectan por adaptadores o mapeos configurables (como `backend/copiloto/mapeos/`), para poder cambiarlos sin reescribir.

## 2. Mentalidad a nivel mundial

Nada específico de un país, una moneda o un idioma va "fijo" en el código. Va en configuración o en un módulo por país.

- **Dinero:** importes enteros en la unidad mínima (centavos) **y siempre con su moneda** (código ISO 4217: ARS, USD, BRL…). Nunca sumar importes de monedas distintas sin convertir.
- **Fechas y horas:** formato ISO 8601; guardar en UTC y mostrar en la zona horaria de cada empresa.
- **Impuestos:** alícuotas y reglas (IVA, percepciones, etc.) por país y por empresa, configurables. Nada de "21 %" escrito en el código.
- **Comprobantes y organismos fiscales:** ARCA (Argentina) es un adaptador más. Debe poder sumarse SAT (México), SII (Chile), SUNAT (Perú), SEFAZ (Brasil), etc. sin tocar el núcleo.
- **Idiomas:** los textos de pantalla salen de archivos de traducción. Español primero; preparado para portugués e inglés.
- **Formatos locales:** separador decimal, formato de fecha, documento de identidad (CUIT, RFC, RUT, CPF…) según el país.
- **Varias empresas en un mismo sistema:** cada dato pertenece a una empresa. Ninguna empresa ve datos de otra.
- **Escala:** pensar que puede haber miles de empresas y millones de comprobantes. Evitar lo que solo funciona con pocos datos.
- **Seguridad y privacidad como estándar mundial:** contraseñas protegidas, sesiones seguras, mínimo acceso necesario, datos personales cuidados (en línea con leyes como la de Argentina, la LGPD de Brasil o el GDPR europeo).

## 3. Cómo se trabaja

- **De a un paso por vez.** Terminar un paso, mostrar el resultado y esperar el visto bueno antes del siguiente.
- **Explicar en castellano simple**, sin jerga técnica innecesaria. El dueño no es programador.
- Si un pedido choca con estos principios (por ejemplo, un atajo que solo sirve para Argentina), **avisar y proponer la versión que escala**, explicando la diferencia en costo y tiempo. La decisión final es del dueño.
- Lo que ya existe y no cumple estos principios no se rehace todo de golpe: se va adaptando cuando se toca esa parte, y queda anotado como pendiente.
