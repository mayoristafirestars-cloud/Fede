"""Pantalla de recepción de la agenda.

Todo cambio pasa por el motor: esta capa sólo arma las pantallas. Nada se ve
sin iniciar sesión, y cada rol (recepción, médico, administrador) tiene sus
permisos.
"""

from __future__ import annotations

import calendar
import hmac
import os
import re
import unicodedata
import uuid
from datetime import date, datetime, time, timedelta
from pathlib import Path
from urllib.parse import urlencode

import psycopg
from fastapi import Depends, FastAPI, Form, Header, Request
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from psycopg.rows import dict_row

from . import acceso, configuracion, motor
from .motor import ZONA

AQUI = Path(__file__).parent
URL = os.environ.get("AGENDA_DB_URL", "postgresql://agenda:agenda@localhost/agenda_dev")

GALLETA = "agenda_sesion"
# La sesión sólo viaja por conexión cifrada. AGENDA_SIN_HTTPS=1 lo afloja para
# probar en la propia computadora; nunca en el centro.
SOLO_HTTPS = os.environ.get("AGENDA_SIN_HTTPS") != "1"


class NecesitaEntrar(Exception):
    pass


class DebeCambiarClave(Exception):
    pass


class SinPermiso(Exception):
    pass


def base():
    conn = psycopg.connect(URL, autocommit=True, row_factory=dict_row)
    try:
        yield conn
    finally:
        conn.close()


# Lo único que puede abrir un médico: su día, sus turnos y su propia clave.
MEDICO_PUEDE = re.compile(r"^/(|clave|salir|turnos/\d+(/tarjeta|/estado)?|pacientes/\d+)$")
SOLO_ADMINISTRADOR = re.compile(r"^/(usuarios|config)(/|$)")


def guardia(request: Request, csrf: str = Form(""), x_csrf: str = Header(""),
            conn: psycopg.Connection = Depends(base)) -> None:  # fmt: skip
    """Se ejecuta antes de cada pantalla: sin sesión no se ve nada."""
    ruta = request.url.path
    yo = acceso.sesion(conn, request.cookies.get(GALLETA))
    request.state.usuario = yo
    if ruta == "/entrar":
        return
    if yo is None:
        raise NecesitaEntrar
    # Queda anotado en el historial qué persona hizo cada cambio.
    conn.execute("SELECT set_config('agenda.usuario_id', %s, false)", (str(yo["id"]),))
    if request.method == "POST" and not hmac.compare_digest(csrf or x_csrf, yo["csrf"]):
        raise SinPermiso("La página quedó vieja. Volvé a cargarla y probá de nuevo.")
    if yo["debe_cambiar_clave"] and ruta not in ("/clave", "/salir"):
        raise DebeCambiarClave
    if yo["rol"] == "medico" and not MEDICO_PUEDE.match(ruta):
        raise SinPermiso("Tu usuario no tiene permiso para eso.")
    # La ficha del paciente, el médico la puede leer pero no cambiar.
    if yo["rol"] == "medico" and ruta.startswith("/pacientes/") and request.method != "GET":
        raise SinPermiso("Tu usuario no tiene permiso para eso.")
    if yo["rol"] != "administrador" and SOLO_ADMINISTRADOR.match(ruta):
        raise SinPermiso("Sólo el administrador puede entrar ahí.")


def contexto(request: Request) -> dict:
    yo = getattr(request.state, "usuario", None)
    return {"yo": yo, "csrf": yo["csrf"] if yo else ""}


app = FastAPI(title="Agenda", docs_url=None, redoc_url=None, openapi_url=None,
              dependencies=[Depends(guardia)])  # fmt: skip
app.mount("/estatico", StaticFiles(directory=AQUI / "estatico"), name="estatico")
plantillas = Jinja2Templates(directory=AQUI / "plantillas", context_processors=[contexto])


@app.middleware("http")
async def cabeceras_de_seguridad(request: Request, call_next):
    respuesta = await call_next(request)
    respuesta.headers["X-Frame-Options"] = "DENY"
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    respuesta.headers["Referrer-Policy"] = "same-origin"
    respuesta.headers["Content-Security-Policy"] = (
        "default-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; "
        "form-action 'self'; base-uri 'none'"
    )
    if not request.url.path.startswith("/estatico"):
        # Los datos de pacientes no quedan guardados en el navegador.
        respuesta.headers["Cache-Control"] = "no-store"
    return respuesta

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]  # fmt: skip
PX_POR_MINUTO = 2
# Un color por médico, para reconocer su columna de un vistazo.
PALETA = ["#1a73e8", "#188038", "#e8710a", "#9334e6", "#d93025", "#12b5cb", "#f9ab00"]

# Cómo se muestra cada estado: texto, símbolo y clase de color. Nunca sólo color.
ESTADOS = {
    "reservando": ("Reservando por WhatsApp", "…"),
    "reservado": ("Reservado", "○"),
    "confirmado": ("Confirmó que viene", "✓"),
    "en_sala": ("En sala", "◆"),
    "en_consulta": ("En consulta", "▶"),
    "atendido": ("Atendido", "●"),
    "ausente_con_aviso": ("Ausente con aviso", "✕"),
    "ausente_sin_aviso": ("Ausente sin aviso", "✕"),
    "cancelado": ("Cancelado", "—"),
    "vencido": ("Reserva vencida", "—"),
}
# Paso siguiente con un clic, y a qué estado vuelve "Deshacer".
SIGUIENTE = {
    "pendiente": ("en_sala", "Llegó"),
    "en_sala": ("en_consulta", "Pasa a consulta"),
    "en_consulta": ("atendido", "Atendido"),
}
ANTERIOR = {
    "en_sala": "pendiente",
    "en_consulta": "en_sala",
    "atendido": "en_consulta",
    "ausente_con_aviso": "pendiente",
    "ausente_sin_aviso": "pendiente",
}
MOTIVOS = {
    "paciente": "Lo pidió el paciente",
    "medico": "El médico no atiende",
    "centro": "Decisión del centro",
    "error_de_carga": "Se cargó por error",
    "reprogramado": "Se pasó a otro horario",
}
ACTORES = {
    "recepcion": "Recepción",
    "medico": "Médico",
    "paciente": "Paciente",
    "bot": "WhatsApp",
    "sistema": "Sistema",
}


def hoy() -> date:
    return datetime.now(ZONA).date()


def fecha_larga(d: date | datetime) -> str:
    if isinstance(d, datetime):
        d = d.astimezone(ZONA).date()
    return f"{DIAS[d.isoweekday() - 1]} {d.day} de {MESES[d.month - 1]} de {d.year}"


def hhmm(momento: datetime | time | None) -> str:
    if momento is None:
        return ""
    if isinstance(momento, datetime):
        momento = momento.astimezone(ZONA)
    return momento.strftime("%H:%M")


plantillas.env.filters["hhmm"] = hhmm
plantillas.env.filters["fecha_larga"] = fecha_larga
plantillas.env.filters["ddmm"] = lambda m: m.astimezone(ZONA).strftime("%d/%m")
plantillas.env.filters["iso"] = lambda m: m.astimezone(ZONA).date().isoformat()
plantillas.env.globals.update(ESTADOS=ESTADOS, MOTIVOS=MOTIVOS, ACTORES=ACTORES, ROLES=acceso.ROLES)


def leer_fecha(texto: str | None) -> date:
    try:
        return date.fromisoformat(texto) if texto else hoy()
    except ValueError:
        return hoy()


def volver_a(destino: str | None, aviso: str | None = None) -> RedirectResponse:
    """Redirige a una dirección propia, nunca a un sitio externo."""
    if not destino or not destino.startswith("/") or destino.startswith("//"):
        destino = "/"
    destino, _, ancla = destino.partition("#")
    if aviso:
        destino += ("&" if "?" in destino else "?") + urlencode({"aviso": aviso})
    return RedirectResponse(destino + (f"#{ancla}" if ancla else ""), status_code=303)


def estado_visible(t: dict) -> str:
    if t["estado"] == "temporal":
        return "reservando"
    if t["estado"] != "confirmado":
        return t["estado"]
    if t["asistencia"] == "pendiente":
        return "confirmado" if t["paciente_confirmo_en"] else "reservado"
    return t["asistencia"]


def completar(t: dict, ahora: datetime) -> dict:
    """Agrega a un turno lo que la pantalla necesita para mostrarlo."""
    clave = estado_visible(t)
    t["estado_clave"] = clave
    t["fecha_texto"] = fecha_larga(t["inicio"])
    t["estado_texto"], t["estado_simbolo"] = ESTADOS[clave]
    vigente = t["estado"] == "confirmado"
    t["siguiente"] = SIGUIENTE.get(t["asistencia"]) if vigente else None
    if t["siguiente"] and t["inicio"].astimezone(ZONA).date() != ahora.astimezone(ZONA).date():
        t["siguiente"] = None
    t["anterior"] = ANTERIOR.get(t["asistencia"]) if vigente else None
    t["espera_min"] = None
    if clave == "en_sala" and t["llego_en"]:
        t["espera_min"] = max(0, int((ahora - t["llego_en"]).total_seconds() // 60))
        t["espera_clase"] = (
            "bien" if t["espera_min"] < 15 else "demora" if t["espera_min"] < 30 else "mucha"
        )
    return t


_TURNO_SQL = """
    SELECT t.id, t.medico_id, t.sede_id, t.tipo_consulta_id, t.paciente_id, t.estado,
           t.asistencia, t.sobreturno, t.origen, t.llego_en, t.inicio_consulta_en,
           t.fin_consulta_en, t.paciente_confirmo_en, t.motivo_cancelacion,
           lower(t.periodo) AS inicio, upper(t.periodo) AS fin,
           p.nombre AS paciente_nombre, p.apellido AS paciente_apellido, p.telefono,
           m.nombre AS medico, tc.nombre AS tipo, tc.duracion_min, s.nombre AS sede
    FROM turnos t
    JOIN pacientes p ON p.id = t.paciente_id
    JOIN medicos m ON m.id = t.medico_id
    JOIN tipos_consulta tc ON tc.id = t.tipo_consulta_id
    JOIN sedes s ON s.id = t.sede_id
"""


def limites(d: date) -> tuple[datetime, datetime]:
    inicio = datetime.combine(d, time.min, ZONA)
    return inicio, inicio + timedelta(days=1)


def datos_del_dia(conn: psycopg.Connection, d: date, solo_medico: int | None = None) -> dict:
    """Médicos que atienden ese día, con sus franjas, bloqueos, turnos y huecos.

    Con solo_medico, únicamente la agenda de ese médico.
    """
    motor.vencer_reservas(conn)
    a, b = limites(d)
    ahora = datetime.now(ZONA)
    turnos = conn.execute(
        _TURNO_SQL
        + """WHERE t.periodo && tstzrange(%s, %s) AND t.estado IN ('temporal', 'confirmado')
               AND (%s::int IS NULL OR t.medico_id = %s)
             ORDER BY lower(t.periodo), t.sobreturno, t.id""",
        (a, b, solo_medico, solo_medico),
    ).fetchall()
    franjas = conn.execute(
        """SELECT medico_id, hora_desde, hora_hasta FROM horarios
           WHERE dia_semana = %(dia)s AND vigente_desde <= %(f)s
             AND (vigente_hasta IS NULL OR vigente_hasta >= %(f)s)
             AND medico_id IN (SELECT id FROM medicos WHERE activo)
           UNION ALL
           SELECT medico_id, hora_desde, hora_hasta FROM excepciones_horario
           WHERE fecha = %(f)s AND medico_id IN (SELECT id FROM medicos WHERE activo)
           ORDER BY hora_desde""",
        {"dia": d.isoweekday(), "f": d},
    ).fetchall()
    bloqueos = conn.execute(
        """SELECT medico_id, lower(periodo) AS inicio, upper(periodo) AS fin FROM bloqueos
           WHERE periodo && tstzrange(%s, %s)""",
        (a, b),
    ).fetchall()
    ids = sorted({f["medico_id"] for f in franjas} | {t["medico_id"] for t in turnos})
    if solo_medico is not None:
        ids = [i for i in ids if i == solo_medico]
    medicos = conn.execute(
        "SELECT id, nombre, especialidad, sobreturnos_por_dia FROM medicos "
        "WHERE id = ANY(%s) ORDER BY nombre",
        (ids,),
    ).fetchall()
    paso = conn.execute(
        "SELECT duracion_min + reposicion_min AS paso FROM tipos_consulta ORDER BY id LIMIT 1"
    ).fetchone()
    paso = timedelta(minutes=paso["paso"] if paso else 30)

    for t in turnos:
        completar(t, ahora)
    for m in medicos:
        m["color"] = PALETA[(m["id"] - 1) % len(PALETA)]
        m["iniciales"] = "".join(parte[0] for parte in m["nombre"].split()[:2]).upper()
        m["turnos"] = [t for t in turnos if t["medico_id"] == m["id"]]
        m["franjas"] = [
            (datetime.combine(d, f["hora_desde"], ZONA), datetime.combine(d, f["hora_hasta"], ZONA))
            for f in franjas
            if f["medico_id"] == m["id"]
        ]
        m["bloqueos"] = [
            (max(x["inicio"], a), min(x["fin"], b)) for x in bloqueos if x["medico_id"] == m["id"]
        ]
        m["sobreturnos"] = sum(1 for t in m["turnos"] if t["sobreturno"])
        ocupado = sorted(
            [(t["inicio"], t["fin"]) for t in m["turnos"] if not t["sobreturno"]] + m["bloqueos"]
        )
        m["huecos"] = []
        if d >= hoy():
            for desde, hasta in m["franjas"]:
                t0 = desde
                while t0 + paso <= hasta:
                    choque = next((o for o in ocupado if o[0] < t0 + paso and t0 < o[1]), None)
                    if choque:
                        t0 = max(choque[1], t0 + timedelta(minutes=5))
                        continue
                    m["huecos"].append((t0, t0 + paso))
                    t0 += paso
    return {"medicos": medicos, "turnos": turnos, "ahora": ahora}


def armar_grilla(datos: dict, d: date) -> dict:
    """Calcula posiciones en pantalla. Los sobreturnos van al lado, nunca encima."""
    momentos = [x for m in datos["medicos"] for f in m["franjas"] for x in f]
    momentos += [x for t in datos["turnos"] for x in (t["inicio"], t["fin"])]
    a, b = limites(d)
    primero = max(min(momentos), a).astimezone(ZONA).replace(minute=0)
    ultimo = min(max(momentos), b - timedelta(minutes=1)).astimezone(ZONA)
    ultimo = (ultimo + timedelta(minutes=59)).replace(minute=0)
    if ultimo <= primero:
        ultimo = primero + timedelta(hours=1)

    def y(momento: datetime) -> int:
        return int((momento - primero).total_seconds() // 60) * PX_POR_MINUTO

    def caja(desde: datetime, hasta: datetime) -> dict:
        desde, hasta = max(desde, primero), min(hasta, ultimo)
        return {"top": y(desde), "alto": max(y(hasta) - y(desde), 0)}

    for m in datos["medicos"]:
        carriles: list[datetime] = []  # hasta cuándo está ocupado cada carril
        for t in m["turnos"]:
            n = next((i for i, fin in enumerate(carriles) if fin <= t["inicio"]), len(carriles))
            if n == len(carriles):
                carriles.append(t["fin"])
            else:
                carriles[n] = t["fin"]
            t["carril"] = n
            t.update(caja(t["inicio"], t["fin"]))
        # Cada turno se angosta sólo si comparte horario con otro.
        for t in m["turnos"]:
            juntos = [o for o in m["turnos"] if o["inicio"] < t["fin"] and t["inicio"] < o["fin"]]
            t["carriles"] = 1 + max(o["carril"] for o in juntos)
        m["cajas_franjas"] = [caja(*f) for f in m["franjas"]]
        m["cajas_bloqueos"] = [caja(*x) for x in m["bloqueos"]]
        m["cajas_huecos"] = [{"inicio": h[0], **caja(*h)} for h in m["huecos"]]
    horas = []
    h = primero
    while h < ultimo:
        horas.append({"texto": hhmm(h), "top": y(h)})
        h += timedelta(hours=1)
    linea = y(datos["ahora"]) if primero <= datos["ahora"] < ultimo and d == hoy() else None
    return {"horas": horas, "alto": y(ultimo), "linea_ahora": linea,
            "primero_ms": int(primero.timestamp() * 1000), "px": PX_POR_MINUTO}  # fmt: skip


def mini_calendario(d: date) -> dict:
    """El mes de la fecha elegida, para saltar de día desde el panel lateral."""
    mes_ant = (d.replace(day=1) - timedelta(days=1)).replace(day=1)
    mes_sig = (d.replace(day=28) + timedelta(days=7)).replace(day=1)
    return {
        "titulo": f"{MESES[d.month - 1].capitalize()} de {d.year}",
        "semanas": calendar.Calendar().monthdatescalendar(d.year, d.month),
        "mes": d.month,
        "anterior": mes_ant,
        "siguiente": mes_sig,
    }


@app.get("/", response_class=HTMLResponse)
def dia(request: Request, fecha: str | None = None, vista: str = "grilla", aviso: str = "",
        conn: psycopg.Connection = Depends(base)):  # fmt: skip
    d = leer_fecha(fecha)
    vista = vista if vista in ("grilla", "lista") else "grilla"
    datos = datos_del_dia(conn, d, request.state.usuario["medico_id"])
    grilla = armar_grilla(datos, d) if datos["medicos"] else None
    en_sala = [t for t in datos["turnos"] if t["estado_clave"] == "en_sala"]
    return plantillas.TemplateResponse(
        request,
        "dia.html",
        {
            "fecha": d,
            "hoy": hoy(),
            "ayer": d - timedelta(days=1),
            "maniana": d + timedelta(days=1),
            "vista": vista,
            "aviso": aviso,
            "grilla": grilla,
            "en_sala": len(en_sala),
            "mini": mini_calendario(d),
            "cuenta": {
                clave: sum(1 for t in datos["turnos"] if t["estado_clave"] == clave)
                for clave in ("reservado", "confirmado", "en_sala", "en_consulta", "atendido")
            },
            "aqui": f"/?fecha={d.isoformat()}&vista={vista}",
            **datos,
        },
    )


def sede_para(conn: psycopg.Connection, medico_id: int, inicio: datetime) -> int | None:
    """La sede donde el médico atiende en ese momento."""
    local = inicio.astimezone(ZONA)
    fila = conn.execute(
        """SELECT sede_id FROM horarios
           WHERE medico_id = %(m)s AND dia_semana = %(dia)s AND hora_desde <= %(h)s
             AND hora_hasta > %(h)s AND vigente_desde <= %(f)s
             AND (vigente_hasta IS NULL OR vigente_hasta >= %(f)s)
           UNION ALL
           SELECT sede_id FROM excepciones_horario
           WHERE medico_id = %(m)s AND fecha = %(f)s AND hora_desde <= %(h)s AND hora_hasta > %(h)s
           LIMIT 1""",
        {"m": medico_id, "dia": local.isoweekday(), "h": local.time(), "f": local.date()},
    ).fetchone()
    return fila["sede_id"] if fila else None


def opciones(conn: psycopg.Connection) -> dict:
    return {
        "medicos": conn.execute(
            "SELECT id, nombre, especialidad FROM medicos WHERE activo ORDER BY nombre"
        ).fetchall(),
        "tipos": conn.execute(
            "SELECT id, nombre, duracion_min FROM tipos_consulta ORDER BY id"
        ).fetchall(),
    }


def entero(valor: str | None) -> int | None:
    return int(valor) if valor and valor.isdigit() else None


def pantalla_nuevo(request: Request, conn: psycopg.Connection, v: dict, estado: int = 200):
    """Formulario para dar un turno. `v` son los valores elegidos hasta ahora."""
    op = opciones(conn)
    medico = v.get("medico") or (op["medicos"][0]["id"] if op["medicos"] else None)
    tipo = v.get("tipo") or (op["tipos"][0]["id"] if op["tipos"] else None)
    d = v.get("fecha") or hoy()
    libres = []
    if medico and tipo:
        libres = motor.horarios_disponibles(
            conn, medico_id=medico, tipo_consulta_id=tipo, desde=d, hasta=d,
            incluir_hora_pasada=True,
        )  # fmt: skip
    paciente = None
    if v.get("paciente_id"):
        paciente = conn.execute(
            "SELECT id, nombre, apellido, telefono FROM pacientes WHERE id = %s",
            (v["paciente_id"],),
        ).fetchone()
    return plantillas.TemplateResponse(
        request,
        "nuevo.html",
        {**op, "v": {**v, "medico": medico, "tipo": tipo, "fecha": d}, "libres": libres,
         "paciente": paciente, "hoy": hoy(), "clave": v.get("clave") or uuid.uuid4().hex},
        status_code=estado,
    )  # fmt: skip


@app.get("/turnos/nuevo", response_class=HTMLResponse)
def nuevo(request: Request, medico: str | None = None, tipo: str | None = None,
          fecha: str | None = None, hora: str = "", paciente: str | None = None,
          conn: psycopg.Connection = Depends(base)):  # fmt: skip
    v = {"medico": entero(medico), "tipo": entero(tipo), "fecha": leer_fecha(fecha), "hora": hora,
         "paciente_id": entero(paciente)}  # fmt: skip
    return pantalla_nuevo(request, conn, v)


def limpiar_telefono(texto: str) -> str | None:
    limpio = re.sub(r"[\s\-().]", "", texto)
    return limpio if re.fullmatch(r"\+?\d{8,15}", limpio) else None


@app.post("/turnos")
def crear(request: Request, medico: int = Form(), tipo: int = Form(), fecha: str = Form(),
          hora: str = Form(""), hora_sobreturno: str = Form(""), sobreturno: str = Form(""),
          paciente_id: str = Form(""), nombre: str = Form(""), apellido: str = Form(""),
          telefono: str = Form(""), igual: str = Form(""), clave: str = Form(),
          conn: psycopg.Connection = Depends(base)):  # fmt: skip
    es_sobreturno = bool(sobreturno)
    v = {
        "medico": medico, "tipo": tipo, "fecha": leer_fecha(fecha), "hora": hora,
        "hora_sobreturno": hora_sobreturno, "sobreturno": es_sobreturno,
        "paciente_id": entero(paciente_id), "nombre": nombre.strip(),
        "apellido": apellido.strip(), "telefono": telefono.strip(), "clave": clave,
    }  # fmt: skip

    def error(mensaje: str, campo: str, **extra):
        return pantalla_nuevo(request, conn, {**v, "error": mensaje, "campo": campo, **extra}, 422)

    elegida = hora_sobreturno if es_sobreturno else hora
    try:
        inicio = datetime.combine(v["fecha"], time.fromisoformat(elegida), ZONA)
    except ValueError:
        if es_sobreturno:
            return error("Escribí la hora del sobreturno.", "hora_sobreturno")
        return error("Elegí un horario de la lista.", "hora")
    sede = sede_para(conn, medico, inicio)
    if sede is None:
        return error("El médico no atiende a esa hora.", "hora_sobreturno" if es_sobreturno else "hora")

    pid = v["paciente_id"]
    if pid is None:
        tel = limpiar_telefono(v["telefono"])
        if not v["nombre"] or not v["apellido"]:
            return error("Buscá al paciente o completá nombre y apellido.", "paciente")
        if tel is None:
            return error("El teléfono tiene que tener entre 8 y 15 números.", "telefono")
        # Un teléfono puede ser de varias personas (una familia), pero antes de sumar
        # otra hay que mirar quiénes ya lo usan, para no cargar dos veces a la misma.
        mismos = con_el_mismo_telefono(conn, tel)
        gemelo = next((m for m in mismos if sin_tildes(m["nombre"]) == sin_tildes(v["nombre"])
                       and sin_tildes(m["apellido"]) == sin_tildes(v["apellido"])), None)  # fmt: skip
        if gemelo:
            return error(
                f"{gemelo['apellido']}, {gemelo['nombre']} ya está cargado con ese teléfono. "
                "Quedó elegido: revisá y volvé a guardar.",
                "paciente", paciente_id=gemelo["id"],
            )  # fmt: skip
        if mismos and paciente_id != "familiar":
            return error("Ese teléfono ya está cargado.", "familia", mismos=mismos)
    elif not igual:
        otros = motor.otros_turnos_del_dia(conn, paciente_id=pid, fecha=v["fecha"])
        if otros:
            horas = ", ".join(hhmm(o.inicio) for o in otros)
            return error(f"Este paciente ya tiene turno ese día a las {horas}.", "doble", doble=True)

    try:
        with conn.transaction():
            if pid is None:
                pid = conn.execute(
                    "INSERT INTO pacientes (telefono, nombre, apellido) VALUES (%s, %s, %s) "
                    "RETURNING id",
                    (tel, v["nombre"], v["apellido"]),
                ).fetchone()["id"]
            motor.dar_turno(
                conn, medico_id=medico, sede_id=sede, tipo_consulta_id=tipo, paciente_id=pid,
                inicio=inicio, clave=clave, sobreturno=es_sobreturno,
            )  # fmt: skip
    except motor.ErrorDeAgenda as e:
        return error(f"{e}.", "hora_sobreturno" if es_sobreturno else "hora")
    except psycopg.errors.UniqueViolation:
        # Otra persona cargó al mismo paciente en este mismo momento.
        return error("Ese paciente se acaba de cargar. Buscalo y volvé a guardar.", "paciente")
    return volver_a(f"/?fecha={v['fecha'].isoformat()}", f"Turno dado a las {hhmm(inicio)}.")


def sin_tildes(texto: str) -> str:
    plano = unicodedata.normalize("NFD", " ".join(texto.split()).casefold())
    return "".join(c for c in plano if unicodedata.category(c) != "Mn")


def con_el_mismo_telefono(conn: psycopg.Connection, telefono: str) -> list[dict]:
    """Pacientes que usan ese número, esté escrito con o sin +54 9 adelante."""
    return conn.execute(
        """SELECT id, nombre, apellido, telefono FROM pacientes
           WHERE right(regexp_replace(telefono, '\\D', '', 'g'), 10)
                 = right(regexp_replace(%s, '\\D', '', 'g'), 10)
           ORDER BY apellido, nombre""",
        (telefono,),
    ).fetchall()


@app.post("/pacientes/buscar")
def buscar_pacientes(q: str = Form(""), conn: psycopg.Connection = Depends(base)):
    """Busca por apellido, nombre o teléfono. Va por POST para que el texto no quede en la URL."""
    q = q.strip()
    if len(q) < 2:
        return JSONResponse([])
    filas = conn.execute(
        """SELECT id, nombre, apellido, telefono FROM pacientes
           WHERE apellido ILIKE %(p)s OR nombre ILIKE %(p)s OR telefono LIKE %(t)s
           ORDER BY apellido, nombre LIMIT 8""",
        # Del teléfono se miran los últimos 10 dígitos, así da igual si se escribe con +54 9.
        {"p": q.replace("%", "") + "%",
         "t": "%" + re.sub(r"\D", "", q)[-10:] + "%" if re.search(r"\d{3}", q) else ""},  # fmt: skip
    ).fetchall()
    return JSONResponse(filas)


# --- Ficha del paciente ---


def _lista_de_pacientes(request: Request, conn: psycopg.Connection, q: str = "", estado: int = 200):
    q = " ".join(q.split())
    encontrados = None
    if len(q) >= 2:
        digitos = re.sub(r"\D", "", q)
        encontrados = conn.execute(
            """SELECT p.id, p.nombre, p.apellido, p.telefono,
                      (SELECT min(lower(t.periodo)) FROM turnos t
                       WHERE t.paciente_id = p.id AND t.estado = 'confirmado'
                         AND t.asistencia = 'pendiente' AND lower(t.periodo) > now()) AS proximo
               FROM pacientes p
               WHERE p.apellido ILIKE %(p)s OR p.nombre ILIKE %(p)s
                  OR (p.apellido || ' ' || p.nombre) ILIKE %(p)s
                  OR (p.nombre || ' ' || p.apellido) ILIKE %(p)s
                  OR (%(t)s <> '' AND regexp_replace(p.telefono, '\\D', '', 'g') LIKE %(t)s)
               ORDER BY p.apellido, p.nombre LIMIT 30""",
            {"p": re.sub(r"[%_,]", "", q) + "%",
             "t": "%" + digitos[-10:] + "%" if len(digitos) >= 3 else ""},  # fmt: skip
        ).fetchall()
    return plantillas.TemplateResponse(
        request, "pacientes.html", {"q": q, "encontrados": encontrados}, status_code=estado
    )


@app.get("/pacientes", response_class=HTMLResponse)
def pacientes(request: Request, conn: psycopg.Connection = Depends(base)):
    return _lista_de_pacientes(request, conn)


@app.post("/pacientes", response_class=HTMLResponse)
def pacientes_buscar(request: Request, q: str = Form(""), conn: psycopg.Connection = Depends(base)):
    """La búsqueda va por POST para que el nombre o el teléfono no queden en la URL."""
    return _lista_de_pacientes(request, conn, q)


def _ficha(request: Request, conn: psycopg.Connection, paciente_id: int, aviso: str = "",
           error: str = "", valores: dict | None = None, estado: int = 200):  # fmt: skip
    p = conn.execute("SELECT * FROM pacientes WHERE id = %s", (paciente_id,)).fetchone()
    if p is None:
        return no_existe(request)
    # El médico sólo ve a sus pacientes, y de cada uno sólo los turnos que tuvo con él.
    mio = request.state.usuario["medico_id"]
    ahora = datetime.now(ZONA)
    turnos = [
        completar(t, ahora)
        for t in conn.execute(
            _TURNO_SQL + """WHERE t.paciente_id = %(p)s AND t.estado IN ('confirmado', 'cancelado')
                              AND (%(m)s::int IS NULL OR t.medico_id = %(m)s)
                            ORDER BY lower(t.periodo) DESC""",
            {"p": paciente_id, "m": mio},
        ).fetchall()
    ]
    if mio is not None and not turnos:
        return no_existe(request)
    hoy0 = limites(ahora.date())[0]
    proximos = [t for t in turnos if t["estado"] == "confirmado" and t["asistencia"] == "pendiente"
                and t["inicio"] >= hoy0]  # fmt: skip
    proximos.reverse()
    anteriores = [t for t in turnos if t not in proximos]
    hace_un_ano = ahora - timedelta(days=365)

    def cuantos(condicion) -> int:
        return sum(1 for t in anteriores if condicion(t))

    resumen = {
        "atendidos": cuantos(lambda t: t["estado_clave"] == "atendido"),
        "sin_aviso": cuantos(lambda t: t["estado_clave"] == "ausente_sin_aviso"),
        "con_aviso": cuantos(lambda t: t["estado_clave"] == "ausente_con_aviso"),
        "cancelo": cuantos(lambda t: t["estado"] == "cancelado" and t["motivo_cancelacion"] == "paciente"),
        "sin_aviso_ano": cuantos(lambda t: t["estado_clave"] == "ausente_sin_aviso"
                                 and t["inicio"] >= hace_un_ano),
    }  # fmt: skip
    familia = [] if mio is not None else [
        f for f in con_el_mismo_telefono(conn, p["telefono"]) if f["id"] != paciente_id
    ]  # fmt: skip
    return plantillas.TemplateResponse(
        request,
        "paciente.html",
        {"p": p, "v": valores or p, "proximos": proximos, "anteriores": anteriores[:60],
         "hay_mas": len(anteriores) > 60, "resumen": resumen, "familia": familia,
         "aviso": aviso, "error": error},
        status_code=estado,
    )  # fmt: skip


@app.get("/pacientes/{paciente_id:int}", response_class=HTMLResponse)
def paciente(request: Request, paciente_id: int, aviso: str = "",
             conn: psycopg.Connection = Depends(base)):  # fmt: skip
    return _ficha(request, conn, paciente_id, aviso)


@app.post("/pacientes/{paciente_id:int}")
def paciente_guardar(request: Request, paciente_id: int, nombre: str = Form(""),
                     apellido: str = Form(""), telefono: str = Form(""),
                     conn: psycopg.Connection = Depends(base)):  # fmt: skip
    nombre, apellido = " ".join(nombre.split()), " ".join(apellido.split())
    valores = {"nombre": nombre, "apellido": apellido, "telefono": telefono.strip()}

    def error(mensaje: str):
        return _ficha(request, conn, paciente_id, error=mensaje, valores=valores, estado=422)

    if not nombre or not apellido or len(nombre) > 80 or len(apellido) > 80:
        return error("Hacen falta el nombre y el apellido.")
    tel = limpiar_telefono(telefono)
    if tel is None:
        return error("El teléfono tiene que tener entre 8 y 15 números.")
    for otro in con_el_mismo_telefono(conn, tel):
        if (otro["id"] != paciente_id and sin_tildes(otro["nombre"]) == sin_tildes(nombre)
                and sin_tildes(otro["apellido"]) == sin_tildes(apellido)):  # fmt: skip
            return error("Ya hay otro paciente cargado con ese nombre y ese teléfono.")
    try:
        hecho = conn.execute(
            "UPDATE pacientes SET nombre = %s, apellido = %s, telefono = %s WHERE id = %s",
            (nombre, apellido, tel, paciente_id),
        ).rowcount
    except psycopg.errors.UniqueViolation:
        return error("Ya hay otro paciente cargado con ese nombre y ese teléfono.")
    if not hecho:
        return no_existe(request)
    return volver_a(f"/pacientes/{paciente_id}", "Datos guardados.")


def buscar_turno(conn: psycopg.Connection, turno_id: int) -> dict | None:
    t = conn.execute(_TURNO_SQL + "WHERE t.id = %s", (turno_id,)).fetchone()
    return completar(t, datetime.now(ZONA)) if t else None


def ajeno(request: Request, t: dict) -> bool:
    """Un médico no puede ver turnos de otro médico."""
    mio = request.state.usuario["medico_id"]
    return mio is not None and t["medico_id"] != mio


def no_existe(request: Request):
    return plantillas.TemplateResponse(request, "no_existe.html", {}, status_code=404)


@app.get("/turnos/{turno_id}", response_class=HTMLResponse)
def ver_turno(request: Request, turno_id: int, aviso: str = "",
              conn: psycopg.Connection = Depends(base)):  # fmt: skip
    t = buscar_turno(conn, turno_id)
    if t is None or ajeno(request, t):
        return no_existe(request)
    ahora = datetime.now(ZONA)
    return plantillas.TemplateResponse(
        request,
        "turno.html",
        {
            "t": t,
            "historial": motor.historial(conn, turno_id),
            "aviso": aviso,
            "ya_empezo": ahora >= t["inicio"],
            "es_hoy": t["inicio"].astimezone(ZONA).date() == ahora.date(),
            "aqui": f"/turnos/{turno_id}",
            "dia": f"/?fecha={t['inicio'].astimezone(ZONA).date().isoformat()}",
        },
    )


@app.get("/turnos/{turno_id}/tarjeta", response_class=HTMLResponse)
def tarjeta(request: Request, turno_id: int, volver: str = "/",
            conn: psycopg.Connection = Depends(base)):  # fmt: skip
    """Ficha corta del turno, para abrirla encima de la agenda sin cambiar de pantalla."""
    t = buscar_turno(conn, turno_id)
    if t is None or ajeno(request, t):
        return HTMLResponse("<p class='nada'>Ese turno ya no existe.</p>", status_code=404)
    if not volver.startswith("/") or volver.startswith("//"):
        volver = "/"
    return plantillas.TemplateResponse(
        request,
        "_tarjeta.html",
        {"t": t, "aqui": volver, "ya_empezo": datetime.now(ZONA) >= t["inicio"],
         "historial": motor.historial(conn, turno_id)[-3:]},
    )  # fmt: skip


@app.post("/turnos/{turno_id}/estado")
def cambiar_estado(request: Request, turno_id: int, asistencia: str = Form(),
                   volver: str = Form("/"), conn: psycopg.Connection = Depends(base)):  # fmt: skip
    actor = "recepcion"
    if request.state.usuario["rol"] == "medico":
        # El médico sólo mueve sus propios turnos, y no marca ausencias.
        actor = "medico"
        t = buscar_turno(conn, turno_id)
        if t is None or ajeno(request, t) or asistencia not in ("en_sala", "en_consulta", "atendido"):
            return volver_a(volver, "No se pudo: tu usuario no tiene permiso para eso.")
    try:
        motor.marcar(conn, turno_id, asistencia, actor=actor)
    except motor.ErrorDeAgenda as e:
        return volver_a(volver, f"No se pudo: {e}.")
    return volver_a(volver)


@app.post("/turnos/{turno_id}/confirmo")
def confirmo(turno_id: int, volver: str = Form("/"), conn: psycopg.Connection = Depends(base)):
    try:
        motor.paciente_confirmo(conn, turno_id, actor="recepcion")
    except motor.ErrorDeAgenda as e:
        return volver_a(volver, f"No se pudo: {e}.")
    return volver_a(volver)


@app.post("/turnos/{turno_id}/cancelar")
def cancelar(turno_id: int, motivo: str = Form(""), conn: psycopg.Connection = Depends(base)):
    try:
        t = motor.cancelar(conn, turno_id, motivo=motivo or None, actor="recepcion")
    except motor.ErrorDeAgenda as e:
        return volver_a(f"/turnos/{turno_id}", f"No se pudo cancelar: {e}.")
    return volver_a(f"/?fecha={t.inicio.astimezone(ZONA).date().isoformat()}", "Turno cancelado.")


@app.get("/turnos/{turno_id}/mover", response_class=HTMLResponse)
def mover_form(request: Request, turno_id: int, fecha: str | None = None, aviso: str = "",
               conn: psycopg.Connection = Depends(base)):  # fmt: skip
    t = buscar_turno(conn, turno_id)
    if t is None:
        return no_existe(request)
    d = leer_fecha(fecha) if fecha else t["inicio"].astimezone(ZONA).date()
    libres = motor.horarios_disponibles(
        conn, medico_id=t["medico_id"], tipo_consulta_id=t["tipo_consulta_id"], desde=d, hasta=d,
        incluir_hora_pasada=True,
    )  # fmt: skip
    return plantillas.TemplateResponse(
        request,
        "mover.html",
        {"t": t, "fecha": d, "libres": libres, "aviso": aviso, "hoy": hoy(),
         "clave": uuid.uuid4().hex},
    )  # fmt: skip


@app.post("/turnos/{turno_id}/mover")
def mover(turno_id: int, fecha: str = Form(), hora: str = Form(""), clave: str = Form(),
          conn: psycopg.Connection = Depends(base)):  # fmt: skip
    d = leer_fecha(fecha)
    aqui = f"/turnos/{turno_id}/mover?fecha={d.isoformat()}"
    try:
        inicio = datetime.combine(d, time.fromisoformat(hora), ZONA)
    except ValueError:
        return volver_a(aqui, "Elegí un horario de la lista.")
    try:
        sede = sede_para(conn, buscar_turno(conn, turno_id)["medico_id"], inicio)
        nuevo = motor.reprogramar(
            conn, turno_id, nuevo_inicio=inicio, clave=clave, sede_id=sede, actor="recepcion"
        )
    except (motor.ErrorDeAgenda, TypeError) as e:
        return volver_a(aqui, f"No se pudo cambiar: {e}.")
    return volver_a(f"/turnos/{nuevo.id}", f"Turno pasado al {d.strftime('%d/%m')} a las {hora}.")


@app.get("/buscar", response_class=HTMLResponse)
def buscar(request: Request, medico: str | None = None, tipo: str | None = None,
           desde: str | None = None, conn: psycopg.Connection = Depends(base)):  # fmt: skip
    op = opciones(conn)
    d = max(leer_fecha(desde), hoy())
    tipo_id = entero(tipo) or (op["tipos"][0]["id"] if op["tipos"] else None)
    medico_id = entero(medico)
    resultados = []
    if tipo_id:
        for m in op["medicos"]:
            if medico_id in (None, m["id"]):
                for h in motor.proximos_horarios(
                    conn, medico_id=m["id"], tipo_consulta_id=tipo_id, desde=d, cantidad=10
                ):
                    resultados.append({"medico": m, "inicio": h.inicio})
    resultados.sort(key=lambda r: r["inicio"])
    return plantillas.TemplateResponse(
        request,
        "buscar.html",
        {**op, "medico": medico_id, "tipo": tipo_id, "desde": d, "hoy": hoy(),
         "resultados": resultados[:12], "mas_1s": d + timedelta(weeks=1),
         "mas_1m": d + timedelta(days=30), "mas_3m": d + timedelta(days=91)},
    )  # fmt: skip


@app.exception_handler(psycopg.OperationalError)
def sin_base(request: Request, _: Exception):
    return plantillas.TemplateResponse(
        request,
        "error.html",
        {"titulo": "No se pudo abrir la agenda",
         "detalle": "No hay conexión con la base de datos. Ningún cambio se guardó."},
        status_code=503,
    )  # fmt: skip


@app.exception_handler(Exception)
def error_inesperado(request: Request, _: Exception):
    return plantillas.TemplateResponse(
        request,
        "error.html",
        {"titulo": "Algo falló al armar esta pantalla",
         "detalle": "El último cambio no se guardó. Si se repite, avisá a quien mantiene el sistema."},
        status_code=500,
    )  # fmt: skip


@app.exception_handler(NecesitaEntrar)
def a_entrar(request: Request, _: Exception):
    destino = "/entrar"
    if request.method == "GET" and request.url.path != "/":
        destino += "?" + urlencode({"volver": request.url.path})
    return RedirectResponse(destino, status_code=303)


@app.exception_handler(DebeCambiarClave)
def a_cambiar_clave(request: Request, _: Exception):
    return RedirectResponse("/clave", status_code=303)


@app.exception_handler(SinPermiso)
def sin_permiso(request: Request, e: Exception):
    return plantillas.TemplateResponse(
        request, "error.html", {"titulo": "No se puede", "detalle": str(e)}, status_code=403
    )


# --- Entrar, salir y claves ---


@app.get("/entrar", response_class=HTMLResponse)
def entrar_form(request: Request, volver: str = "/"):
    if request.state.usuario:
        return volver_a(volver)
    return plantillas.TemplateResponse(request, "entrar.html", {"volver": volver, "usuario": ""})


@app.post("/entrar")
def entrar(request: Request, usuario: str = Form(""), clave: str = Form(""),
           volver: str = Form("/"), conn: psycopg.Connection = Depends(base)):  # fmt: skip
    try:
        token = acceso.ingresar(conn, usuario, clave)
    except acceso.ErrorDeAcceso as e:
        return plantillas.TemplateResponse(
            request, "entrar.html",
            {"volver": volver, "usuario": usuario.strip()[:80], "error": f"{e}."},
            status_code=401,
        )  # fmt: skip
    respuesta = volver_a(volver)
    respuesta.set_cookie(GALLETA, token, max_age=acceso.HORAS_DE_SESION * 3600, httponly=True,
                         samesite="lax", secure=SOLO_HTTPS, path="/")  # fmt: skip
    return respuesta


@app.post("/salir")
def salir(request: Request, conn: psycopg.Connection = Depends(base)):
    acceso.salir(conn, request.cookies.get(GALLETA))
    respuesta = RedirectResponse("/entrar", status_code=303)
    respuesta.delete_cookie(GALLETA, path="/")
    return respuesta


@app.get("/clave", response_class=HTMLResponse)
def clave_form(request: Request, aviso: str = ""):
    return plantillas.TemplateResponse(request, "clave.html", {"aviso": aviso})


@app.post("/clave")
def clave_cambiar(request: Request, actual: str = Form(""), nueva: str = Form(""),
                  repetida: str = Form(""), conn: psycopg.Connection = Depends(base)):  # fmt: skip
    yo = request.state.usuario
    guardada = conn.execute("SELECT clave_hash FROM usuarios WHERE id = %s", (yo["id"],)).fetchone()
    error = None
    if not acceso.verificar_clave(actual, guardada["clave_hash"]):
        error = "La clave actual no es correcta"
    elif nueva != repetida:
        error = "Las dos claves nuevas no coinciden"
    elif nueva == actual:
        error = "La clave nueva tiene que ser distinta de la actual"
    else:
        try:
            acceso.cambiar_clave(conn, yo["id"], nueva, conservar=request.cookies.get(GALLETA))
        except acceso.ErrorDeAcceso as e:
            error = str(e)
    if error:
        return plantillas.TemplateResponse(
            request, "clave.html", {"error": f"{error}."}, status_code=422
        )
    return volver_a("/", "Clave cambiada.")


# --- Personas que usan el sistema (sólo administrador) ---


def pantalla_usuarios(request: Request, conn: psycopg.Connection, estado: int = 200, **extra):
    personas = conn.execute(
        """SELECT u.id, u.usuario, u.nombre, u.rol, u.activo, u.ultimo_ingreso,
                  u.debe_cambiar_clave, u.bloqueado_hasta > now() AS bloqueado, m.nombre AS medico
           FROM usuarios u LEFT JOIN medicos m ON m.id = u.medico_id
           ORDER BY u.activo DESC, u.nombre"""
    ).fetchall()
    medicos = conn.execute("SELECT id, nombre FROM medicos WHERE activo ORDER BY nombre").fetchall()
    return plantillas.TemplateResponse(
        request, "usuarios.html", {"personas": personas, "medicos": medicos, "v": {}, **extra},
        status_code=estado,
    )  # fmt: skip


@app.get("/usuarios", response_class=HTMLResponse)
def usuarios(request: Request, aviso: str = "", conn: psycopg.Connection = Depends(base)):
    return pantalla_usuarios(request, conn, aviso=aviso)


@app.post("/usuarios")
def usuarios_crear(request: Request, usuario: str = Form(""), nombre: str = Form(""),
                   rol: str = Form(""), medico: str = Form(""), clave: str = Form(""),
                   conn: psycopg.Connection = Depends(base)):  # fmt: skip
    try:
        acceso.crear_usuario(
            conn, usuario=usuario, nombre=nombre, rol=rol, clave=clave,
            medico_id=entero(medico) if rol == "medico" else None,
        )  # fmt: skip
    except acceso.ErrorDeAcceso as e:
        v = {"usuario": usuario, "nombre": nombre, "rol": rol, "medico": entero(medico)}
        return pantalla_usuarios(request, conn, 422, error=f"{e}.", v=v)
    return volver_a("/usuarios", "Persona agregada. Al entrar por primera vez va a elegir su clave.")


@app.post("/usuarios/{usuario_id}/clave")
def usuarios_clave(request: Request, usuario_id: int, clave: str = Form(""),
                   conn: psycopg.Connection = Depends(base)):  # fmt: skip
    try:
        acceso.cambiar_clave(conn, usuario_id, clave, debe_cambiar_clave=True)
    except acceso.ErrorDeAcceso as e:
        return volver_a("/usuarios", f"No se cambió la clave: {e}.")
    return volver_a("/usuarios", "Clave provisoria guardada. Sus sesiones abiertas se cerraron.")


@app.post("/usuarios/{usuario_id}/activo")
def usuarios_activo(request: Request, usuario_id: int, activo: str = Form(""),
                    conn: psycopg.Connection = Depends(base)):  # fmt: skip
    if usuario_id == request.state.usuario["id"] and not activo:
        return volver_a("/usuarios", "No podés darte de baja a vos mismo.")
    try:
        acceso.activar(conn, usuario_id, bool(activo))
    except acceso.ErrorDeAcceso as e:
        return volver_a("/usuarios", f"No se pudo: {e}.")
    return volver_a("/usuarios", "Listo." if activo else "Persona dada de baja. Ya no puede entrar.")


# --- Configuración del centro (sólo administrador) ---


def _config(destino: str, accion, bien: str) -> RedirectResponse:
    """Ejecuta un cambio de configuración y vuelve a la pantalla con el resultado."""
    try:
        accion()
    except configuracion.ErrorDeConfiguracion as e:
        return volver_a(destino, f"No se guardó: {e}.")
    return volver_a(destino, bien)


@app.get("/config", response_class=HTMLResponse)
def config(request: Request, aviso: str = "", conn: psycopg.Connection = Depends(base)):
    medicos = conn.execute(
        """SELECT m.*, (SELECT count(*) FROM horarios h WHERE h.medico_id = m.id
                         AND (h.vigente_hasta IS NULL OR h.vigente_hasta >= current_date)) AS franjas
           FROM medicos m ORDER BY m.activo DESC, m.nombre"""
    ).fetchall()
    return plantillas.TemplateResponse(
        request,
        "config.html",
        {
            "aviso": aviso,
            "medicos": medicos,
            "tipos": conn.execute("SELECT * FROM tipos_consulta ORDER BY id").fetchall(),
            "sedes": conn.execute("SELECT * FROM sedes ORDER BY id").fetchall(),
            "revisar": configuracion.turnos_para_revisar(conn),
        },
    )


@app.post("/config/sedes")
def config_sede_nueva(nombre: str = Form(""), direccion: str = Form(""),
                      conn: psycopg.Connection = Depends(base)):  # fmt: skip
    return _config("/config#sede", lambda: configuracion.guardar_sede(conn, None, nombre, direccion),
                   "Sede agregada.")  # fmt: skip


@app.post("/config/sedes/{sede_id}")
def config_sede(sede_id: int, nombre: str = Form(""), direccion: str = Form(""),
                conn: psycopg.Connection = Depends(base)):  # fmt: skip
    return _config("/config#sede", lambda: configuracion.guardar_sede(conn, sede_id, nombre, direccion),
                   "Sede guardada.")  # fmt: skip


@app.post("/config/tipos")
def config_tipo_nuevo(nombre: str = Form(""), duracion: str = Form(""), reposicion: str = Form("0"),
                      por_bot: str = Form(""), conn: psycopg.Connection = Depends(base)):  # fmt: skip
    return _config("/config#tipos", lambda: configuracion.guardar_tipo(
        conn, None, nombre=nombre, duracion_min=duracion, reposicion_min=reposicion,
        reservable_por_bot=bool(por_bot)), "Tipo de consulta agregado.")  # fmt: skip


@app.post("/config/tipos/{tipo_id}")
def config_tipo(tipo_id: int, nombre: str = Form(""), duracion: str = Form(""),
                reposicion: str = Form("0"), por_bot: str = Form(""),
                conn: psycopg.Connection = Depends(base)):  # fmt: skip
    return _config("/config#tipos", lambda: configuracion.guardar_tipo(
        conn, tipo_id, nombre=nombre, duracion_min=duracion, reposicion_min=reposicion,
        reservable_por_bot=bool(por_bot)),
        "Tipo de consulta guardado. Vale para los turnos que se den desde ahora.")  # fmt: skip


@app.post("/config/medicos")
def config_medico_nuevo(nombre: str = Form(""), especialidad: str = Form(""),
                        conn: psycopg.Connection = Depends(base)):  # fmt: skip
    try:
        nuevo = configuracion.guardar_medico(conn, None, nombre=nombre, especialidad=especialidad)
    except configuracion.ErrorDeConfiguracion as e:
        return volver_a("/config", f"No se guardó: {e}.")
    return volver_a(f"/config/medicos/{nuevo}", "Médico agregado. Ahora cargale el horario.")


def _licencias(conn: psycopg.Connection, medico_id: int) -> list[dict]:
    filas = conn.execute(
        """SELECT id, lower(periodo) AS desde, upper(periodo) AS hasta, origen
           FROM bloqueos WHERE medico_id = %s AND upper(periodo) > now()
           ORDER BY lower(periodo)""",
        (medico_id,),
    ).fetchall()
    for f in filas:
        f["desde"], f["hasta"] = f["desde"].astimezone(ZONA), f["hasta"].astimezone(ZONA)
        # Una licencia de días completos termina a la medianoche: se muestra el último día.
        f["dias_completos"] = f["desde"].time() == f["hasta"].time() == time.min
        f["ultimo"] = (f["hasta"] - timedelta(days=1)).date()
    return filas


@app.get("/config/medicos/{medico_id}", response_class=HTMLResponse)
def config_medico(request: Request, medico_id: int, aviso: str = "",
                  conn: psycopg.Connection = Depends(base)):  # fmt: skip
    m = conn.execute("SELECT * FROM medicos WHERE id = %s", (medico_id,)).fetchone()
    if m is None:
        return no_existe(request)
    franjas = conn.execute(
        """SELECT h.id, h.dia_semana, h.hora_desde, h.hora_hasta, s.nombre AS sede
           FROM horarios h JOIN sedes s ON s.id = h.sede_id
           WHERE h.medico_id = %s AND (h.vigente_hasta IS NULL OR h.vigente_hasta >= %s)
           ORDER BY h.dia_semana, h.hora_desde""",
        (medico_id, hoy()),
    ).fetchall()
    semana = [{"numero": n + 1, "nombre": DIAS[n].capitalize(),
               "franjas": [f for f in franjas if f["dia_semana"] == n + 1]} for n in range(7)]  # fmt: skip
    return plantillas.TemplateResponse(
        request,
        "config_medico.html",
        {
            "aviso": aviso,
            "m": m,
            "semana": semana,
            "sedes": conn.execute("SELECT id, nombre FROM sedes ORDER BY id").fetchall(),
            "licencias": _licencias(conn, medico_id),
            "extras": conn.execute(
                """SELECT e.id, e.fecha, e.hora_desde, e.hora_hasta, s.nombre AS sede
                   FROM excepciones_horario e JOIN sedes s ON s.id = e.sede_id
                   WHERE e.medico_id = %s AND e.fecha >= %s ORDER BY e.fecha, e.hora_desde""",
                (medico_id, hoy()),
            ).fetchall(),
            "revisar": configuracion.turnos_para_revisar(conn, medico_id),
            "hoy": hoy(),
        },
    )


@app.post("/config/medicos/{medico_id}")
def config_medico_guardar(medico_id: int, nombre: str = Form(""), especialidad: str = Form(""),
                          sobreturnos: str = Form("2"), activo: str = Form(""),
                          conn: psycopg.Connection = Depends(base)):  # fmt: skip
    return _config(f"/config/medicos/{medico_id}", lambda: configuracion.guardar_medico(
        conn, medico_id, nombre=nombre, especialidad=especialidad,
        sobreturnos_por_dia=sobreturnos, activo=bool(activo)), "Datos guardados.")  # fmt: skip


@app.post("/config/medicos/{medico_id}/franjas")
def config_franja(medico_id: int, sede: str = Form(""), dia: str = Form(""),
                  desde: str = Form(""), hasta: str = Form(""),
                  conn: psycopg.Connection = Depends(base)):  # fmt: skip
    return _config(f"/config/medicos/{medico_id}#horario", lambda: configuracion.agregar_franja(
        conn, medico_id=medico_id, sede_id=entero(sede) or 0, dia_semana=dia, hora_desde=desde,
        hora_hasta=hasta), "Horario agregado. Vale desde hoy.")  # fmt: skip


@app.post("/config/franjas/{franja_id}/quitar")
def config_franja_quitar(franja_id: int, conn: psycopg.Connection = Depends(base)):
    try:
        medico_id = configuracion.quitar_franja(conn, franja_id)
    except configuracion.ErrorDeConfiguracion as e:
        return volver_a("/config", f"No se guardó: {e}.")
    quedan = len(configuracion.turnos_para_revisar(conn, medico_id))
    aviso = "Horario quitado." + (f" Quedaron {quedan} turnos para revisar." if quedan else "")
    return volver_a(f"/config/medicos/{medico_id}#horario", aviso)


@app.post("/config/medicos/{medico_id}/licencias")
def config_licencia(medico_id: int, desde: str = Form(""), hasta: str = Form(""),
                    hora_desde: str = Form(""), hora_hasta: str = Form(""),
                    conn: psycopg.Connection = Depends(base)):  # fmt: skip
    try:
        adentro = configuracion.agregar_licencia(conn, medico_id=medico_id, desde=desde, hasta=hasta,
                                                 hora_desde=hora_desde, hora_hasta=hora_hasta)  # fmt: skip
    except (configuracion.ErrorDeConfiguracion, motor.ErrorDeAgenda) as e:
        return volver_a(f"/config/medicos/{medico_id}#licencias", f"No se guardó: {e}.")
    aviso = "Licencia cargada. Esos horarios ya no se ofrecen."
    if adentro:
        aviso += f" Hay {len(adentro)} turnos ya dados en esas fechas: están en «Turnos para revisar»."
    return volver_a(f"/config/medicos/{medico_id}#licencias", aviso)


@app.post("/config/licencias/{bloqueo_id}/quitar")
def config_licencia_quitar(bloqueo_id: int, conn: psycopg.Connection = Depends(base)):
    try:
        medico_id = configuracion.quitar_licencia(conn, bloqueo_id)
    except configuracion.ErrorDeConfiguracion as e:
        return volver_a("/config", f"No se guardó: {e}.")
    return volver_a(f"/config/medicos/{medico_id}#licencias", "Licencia quitada.")


@app.post("/config/medicos/{medico_id}/extras")
def config_extra(medico_id: int, sede: str = Form(""), fecha: str = Form(""),
                 desde: str = Form(""), hasta: str = Form(""),
                 conn: psycopg.Connection = Depends(base)):  # fmt: skip
    return _config(f"/config/medicos/{medico_id}#extras", lambda: configuracion.agregar_dia_extra(
        conn, medico_id=medico_id, sede_id=entero(sede) or 0, fecha=fecha, hora_desde=desde,
        hora_hasta=hasta), "Día extra cargado.")  # fmt: skip


@app.post("/config/extras/{extra_id}/quitar")
def config_extra_quitar(extra_id: int, conn: psycopg.Connection = Depends(base)):
    try:
        medico_id = configuracion.quitar_dia_extra(conn, extra_id)
    except configuracion.ErrorDeConfiguracion as e:
        return volver_a("/config", f"No se guardó: {e}.")
    return volver_a(f"/config/medicos/{medico_id}#extras", "Día extra quitado.")
