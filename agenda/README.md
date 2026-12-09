# Agenda de turnos

Agenda propia de un centro médico chico: es la fuente oficial de
disponibilidad. Tiene el motor de reservas y la pantalla de recepción.
Todavía no tiene inicio de sesión, WhatsApp ni Google Calendar, así que por
ahora sólo se usa con datos ficticios. Es independiente del resto del
repositorio.

- `esquema.sql`: tablas. La base rechaza dos turnos activos superpuestos para
  el mismo médico (restricción `turnos_sin_superposicion`); la única excepción
  es el sobreturno, con tope diario por médico.
- `motor.py`: horarios disponibles, reserva temporal de 5 minutos, dar,
  confirmar, cancelar (con motivo) y reprogramar turnos, bloqueos, atención
  extra por fecha, estados del día (en sala, en consulta, atendido, ausente),
  buscador del próximo horario e historial de cada turno.
- `web.py`, `plantillas/`, `estatico/`: pantalla de recepción. Todo cambio pasa
  por el motor.
- `datos_demo.py`: carga un centro ficticio para probar la pantalla.
- `tests/`: pruebas con datos ficticios contra un PostgreSQL real.
- `capturas/`: capturas de la pantalla con datos ficticios.

## Correr las pruebas

Hace falta PostgreSQL 14 o superior con una base vacía de prueba. Las pruebas
borran y recrean todo en esa base: nunca apuntarlas a datos reales.

    pip install -r agenda/requirements.txt
    export AGENDA_DB_URL=postgresql://usuario:clave@localhost/agenda_test
    python -m pytest agenda/tests

## Ver la pantalla con datos ficticios

`datos_demo` borra la base antes de cargar, y sólo acepta bases cuyo nombre
termina en `_dev` o `_test`.

    export AGENDA_DB_URL=postgresql://usuario:clave@localhost/agenda_dev
    python -m agenda.datos_demo
    python -m uvicorn agenda.web:app --port 8000
