"""Configuración del centro: médicos, horarios, tipos de consulta, licencias y días extra.

Cada función valida lo que recibe y devuelve errores claros. Nada de acá
toca turnos ya dados: cuando un cambio deja turnos fuera de lugar, se listan
para que recepción decida qué hacer con cada paciente.
"""

from __future__ import annotations

from datetime import date, datetime, time, timedelta

import psycopg
from psycopg.rows import dict_row

from . import motor
from .motor import ZONA


class ErrorDeConfiguracion(Exception):
    """Error esperable, con un mensaje para mostrar."""


def _texto(valor: str, nombre: str, maximo: int = 80) -> str:
    valor = " ".join(valor.split())
    if not valor:
        raise ErrorDeConfiguracion(f"Falta {nombre}")
    if len(valor) > maximo:
        raise ErrorDeConfiguracion(f"{nombre.capitalize()} es demasiado largo")
    return valor


def _numero(valor: str | int, nombre: str, minimo: int, maximo: int) -> int:
    try:
        n = int(valor)
    except (TypeError, ValueError):
        raise ErrorDeConfiguracion(f"{nombre} tiene que ser un número") from None
    if not minimo <= n <= maximo:
        raise ErrorDeConfiguracion(f"{nombre} tiene que estar entre {minimo} y {maximo}")
    return n


def _hora(valor: str, nombre: str) -> time:
    try:
        return time.fromisoformat(valor).replace(second=0, microsecond=0)
    except (TypeError, ValueError):
        raise ErrorDeConfiguracion(f"Falta {nombre}") from None


def _fecha(valor: str, nombre: str) -> date:
    try:
        return date.fromisoformat(valor)
    except (TypeError, ValueError):
        raise ErrorDeConfiguracion(f"Falta {nombre}") from None


def _existe(cur: psycopg.Cursor, tabla: str, id_: int, nombre: str) -> None:
    cur.execute(f"SELECT 1 FROM {tabla} WHERE id = %s", (id_,))  # tabla: nombre fijo del código
    if cur.fetchone() is None:
        raise ErrorDeConfiguracion(f"{nombre} no existe")


# --- Sedes, médicos y tipos de consulta ---


def guardar_sede(conn: psycopg.Connection, sede_id: int | None, nombre: str, direccion: str) -> int:
    nombre, direccion = _texto(nombre, "el nombre"), _texto(direccion, "la dirección", 160)
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        if sede_id is None:
            cur.execute(
                "INSERT INTO sedes (nombre, direccion) VALUES (%s, %s) RETURNING id",
                (nombre, direccion),
            )
            return cur.fetchone()["id"]
        cur.execute(
            "UPDATE sedes SET nombre = %s, direccion = %s WHERE id = %s", (nombre, direccion, sede_id)
        )
        if cur.rowcount == 0:
            raise ErrorDeConfiguracion("Esa sede no existe")
        return sede_id


def guardar_medico(
    conn: psycopg.Connection,
    medico_id: int | None,
    *,
    nombre: str,
    especialidad: str,
    sobreturnos_por_dia: str | int = 2,
    activo: bool = True,
) -> int:
    nombre, especialidad = _texto(nombre, "el nombre"), _texto(especialidad, "la especialidad")
    tope = _numero(sobreturnos_por_dia, "Los sobreturnos por día", 0, 10)
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        if medico_id is None:
            cur.execute(
                "INSERT INTO medicos (nombre, especialidad, sobreturnos_por_dia) "
                "VALUES (%s, %s, %s) RETURNING id",
                (nombre, especialidad, tope),
            )
            return cur.fetchone()["id"]
        cur.execute(
            "UPDATE medicos SET nombre = %s, especialidad = %s, sobreturnos_por_dia = %s, "
            "activo = %s WHERE id = %s",
            (nombre, especialidad, tope, activo, medico_id),
        )
        if cur.rowcount == 0:
            raise ErrorDeConfiguracion("Ese médico no existe")
        return medico_id


def guardar_tipo(
    conn: psycopg.Connection,
    tipo_id: int | None,
    *,
    nombre: str,
    duracion_min: str | int,
    reposicion_min: str | int = 0,
    reservable_por_bot: bool = True,
) -> int:
    """Crea o cambia un tipo de consulta. La duración nueva vale para los turnos que se den
    desde ahora: los ya dados conservan su horario."""
    nombre = _texto(nombre, "el nombre")
    duracion = _numero(duracion_min, "La duración", 5, 240)
    if duracion % 5:
        raise ErrorDeConfiguracion("La duración tiene que ser múltiplo de 5 minutos")
    reposicion = _numero(reposicion_min or 0, "El tiempo de reposición", 0, 60)
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        if tipo_id is None:
            cur.execute(
                "INSERT INTO tipos_consulta (nombre, duracion_min, reposicion_min, modalidad, "
                "reservable_por_bot) VALUES (%s, %s, %s, 'presencial', %s) RETURNING id",
                (nombre, duracion, reposicion, reservable_por_bot),
            )
            return cur.fetchone()["id"]
        cur.execute(
            "UPDATE tipos_consulta SET nombre = %s, duracion_min = %s, reposicion_min = %s, "
            "reservable_por_bot = %s WHERE id = %s",
            (nombre, duracion, reposicion, reservable_por_bot, tipo_id),
        )
        if cur.rowcount == 0:
            raise ErrorDeConfiguracion("Ese tipo de consulta no existe")
        return tipo_id


# --- Horario semanal ---


def agregar_franja(
    conn: psycopg.Connection, *, medico_id: int, sede_id: int, dia_semana: str | int,
    hora_desde: str, hora_hasta: str,
) -> int:  # fmt: skip
    """Suma una franja al horario semanal, vigente desde hoy."""
    dia = _numero(dia_semana, "El día", 1, 7)
    desde, hasta = _hora(hora_desde, "la hora de inicio"), _hora(hora_hasta, "la hora de fin")
    if desde >= hasta:
        raise ErrorDeConfiguracion("La hora de fin tiene que ser posterior a la de inicio")
    hoy = datetime.now(ZONA).date()
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        _existe(cur, "medicos", medico_id, "Ese médico")
        _existe(cur, "sedes", sede_id, "Esa sede")
        cur.execute("SELECT pg_advisory_xact_lock(%s)", (medico_id,))
        cur.execute(
            """SELECT 1 FROM horarios
               WHERE medico_id = %s AND dia_semana = %s AND hora_desde < %s AND hora_hasta > %s
                 AND (vigente_hasta IS NULL OR vigente_hasta >= %s)""",
            (medico_id, dia, hasta, desde, hoy),
        )
        if cur.fetchone():
            raise ErrorDeConfiguracion("Ese horario se pisa con otro que el médico ya tiene ese día")
        cur.execute(
            """INSERT INTO horarios (medico_id, sede_id, dia_semana, hora_desde, hora_hasta,
                                     vigente_desde)
               VALUES (%s, %s, %s, %s, %s, %s) RETURNING id""",
            (medico_id, sede_id, dia, desde, hasta, hoy),
        )
        return cur.fetchone()["id"]


def quitar_franja(conn: psycopg.Connection, franja_id: int) -> int:
    """Da por terminada una franja desde hoy. Devuelve el médico al que pertenecía.

    No borra el pasado: lo que ya se atendió con ese horario sigue teniendo sentido.
    """
    hoy = datetime.now(ZONA).date()
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        cur.execute("SELECT medico_id, vigente_desde FROM horarios WHERE id = %s", (franja_id,))
        f = cur.fetchone()
        if f is None:
            raise ErrorDeConfiguracion("Ese horario ya no existe")
        if f["vigente_desde"] >= hoy:
            cur.execute("DELETE FROM horarios WHERE id = %s", (franja_id,))
        else:
            cur.execute(
                "UPDATE horarios SET vigente_hasta = %s WHERE id = %s",
                (hoy - timedelta(days=1), franja_id),
            )
        return f["medico_id"]


# --- Días extra y licencias ---


def agregar_dia_extra(
    conn: psycopg.Connection, *, medico_id: int, sede_id: int, fecha: str, hora_desde: str,
    hora_hasta: str,
) -> int:  # fmt: skip
    dia = _fecha(fecha, "la fecha")
    desde, hasta = _hora(hora_desde, "la hora de inicio"), _hora(hora_hasta, "la hora de fin")
    if desde >= hasta:
        raise ErrorDeConfiguracion("La hora de fin tiene que ser posterior a la de inicio")
    if dia < datetime.now(ZONA).date():
        raise ErrorDeConfiguracion("Esa fecha ya pasó")
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        _existe(cur, "medicos", medico_id, "Ese médico")
        _existe(cur, "sedes", sede_id, "Esa sede")
        cur.execute(
            """SELECT 1 FROM excepciones_horario
               WHERE medico_id = %s AND fecha = %s AND hora_desde < %s AND hora_hasta > %s""",
            (medico_id, dia, hasta, desde),
        )
        if cur.fetchone():
            raise ErrorDeConfiguracion("Ya hay atención extra cargada en ese horario")
        cur.execute(
            """INSERT INTO excepciones_horario (medico_id, sede_id, fecha, hora_desde, hora_hasta)
               VALUES (%s, %s, %s, %s, %s) RETURNING id""",
            (medico_id, sede_id, dia, desde, hasta),
        )
        return cur.fetchone()["id"]


def quitar_dia_extra(conn: psycopg.Connection, extra_id: int) -> int:
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        cur.execute("DELETE FROM excepciones_horario WHERE id = %s RETURNING medico_id", (extra_id,))
        f = cur.fetchone()
        if f is None:
            raise ErrorDeConfiguracion("Ese día extra ya no existe")
        return f["medico_id"]


def agregar_licencia(
    conn: psycopg.Connection, *, medico_id: int, desde: str, hasta: str, hora_desde: str = "",
    hora_hasta: str = "",
) -> list[motor.Turno]:  # fmt: skip
    """Marca días (o parte de un día) en que el médico no atiende.

    Sin horas, cubre los días completos. Devuelve los turnos que quedaron adentro.
    No se guarda el motivo.
    """
    d1 = _fecha(desde, "la fecha de inicio")
    d2 = _fecha(hasta or desde, "la fecha de fin")
    if d2 < d1:
        raise ErrorDeConfiguracion("La fecha de fin no puede ser anterior a la de inicio")
    if d2 < datetime.now(ZONA).date():
        raise ErrorDeConfiguracion("Esas fechas ya pasaron")
    if (d2 - d1).days > 366:
        raise ErrorDeConfiguracion("Una licencia no puede durar más de un año")
    if bool(hora_desde) != bool(hora_hasta):
        raise ErrorDeConfiguracion("Para una parte del día hacen falta las dos horas")
    if hora_desde:
        inicio = datetime.combine(d1, _hora(hora_desde, "la hora de inicio"), ZONA)
        fin = datetime.combine(d2, _hora(hora_hasta, "la hora de fin"), ZONA)
        if fin <= inicio:
            raise ErrorDeConfiguracion("La hora de fin tiene que ser posterior a la de inicio")
    else:
        inicio = datetime.combine(d1, time.min, ZONA)
        fin = datetime.combine(d2 + timedelta(days=1), time.min, ZONA)
    with conn.cursor(row_factory=dict_row) as cur:
        _existe(cur, "medicos", medico_id, "Ese médico")
    return motor.crear_bloqueo(conn, medico_id=medico_id, desde=inicio, hasta=fin, origen="panel")


def quitar_licencia(conn: psycopg.Connection, bloqueo_id: int) -> int:
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            "DELETE FROM bloqueos WHERE id = %s AND origen = 'panel' RETURNING medico_id",
            (bloqueo_id,),
        )
        f = cur.fetchone()
        if f is None:
            raise ErrorDeConfiguracion("Esa licencia ya no existe")
        return f["medico_id"]


# --- Lo que hay que revisar después de un cambio ---


def turnos_para_revisar(conn: psycopg.Connection, medico_id: int | None = None) -> list[dict]:
    """Turnos futuros que quedaron dentro de una licencia o fuera del horario del médico.

    La configuración nunca cancela turnos sola: los muestra para que alguien llame al paciente.
    """
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            """WITH t AS (
                   SELECT t.id, t.medico_id, t.sede_id, lower(t.periodo) AS inicio, t.periodo,
                          (lower(t.periodo) AT TIME ZONE %(zona)s) AS local_inicio,
                          (lower(t.periodo) AT TIME ZONE %(zona)s)
                              + make_interval(mins => tc.duracion_min) AS local_fin,
                          p.apellido, p.nombre, m.nombre AS medico
                   FROM turnos t
                   JOIN tipos_consulta tc ON tc.id = t.tipo_consulta_id
                   JOIN pacientes p ON p.id = t.paciente_id
                   JOIN medicos m ON m.id = t.medico_id
                   WHERE t.estado = 'confirmado' AND t.asistencia = 'pendiente'
                     AND lower(t.periodo) > now()
                     AND (%(m)s::int IS NULL OR t.medico_id = %(m)s))
               SELECT t.id, t.medico_id, t.inicio, t.apellido, t.nombre, t.medico,
                      CASE WHEN EXISTS (SELECT 1 FROM bloqueos b
                                        WHERE b.medico_id = t.medico_id AND b.periodo && t.periodo)
                           THEN 'licencia' ELSE 'horario' END AS problema
               FROM t
               WHERE EXISTS (SELECT 1 FROM bloqueos b
                             WHERE b.medico_id = t.medico_id AND b.periodo && t.periodo)
                  OR NOT (
                      EXISTS (SELECT 1 FROM horarios h
                              WHERE h.medico_id = t.medico_id AND h.sede_id = t.sede_id
                                AND h.dia_semana = extract(isodow FROM t.local_inicio)
                                AND h.hora_desde <= t.local_inicio::time
                                AND h.hora_hasta >= t.local_fin::time
                                AND h.vigente_desde <= t.local_inicio::date
                                AND (h.vigente_hasta IS NULL
                                     OR h.vigente_hasta >= t.local_inicio::date))
                      OR EXISTS (SELECT 1 FROM excepciones_horario e
                                 WHERE e.medico_id = t.medico_id AND e.sede_id = t.sede_id
                                   AND e.fecha = t.local_inicio::date
                                   AND e.hora_desde <= t.local_inicio::time
                                   AND e.hora_hasta >= t.local_fin::time))
               ORDER BY t.inicio""",
            {"m": medico_id, "zona": str(ZONA)},
        )
        return cur.fetchall()
