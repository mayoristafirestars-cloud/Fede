# Agenda oficial de turnos

Primer paso del sistema de turnos por WhatsApp: la agenda propia, que es la
fuente oficial de disponibilidad. Todavía no tiene WhatsApp, Google Calendar
ni pantallas. Es independiente del resto del repositorio.

- `esquema.sql`: tablas. La base rechaza dos turnos activos superpuestos para
  el mismo médico (restricción `turnos_sin_superposicion`).
- `motor.py`: horarios disponibles, reserva temporal de 5 minutos, confirmar,
  cancelar, reprogramar y bloqueos.
- `tests/`: pruebas con datos ficticios contra un PostgreSQL real.

## Correr las pruebas

Hace falta PostgreSQL 14 o superior con una base vacía de prueba. Las pruebas
borran y recrean todo en esa base: nunca apuntarlas a datos reales.

    pip install -r agenda/requirements.txt
    export AGENDA_DB_URL=postgresql://usuario:clave@localhost/agenda_test
    python -m pytest agenda/tests
