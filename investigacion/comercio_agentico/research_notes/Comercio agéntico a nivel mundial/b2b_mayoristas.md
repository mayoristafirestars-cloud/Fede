# Agentes de IA en comercio B2B: compras, toma de pedidos para mayoristas/distribuidores y exposición de catálogos (global, a diciembre 2026)

Nota de método: investigación hecha el 12-dic-2026 con búsqueda web (Firecrawl). Se priorizaron fuentes primarias (sitios de empresas, comunicados) y se marcan fuentes secundarias (blogs de proveedores/consultoras que comparan competidores). "Live/GA" = disponible en producción; "anunciado" = comunicado pero sin disponibilidad general confirmada. Se hicieron ~16 consultas; varios temas quedaron como vacíos (ver Gaps).

## 1. Agentes del lado comprador (procurement): qué hacen de forma autónoma

### Takeaway
Las suites grandes (SAP Ariba, Coupa, Zip, Amazon Business) ya tienen agentes en producción, pero operan DENTRO del entorno de gobierno del comprador (matriz de aprobaciones, límites de gasto, maestro de proveedores). La negociación autónoma real existe sobre todo para "gasto de cola" (proveedores chicos) con Pactum; ninguna herramienta adjudica contratos nuevos de alto riesgo sin aprobación humana.

### Cited Findings
- **SAP Ariba / Joule:** SAP desplegó agentes Joule en Ariba y Fieldglass en junio 2026 (cinco en junio, seis más planificados para septiembre); el "Joule Agent Runtime" es gratis para clientes actuales de Ariba/Fieldglass hasta el 31-dic-2026; después, precio no publicado (cotizado por cuenta). Incluye agente de análisis de ofertas (bid analysis) y agente de intake (pedidos internos por chat, email o Teams) — [Rework (secundaria, ago-2026)](https://resources.rework.com/tools/ai-agents/best-ai-agents-for-procurement-2026); [SAP Insider, 25-jun-2026](https://sapinsider.org/blogs/sap-delivers-joule-agents-across-ariba-and-fieldglass-in-june-2026); [Evolinq (secundaria)](https://evolinq.io/blog/best-ai-for-procurement)
- SAP (6-oct-2026, SAP Connect): Joule se conecta con agentes de terceros vía el protocolo **Agent2Agent (A2A)**; Novartis pilotea el "Joule Sourcing Assistant" co-desarrollado; Joule Studio permite elegir entre más de 70 modelos de IA — [PR Newswire / SAP, 6-oct-2026](https://www.prnewswire.com/news-releases/sap-puts-the-autonomous-enterprise-to-work-302899688.html)
- La hoja de ruta de SAP lista un "Joule copilot: AI assistant for suppliers" (asistente para el lado proveedor) recién para Q3 2027 (anunciado, no live) — [SAP Discovery Center](https://discovery-center.cloud.sap/ai-feature/4db522da-c249-46e3-9e0c-af03f663aba0/)
- **Coupa:** lanzó Coupa Compose (plataforma "agentic-as-a-service" con Navi Agent Studio no-code) y Coupa Catalyst (ingenieros desplegados) en Inspire, mayo 2026, con opción de precio basado en resultados (tarifas no publicadas); "más de 20" agentes Navi especializados (dato del propio Coupa) — [Coupa newsroom](https://www.coupa.com/newsroom/coupa-launches-coupa-compose-and-catalyst-to-accelerate-agentic-ai-value-and-delivery-at-inspire-2026/); [Gainfront (secundaria, competidor)](https://www.gainfront.com/blog/best-ai-procurement-software/)
- Coupa reporta **más de 450 clientes con agentes en producción** y más de 400 agentes a medida; un agente de lotes de pago ejecutó 14 lotes, 2.395 pagos y US$20,1 M en sus primeras cinco semanas; Coupa expone **más de 30 herramientas de compras, facturación y contratos vía MCP** para IA externas como Microsoft Copilot — [McFadyen citando a Procurement Magazine](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/) / [Procurement Magazine](https://procurementmag.com/news/coupa-scales-agentic-procurement-with-mcp-tools)
- **Zip:** en junio 2025 anunció "50+ agentes" (validación de intake, análisis de aranceles, screening DORA) y un constructor no-code; en junio 2026 lanzó "Superagents" (Intake, Contract, Procurement, AP) que corren con los permisos de cada empleado — [Zip blog, jun-2026](https://zip.com/blog/zip-ai-summit-2026-recap); [Gainfront (secundaria)](https://www.gainfront.com/blog/best-ai-procurement-software/)
- Precios reportados por terceros (no confirmados por los vendedores): plataformas de orquestación tipo Zip US$40.000–200.000+/año; suites completas (Coupa, Ariba, Ivalua, GEP) de seis a siete cifras — [Rework (secundaria)](https://resources.rework.com/tools/ai-agents/best-ai-agents-for-procurement-2026)
- **Amazon Business (Reshape, 27-oct-2026):** anunció una experiencia de compras "agéntica" de punta a punta dentro de sistemas de e-procurement (socios iniciales Procurify y Lio): el sistema del comprador intercambia políticas de compra, presupuestos, historial de pedidos y búsquedas con Amazon Business, que devuelve recomendaciones dentro del sistema del comprador. Amazon Business Assistant suma analítica conversacional, aprobaciones, seguimiento de pedidos, alertas de gasto y asistente de pagos — [Amazon Business blog, 27-oct-2026](https://business.amazon.com/en/blog/reshape-tech-premiere-2026)
- Amazon Business, Accenture y AWS ofrecen un "Agentic AI Buying Agent" en AWS Marketplace que automatiza compras empresariales — [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-ubxmlezdc3you)
- Amazon actualizó su Business Solutions Agreement (vigente 4-mar-2026) con una nueva "Agent Policy" que pone requisitos al uso de agentes de IA automáticos para acceder a sus servicios — [Amazon Seller Central forums](https://sellercentral.amazon.com/seller-forums/discussions/t/84e3f6b1-42f7-4cf3-a189-a5cc8d78d838); interpretado como que Amazon quiere controlar la capa de compra agéntica en su plataforma — [Distribution Strategy, abr-2026](https://distributionstrategy.com/2026/04/amazon-business-deploys-ai-across-procurement/)
- **Fairmarkit:** "sourcing autónomo": encuentra proveedores, corre RFQs y evalúa ofertas para eventos chicos; funciona junto a SAP, Coupa y Oracle — [Evolinq (secundaria)](https://evolinq.io/blog/best-ai-for-procurement)
- **Zycus (Merlin):** agentes para intake, sourcing, analítica y negociación autónoma de gasto de cola — [Evolinq (secundaria)](https://evolinq.io/blog/best-ai-for-procurement)
- **Didero** (Nueva York): US$30 M Serie A (12-feb-2026), co-liderada por Chemistry y Headline, con M12 (fondo de Microsoft); agentes que ejecutan tareas operativas de compras (seguimiento de órdenes, emails con proveedores) para fabricantes y **distribuidores** — [PR Newswire, 12-feb-2026](https://www.prnewswire.com/news-releases/didero-raises-30m-series-a-to-bring-ai-agents-to-global-supply-chains-302686927.html)
- **Levelpath:** Serie B de US$55 M+ liderada por Battery Ventures (jun-2025, dato anterior), total >US$100 M; ~160 empleados a marzo 2026; lanzó "AI Agents" sobre su motor Hyperbridge — [Levelpath blog](https://www.levelpath.com/blog/levelpath-raises-additional-55m-to-bring-ai-native-procurement-to-the-enterprise); [CPO Rising, mar-2026](https://cporising.com/2026/03/17/levelpath-levelup-conference-keynote-1/)
- **Keelvar:** bots de sourcing (invitación a proveedores, recolección de ofertas, recomendación de adjudicación), fuerte en logística; último financiamiento conocido Serie B US$24 M (may-2022, dato viejo), total US$43 M — [TechCrunch, 2022](https://techcrunch.com/2022/05/16/keelvar-raises-24m-to-automate-procurement-in-the-supply-chain/)
- Ningún proveedor revisado compromete autónomamente a la empresa en un contrato nuevo de alto riesgo con un proveedor nuevo sin aprobación humana de la adjudicación final — [Rework (secundaria)](https://resources.rework.com/tools/ai-agents/best-ai-agents-for-procurement-2026)

### Inferences
- Los agentes del comprador llegarán al distribuidor mayormente a través de redes de compras (Ariba, Coupa, Amazon Business, JAGGAER) y no por chats de consumo. Para un distribuidor PyME en Argentina esto pesa poco hoy (sus clientes son comercios chicos, no empresas con Ariba), pero sí importa para clientes corporativos/institucionales.
- El precio "gratis hasta 31-dic-2026" de SAP indica que los grandes todavía están en fase de adopción, no de monetización.

### Gaps
- No se verificaron en esta sesión los productos agénticos de **Oracle Procurement**, **Globality**, **Tonkean**, **GEP** ni **Ivalua** con fuentes primarias.
- No se encontró dato público de clientes/ingresos de Fairmarkit ni financiamiento 2026 de Keelvar o Fairmarkit.
- "Business Prime" de Amazon: no se halló información específica de funciones agénticas atadas a la suscripción; una nota de Procurement Magazine (10-dic-2026) menciona extensión de funciones a miembros "Prime Business Medium", sin detalle verificado — [Procurement Magazine](https://procurementmag.com/ai-procurement/articles/amazon-business-agentic-ai-and-enterprise-procurement).

## 2. Lado vendedor: toma de pedidos con IA para distribuidores/mayoristas y plataformas B2B

### Takeaway
Es la categoría más madura y con más evidencia de resultados: convertir pedidos que llegan por email, WhatsApp, audio, foto o PDF en pedidos estructurados para el ERP. Choco (alimentos, global) y Pepper (alimentos, EE.UU.) son los líderes financiados; Conexiom domina en industria/eléctricos; en Latinoamérica aparece una ola de startups de pedidos por WhatsApp (Galo AI, argentina). Las plataformas de e-commerce B2B (Salesforce, Shopify, BigCommerce, VTEX, commercetools, Kibo) agregan agentes, pero el precio por cliente casi nunca se expone a agentes externos.

### Cited Findings
- **Choco** (Berlín/global): atiende **más de 21.000 distribuidores y 100.000 compradores** en EE.UU., Reino Unido, Europa y el Golfo; procesa **más de 8,8 M de pedidos al año**; OrderAgent convierte emails, SMS, imágenes y documentos en pedidos listos para el ERP; VoiceAgent (API Realtime de OpenAI) toma pedidos por teléfono, incluso fuera de horario; reduce hasta 50% la carga manual, 2x productividad de ventas; error de 1–5% con umbrales configurables y modo "Autopilot" que procesa solo cuando la confianza supera un umbral, con revisión humana para casos dudosos (caso de cliente publicado por OpenAI, 27-abr-2026) — [OpenAI](https://openai.com/index/choco/)
- Choco: el problema difícil no es leer el mensaje sino el contexto implícito (mapeo de códigos por cliente, unidades preferidas, patrones de entrega), que se resuelve contra el historial y catálogo de cada cliente — [OpenAI](https://openai.com/index/choco/)
- Choco ha levantado US$336 M en 7 rondas (último dato público: US$27 M en feb-2023; agregador, puede estar desactualizado) — [LeadIQ (agregador)](https://leadiq.com/c/choco/5e6944bf1d6f06b382ec28cc)
- **Pepper** (Nueva York): Serie C de **US$50 M** liderada por Lead Edge Capital (feb-2026); módulos Storefront, Sales Hub, Order Agent (pedidos por voz, texto, imagen y escritura a mano), Marketing Hub (anuncios de fabricantes dirigidos a restaurantes), Finance Hub (pasar de cheques a ACH/tarjeta) y Growth Agent; con Yelp genera "order guides" y cotizaciones para prospectos analizando menús de restaurantes — [AgFunderNews, 8-abr-2026](https://agfundernews.com/inside-peppers-push-to-digitize-foodservices-long-tail-armed-with-50m-and-agentic-ai); [Lead Edge Capital](https://leadedge.com/news/lead-edge-capital-leads-peppers-50-million-series-c-to-expand-end-to-end-technology-platform-for-independent-food-distributors/)
- Pepper: distribuidores de US$250 M de facturación sin ningún pedido online — muestra del atraso del segmento independiente — [AgFunderNews](https://agfundernews.com/inside-peppers-push-to-digitize-foodservices-long-tail-armed-with-50m-and-agentic-ai)
- **Conexiom:** procesa **más de 1.500 M de líneas de pedido por año** en ~40 ERPs, clientes Sonepar, Graybar, Johnstone Supply NW; posicionamiento de automatización transparente y gobernada por reglas ("AI you can see") — [Conexiom about](https://conexiom.com/about) vía [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- **commercetools** lanzó en junio 2026 un "B2B Intake Agent" co-diseñado con Mirion Technologies: convierte emails, PDFs y planillas en cotizaciones/carritos, mapea SKUs y cantidades, y enruta a la unidad de negocio, cuenta y estructura de precios correcta — [commercetools PR](https://commercetools.com/press-releases/commercetools-partners-with-mirion-technologies-on-b2b-commerce-ai-agent)
- **Salesforce Agentforce Commerce** (GA 24-jun-2026): "Buyer Agent" B2B que atiende compradores en **WhatsApp y SMS**, conectado a catálogo, inventario y pedidos; recompra con **precio de contrato vigente** e ida y vuelta carrito↔cotización; B2B Commerce corre 100% headless (el "frente" puede ser WhatsApp de un vendedor o un agente IA) — [Salesforce news](https://www.salesforce.com/news/stories/agentforce-commerce-announcement/); [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Salesforce: servidor MCP para catálogo, inventario y precios; MCP Server GA dic-2026; "Agent Identity" para agentes de terceros desde 8-dic-2026, agentes empresariales y de socios objetivo feb-2027 (anunciado) — [Kibo (secundaria, competidor)](https://www.kibocommerce.com/blog/best-enterprise-ecommerce-platforms-agentic-commerce/)
- **Shopify:** agentic storefronts GA y UCP habilitado por defecto; MCPs de Catalog, Cart y Checkout (Spring '26 Edition). Pero en su propia documentación: "**B2B pricing doesn't display on agentic storefronts**"; productos solo-B2B se excluyen automáticamente (si se venden a D2C y B2B, el agente ve el precio D2C) — [Shopify Help](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/products); [BlueBolt](https://www.blueboltsolutions.com/agentic-commerce-b2b-manufacturing-2026/)
- **BigCommerce:** servidor MCP en beta; "B2B storefront" para el MCP listado como "coming soon"; asistente Companion anunciado abr-2026; asistente de cotizaciones B2B "próximo" — [BigCommerce docs](https://docs.bigcommerce.com/developer/api-reference/mcp/overview); [Kibo (secundaria)](https://www.kibocommerce.com/blog/best-enterprise-ecommerce-platforms-agentic-commerce/)
- **Adobe Commerce:** componentes B2B para cotizaciones negociables, listas de requisición y órdenes de compra, sin conexión publicada con su superficie MCP — [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- **VTEX:** anunció un agente de cotización B2B ("AI Quotation") — [ecomm.design (secundaria)](https://ecomm.design/best-agentic-ai-platforms-for-ecommerce/)
- **Kibo:** servidor MCP con 500+ operaciones de comercio; soporta EDI, cXML y punchout OCI; clientes Ace Hardware, Zwilling (autodeclarado, fuente del propio vendedor) — [Kibo](https://www.kibocommerce.com/blog/best-enterprise-ecommerce-platforms-agentic-commerce/)
- **Mirakl** Catalog Transformer: dice incorporar catálogos de proveedores en menos de 24 h — [Mirakl](https://www.mirakl.com/blogs/agentic-commerce/introducing-ai-at-mirakl)
- **Latinoamérica:** **Galo AI** (Argentina, fundada 2025) automatiza pedidos B2B por WhatsApp (texto, audio, foto, PDF → ERP), opera en Argentina, México, Colombia y Uruguay; "+40 equipos comerciales" (sitio) / "más de 50 clientes" y **~US$5 M/mes procesados** (prensa); clientes visibles: Fronteras Yerba Mate, Almadre, Servicio Comercial Garis; inversores ángeles ejecutivos de unicornios — [soygalo.com](https://soygalo.com/); [Forbes Argentina](https://www.forbesargentina.com/negocios/la-startup-argentina-procesa-us-5-millones-mes-atrajo-referentes-ecosistema-tech-sistema-ventas-whatsapp-n91689); [Innovación Digital 360](https://www.innovaciondigital360.com/i-a/galo-ai-pedidos-whatsapp-ventas-mayoristas/); [Fortuna/Perfil](https://fortuna.perfil.com/noticias/emprendedores/ejecutivos-de-unicornios-invierten-en-una-nueva-forma-de-vender-para-el-retail-mayorista.phtml)
- Otras herramientas LatAm que toman pedidos por WhatsApp según un comparador: Vantegrate (5 agentes: pedidos por WhatsApp "con lista y cuenta corriente", recompra, facturas de proveedores, BI, rutas), Surtly, Celuweb, Riqra, QuickMayorista, Yalo, nBlock — [nBlock (secundaria, competidor)](https://nblock.ai/comparativas/herramientas-ia-distribuidoras-latam/); [Vantegrate](https://vantegrate.com/industrias/distribucion-mayorista)

### Inferences
- El caso de uso con retorno probado para un distribuidor (incluido Coronel Sur) es la **captura de pedidos desde WhatsApp/audio/foto** con revisión humana por umbral de confianza, más que "vender a agentes externos".
- La ventaja competitiva real no es el modelo de IA sino el contexto por cliente (lista de precios, códigos habituales, unidades, días de entrega): eso es dato propio del sistema del distribuidor.
- En LatAm la competencia ya existe (Galo, Vantegrate y otros) pero son capas sobre ERPs ajenos; un sistema que ya tenga stock, listas por cliente y cuenta corriente tiene ventaja de integración.

### Gaps
- No se verificó con fuentes primarias: **Mercos** (Brasil), **Ordermentum** (Australia), **Rillavoice**, **Proton.ai**, **Endeavor Labs**, **Tradeshift**, **Faire**, **Ankorstore**, **Sana Commerce**, **OroCommerce**, **Optimizely** (este último solo mencionado: Opal como asistente para operadores, [BlueBolt](https://www.blueboltsolutions.com/agentic-commerce-b2b-manufacturing-2026/)).
- No hay datos públicos de precios de Choco, Pepper ni Galo encontrados en esta sesión.
- Monto exacto de la ronda de Galo AI no confirmado.

## 3. Cómo funcionan con agentes las cosas propias del B2B (precios por cliente, mínimos, stock por depósito, crédito, cotizaciones, facturas, IDs fiscales) y estándares

### Takeaway
A fines de 2026 **ningún protocolo agéntico abierto (ACP, UCP, AP2, MCP) representa precios por contrato, jerarquía de cuentas, permisos, cadenas de aprobación, órdenes de compra, plazo de pago (net terms) ni mapeo a punchout/EDI**. La única iniciativa concreta para cerrar esa brecha es un dominio B2B de UCP impulsado por Amazon Business con SAP (anunciado oct-2026, no live). Mientras tanto, el B2B agéntico funciona dentro de canales "propios" con comprador autenticado, o a través de punchout/redes de compras existentes.

### Cited Findings
- McFadyen revisó 4 protocolos y 6 plataformas: "no encontramos representación de precios contractuales por cliente, jerarquía de cuentas corporativas, permisos, cadenas de aprobación, órdenes de compra, plazos de pago ni mapeos a punchout y EDI"; los protocolos asumen catálogo con precio público, comprador individual y pago con tarjeta (sep/oct-2026) — [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Modelo de madurez en 4 niveles: (1) agentes internos y del vendedor — listos; (2) cotización asistida en canal propio con comprador autenticado — real pero acotado; (3) storefronts agénticos UCP/ACP — encaje B2B limitado; (4) precios de contrato para agentes de terceros, permisos, net terms, punchout, EDI, identidad del agente y autoridad para obligar a la empresa — no soportado — [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Estado de protocolos: ACP (OpenAI+Stripe) en beta; UCP (Google+Shopify) actualizado ago-2026; AP2 pasó a la FIDO Alliance (abr-2026); MCP alojado en la Agentic AI Foundation de la Linux Foundation — [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- **UCP B2B (anunciado):** Amazon Business trabaja con SAP y otros para liderar el charter de un nuevo dominio de UCP para compras B2B que cubra **requisiciones, aprobaciones, órdenes de compra, facturas y conciliación**, con un modelo compartido de identidad empresarial, precios y políticas — [Amazon Business, 27-oct-2026](https://business.amazon.com/en/blog/reshape-tech-premiere-2026)
- Identidad: una revisión académica (primavera 2026) no encontró mecanismo listo para producción para rastrear autorización entre varios saltos de agentes, acotar permisos entre organizaciones ni correlacionar auditoría; no existe credencial verificable estándar de que un agente tiene autoridad para comprometer a una empresa — [arXiv 2604.23280](https://arxiv.org/abs/2604.23280) vía [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- **Punchout (cXML/OCI):** TradeCentric lo plantea como infraestructura que los agentes usarán en vez de reemplazar: el agente opera sobre la misma autenticación, permisos, transferencia determinística del carrito y auditoría; "nadie ha demostrado aún" reemplazar punchout de forma determinística y a escala — [TradeCentric](https://tradecentric.com/agentic-commerce/)
- Gartner (vía resumen): la "data operativa verificable" se vuelve moneda y los marcos de confianza digital, prerrequisito para participar; productos API-first/headless ganan ventaja — [storchak.eu (secundaria) citando a Gartner](https://storchak.eu/blog/gartner-15-trillion-ai-agent-b2b-purchasing-prediction.html)
- Crédito/pagos: el argumento de proveedores de crédito B2B es que términos de crédito y pago deberán ser legibles por máquina y decididos en tiempo real — [Two Inc. (secundaria, interesado)](https://www.two.inc/resources/two-cents-blog/ai-agents-will-run-90-of-b2b-buying-by-2028-what-gartners-15-trillion-forecast-means-for-payments-and-credit)
- Regulación: el Art. 50 de la Ley de IA de la UE (transparencia) rige desde 2-ago-2026 y alcanza sistemas agénticos (multas hasta €15 M o 3% de facturación) — [Comisión Europea](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) vía [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)

### Inferences
- Para un sistema de distribuidoras, la pieza diferencial a construir es una **API/servidor MCP "B2B-aware"** que resuelva precio por cliente/lista, mínimo de compra, stock por depósito, saldo de cuenta corriente y límite de crédito para un comprador autenticado. Eso hoy no lo da ningún estándar, así que conviene diseñarlo como adaptador propio y mapearlo luego a UCP-B2B si se consolida.
- Para Argentina, la factura electrónica de ARCA y el CUIT del comprador deberían exponerse como datos estructurados del pedido; es coherente con un futuro mapeo a PEPPOL u otros esquemas.

### Gaps
- No se encontró en esta sesión evidencia de puentes concretos **PEPPOL ↔ MCP/A2A** ni de **GS1** (GTIN/GDSN) integrados a protocolos agénticos. Queda pendiente.
- Mínimos de compra, stock por depósito e IDs fiscales: no se encontró tratamiento explícito en ningún protocolo; se infiere ausencia por la revisión de McFadyen, no hay fuente que lo diga punto por punto.

## 4. Negociación agente-a-agente entre comprador y vendedor

### Takeaway
La negociación autónoma está en producción, pero es "agente del comprador vs. humano proveedor" (Pactum), no agente-contra-agente. Pactum tiene la evidencia más sólida (Walmart, Honeywell). Negociaciones entre dos agentes de empresas distintas en producción: no se encontraron.

### Cited Findings
- **Pactum:** "más de 50 empresas globales" pasan **US$55.000 M de gasto** por Pactum (Honeywell, SUEZ, Ahold Delhaize USA, Walmart, Veritiv, Otto Group, Coupang, Linde, Greencore); reducciones de costo típicas 1–7% — [Pactum clients](https://pactum.com/clients)
- Walmart: en una campaña para estandarizar plazos de pago, **82% de proveedores prefirió negociar con Pactum** que con un humano; Honeywell: más de 2.500 negociaciones autónomas sobre ~US$500 M de gasto, 80% de proveedores contactados participó, 10% mejores plazos de pago — [Pactum Campaigns](https://pactum.com/campaigns-agents); [Pactum clients](https://pactum.com/clients)
- Campaigns Agents: más de 50.000 negociaciones con proveedores, más de US$21 M en descuentos y descuentos por pronto pago; 63% de proveedores contactados inicia la negociación — [Pactum Campaigns](https://pactum.com/campaigns-agents)
- Dato histórico (ene-2023): el chatbot cerró acuerdos con 68% de proveedores contactados, ahorro promedio 3% para Walmart, con capacidad de negociar con 2.000 proveedores a la vez — [Business Wire, 2023](https://www.businesswire.com/news/home/20230111005148/en/Pactums-Autonomous-Negotiation-Technology-on-Display-at-the-National-Retail-Federations-2023-Retail-Big-Show)
- Racional: Walmart tiene decenas de miles de proveedores y ~80% son "cola larga" sin capacidad humana para negociar (dato antiguo, entrevista 2021) — [Grocery Dive](https://www.grocerydive.com/news/the-startup-thats-automating-supplier-negotiations-for-walmart/591407/)
- Investigación: en simulaciones, agentes compradores muestran fuerte sesgo hacia la primera propuesta (elegida 60–100% de las veces en algunos escenarios), más opciones a veces empeoran la elección, y la redacción del listado del vendedor cambia resultados; cuota de un producto varía de ~45% a 6% según el modelo — [Omnibound (secundaria, resume papers)](https://www.omnibound.ai/blog/agentic-buying-b2b-machine-customers)
- Forrester predijo que **20% de los vendedores B2B deberán participar en negociaciones de cotización lideradas por agentes durante 2026** — [Forrester predictions 2026](https://www.forrester.com/press-newsroom/forrester-b2b-marketing-sales-product-2026-predictions) vía [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)

### Inferences
- Un distribuidor que vende a cadenas grandes podría recibir negociaciones automatizadas (tipo Pactum) antes de ver agentes compradores en su tienda. Conviene que el sistema tenga reglas claras de descuento máximo y plazos por cliente para que, si en el futuro hay un agente vendedor, negocie dentro de límites.
- El sesgo de "primera propuesta" sugiere que responder rápido y con datos estructurados puede ser ventaja competitiva frente a agentes compradores.

### Gaps
- No se encontró ningún despliegue en producción de negociación **agente-vendedor vs. agente-comprador** de empresas distintas con resultados cuantificados. McFadyen tampoco encontró "ningún despliegue en producción con resultado cuantificado" de un agente externo transaccionando contra precio de contrato a crédito — [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/).
- No se verificó si se cumplió la predicción de Forrester del 20%.

## 5. Tamaño de mercado y encuestas de adopción

### Takeaway
La cifra más citada es de Gartner: para 2028, 90% de las compras B2B estarán "intermediadas" por agentes, canalizando más de US$15 billones (trillion) de gasto. "Intermediado" no está definido y puede incluir sólo investigación con IA. Las demás señales (Forrester, Gartner sobre proyectos cancelados, encuestas de compradores) muestran que hoy es temprano y que los compradores todavía validan con humanos.

### Cited Findings
- Gartner (21-oct-2025): "Para 2028, 90% de las compras B2B serán intermediadas por agentes de IA, impulsando más de US$15 billones de gasto B2B a través de intercambios de agentes" — [Gartner press release](https://www.gartner.com/en/newsroom/press-releases/2025-10-21-gartner-unveils-top-predictions-for-it-organizations-and-users-in-2026-and-beyond); análisis de que "intermediated" no está definido: [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/), [storchak.eu](https://storchak.eu/blog/gartner-15-trillion-ai-agent-b2b-purchasing-prediction.html)
- Gartner: más de 40% de los proyectos de IA agéntica serán cancelados para fines de 2027; sólo ~130 de miles de vendedores que dicen ser "agénticos" cumplen su definición — [Gartner, jun-2025](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)
- Encuesta Gartner (publicada may-2026): 69% de compradores B2B prefieren validar con un vendedor humano lo que les dice la IA — [storchak.eu (secundaria)](https://storchak.eu/blog/gartner-15-trillion-ai-agent-b2b-purchasing-prediction.html); [Omnibound](https://www.omnibound.ai/blog/agentic-buying-b2b-machine-customers)
- Forrester: 94% de compradores de empresas usan o planean usar motores de respuesta con IA, pero sólo 13% confía en sus recomendaciones; predice que duplicarán interacciones humanas para validar — [Forrester blog](https://www.forrester.com/blogs/the-more-ai-reshapes-b2b-the-more-human-it-needs-to-become/)
- Forrester (mediados 2026): casos B2B agénticos "reales pero tempranos", con narrativas de mercado por delante del comportamiento real — [BlueBolt (secundaria)](https://www.blueboltsolutions.com/agentic-commerce-b2b-manufacturing-2026/)
- McKinsey: US$3–5 billones de comercio orquestado por agentes a nivel global para 2030 — pero es **comercio de consumo (B2C)**, no B2B; US$900 mil M–1 billón en retail B2C de EE.UU. — [McKinsey, oct-2025](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-agentic-commerce-opportunity-how-ai-agents-are-ushering-in-a-new-era-for-consumers-and-merchants)
- Deloitte: 87% de proveedores B2B están actualizando o planean actualizar su ERP — [Deloitte](https://www.deloitte.com/us/en/what-we-do/capabilities/applied-artificial-intelligence/articles/b2b-agentic-commerce.html) vía [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Señal de cautela desde consumo: OpenAI retiró el Instant Checkout dentro del chat en marzo 2026; Walmart dijo que las compras dentro del chat convertían ~1/3 de las de clic hacia su sitio — [Search Engine Land](https://searchengineland.com/walmart-chatgpt-checkout-converted-worse-472071) vía [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Keelvar (encuesta anual 2026): equipos de compras que usan IA son "3x más resilientes" a shocks de mercado (afirmación del propio vendedor) — [Keelvar](https://www.keelvar.com/newsroom/procurement-teams-using-ai-are-3x-more-resilient-to-market-shocks-keelvars-2026-annual-survey-finds); Fairmarkit/Ardent Partners "AI Rising 2026" con 300+ líderes de compras — [Fairmarkit](https://www.fairmarkit.com/resource/ai-rising-2026-the-state-of-procurement-ai)

### Inferences
- No hay una cifra confiable de tamaño de mercado "B2B agéntico" medido hoy; todo es pronóstico. Para planificar, conviene tratar los US$15 billones de Gartner como dirección, no como mercado direccionable.

### Gaps
- No se encontraron estimaciones B2B específicas de **Bain** ni de McKinsey (sólo B2C). No se encontró medición independiente del porcentaje actual de compras B2B hechas por agentes.
- No hay datos de adopción específicos para Latinoamérica ni Argentina.

## 6. Ejemplos por vertical (alimentos/foodservice, consumo masivo, ferretería/industrial, farma)

### Takeaway
Foodservice es la vertical más avanzada (Choco, Pepper, Galo). Industrial/eléctrico usa automatización documental (Conexiom) y procurement networks. Ferretería aparece vía plataformas (Kibo con Ace Hardware). Farma: no se encontraron casos.

### Cited Findings
- Foodservice: Choco (21.000 distribuidores) — [OpenAI](https://openai.com/index/choco/); Pepper (independientes de EE.UU., frente a Sysco/US Foods/PFG) — [AgFunderNews](https://agfundernews.com/inside-peppers-push-to-digitize-foodservices-long-tail-armed-with-50m-and-agentic-ai); Dot Foods (redistribuidor de EE.UU.) promociona Choco a sus distribuidores — [Dot Foods](https://www.dotfoods.com/choco/)
- Consumo masivo/alimentos LatAm: Galo AI con marcas como Fronteras Yerba Mate — [soygalo.com](https://soygalo.com/)
- Industrial/eléctrico: Conexiom con Sonepar, Graybar, Johnstone Supply — [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/); Grainger recibe gran parte del volumen vía web, eProcurement, EDI y KeepStock más que por búsqueda abierta — [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Ferretería: Kibo cita a Ace Hardware como cliente de su plataforma con MCP (autodeclarado) — [Kibo](https://www.kibocommerce.com/blog/best-enterprise-ecommerce-platforms-agentic-commerce/)
- Fabricación/distribución: Didero para fabricantes y distribuidores (cliente citado: Footprint) — [PR Newswire](https://www.prnewswire.com/news-releases/didero-raises-30m-series-a-to-bring-ai-agents-to-global-supply-chains-302686927.html)

### Inferences
- El patrón común en todas las verticales: el pedido sigue llegando por canales "humanos" (WhatsApp, email, teléfono) y la IA lo estructura. Esto aplica directo a una distribuidora argentina de consumo.

### Gaps
- No se encontraron casos de agentes en **distribución farmacéutica** ni detalles de ferretería en LatAm.

## 7. Qué les falta a los distribuidores PyME de mercados emergentes para estar "listos para agentes"

### Takeaway
La condición previa no es un protocolo nuevo sino tener datos comerciales legibles por máquina y en tiempo real (precio por cliente, stock, crédito, estado del pedido) expuestos por una API con identificación del comprador. La mayoría de los distribuidores chicos todavía opera por WhatsApp y planillas, con precios resueltos "de cabeza" o en procesos nocturnos.

### Cited Findings
- Los agentes no pueden usar de forma confiable precios de contrato, permisos o inventario que solo se resuelven en un proceso nocturno del ERP; prioridad #1: hacer los datos comerciales legibles por máquina y actuales — [McFadyen](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Recomendación de Gartner (vía resumen): hacer los productos legibles por máquina; datos verificables como requisito para participar — [storchak.eu](https://storchak.eu/blog/gartner-15-trillion-ai-agent-b2b-purchasing-prediction.html)
- En LatAm la mayor parte del comercio mayorista ya opera por WhatsApp — [Forbes Argentina](https://www.forbesargentina.com/negocios/la-startup-argentina-procesa-us-5-millones-mes-atrajo-referentes-ecosistema-tech-sistema-ventas-whatsapp-n91689)
- Riesgo típico: el cliente pide por WhatsApp y se le cobra con lista de precios vieja (ej. de promoción de proveedor de software LatAm) — [Instagram post (anecdótico)](https://www.instagram.com/p/DgaKGzim_qN/)
- Distribuidores grandes en EE.UU. aún sin pedidos online — [AgFunderNews](https://agfundernews.com/inside-peppers-push-to-digitize-foodservices-long-tail-armed-with-50m-and-agentic-ai)
- Los storefronts agénticos de Shopify muestran precio D2C, no B2B; usar apps de terceros para precios mayoristas puede exponer productos B2B sin querer — [Shopify Help](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/products)

### Inferences
Lista de faltantes típicos (inferida de lo anterior, para orientar el diseño de Fede):
1. Catálogo limpio con códigos únicos (idealmente GTIN/EAN), unidades de venta (unidad/caja/bulto) y equivalencias.
2. Listas de precios por cliente/segmento como datos, con vigencia, moneda (ISO 4217) e impuestos configurables por país.
3. Stock por depósito consultable al momento.
4. Cuenta corriente, límite de crédito y condiciones de pago por cliente, consultables por API.
5. Identidad del comprador (CUIT/RFC/RUT/CPF) y de quién está autorizado a pedir en nombre de cada cliente.
6. Pedido mínimo, días/zonas de entrega y reglas de descuento máximas como reglas explícitas.
7. Una API (y luego un servidor MCP) que exponga lo anterior a un comprador autenticado, con auditoría y aprobación humana configurable.
8. Captura de pedidos desde WhatsApp/audio/foto como primer paso con retorno inmediato.
9. Factura electrónica (ARCA hoy) como adaptador, preparado para otros organismos y PEPPOL.

### Gaps
- No se encontraron encuestas que midan cuántos distribuidores PyME de LatAm tienen API, catálogo estructurado o precios por cliente digitalizados.
