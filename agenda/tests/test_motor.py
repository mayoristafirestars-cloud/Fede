from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier

import pytest

from agenda import motor
from agenda.tests.conftest import conectar, proximo


def reservar(conn, centro, inicio, paciente=0, clave="c1"):
    return motor.reservar_temporal(
        conn,
        medico_id=centro["medico"],
        sede_id=centro["sede"],
        tipo_consulta_id=centro["tipo"],
        paciente_id=centro["pacientes"][paciente],
        inicio=inicio,
        clave=clave,
    )


def activos(conn):
    return conn.execute(
        "SELECT count(*) FROM turnos WHERE estado IN ('temporal', 'confirmado')"
    ).fetchone()[0]


def test_reservar_y_confirmar(conn, centro):
    turno = reservar(conn, centro, proximo(1, 9))
    assert turno.estado == "temporal" and turno.vence_en is not None
    assert turno.fin - turno.inicio == timedelta(minutes=30)
    confirmado = motor.confirmar(conn, turno.id)
    assert confirmado.estado == "confirmado" and confirmado.vence_en is None
    assert motor.confirmar(conn, turno.id) == confirmado


def test_el_mismo_horario_no_se_da_dos_veces(conn, centro):
    reservar(conn, centro, proximo(1, 9), paciente=0, clave="a")
    with pytest.raises(motor.HorarioNoDisponible):
        reservar(conn, centro, proximo(1, 9), paciente=1, clave="b")
    # Un horario que se pisa a medias tampoco entra.
    with pytest.raises(motor.HorarioNoDisponible):
        reservar(conn, centro, proximo(1, 9, 15), paciente=1, clave="c")
    assert activos(conn) == 1


@pytest.mark.parametrize("ronda", range(5))
def test_cincuenta_pedidos_simultaneos_dan_un_solo_turno(conn, centro, ronda):
    inicio = proximo(1, 10)
    largada = Barrier(50)

    def pedir(i):
        c = conectar()
        try:
            largada.wait()
            reservar(c, centro, inicio, paciente=i, clave=f"p{i}")
            return "reservado"
        except motor.HorarioNoDisponible:
            return "ocupado"
        finally:
            c.close()

    with ThreadPoolExecutor(50) as hilos:
        resultados = list(hilos.map(pedir, range(50)))

    assert resultados.count("reservado") == 1
    assert resultados.count("ocupado") == 49
    assert activos(conn) == 1


def test_reintento_con_la_misma_clave_devuelve_la_misma_reserva(conn, centro):
    primero = reservar(conn, centro, proximo(1, 9), clave="msg-1")
    segundo = reservar(conn, centro, proximo(1, 9), clave="msg-1")
    assert primero.id == segundo.id
    assert conn.execute("SELECT count(*) FROM turnos").fetchone()[0] == 1


def test_reserva_vencida_libera_el_horario(conn, centro):
    turno = reservar(conn, centro, proximo(1, 9), paciente=0, clave="a")
    conn.execute("UPDATE turnos SET vence_en = now() - interval '1 second' WHERE id = %s", (turno.id,))

    with pytest.raises(motor.ReservaVencida):
        motor.confirmar(conn, turno.id)

    libres = motor.horarios_disponibles(
        conn,
        medico_id=centro["medico"],
        tipo_consulta_id=centro["tipo"],
        desde=proximo(1, 9).date(),
        hasta=proximo(1, 9).date(),
    )
    assert proximo(1, 9) in [h.inicio for h in libres]

    otro = reservar(conn, centro, proximo(1, 9), paciente=1, clave="b")
    assert otro.estado == "temporal"
    estado = conn.execute("SELECT estado FROM turnos WHERE id = %s", (turno.id,)).fetchone()[0]
    assert estado == "vencido"


def test_vencer_reservas_limpia_las_vencidas(conn, centro):
    turno = reservar(conn, centro, proximo(1, 9))
    reservar(conn, centro, proximo(1, 10), paciente=1, clave="vigente")
    conn.execute("UPDATE turnos SET vence_en = now() - interval '1 second' WHERE id = %s", (turno.id,))
    assert motor.vencer_reservas(conn) == 1
    assert activos(conn) == 1


def test_cancelar_libera_el_horario(conn, centro):
    turno = motor.confirmar(conn, reservar(conn, centro, proximo(1, 9), clave="a").id)
    cancelado = motor.cancelar(conn, turno.id)
    assert cancelado.estado == "cancelado"
    assert motor.cancelar(conn, turno.id).estado == "cancelado"
    nuevo = reservar(conn, centro, proximo(1, 9), paciente=1, clave="b")
    assert nuevo.estado == "temporal"


def test_cancelacion_y_reserva_cruzadas_nunca_dejan_dos_turnos(conn, centro):
    inicio = proximo(1, 11)
    for ronda in range(20):
        turno = motor.confirmar(conn, reservar(conn, centro, inicio, clave=f"base{ronda}").id)
        largada = Barrier(2)

        def cancelar():
            c = conectar()
            largada.wait()
            motor.cancelar(c, turno.id)
            c.close()

        def tomar():
            c = conectar()
            largada.wait()
            try:
                reservar(c, centro, inicio, paciente=1, clave=f"nuevo{ronda}")
            except motor.HorarioNoDisponible:
                pass
            c.close()

        with ThreadPoolExecutor(2) as hilos:
            for tarea in [hilos.submit(cancelar), hilos.submit(tomar)]:
                tarea.result()

        assert activos(conn) <= 1
        conn.execute("UPDATE turnos SET estado = 'cancelado', vence_en = NULL")


def test_reprogramar_mueve_el_turno(conn, centro):
    turno = motor.confirmar(conn, reservar(conn, centro, proximo(1, 9), clave="a").id)
    nuevo = motor.reprogramar(conn, turno.id, nuevo_inicio=proximo(1, 11), clave="cambio-1")
    assert nuevo.estado == "confirmado" and nuevo.inicio == proximo(1, 11)
    viejo = conn.execute("SELECT estado FROM turnos WHERE id = %s", (turno.id,)).fetchone()[0]
    assert viejo == "cancelado"
    # El reintento del mismo cambio no hace nada nuevo.
    assert motor.reprogramar(conn, turno.id, nuevo_inicio=proximo(1, 11), clave="cambio-1") == nuevo
    assert activos(conn) == 1


def test_reprogramar_a_horario_ocupado_conserva_el_turno(conn, centro):
    mio = motor.confirmar(conn, reservar(conn, centro, proximo(1, 9), clave="a").id)
    motor.confirmar(conn, reservar(conn, centro, proximo(1, 11), paciente=1, clave="b").id)
    with pytest.raises(motor.HorarioNoDisponible):
        motor.reprogramar(conn, mio.id, nuevo_inicio=proximo(1, 11), clave="cambio-1")
    estado = conn.execute("SELECT estado FROM turnos WHERE id = %s", (mio.id,)).fetchone()[0]
    assert estado == "confirmado"
    assert activos(conn) == 2


def test_fuera_del_horario_de_atencion_se_rechaza(conn, centro):
    with pytest.raises(motor.FueraDeHorario):
        reservar(conn, centro, proximo(1, 14))  # lunes a la tarde
    with pytest.raises(motor.FueraDeHorario):
        reservar(conn, centro, proximo(2, 9), clave="b")  # martes
    with pytest.raises(motor.FueraDeHorario):
        reservar(conn, centro, proximo(1, 11, 45), clave="c")  # termina después de las 12
    with pytest.raises(motor.FueraDeHorario):
        reservar(conn, centro, proximo(1, 9) - timedelta(days=14), clave="d")  # ya pasó
    assert activos(conn) == 0


def test_bloqueo_saca_horarios_y_avisa_conflictos(conn, centro):
    dado = motor.confirmar(conn, reservar(conn, centro, proximo(1, 9), clave="a").id)
    conflictos = motor.crear_bloqueo(
        conn, medico_id=centro["medico"], desde=proximo(1, 9), hasta=proximo(1, 10), origen="google"
    )
    assert [t.id for t in conflictos] == [dado.id]
    # El turno ya dado no se toca.
    assert conn.execute("SELECT estado FROM turnos WHERE id = %s", (dado.id,)).fetchone()[0] == "confirmado"
    with pytest.raises(motor.HorarioNoDisponible):
        reservar(conn, centro, proximo(1, 9, 30), paciente=1, clave="b")
    libres = motor.horarios_disponibles(
        conn,
        medico_id=centro["medico"],
        tipo_consulta_id=centro["tipo"],
        desde=proximo(1, 9).date(),
        hasta=proximo(1, 9).date(),
    )
    assert [h.inicio for h in libres] == [proximo(1, 10), proximo(1, 10, 30), proximo(1, 11), proximo(1, 11, 30)]


def test_disponibilidad_lista_solo_lo_libre(conn, centro):
    dia = proximo(1, 9).date()
    consulta = dict(medico_id=centro["medico"], tipo_consulta_id=centro["tipo"], desde=dia, hasta=dia)
    assert len(motor.horarios_disponibles(conn, **consulta)) == 6
    motor.confirmar(conn, reservar(conn, centro, proximo(1, 9), clave="a").id)
    reservar(conn, centro, proximo(1, 10), paciente=1, clave="b")
    libres = [h.inicio for h in motor.horarios_disponibles(conn, **consulta)]
    assert proximo(1, 9) not in libres and proximo(1, 10) not in libres
    assert len(libres) == 4


def test_la_base_rechaza_superposicion_aunque_se_saltee_el_motor(conn, centro):
    import psycopg

    sql = """INSERT INTO turnos (medico_id, sede_id, tipo_consulta_id, paciente_id, periodo,
                                 estado, origen)
             VALUES (%s, %s, %s, %s, tstzrange(%s, %s), 'confirmado', 'panel')"""
    datos = (centro["medico"], centro["sede"], centro["tipo"], centro["pacientes"][0],
             proximo(1, 9), proximo(1, 9, 30))
    conn.execute(sql, datos)
    with pytest.raises(psycopg.errors.ExclusionViolation):
        conn.execute(sql, datos)
