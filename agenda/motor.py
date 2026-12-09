"""Motor de la agenda oficial de turnos.

Cada función recibe una conexión de psycopg y hace su trabajo en una sola
transacción. La regla que impide dobles reservas vive en la base
(restricción turnos_sin_superposicion); este módulo la traduce a errores
claros y agrega las reglas de horarios, bloqueos y vencimientos.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import psycopg
from psycopg import errors
from psycopg.rows import dict_row

ZONA = ZoneInfo("America/Argentina/Buenos_Aires")
MINUTOS_RESERVA_TEMPORAL = 5


class ErrorDeAgenda(Exception):
    """Error esperable de la agenda, con un motivo para mostrar."""


class HorarioNoDisponible(ErrorDeAgenda):
    pass


class FueraDeHorario(ErrorDeAgenda):
    pass


class ReservaVencida(ErrorDeAgenda):
    pass


class TurnoInexistente(ErrorDeAgenda):
    pass


class SobreturnosAgotados(ErrorDeAgenda):
    pass


ASISTENCIAS = (
    "pendiente",
    "en_sala",
    "en_consulta",
    "atendido",
    "ausente_con_aviso",
    "ausente_sin_aviso",
)
MOTIVOS_CANCELACION = ("paciente", "medico", "centro", "error_de_carga")


@dataclass(frozen=True)
class Turno:
    id: int
    medico_id: int
    sede_id: int
    tipo_consulta_id: int
    paciente_id: int
    inicio: datetime
    fin: datetime
    estado: str
    vence_en: datetime | None
    asistencia: str = "pendiente"
    sobreturno: bool = False


@dataclass(frozen=True)
class Horario:
    inicio: datetime
    fin: datetime
    sede_id: int


_COLUMNAS = """id, medico_id, sede_id, tipo_consulta_id, paciente_id,
               lower(periodo) AS inicio, upper(periodo) AS fin, estado, vence_en,
               asistencia, sobreturno"""


def _turno(fila: dict) -> Turno:
    return Turno(**fila)


def _anotar(
    cur: psycopg.Cursor, turno_id: int, actor: str, accion: str, detalle: str | None = None
) -> None:
    """Agrega un renglón al historial del turno."""
    cur.execute(
        "INSERT INTO turnos_historial (turno_id, actor, accion, detalle) VALUES (%s, %s, %s, %s)",
        (turno_id, actor, accion, detalle),
    )


def _hora(momento: datetime) -> str:
    return momento.astimezone(ZONA).strftime("%d/%m/%Y %H:%M")


def _tomar_agenda_del_medico(cur: psycopg.Cursor, medico_id: int) -> None:
    """Hace esperar a cualquier otro cambio en la agenda del mismo médico.

    Así, comprobar bloqueos y escribir el turno ocurren sin que otro proceso
    se meta en el medio. Se libera sola al terminar la transacción.
    """
    cur.execute("SELECT pg_advisory_xact_lock(%s)", (medico_id,))


def _vencer(cur: psycopg.Cursor, medico_id: int | None = None) -> int:
    cur.execute(
        """WITH v AS (
               UPDATE turnos SET estado = 'vencido', vence_en = NULL, actualizado = now()
               WHERE estado = 'temporal' AND vence_en <= now()
                 AND (%(m)s::int IS NULL OR medico_id = %(m)s)
               RETURNING id)
           INSERT INTO turnos_historial (turno_id, actor, accion)
           SELECT id, 'sistema', 'reserva vencida' FROM v""",
        {"m": medico_id},
    )
    return cur.rowcount


def vencer_reservas(conn: psycopg.Connection) -> int:
    """Libera las reservas temporales vencidas. Devuelve cuántas liberó."""
    with conn.transaction(), conn.cursor() as cur:
        return _vencer(cur)


def _duracion(cur: psycopg.Cursor, tipo_consulta_id: int) -> tuple[timedelta, timedelta]:
    """Devuelve (duración de la consulta, tiempo de reposición posterior)."""
    cur.execute(
        "SELECT duracion_min, reposicion_min FROM tipos_consulta WHERE id = %s",
        (tipo_consulta_id,),
    )
    fila = cur.fetchone()
    if fila is None:
        raise ErrorDeAgenda("Tipo de consulta inexistente")
    return timedelta(minutes=fila["duracion_min"]), timedelta(minutes=fila["reposicion_min"])


def _dentro_de_horario(
    cur: psycopg.Cursor, medico_id: int, sede_id: int, inicio: datetime, fin: datetime
) -> bool:
    local_inicio, local_fin = inicio.astimezone(ZONA), fin.astimezone(ZONA)
    if local_inicio.date() != local_fin.date():
        return False
    # A un médico dado de baja no se le dan turnos nuevos.
    cur.execute("SELECT 1 FROM medicos WHERE id = %s AND activo", (medico_id,))
    if cur.fetchone() is None:
        return False
    cur.execute(
        """SELECT 1 FROM horarios
           WHERE medico_id = %(m)s AND sede_id = %(s)s AND dia_semana = %(dia)s
             AND hora_desde <= %(desde)s AND hora_hasta >= %(hasta)s
             AND vigente_desde <= %(fecha)s
             AND (vigente_hasta IS NULL OR vigente_hasta >= %(fecha)s)
           UNION ALL
           SELECT 1 FROM excepciones_horario
           WHERE medico_id = %(m)s AND sede_id = %(s)s AND fecha = %(fecha)s
             AND hora_desde <= %(desde)s AND hora_hasta >= %(hasta)s""",
        {
            "m": medico_id,
            "s": sede_id,
            "dia": local_inicio.isoweekday(),
            "desde": local_inicio.time(),
            "hasta": local_fin.time(),
            "fecha": local_inicio.date(),
        },
    )
    return cur.fetchone() is not None


def _insertar_turno(
    cur: psycopg.Cursor,
    *,
    medico_id: int,
    sede_id: int,
    tipo_consulta_id: int,
    paciente_id: int,
    inicio: datetime,
    estado: str,
    clave: str | None,
    origen: str,
    actor: str,
    sobreturno: bool = False,
) -> Turno:
    if inicio.tzinfo is None:
        raise ErrorDeAgenda("La hora de inicio debe indicar zona horaria")
    duracion, reposicion = _duracion(cur, tipo_consulta_id)
    fin_consulta = inicio + duracion
    # El turno ocupa también su tiempo de reposición: nadie puede reservar ahí.
    fin = fin_consulta + reposicion
    _tomar_agenda_del_medico(cur, medico_id)
    _vencer(cur, medico_id)

    if clave is not None:
        cur.execute(f"SELECT {_COLUMNAS} FROM turnos WHERE clave_idempotencia = %s", (clave,))
        previo = cur.fetchone()
        if previo is not None:
            return _turno(previo)

    cur.execute("SELECT now() AS ahora")
    ahora = cur.fetchone()["ahora"]
    if actor == "recepcion":
        # Recepción puede cargar un turno de hoy aunque la hora ya haya pasado
        # (el paciente que llega sobre la hora), pero no de días anteriores.
        if inicio.astimezone(ZONA).date() < ahora.astimezone(ZONA).date():
            raise FueraDeHorario("Ese día ya pasó")
    elif inicio <= ahora:
        raise FueraDeHorario("Ese horario ya pasó")
    if not _dentro_de_horario(cur, medico_id, sede_id, inicio, fin_consulta):
        raise FueraDeHorario("El médico no atiende en ese horario y sede")

    cur.execute(
        "SELECT 1 FROM bloqueos WHERE medico_id = %s AND periodo && tstzrange(%s, %s)",
        (medico_id, inicio, fin),
    )
    if cur.fetchone() is not None:
        raise HorarioNoDisponible("El médico no atiende en ese horario")

    if sobreturno:
        _validar_sobreturno(cur, medico_id, inicio, fin)

    vence = "now() + make_interval(mins => %(min)s)" if estado == "temporal" else "NULL"
    try:
        with cur.connection.transaction():
            cur.execute(
                f"""INSERT INTO turnos (medico_id, sede_id, tipo_consulta_id, paciente_id,
                                        periodo, estado, vence_en, clave_idempotencia, origen,
                                        sobreturno)
                    VALUES (%(medico)s, %(sede)s, %(tipo)s, %(paciente)s,
                            tstzrange(%(inicio)s, %(fin)s), %(estado)s, {vence},
                            %(clave)s, %(origen)s, %(sobreturno)s)
                    RETURNING {_COLUMNAS}""",
                {
                    "medico": medico_id,
                    "sede": sede_id,
                    "tipo": tipo_consulta_id,
                    "paciente": paciente_id,
                    "inicio": inicio,
                    "fin": fin,
                    "estado": estado,
                    "min": MINUTOS_RESERVA_TEMPORAL,
                    "clave": clave,
                    "origen": origen,
                    "sobreturno": sobreturno,
                },
            )
            turno = _turno(cur.fetchone())
    except errors.ExclusionViolation:
        raise HorarioNoDisponible("Ese horario ya fue tomado") from None
    accion = "sobreturno dado" if sobreturno else (
        "reserva temporal" if estado == "temporal" else "turno dado"
    )
    _anotar(cur, turno.id, actor, accion, _hora(inicio))
    return turno


def _validar_sobreturno(
    cur: psycopg.Cursor, medico_id: int, inicio: datetime, fin: datetime
) -> None:
    """Un sobreturno va encima de un turno existente y respeta el tope diario."""
    cur.execute(
        """SELECT 1 FROM turnos
           WHERE medico_id = %s AND estado IN ('temporal', 'confirmado') AND NOT sobreturno
             AND periodo && tstzrange(%s, %s)""",
        (medico_id, inicio, fin),
    )
    if cur.fetchone() is None:
        raise ErrorDeAgenda("Ese horario está libre: no hace falta sobreturno")
    dia = datetime.combine(inicio.astimezone(ZONA).date(), datetime.min.time(), ZONA)
    cur.execute(
        """SELECT (SELECT sobreturnos_por_dia FROM medicos WHERE id = %(m)s) AS tope,
                  (SELECT count(*) FROM turnos
                   WHERE medico_id = %(m)s AND sobreturno AND estado = 'confirmado'
                     AND periodo && tstzrange(%(a)s, %(b)s)) AS usados""",
        {"m": medico_id, "a": dia, "b": dia + timedelta(days=1)},
    )
    fila = cur.fetchone()
    if fila["usados"] >= fila["tope"]:
        if fila["tope"] == 0:
            raise SobreturnosAgotados("Este médico no acepta sobreturnos")
        raise SobreturnosAgotados(
            f"Este médico ya tiene sus {fila['tope']} sobreturnos de ese día"
        )


def reservar_temporal(
    conn: psycopg.Connection,
    *,
    medico_id: int,
    sede_id: int,
    tipo_consulta_id: int,
    paciente_id: int,
    inicio: datetime,
    clave: str,
    origen: str = "whatsapp",
) -> Turno:
    """Guarda el horario por unos minutos mientras el paciente confirma.

    Repetir la llamada con la misma clave devuelve la misma reserva.
    """
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        return _insertar_turno(
            cur,
            medico_id=medico_id,
            sede_id=sede_id,
            tipo_consulta_id=tipo_consulta_id,
            paciente_id=paciente_id,
            inicio=inicio,
            estado="temporal",
            clave=clave,
            origen=origen,
            actor="recepcion" if origen == "panel" else "bot",
        )


def dar_turno(
    conn: psycopg.Connection,
    *,
    medico_id: int,
    sede_id: int,
    tipo_consulta_id: int,
    paciente_id: int,
    inicio: datetime,
    clave: str,
    sobreturno: bool = False,
) -> Turno:
    """Recepción da un turno ya confirmado, sin reserva temporal.

    Con sobreturno=True el turno va encima de otro, hasta el tope diario del médico.
    """
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        return _insertar_turno(
            cur,
            medico_id=medico_id,
            sede_id=sede_id,
            tipo_consulta_id=tipo_consulta_id,
            paciente_id=paciente_id,
            inicio=inicio,
            estado="confirmado",
            clave=clave,
            origen="panel",
            actor="recepcion",
            sobreturno=sobreturno,
        )


def _buscar(cur: psycopg.Cursor, turno_id: int) -> Turno:
    cur.execute(f"SELECT {_COLUMNAS} FROM turnos WHERE id = %s FOR UPDATE", (turno_id,))
    fila = cur.fetchone()
    if fila is None:
        raise TurnoInexistente("No existe ese turno")
    return _turno(fila)


def confirmar(conn: psycopg.Connection, turno_id: int, *, actor: str = "bot") -> Turno:
    """Convierte una reserva temporal vigente en turno confirmado.

    Confirmar dos veces el mismo turno no cambia nada.
    """
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        turno = _buscar(cur, turno_id)
        if turno.estado == "confirmado":
            return turno
        cur.execute(
            f"""UPDATE turnos SET estado = 'confirmado', vence_en = NULL, actualizado = now()
                WHERE id = %s AND estado = 'temporal' AND vence_en > now()
                RETURNING {_COLUMNAS}""",
            (turno_id,),
        )
        fila = cur.fetchone()
        if fila is None:
            raise ReservaVencida("La reserva venció; hay que elegir el horario de nuevo")
        _anotar(cur, turno_id, actor, "turno registrado")
        return _turno(fila)


def cancelar(
    conn: psycopg.Connection, turno_id: int, *, motivo: str | None = None, actor: str = "bot"
) -> Turno:
    """Cancela un turno y libera su horario. Cancelar dos veces no cambia nada.

    Recepción tiene que indicar el motivo, de una lista cerrada.
    """
    if motivo is not None and motivo not in MOTIVOS_CANCELACION:
        raise ErrorDeAgenda("Motivo de cancelación desconocido")
    if actor == "recepcion" and motivo is None:
        raise ErrorDeAgenda("Hay que indicar el motivo de la cancelación")
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        turno = _buscar(cur, turno_id)
        if turno.estado in ("cancelado", "vencido"):
            return turno
        if turno.asistencia in ("en_consulta", "atendido"):
            raise ErrorDeAgenda("Ese turno ya se atendió; no se puede cancelar")
        cur.execute(
            f"""UPDATE turnos SET estado = 'cancelado', vence_en = NULL, asistencia = 'pendiente',
                                  motivo_cancelacion = %s, actualizado = now()
                WHERE id = %s RETURNING {_COLUMNAS}""",
            (motivo or ("paciente" if actor in ("bot", "paciente") else None), turno_id),
        )
        fila = cur.fetchone()
        _anotar(cur, turno_id, actor, "cancelado", motivo)
        return _turno(fila)


def marcar(
    conn: psycopg.Connection, turno_id: int, asistencia: str, *, actor: str = "recepcion"
) -> Turno:
    """Registra lo que pasa el día del turno: llegó, entró, fue atendido o faltó.

    Volver a "pendiente" deshace una marca puesta por error. La hora de llegada
    y las de la consulta se guardan solas.
    """
    if asistencia not in ASISTENCIAS:
        raise ErrorDeAgenda("Estado desconocido")
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        turno = _buscar(cur, turno_id)
        if turno.estado != "confirmado":
            raise ErrorDeAgenda("Ese turno no está vigente")
        if turno.asistencia == asistencia:
            return turno
        cur.execute("SELECT now() AS ahora")
        ahora = cur.fetchone()["ahora"]
        hoy, dia_turno = ahora.astimezone(ZONA).date(), turno.inicio.astimezone(ZONA).date()
        if asistencia in ("en_sala", "en_consulta", "atendido") and dia_turno != hoy:
            raise ErrorDeAgenda("Sólo se puede marcar la llegada el día del turno")
        if asistencia == "ausente_sin_aviso" and ahora < turno.inicio:
            raise ErrorDeAgenda("No se puede marcar ausente antes de la hora del turno")
        cur.execute(
            f"""UPDATE turnos SET asistencia = %(a)s, actualizado = now(),
                    llego_en = CASE
                        WHEN %(a)s IN ('en_sala', 'en_consulta', 'atendido')
                            THEN coalesce(llego_en, now()) END,
                    inicio_consulta_en = CASE
                        WHEN %(a)s IN ('en_consulta', 'atendido')
                            THEN coalesce(inicio_consulta_en, now()) END,
                    fin_consulta_en = CASE WHEN %(a)s = 'atendido' THEN now() END
                WHERE id = %(id)s RETURNING {_COLUMNAS}""",
            {"a": asistencia, "id": turno_id},
        )
        fila = cur.fetchone()
        _anotar(cur, turno_id, actor, "estado", f"{turno.asistencia} → {asistencia}")
        return _turno(fila)


def paciente_confirmo(conn: psycopg.Connection, turno_id: int, *, actor: str = "paciente") -> None:
    """Anota que el paciente avisó que viene. No es lo mismo que haberle recordado."""
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        turno = _buscar(cur, turno_id)
        if turno.estado != "confirmado":
            raise ErrorDeAgenda("Ese turno no está vigente")
        cur.execute(
            """UPDATE turnos SET paciente_confirmo_en = now(), actualizado = now()
               WHERE id = %s AND paciente_confirmo_en IS NULL""",
            (turno_id,),
        )
        if cur.rowcount:
            _anotar(cur, turno_id, actor, "el paciente confirmó que viene")


def reprogramar(
    conn: psycopg.Connection,
    turno_id: int,
    *,
    nuevo_inicio: datetime,
    clave: str,
    sede_id: int | None = None,
    actor: str = "bot",
) -> Turno:
    """Pasa un turno confirmado a otro horario.

    El horario nuevo se registra y el anterior se libera en la misma
    transacción: si el nuevo no está disponible, el paciente conserva su turno.
    """
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        actual = _buscar(cur, turno_id)
        cur.execute(f"SELECT {_COLUMNAS} FROM turnos WHERE clave_idempotencia = %s", (clave,))
        ya_hecho = cur.fetchone()
        if ya_hecho is not None:
            return _turno(ya_hecho)
        if actual.estado != "confirmado" or actual.asistencia != "pendiente":
            raise ErrorDeAgenda("Sólo se puede cambiar un turno vigente que no empezó")
        # El turno actual se cancela primero para que no choque consigo mismo
        # cuando el horario nuevo se superpone con el viejo. Si el nuevo falla,
        # la transacción entera se deshace y la cancelación también.
        cur.execute(
            """UPDATE turnos SET estado = 'cancelado', motivo_cancelacion = 'reprogramado',
                                 actualizado = now() WHERE id = %s""",
            (turno_id,),
        )
        _anotar(cur, turno_id, actor, "reprogramado", f"pasa al {_hora(nuevo_inicio)}")
        return _insertar_turno(
            cur,
            medico_id=actual.medico_id,
            sede_id=sede_id or actual.sede_id,
            tipo_consulta_id=actual.tipo_consulta_id,
            paciente_id=actual.paciente_id,
            inicio=nuevo_inicio,
            estado="confirmado",
            clave=clave,
            origen="panel" if actor == "recepcion" else "whatsapp",
            actor=actor,
        )


def crear_bloqueo(
    conn: psycopg.Connection,
    *,
    medico_id: int,
    desde: datetime,
    hasta: datetime,
    origen: str,
) -> list[Turno]:
    """Marca un período en que el médico no atiende.

    No toca los turnos ya dados: devuelve los que quedaron en conflicto para
    que recepción decida qué hacer con cada paciente.
    """
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        _tomar_agenda_del_medico(cur, medico_id)
        cur.execute(
            "INSERT INTO bloqueos (medico_id, periodo, origen) VALUES (%s, tstzrange(%s, %s), %s)",
            (medico_id, desde, hasta, origen),
        )
        cur.execute(
            f"""SELECT {_COLUMNAS} FROM turnos
                WHERE medico_id = %s AND estado = 'confirmado'
                  AND periodo && tstzrange(%s, %s)
                ORDER BY lower(periodo)""",
            (medico_id, desde, hasta),
        )
        return [_turno(f) for f in cur.fetchall()]


def horarios_disponibles(
    conn: psycopg.Connection,
    *,
    medico_id: int,
    tipo_consulta_id: int,
    desde: date,
    hasta: date,
    sede_id: int | None = None,
    incluir_hora_pasada: bool = False,
) -> list[Horario]:
    """Lista los horarios libres de un médico entre dos fechas, inclusive.

    Descarta lo ya pasado, lo ocupado por turnos activos (las reservas
    temporales vencidas no cuentan) y lo cubierto por bloqueos.
    Con incluir_hora_pasada, recepción ve también los huecos de hoy cuya
    hora ya pasó, para cargar al paciente que llega sobre la hora.
    """
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        duracion, reposicion = _duracion(cur, tipo_consulta_id)
        cur.execute(
            """SELECT sede_id, dia_semana, hora_desde, hora_hasta, vigente_desde, vigente_hasta
               FROM horarios WHERE medico_id = %s AND (%s::int IS NULL OR sede_id = %s)
                 AND medico_id IN (SELECT id FROM medicos WHERE activo)""",
            (medico_id, sede_id, sede_id),
        )
        franjas = cur.fetchall()
        cur.execute(
            """SELECT sede_id, fecha, hora_desde, hora_hasta FROM excepciones_horario
               WHERE medico_id = %s AND (%s::int IS NULL OR sede_id = %s)
                 AND fecha BETWEEN %s AND %s
                 AND medico_id IN (SELECT id FROM medicos WHERE activo)""",
            (medico_id, sede_id, sede_id, desde, hasta),
        )
        extras = cur.fetchall()
        inicio_rango = datetime.combine(desde, datetime.min.time(), ZONA)
        fin_rango = datetime.combine(hasta + timedelta(days=1), datetime.min.time(), ZONA)
        cur.execute(
            """SELECT lower(periodo) AS inicio, upper(periodo) AS fin FROM turnos
               WHERE medico_id = %(m)s AND periodo && tstzrange(%(a)s, %(b)s)
                 AND (estado = 'confirmado' OR (estado = 'temporal' AND vence_en > now()))
                 AND NOT sobreturno
               UNION ALL
               SELECT lower(periodo), upper(periodo) FROM bloqueos
               WHERE medico_id = %(m)s AND periodo && tstzrange(%(a)s, %(b)s)""",
            {"m": medico_id, "a": inicio_rango, "b": fin_rango},
        )
        ocupados = [(f["inicio"], f["fin"]) for f in cur.fetchall()]
        cur.execute("SELECT now() AS ahora")
        ahora = cur.fetchone()["ahora"]
    if incluir_hora_pasada:
        ahora = datetime.combine(ahora.astimezone(ZONA).date(), datetime.min.time(), ZONA)
        ahora -= timedelta(seconds=1)

    libres: dict[datetime, Horario] = {}
    dia = desde
    while dia <= hasta:
        del_dia = [
            f
            for f in franjas
            if f["dia_semana"] == dia.isoweekday()
            and dia >= f["vigente_desde"]
            and (f["vigente_hasta"] is None or dia <= f["vigente_hasta"])
        ] + [e for e in extras if e["fecha"] == dia]
        for f in del_dia:
            inicio = datetime.combine(dia, f["hora_desde"], ZONA)
            cierre = datetime.combine(dia, f["hora_hasta"], ZONA)
            while inicio + duracion <= cierre:
                fin = inicio + duracion
                ocupa_hasta = fin + reposicion
                if inicio > ahora and not any(a < ocupa_hasta and inicio < b for a, b in ocupados):
                    libres.setdefault(inicio, Horario(inicio, fin, f["sede_id"]))
                inicio = ocupa_hasta
        dia += timedelta(days=1)
    return sorted(libres.values(), key=lambda h: h.inicio)


def proximos_horarios(
    conn: psycopg.Connection,
    *,
    medico_id: int,
    tipo_consulta_id: int,
    desde: date,
    cantidad: int = 8,
    dias_max: int = 120,
) -> list[Horario]:
    """Los primeros horarios libres de un médico a partir de una fecha."""
    encontrados: list[Horario] = []
    inicio = desde
    while len(encontrados) < cantidad and (inicio - desde).days < dias_max:
        fin = inicio + timedelta(days=13)
        encontrados += horarios_disponibles(
            conn, medico_id=medico_id, tipo_consulta_id=tipo_consulta_id, desde=inicio, hasta=fin
        )
        inicio = fin + timedelta(days=1)
    return encontrados[:cantidad]


def otros_turnos_del_dia(
    conn: psycopg.Connection, *, paciente_id: int, fecha: date, excluir: int | None = None
) -> list[Turno]:
    """Turnos vigentes que el paciente ya tiene ese día, para avisar antes de dar otro."""
    dia = datetime.combine(fecha, datetime.min.time(), ZONA)
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            f"""SELECT {_COLUMNAS} FROM turnos
                WHERE paciente_id = %s AND estado = 'confirmado'
                  AND periodo && tstzrange(%s, %s) AND id IS DISTINCT FROM %s
                ORDER BY lower(periodo)""",
            (paciente_id, dia, dia + timedelta(days=1), excluir),
        )
        return [_turno(f) for f in cur.fetchall()]


def historial(conn: psycopg.Connection, turno_id: int) -> list[dict]:
    """Quién hizo qué con un turno, del más viejo al más nuevo."""
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            """SELECT h.cuando, h.actor, h.accion, h.detalle, u.nombre AS persona
               FROM turnos_historial h LEFT JOIN usuarios u ON u.id = h.usuario_id
               WHERE h.turno_id = %s ORDER BY h.cuando, h.id""",
            (turno_id,),
        )
        return cur.fetchall()
