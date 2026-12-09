"""Pruebas de las copias de seguridad: se hace una copia de verdad, se abre y se restaura."""

import shutil
import subprocess
from datetime import datetime, timedelta

import psycopg
import pytest

from agenda import motor, respaldo

from .conftest import URL, proximo

pytestmark = pytest.mark.skipif(
    not (shutil.which("age") and shutil.which("pg_dump")), reason="hacen falta age y pg_dump"
)


@pytest.fixture
def llaves(tmp_path):
    llave = tmp_path / "llave.txt"
    salida = subprocess.run(["age-keygen", "-o", str(llave)], capture_output=True, text=True)
    publica = next(x for x in (salida.stderr + llave.read_text()).split() if x.startswith("age1"))
    return llave, publica


def test_copia_cifrada_se_restaura_completa(conn, centro, llaves, tmp_path):
    llave, publica = llaves
    t = motor.dar_turno(conn, medico_id=centro["medico"], sede_id=centro["sede"],
                        tipo_consulta_id=centro["tipo"], paciente_id=centro["pacientes"][0],
                        inicio=proximo(1, 9), clave="respaldo-1")  # fmt: skip
    archivo = respaldo.crear(URL, tmp_path / "copias", publica)

    # El archivo está cifrado: no se lee ningún dato de pacientes ni el formato de PostgreSQL.
    crudo = archivo.read_bytes()
    assert crudo.startswith(b"age-encryption.org/v1")
    assert b"Prueba" not in crudo and b"PGDMP" not in crudo and b"+549110000" not in crudo
    assert oct(archivo.stat().st_mode)[-3:] == "600"
    assert not list((tmp_path / "copias").glob("*.parcial"))

    filas = respaldo.probar(archivo, llave, URL)
    assert filas["pacientes"] == 60 and filas["turnos"] == 1 and filas["medicos"] == 1
    # la base de prueba temporal no queda dando vueltas
    assert conn.execute(
        "SELECT count(*) FROM pg_database WHERE datname LIKE 'agenda_prueba_%'"
    ).fetchone()[0] == 0
    assert t.id  # y la base original no se tocó
    assert conn.execute("SELECT count(*) FROM turnos").fetchone()[0] == 1


def test_la_copia_restaurada_conserva_las_reglas(conn, centro, llaves, tmp_path):
    """Lo restaurado no es sólo datos: sigue rechazando dos turnos superpuestos."""
    llave, publica = llaves
    inicio = proximo(1, 9)
    motor.dar_turno(conn, medico_id=centro["medico"], sede_id=centro["sede"],
                    tipo_consulta_id=centro["tipo"], paciente_id=centro["pacientes"][0],
                    inicio=inicio, clave="respaldo-2")  # fmt: skip
    archivo = respaldo.crear(URL, tmp_path, publica)
    conn.execute("DROP DATABASE IF EXISTS agenda_test_restaurada WITH (FORCE)")
    conn.execute("CREATE DATABASE agenda_test_restaurada")
    destino = URL.rsplit("/", 1)[0] + "/agenda_test_restaurada"
    try:
        respaldo.restaurar(archivo, llave, destino)
        with psycopg.connect(destino, autocommit=True) as otra:
            with pytest.raises(motor.HorarioNoDisponible):
                motor.dar_turno(otra, medico_id=centro["medico"], sede_id=centro["sede"],
                                tipo_consulta_id=centro["tipo"], paciente_id=centro["pacientes"][1],
                                inicio=inicio, clave="respaldo-3")  # fmt: skip
        # y no se vuelca encima de una base que ya tiene datos
        with pytest.raises(respaldo.ErrorDeRespaldo, match="ya tiene datos"):
            respaldo.restaurar(archivo, llave, destino)
    finally:
        conn.execute("DROP DATABASE IF EXISTS agenda_test_restaurada WITH (FORCE)")


def test_sin_clave_publica_no_hay_copia(conn, centro, tmp_path):
    for mala in ("", "cualquier-cosa", "AGE-SECRET-KEY-1XXXX"):
        with pytest.raises(respaldo.ErrorDeRespaldo, match="sin cifrar"):
            respaldo.crear(URL, tmp_path, mala)
    assert list(tmp_path.iterdir()) == []


def test_con_otra_llave_no_se_abre(conn, centro, llaves, tmp_path):
    _, publica = llaves
    archivo = respaldo.crear(URL, tmp_path, publica)
    otra = tmp_path / "otra.txt"
    subprocess.run(["age-keygen", "-o", str(otra)], capture_output=True)
    with pytest.raises(respaldo.ErrorDeRespaldo, match="No se pudo abrir"):
        respaldo.probar(archivo, otra, URL)
    archivo.write_bytes(archivo.read_bytes()[:-40])  # copia dañada
    with pytest.raises(respaldo.ErrorDeRespaldo):
        respaldo.probar(archivo, llaves[0], URL)


def test_si_la_base_no_responde_no_queda_un_archivo_a_medias(llaves, tmp_path):
    with pytest.raises(respaldo.ErrorDeRespaldo, match="No se pudo leer la base"):
        respaldo.crear("postgresql://agenda:agenda@localhost:1/no_existe", tmp_path, llaves[1])
    assert list(tmp_path.glob("agenda-*")) == []


def test_limpieza_guarda_dos_semanas_y_una_por_mes(tmp_path):
    ahora = datetime(2026, 12, 9, 3, 0, tzinfo=motor.ZONA)
    for dias in range(0, 500):
        f = ahora - timedelta(days=dias)
        (tmp_path / f"agenda-{f:%Y%m%d-%H%M%S}.dump.age").write_bytes(b"x")
    (tmp_path / "otra-cosa.txt").write_text("no es una copia")
    borradas = respaldo.limpiar(tmp_path, ahora)
    quedan = sorted(a.name for a in tmp_path.glob("agenda-*"))
    assert len(borradas) + len(quedan) == 500
    recientes = [q for q in quedan if q >= "agenda-20261125"]
    assert len(recientes) == 15  # hoy y los 14 días anteriores
    viejas = [q for q in quedan if q < "agenda-20261125"]
    meses = [q[7:13] for q in viejas]
    assert len(meses) == len(set(meses)) and 11 <= len(viejas) <= 13  # una por mes, un año
    assert min(quedan) >= "agenda-20251201"
    assert (tmp_path / "otra-cosa.txt").exists()
    # con una sola copia, aunque sea viejísima, no la borra
    for a in tmp_path.glob("agenda-*"):
        a.unlink()
    (tmp_path / "agenda-20200101-030000.dump.age").write_bytes(b"x")
    assert respaldo.limpiar(tmp_path, ahora) == []
