"""Copias de seguridad de la agenda, siempre cifradas.

    python -m agenda.respaldo crear                    hace la copia de hoy y borra las viejas
    python -m agenda.respaldo probar ARCHIVO --llave L restaura la copia en una base aparte y la revisa
    python -m agenda.respaldo restaurar ARCHIVO --llave L --base URL   la vuelca en una base vacía

La copia se cifra con «age» usando una clave pública (AGENDA_RESPALDO_CLAVE): el servidor
puede hacer copias pero no abrirlas. La llave privada que las abre la guarda el dueño del
centro fuera del servidor. Sin esa llave las copias no sirven: hay que cuidarla.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import uuid
from datetime import datetime, timedelta
from pathlib import Path

import psycopg
from psycopg.conninfo import conninfo_to_dict

from .motor import ZONA

URL = os.environ.get("AGENDA_DB_URL", "postgresql://agenda:agenda@localhost/agenda_dev")
NOMBRE = re.compile(r"^agenda-(\d{8})-(\d{6})\.dump\.age$")
DIAS_COMPLETOS = 14  # se guardan todas las copias de las últimas dos semanas
MESES = 12  # y, más atrás, la primera de cada mes durante un año
TABLAS = ["sedes", "medicos", "tipos_consulta", "horarios", "pacientes", "turnos",
          "turnos_historial", "usuarios"]  # fmt: skip


class ErrorDeRespaldo(Exception):
    """Error esperable, con un mensaje para mostrar."""


def _entorno(url: str) -> dict[str, str]:
    """Datos de conexión por variables de entorno: la clave no queda a la vista en la lista
    de procesos del servidor."""
    d = conninfo_to_dict(url)
    nombres = {"host": "PGHOST", "port": "PGPORT", "user": "PGUSER", "password": "PGPASSWORD",
               "dbname": "PGDATABASE", "sslmode": "PGSSLMODE"}  # fmt: skip
    return {**os.environ, **{nombres[k]: str(v) for k, v in d.items() if k in nombres}}


def _correr(orden: list[str], **kw) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(orden, capture_output=True, **kw)
    except FileNotFoundError:
        raise ErrorDeRespaldo(f"Falta instalar «{orden[0]}» en este equipo") from None


def crear(url: str, carpeta: Path, clave_publica: str, ahora: datetime | None = None) -> Path:
    """Hace una copia cifrada de toda la base y devuelve el archivo."""
    if not re.fullmatch(r"age1[a-z0-9]{50,70}", clave_publica or ""):
        raise ErrorDeRespaldo(
            "Falta la clave pública de las copias (AGENDA_RESPALDO_CLAVE). "
            "No se hacen copias sin cifrar"
        )
    ahora = ahora or datetime.now(ZONA)
    carpeta.mkdir(parents=True, exist_ok=True)
    os.chmod(carpeta, 0o700)
    final = carpeta / f"agenda-{ahora:%Y%m%d-%H%M%S}.dump.age"
    parcial = final.with_suffix(".parcial")
    try:
        volcado = _correr(["pg_dump", "--format=custom", "--no-owner", "--no-privileges"],
                          env=_entorno(url))  # fmt: skip
        if volcado.returncode != 0 or not volcado.stdout:
            raise ErrorDeRespaldo(f"No se pudo leer la base: {volcado.stderr.decode()[-300:]}")
        cifrado = _correr(["age", "--recipient", clave_publica, "--output", str(parcial)],
                          input=volcado.stdout)  # fmt: skip
        if cifrado.returncode != 0:
            raise ErrorDeRespaldo(f"No se pudo cifrar la copia: {cifrado.stderr.decode()[-300:]}")
        os.chmod(parcial, 0o600)
        # Recién cuando está entera toma su nombre definitivo: nunca queda una copia a medias.
        parcial.rename(final)
    finally:
        parcial.unlink(missing_ok=True)
    return final


def cuando(archivo: Path) -> datetime | None:
    m = NOMBRE.match(archivo.name)
    return datetime.strptime(m[1] + m[2], "%Y%m%d%H%M%S").replace(tzinfo=ZONA) if m else None


def limpiar(carpeta: Path, ahora: datetime | None = None) -> list[Path]:
    """Borra las copias que ya no hace falta guardar. Nunca borra la más nueva."""
    ahora = ahora or datetime.now(ZONA)
    copias = sorted((cuando(a), a) for a in carpeta.iterdir() if cuando(a))
    if not copias:
        return []
    guardar = {copias[-1][1]}
    primera_del_mes: dict[tuple[int, int], Path] = {}
    for fecha, archivo in copias:
        if ahora - fecha <= timedelta(days=DIAS_COMPLETOS):
            guardar.add(archivo)
        elif ahora - fecha <= timedelta(days=31 * MESES):
            primera_del_mes.setdefault((fecha.year, fecha.month), archivo)
    guardar.update(primera_del_mes.values())
    borradas = [a for _, a in copias if a not in guardar]
    for a in borradas:
        a.unlink()
    return borradas


def restaurar(archivo: Path, llave: Path, url: str) -> dict[str, int]:
    """Vuelca una copia en una base vacía y devuelve cuántas filas quedaron por tabla."""
    if not archivo.is_file():
        raise ErrorDeRespaldo(f"No existe la copia {archivo}")
    if not llave.is_file():
        raise ErrorDeRespaldo(f"No existe la llave {llave}")
    with psycopg.connect(url, autocommit=True) as conn:
        ocupada = conn.execute(
            "SELECT count(*) FROM information_schema.tables WHERE table_schema = 'public'"
        ).fetchone()[0]
    if ocupada:
        raise ErrorDeRespaldo("Esa base ya tiene datos. Una copia sólo se vuelca en una base vacía")
    abierto = _correr(["age", "--decrypt", "--identity", str(llave), str(archivo)])
    if abierto.returncode != 0:
        raise ErrorDeRespaldo("No se pudo abrir la copia: la llave no corresponde o el archivo está dañado")
    volcado = _correr(["pg_restore", "--no-owner", "--no-privileges", "--exit-on-error",
                       "--single-transaction", "--dbname", conninfo_to_dict(url)["dbname"]],
                      input=abierto.stdout, env=_entorno(url))  # fmt: skip
    if volcado.returncode != 0:
        raise ErrorDeRespaldo(f"No se pudo volcar la copia: {volcado.stderr.decode()[-300:]}")
    with psycopg.connect(url, autocommit=True) as conn:
        return {t: conn.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in TABLAS}


def probar(archivo: Path, llave: Path, url: str) -> dict[str, int]:
    """Restaura la copia en una base temporal, cuenta lo que trae y borra la base.

    Una copia que nunca se probó no es una copia: esto conviene hacerlo cada tanto.
    """
    datos = conninfo_to_dict(url)
    temporal = f"agenda_prueba_{uuid.uuid4().hex[:10]}"
    with psycopg.connect(url, autocommit=True) as conn:
        conn.execute(f'CREATE DATABASE "{temporal}"')
    try:
        destino = psycopg.conninfo.make_conninfo(**{**datos, "dbname": temporal})
        return restaurar(archivo, llave, destino)
    finally:
        with psycopg.connect(url, autocommit=True) as conn:
            conn.execute(f'DROP DATABASE IF EXISTS "{temporal}" WITH (FORCE)')


def _resumen(filas: dict[str, int]) -> str:
    return ", ".join(f"{n} {t.replace('_', ' ')}" for t, n in filas.items())


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="python -m agenda.respaldo", description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="orden", required=True)
    sub.add_parser("crear")
    for nombre in ("probar", "restaurar"):
        s = sub.add_parser(nombre)
        s.add_argument("archivo", type=Path)
        s.add_argument("--llave", type=Path, required=True)
        if nombre == "restaurar":
            s.add_argument("--base", required=True)
    a = p.parse_args(argv)
    carpeta = Path(os.environ.get("AGENDA_RESPALDO_CARPETA", "respaldos"))
    try:
        if a.orden == "crear":
            archivo = crear(URL, carpeta, os.environ.get("AGENDA_RESPALDO_CLAVE", ""))
            borradas = limpiar(carpeta)
            print(f"Copia hecha: {archivo} ({archivo.stat().st_size // 1024 + 1} KB). "
                  f"Copias viejas borradas: {len(borradas)}.")  # fmt: skip
        elif a.orden == "probar":
            print("La copia se abre y se restaura bien. Trae: " + _resumen(probar(a.archivo, a.llave, URL)) + ".")
        else:
            print("Copia volcada. Quedaron: " + _resumen(restaurar(a.archivo, a.llave, a.base)) + ".")
    except (ErrorDeRespaldo, psycopg.Error) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
