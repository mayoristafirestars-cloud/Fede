-- JUEGO DE FÓRMULA — PASO 3: circuito real de Buenos Aires + auto detallado
--
-- Dónde va: Roblox Studio > Explorer > ServerScriptService > insertar un "Script"
-- y pegar todo este texto adentro (reemplazando lo que había).
--
-- Qué hace:
--   1. Arma el Autódromo Oscar y Juan Gálvez de Buenos Aires (trazado N° 6,
--      el que usó la Fórmula 1 de 1995 a 1998) a escala real: 4,3 km.
--      Tiene asfalto, líneas blancas, pianos en las curvas, leca (canto rodado)
--      afuera de las curvas cerradas, guardarraíles, tribunas, muro de boxes,
--      grilla de largada y semáforo.
--   2. Arma un auto de fórmula detallado (alerones, halo, pontones,
--      suspensión, ruedas que giran y doblan, piloto con casco).
--   3. Cuando te subís al auto, lo manejás con W/A/S/D o las flechas.
--
-- Trazado del circuito: datos de "f1-circuits" de Tomislav Bacinger
-- (github.com/bacinger/f1-circuits), licencia MIT. No es un producto oficial
-- de la Fórmula 1.

---------------------------------------------------------------------
-- AJUSTES (podés cambiar estos números para probar)
---------------------------------------------------------------------
-- Escala: 1 stud = 0,32 metros (el auto y el circuito tienen el tamaño real)
local VELOCIDAD_MAXIMA = 230 -- studs por segundo (unos 265 km/h)
local VELOCIDAD_REVERSA = 25
local ACELERACION = 45 -- cuánto gana de velocidad por segundo
local FRENADO = 130 -- cuánto pierde de velocidad por segundo al frenar
local ROZAMIENTO = 15 -- cuánto pierde por segundo si no acelerás
local GIRO = 1.6 -- qué tan rápido dobla
local MAXIMA_EN_PASTO = 70 -- si te vas al pasto, no pasás de esta velocidad
local MAXIMA_EN_LECA = 35 -- en la leca (piedritas) todavía menos

local ANCHO_PISTA = 40 -- unos 13 metros

---------------------------------------------------------------------
-- CIRCUITO
---------------------------------------------------------------------
local RunService = game:GetService("RunService")
local Players = game:GetService("Players")

-- LIMPIEZA: si en el juego quedó una copia vieja de este script (la del óvalo),
-- borramos todo lo que arma: la pista ovalada ("Pista") y su auto ("AutoFormula").
local function esDeUnaVersionVieja(obj)
	return (obj.Name == "Pista" and obj:IsA("Folder")) or (obj.Name == "AutoFormula" and obj:IsA("Model"))
end
for _, obj in ipairs(workspace:GetChildren()) do
	if esDeUnaVersionVieja(obj) then
		obj:Destroy()
	end
end
workspace.ChildAdded:Connect(function(obj)
	if esDeUnaVersionVieja(obj) then
		task.defer(function()
			obj:Destroy()
		end)
	end
end)

-- Apagamos enseguida el lugar de aparición que viene por defecto
-- (aparecés en la grilla, al lado del auto)
for _, obj in ipairs(workspace:GetDescendants()) do
	if obj:IsA("SpawnLocation") then
		obj.Enabled = false
	end
end
local Lighting = game:GetService("Lighting")

-- Puntos del centro de la pista (x, z), en el sentido de carrera.
-- El primero está sobre la recta principal, en la línea de largada.
local TRAZADO = {
	-446.7, -444.3, -413.3, -494.3, -379.3, -545.3, -344.9, -596.9, -310.3, -648.9, -275.8, -700.8,
	-241.4, -752.4, -207.5, -803.3, -174.2, -853.2, -139.3, -905.2, -105.6, -955.1, -71.2, -1005.8,
	-36.7, -1056.1, -1.0, -1107.2, 35.8, -1158.8, 71.2, -1208.2, 107.6, -1258.7, 142.1, -1302.0,
	159.0, -1319.8, 175.1, -1333.8, 186.0, -1341.7, 193.0, -1345.9, 200.0, -1349.2, 207.3, -1351.7,
	215.2, -1353.5, 222.7, -1354.4, 230.7, -1354.7, 239.0, -1354.3, 251.7, -1352.6, 264.2, -1349.7,
	276.3, -1345.7, 283.6, -1342.5, 294.1, -1336.8, 304.4, -1329.8, 320.7, -1316.2, 338.4, -1298.2,
	351.5, -1282.2, 365.7, -1260.9, 375.5, -1242.8, 381.7, -1228.3, 385.2, -1217.6, 387.6, -1207.2,
	393.5, -1146.7, 395.9, -1085.6, 396.9, -1024.3, 396.5, -963.2, 394.3, -902.3, 389.9, -860.6,
	386.9, -844.7, 383.1, -830.9, 374.4, -809.7, 366.2, -794.2, 349.6, -769.6, 310.3, -721.2,
	267.8, -675.9, 222.9, -630.3, 179.3, -586.9, 133.4, -541.4, 90.6, -499.0, 45.6, -453.9,
	0.9, -408.1, -42.5, -361.6, -75.8, -322.1, -85.7, -308.0, -89.6, -301.2, -94.1, -291.8,
	-97.1, -283.6, -99.8, -272.6, -106.6, -240.9, -107.7, -232.5, -107.8, -223.9, -106.7, -215.5,
	-104.7, -207.0, -100.3, -194.3, -91.7, -175.4, -87.7, -168.3, -83.2, -161.5, -77.9, -155.1,
	-72.1, -149.4, -65.8, -144.4, -55.0, -137.1, -39.5, -128.6, -24.5, -122.0, -12.5, -117.9,
	-4.7, -116.0, 3.2, -114.6, 22.6, -113.5, 29.5, -113.6, 36.6, -114.3, 44.6, -115.9,
	65.3, -122.0, 122.7, -145.5, 181.1, -172.1, 235.5, -198.1, 293.6, -226.7, 348.4, -254.4,
	402.5, -282.6, 458.2, -312.6, 512.2, -342.9, 565.1, -375.0, 593.2, -394.6, 602.2, -402.2,
	609.6, -409.3, 615.5, -416.0, 620.2, -422.4, 640.6, -457.9, 645.6, -468.7, 654.5, -495.6,
	661.1, -524.0, 664.0, -545.4, 664.6, -570.0, 662.8, -594.6, 659.3, -615.5, 655.1, -632.3,
	651.3, -643.2, 622.8, -699.4, 612.5, -720.7, 605.7, -740.1, 592.6, -799.1, 589.5, -818.0,
	588.4, -845.5, 591.4, -908.3, 597.1, -972.6, 604.7, -1036.1, 614.1, -1090.5, 622.8, -1123.5,
	627.9, -1137.8, 634.1, -1151.2, 644.0, -1168.1, 658.3, -1187.9, 675.2, -1207.1, 690.6, -1221.6,
	703.5, -1231.7, 717.1, -1240.2, 731.5, -1247.4, 750.5, -1254.8, 773.9, -1261.5, 797.6, -1265.9,
	822.6, -1268.0, 843.6, -1267.8, 864.2, -1265.8, 880.2, -1262.7, 900.0, -1256.9, 919.4, -1249.1,
	941.7, -1237.6, 969.4, -1219.4, 985.9, -1206.3, 998.2, -1194.7, 1006.6, -1185.3, 1014.3, -1175.2,
	1022.7, -1161.5, 1033.8, -1138.1, 1042.7, -1113.6, 1048.0, -1094.2, 1050.7, -1079.4, 1051.2, -1072.1,
	1051.1, -1065.7, 1044.9, -1004.4, 1039.4, -942.0, 1033.8, -879.9, 1028.3, -819.2, 1022.4, -756.3,
	1016.5, -693.3, 1010.6, -631.6, 1004.4, -567.5, 998.5, -506.7, 992.3, -444.7, 986.0, -382.1,
	979.5, -319.3, 973.0, -256.7, 966.4, -194.8, 959.8, -134.1, 952.6, -70.2, 945.5, -8.7,
	938.0, 54.0, 930.1, 116.5, 922.0, 176.8, 912.9, 238.3, 902.4, 297.8, 891.8, 340.3,
	884.0, 363.1, 857.5, 418.3, 826.2, 471.9, 797.4, 511.7, 767.2, 545.4, 721.7, 586.9,
	684.8, 614.6, 632.4, 647.1, 601.2, 662.9, 562.1, 677.8, 501.8, 694.0, 440.8, 706.7,
	379.6, 717.8, 318.4, 727.8, 255.2, 737.3, 192.0, 745.9, 131.0, 753.5, 69.9, 760.1,
	9.4, 765.5, -49.1, 767.9, -74.2, 766.6, -86.8, 764.8, -97.6, 762.4, -107.2, 759.2,
	-120.9, 753.4, -128.9, 749.0, -136.1, 744.0, -142.6, 738.2, -148.7, 731.5, -155.6, 722.0,
	-160.0, 714.8, -163.9, 707.1, -167.2, 699.0, -169.7, 690.9, -171.3, 682.8, -171.7, 674.7,
	-171.3, 666.1, -170.2, 657.3, -167.2, 644.2, -163.2, 631.7, -158.3, 620.3, -154.4, 612.8,
	-149.9, 605.7, -144.9, 598.9, -139.4, 592.7, -133.5, 587.2, -127.1, 582.3, -120.4, 578.4,
	-113.4, 575.2, -101.6, 571.2, -76.6, 564.8, -14.7, 557.0, 47.1, 551.9, 107.7, 545.2,
	127.5, 541.3, 135.4, 539.1, 144.8, 535.6, 152.4, 532.1, 159.0, 528.3, 177.6, 514.3,
	188.8, 503.5, 217.0, 472.2, 225.5, 464.4, 245.5, 448.7, 252.3, 444.3, 259.4, 440.4,
	266.9, 437.1, 274.1, 434.8, 281.3, 433.2, 344.4, 427.2, 405.8, 424.8, 449.1, 421.4,
	467.4, 418.3, 482.7, 414.0, 494.9, 409.3, 505.7, 404.1, 515.6, 398.1, 528.1, 388.8,
	534.0, 383.4, 542.2, 374.6, 552.1, 361.6, 570.7, 330.9, 577.2, 317.6, 581.4, 306.4,
	587.0, 285.3, 595.6, 223.2, 600.4, 162.5, 602.9, 101.7, 602.2, 45.2, 599.6, 21.8,
	597.0, 9.3, 593.6, -1.6, 587.6, -15.5, 583.7, -22.7, 577.0, -32.9, 569.4, -42.4,
	558.4, -53.9, 549.2, -62.0, 539.3, -69.4, 532.4, -73.7, 525.2, -77.5, 517.8, -80.5,
	510.2, -82.9, 498.3, -85.4, 452.3, -91.4, 444.6, -91.6, 435.4, -90.7, 422.5, -88.1,
	365.4, -67.1, 309.7, -42.5, 254.6, -16.7, 197.7, 11.0, 141.1, 39.2, 86.5, 66.9,
	30.6, 95.8, -26.0, 125.4, -82.4, 155.4, -137.8, 185.4, -191.5, 214.8, -246.8, 245.6,
	-301.9, 277.1, -354.5, 307.9, -406.6, 340.0, -448.9, 368.9, -459.0, 377.0, -467.5, 385.1,
	-473.7, 392.0, -478.0, 398.2, -481.2, 404.4, -486.7, 418.2, -489.2, 426.2, -490.9, 434.5,
	-491.8, 442.7, -491.6, 450.6, -490.0, 458.3, -486.9, 465.9, -482.7, 473.1, -469.7, 490.3,
	-458.6, 502.4, -435.5, 522.8, -429.1, 527.5, -391.7, 549.3, -385.3, 554.1, -380.0, 559.1,
	-374.5, 565.8, -369.6, 572.8, -365.8, 580.0, -363.1, 587.5, -362.0, 595.4, -362.4, 602.4,
	-364.0, 609.5, -366.7, 616.9, -372.3, 628.5, -388.0, 654.5, -428.4, 704.4, -470.6, 749.7,
	-512.3, 793.0, -523.5, 804.0, -532.4, 811.4, -539.0, 816.1, -552.1, 823.7, -564.6, 829.6,
	-586.2, 837.0, -645.0, 851.0, -705.9, 862.3, -767.2, 872.5, -828.1, 882.0, -889.3, 891.2,
	-953.7, 900.5, -1014.9, 909.0, -1076.7, 917.5, -1138.3, 925.6, -1198.5, 933.3, -1261.1, 941.0,
	-1324.2, 948.4, -1384.9, 955.0, -1445.8, 960.9, -1510.8, 964.5, -1530.1, 964.5, -1537.2, 963.8,
	-1543.7, 962.0, -1550.4, 958.9, -1556.6, 954.7, -1562.5, 949.4, -1568.0, 943.2, -1573.1, 936.3,
	-1579.7, 925.3, -1583.3, 917.8, -1586.2, 910.6, -1589.8, 898.9, -1592.4, 886.5, -1593.8, 874.0,
	-1594.0, 865.8, -1593.6, 858.0, -1592.5, 849.6, -1590.5, 841.2, -1587.9, 832.8, -1582.9, 820.8,
	-1576.9, 809.6, -1572.4, 802.8, -1567.4, 796.6, -1561.9, 790.9, -1526.2, 762.8, -1492.4, 740.9,
	-1473.6, 730.9, -1463.2, 726.7, -1455.5, 724.4, -1446.9, 722.5, -1438.7, 721.6, -1430.7, 721.7,
	-1422.8, 722.9, -1415.4, 725.3, -1408.7, 729.4, -1402.0, 734.8, -1385.8, 749.6, -1379.2, 754.1,
	-1371.7, 757.4, -1363.3, 759.7, -1354.9, 760.9, -1346.2, 761.1, -1338.0, 760.6, -1330.3, 759.5,
	-1318.4, 756.6, -1302.4, 751.1, -1291.1, 746.0, -1280.5, 740.1, -1263.3, 728.2, -1238.4, 707.0,
	-1194.6, 659.0, -1156.7, 611.1, -1120.2, 561.7, -1083.5, 510.3, -1047.8, 459.5, -1012.1, 407.8,
	-977.3, 356.6, -943.5, 306.3, -909.6, 255.5, -876.3, 205.5, -841.7, 153.3, -808.6, 103.2,
	-774.8, 52.0, -740.5, -0.0, -706.0, -52.5, -671.3, -105.2, -636.8, -157.6, -602.5, -209.6,
	-568.8, -260.7, -533.4, -314.2, -499.0, -366.0, -463.7, -418.9,
}

local carpetaPista = Instance.new("Folder")
carpetaPista.Name = "Circuito"
carpetaPista.Parent = workspace

local ALTURA_PISTA = 0.4 -- la parte de arriba del asfalto (el pasto está en 0)

local ASFALTO = Color3.fromRGB(58, 58, 62)
local ROJO = Color3.fromRGB(205, 30, 35)
local BLANCO = Color3.fromRGB(240, 240, 240)
local PASTO = Color3.fromRGB(78, 122, 52)
local LECA = Color3.fromRGB(196, 178, 140)
local GUARDARRAIL = Color3.fromRGB(175, 178, 182)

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
	p.Parent = padre or carpetaPista
	return p
end

-- Arma una "tira" entre dos puntos (asfalto, líneas, pianos, leca, guardarraíles)
local function tira(nombre, a, b, ancho, alto, yArriba, color, material, extra)
	local medio = (a + b) / 2
	local largo = (b - a).Magnitude + (extra or 0)
	if largo < 0.05 then
		return nil
	end
	local y = yArriba - alto / 2
	local cf = CFrame.lookAt(Vector3.new(medio.X, y, medio.Z), Vector3.new(b.X, y, b.Z))
	return crearParte(nombre, Vector3.new(ancho, alto, largo), cf, color, material)
end

-- Puntos, direcciones y curvatura de cada punto
local puntos = {}
for i = 1, #TRAZADO, 2 do
	table.insert(puntos, Vector3.new(TRAZADO[i], 0, TRAZADO[i + 1]))
end
local n = #puntos
local function P(i)
	return puntos[(i - 1) % n + 1]
end

local derecha = {} -- hacia la derecha del sentido de carrera
local curva = {} -- radio aproximado de la curva en cada punto (grande = recta)
local sentidoCurva = {} -- 1 = dobla a la derecha, -1 = a la izquierda
for i = 1, n do
	local antes, ahora, despues = P(i - 1), P(i), P(i + 1)
	local t = (despues - antes).Unit
	derecha[i] = Vector3.new(-t.Z, 0, t.X)
	local d1 = (ahora - antes).Unit
	local d2 = (despues - ahora).Unit
	local angulo = math.acos(math.clamp(d1:Dot(d2), -1, 1))
	local largo = ((ahora - antes).Magnitude + (despues - ahora).Magnitude) / 2
	curva[i] = angulo > 0.001 and largo / angulo or math.huge
	local cruz = d1.X * d2.Z - d1.Z * d2.X
	sentidoCurva[i] = cruz > 0 and 1 or -1
end
-- "suaviza" la curvatura para que los pianos y la leca cubran la curva entera
local enCurva = {}
for i = 1, n do
	local minimo = math.huge
	for k = -2, 2 do
		minimo = math.min(minimo, curva[(i + k - 1) % n + 1])
	end
	enCurva[i] = minimo
end

local mitad = ANCHO_PISTA / 2
local function borde(i, distancia)
	local k = (i - 1) % n + 1
	return P(k) + derecha[k] * distancia
end

-- Para no poner guardarraíles encima de otra parte de la pista:
-- grilla con los puntos del centro de la pista
local CELDA = 100
local grilla = {}
local function claveCelda(x, z)
	return math.floor(x / CELDA) .. "," .. math.floor(z / CELDA)
end
for i = 1, n do
	local p = puntos[i]
	local key = claveCelda(p.X, p.Z)
	grilla[key] = grilla[key] or {}
	table.insert(grilla[key], p)
end
local function distanciaAPista(pos)
	local cx, cz = math.floor(pos.X / CELDA), math.floor(pos.Z / CELDA)
	local mejor = math.huge
	for dx = -1, 1 do
		for dz = -1, 1 do
			local lista = grilla[(cx + dx) .. "," .. (cz + dz)]
			if lista then
				for _, p in ipairs(lista) do
					mejor = math.min(mejor, (Vector3.new(p.X, 0, p.Z) - Vector3.new(pos.X, 0, pos.Z)).Magnitude)
				end
			end
		end
	end
	return mejor
end
-- La distancia a los puntos sobreestima en las rectas largas; se usa con margen.
local function lejosDeLaPista(pos, minimo)
	return distanciaAPista(pos) > minimo
end

-- Sacamos el piso gris que viene por defecto y ponemos pasto
local viejo = workspace:FindFirstChild("Baseplate")
if viejo then
	viejo:Destroy()
end
do
	local minX, maxX, minZ, maxZ = math.huge, -math.huge, math.huge, -math.huge
	for _, p in ipairs(puntos) do
		minX, maxX = math.min(minX, p.X), math.max(maxX, p.X)
		minZ, maxZ = math.min(minZ, p.Z), math.max(maxZ, p.Z)
	end
	local margen = 500
	local TAM = 2048
	for x = minX - margen, maxX + margen, TAM do
		for z = minZ - margen, maxZ + margen, TAM do
			crearParte("Pasto", Vector3.new(TAM, 4, TAM), CFrame.new(x + TAM / 2, -2, z + TAM / 2), PASTO, Enum.Material.Grass)
		end
	end
end

-- Asfalto, líneas blancas, pianos, leca y guardarraíles
local GUARDA = mitad + 45 -- distancia del centro a los guardarraíles
for i = 1, n do
	local a, b = P(i), P(i + 1)

	tira("Asfalto", a, b, ANCHO_PISTA, 1, ALTURA_PISTA, ASFALTO, Enum.Material.Asphalt, 1)
	-- relleno redondo en cada punto para que no queden huecos en las curvas
	if enCurva[i] < 2000 then
		local disco = crearParte(
			"AsfaltoCurva",
			Vector3.new(1, ANCHO_PISTA, ANCHO_PISTA),
			CFrame.new(a.X, ALTURA_PISTA - 0.52, a.Z) * CFrame.Angles(0, 0, math.pi / 2),
			ASFALTO,
			Enum.Material.Asphalt
		)
		disco.Shape = Enum.PartType.Cylinder
	end

	for _, lado in ipairs({ 1, -1 }) do
		-- línea blanca del borde
		tira("LineaBorde", borde(i, (mitad - 0.8) * lado), borde(i + 1, (mitad - 0.8) * lado), 0.7, 0.06, ALTURA_PISTA + 0.03, BLANCO, Enum.Material.SmoothPlastic, 0.3)

		-- pianos rojos y blancos en las curvas
		if enCurva[i] < 260 then
			local desde, hasta = borde(i, (mitad + 1.4) * lado), borde(i + 1, (mitad + 1.4) * lado)
			local largo = (hasta - desde).Magnitude
			local partes = math.max(1, math.floor(largo / 4 + 0.5))
			for k = 0, partes - 1 do
				local color = ((i * 7 + k) % 2 == 0) and ROJO or BLANCO
				tira("Piano", desde:Lerp(hasta, k / partes), desde:Lerp(hasta, (k + 1) / partes), 3, 0.5, ALTURA_PISTA + 0.12, color, Enum.Material.SmoothPlastic, 0.05)
			end
		end

		-- leca (piedritas) del lado de afuera de las curvas cerradas
		if enCurva[i] < 160 and lado == -sentidoCurva[i] then
			local a1, b1 = borde(i, (mitad + 22) * lado), borde(i + 1, (mitad + 22) * lado)
			if lejosDeLaPista((a1 + b1) / 2, mitad + 20) then
				tira("Leca", a1, b1, 34, 0.3, 0.06, LECA, Enum.Material.Sand, 4)
			end
		end

		-- guardarraíl (si no cae encima de otro tramo de la pista)
		local g1, g2 = borde(i, GUARDA * lado), borde(i + 1, GUARDA * lado)
		if lejosDeLaPista(g1, GUARDA - 2) and lejosDeLaPista(g2, GUARDA - 2) then
			tira("Guardarrail", g1, g2, 0.6, 2.6, 2.6, GUARDARRAIL, Enum.Material.DiamondPlate, 0.6)
			tira("PosteGuardarrail", g1, g2, 0.5, 1.2, 1.2, Color3.fromRGB(90, 90, 95), Enum.Material.Metal, 0.6)
		end
	end
end

-- RECTA PRINCIPAL: línea de largada, grilla, semáforo, muro de boxes y tribunas
local frente = (P(2) - P(1)).Unit
local der = Vector3.new(-frente.Z, 0, frente.X)
local largada = P(1)
local function enRecta(adelante, costado, y)
	return largada + frente * adelante + der * costado + Vector3.new(0, y or 0, 0)
end
local function cfRecta(adelante, costado, y)
	local pos = enRecta(adelante, costado, y)
	return CFrame.lookAt(pos, pos + frente)
end

-- línea de largada y llegada
crearParte("LineaLargada", Vector3.new(ANCHO_PISTA, 0.06, 1.6), cfRecta(0, 0, ALTURA_PISTA + 0.03), BLANCO, Enum.Material.SmoothPlastic)

-- grilla de largada: 10 lugares, de a dos, en zigzag
for k = 1, 10 do
	local lado = (k % 2 == 1) and -1 or 1
	local atras = -10 - (k - 1) * 13
	crearParte("Grilla", Vector3.new(8, 0.06, 0.7), cfRecta(atras, lado * 9, ALTURA_PISTA + 0.03), BLANCO, Enum.Material.SmoothPlastic)
	crearParte("GrillaCostado", Vector3.new(0.6, 0.06, 3), cfRecta(atras - 1.2, lado * 9 + 4.2 * -lado, ALTURA_PISTA + 0.03), BLANCO, Enum.Material.SmoothPlastic)
end

-- semáforo de largada sobre la pista
do
	local alto = 18
	for _, lado in ipairs({ -1, 1 }) do
		crearParte("ColumnaSemaforo", Vector3.new(1.2, alto, 1.2), cfRecta(2, lado * (mitad + 3), alto / 2), Color3.fromRGB(40, 40, 45), Enum.Material.Metal)
	end
	crearParte("VigaSemaforo", Vector3.new(ANCHO_PISTA + 8, 2, 1.2), cfRecta(2, 0, alto), Color3.fromRGB(40, 40, 45), Enum.Material.Metal)
	crearParte("CajaSemaforo", Vector3.new(14, 3.4, 1.4), cfRecta(2, 0, alto - 2.4), Color3.fromRGB(20, 20, 22), Enum.Material.SmoothPlastic)
	for k = 0, 4 do
		for fila = 0, 1 do
			local luz = crearParte("Luz", Vector3.new(0.3, 1.3, 1.3), cfRecta(1.25, -5.4 + k * 2.7, alto - 1.6 - fila * 1.6), Color3.fromRGB(70, 10, 10), Enum.Material.SmoothPlastic)
			luz.Shape = Enum.PartType.Cylinder
			luz.CFrame = luz.CFrame * CFrame.Angles(0, math.pi / 2, 0)
		end
	end
end

-- muro de boxes (izquierda) y tribunas (derecha)
for k = -1, 9 do
	local desde, hasta = enRecta(-260 + k * 40, -(mitad + 6), 0), enRecta(-260 + (k + 1) * 40, -(mitad + 6), 0)
	tira("MuroBoxes", desde, hasta, 1.4, 3.5, 3.5, BLANCO, Enum.Material.Concrete, 0.2)
	local reja = tira("RejaBoxes", desde, hasta, 0.2, 6, 9.5, Color3.fromRGB(60, 60, 65), Enum.Material.SmoothPlastic, 0.2)
	reja.Transparency = 0.7
end
crearParte("CalleBoxes", Vector3.new(26, 0.5, 440), cfRecta(-60, -(mitad + 20), 0.2), Color3.fromRGB(70, 70, 74), Enum.Material.Asphalt)
crearParte("Boxes", Vector3.new(30, 16, 440), cfRecta(-60, -(mitad + 48), 8), Color3.fromRGB(225, 228, 232), Enum.Material.Concrete)
crearParte("TechoBoxes", Vector3.new(36, 1.2, 444), cfRecta(-60, -(mitad + 46), 16.6), Color3.fromRGB(30, 60, 140), Enum.Material.Metal)
for k = 0, 11 do
	crearParte("PortonBox", Vector3.new(0.4, 9, 26), cfRecta(-265 + k * 36, -(mitad + 32.9), 4.5), Color3.fromRGB(45, 45, 50), Enum.Material.Metal)
end
do
	local escalones = 9
	for e = 0, escalones - 1 do
		crearParte("Tribuna", Vector3.new(4, 2 + e * 2, 360), cfRecta(-60, mitad + 52 + e * 4, 1 + e), Color3.fromRGB(150, 152, 158), Enum.Material.Concrete)
		crearParte("Asientos", Vector3.new(3.6, 0.6, 358), cfRecta(-60, mitad + 52 + e * 4, 2 + e * 2 + 0.3), (e % 2 == 0) and Color3.fromRGB(30, 80, 170) or Color3.fromRGB(230, 230, 230), Enum.Material.SmoothPlastic)
	end
	crearParte("TechoTribuna", Vector3.new(44, 1, 364), cfRecta(-60, mitad + 68, 30), Color3.fromRGB(235, 235, 240), Enum.Material.Metal)
	for k = 0, 6 do
		crearParte("ColumnaTribuna", Vector3.new(1, 30, 1), cfRecta(-240 + k * 60, mitad + 87, 15), Color3.fromRGB(200, 200, 205), Enum.Material.Metal)
	end
end

-- Lugar donde aparecen los jugadores: en la grilla, al lado del auto
local spawn = Instance.new("SpawnLocation")
spawn.Name = "SpawnPilotos"
spawn.Anchored = true
spawn.Size = Vector3.new(6, 0.4, 6)
spawn.CFrame = cfRecta(-14, 5, ALTURA_PISTA + 0.2)
spawn.Color = Color3.fromRGB(255, 200, 0)
spawn.Material = Enum.Material.SmoothPlastic
spawn.Neutral = true
spawn.Parent = carpetaPista
-- si un script viejo lo apaga, lo volvemos a prender
spawn:GetPropertyChangedSignal("Enabled"):Connect(function()
	if not spawn.Enabled then
		spawn.Enabled = true
	end
end)

-- Dónde arranca el auto: primer lugar de la grilla
local INICIO_AUTO = cfRecta(-14, -9, ALTURA_PISTA)

---------------------------------------------------------------------
-- LUZ Y AMBIENTE (para que se vea más real)
---------------------------------------------------------------------
Lighting.ClockTime = 14.5
Lighting.Brightness = 3
Lighting.EnvironmentDiffuseScale = 1
Lighting.EnvironmentSpecularScale = 1
Lighting.OutdoorAmbient = Color3.fromRGB(120, 125, 135)
Lighting.GlobalShadows = true
for _, efecto in ipairs(Lighting:GetChildren()) do
	if efecto:IsA("Atmosphere") or efecto:IsA("PostEffect") then
		efecto:Destroy()
	end
end
do
	local atm = Instance.new("Atmosphere")
	atm.Density = 0.28
	atm.Offset = 0.1
	atm.Color = Color3.fromRGB(199, 214, 230)
	atm.Decay = Color3.fromRGB(110, 130, 160)
	atm.Glare = 0.3
	atm.Haze = 1.2
	atm.Parent = Lighting
	local bloom = Instance.new("BloomEffect")
	bloom.Intensity = 0.4
	bloom.Size = 30
	bloom.Threshold = 1.6
	bloom.Parent = Lighting
	local color = Instance.new("ColorCorrectionEffect")
	color.Contrast = 0.08
	color.Saturation = 0.05
	color.Parent = Lighting
	local sol = Instance.new("SunRaysEffect")
	sol.Intensity = 0.04
	sol.Parent = Lighting
end

local function armarAuto()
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
auto.Name = "AutoVeloz"

-- El auto se diseña con el piso en Y = 0, el frente hacia -Z y la derecha hacia +X.
-- "base" es dónde queda ese piso en el mundo.
local base = INICIO_AUTO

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
-- Cartel sobre el auto para encontrarlo de lejos (se oculta cuando manejás)
local cartel = Instance.new("BillboardGui")
cartel.Name = "Cartel"
cartel.Size = UDim2.fromOffset(160, 40)
cartel.StudsOffsetWorldSpace = Vector3.new(0, 4, 0)
cartel.AlwaysOnTop = true
cartel.MaxDistance = 3000
cartel.Parent = casco
local textoCartel = Instance.new("TextLabel")
textoCartel.Size = UDim2.fromScale(1, 1)
textoCartel.BackgroundColor3 = Color3.fromRGB(20, 20, 20)
textoCartel.BackgroundTransparency = 0.3
textoCartel.TextColor3 = Color3.fromRGB(255, 205, 0)
textoCartel.Font = Enum.Font.GothamBlack
textoCartel.TextScaled = true
textoCartel.Text = "TU AUTO ▼"
textoCartel.Parent = cartel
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
	cartel.Enabled = asiento.Occupant == nil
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
local filtroSuelo = RaycastParams.new()
filtroSuelo.FilterType = Enum.RaycastFilterType.Exclude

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

	-- Si te vas al pasto o a la leca, el auto se frena
	filtroSuelo.FilterDescendantsInstances = { auto, asiento.Occupant and asiento.Occupant.Parent or auto }
	local suelo = workspace:Raycast(chasis.Position, Vector3.new(0, -6, 0), filtroSuelo)
	local limite = VELOCIDAD_MAXIMA
	if suelo and suelo.Material == Enum.Material.Grass then
		limite = MAXIMA_EN_PASTO
	elseif suelo and suelo.Material == Enum.Material.Sand then
		limite = MAXIMA_EN_LECA
	end
	if velocidad > limite then
		velocidad = math.max(limite, velocidad - 120 * dt)
	end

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
end -- fin de armarAuto

print("Circuito listo. Armando el auto...")
local salioBien, fallo = pcall(armarAuto)
if salioBien then
	print("Paso 3 listo: Autódromo de Buenos Aires. ¡Subite al auto y manejá con W/A/S/D!")
else
	warn("NO SE PUDO ARMAR EL AUTO. Mandale este mensaje a Claude: " .. tostring(fallo))
end

-- Los jugadores que ya estaban en el juego reaparecen en la grilla, al lado del auto
for _, jugador in ipairs(Players:GetPlayers()) do
	task.spawn(function()
		jugador:LoadCharacter()
	end)
end
