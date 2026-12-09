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


@dataclass(frozen=True)
class Horario:
    inicio: datetime
    fin: datetime
    sede_id: int


_COLUMNAS = """id, medico_id, sede_id, tipo_consulta_id, paciente_id,
               lower(periodo) AS inicio, upper(periodo) AS fin, estado, vence_en"""


def _turno(fila: dict) -> Turno:
    return Turno(**fila)


def _tomar_agenda_del_medico(cur: psycopg.Cursor, medico_id: int) -> None:
    """Hace esperar a cualquier otro cambio en la agenda del mismo médico.

    Así, comprobar bloqueos y escribir el turno ocurren sin que otro proceso
    se meta en el medio. Se libera sola al terminar la transacción.
    """
    cur.execute("SELECT pg_advisory_xact_lock(%s)", (medico_id,))


def _vencer(cur: psycopg.Cursor, medico_id: int | None = None) -> int:
    cur.execute(
        """UPDATE turnos SET estado = 'vencido', vence_en = NULL, actualizado = now()
           WHERE estado = 'temporal' AND vence_en <= now()
             AND (%(m)s::int IS NULL OR medico_id = %(m)s)""",
        {"m": medico_id},
    )
    return cur.rowcount


def vencer_reservas(conn: psycopg.Connection) -> int:
    """Libera las reservas temporales vencidas. Devuelve cuántas liberó."""
    with conn.transaction(), conn.cursor() as cur:
        return _vencer(cur)


def _duracion(cur: psycopg.Cursor, tipo_consulta_id: int) -> timedelta:
    cur.execute("SELECT duracion_min FROM tipos_consulta WHERE id = %s", (tipo_consulta_id,))
    fila = cur.fetchone()
    if fila is None:
        raise ErrorDeAgenda("Tipo de consulta inexistente")
    return timedelta(minutes=fila["duracion_min"])


def _dentro_de_horario(
    cur: psycopg.Cursor, medico_id: int, sede_id: int, inicio: datetime, fin: datetime
) -> bool:
    local_inicio, local_fin = inicio.astimezone(ZONA), fin.astimezone(ZONA)
    if local_inicio.date() != local_fin.date():
        return False
    cur.execute(
        """SELECT 1 FROM horarios
           WHERE medico_id = %s AND sede_id = %s AND dia_semana = %s
             AND hora_desde <= %s AND hora_hasta >= %s
             AND vigente_desde <= %s AND (vigente_hasta IS NULL OR vigente_hasta >= %s)""",
        (
            medico_id,
            sede_id,
            local_inicio.isoweekday(),
            local_inicio.time(),
            local_fin.time(),
            local_inicio.date(),
            local_inicio.date(),
        ),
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
) -> Turno:
    if inicio.tzinfo is None:
        raise ErrorDeAgenda("La hora de inicio debe indicar zona horaria")
    fin = inicio + _duracion(cur, tipo_consulta_id)
    _tomar_agenda_del_medico(cur, medico_id)
    _vencer(cur, medico_id)

    if clave is not None:
        cur.execute(f"SELECT {_COLUMNAS} FROM turnos WHERE clave_idempotencia = %s", (clave,))
        previo = cur.fetchone()
        if previo is not None:
            return _turno(previo)

    cur.execute("SELECT now() AS ahora")
    if inicio <= cur.fetchone()["ahora"]:
        raise FueraDeHorario("Ese horario ya pasó")
    if not _dentro_de_horario(cur, medico_id, sede_id, inicio, fin):
        raise FueraDeHorario("El médico no atiende en ese horario y sede")

    cur.execute(
        "SELECT 1 FROM bloqueos WHERE medico_id = %s AND periodo && tstzrange(%s, %s)",
        (medico_id, inicio, fin),
    )
    if cur.fetchone() is not None:
        raise HorarioNoDisponible("El médico no atiende en ese horario")

    vence = "now() + make_interval(mins => %(min)s)" if estado == "temporal" else "NULL"
    try:
        with cur.connection.transaction():
            cur.execute(
                f"""INSERT INTO turnos (medico_id, sede_id, tipo_consulta_id, paciente_id,
                                        periodo, estado, vence_en, clave_idempotencia, origen)
                    VALUES (%(medico)s, %(sede)s, %(tipo)s, %(paciente)s,
                            tstzrange(%(inicio)s, %(fin)s), %(estado)s, {vence},
                            %(clave)s, %(origen)s)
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
                },
            )
            return _turno(cur.fetchone())
    except errors.ExclusionViolation:
        raise HorarioNoDisponible("Ese horario ya fue tomado") from None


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
        )


def _buscar(cur: psycopg.Cursor, turno_id: int) -> Turno:
    cur.execute(f"SELECT {_COLUMNAS} FROM turnos WHERE id = %s FOR UPDATE", (turno_id,))
    fila = cur.fetchone()
    if fila is None:
        raise TurnoInexistente("No existe ese turno")
    return _turno(fila)


def confirmar(conn: psycopg.Connection, turno_id: int) -> Turno:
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
        return _turno(fila)


def cancelar(conn: psycopg.Connection, turno_id: int) -> Turno:
    """Cancela un turno y libera su horario. Cancelar dos veces no cambia nada."""
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        turno = _buscar(cur, turno_id)
        if turno.estado in ("cancelado", "vencido"):
            return turno
        cur.execute(
            f"""UPDATE turnos SET estado = 'cancelado', vence_en = NULL, actualizado = now()
                WHERE id = %s RETURNING {_COLUMNAS}""",
            (turno_id,),
        )
        return _turno(cur.fetchone())


def reprogramar(
    conn: psycopg.Connection,
    turno_id: int,
    *,
    nuevo_inicio: datetime,
    clave: str,
    sede_id: int | None = None,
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
        if actual.estado != "confirmado":
            raise ErrorDeAgenda("Sólo se puede cambiar un turno confirmado")
        # El turno actual se cancela primero para que no choque consigo mismo
        # cuando el horario nuevo se superpone con el viejo. Si el nuevo falla,
        # la transacción entera se deshace y la cancelación también.
        cur.execute(
            "UPDATE turnos SET estado = 'cancelado', actualizado = now() WHERE id = %s",
            (turno_id,),
        )
        return _insertar_turno(
            cur,
            medico_id=actual.medico_id,
            sede_id=sede_id or actual.sede_id,
            tipo_consulta_id=actual.tipo_consulta_id,
            paciente_id=actual.paciente_id,
            inicio=nuevo_inicio,
            estado="confirmado",
            clave=clave,
            origen="whatsapp",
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
) -> list[Horario]:
    """Lista los horarios libres de un médico entre dos fechas, inclusive.

    Descarta lo ya pasado, lo ocupado por turnos activos (las reservas
    temporales vencidas no cuentan) y lo cubierto por bloqueos.
    """
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        duracion = _duracion(cur, tipo_consulta_id)
        cur.execute(
            """SELECT sede_id, dia_semana, hora_desde, hora_hasta, vigente_desde, vigente_hasta
               FROM horarios WHERE medico_id = %s AND (%s::int IS NULL OR sede_id = %s)""",
            (medico_id, sede_id, sede_id),
        )
        franjas = cur.fetchall()
        inicio_rango = datetime.combine(desde, datetime.min.time(), ZONA)
        fin_rango = datetime.combine(hasta + timedelta(days=1), datetime.min.time(), ZONA)
        cur.execute(
            """SELECT lower(periodo) AS inicio, upper(periodo) AS fin FROM turnos
               WHERE medico_id = %(m)s AND periodo && tstzrange(%(a)s, %(b)s)
                 AND (estado = 'confirmado' OR (estado = 'temporal' AND vence_en > now()))
               UNION ALL
               SELECT lower(periodo), upper(periodo) FROM bloqueos
               WHERE medico_id = %(m)s AND periodo && tstzrange(%(a)s, %(b)s)""",
            {"m": medico_id, "a": inicio_rango, "b": fin_rango},
        )
        ocupados = [(f["inicio"], f["fin"]) for f in cur.fetchall()]
        cur.execute("SELECT now() AS ahora")
        ahora = cur.fetchone()["ahora"]

    libres: list[Horario] = []
    dia = desde
    while dia <= hasta:
        for f in franjas:
            if f["dia_semana"] != dia.isoweekday() or dia < f["vigente_desde"]:
                continue
            if f["vigente_hasta"] is not None and dia > f["vigente_hasta"]:
                continue
            inicio = datetime.combine(dia, f["hora_desde"], ZONA)
            cierre = datetime.combine(dia, f["hora_hasta"], ZONA)
            while inicio + duracion <= cierre:
                fin = inicio + duracion
                if inicio > ahora and not any(a < fin and inicio < b for a, b in ocupados):
                    libres.append(Horario(inicio, fin, f["sede_id"]))
                inicio = fin
        dia += timedelta(days=1)
    return sorted(libres, key=lambda h: h.inicio)
