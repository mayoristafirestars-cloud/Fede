"""Pruebas de la configuración del centro: médicos, horarios, tipos, licencias y días extra."""

from datetime import datetime, timedelta

import pytest

from agenda import configuracion as cfg
from agenda import motor, web

from .conftest import URL, proximo
from .test_web import entrar


def _libres(conn, centro, dia, medico=None):
    return [
        h.inicio
        for h in motor.horarios_disponibles(
            conn, medico_id=medico or centro["medico"], sede_id=centro["sede"],
            tipo_consulta_id=centro["tipo"], desde=dia, hasta=dia,
        )
    ]  # fmt: skip


def _dar(conn, centro, inicio, n=0):
    return motor.dar_turno(
        conn, medico_id=centro["medico"], sede_id=centro["sede"], tipo_consulta_id=centro["tipo"],
        paciente_id=centro["pacientes"][n], inicio=inicio, clave=f"cfg-{inicio.isoformat()}-{n}",
    )  # fmt: skip


# --- Médicos, tipos y sedes ---


def test_medico_nuevo_con_horario_ofrece_turnos(conn, centro):
    m = cfg.guardar_medico(conn, None, nombre="  Luis   Sosa ", especialidad="Clínica")
    assert conn.execute("SELECT nombre FROM medicos WHERE id = %s", (m,)).fetchone()[0] == "Luis Sosa"
    martes = proximo(2, 9).date()
    assert _libres(conn, centro, martes, m) == []
    cfg.agregar_franja(conn, medico_id=m, sede_id=centro["sede"], dia_semana=2,
                       hora_desde="14:00", hora_hasta="16:00")  # fmt: skip
    assert len(_libres(conn, centro, martes, m)) == 4


@pytest.mark.parametrize(
    "datos",
    [
        {"nombre": "", "especialidad": "Clínica"},
        {"nombre": "Ana", "especialidad": " "},
        {"nombre": "x" * 81, "especialidad": "Clínica"},
        {"nombre": "Ana", "especialidad": "Clínica", "sobreturnos_por_dia": "muchos"},
        {"nombre": "Ana", "especialidad": "Clínica", "sobreturnos_por_dia": 11},
    ],
)
def test_medico_con_datos_malos_no_se_guarda(conn, centro, datos):
    with pytest.raises(cfg.ErrorDeConfiguracion):
        cfg.guardar_medico(conn, None, **datos)
    assert conn.execute("SELECT count(*) FROM medicos").fetchone()[0] == 1


def test_medico_inexistente(conn, centro):
    with pytest.raises(cfg.ErrorDeConfiguracion):
        cfg.guardar_medico(conn, 9999, nombre="Ana", especialidad="Clínica")


def test_medico_de_baja_no_recibe_turnos_nuevos_y_conserva_los_dados(conn, centro):
    lunes = proximo(1, 9)
    t = _dar(conn, centro, lunes)
    cfg.guardar_medico(conn, centro["medico"], nombre="Paula Ferreyra",
                       especialidad="Cardiología", activo=False)  # fmt: skip
    assert _libres(conn, centro, lunes.date()) == []
    with pytest.raises(motor.ErrorDeAgenda):
        _dar(conn, centro, lunes + timedelta(minutes=30), 1)
    assert conn.execute("SELECT estado FROM turnos WHERE id = %s", (t.id,)).fetchone()[0] == "confirmado"


@pytest.mark.parametrize("duracion", ["", "0", "7", "245", "abc"])
def test_tipo_con_duracion_mala(conn, centro, duracion):
    with pytest.raises(cfg.ErrorDeConfiguracion):
        cfg.guardar_tipo(conn, None, nombre="Control", duracion_min=duracion)


def test_cambiar_duracion_no_mueve_turnos_dados(conn, centro):
    lunes = proximo(1, 9)
    t = _dar(conn, centro, lunes)
    cfg.guardar_tipo(conn, centro["tipo"], nombre="Consulta", duracion_min=60, reposicion_min=0)
    fin = conn.execute("SELECT upper(periodo) FROM turnos WHERE id = %s", (t.id,)).fetchone()[0]
    assert fin == lunes + timedelta(minutes=30)
    libres = _libres(conn, centro, lunes.date())
    assert [h.strftime("%H:%M") for h in libres] == ["10:00", "11:00"]


def test_sede(conn, centro):
    cfg.guardar_sede(conn, centro["sede"], "Centro Norte", "Av. Colón 1300")
    assert conn.execute("SELECT nombre FROM sedes").fetchone()[0] == "Centro Norte"
    with pytest.raises(cfg.ErrorDeConfiguracion):
        cfg.guardar_sede(conn, centro["sede"], "Centro", "")


# --- Horario semanal ---


def test_franja_que_se_pisa_se_rechaza(conn, centro):
    with pytest.raises(cfg.ErrorDeConfiguracion, match="se pisa"):
        cfg.agregar_franja(conn, medico_id=centro["medico"], sede_id=centro["sede"], dia_semana=1,
                           hora_desde="11:00", hora_hasta="13:00")  # fmt: skip
    # pegada a la anterior sí se puede
    cfg.agregar_franja(conn, medico_id=centro["medico"], sede_id=centro["sede"], dia_semana=1,
                       hora_desde="12:00", hora_hasta="13:00")  # fmt: skip


@pytest.mark.parametrize(
    "datos",
    [
        {"dia_semana": 8, "hora_desde": "09:00", "hora_hasta": "10:00"},
        {"dia_semana": 2, "hora_desde": "10:00", "hora_hasta": "09:00"},
        {"dia_semana": 2, "hora_desde": "", "hora_hasta": "09:00"},
        {"dia_semana": 2, "hora_desde": "09:00", "hora_hasta": "10:00", "sede_id": 0},
    ],
)
def test_franja_con_datos_malos(conn, centro, datos):
    datos = {"sede_id": centro["sede"], **datos}
    with pytest.raises(cfg.ErrorDeConfiguracion):
        cfg.agregar_franja(conn, medico_id=centro["medico"], **datos)


def test_quitar_franja_vieja_conserva_el_pasado_y_marca_turnos(conn, centro):
    lunes = proximo(1, 9)
    t = _dar(conn, centro, lunes)
    franja = conn.execute("SELECT id FROM horarios").fetchone()[0]
    assert cfg.quitar_franja(conn, franja) == centro["medico"]
    hasta = conn.execute("SELECT vigente_hasta FROM horarios WHERE id = %s", (franja,)).fetchone()[0]
    assert hasta == datetime.now(motor.ZONA).date() - timedelta(days=1)
    assert _libres(conn, centro, lunes.date()) == []
    revisar = cfg.turnos_para_revisar(conn)
    assert [(r["id"], r["problema"]) for r in revisar] == [(t.id, "horario")]
    # el turno no se canceló solo
    assert conn.execute("SELECT estado FROM turnos WHERE id = %s", (t.id,)).fetchone()[0] == "confirmado"


def test_quitar_franja_cargada_hoy_la_borra(conn, centro):
    f = cfg.agregar_franja(conn, medico_id=centro["medico"], sede_id=centro["sede"], dia_semana=3,
                           hora_desde="09:00", hora_hasta="10:00")  # fmt: skip
    cfg.quitar_franja(conn, f)
    assert conn.execute("SELECT count(*) FROM horarios WHERE id = %s", (f,)).fetchone()[0] == 0
    with pytest.raises(cfg.ErrorDeConfiguracion):
        cfg.quitar_franja(conn, f)


# --- Licencias y días extra ---


def test_licencia_de_dias_completos(conn, centro):
    lunes = proximo(1, 9)
    t = _dar(conn, centro, lunes)
    adentro = cfg.agregar_licencia(conn, medico_id=centro["medico"],
                                   desde=lunes.date().isoformat(), hasta="")  # fmt: skip
    assert [x.id for x in adentro] == [t.id]
    assert _libres(conn, centro, lunes.date()) == []
    assert len(_libres(conn, centro, lunes.date() + timedelta(days=7))) == 6
    assert [(r["id"], r["problema"]) for r in cfg.turnos_para_revisar(conn)] == [(t.id, "licencia")]
    bloqueo = conn.execute("SELECT id FROM bloqueos").fetchone()[0]
    cfg.quitar_licencia(conn, bloqueo)
    assert len(_libres(conn, centro, lunes.date())) == 5
    assert cfg.turnos_para_revisar(conn) == []


def test_licencia_de_parte_del_dia(conn, centro):
    lunes = proximo(1, 9).date().isoformat()
    cfg.agregar_licencia(conn, medico_id=centro["medico"], desde=lunes, hasta=lunes,
                         hora_desde="09:00", hora_hasta="10:30")  # fmt: skip
    libres = _libres(conn, centro, proximo(1, 9).date())
    assert [h.strftime("%H:%M") for h in libres] == ["10:30", "11:00", "11:30"]


@pytest.mark.parametrize(
    "datos",
    [
        {"desde": "", "hasta": ""},
        {"desde": "2020-01-01", "hasta": "2020-01-05"},
        {"desde": "2031-02-10", "hasta": "2031-02-01"},
        {"desde": "2031-02-10", "hasta": "2033-02-10"},
        {"desde": "2031-02-10", "hasta": "2031-02-10", "hora_desde": "09:00"},
        {"desde": "2031-02-10", "hasta": "2031-02-10", "hora_desde": "10:00", "hora_hasta": "09:00"},
    ],
)
def test_licencia_con_datos_malos(conn, centro, datos):
    with pytest.raises(cfg.ErrorDeConfiguracion):
        cfg.agregar_licencia(conn, medico_id=centro["medico"], **datos)
    assert conn.execute("SELECT count(*) FROM bloqueos").fetchone()[0] == 0


def test_licencia_que_viene_de_google_no_se_quita_desde_aca(conn, centro):
    lunes = proximo(1, 9)
    motor.crear_bloqueo(conn, medico_id=centro["medico"], desde=lunes,
                        hasta=lunes + timedelta(hours=1), origen="google")  # fmt: skip
    bloqueo = conn.execute("SELECT id FROM bloqueos").fetchone()[0]
    with pytest.raises(cfg.ErrorDeConfiguracion):
        cfg.quitar_licencia(conn, bloqueo)


def test_dia_extra(conn, centro):
    sabado = proximo(6, 9).date()
    assert _libres(conn, centro, sabado) == []
    e = cfg.agregar_dia_extra(conn, medico_id=centro["medico"], sede_id=centro["sede"],
                              fecha=sabado.isoformat(), hora_desde="09:00", hora_hasta="11:00")  # fmt: skip
    assert len(_libres(conn, centro, sabado)) == 4
    with pytest.raises(cfg.ErrorDeConfiguracion, match="Ya hay"):
        cfg.agregar_dia_extra(conn, medico_id=centro["medico"], sede_id=centro["sede"],
                              fecha=sabado.isoformat(), hora_desde="10:00", hora_hasta="12:00")  # fmt: skip
    with pytest.raises(cfg.ErrorDeConfiguracion, match="ya pasó"):
        cfg.agregar_dia_extra(conn, medico_id=centro["medico"], sede_id=centro["sede"],
                              fecha="2020-01-04", hora_desde="09:00", hora_hasta="11:00")  # fmt: skip
    t = _dar(conn, centro, proximo(6, 9))
    assert cfg.turnos_para_revisar(conn) == []
    cfg.quitar_dia_extra(conn, e)
    assert [r["id"] for r in cfg.turnos_para_revisar(conn)] == [t.id]


def test_turnos_bien_ubicados_no_aparecen_para_revisar(conn, centro):
    _dar(conn, centro, proximo(1, 9))
    _dar(conn, centro, proximo(1, 11, 30), 1)
    assert cfg.turnos_para_revisar(conn) == []


# --- Pantallas ---


@pytest.fixture
def admin(conn, centro, monkeypatch):
    monkeypatch.setattr(web, "URL", URL)
    monkeypatch.setattr(web, "SOLO_HTTPS", False)
    return entrar(conn, "administrador")


def test_solo_el_administrador_entra_a_configuracion(conn, centro, admin):
    assert admin.get("/config").status_code == 200
    assert admin.get(f"/config/medicos/{centro['medico']}").status_code == 200
    for c in (entrar(conn, "recepcion"), entrar(conn, "medico", centro["medico"])):
        assert c.get("/config").status_code == 403
        assert c.get(f"/config/medicos/{centro['medico']}").status_code == 403
        r = c.post("/config/medicos", data={"nombre": "Intruso", "especialidad": "X"})
        assert r.status_code == 403
        assert "Configuración" not in c.get("/").text
    assert conn.execute("SELECT count(*) FROM medicos").fetchone()[0] == 1


def test_configuracion_sin_csrf_se_rechaza(conn, centro, admin):
    admin.csrf = "otro"
    r = admin.post("/config/medicos", data={"nombre": "Ana Ruiz", "especialidad": "Clínica"})
    assert r.status_code == 403
    assert conn.execute("SELECT count(*) FROM medicos").fetchone()[0] == 1


def test_recorrido_completo_por_pantalla(conn, centro, admin):
    r = admin.post("/config/medicos", data={"nombre": "Ana Ruiz", "especialidad": "Clínica"})
    assert r.status_code == 303
    destino = r.headers["location"]
    m = int(destino.split("/config/medicos/")[1].split("?")[0])
    pagina = admin.get(destino).text
    assert "Ana Ruiz" in pagina and "No atiende" in pagina
    assert "Sin horario cargado" in admin.get("/config").text

    r = admin.post(f"/config/medicos/{m}/franjas",
                   data={"dia": "2", "desde": "14:00", "hasta": "18:00", "sede": centro["sede"]})  # fmt: skip
    assert r.headers["location"].endswith("#horario")
    assert "14:00 a 18:00" in admin.get(f"/config/medicos/{m}").text

    r = admin.post(f"/config/medicos/{m}/franjas",
                   data={"dia": "2", "desde": "17:00", "hasta": "19:00", "sede": centro["sede"]})  # fmt: skip
    assert "No se guardó" in admin.get(r.headers["location"]).text
    assert conn.execute("SELECT count(*) FROM horarios WHERE medico_id = %s", (m,)).fetchone()[0] == 1

    martes = proximo(2, 14)
    grilla = admin.get(f"/?fecha={martes.date().isoformat()}").text
    assert "Ana Ruiz" in grilla

    admin.post(f"/config/medicos/{m}", data={"nombre": "Ana Ruiz", "especialidad": "Clínica",
                                             "sobreturnos": "0"})  # fmt: skip  (sin tilde: de baja)
    assert "De baja" in admin.get("/config").text
    assert "Ana Ruiz" not in admin.get(f"/?fecha={martes.date().isoformat()}").text


def test_licencia_por_pantalla_avisa_los_turnos_que_quedan_adentro(conn, centro, admin):
    lunes = proximo(1, 9)
    t = _dar(conn, centro, lunes)
    r = admin.post(f"/config/medicos/{centro['medico']}/licencias",
                   data={"desde": lunes.date().isoformat(), "hasta": lunes.date().isoformat()})  # fmt: skip
    pagina = admin.get(r.headers["location"]).text
    assert "Hay 1 turnos ya dados" in pagina and "1 turno para revisar" in pagina
    assert f"/turnos/{t.id}/mover" in pagina and "Dentro de una licencia" in pagina
    assert "1 turno para revisar" in admin.get("/config").text
    assert "motivo" not in [c.name for c in conn.execute("SELECT * FROM bloqueos").description]


def test_tipo_y_sede_por_pantalla(conn, centro, admin):
    admin.post("/config/tipos", data={"nombre": "Control", "duracion": "20", "reposicion": "5"})
    fila = conn.execute(
        "SELECT duracion_min, reposicion_min, reservable_por_bot FROM tipos_consulta "
        "WHERE nombre = 'Control'"
    ).fetchone()
    assert tuple(fila) == (20, 5, False)
    r = admin.post(f"/config/tipos/{centro['tipo']}", data={"nombre": "Consulta", "duracion": "33"})
    assert "No se guardó" in admin.get(r.headers["location"]).text
    admin.post(f"/config/sedes/{centro['sede']}", data={"nombre": "Sede Centro", "direccion": "Av. Colón 1300"})
    assert "Sede Centro" in admin.get("/config").text


def test_pagina_de_medico_inexistente(admin):
    assert admin.get("/config/medicos/9999").status_code == 404
