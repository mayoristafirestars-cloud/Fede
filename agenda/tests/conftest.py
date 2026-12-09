"""Pruebas de la agenda contra un PostgreSQL real, con datos ficticios.

La base se indica en AGENDA_DB_URL. Cada prueba arranca con el esquema recién
creado, así que nunca debe apuntar a una base con datos de verdad.
"""

import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

import psycopg
import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

from agenda import motor  # noqa: E402

URL = os.environ.get("AGENDA_DB_URL", "postgresql://agenda:agenda@localhost/agenda_test")
ESQUEMA = (RAIZ / "agenda" / "esquema.sql").read_text(encoding="utf-8")


def conectar() -> psycopg.Connection:
    return psycopg.connect(URL, autocommit=True)


@pytest.fixture
def conn():
    try:
        c = conectar()
    except psycopg.OperationalError as e:
        pytest.skip(f"No hay PostgreSQL de prueba disponible: {e}")
    c.execute("DROP SCHEMA public CASCADE; CREATE SCHEMA public;")
    c.execute(ESQUEMA)
    yield c
    c.close()


def proximo(dia_semana: int, hora: int, minuto: int = 0) -> datetime:
    """Próxima fecha futura que cae en ese día de la semana (1 = lunes)."""
    hoy = datetime.now(motor.ZONA).date()
    dias = (dia_semana - hoy.isoweekday()) % 7 or 7
    return datetime.combine(hoy + timedelta(days=dias), datetime.min.time(), motor.ZONA).replace(
        hour=hora, minute=minuto
    )


@pytest.fixture
def centro(conn):
    """Centro ficticio: una sede, una médica que atiende lunes de 9 a 12."""
    cur = conn.cursor()
    sede = cur.execute(
        "INSERT INTO sedes (nombre, direccion) VALUES ('Centro', 'Av. Colón 1234') RETURNING id"
    ).fetchone()[0]
    medico = cur.execute(
        "INSERT INTO medicos (nombre, especialidad) VALUES ('Paula Ferreyra', 'Cardiología') "
        "RETURNING id"
    ).fetchone()[0]
    tipo = cur.execute(
        "INSERT INTO tipos_consulta (nombre, duracion_min, modalidad) "
        "VALUES ('Consulta', 30, 'presencial') RETURNING id"
    ).fetchone()[0]
    cur.execute(
        "INSERT INTO horarios (medico_id, sede_id, dia_semana, hora_desde, hora_hasta, "
        "vigente_desde) VALUES (%s, %s, 1, '09:00', '12:00', '2020-01-01')",
        (medico, sede),
    )
    pacientes = [
        cur.execute(
            "INSERT INTO pacientes (telefono, nombre, apellido) VALUES (%s, %s, 'Prueba') "
            "RETURNING id",
            (f"+54911000000{i:02d}", f"Paciente{i}"),
        ).fetchone()[0]
        for i in range(60)
    ]
    return {"sede": sede, "medico": medico, "tipo": tipo, "pacientes": pacientes}
