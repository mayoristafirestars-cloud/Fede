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
    activo        boolean NOT NULL DEFAULT true
);

CREATE TABLE tipos_consulta (
    id                  serial PRIMARY KEY,
    nombre              text NOT NULL,
    duracion_min        integer NOT NULL CHECK (duracion_min BETWEEN 5 AND 240),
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
    telefono          text NOT NULL UNIQUE,
    nombre            text NOT NULL,
    apellido          text NOT NULL,
    fecha_nacimiento  date,
    creado            timestamptz NOT NULL DEFAULT now()
);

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
    creado              timestamptz NOT NULL DEFAULT now(),
    actualizado         timestamptz NOT NULL DEFAULT now(),
    CHECK (NOT isempty(periodo)),
    CHECK ((estado = 'temporal') = (vence_en IS NOT NULL)),
    -- Un médico no puede tener dos turnos activos que se superpongan.
    CONSTRAINT turnos_sin_superposicion
        EXCLUDE USING gist (medico_id WITH =, periodo WITH &&)
        WHERE (estado IN ('temporal', 'confirmado'))
);
CREATE INDEX turnos_paciente ON turnos (paciente_id, estado);
