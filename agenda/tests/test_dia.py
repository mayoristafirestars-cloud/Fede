"""Pruebas de lo que pasa el día del turno: estados, sobreturnos, historial."""

from datetime import datetime, timedelta

import pytest

from agenda import motor

from .conftest import proximo


def _hoy_a_las(hora: int, minuto: int = 0) -> datetime:
    return datetime.now(motor.ZONA).replace(hour=hora, minute=minuto, second=0, microsecond=0)


@pytest.fixture
def atiende_hoy(conn, centro):
    """La médica del centro ficticio atiende también hoy, todo el día."""
    conn.execute(
        "INSERT INTO excepciones_horario (medico_id, sede_id, fecha, hora_desde, hora_hasta) "
        "VALUES (%s, %s, %s, '00:00', '23:59')",
        (centro["medico"], centro["sede"], datetime.now(motor.ZONA).date()),
    )
    return centro


def _dar(conn, c, inicio, paciente=0, **extra):
    return motor.dar_turno(
        conn,
        medico_id=c["medico"],
        sede_id=c["sede"],
        tipo_consulta_id=c["tipo"],
        paciente_id=c["pacientes"][paciente],
        inicio=inicio,
        clave=f"p-{paciente}-{inicio.isoformat()}-{extra.get('sobreturno', False)}",
        **extra,
    )


def test_recepcion_da_un_turno_ya_confirmado(conn, centro):
    t = _dar(conn, centro, proximo(1, 9))
    assert (t.estado, t.asistencia, t.sobreturno) == ("confirmado", "pendiente", False)


def test_recepcion_no_pisa_un_turno_existente(conn, centro):
    _dar(conn, centro, proximo(1, 9))
    with pytest.raises(motor.HorarioNoDisponible):
        _dar(conn, centro, proximo(1, 9), paciente=1)


def test_flujo_del_dia_guarda_las_horas(conn, atiende_hoy):
    t = _dar(conn, atiende_hoy, _hoy_a_las(0, 0))
    assert motor.marcar(conn, t.id, "en_sala").asistencia == "en_sala"
    assert motor.marcar(conn, t.id, "en_consulta", actor="medico").asistencia == "en_consulta"
    assert motor.marcar(conn, t.id, "atendido", actor="medico").asistencia == "atendido"
    llego, entro, salio = conn.execute(
        "SELECT llego_en, inicio_consulta_en, fin_consulta_en FROM turnos WHERE id = %s", (t.id,)
    ).fetchone()
    assert llego is not None and entro is not None and salio is not None


def test_deshacer_una_marca_borra_la_hora_de_llegada(conn, atiende_hoy):
    t = _dar(conn, atiende_hoy, _hoy_a_las(0, 0))
    motor.marcar(conn, t.id, "en_sala")
    assert motor.marcar(conn, t.id, "pendiente").asistencia == "pendiente"
    assert conn.execute("SELECT llego_en FROM turnos WHERE id = %s", (t.id,)).fetchone()[0] is None


def test_no_se_marca_llegada_otro_dia(conn, centro):
    t = _dar(conn, centro, proximo(1, 9))
    with pytest.raises(motor.ErrorDeAgenda):
        motor.marcar(conn, t.id, "en_sala")


def test_no_se_marca_ausente_antes_de_la_hora(conn, centro):
    t = _dar(conn, centro, proximo(1, 9))
    with pytest.raises(motor.ErrorDeAgenda):
        motor.marcar(conn, t.id, "ausente_sin_aviso")
    assert motor.marcar(conn, t.id, "ausente_con_aviso").asistencia == "ausente_con_aviso"


def test_no_se_cancela_un_turno_atendido(conn, atiende_hoy):
    t = _dar(conn, atiende_hoy, _hoy_a_las(0, 0))
    motor.marcar(conn, t.id, "atendido")
    with pytest.raises(motor.ErrorDeAgenda):
        motor.cancelar(conn, t.id, motivo="paciente", actor="recepcion")


def test_recepcion_debe_indicar_motivo_al_cancelar(conn, centro):
    t = _dar(conn, centro, proximo(1, 9))
    with pytest.raises(motor.ErrorDeAgenda):
        motor.cancelar(conn, t.id, actor="recepcion")
    with pytest.raises(motor.ErrorDeAgenda):
        motor.cancelar(conn, t.id, motivo="porque sí", actor="recepcion")
    assert motor.cancelar(conn, t.id, motivo="medico", actor="recepcion").estado == "cancelado"


def test_sobreturno_va_encima_y_respeta_el_tope(conn, centro):
    _dar(conn, centro, proximo(1, 9))
    _dar(conn, centro, proximo(1, 9, 30), paciente=1)
    s1 = _dar(conn, centro, proximo(1, 9), paciente=2, sobreturno=True)
    assert s1.sobreturno
    _dar(conn, centro, proximo(1, 9, 30), paciente=3, sobreturno=True)
    with pytest.raises(motor.SobreturnosAgotados):  # el tope por defecto es 2 por día
        _dar(conn, centro, proximo(1, 9, 30), paciente=4, sobreturno=True)
    # Cancelar uno devuelve el cupo.
    motor.cancelar(conn, s1.id, motivo="paciente", actor="recepcion")
    _dar(conn, centro, proximo(1, 9), paciente=5, sobreturno=True)


def test_sobreturno_en_horario_libre_se_rechaza(conn, centro):
    with pytest.raises(motor.ErrorDeAgenda, match="libre"):
        _dar(conn, centro, proximo(1, 9), sobreturno=True)


def test_medico_sin_sobreturnos(conn, centro):
    conn.execute("UPDATE medicos SET sobreturnos_por_dia = 0")
    _dar(conn, centro, proximo(1, 9))
    with pytest.raises(motor.SobreturnosAgotados):
        _dar(conn, centro, proximo(1, 9), paciente=1, sobreturno=True)


def test_el_sobreturno_no_saca_horarios_libres(conn, centro):
    dia = proximo(1, 9).date()
    _dar(conn, centro, proximo(1, 9))
    antes = motor.horarios_disponibles(
        conn, medico_id=centro["medico"], tipo_consulta_id=centro["tipo"], desde=dia, hasta=dia
    )
    _dar(conn, centro, proximo(1, 9), paciente=1, sobreturno=True)
    despues = motor.horarios_disponibles(
        conn, medico_id=centro["medico"], tipo_consulta_id=centro["tipo"], desde=dia, hasta=dia
    )
    assert antes == despues and len(antes) == 5


def test_el_bot_no_puede_dar_sobreturnos(conn, centro):
    _dar(conn, centro, proximo(1, 9))
    with pytest.raises(Exception):
        conn.execute(
            "INSERT INTO turnos (medico_id, sede_id, tipo_consulta_id, paciente_id, periodo, "
            "estado, origen, sobreturno) VALUES (%s, %s, %s, %s, tstzrange(%s, %s), "
            "'confirmado', 'whatsapp', true)",
            (
                centro["medico"],
                centro["sede"],
                centro["tipo"],
                centro["pacientes"][1],
                proximo(1, 9),
                proximo(1, 9, 30),
            ),
        )


def test_tiempo_de_reposicion_separa_los_turnos(conn, centro):
    conn.execute("UPDATE tipos_consulta SET reposicion_min = 10")
    dia = proximo(1, 9).date()
    libres = motor.horarios_disponibles(
        conn, medico_id=centro["medico"], tipo_consulta_id=centro["tipo"], desde=dia, hasta=dia
    )
    assert [h.inicio.strftime("%H:%M") for h in libres] == ["09:00", "09:40", "10:20", "11:00"]
    _dar(conn, centro, proximo(1, 9))
    with pytest.raises(motor.HorarioNoDisponible):  # 9:30 cae en la reposición del de las 9
        _dar(conn, centro, proximo(1, 9, 30), paciente=1)
    _dar(conn, centro, proximo(1, 9, 40), paciente=1)


def test_atencion_extra_en_una_fecha(conn, centro):
    martes = proximo(2, 15)
    with pytest.raises(motor.FueraDeHorario):
        _dar(conn, centro, martes)
    conn.execute(
        "INSERT INTO excepciones_horario (medico_id, sede_id, fecha, hora_desde, hora_hasta) "
        "VALUES (%s, %s, %s, '15:00', '16:00')",
        (centro["medico"], centro["sede"], martes.date()),
    )
    libres = motor.horarios_disponibles(
        conn,
        medico_id=centro["medico"],
        tipo_consulta_id=centro["tipo"],
        desde=martes.date(),
        hasta=martes.date(),
    )
    assert len(libres) == 2
    assert _dar(conn, centro, martes).estado == "confirmado"


def test_proximos_horarios_salta_los_ocupados(conn, centro):
    _dar(conn, centro, proximo(1, 9))
    hoy = datetime.now(motor.ZONA).date()
    proximos = motor.proximos_horarios(
        conn, medico_id=centro["medico"], tipo_consulta_id=centro["tipo"], desde=hoy, cantidad=7
    )
    assert len(proximos) == 7
    assert proximos[0].inicio == proximo(1, 9, 30)
    assert proximos[5].inicio == proximo(1, 9) + timedelta(days=7)


def test_aviso_de_otro_turno_el_mismo_dia(conn, centro):
    t = _dar(conn, centro, proximo(1, 9))
    dia = proximo(1, 9).date()
    paciente = centro["pacientes"][0]
    assert [x.id for x in motor.otros_turnos_del_dia(conn, paciente_id=paciente, fecha=dia)] == [
        t.id
    ]
    assert motor.otros_turnos_del_dia(conn, paciente_id=paciente, fecha=dia, excluir=t.id) == []
    assert motor.otros_turnos_del_dia(conn, paciente_id=centro["pacientes"][1], fecha=dia) == []


def test_historial_dice_quien_hizo_que(conn, centro):
    t = _dar(conn, centro, proximo(1, 9))
    motor.paciente_confirmo(conn, t.id)
    motor.paciente_confirmo(conn, t.id)  # repetido: no agrega renglón
    nuevo = motor.reprogramar(
        conn, t.id, nuevo_inicio=proximo(1, 10), clave="mover-1", actor="recepcion"
    )
    motor.cancelar(conn, nuevo.id, motivo="paciente", actor="recepcion")
    viejo = [(h["actor"], h["accion"]) for h in motor.historial(conn, t.id)]
    assert viejo == [
        ("recepcion", "turno dado"),
        ("paciente", "el paciente confirmó que viene"),
        ("recepcion", "reprogramado"),
    ]
    del_nuevo = [(h["actor"], h["accion"]) for h in motor.historial(conn, nuevo.id)]
    assert del_nuevo == [("recepcion", "turno dado"), ("recepcion", "cancelado")]


def test_historial_de_una_reserva_del_bot(conn, centro):
    t = motor.reservar_temporal(
        conn,
        medico_id=centro["medico"],
        sede_id=centro["sede"],
        tipo_consulta_id=centro["tipo"],
        paciente_id=centro["pacientes"][0],
        inicio=proximo(1, 9),
        clave="bot-1",
    )
    motor.confirmar(conn, t.id)
    assert [(h["actor"], h["accion"]) for h in motor.historial(conn, t.id)] == [
        ("bot", "reserva temporal"),
        ("bot", "turno registrado"),
    ]
