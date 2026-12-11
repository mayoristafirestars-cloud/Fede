-- JUEGO DE FÓRMULA — PASO 2: pista + auto de fórmula detallado
--
-- Dónde va: Roblox Studio > Explorer > ServerScriptService > insertar un "Script"
-- y pegar todo este texto adentro.
--
-- Qué hace:
--   1. Arma una pista ovalada con asfalto, pianos (curbs) rojos y blancos,
--      paredes de contención y una línea de largada a cuadros.
--   2. Arma un auto de fórmula detallado (alerones, halo, pontones,
--      suspensión, ruedas que giran y doblan, piloto con casco).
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
-- AUTO DE FÓRMULA (detallado)
---------------------------------------------------------------------
-- Colores del equipo (podés cambiarlos)
local COLOR_PRINCIPAL = Color3.fromRGB(205, 20, 35) -- rojo
local COLOR_SECUNDARIO = Color3.fromRGB(245, 245, 245) -- blanco
local COLOR_CARBONO = Color3.fromRGB(28, 28, 32) -- negro carbono
local COLOR_CASCO = Color3.fromRGB(255, 205, 0) -- amarillo
local COLOR_COMPUESTO = Color3.fromRGB(230, 30, 30) -- banda de la goma (rojo = blandas)
local NUMERO = "7"
local EQUIPO = "VELOZ"

local GOMA = Color3.fromRGB(22, 22, 22)
local LLANTA = Color3.fromRGB(60, 62, 68)

local auto = Instance.new("Model")
auto.Name = "AutoFormula"

-- El auto se diseña con el piso en Y = 0, el frente hacia -Z y la derecha hacia +X.
-- "base" es dónde queda ese piso en el mundo.
local base = CFrame.lookAt(
	Vector3.new(-40, ALTURA_PISTA, -R),
	Vector3.new(0, ALTURA_PISTA, -R) -- mira hacia +X (hacia la largada)
)

-- Las piezas que tocan algo no tienen fricción: el script maneja la velocidad
local sinFriccion = PhysicalProperties.new(0.7, 0, 0, 100, 1)

-- Núcleo invisible: es la pieza "madre" a la que va pegado todo
local chasis = Instance.new("Part")
chasis.Name = "Chasis"
chasis.Size = Vector3.new(2, 0.6, 10)
chasis.CFrame = base * CFrame.new(0, 0.9, 0)
chasis.Transparency = 1
chasis.CanCollide = false
chasis.CustomPhysicalProperties = sinFriccion
chasis.Parent = auto
auto.PrimaryPart = chasis

local function pegar(parte)
	local w = Instance.new("WeldConstraint")
	w.Part0 = chasis
	w.Part1 = parte
	w.Parent = parte
end

-- Crea una pieza. "cf" es la posición en el diseño del auto.
local function pieza(nombre, tipo, tamano, cf, color, material)
	local p = Instance.new(tipo or "Part")
	p.Name = nombre
	p.Size = tamano
	p.CFrame = base * cf
	p.Color = color
	p.Material = material or Enum.Material.SmoothPlastic
	p.CanCollide = false
	p.CanTouch = false
	p.CanQuery = false
	p.Massless = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = auto
	return p
end

local function caja(nombre, tamano, cf, color, material)
	local p = pieza(nombre, "Part", tamano, cf, color, material)
	pegar(p)
	return p
end

-- Cuña: alta atrás (+Z) y baja adelante (-Z). Con "alReves" queda alta adelante.
local function cuna(nombre, tamano, cf, color, alReves)
	if alReves then
		cf = cf * CFrame.Angles(0, math.pi, 0)
	end
	local p = pieza(nombre, "WedgePart", tamano, cf, color)
	pegar(p)
	return p
end

-- Barra fina entre dos puntos (suspensión, halo, soportes)
local function barra(nombre, a, b, grosor, color)
	local largo = (b - a).Magnitude
	local cf = CFrame.lookAt((a + b) / 2, b)
	local p = pieza(nombre, "Part", Vector3.new(grosor, grosor, largo), cf, color)
	pegar(p)
	return p
end

-- Texto pintado sobre una cara de una pieza
local function pintar(parte, cara, texto, colorTexto)
	local g = Instance.new("SurfaceGui")
	g.Face = cara
	g.CanvasSize = Vector2.new(200, 100)
	g.LightInfluence = 1
	g.Parent = parte
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(1, 1)
	t.BackgroundTransparency = 1
	t.Text = texto
	t.TextScaled = true
	t.Font = Enum.Font.GothamBlack
	t.TextColor3 = colorTexto
	t.Parent = g
end

local brillo = 0.08

-- ALERÓN DELANTERO (tres planos + placas laterales)
caja("AleronDel1", Vector3.new(6.4, 0.12, 1.3), CFrame.new(0, 0.32, -8.4), COLOR_CARBONO)
caja("AleronDel2", Vector3.new(6.1, 0.1, 0.7), CFrame.new(0, 0.52, -7.85) * CFrame.Angles(math.rad(-18), 0, 0), COLOR_PRINCIPAL)
caja("AleronDel3", Vector3.new(5.8, 0.08, 0.5), CFrame.new(0, 0.74, -7.45) * CFrame.Angles(math.rad(-32), 0, 0), COLOR_SECUNDARIO)
for _, lado in ipairs({ -1, 1 }) do
	local placa = caja("PlacaDel", Vector3.new(0.1, 0.8, 1.7), CFrame.new(3.2 * lado, 0.6, -8.1), COLOR_PRINCIPAL)
	pintar(placa, lado == 1 and Enum.NormalId.Right or Enum.NormalId.Left, EQUIPO, COLOR_SECUNDARIO)
	barra("SoporteNariz", Vector3.new(0.3 * lado, 0.4, -8.3), Vector3.new(0.3 * lado, 0.75, -7.9), 0.1, COLOR_CARBONO)
end

-- NARIZ (baja hacia adelante)
local nariz = caja("Nariz", Vector3.new(0.95, 0.38, 5.4), CFrame.new(0, 0.95, -6.2) * CFrame.Angles(math.rad(6), 0, 0), COLOR_PRINCIPAL)
nariz.Reflectance = brillo
pintar(nariz, Enum.NormalId.Top, NUMERO, COLOR_SECUNDARIO)
caja("PuntaNariz", Vector3.new(0.8, 0.3, 0.4), CFrame.new(0, 0.66, -8.9), COLOR_SECUNDARIO)

-- MONOCASCO Y CABINA
local mono = caja("Monocasco", Vector3.new(1.9, 0.85, 4.6), CFrame.new(0, 1.2, -2.0), COLOR_PRINCIPAL)
mono.Reflectance = brillo
cuna("FrenteMonocasco", Vector3.new(1.9, 0.5, 1.2), CFrame.new(0, 1.37, -4.85), COLOR_PRINCIPAL)
caja("Cabina", Vector3.new(1.25, 0.12, 2.0), CFrame.new(0, 1.6, -0.75), COLOR_CARBONO)
caja("Volante", Vector3.new(0.6, 0.3, 0.08), CFrame.new(0, 1.55, -1.75), COLOR_CARBONO)

-- PILOTO (casco con visera)
local casco = pieza("Casco", "Part", Vector3.new(1.0, 1.0, 1.0), CFrame.new(0, 1.95, -0.35), COLOR_CASCO)
casco.Shape = Enum.PartType.Ball
casco.Reflectance = 0.15
pegar(casco)
caja("Visera", Vector3.new(0.78, 0.22, 0.1), CFrame.new(0, 2.02, -0.83), Color3.fromRGB(15, 15, 25)).Reflectance = 0.5
caja("FranjaCasco", Vector3.new(0.12, 0.12, 1.0), CFrame.new(0, 2.43, -0.35), COLOR_PRINCIPAL)

-- HALO (el arco de protección sobre la cabeza)
do
	local alto = 2.45
	local puntosHalo = {}
	for grados = -110, 110, 20 do
		local a = math.rad(grados)
		table.insert(puntosHalo, Vector3.new(0.8 * math.sin(a), alto, -0.35 - 0.85 * math.cos(a)))
	end
	for i = 1, #puntosHalo - 1 do
		barra("Halo", puntosHalo[i], puntosHalo[i + 1], 0.14, COLOR_CARBONO)
	end
	barra("HaloPilar", Vector3.new(0, 1.62, -2.1), puntosHalo[6]:Lerp(puntosHalo[7], 0.5), 0.16, COLOR_CARBONO)
	barra("HaloPataIzq", puntosHalo[1], Vector3.new(-0.78, 1.62, 0.55), 0.14, COLOR_CARBONO)
	barra("HaloPataDer", puntosHalo[#puntosHalo], Vector3.new(0.78, 1.62, 0.55), 0.14, COLOR_CARBONO)
end

-- ESPEJOS
for _, lado in ipairs({ -1, 1 }) do
	barra("BrazoEspejo", Vector3.new(0.9 * lado, 1.55, -1.5), Vector3.new(1.25 * lado, 1.75, -1.6), 0.07, COLOR_CARBONO)
	caja("Espejo", Vector3.new(0.5, 0.22, 0.14), CFrame.new(1.35 * lado, 1.78, -1.62), COLOR_PRINCIPAL)
	caja("Vidrio", Vector3.new(0.42, 0.16, 0.02), CFrame.new(1.35 * lado, 1.78, -1.54), Color3.fromRGB(180, 200, 220)).Reflectance = 0.6
end

-- PONTONES (laterales) con tomas de aire
for _, lado in ipairs({ -1, 1 }) do
	local ponton = caja("Ponton", Vector3.new(1.25, 0.8, 4.0), CFrame.new(1.55 * lado, 1.05, 0.5), COLOR_PRINCIPAL)
	ponton.Reflectance = brillo
	pintar(ponton, lado == 1 and Enum.NormalId.Right or Enum.NormalId.Left, EQUIPO, COLOR_SECUNDARIO)
	caja("TomaAire", Vector3.new(1.0, 0.55, 0.06), CFrame.new(1.55 * lado, 1.12, -1.52), Color3.fromRGB(10, 10, 10))
	caja("LabioToma", Vector3.new(1.25, 0.1, 0.3), CFrame.new(1.55 * lado, 1.48, -1.4), COLOR_SECUNDARIO)
	cuna("ColaPonton", Vector3.new(1.25, 0.8, 2.2), CFrame.new(1.55 * lado, 1.05, 3.6), COLOR_PRINCIPAL, true)
	caja("Deflector", Vector3.new(0.08, 0.55, 1.5), CFrame.new(1.95 * lado, 0.65, -2.9), COLOR_CARBONO)
end

-- PISO (fondo plano) y difusor
caja("Piso", Vector3.new(4.3, 0.1, 7.2), CFrame.new(0, 0.32, -0.3), COLOR_CARBONO)
caja("Tabla", Vector3.new(0.8, 0.06, 7.0), CFrame.new(0, 0.24, -0.3), Color3.fromRGB(150, 110, 60))
cuna("Difusor", Vector3.new(3.4, 0.55, 1.5), CFrame.new(0, 0.6, 5.5), COLOR_CARBONO)

-- CUBIERTA DEL MOTOR, TOMA DE AIRE Y ALETA
local motor = caja("CubiertaMotor", Vector3.new(1.6, 0.9, 3.0), CFrame.new(0, 1.45, 1.7), COLOR_PRINCIPAL)
motor.Reflectance = brillo
cuna("ColaMotor", Vector3.new(1.6, 0.9, 2.6), CFrame.new(0, 1.45, 4.5), COLOR_PRINCIPAL, true)
local airbox = caja("TomaMotor", Vector3.new(0.95, 0.85, 1.3), CFrame.new(0, 2.3, 1.05), COLOR_PRINCIPAL)
airbox.Reflectance = brillo
caja("BocaTomaMotor", Vector3.new(0.6, 0.5, 0.05), CFrame.new(0, 2.35, 0.38), Color3.fromRGB(10, 10, 10))
cuna("ColaToma", Vector3.new(0.95, 0.85, 2.0), CFrame.new(0, 2.3, 2.7), COLOR_PRINCIPAL, true)
local aleta = caja("Aleta", Vector3.new(0.08, 0.6, 2.4), CFrame.new(0, 2.2, 4.0), COLOR_PRINCIPAL)
pintar(aleta, Enum.NormalId.Right, NUMERO, COLOR_SECUNDARIO)
pintar(aleta, Enum.NormalId.Left, NUMERO, COLOR_SECUNDARIO)

-- ALERÓN TRASERO (con DRS), soporte, luz de lluvia y escape
for _, lado in ipairs({ -1, 1 }) do
	local placa = caja("PlacaTrasera", Vector3.new(0.1, 1.6, 1.7), CFrame.new(1.95 * lado, 2.15, 6.0), COLOR_PRINCIPAL)
	pintar(placa, lado == 1 and Enum.NormalId.Right or Enum.NormalId.Left, NUMERO, COLOR_SECUNDARIO)
end
local alerTras = caja("AleronTrasero", Vector3.new(3.8, 0.14, 1.0), CFrame.new(0, 2.45, 6.15) * CFrame.Angles(math.rad(8), 0, 0), COLOR_SECUNDARIO)
pintar(alerTras, Enum.NormalId.Top, EQUIPO, COLOR_PRINCIPAL)
caja("FlapDRS", Vector3.new(3.8, 0.1, 0.6), CFrame.new(0, 2.8, 5.75) * CFrame.Angles(math.rad(25), 0, 0), COLOR_CARBONO)
caja("AleronViga", Vector3.new(3.8, 0.1, 0.6), CFrame.new(0, 1.25, 6.0), COLOR_CARBONO)
caja("SoporteAleron", Vector3.new(0.14, 1.2, 0.5), CFrame.new(0, 1.85, 5.7), COLOR_CARBONO)
caja("EstructuraTrasera", Vector3.new(0.6, 0.4, 1.2), CFrame.new(0, 1.0, 5.7), COLOR_CARBONO)
local luz = caja("LuzLluvia", Vector3.new(0.5, 0.22, 0.06), CFrame.new(0, 1.0, 6.33), Color3.fromRGB(255, 30, 30), Enum.Material.Neon)
luz.Transparency = 0.2
local escape = pieza("Escape", "Part", Vector3.new(0.6, 0.28, 0.28), CFrame.new(0, 1.45, 6.0) * CFrame.Angles(0, math.rad(90), 0), Color3.fromRGB(90, 90, 95), Enum.Material.Metal)
escape.Shape = Enum.PartType.Cylinder
pegar(escape)

-- SUSPENSIÓN (brazos que van del auto a las ruedas)
local EJE_DEL, EJE_TRAS = -5.2, 4.4
for _, lado in ipairs({ -1, 1 }) do
	barra("SuspDelSup", Vector3.new(0.85 * lado, 1.35, EJE_DEL + 0.4), Vector3.new(2.0 * lado, 1.4, EJE_DEL), 0.09, COLOR_CARBONO)
	barra("SuspDelSup2", Vector3.new(0.85 * lado, 1.35, EJE_DEL - 0.5), Vector3.new(2.0 * lado, 1.4, EJE_DEL), 0.09, COLOR_CARBONO)
	barra("SuspDelInf", Vector3.new(0.85 * lado, 0.9, EJE_DEL + 0.5), Vector3.new(2.0 * lado, 0.9, EJE_DEL), 0.09, COLOR_CARBONO)
	barra("SuspDelInf2", Vector3.new(0.85 * lado, 0.9, EJE_DEL - 0.5), Vector3.new(2.0 * lado, 0.9, EJE_DEL), 0.09, COLOR_CARBONO)
	barra("SuspTrasSup", Vector3.new(0.8 * lado, 1.4, EJE_TRAS - 0.5), Vector3.new(1.75 * lado, 1.45, EJE_TRAS), 0.09, COLOR_CARBONO)
	barra("SuspTrasInf", Vector3.new(0.8 * lado, 0.85, EJE_TRAS - 0.5), Vector3.new(1.75 * lado, 0.9, EJE_TRAS), 0.09, COLOR_CARBONO)
end

-- RUEDAS: cubierta, banda de color, llanta con rayos y tuerca.
-- Las ruedas que se ven giran y las de adelante doblan; abajo hay otras
-- invisibles que son las que apoyan en el piso.
local RADIO_RUEDA = 1.15
local ruedas = {}
local function rueda(x, z, ancho, delantera)
	local lado = x > 0 and 1 or -1
	local centro = CFrame.new(x, RADIO_RUEDA, z)

	local apoyoPiso = pieza("ApoyoRueda", "Part", Vector3.new(ancho, RADIO_RUEDA * 2, RADIO_RUEDA * 2), centro, GOMA)
	apoyoPiso.Shape = Enum.PartType.Cylinder
	apoyoPiso.Transparency = 1
	apoyoPiso.CanCollide = true
	apoyoPiso.CustomPhysicalProperties = sinFriccion
	pegar(apoyoPiso)

	local cubierta = pieza("Cubierta", "Part", Vector3.new(ancho, RADIO_RUEDA * 2, RADIO_RUEDA * 2), centro, GOMA)
	cubierta.Shape = Enum.PartType.Cylinder
	local function disco(nombre, grosor, diametro, salida, color, material)
		local d = pieza(nombre, "Part", Vector3.new(grosor, diametro, diametro), centro * CFrame.new((ancho / 2 + salida) * lado, 0, 0), color, material)
		d.Shape = Enum.PartType.Cylinder
		local w = Instance.new("WeldConstraint")
		w.Part0 = cubierta
		w.Part1 = d
		w.Parent = d
		return d
	end
	disco("BandaCompuesto", 0.04, 1.85, 0.0, COLOR_COMPUESTO)
	disco("LlantaRueda", 0.05, 1.5, 0.02, LLANTA, Enum.Material.Metal)
	disco("Tuerca", 0.12, 0.35, 0.05, Color3.fromRGB(220, 180, 0), Enum.Material.Metal)
	for i = 0, 4 do
		local rayo = pieza("Rayo", "Part", Vector3.new(0.06, 1.35, 0.14), centro * CFrame.new((ancho / 2 + 0.04) * lado, 0, 0) * CFrame.Angles(math.rad(i * 36), 0, 0), Color3.fromRGB(150, 150, 160), Enum.Material.Metal)
		local w = Instance.new("WeldConstraint")
		w.Part0 = cubierta
		w.Part1 = rayo
		w.Parent = rayo
	end

	local union = Instance.new("Weld")
	union.Part0 = chasis
	union.Part1 = cubierta
	union.C0 = chasis.CFrame:ToObjectSpace(base * centro)
	union.Parent = cubierta

	table.insert(ruedas, { union = union, posicion = union.C0, delantera = delantera })
end
rueda(-2.55, EJE_DEL, 1.1, true)
rueda(2.55, EJE_DEL, 1.1, true)
rueda(-2.45, EJE_TRAS, 1.4, false)
rueda(2.45, EJE_TRAS, 1.4, false)

-- Choque de la carrocería contra paredes (invisible)
local choque = pieza("ChoqueCarroceria", "Part", Vector3.new(3.6, 1.2, 17.5), CFrame.new(0, 1.3, -1.2), GOMA)
choque.Transparency = 1
choque.CanCollide = true
choque.CustomPhysicalProperties = sinFriccion
pegar(choque)

-- Asiento de manejo (invisible, dentro de la cabina)
local asiento = Instance.new("VehicleSeat")
asiento.Name = "Asiento"
asiento.Size = Vector3.new(1.2, 0.2, 1.2)
asiento.CFrame = base * CFrame.new(0, 1.0, -0.6)
asiento.Transparency = 1
asiento.CanCollide = false
asiento.HeadsUpDisplay = false
asiento.MaxSpeed = 0
asiento.Torque = 0
asiento.Massless = true
asiento.Parent = auto
pegar(asiento)

-- Mientras manejás, tu personaje se vuelve invisible y se ve el piloto con casco
local guardado = {}
asiento:GetPropertyChangedSignal("Occupant"):Connect(function()
	for parte, transparencia in pairs(guardado) do
		if parte.Parent then
			parte.Transparency = transparencia
		end
	end
	guardado = {}
	local humanoide = asiento.Occupant
	if humanoide and humanoide.Parent then
		for _, d in ipairs(humanoide.Parent:GetDescendants()) do
			if d:IsA("BasePart") or d:IsA("Decal") then
				guardado[d] = d.Transparency
				d.Transparency = 1
			end
		end
	end
end)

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
local vueltaRueda = 0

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

	-- Las ruedas giran según la velocidad y las de adelante doblan
	vueltaRueda = (vueltaRueda - velocidad / RADIO_RUEDA * dt) % (math.pi * 2)
	local angulo = -volante * math.rad(25)
	for _, r in ipairs(ruedas) do
		local doblar = r.delantera and CFrame.Angles(0, angulo, 0) or CFrame.identity
		r.union.C0 = r.posicion * doblar * CFrame.Angles(vueltaRueda, 0, 0)
	end
end)

print("Paso 2 listo: auto de fórmula detallado. ¡Subite y manejá con W/A/S/D!")
