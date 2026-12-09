-- Agenda oficial de turnos. Requiere PostgreSQL 14 o superior.
-- La regla central está en la tabla turnos: la base rechaza dos turnos
-- activos superpuestos para el mismo médico, sin depender del código.

CREATE EXTENSION IF NOT EXISTS btree_gist;

CREATE TABLE sedes (
    id          serial PRIMARY KEY,
    nombre      text NOT NULL,
    direccion   text NOT NULL
);

CREATE TABLE medicos (
    id            serial PRIMARY KEY,
    nombre        text NOT NULL,
    especialidad  text NOT NULL,
    activo        boolean NOT NULL DEFAULT true,
    -- Tope de sobreturnos por día. 0 = no acepta sobreturnos.
    sobreturnos_por_dia  integer NOT NULL DEFAULT 2 CHECK (sobreturnos_por_dia BETWEEN 0 AND 10)
);

CREATE TABLE tipos_consulta (
    id                  serial PRIMARY KEY,
    nombre              text NOT NULL,
    duracion_min        integer NOT NULL CHECK (duracion_min BETWEEN 5 AND 240),
    -- Minutos libres que quedan después de cada turno de este tipo.
    reposicion_min      integer NOT NULL DEFAULT 0 CHECK (reposicion_min BETWEEN 0 AND 60),
    modalidad           text NOT NULL CHECK (modalidad IN ('presencial', 'virtual')),
    reservable_por_bot  boolean NOT NULL DEFAULT true
);

-- Horario habitual de atención. dia_semana: 1 = lunes ... 7 = domingo.
CREATE TABLE horarios (
    id             serial PRIMARY KEY,
    medico_id      integer NOT NULL REFERENCES medicos,
    sede_id        integer NOT NULL REFERENCES sedes,
    dia_semana     integer NOT NULL CHECK (dia_semana BETWEEN 1 AND 7),
    hora_desde     time NOT NULL,
    hora_hasta     time NOT NULL,
    vigente_desde  date NOT NULL DEFAULT CURRENT_DATE,
    vigente_hasta  date,
    CHECK (hora_desde < hora_hasta)
);

-- Atención extra en una fecha puntual, fuera del horario habitual.
-- (Para un día en que NO atiende se usa un bloqueo.)
CREATE TABLE excepciones_horario (
    id          serial PRIMARY KEY,
    medico_id   integer NOT NULL REFERENCES medicos,
    sede_id     integer NOT NULL REFERENCES sedes,
    fecha       date NOT NULL,
    hora_desde  time NOT NULL,
    hora_hasta  time NOT NULL,
    CHECK (hora_desde < hora_hasta)
);
CREATE INDEX excepciones_medico_fecha ON excepciones_horario (medico_id, fecha);

-- Licencias, feriados y eventos personales importados del calendario.
-- No guarda el motivo: sólo que el médico no atiende en ese período.
CREATE TABLE bloqueos (
    id          serial PRIMARY KEY,
    medico_id   integer NOT NULL REFERENCES medicos,
    periodo     tstzrange NOT NULL,
    origen      text NOT NULL CHECK (origen IN ('panel', 'google')),
    creado      timestamptz NOT NULL DEFAULT now(),
    CHECK (NOT isempty(periodo))
);
CREATE INDEX bloqueos_medico_periodo ON bloqueos USING gist (medico_id, periodo);

CREATE TABLE pacientes (
    id                serial PRIMARY KEY,
    -- Un teléfono puede ser de varias personas (una familia). No es único.
    telefono          text NOT NULL,
    nombre            text NOT NULL,
    apellido          text NOT NULL,
    fecha_nacimiento  date,
    creado            timestamptz NOT NULL DEFAULT now()
);
-- Lo que no se repite es la misma persona con el mismo teléfono.
CREATE UNIQUE INDEX pacientes_persona_y_telefono
    ON pacientes (telefono, lower(nombre), lower(apellido));
-- Para encontrar a todos los que comparten un número, se escriba como se escriba
-- (+54 9 351 555 0100 y 351 555 0100 son el mismo): se comparan los últimos 10 dígitos.
CREATE INDEX pacientes_telefono_corto
    ON pacientes (right(regexp_replace(telefono, '\D', '', 'g'), 10));

CREATE TABLE turnos (
    id                  serial PRIMARY KEY,
    medico_id           integer NOT NULL REFERENCES medicos,
    sede_id             integer NOT NULL REFERENCES sedes,
    tipo_consulta_id    integer NOT NULL REFERENCES tipos_consulta,
    paciente_id         integer NOT NULL REFERENCES pacientes,
    periodo             tstzrange NOT NULL,
    estado              text NOT NULL
                        CHECK (estado IN ('temporal', 'confirmado', 'cancelado', 'vencido')),
    vence_en            timestamptz,
    clave_idempotencia  text UNIQUE,
    origen              text NOT NULL CHECK (origen IN ('whatsapp', 'panel')),
    -- Lo que pasa el día del turno. Sólo avanza en turnos confirmados.
    asistencia          text NOT NULL DEFAULT 'pendiente'
                        CHECK (asistencia IN ('pendiente', 'en_sala', 'en_consulta', 'atendido',
                                              'ausente_con_aviso', 'ausente_sin_aviso')),
    llego_en            timestamptz,
    inicio_consulta_en  timestamptz,
    fin_consulta_en     timestamptz,
    -- Cuándo el paciente respondió que viene. Distinto de "recordatorio enviado".
    paciente_confirmo_en  timestamptz,
    -- Turno agregado a propósito encima de otro. No entra en la regla de superposición.
    sobreturno          boolean NOT NULL DEFAULT false,
    -- Motivo de cancelación: lista cerrada, sin texto libre.
    motivo_cancelacion  text CHECK (motivo_cancelacion IN
                              ('paciente', 'medico', 'centro', 'error_de_carga', 'reprogramado')),
    creado              timestamptz NOT NULL DEFAULT now(),
    actualizado         timestamptz NOT NULL DEFAULT now(),
    CHECK (NOT isempty(periodo)),
    CHECK ((estado = 'temporal') = (vence_en IS NOT NULL)),
    CHECK (asistencia = 'pendiente' OR estado = 'confirmado'),
    CHECK (NOT sobreturno OR origen = 'panel'),
    -- Un médico no puede tener dos turnos activos que se superpongan.
    -- La única excepción es el sobreturno, que recepción carga a sabiendas.
    CONSTRAINT turnos_sin_superposicion
        EXCLUDE USING gist (medico_id WITH =, periodo WITH &&)
        WHERE (estado IN ('temporal', 'confirmado') AND NOT sobreturno)
);
CREATE INDEX turnos_paciente ON turnos (paciente_id, estado);
CREATE INDEX turnos_medico_periodo ON turnos USING gist (medico_id, periodo);

-- Personas que entran al sistema. La clave nunca se guarda: sólo su huella.
CREATE TABLE usuarios (
    id                  serial PRIMARY KEY,
    usuario             text NOT NULL UNIQUE CHECK (usuario = lower(usuario)),
    nombre              text NOT NULL,
    clave_hash          text NOT NULL,
    rol                 text NOT NULL CHECK (rol IN ('recepcion', 'medico', 'administrador')),
    -- Un usuario médico sólo ve la agenda de este médico.
    medico_id           integer REFERENCES medicos,
    activo              boolean NOT NULL DEFAULT true,
    debe_cambiar_clave  boolean NOT NULL DEFAULT true,
    intentos_fallidos   integer NOT NULL DEFAULT 0,
    bloqueado_hasta     timestamptz,
    ultimo_ingreso      timestamptz,
    creado              timestamptz NOT NULL DEFAULT now(),
    CHECK ((rol = 'medico') = (medico_id IS NOT NULL))
);

-- Sesiones abiertas. Se guarda la huella del código de la sesión, no el código.
CREATE TABLE sesiones (
    token_hash  text PRIMARY KEY,
    usuario_id  integer NOT NULL REFERENCES usuarios ON DELETE CASCADE,
    csrf        text NOT NULL,
    creada      timestamptz NOT NULL DEFAULT now(),
    ultimo_uso  timestamptz NOT NULL DEFAULT now(),
    vence       timestamptz NOT NULL
);

-- Registro de intentos de ingreso, buenos y malos.
CREATE TABLE accesos (
    id       bigserial PRIMARY KEY,
    usuario  text NOT NULL,
    exito    boolean NOT NULL,
    cuando   timestamptz NOT NULL DEFAULT now()
);

-- Historial de cada turno: quién hizo qué y cuándo. Sólo se agrega, nunca se edita.
CREATE TABLE turnos_historial (
    id        bigserial PRIMARY KEY,
    turno_id  integer NOT NULL REFERENCES turnos,
    cuando    timestamptz NOT NULL DEFAULT now(),
    actor     text NOT NULL CHECK (actor IN ('recepcion', 'medico', 'paciente', 'bot', 'sistema')),
    accion    text NOT NULL,
    detalle   text,
    -- Qué persona lo hizo. La pantalla lo informa en cada conexión.
    usuario_id  integer REFERENCES usuarios
                DEFAULT nullif(current_setting('agenda.usuario_id', true), '')::integer
);
CREATE INDEX turnos_historial_turno ON turnos_historial (turno_id, cuando);
