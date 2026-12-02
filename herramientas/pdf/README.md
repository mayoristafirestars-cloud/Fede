# Generadores de PDF del Plan Fede

Cada carpeta tiene `render.js` + `estilos.css`. El script lee el JSON de la carpeta de arriba
(`../plan.json`, `../dieta.json` o `../estudios.json`) y escribe el PDF ahí mismo.

Uso: copiar la carpeta a un directorio de trabajo con el JSON al lado de ella y correr
`node <carpeta>/render.js` (necesita Playwright y Chromium).

- `rutina/`   → plan.json de la rutina (lo arma el entrenador). Calcula los kilos desde las marcas.
- `dieta/`    → dieta.json (lo arma el nutricionista). Avisa si las comidas no suman el total del día.
- `estudios/` → estudios.json (lo arma el médico).

El bot usa los mismos datos: `rutina_actual.json` y `dieta_actual.json` en la raíz del repo.
