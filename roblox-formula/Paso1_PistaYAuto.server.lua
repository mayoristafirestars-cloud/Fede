-- JUEGO DE FÓRMULA — PASO 1: pista + auto que se maneja
--
-- Dónde va: Roblox Studio > Explorer > ServerScriptService > insertar un "Script"
-- y pegar todo este texto adentro.
--
-- Qué hace:
--   1. Arma una pista ovalada con asfalto, pianos (curbs) rojos y blancos,
--      paredes de contención y una línea de largada a cuadros.
--   2. Arma un auto de fórmula (chasis, alerones, ruedas y asiento).
--   3. Cuando te subís al auto, lo manejás con W/A/S/D o las flechas.

---------------------------------------------------------------------
-- AJUSTES (podés cambiar estos números para probar)
---------------------------------------------------------------------
local VELOCIDAD_MAXIMA = 120 -- studs por segundo (aprox. 130 km/h en el juego)
local VELOCIDAD_REVERSA = 25
local ACELERACION = 35 -- cuánto gana de velocidad por segundo
local FRENADO = 80 -- cuánto pierde de velocidad por segundo al frenar
local ROZAMIENTO = 15 -- cuánto pierde por segundo si no aceleras
local GIRO = 1.6 -- qué tan rápido dobla

local LARGO_RECTA = 400 -- largo de cada recta
local RADIO_CURVA = 120 -- radio de las curvas
local ANCHO_PISTA = 40

---------------------------------------------------------------------
-- PISTA
---------------------------------------------------------------------
local RunService = game:GetService("RunService")

local carpetaPista = Instance.new("Folder")
carpetaPista.Name = "Pista"
carpetaPista.Parent = workspace

local ALTURA_PISTA = 1 -- la parte de arriba del asfalto queda en Y = 1

local function crearParte(nombre, tamano, cframe, color, material, padre)
	local p = Instance.new("Part")
	p.Name = nombre
	p.Anchored = true
	p.Size = tamano
	p.CFrame = cframe
	p.Color = color
	p.Material = material
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = padre
	return p
end

-- Arma una "tira" entre dos puntos (sirve para asfalto, pianos y paredes)
local function tira(nombre, a, b, ancho, alto, y, color, material)
	local medio = (a + b) / 2
	local largo = (b - a).Magnitude + 1 -- +1 para que no queden huecos
	local cf = CFrame.lookAt(Vector3.new(medio.X, y, medio.Z), Vector3.new(b.X, y, b.Z))
	return crearParte(nombre, Vector3.new(ancho, alto, largo), cf, color, material, carpetaPista)
end

-- Puntos del recorrido (forma de estadio: dos rectas y dos curvas)
local puntos = {} -- cada punto: { pos = Vector3, normal = Vector3 (hacia afuera), curva = bool }
local L = LARGO_RECTA / 2
local R = RADIO_CURVA

-- Recta 1 (la de largada), va hacia +X
for x = -L, L - 20, 20 do
	table.insert(puntos, { pos = Vector3.new(x, 0, -R), normal = Vector3.new(0, 0, -1), curva = false })
end
-- Curva derecha
for i = 0, 23 do
	local ang = math.rad(-90 + i * 7.5)
	local n = Vector3.new(math.cos(ang), 0, math.sin(ang))
	table.insert(puntos, { pos = Vector3.new(L, 0, 0) + n * R, normal = n, curva = true })
end
-- Recta 2, va hacia -X
for x = L, -L + 20, -20 do
	table.insert(puntos, { pos = Vector3.new(x, 0, R), normal = Vector3.new(0, 0, 1), curva = false })
end
-- Curva izquierda
for i = 0, 23 do
	local ang = math.rad(90 + i * 7.5)
	local n = Vector3.new(math.cos(ang), 0, math.sin(ang))
	table.insert(puntos, { pos = Vector3.new(-L, 0, 0) + n * R, normal = n, curva = true })
end

local ASFALTO = Color3.fromRGB(45, 45, 50)
local ROJO = Color3.fromRGB(200, 30, 30)
local BLANCO = Color3.fromRGB(240, 240, 240)
local PARED = Color3.fromRGB(70, 110, 200)
local mitad = ANCHO_PISTA / 2

for i = 1, #puntos do
	local p1 = puntos[i]
	local p2 = puntos[i % #puntos + 1]

	-- Asfalto
	tira("Asfalto", p1.pos, p2.pos, ANCHO_PISTA, 1, ALTURA_PISTA - 0.5, ASFALTO, Enum.Material.Asphalt)

	-- Pianos rojos y blancos (solo en las curvas)
	if p1.curva or p2.curva then
		local color = (i % 2 == 0) and ROJO or BLANCO
		for _, lado in ipairs({ 1, -1 }) do
			local a = p1.pos + p1.normal * (mitad - 1.5) * lado
			local b = p2.pos + p2.normal * (mitad - 1.5) * lado
			tira("Piano", a, b, 3, 0.2, ALTURA_PISTA + 0.1, color, Enum.Material.SmoothPlastic)
		end
	end

	-- Paredes de contención (afuera y adentro)
	for _, lado in ipairs({ 1, -1 }) do
		local a = p1.pos + p1.normal * (mitad + 1) * lado
		local b = p2.pos + p2.normal * (mitad + 1) * lado
		tira("Pared", a, b, 2, 4, ALTURA_PISTA + 2, PARED, Enum.Material.Concrete)
	end
end

-- Línea de largada a cuadros (en la recta 1, en X = 0)
do
	local cuadro = 2
	local filas = 2
	local columnas = ANCHO_PISTA / cuadro
	for f = 0, filas - 1 do
		for c = 0, columnas - 1 do
			local negro = (f + c) % 2 == 0
			local pos = Vector3.new(f * cuadro, ALTURA_PISTA + 0.06, -R - mitad + cuadro / 2 + c * cuadro)
			crearParte(
				"LineaLargada",
				Vector3.new(cuadro, 0.1, cuadro),
				CFrame.new(pos),
				negro and Color3.new(0, 0, 0) or BLANCO,
				Enum.Material.SmoothPlastic,
				carpetaPista
			)
		end
	end
end

-- Lugar donde aparecen los jugadores (al costado del auto)
for _, obj in ipairs(workspace:GetDescendants()) do
	if obj:IsA("SpawnLocation") then
		obj.Enabled = false -- apagamos el spawn que viene por defecto
	end
end
local spawn = Instance.new("SpawnLocation")
spawn.Name = "SpawnPilotos"
spawn.Anchored = true
spawn.Size = Vector3.new(6, 0.4, 6)
spawn.CFrame = CFrame.new(-40, ALTURA_PISTA + 0.2, -R + 12)
spawn.Color = Color3.fromRGB(255, 200, 0)
spawn.Material = Enum.Material.SmoothPlastic
spawn.Neutral = true
spawn.Parent = carpetaPista

---------------------------------------------------------------------
-- AUTO
---------------------------------------------------------------------
local auto = Instance.new("Model")
auto.Name = "AutoFormula"

local RADIO_RUEDA = 1.3
local alturaCentro = ALTURA_PISTA + RADIO_RUEDA + 0.1
local inicio = CFrame.lookAt(
	Vector3.new(-40, alturaCentro, -R),
	Vector3.new(0, alturaCentro, -R) -- mira hacia +X (hacia la largada)
)

-- Las ruedas apoyan en el piso pero no frenan: el script maneja la velocidad
local sinFriccion = PhysicalProperties.new(0.7, 0, 0, 100, 1)

local chasis = Instance.new("Part")
chasis.Name = "Chasis"
chasis.Size = Vector3.new(3.5, 1, 14)
chasis.CFrame = inicio
chasis.Color = ROJO
chasis.Material = Enum.Material.SmoothPlastic
chasis.CustomPhysicalProperties = sinFriccion
chasis.Parent = auto
auto.PrimaryPart = chasis

-- Pega una pieza al chasis. "offset" es la posición relativa al chasis
-- (X = costado, Y = arriba, Z = atrás; el frente del auto es -Z)
local function pieza(nombre, tamano, offset, color, forma, choca)
	local p = Instance.new("Part")
	p.Name = nombre
	p.Size = tamano
	p.CFrame = inicio * offset
	p.Color = color
	p.Material = Enum.Material.SmoothPlastic
	p.Shape = forma or Enum.PartType.Block
	p.CanCollide = choca or false
	p.Massless = not choca
	p.CustomPhysicalProperties = sinFriccion
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = auto

	local w = Instance.new("WeldConstraint")
	w.Part0 = chasis
	w.Part1 = p
	w.Parent = p
	return p
end

local NEGRO = Color3.fromRGB(20, 20, 20)
local tamanoRueda = Vector3.new(1.4, RADIO_RUEDA * 2, RADIO_RUEDA * 2) -- el cilindro va acostado en X

-- Ruedas (las únicas que tocan el piso)
for _, x in ipairs({ -2.65, 2.65 }) do
	pieza("RuedaDelantera", tamanoRueda, CFrame.new(x, 0, -5), NEGRO, Enum.PartType.Cylinder, true)
	pieza("RuedaTrasera", tamanoRueda, CFrame.new(x, 0, 5), NEGRO, Enum.PartType.Cylinder, true)
end

-- Carrocería
pieza("Nariz", Vector3.new(1.5, 0.6, 4), CFrame.new(0, -0.2, -8), ROJO)
pieza("AleronDelantero", Vector3.new(7, 0.3, 1.5), CFrame.new(0, -0.5, -9.5), BLANCO)
pieza("PontonIzq", Vector3.new(1.2, 0.9, 5), CFrame.new(-2.3, 0, 0), ROJO)
pieza("PontonDer", Vector3.new(1.2, 0.9, 5), CFrame.new(2.3, 0, 0), ROJO)
pieza("SoporteAleron", Vector3.new(0.3, 1.8, 0.6), CFrame.new(0, 1.2, 7), NEGRO)
pieza("AleronTrasero", Vector3.new(6, 0.3, 1.8), CFrame.new(0, 2.1, 7.3), BLANCO)
pieza("Casco", Vector3.new(1.6, 0.8, 1.6), CFrame.new(0, 0.9, 2.6), NEGRO)

-- Asiento de manejo
local asiento = Instance.new("VehicleSeat")
asiento.Name = "Asiento"
asiento.Size = Vector3.new(2, 0.4, 2)
asiento.CFrame = inicio * CFrame.new(0, 0.7, 0.8)
asiento.Color = NEGRO
asiento.Transparency = 0.5
asiento.HeadsUpDisplay = false
asiento.MaxSpeed = 0
asiento.Torque = 0
asiento.Massless = true
asiento.Parent = auto
do
	local w = Instance.new("WeldConstraint")
	w.Part0 = chasis
	w.Part1 = asiento
	w.Parent = asiento
end

-- Motores invisibles: uno empuja el auto, el otro lo hace girar y lo mantiene derecho
local apoyo = Instance.new("Attachment")
apoyo.Name = "Centro"
apoyo.Parent = chasis

local empuje = Instance.new("LinearVelocity")
empuje.Name = "Empuje"
empuje.Attachment0 = apoyo
empuje.RelativeTo = Enum.ActuatorRelativeTo.World
empuje.VelocityConstraintMode = Enum.VelocityConstraintMode.Plane
empuje.PrimaryTangentAxis = Vector3.new(1, 0, 0)
empuje.SecondaryTangentAxis = Vector3.new(0, 0, 1)
empuje.PlaneVelocity = Vector2.zero
empuje.Parent = chasis

local giro = Instance.new("AngularVelocity")
giro.Name = "Giro"
giro.Attachment0 = apoyo
giro.RelativeTo = Enum.ActuatorRelativeTo.World
giro.AngularVelocity = Vector3.zero
giro.ReactionTorqueEnabled = false
giro.Parent = chasis

auto.Parent = workspace

---------------------------------------------------------------------
-- MANEJO
---------------------------------------------------------------------
local velocidad = 0

RunService.Heartbeat:Connect(function(dt)
	local masa = chasis.AssemblyMass
	empuje.MaxForce = masa * 150
	giro.MaxTorque = masa * 1500

	local acelerador = 0
	local volante = 0
	if asiento.Occupant then
		acelerador = asiento.ThrottleFloat -- W = 1, S = -1
		volante = asiento.SteerFloat -- D = 1, A = -1
	end

	-- Acelerar, frenar y marcha atrás
	if acelerador > 0 then
		velocidad += ACELERACION * acelerador * dt
	elseif acelerador < 0 then
		if velocidad > 0 then
			velocidad -= FRENADO * dt
		else
			velocidad -= ACELERACION * 0.5 * dt
		end
	else
		-- sin acelerar, el auto va perdiendo velocidad solo
		if velocidad > 0 then
			velocidad = math.max(0, velocidad - ROZAMIENTO * dt)
		else
			velocidad = math.min(0, velocidad + ROZAMIENTO * dt)
		end
	end
	velocidad = math.clamp(velocidad, -VELOCIDAD_REVERSA, VELOCIDAD_MAXIMA)

	-- Hacia dónde mira el auto (sin contar si está inclinado)
	local frente = chasis.CFrame.LookVector
	frente = Vector3.new(frente.X, 0, frente.Z)
	if frente.Magnitude < 0.01 then
		return
	end
	frente = frente.Unit

	-- Si chocó contra una pared, pierde la velocidad de verdad
	local real = chasis.AssemblyLinearVelocity:Dot(frente)
	if math.abs(real) < math.abs(velocidad) - 15 then
		velocidad = real
	end

	empuje.PlaneVelocity = Vector2.new(frente.X * velocidad, frente.Z * velocidad)

	-- Dobla más cuanto más rápido va (parado no dobla)
	local factor = math.clamp(math.abs(velocidad) / 20, 0, 1)
	local sentido = velocidad >= 0 and 1 or -1
	giro.AngularVelocity = Vector3.new(0, -volante * GIRO * factor * sentido, 0)
end)

print("Paso 1 listo: pista y auto creados. ¡Subite al auto y manejá con W/A/S/D!")
