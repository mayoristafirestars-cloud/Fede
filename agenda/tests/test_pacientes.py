"""Pruebas de la ficha del paciente: historial, ausencias, búsqueda y permisos."""

from datetime import datetime, timedelta

import pytest

from agenda import motor, web

from .conftest import URL, proximo
from .test_web import entrar


@pytest.fixture
def recepcion(conn, centro, monkeypatch):
    monkeypatch.setattr(web, "URL", URL)
    monkeypatch.setattr(web, "SOLO_HTTPS", False)
    return entrar(conn, "recepcion")


def _pasado(conn, centro, paciente, dias, asistencia="atendido", estado="confirmado",
            motivo=None, medico=None):  # fmt: skip
    """Carga directo un turno viejo, como si ya hubiera ocurrido."""
    # cada paciente a una hora distinta, para que no se pisen entre sí
    inicio = datetime.now(motor.ZONA).replace(hour=8 + paciente % 10, minute=0, second=0,
                                              microsecond=0)  # fmt: skip
    inicio -= timedelta(days=dias)
    return conn.execute(
        """INSERT INTO turnos (medico_id, sede_id, tipo_consulta_id, paciente_id, periodo, estado,
                               asistencia, motivo_cancelacion, origen)
           VALUES (%s, %s, %s, %s, tstzrange(%s, %s), %s, %s, %s, 'panel') RETURNING id""",
        (medico or centro["medico"], centro["sede"], centro["tipo"], paciente, inicio,
         inicio + timedelta(minutes=30), estado, asistencia, motivo),
    ).fetchone()[0]  # fmt: skip


def test_ficha_muestra_proximos_anteriores_y_cuenta_ausencias(conn, centro, recepcion):
    p = centro["pacientes"][0]
    _pasado(conn, centro, p, 10)
    _pasado(conn, centro, p, 20)
    _pasado(conn, centro, p, 30, asistencia="ausente_sin_aviso")
    _pasado(conn, centro, p, 40, asistencia="ausente_sin_aviso")
    _pasado(conn, centro, p, 500, asistencia="ausente_sin_aviso")
    _pasado(conn, centro, p, 50, asistencia="ausente_con_aviso")
    _pasado(conn, centro, p, 60, asistencia="pendiente", estado="cancelado", motivo="paciente")
    _pasado(conn, centro, p, 70, asistencia="pendiente", estado="cancelado", motivo="medico")
    motor.dar_turno(conn, medico_id=centro["medico"], sede_id=centro["sede"],
                    tipo_consulta_id=centro["tipo"], paciente_id=p, inicio=proximo(1, 9),
                    clave="ficha-1")  # fmt: skip
    # un turno de otro paciente no se mezcla
    _pasado(conn, centro, centro["pacientes"][1], 15, asistencia="ausente_sin_aviso")

    r = recepcion.get(f"/pacientes/{p}")
    assert r.status_code == 200
    texto = " ".join(r.text.split())
    assert "<dt>Atendidos</dt><dd>2</dd>" in texto
    assert "<dt>Faltó sin avisar</dt><dd>3</dd>" in texto
    assert "<dt>Faltó con aviso</dt><dd>1</dd>" in texto
    assert "<dt>Canceló</dt><dd>1</dd>" in texto
    assert "Faltó sin avisar 2 veces en el último año" in texto
    proximos, anteriores = texto.split("Turnos anteriores")[0], texto.split("Turnos anteriores")[1]
    assert proximos.count('class="boton chico" href="/turnos/') == 1
    assert anteriores.count('class="boton chico" href="/turnos/') == 8
    assert "El médico no atiende" in anteriores
    assert f"/turnos/nuevo?paciente={p}" in texto


def test_ficha_sin_turnos_y_paciente_inexistente(centro, recepcion):
    r = recepcion.get(f"/pacientes/{centro['pacientes'][5]}")
    assert "No tiene turnos por delante" in r.text and "Todavía no tiene turnos anteriores" in r.text
    assert "último año" not in r.text
    assert recepcion.get("/pacientes/99999").status_code == 404


def test_dar_turno_desde_la_ficha_deja_elegido_al_paciente(centro, recepcion):
    p = centro["pacientes"][3]
    r = recepcion.get(f"/turnos/nuevo?paciente={p}")
    assert f'name="paciente_id" value="{p}" checked' in r.text


def test_familia_enlazada(conn, centro, recepcion):
    a, b = centro["pacientes"][0], centro["pacientes"][1]
    conn.execute("UPDATE pacientes SET telefono = '3515550001', nombre = 'Ana' WHERE id = %s", (a,))
    conn.execute("UPDATE pacientes SET telefono = '+5493515550001', nombre = 'Luz' WHERE id = %s", (b,))
    r = recepcion.get(f"/pacientes/{a}")
    assert "Comparte el teléfono con" in r.text and f'href="/pacientes/{b}"' in r.text
    assert "Comparte el teléfono" not in recepcion.get(f"/pacientes/{centro['pacientes'][2]}").text


def test_corregir_datos(conn, centro, recepcion):
    a, b = centro["pacientes"][0], centro["pacientes"][1]
    r = recepcion.post(f"/pacientes/{a}", data={"nombre": " María  José ", "apellido": "Gómez",
                                                "telefono": "351 555-0001"})  # fmt: skip
    assert r.status_code == 303
    assert tuple(conn.execute("SELECT nombre, apellido, telefono FROM pacientes WHERE id = %s",
                              (a,)).fetchone()) == ("María José", "Gómez", "3515550001")  # fmt: skip
    for malo in ({"nombre": "", "apellido": "Gómez", "telefono": "3515550001"},
                 {"nombre": "Ana", "apellido": "Gómez", "telefono": "12"}):  # fmt: skip
        assert recepcion.post(f"/pacientes/{a}", data=malo).status_code == 422
    # no se puede convertir en duplicado de otro paciente
    r = recepcion.post(f"/pacientes/{b}", data={"nombre": "maria jose", "apellido": "GOMEZ",
                                                "telefono": "+54 9 351 555 0001"})  # fmt: skip
    assert r.status_code == 422 and "Ya hay otro paciente" in r.text
    # sí puede compartir el teléfono con otro nombre
    r = recepcion.post(f"/pacientes/{b}", data={"nombre": "Luz", "apellido": "Gómez",
                                                "telefono": "351 555 0001"})  # fmt: skip
    assert r.status_code == 303
    assert recepcion.post("/pacientes/99999", data={"nombre": "A", "apellido": "B",
                                                    "telefono": "3515550009"}).status_code == 404  # fmt: skip


def test_busqueda_de_pacientes_por_post(conn, centro, recepcion):
    conn.execute("UPDATE pacientes SET apellido = 'Ibáñez', nombre = 'Carla', "
                 "telefono = '+5493515559001' WHERE id = %s", (centro["pacientes"][0],))  # fmt: skip
    assert "Escribí al menos dos letras" in recepcion.get("/pacientes").text
    for q in ("ibá", "Ibáñez Carla", "carla ibáñez", "351 555 9001", "9001"):
        r = recepcion.post("/pacientes", data={"q": q})
        assert "Ibáñez, Carla" in r.text, q
    assert "No hay pacientes que coincidan" in recepcion.post("/pacientes", data={"q": "zzz"}).text
    assert "Ibáñez" not in recepcion.post("/pacientes", data={"q": "%"}).text
    # sin sesión no se ve nada
    from fastapi.testclient import TestClient
    assert TestClient(web.app, follow_redirects=False).get("/pacientes").status_code == 303


def test_el_medico_solo_ve_a_sus_pacientes_y_sus_turnos(conn, centro, recepcion):
    otro = conn.execute(
        "INSERT INTO medicos (nombre, especialidad) VALUES ('Otro Médico', 'Psiquiatría') RETURNING id"
    ).fetchone()[0]
    mio, ajeno, mixto = centro["pacientes"][:3]
    _pasado(conn, centro, mio, 10)
    _pasado(conn, centro, ajeno, 10, medico=otro)
    _pasado(conn, centro, mixto, 10)
    _pasado(conn, centro, mixto, 20, medico=otro, asistencia="ausente_sin_aviso")
    medico = entrar(conn, "medico", centro["medico"])

    assert medico.get(f"/pacientes/{mio}").status_code == 200
    assert medico.get(f"/pacientes/{ajeno}").status_code == 404
    r = medico.get(f"/pacientes/{mixto}")
    texto = " ".join(r.text.split())
    assert "Otro Médico" not in texto and "<dt>Faltó sin avisar</dt><dd>0</dd>" in texto
    assert "Darle un turno" not in texto and "Corregir sus datos" not in texto
    assert "Comparte el teléfono" not in texto
    # no busca pacientes ni cambia datos
    assert medico.get("/pacientes").status_code == 403
    assert medico.post("/pacientes", data={"q": "Prueba"}).status_code == 403
    r = medico.post(f"/pacientes/{mio}", data={"nombre": "X", "apellido": "Y", "telefono": "3515550009"})
    assert r.status_code == 403
    assert conn.execute("SELECT apellido FROM pacientes WHERE id = %s", (mio,)).fetchone()[0] == "Prueba"
