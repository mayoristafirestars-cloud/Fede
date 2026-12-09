// Atajos de teclado: cada enlace con data-tecla responde a esa tecla,
// salvo cuando se está escribiendo en un campo.
document.addEventListener("keydown", (e) => {
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  const donde = e.target;
  if (donde.matches("input, select, textarea") || donde.isContentEditable) return;
  if (document.querySelector("dialog[open]")) return;
  const tecla = e.key.length === 1 ? e.key.toLowerCase() : e.key;
  const enlace = [...document.querySelectorAll("[data-tecla]")].find((a) => a.dataset.tecla === tecla);
  if (enlace) {
    e.preventDefault();
    enlace.click();
  }
});

// El aviso se va solo y no queda pegado en la dirección de la página.
const aviso = document.querySelector(".aviso");
if (aviso) {
  const url = new URL(location.href);
  url.searchParams.delete("aviso");
  history.replaceState(null, "", url);
  // Los avisos de error se quedan hasta que alguien los lee y los cierra.
  if (aviso.classList.contains("malo")) {
    aviso.title = "Tocar para cerrar";
    aviso.addEventListener("click", () => aviso.remove());
  } else {
    setTimeout(() => aviso.classList.add("se-va"), 7000);
    setTimeout(() => aviso.remove(), 7400);
  }
}

// Ficha del turno encima de la agenda. Si algo falla, se abre la página completa.
const ficha = document.getElementById("ficha");
document.addEventListener("click", async (e) => {
  const enlace = e.target.closest("a[data-ficha]");
  if (!enlace || !ficha?.showModal || e.ctrlKey || e.metaKey || e.shiftKey) return;
  e.preventDefault();
  ficha.innerHTML = '<p class="cargando">Abriendo el turno…</p>';
  ficha.showModal();
  try {
    const volver = encodeURIComponent(location.pathname + location.search);
    const r = await fetch(`/turnos/${enlace.dataset.ficha}/tarjeta?volver=${volver}`);
    if (!r.ok) throw new Error();
    ficha.innerHTML = await r.text();
    ficha.querySelector(".boton.primario, .boton")?.focus();
  } catch {
    location.href = enlace.href;
  }
});
ficha?.addEventListener("click", (e) => {
  if (e.target === ficha) ficha.close(); // clic afuera de la ficha
});

// La línea de "ahora" y los minutos de espera avanzan solos.
const linea = document.querySelector(".g-ahora");
function alDia() {
  if (linea) {
    const minutos = (Date.now() - Number(linea.dataset.primero)) / 60000;
    linea.style.top = `${minutos * Number(linea.dataset.px)}px`;
  }
  document.querySelectorAll(".espera[data-llego]").forEach((el) => {
    const min = Math.max(0, Math.floor((Date.now() - Number(el.dataset.llego)) / 60000));
    el.textContent = `espera ${min} min`;
    el.className = `espera ${min < 15 ? "bien" : min < 30 ? "demora" : "mucha"}`;
  });
}
setInterval(alDia, 20000);
// Al abrir el día de hoy, la pantalla baja sola hasta la hora actual.
if (linea && !location.hash && scrollY === 0) {
  scrollTo({ top: Math.max(0, linea.getBoundingClientRect().top - innerHeight / 2), behavior: "instant" });
}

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
        const csrf = document.querySelector('meta[name="csrf"]').content;
        const r = await fetch("/pacientes/buscar", { method: "POST", body: new URLSearchParams({ q, csrf }) });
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
