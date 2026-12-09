"""Pruebas del inicio de sesión, los roles y la protección de las pantallas."""

from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from agenda import acceso, motor, web

from .conftest import URL, proximo
from .test_web import CLAVE, Cliente, entrar


@pytest.fixture
def sitio(conn, centro, monkeypatch):
    monkeypatch.setattr(web, "URL", URL)
    monkeypatch.setattr(web, "SOLO_HTTPS", False)
    hoy = datetime.now(motor.ZONA).date()
    conn.execute(
        "INSERT INTO excepciones_horario (medico_id, sede_id, fecha, hora_desde, hora_hasta) "
        "VALUES (%s, %s, %s, '00:00', '23:59')",
        (centro["medico"], centro["sede"], hoy),
    )
    return centro


def _anonimo():
    return TestClient(web.app, follow_redirects=False)


def _turno(conn, c, inicio, medico=None, paciente=0):
    return motor.dar_turno(
        conn, medico_id=medico or c["medico"], sede_id=c["sede"], tipo_consulta_id=c["tipo"],
        paciente_id=c["pacientes"][paciente], inicio=inicio, clave=f"a-{inicio}-{medico}-{paciente}",
    )  # fmt: skip


# --- Claves ---


def test_la_clave_no_se_guarda_y_cada_huella_es_distinta(conn, centro):
    acceso.crear_usuario(conn, usuario="Marta", nombre="Marta", rol="recepcion", clave=CLAVE)
    acceso.crear_usuario(conn, usuario="rosa", nombre="Rosa", rol="recepcion", clave=CLAVE)
    huellas = [f[0] for f in conn.execute("SELECT clave_hash FROM usuarios ORDER BY id")]
    assert all(CLAVE not in h and h.startswith("scrypt$") for h in huellas)
    assert huellas[0] != huellas[1]
    assert acceso.verificar_clave(CLAVE, huellas[0])
    assert not acceso.verificar_clave(CLAVE + "x", huellas[0])
    assert not acceso.verificar_clave(CLAVE, "cualquier cosa")


@pytest.mark.parametrize("clave", ["corta", "aaaaaaaaaaaa", "soy-marta-2026"])
def test_claves_debiles_se_rechazan(conn, centro, clave):
    with pytest.raises(acceso.ErrorDeAcceso):
        acceso.crear_usuario(conn, usuario="marta", nombre="Marta", rol="recepcion", clave=clave)


def test_usuario_repetido_o_medico_sin_medico(conn, centro):
    acceso.crear_usuario(conn, usuario="marta", nombre="Marta", rol="recepcion", clave=CLAVE)
    with pytest.raises(acceso.ErrorDeAcceso, match="Ya hay"):
        acceso.crear_usuario(conn, usuario="MARTA", nombre="Otra", rol="recepcion", clave=CLAVE)
    with pytest.raises(acceso.ErrorDeAcceso):
        acceso.crear_usuario(conn, usuario="doc", nombre="Doc", rol="medico", clave=CLAVE)


# --- Entrar y salir ---


@pytest.mark.parametrize(
    "ruta", ["/", "/?vista=lista", "/turnos/nuevo", "/buscar", "/turnos/1", "/turnos/1/tarjeta",
             "/turnos/1/mover", "/usuarios", "/clave"]
)  # fmt: skip
def test_sin_sesion_no_se_ve_nada(sitio, ruta):
    r = _anonimo().get(ruta)
    assert r.status_code == 303 and r.headers["location"].startswith("/entrar")
    assert "Prueba" not in r.text


def test_sin_sesion_no_se_cambia_nada(conn, sitio):
    t = _turno(conn, sitio, proximo(1, 9))
    c = _anonimo()
    for ruta, datos in [
        (f"/turnos/{t.id}/cancelar", {"motivo": "paciente"}),
        (f"/turnos/{t.id}/estado", {"asistencia": "ausente_con_aviso"}),
        ("/pacientes/buscar", {"q": "Pru"}),
        ("/usuarios", {"usuario": "x", "nombre": "x", "rol": "administrador", "clave": CLAVE}),
    ]:
        assert c.post(ruta, data=datos).status_code == 303
    assert conn.execute("SELECT estado, asistencia FROM turnos").fetchone() == (
        "confirmado",
        "pendiente",
    )
    assert conn.execute("SELECT count(*) FROM usuarios").fetchone() == (0,)


def test_entrar_con_clave_mala_no_dice_cual_dato_fallo(conn, sitio):
    acceso.crear_usuario(conn, usuario="marta", nombre="Marta", rol="recepcion", clave=CLAVE)
    c = _anonimo()
    mala = c.post("/entrar", data={"usuario": "marta", "clave": "equivocada-123"})
    nadie = c.post("/entrar", data={"usuario": "noexiste", "clave": "equivocada-123"})
    assert mala.status_code == nadie.status_code == 401
    assert "Usuario o clave incorrectos" in mala.text and "Usuario o clave incorrectos" in nadie.text
    assert "set-cookie" not in mala.headers


def test_la_sesion_viaja_protegida(conn, sitio, monkeypatch):
    monkeypatch.setattr(web, "SOLO_HTTPS", True)
    acceso.crear_usuario(conn, usuario="marta", nombre="Marta", rol="recepcion", clave=CLAVE,
                         debe_cambiar_clave=False)  # fmt: skip
    r = _anonimo().post("/entrar", data={"usuario": " Marta ", "clave": CLAVE})
    galleta = r.headers["set-cookie"]
    assert "HttpOnly" in galleta and "Secure" in galleta and "SameSite=lax" in galleta
    token = galleta.split("=", 1)[1].split(";")[0]
    assert conn.execute("SELECT count(*) FROM sesiones WHERE token_hash = %s", (token,)).fetchone() == (0,)


def test_bloqueo_tras_cinco_intentos(conn, sitio):
    acceso.crear_usuario(conn, usuario="marta", nombre="Marta", rol="recepcion", clave=CLAVE)
    for _ in range(5):
        with pytest.raises(acceso.CredencialesInvalidas):
            acceso.ingresar(conn, "marta", "equivocada-123")
    with pytest.raises(acceso.Bloqueado):
        acceso.ingresar(conn, "marta", CLAVE)  # ni con la clave buena
    conn.execute("UPDATE usuarios SET bloqueado_hasta = now() - interval '1 second'")
    assert acceso.ingresar(conn, "marta", CLAVE)
    assert conn.execute("SELECT count(*) FILTER (WHERE NOT exito), count(*) FROM accesos").fetchone() == (6, 7)


def test_salir_cierra_la_sesion(conn, sitio):
    c = entrar(conn, "recepcion")
    assert c.get("/").status_code == 200
    assert c.post("/salir").headers["location"] == "/entrar"
    assert conn.execute("SELECT count(*) FROM sesiones").fetchone() == (0,)
    assert c.get("/").status_code == 303


def test_sesion_vencida_o_sin_uso_no_sirve(conn, sitio):
    c = entrar(conn, "recepcion")
    conn.execute("UPDATE sesiones SET ultimo_uso = now() - interval '9 hours'")
    assert c.get("/").status_code == 303
    conn.execute("UPDATE sesiones SET ultimo_uso = now(), vence = now() - interval '1 minute'")
    assert c.get("/").status_code == 303


def test_envio_sin_codigo_de_la_pagina_se_rechaza(conn, sitio):
    t = _turno(conn, sitio, proximo(1, 9))
    c = entrar(conn, "recepcion")
    for csrf in ("", "inventado"):
        r = TestClient.post(c, f"/turnos/{t.id}/cancelar", data={"motivo": "paciente", "csrf": csrf})
        assert r.status_code == 403
    assert conn.execute("SELECT estado FROM turnos").fetchone() == ("confirmado",)


def test_cabeceras_de_seguridad(conn, sitio):
    r = entrar(conn, "recepcion").get("/")
    assert r.headers["cache-control"] == "no-store"
    assert r.headers["x-frame-options"] == "DENY"
    assert "default-src 'self'" in r.headers["content-security-policy"]


# --- Clave provisoria y cambio de clave ---


def test_clave_provisoria_obliga_a_elegir_una_propia(conn, sitio):
    acceso.crear_usuario(conn, usuario="marta", nombre="Marta", rol="recepcion", clave=CLAVE)
    c = Cliente(web.app, follow_redirects=False)
    c.post("/entrar", data={"usuario": "marta", "clave": CLAVE})
    c.csrf = conn.execute("SELECT csrf FROM sesiones").fetchone()[0]
    assert c.get("/").headers["location"] == "/clave"
    assert c.post("/pacientes/buscar", data={"q": "Pru"}).headers["location"] == "/clave"
    datos = {"actual": CLAVE, "nueva": "otra-clave-larga-9", "repetida": "otra-clave-larga-9"}
    assert c.post("/clave", data={**datos, "actual": "no-es-esta-99"}).status_code == 422
    assert c.post("/clave", data={**datos, "repetida": "distinta-clave-9"}).status_code == 422
    assert c.post("/clave", data={**datos, "nueva": CLAVE, "repetida": CLAVE}).status_code == 422
    assert c.post("/clave", data=datos).status_code == 303
    assert c.get("/").status_code == 200
    assert acceso.ingresar(conn, "marta", "otra-clave-larga-9")
    with pytest.raises(acceso.CredencialesInvalidas):
        acceso.ingresar(conn, "marta", CLAVE)


# --- Roles ---


def test_recepcion_no_entra_a_personas(conn, sitio):
    c = entrar(conn, "recepcion")
    assert c.get("/usuarios").status_code == 403
    r = c.post("/usuarios", data={"usuario": "yo2", "nombre": "x", "rol": "administrador", "clave": CLAVE})
    assert r.status_code == 403
    assert conn.execute("SELECT count(*) FROM usuarios").fetchone() == (1,)


def test_medico_ve_solo_su_agenda(conn, sitio):
    otro = conn.execute(
        "INSERT INTO medicos (nombre, especialidad) VALUES ('Otro Medico', 'Clínica') RETURNING id"
    ).fetchone()[0]
    conn.execute(
        "INSERT INTO horarios (medico_id, sede_id, dia_semana, hora_desde, hora_hasta, "
        "vigente_desde) VALUES (%s, %s, 1, '09:00', '12:00', '2020-01-01')",
        (otro, sitio["sede"]),
    )
    mio = _turno(conn, sitio, proximo(1, 9), paciente=0)
    ajeno = _turno(conn, sitio, proximo(1, 9), medico=otro, paciente=1)
    c = entrar(conn, "medico", medico_id=sitio["medico"])
    dia = c.get(f"/?fecha={proximo(1, 9).date().isoformat()}").text
    assert "Paciente0" in dia and "Paciente1" not in dia and "Otro Medico" not in dia
    assert "Dar turno" not in dia and "libre" not in dia
    assert c.get(f"/turnos/{mio.id}").status_code == 200
    assert c.get(f"/turnos/{ajeno.id}").status_code == 404
    assert c.get(f"/turnos/{ajeno.id}/tarjeta").status_code == 404


def test_medico_no_da_mueve_ni_cancela(conn, sitio):
    t = _turno(conn, sitio, proximo(1, 9))
    c = entrar(conn, "medico", medico_id=sitio["medico"])
    for ruta in ("/turnos/nuevo", "/buscar", f"/turnos/{t.id}/mover", "/usuarios"):
        assert c.get(ruta).status_code == 403
    for ruta, datos in [
        (f"/turnos/{t.id}/cancelar", {"motivo": "medico"}),
        (f"/turnos/{t.id}/confirmo", {}),
        ("/pacientes/buscar", {"q": "Pru"}),
        ("/turnos", {"medico": sitio["medico"], "tipo": sitio["tipo"], "fecha": "2030-01-07",
                     "hora": "09:00", "paciente_id": sitio["pacientes"][1], "clave": "x"}),
    ]:  # fmt: skip
        assert c.post(ruta, data=datos).status_code == 403
    assert conn.execute("SELECT count(*), min(estado) FROM turnos").fetchone() == (1, "confirmado")


def test_medico_atiende_lo_suyo_y_queda_su_nombre(conn, sitio):
    ahora = datetime.now(motor.ZONA).replace(second=0, microsecond=0)
    t = _turno(conn, sitio, ahora)
    motor.marcar(conn, t.id, "en_sala")
    c = entrar(conn, "medico", medico_id=sitio["medico"])
    assert "Pasa a consulta" in c.get("/?vista=lista").text
    c.post(f"/turnos/{t.id}/estado", data={"asistencia": "en_consulta", "volver": "/"})
    r = c.post(f"/turnos/{t.id}/estado", data={"asistencia": "ausente_sin_aviso", "volver": "/"})
    assert "permiso" in r.headers["location"]
    assert conn.execute("SELECT asistencia FROM turnos").fetchone() == ("en_consulta",)
    ultimo = motor.historial(conn, t.id)[-1]
    assert (ultimo["actor"], ultimo["persona"]) == ("medico", "Persona medico")


def test_medico_no_toca_turnos_ajenos(conn, sitio):
    otro = conn.execute(
        "INSERT INTO medicos (nombre, especialidad) VALUES ('Otro', 'Clínica') RETURNING id"
    ).fetchone()[0]
    conn.execute(
        "INSERT INTO excepciones_horario (medico_id, sede_id, fecha, hora_desde, hora_hasta) "
        "VALUES (%s, %s, current_date, '00:00', '23:59')",
        (otro, sitio["sede"]),
    )
    ahora = datetime.now(motor.ZONA).replace(second=0, microsecond=0)
    t = _turno(conn, sitio, ahora, medico=otro)
    c = entrar(conn, "medico", medico_id=sitio["medico"])
    c.post(f"/turnos/{t.id}/estado", data={"asistencia": "atendido", "volver": "/"})
    assert conn.execute("SELECT asistencia FROM turnos").fetchone() == ("pendiente",)


def test_historial_guarda_que_persona_de_recepcion_lo_hizo(conn, sitio):
    c = entrar(conn, "recepcion")
    inicio = proximo(1, 9)
    c.post("/turnos", data={"medico": sitio["medico"], "tipo": sitio["tipo"],
                            "fecha": inicio.date().isoformat(), "hora": "09:00",
                            "paciente_id": sitio["pacientes"][0], "clave": "h1"})  # fmt: skip
    turno = conn.execute("SELECT id FROM turnos").fetchone()[0]
    assert motor.historial(conn, turno)[0]["persona"] == "Persona recepcion"
    assert "Persona recepcion" in c.get(f"/turnos/{turno}").text


# --- Administrador ---


def test_administrador_agrega_da_clave_y_da_de_baja(conn, sitio):
    admin = entrar(conn, "administrador")
    assert "Personas y permisos" in admin.get("/usuarios").text
    nueva = {"usuario": "Marta.Gomez", "nombre": "Marta Gómez", "rol": "recepcion", "clave": CLAVE}
    assert admin.post("/usuarios", data={**nueva, "clave": "corta"}).status_code == 422
    assert admin.post("/usuarios", data=nueva).status_code == 303
    marta = conn.execute("SELECT id FROM usuarios WHERE usuario = 'marta.gomez'").fetchone()[0]
    token = acceso.ingresar(conn, "marta.gomez", CLAVE)
    # Clave nueva: se cierran sus sesiones y la vieja deja de servir.
    admin.post(f"/usuarios/{marta}/clave", data={"clave": "provisoria-nueva-7"})
    assert acceso.sesion(conn, token) is None
    with pytest.raises(acceso.CredencialesInvalidas):
        acceso.ingresar(conn, "marta.gomez", CLAVE)
    token = acceso.ingresar(conn, "marta.gomez", "provisoria-nueva-7")
    # Baja: no entra más y su sesión abierta muere en el acto.
    admin.post(f"/usuarios/{marta}/activo", data={})
    assert acceso.sesion(conn, token) is None
    with pytest.raises(acceso.CredencialesInvalidas):
        acceso.ingresar(conn, "marta.gomez", "provisoria-nueva-7")
    admin.post(f"/usuarios/{marta}/activo", data={"activo": "1"})
    assert acceso.ingresar(conn, "marta.gomez", "provisoria-nueva-7")


def test_el_centro_nunca_queda_sin_administrador(conn, sitio):
    admin = entrar(conn, "administrador")
    yo = conn.execute("SELECT id FROM usuarios").fetchone()[0]
    r = admin.post(f"/usuarios/{yo}/activo", data={})
    assert "vos+mismo" in r.headers["location"]
    with pytest.raises(acceso.ErrorDeAcceso, match="único administrador"):
        acceso.activar(conn, yo, False)
    assert admin.get("/usuarios").status_code == 200
