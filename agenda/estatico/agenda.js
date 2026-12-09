// Atajos de teclado: cada enlace con data-tecla responde a esa tecla,
// salvo cuando se está escribiendo en un campo.
document.addEventListener("keydown", (e) => {
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  const donde = e.target;
  if (donde.matches("input, select, textarea") || donde.isContentEditable) return;
  const tecla = e.key.length === 1 ? e.key.toLowerCase() : e.key;
  const enlace = [...document.querySelectorAll("[data-tecla]")].find((a) => a.dataset.tecla === tecla);
  if (enlace) {
    e.preventDefault();
    enlace.click();
  }
});

// Buscador de pacientes en "Dar turno".
const campo = document.getElementById("buscar-paciente");
const lista = document.getElementById("resultados");
if (campo && lista) {
  let espera;
  const mostrar = (mensaje) => {
    lista.replaceChildren(Object.assign(document.createElement("p"), { className: "nada", textContent: mensaje }));
  };
  campo.addEventListener("input", () => {
    clearTimeout(espera);
    const q = campo.value.trim();
    if (q.length < 2) return;
    espera = setTimeout(async () => {
      mostrar("Buscando…");
      try {
        const r = await fetch("/pacientes/buscar", { method: "POST", body: new URLSearchParams({ q }) });
        if (!r.ok) throw new Error();
        const pacientes = await r.json();
        if (!pacientes.length) {
          mostrar("No hay pacientes con ese dato. Cargalo abajo, en «Paciente nuevo».");
          return;
        }
        lista.replaceChildren(
          ...pacientes.map((p) => {
            const etiqueta = document.createElement("label");
            etiqueta.className = "pastilla ancha";
            const radio = Object.assign(document.createElement("input"), { type: "radio", name: "paciente_id", value: p.id });
            const texto = document.createElement("span");
            texto.textContent = `${p.apellido}, ${p.nombre} · ${p.telefono}`;
            etiqueta.append(radio, texto);
            return etiqueta;
          })
        );
        if (pacientes.length === 1) lista.querySelector("input").checked = true;
      } catch {
        mostrar("No se pudo buscar. Revisá la conexión y probá de nuevo.");
      }
    }, 250);
  });
}
