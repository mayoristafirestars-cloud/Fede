"""Pruebas de las pantallas de recepción, contra la misma base de prueba."""

from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from agenda import acceso, motor, web

from .conftest import URL, proximo


@pytest.fixture
def cliente(conn, centro, monkeypatch):
    monkeypatch.setattr(web, "URL", URL)
    monkeypatch.setattr(web, "SOLO_HTTPS", False)
    hoy = datetime.now(motor.ZONA).date()
    conn.execute(
        "INSERT INTO excepciones_horario (medico_id, sede_id, fecha, hora_desde, hora_hasta) "
        "VALUES (%s, %s, %s, '00:00', '23:59')",
        (centro["medico"], centro["sede"], hoy),
    )
    return entrar(conn, "recepcion")


CLAVE = "clave-de-prueba-1"


class Cliente(TestClient):
    """Manda solo el código anti-falsificación en cada envío, como hace la pantalla."""

    csrf = ""

    def post(self, url, data=None, **kw):
        return super().post(url, data={"csrf": self.csrf, **(data or {})}, **kw)


def entrar(conn, rol, medico_id=None, usuario=None):
    usuario = usuario or rol
    acceso.crear_usuario(conn, usuario=usuario, nombre=f"Persona {usuario}", rol=rol,
                         clave=CLAVE, medico_id=medico_id, debe_cambiar_clave=False)  # fmt: skip
    c = Cliente(web.app, follow_redirects=False)
    r = c.post("/entrar", data={"usuario": usuario, "clave": CLAVE})
    assert r.status_code == 303, r.text
    c.csrf = conn.execute(
        "SELECT s.csrf FROM sesiones s JOIN usuarios u ON u.id = s.usuario_id "
        "WHERE u.usuario = %s",
        (usuario,),
    ).fetchone()[0]
    return c


def _formulario(centro, inicio, **extra):
    return {
        "medico": centro["medico"],
        "tipo": centro["tipo"],
        "fecha": inicio.date().isoformat(),
        "hora": inicio.strftime("%H:%M"),
        "paciente_id": centro["pacientes"][0],
        "clave": f"web-{inicio.isoformat()}-{extra.get('paciente_id', 0)}",
        **extra,
    }


def _turnos(conn):
    return conn.execute("SELECT count(*) FROM turnos WHERE estado = 'confirmado'").fetchone()[0]


def test_dia_sin_medicos_muestra_estado_vacio(cliente):
    r = cliente.get("/?fecha=2030-01-06")  # un domingo
    assert r.status_code == 200 and "Nadie atiende este día" in r.text


def test_dia_con_medico_y_sin_turnos(cliente):
    lunes = proximo(1, 9).date().isoformat()
    grilla = cliente.get(f"/?fecha={lunes}")
    assert "Paula Ferreyra" in grilla.text and "09:00 · libre" in grilla.text
    lista = cliente.get(f"/?fecha={lunes}&vista=lista")
    assert "Todavía no hay turnos para este día" in lista.text


def test_fecha_mal_escrita_lleva_a_hoy(cliente):
    assert cliente.get("/?fecha=cualquiera").status_code == 200


def test_dar_turno_y_verlo_en_el_dia(cliente, conn, centro):
    inicio = proximo(1, 9)
    r = cliente.post("/turnos", data=_formulario(centro, inicio))
    assert r.status_code == 303
    assert _turnos(conn) == 1
    dia = cliente.get(f"/?fecha={inicio.date().isoformat()}")
    assert "Prueba, Paciente0" in dia.text and "Reservado" in dia.text
    assert "09:00 · libre" not in dia.text


def test_doble_envio_del_formulario_da_un_solo_turno(cliente, conn, centro):
    datos = _formulario(centro, proximo(1, 9))
    cliente.post("/turnos", data=datos)
    cliente.post("/turnos", data={**datos, "igual": "1"})
    assert _turnos(conn) == 1


def test_horario_ocupado_muestra_el_error_y_no_guarda(cliente, conn, centro):
    inicio = proximo(1, 9)
    cliente.post("/turnos", data=_formulario(centro, inicio))
    otro = _formulario(centro, inicio, paciente_id=centro["pacientes"][1])
    r = cliente.post("/turnos", data=otro)
    assert r.status_code == 422 and "Ese horario ya fue tomado" in r.text
    assert _turnos(conn) == 1


def test_aviso_si_el_paciente_ya_tiene_turno_ese_dia(cliente, conn, centro):
    cliente.post("/turnos", data=_formulario(centro, proximo(1, 9)))
    segundo = _formulario(centro, proximo(1, 10))
    r = cliente.post("/turnos", data=segundo)
    assert r.status_code == 422 and "ya tiene turno ese día a las 09:00" in r.text
    assert _turnos(conn) == 1
    assert cliente.post("/turnos", data={**segundo, "igual": "1"}).status_code == 303
    assert _turnos(conn) == 2


def test_paciente_nuevo_se_crea_con_el_turno(cliente, conn, centro):
    datos = _formulario(centro, proximo(1, 9), paciente_id="", nombre="Zoe", apellido="Nueva")
    r = cliente.post("/turnos", data={**datos, "telefono": "12"})
    assert r.status_code == 422 and "entre 8 y 15 números" in r.text
    r = cliente.post("/turnos", data={**datos, "telefono": "+54 9 351 555-7777"})
    assert r.status_code == 303
    assert conn.execute(
        "SELECT count(*) FROM pacientes WHERE telefono = '+5493515557777'"
    ).fetchone() == (1,)


def _pacientes(conn, apellido):
    return conn.execute(
        "SELECT nombre, telefono FROM pacientes WHERE apellido = %s ORDER BY id", (apellido,)
    ).fetchall()


def test_familia_varios_pacientes_con_el_mismo_telefono(cliente, conn, centro):
    madre = _formulario(centro, proximo(1, 9), paciente_id="", nombre="Carla", apellido="Ibáñez",
                        telefono="+54 9 351 555-9001")  # fmt: skip
    assert cliente.post("/turnos", data=madre).status_code == 303

    # El hijo, con el mismo número escrito de otra forma: pregunta antes de cargar.
    hijo = _formulario(centro, proximo(1, 9, 30), paciente_id="", nombre="Tomás",
                       apellido="Ibáñez", telefono="351 555 9001")  # fmt: skip
    r = cliente.post("/turnos", data=hijo)
    assert r.status_code == 422
    assert "Ese teléfono ya está cargado" in r.text and "Ibáñez, Carla · ya está cargado" in r.text
    assert "es otra persona que usa el mismo teléfono" in r.text
    assert len(_pacientes(conn, "Ibáñez")) == 1 and _turnos(conn) == 1

    # Recepción confirma que es otra persona: se carga y recibe su turno.
    assert cliente.post("/turnos", data={**hijo, "paciente_id": "familiar"}).status_code == 303
    assert [p[0] for p in _pacientes(conn, "Ibáñez")] == ["Carla", "Tomás"]
    assert _turnos(conn) == 2

    # Cada uno tiene su propio turno, y la búsqueda por teléfono trae a los dos.
    duenos = conn.execute(
        "SELECT p.nombre FROM turnos t JOIN pacientes p ON p.id = t.paciente_id ORDER BY t.id"
    ).fetchall()
    assert [d[0] for d in duenos] == ["Carla", "Tomás"]
    encontrados = cliente.post("/pacientes/buscar", data={"q": "+54 9 351 555 9001"}).json()
    assert [e["nombre"] for e in encontrados] == ["Carla", "Tomás"]


def test_la_misma_persona_no_se_carga_dos_veces(cliente, conn, centro):
    datos = _formulario(centro, proximo(1, 9), paciente_id="", nombre="José", apellido="Peña",
                        telefono="3515559002")  # fmt: skip
    assert cliente.post("/turnos", data=datos).status_code == 303
    # Mismo nombre sin tilde, en mayúsculas y con +54 9: es la misma persona, aunque
    # recepción marque que es un familiar.
    repetido = _formulario(centro, proximo(1, 10), paciente_id="familiar", nombre="JOSE ",
                           apellido="peña", telefono="+5493515559002")  # fmt: skip
    r = cliente.post("/turnos", data=repetido)
    assert r.status_code == 422 and "ya está cargado con ese teléfono" in r.text
    assert len(_pacientes(conn, "Peña")) == 1 and _turnos(conn) == 1


def test_elegir_al_familiar_que_ya_estaba(cliente, conn, centro):
    datos = _formulario(centro, proximo(1, 9), paciente_id="", nombre="Nora", apellido="Vera",
                        telefono="3515559003")  # fmt: skip
    cliente.post("/turnos", data=datos)
    nora = conn.execute("SELECT id FROM pacientes WHERE apellido = 'Vera'").fetchone()[0]
    otro = _formulario(centro, proximo(1, 10), paciente_id=str(nora), nombre="Norita",
                       apellido="Vera", telefono="3515559003")  # fmt: skip
    assert cliente.post("/turnos", data={**otro, "igual": "1"}).status_code == 303
    assert len(_pacientes(conn, "Vera")) == 1 and _turnos(conn) == 2


def test_la_base_no_acepta_la_misma_persona_repetida(conn, centro):
    import psycopg

    conn.execute("INSERT INTO pacientes (telefono, nombre, apellido) VALUES ('+541', 'Ana', 'Ríos')")
    conn.execute("INSERT INTO pacientes (telefono, nombre, apellido) VALUES ('+541', 'Luz', 'Ríos')")
    with pytest.raises(psycopg.errors.UniqueViolation):
        conn.execute("INSERT INTO pacientes (telefono, nombre, apellido) VALUES ('+541', 'ANA', 'ríos')")


def test_si_el_turno_falla_no_queda_el_paciente_nuevo(cliente, conn, centro):
    inicio = proximo(1, 9)
    cliente.post("/turnos", data=_formulario(centro, inicio))
    datos = _formulario(centro, inicio, paciente_id="", nombre="Zoe", apellido="Nueva",
                        telefono="3515557777")  # fmt: skip
    assert cliente.post("/turnos", data=datos).status_code == 422
    assert conn.execute("SELECT count(*) FROM pacientes WHERE apellido = 'Nueva'").fetchone() == (0,)


def test_sobreturno_desde_la_pantalla(cliente, conn, centro):
    inicio = proximo(1, 9)
    cliente.post("/turnos", data=_formulario(centro, inicio))
    sobre = _formulario(centro, inicio, paciente_id=centro["pacientes"][1], hora="",
                        sobreturno="1", hora_sobreturno="09:00")  # fmt: skip
    assert cliente.post("/turnos", data=sobre).status_code == 303
    dia = cliente.get(f"/?fecha={inicio.date().isoformat()}")
    assert "Sobreturno" in dia.text and "sobreturnos 1/2" in dia.text


def test_llego_con_un_clic_y_deshacer(cliente, conn, centro):
    ahora = datetime.now(motor.ZONA).replace(second=0, microsecond=0)
    cliente.post("/turnos", data=_formulario(centro, ahora))
    turno = conn.execute("SELECT id FROM turnos").fetchone()[0]
    lista = cliente.get("/?vista=lista")
    assert "Llegó" in lista.text
    cliente.post(f"/turnos/{turno}/estado", data={"asistencia": "en_sala", "volver": "/"})
    lista = cliente.get("/?vista=lista")
    assert "En sala" in lista.text and "espera 0 min" in lista.text and "Deshacer" in lista.text
    cliente.post(f"/turnos/{turno}/estado", data={"asistencia": "pendiente", "volver": "/"})
    assert "espera 0 min" not in cliente.get("/?vista=lista").text


def test_estado_imposible_avisa_en_vez_de_romper(cliente, conn, centro):
    cliente.post("/turnos", data=_formulario(centro, proximo(1, 9)))
    turno = conn.execute("SELECT id FROM turnos").fetchone()[0]
    r = cliente.post(f"/turnos/{turno}/estado", data={"asistencia": "en_sala", "volver": "/"})
    assert r.status_code == 303 and "aviso=No+se+pudo" in r.headers["location"]


def test_volver_nunca_lleva_a_otro_sitio(cliente, conn, centro):
    cliente.post("/turnos", data=_formulario(centro, proximo(1, 9)))
    turno = conn.execute("SELECT id FROM turnos").fetchone()[0]
    for malo in ("https://ejemplo.com", "//ejemplo.com"):
        r = cliente.post(f"/turnos/{turno}/confirmo", data={"volver": malo})
        assert r.headers["location"] == "/"


def test_cancelar_pide_motivo_y_libera_el_horario(cliente, conn, centro):
    inicio = proximo(1, 9)
    cliente.post("/turnos", data=_formulario(centro, inicio))
    turno = conn.execute("SELECT id FROM turnos").fetchone()[0]
    r = cliente.post(f"/turnos/{turno}/cancelar", data={})
    assert "aviso=No+se+pudo+cancelar" in r.headers["location"] and _turnos(conn) == 1
    cliente.post(f"/turnos/{turno}/cancelar", data={"motivo": "paciente"})
    assert _turnos(conn) == 0
    assert "09:00 · libre" in cliente.get(f"/?fecha={inicio.date().isoformat()}").text
    detalle = cliente.get(f"/turnos/{turno}").text
    assert "Cancelado" in detalle and "Lo pidió el paciente" in detalle


def test_cambiar_horario_y_ver_el_historial(cliente, conn, centro):
    inicio = proximo(1, 9)
    cliente.post("/turnos", data=_formulario(centro, inicio))
    turno = conn.execute("SELECT id FROM turnos").fetchone()[0]
    pagina = cliente.get(f"/turnos/{turno}/mover")
    assert "09:30" in pagina.text and 'value="09:00"' not in pagina.text
    r = cliente.post(
        f"/turnos/{turno}/mover",
        data={"fecha": inicio.date().isoformat(), "hora": "11:00", "clave": "mover-web"},
    )
    assert r.status_code == 303 and _turnos(conn) == 1
    viejo = cliente.get(f"/turnos/{turno}").text
    assert "Reprogramado" in viejo and "Se pasó a otro horario" in viejo


def test_buscador_ofrece_el_proximo_horario(cliente, conn, centro):
    cliente.post("/turnos", data=_formulario(centro, proximo(1, 9)))
    lunes = proximo(1, 9).date()
    r = cliente.get(f"/buscar?desde={lunes.isoformat()}")
    assert r.status_code == 200 and "Dar este" in r.text
    assert f"fecha={lunes.isoformat()}&hora=09:30" in r.text.replace("&amp;", "&")
    assert f"fecha={lunes.isoformat()}&hora=09:00" not in r.text.replace("&amp;", "&")


def test_buscar_pacientes_no_usa_la_url(cliente, centro):
    r = cliente.post("/pacientes/buscar", data={"q": "Pru"})
    assert len(r.json()) == 8
    assert cliente.post("/pacientes/buscar", data={"q": "P"}).json() == []
    assert cliente.get("/pacientes/buscar?q=Pru").status_code == 405


def test_turno_inexistente(cliente):
    r = cliente.get("/turnos/99999")
    assert r.status_code == 404 and "Ese turno no existe" in r.text


def test_sin_base_muestra_un_error_claro(cliente, monkeypatch):
    monkeypatch.setattr(web, "URL", "postgresql://nadie:nada@localhost:1/nada")
    r = cliente.get("/")
    assert r.status_code == 503 and "No se pudo abrir la agenda" in r.text
