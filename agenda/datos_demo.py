"""Carga un centro ficticio para probar la pantalla. BORRA todo lo que haya.

Uso:  python -m agenda.datos_demo
Sólo acepta bases cuyo nombre termina en _dev o _test, para no borrar datos reales.
"""

from __future__ import annotations

import os
import random
from datetime import datetime, time, timedelta
from pathlib import Path

import psycopg

from . import acceso
from .motor import ZONA

CLAVE_DEMO = "agenda-demo-2026"
URL = os.environ.get("AGENDA_DB_URL", "postgresql://agenda:agenda@localhost/agenda_dev")
NOMBRES = ["Ana", "Luis", "Marta", "Jorge", "Sofía", "Pablo", "Lucía", "Diego", "Carla", "Hugo",
           "Elena", "Raúl", "Noelia", "Tomás", "Irene", "Bruno", "Olga", "Iván", "Rocío", "Omar"]  # fmt: skip
APELLIDOS = ["Gómez", "Pérez", "Rojas", "Molina", "Acosta", "Benítez", "Castro", "Díaz", "Farías",
             "Herrera", "Ibáñez", "Juárez", "Ledesma", "Medina", "Navarro", "Ortiz", "Paz",
             "Quiroga", "Ríos", "Suárez", "Torres", "Vega", "Zárate", "Bustos", "Correa"]  # fmt: skip


def cargar() -> None:
    conn = psycopg.connect(URL, autocommit=True)
    base = conn.info.dbname
    if not base.endswith(("_dev", "_test")):
        raise SystemExit(f"No cargo datos de prueba en la base «{base}».")
    conn.execute("DROP SCHEMA public CASCADE; CREATE SCHEMA public;")
    conn.execute((Path(__file__).parent / "esquema.sql").read_text(encoding="utf-8"))
    azar = random.Random(7)
    ahora = datetime.now(ZONA)
    hoy = ahora.date()

    def uno(sql: str, *valores):
        return conn.execute(sql + " RETURNING id", valores).fetchone()[0]

    sede = uno("INSERT INTO sedes (nombre, direccion) VALUES ('Centro', 'Av. Colón 1234')")
    consulta = uno(
        "INSERT INTO tipos_consulta (nombre, duracion_min, modalidad) "
        "VALUES ('Consulta', 30, 'presencial')"
    )
    uno(
        "INSERT INTO tipos_consulta (nombre, duracion_min, modalidad) "
        "VALUES ('Primera vez', 40, 'presencial')"
    )
    medicos = {}
    for nombre, especialidad, franjas in [
        ("Paula Ferreyra", "Cardiología", [(range(1, 6), "09:00", "13:00"), ([3], "15:00", "20:00")]),
        ("Martín Sosa", "Clínica médica", [(range(1, 6), "08:00", "12:00"), (range(1, 6), "14:00", "20:00")]),
        ("Laura Giménez", "Pediatría", [([1, 3, 5], "14:00", "20:00"), ([6], "09:00", "12:00")]),
        ("Andrés Luna", "Dermatología", [([2, 4], "09:00", "13:00")]),
    ]:  # fmt: skip
        m = uno("INSERT INTO medicos (nombre, especialidad) VALUES (%s, %s)", nombre, especialidad)
        medicos[nombre] = m
        for dias, desde, hasta in franjas:
            for dia in dias:
                conn.execute(
                    "INSERT INTO horarios (medico_id, sede_id, dia_semana, hora_desde, hora_hasta, "
                    "vigente_desde) VALUES (%s, %s, %s, %s, %s, '2020-01-01')",
                    (m, sede, dia, desde, hasta),
                )
    pacientes = [
        uno(
            "INSERT INTO pacientes (telefono, nombre, apellido) VALUES (%s, %s, %s)",
            f"+5493515550{i:03d}",
            azar.choice(NOMBRES),
            azar.choice(APELLIDOS),
        )
        for i in range(160)
    ]
    # Tres familias: dos o tres personas con el mismo teléfono.
    for telefono, apellido, nombres in [
        ("+5493515559001", "Ibáñez", ["Carla", "Tomás", "Renata"]),
        ("+5493515559002", "Quiroga", ["Esteban", "Mía"]),
        ("+5493515559003", "Vera", ["Nora", "Bruno"]),
    ]:
        for nombre in nombres:
            pacientes.append(
                uno(
                    "INSERT INTO pacientes (telefono, nombre, apellido) VALUES (%s, %s, %s)",
                    telefono, nombre, apellido,
                )
            )  # fmt: skip
    libres = pacientes[:]
    azar.shuffle(libres)

    def turno(medico: int, inicio: datetime, **campos) -> int:
        campos = {"asistencia": "pendiente", "sobreturno": False, **campos}
        columnas = ", ".join(campos)
        marcas = ", ".join(["%s"] * len(campos))
        t = uno(
            f"INSERT INTO turnos (medico_id, sede_id, tipo_consulta_id, paciente_id, periodo, "
            f"estado, origen, {columnas}) VALUES (%s, %s, %s, %s, tstzrange(%s, %s), "
            f"'confirmado', 'panel', {marcas})",
            medico, sede, consulta, libres.pop(), inicio, inicio + timedelta(minutes=30),
            *campos.values(),
        )  # fmt: skip
        conn.execute(
            "INSERT INTO turnos_historial (turno_id, cuando, actor, accion) "
            "VALUES (%s, %s, 'recepcion', 'turno dado')",
            (t, inicio - timedelta(days=3)),
        )
        return t

    # Hoy y los tres días siguientes, con los estados que tocarían a esta hora.
    for dias in range(4):
        dia = hoy + timedelta(days=dias)
        filas = conn.execute(
            "SELECT medico_id, hora_desde, hora_hasta FROM horarios WHERE dia_semana = %s",
            (dia.isoweekday(),),
        ).fetchall()
        for medico, desde, hasta in filas:
            inicio = datetime.combine(dia, desde, ZONA)
            cierre = datetime.combine(dia, hasta, ZONA)
            en_sala = 0
            while inicio < cierre:
                fin = inicio + timedelta(minutes=30)
                if azar.random() < (0.8 if dias == 0 else 0.45):
                    if fin <= ahora:
                        if azar.random() < 0.12:
                            turno(medico, inicio, asistencia="ausente_sin_aviso")
                        else:
                            llego = inicio - timedelta(minutes=azar.randint(2, 12))
                            turno(medico, inicio, asistencia="atendido", llego_en=llego,
                                  inicio_consulta_en=inicio + timedelta(minutes=4),
                                  fin_consulta_en=fin + timedelta(minutes=3))  # fmt: skip
                    elif inicio <= ahora:
                        llego = inicio - timedelta(minutes=9)
                        turno(medico, inicio, asistencia="en_consulta", llego_en=llego,
                              inicio_consulta_en=inicio + timedelta(minutes=2))  # fmt: skip
                    elif en_sala < 2 and inicio - ahora < timedelta(minutes=50):
                        en_sala += 1
                        espera = [6, 21, 34][(medico + en_sala) % 3]
                        turno(medico, inicio, asistencia="en_sala",
                              llego_en=ahora - timedelta(minutes=espera))  # fmt: skip
                    elif azar.random() < 0.5:
                        turno(medico, inicio, paciente_confirmo_en=ahora - timedelta(hours=20))
                    else:
                        turno(medico, inicio)
                inicio = fin

    # Un sobreturno y un bloqueo, para que se vean.
    futuro = conn.execute(
        "SELECT medico_id, lower(periodo) FROM turnos WHERE lower(periodo) > %s "
        "AND lower(periodo) < %s ORDER BY lower(periodo) LIMIT 1 OFFSET 2",
        (ahora, datetime.combine(hoy + timedelta(days=1), time.min, ZONA)),
    ).fetchone()
    if futuro:
        turno(futuro[0], futuro[1], sobreturno=True)
    maniana = hoy + timedelta(days=1)
    conn.execute(
        "INSERT INTO bloqueos (medico_id, periodo, origen) VALUES (%s, tstzrange(%s, %s), 'panel')",
        (
            medicos["Martín Sosa"],
            datetime.combine(maniana, time(17), ZONA),
            datetime.combine(maniana, time(20), ZONA),
        ),
    )
    conn.execute(
        "UPDATE turnos SET estado = 'cancelado', motivo_cancelacion = 'medico' "
        "WHERE medico_id = %s AND periodo && tstzrange(%s, %s)",
        (
            medicos["Martín Sosa"],
            datetime.combine(maniana, time(17), ZONA),
            datetime.combine(maniana, time(20), ZONA),
        ),
    )
    # Una paciente con historia, para ver la ficha: atendidos, ausencias y una cancelación.
    carla = conn.execute(
        "SELECT id FROM pacientes WHERE apellido = 'Ibáñez' AND nombre = 'Carla'"
    ).fetchone()[0]
    libres.extend([carla] * 8)
    ferreyra, sosa = medicos["Paula Ferreyra"], medicos["Martín Sosa"]
    for dias, medico, campos in [
        (21, ferreyra, {"asistencia": "atendido"}),
        (49, sosa, {"asistencia": "ausente_sin_aviso"}),
        (84, ferreyra, {"asistencia": "atendido"}),
        (120, ferreyra, {"asistencia": "ausente_con_aviso"}),
        (160, sosa, {"asistencia": "ausente_sin_aviso"}),
        (230, ferreyra, {"asistencia": "atendido"}),
    ]:
        turno(medico, datetime.combine(hoy - timedelta(days=dias), time(10), ZONA), **campos)
    cancelado = turno(ferreyra, datetime.combine(hoy - timedelta(days=60), time(10), ZONA))
    conn.execute(
        "UPDATE turnos SET estado = 'cancelado', motivo_cancelacion = 'paciente' WHERE id = %s",
        (cancelado,),
    )
    proxima = hoy + timedelta(days=7)
    while proxima.isoweekday() > 5:
        proxima += timedelta(days=1)
    turno(ferreyra, datetime.combine(proxima, time(12, 30), ZONA))

    # Tres usuarios de prueba, uno por rol. Sólo existen en esta base ficticia.
    for usuario, nombre, rol, medico in [
        ("admin", "Fede Administrador", "administrador", None),
        ("recepcion", "Marta Recepción", "recepcion", None),
        ("ferreyra", "Paula Ferreyra", "medico", medicos["Paula Ferreyra"]),
    ]:
        acceso.crear_usuario(conn, usuario=usuario, nombre=nombre, rol=rol, clave=CLAVE_DEMO,
                             medico_id=medico, debe_cambiar_clave=False)  # fmt: skip
    print(f"Usuarios de prueba: admin, recepcion y ferreyra. Clave de los tres: {CLAVE_DEMO}")
    total = conn.execute("SELECT count(*) FROM turnos").fetchone()[0]
    print(f"Centro ficticio cargado en «{base}»: 4 médicos, {len(pacientes)} pacientes, {total} turnos.")


if __name__ == "__main__":
    cargar()
