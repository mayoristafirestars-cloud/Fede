"""Usuarios, claves y sesiones de la agenda.

Las claves se guardan como huella scrypt con sal propia: no se pueden leer ni
recuperar, sólo cambiar. Las sesiones viven en la base, así que cerrar una
sesión o desactivar a una persona tiene efecto inmediato.

Para crear el primer administrador:  python -m agenda.acceso crear-admin
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import os
import secrets

import psycopg
from psycopg.rows import dict_row

ROLES = {"recepcion": "Recepción", "medico": "Médico", "administrador": "Administrador"}
LARGO_MINIMO = 10
INTENTOS_PERMITIDOS = 5
MINUTOS_DE_BLOQUEO = 15
HORAS_DE_SESION = 12
HORAS_SIN_USO = 8
_N, _R, _P = 2**15, 8, 1


class ErrorDeAcceso(Exception):
    """Error esperable, con un mensaje para mostrar."""


class CredencialesInvalidas(ErrorDeAcceso):
    pass


class Bloqueado(ErrorDeAcceso):
    pass


def _scrypt(clave: str, sal: bytes, n: int = _N, r: int = _R, p: int = _P) -> bytes:
    return hashlib.scrypt(clave.encode(), salt=sal, n=n, r=r, p=p, dklen=32, maxmem=2**27)


def hash_clave(clave: str) -> str:
    sal = os.urandom(16)
    b64 = lambda b: base64.b64encode(b).decode()  # noqa: E731
    return f"scrypt${_N}${_R}${_P}${b64(sal)}${b64(_scrypt(clave, sal))}"


def verificar_clave(clave: str, guardada: str) -> bool:
    try:
        _, n, r, p, sal, huella = guardada.split("$")
        calculada = _scrypt(clave, base64.b64decode(sal), int(n), int(r), int(p))
        return hmac.compare_digest(calculada, base64.b64decode(huella))
    except (ValueError, TypeError):
        return False


# Huella de relleno: se verifica contra ella cuando el usuario no existe, para
# que la respuesta tarde lo mismo y no delate qué usuarios existen.
_RELLENO = hash_clave(secrets.token_hex(16))


def validar_clave(clave: str, usuario: str = "") -> str | None:
    """Devuelve el problema de una clave nueva, o None si sirve."""
    if len(clave) < LARGO_MINIMO:
        return f"La clave tiene que tener al menos {LARGO_MINIMO} caracteres"
    if len(clave) > 200:
        return "La clave es demasiado larga"
    if usuario and usuario.lower() in clave.lower():
        return "La clave no puede contener el nombre de usuario"
    if len(set(clave)) < 5:
        return "La clave es demasiado fácil de adivinar"
    return None


def normalizar_usuario(texto: str) -> str:
    return texto.strip().lower()


def crear_usuario(
    conn: psycopg.Connection,
    *,
    usuario: str,
    nombre: str,
    rol: str,
    clave: str,
    medico_id: int | None = None,
    debe_cambiar_clave: bool = True,
) -> int:
    usuario, nombre = normalizar_usuario(usuario), nombre.strip()
    if not usuario or not usuario.replace(".", "").replace("_", "").isalnum():
        raise ErrorDeAcceso("El usuario sólo puede tener letras, números, punto y guion bajo")
    if not nombre:
        raise ErrorDeAcceso("Falta el nombre de la persona")
    if rol not in ROLES:
        raise ErrorDeAcceso("Rol desconocido")
    if (rol == "medico") != (medico_id is not None):
        raise ErrorDeAcceso("Un usuario médico tiene que estar unido a un médico, y sólo ellos")
    problema = validar_clave(clave, usuario)
    if problema:
        raise ErrorDeAcceso(problema)
    try:
        with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
            cur.execute(
                """INSERT INTO usuarios (usuario, nombre, rol, medico_id, clave_hash,
                                         debe_cambiar_clave)
                   VALUES (%s, %s, %s, %s, %s, %s) RETURNING id""",
                (usuario, nombre, rol, medico_id, hash_clave(clave), debe_cambiar_clave),
            )
            return cur.fetchone()["id"]
    except psycopg.errors.UniqueViolation:
        raise ErrorDeAcceso("Ya hay alguien con ese usuario") from None


def _huella(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def ingresar(conn: psycopg.Connection, usuario: str, clave: str) -> str:
    """Comprueba usuario y clave y abre una sesión. Devuelve su código secreto.

    Tras varios intentos fallidos seguidos, el usuario queda bloqueado un rato.
    El error por usuario inexistente y por clave equivocada es el mismo.
    """
    usuario = normalizar_usuario(usuario)
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            """SELECT id, clave_hash, activo, bloqueado_hasta > now() AS bloqueado
               FROM usuarios WHERE usuario = %s FOR UPDATE""",
            (usuario,),
        )
        u = cur.fetchone()
        if u and u["bloqueado"]:
            cur.execute("INSERT INTO accesos (usuario, exito) VALUES (%s, false)", (usuario[:80],))
            bloqueado = True
        else:
            bloqueado = False
            correcta = verificar_clave(clave, u["clave_hash"] if u else _RELLENO)
            exito = bool(u and u["activo"] and correcta)
            cur.execute(
                "INSERT INTO accesos (usuario, exito) VALUES (%s, %s)", (usuario[:80], exito)
            )
            if exito:
                token = secrets.token_urlsafe(32)
                cur.execute(
                    """UPDATE usuarios SET intentos_fallidos = 0, bloqueado_hasta = NULL,
                                           ultimo_ingreso = now() WHERE id = %s""",
                    (u["id"],),
                )
                cur.execute("DELETE FROM sesiones WHERE vence <= now()")
                cur.execute(
                    """INSERT INTO sesiones (token_hash, usuario_id, csrf, vence)
                       VALUES (%s, %s, %s, now() + make_interval(hours => %s))""",
                    (_huella(token), u["id"], secrets.token_urlsafe(24), HORAS_DE_SESION),
                )
                return token
            if u:
                cur.execute(
                    """UPDATE usuarios SET
                           intentos_fallidos = CASE WHEN intentos_fallidos + 1 >= %(max)s
                                                    THEN 0 ELSE intentos_fallidos + 1 END,
                           bloqueado_hasta = CASE WHEN intentos_fallidos + 1 >= %(max)s
                                                  THEN now() + make_interval(mins => %(min)s)
                                                  ELSE bloqueado_hasta END
                       WHERE id = %(id)s""",
                    {"max": INTENTOS_PERMITIDOS, "min": MINUTOS_DE_BLOQUEO, "id": u["id"]},
                )
    if bloqueado:
        raise Bloqueado(
            f"Demasiados intentos. Probá de nuevo en {MINUTOS_DE_BLOQUEO} minutos "
            "o pedile al administrador una clave nueva"
        )
    raise CredencialesInvalidas("Usuario o clave incorrectos")


def sesion(conn: psycopg.Connection, token: str | None) -> dict | None:
    """La persona dueña de una sesión vigente, o None."""
    if not token:
        return None
    with conn.cursor(row_factory=dict_row) as cur:
        cur.execute(
            """SELECT u.id, u.usuario, u.nombre, u.rol, u.medico_id, u.debe_cambiar_clave,
                      s.csrf, s.ultimo_uso < now() - interval '1 minute' AS refrescar
               FROM sesiones s JOIN usuarios u ON u.id = s.usuario_id
               WHERE s.token_hash = %s AND s.vence > now() AND u.activo
                 AND s.ultimo_uso > now() - make_interval(hours => %s)""",
            (_huella(token), HORAS_SIN_USO),
        )
        yo = cur.fetchone()
        if yo and yo.pop("refrescar"):
            cur.execute(
                "UPDATE sesiones SET ultimo_uso = now() WHERE token_hash = %s", (_huella(token),)
            )
    return yo


def salir(conn: psycopg.Connection, token: str | None) -> None:
    if token:
        conn.execute("DELETE FROM sesiones WHERE token_hash = %s", (_huella(token),))


def cambiar_clave(
    conn: psycopg.Connection, usuario_id: int, nueva: str, *, debe_cambiar_clave: bool = False,
    conservar: str | None = None,
) -> None:  # fmt: skip
    """Cambia la clave y cierra las demás sesiones de esa persona."""
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        cur.execute("SELECT usuario FROM usuarios WHERE id = %s FOR UPDATE", (usuario_id,))
        u = cur.fetchone()
        if u is None:
            raise ErrorDeAcceso("Esa persona no existe")
        problema = validar_clave(nueva, u["usuario"])
        if problema:
            raise ErrorDeAcceso(problema)
        cur.execute(
            """UPDATE usuarios SET clave_hash = %s, debe_cambiar_clave = %s,
                                   intentos_fallidos = 0, bloqueado_hasta = NULL
               WHERE id = %s""",
            (hash_clave(nueva), debe_cambiar_clave, usuario_id),
        )
        cur.execute(
            "DELETE FROM sesiones WHERE usuario_id = %s AND token_hash IS DISTINCT FROM %s",
            (usuario_id, _huella(conservar) if conservar else None),
        )


def activar(conn: psycopg.Connection, usuario_id: int, activo: bool) -> None:
    """Da de baja o de alta a una persona. Nunca deja al centro sin administrador."""
    with conn.transaction(), conn.cursor(row_factory=dict_row) as cur:
        cur.execute("SELECT rol FROM usuarios WHERE id = %s FOR UPDATE", (usuario_id,))
        u = cur.fetchone()
        if u is None:
            raise ErrorDeAcceso("Esa persona no existe")
        if not activo and u["rol"] == "administrador":
            cur.execute(
                "SELECT count(*) AS n FROM usuarios WHERE rol = 'administrador' AND activo "
                "AND id <> %s",
                (usuario_id,),
            )
            if cur.fetchone()["n"] == 0:
                raise ErrorDeAcceso("No se puede dar de baja al único administrador")
        cur.execute("UPDATE usuarios SET activo = %s WHERE id = %s", (activo, usuario_id))
        if not activo:
            cur.execute("DELETE FROM sesiones WHERE usuario_id = %s", (usuario_id,))


def _crear_admin() -> None:
    import getpass

    url = os.environ.get("AGENDA_DB_URL", "postgresql://agenda:agenda@localhost/agenda_dev")
    conn = psycopg.connect(url, autocommit=True)
    usuario = input("Usuario del administrador: ")
    nombre = input("Nombre y apellido: ")
    clave = getpass.getpass("Clave (no se ve al escribir): ")
    if clave != getpass.getpass("Repetí la clave: "):
        raise SystemExit("Las claves no coinciden.")
    try:
        crear_usuario(conn, usuario=usuario, nombre=nombre, rol="administrador", clave=clave,
                      debe_cambiar_clave=False)  # fmt: skip
    except ErrorDeAcceso as e:
        raise SystemExit(f"No se creó: {e}.") from None
    print("Administrador creado.")


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["crear-admin"]:
        _crear_admin()
    else:
        print("Uso: python -m agenda.acceso crear-admin")
