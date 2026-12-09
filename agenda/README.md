# Agenda de turnos

Agenda propia de un centro médico chico: es la fuente oficial de
disponibilidad. Tiene el motor de reservas, la pantalla de recepción e inicio
de sesión con tres roles (recepción, médico, administrador). Todavía no tiene
WhatsApp ni Google Calendar, ni está instalada en un servidor: por ahora sólo
se usa con datos ficticios. Es independiente del resto del repositorio.

- `esquema.sql`: tablas. La base rechaza dos turnos activos superpuestos para
  el mismo médico (restricción `turnos_sin_superposicion`); la única excepción
  es el sobreturno, con tope diario por médico.
  Un teléfono puede ser de varios pacientes (una familia); lo que no se repite
  es la misma persona con el mismo teléfono.
- `motor.py`: horarios disponibles, reserva temporal de 5 minutos, dar,
  confirmar, cancelar (con motivo) y reprogramar turnos, bloqueos, atención
  extra por fecha, estados del día (en sala, en consulta, atendido, ausente),
  buscador del próximo horario e historial de cada turno.
- `web.py`, `plantillas/`, `estatico/`: pantalla de recepción. Todo cambio pasa
  por el motor.
  Incluye la ficha del paciente (`/pacientes`): próximos turnos, turnos
  anteriores, ausencias y cancelaciones. El médico sólo ve a sus pacientes y
  los turnos que tuvieron con él, sin poder cambiar datos.
- `acceso.py`: usuarios, claves (sólo se guarda su huella scrypt) y sesiones.
  El primer administrador se crea con `python -m agenda.acceso crear-admin`.
- `configuracion.py`: lo que el administrador cambia desde `/config`: médicos
  (alta, datos, baja), horario semanal, tipos de consulta, sede, licencias y
  días extra. Nunca cancela turnos: los que quedan dentro de una licencia o
  fuera del horario se listan en «Turnos para revisar». No guarda el motivo
  de las licencias.
- `respaldo.py`: copias de seguridad, siempre cifradas con `age`. El servidor
  tiene sólo la clave pública (hace copias, no las puede abrir); la llave
  privada la guarda el dueño del centro fuera del servidor.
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
    AGENDA_SIN_HTTPS=1 python -m uvicorn agenda.web:app --port 8000

`datos_demo` crea tres usuarios de prueba y muestra su clave. La sesión sólo
viaja por conexión cifrada; `AGENDA_SIN_HTTPS=1` lo afloja para probar en la
propia computadora y nunca debe usarse en el centro.

## Copias de seguridad

Hacen falta `age` y las herramientas de PostgreSQL (`pg_dump`, `pg_restore`).

    age-keygen -o llave.txt        # una sola vez; guardar llave.txt FUERA del servidor
    export AGENDA_RESPALDO_CLAVE=age1...        # la clave pública que mostró age-keygen
    export AGENDA_RESPALDO_CARPETA=/ruta/respaldos
    python -m agenda.respaldo crear             # una vez por día, programado
    python -m agenda.respaldo probar ARCHIVO --llave llave.txt

`crear` guarda todas las copias de los últimos 14 días y una por mes durante un
año. `probar` restaura la copia en una base temporal, cuenta lo que trae y la
borra: conviene hacerlo una vez por mes. `restaurar` sólo vuelca en una base
vacía. Sin la llave privada las copias no se pueden abrir: hay que guardarla en
dos lugares seguros. Las copias tienen que salir del servidor (a otro
proveedor o a un disco del centro); eso se arma al elegir el alojamiento.
