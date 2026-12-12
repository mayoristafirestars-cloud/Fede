# La "capa del medio" del comercio agéntico: conectores entre agentes de IA y vendedores, modelos de negocio, inversión y huecos (a diciembre de 2026)

Nota de método: 16 búsquedas/lecturas web hechas el 12/12/2026. Varias fuentes son blogs de empresas del sector (Rye, Scrunch, Peec) que tienen interés propio; se marca cuando corresponde. Se descartó como poco confiable la lista de presenc.ai (mayo 2026), que nombra empresas como "Adept Commerce" y "Klick Commerce" con montos que no aparecen en ninguna otra fuente — https://presenc.ai/research/agentic-commerce-startups-2026

## 1. Pago universal y APIs agente-comercio: quién existe y qué hace

### Takeaway
La capa de "pago universal" (que un agente compre en cualquier tienda) tiene pocas startups puras y poco capital; la más conocida, Rye, terminó vendida a una empresa de incentivos (Jolly) en septiembre de 2026. El dinero y la tracción se fueron hacia los conectores del lado del comercio (Firmly, US$15M Serie A en nov-2026) y hacia la capa de pagos/identidad (Nekuda, Skyfire, Basis Theory).

### Cited Findings
**Rye (EE.UU.)**
- Ofrece una "Universal Checkout API": cualquier agente compra en cualquier tienda online con solo la URL del producto y un medio de pago tokenizado, sin que la tienda se integre; también lanzó una Product Data API — [Rye, mar-2026](https://rye.com/blog/agentic-commerce-startups)
- Tracción declarada: 400+ marcas conectadas y 120.000+ pedidos por mes, impulsados por plataformas de regalos y programas de recompensas — [Rye en LinkedIn](https://www.linkedin.com/posts/rye_the-agentic-commerce-landscape-whos-building-activity-7437939378641010688-5JT-)
- El 14/09/2026 Jolly (plataforma de incentivos para trabajadores de primera línea, 100.000+ miembros) anunció que adquiere Rye, "respaldada por a16z"; fundadores incluyen a Arjun Bhargava y Justin Kan (cofundador de Twitch). Monto no divulgado — [Jolly newsroom](https://jolly.com/employers/newsroom/jolly-to-acquire-rye)

**Firmly (Seattle)**
- Plataforma "firmly Connect": se integra una sola vez con la infraestructura del comercio y presenta catálogo, fichas y checkout a todos los destinos (agentes de IA, marketplaces, redes sociales, anuncios comprables). El comercio sigue siendo "merchant of record", conserva su procesador de pagos, cliente y datos — [PYMNTS vía Benhamou Global Ventures, nov-2026](https://www.benhamouglobalventures.com/news-and-insights/firmly-lands-15-million-as-investors-back-the-merchant-side-of-agentic-commerce)
- Serie A de US$15M liderada por Squarepoint Capital, con J.P. Morgan Payments, Mastercard y Samsung Next como estratégicos; total levantado ~US$20M. Dice poder alcanzar 11M+ comercios que suman US$900.000M+ de volumen bruto — [misma fuente](https://www.benhamouglobalventures.com/news-and-insights/firmly-lands-15-million-as-investors-back-the-merchant-side-of-agentic-commerce)
- Antes: US$5,2M (FJ Labs, Ark Invest, Mastercard Start Path); impulsa el checkout nativo dentro de Perplexity; alianzas con CJ (red de afiliados) y Furniture.com; estuvo 5 años en modo silencioso — [Rye, mar-2026](https://rye.com/blog/agentic-commerce-startups)

**Henry Labs**
- Checkout agéntico "en un clic" para interfaces de compra con IA, montado sobre el SDK de billetera de Nekuda; integrado con Price.com y la app Aesthetic; miembro fundador del Agentic Commerce Consortium — [Rye, mar-2026](https://rye.com/blog/agentic-commerce-startups)
- Se describe como "el sistema operativo del comercio agéntico: la capa que convierte la intención de compra en un pedido completado en cualquier comercio" — [Henry docs](https://docs.henrylabs.ai/v1/info/careers/founding-engineer)

**Otros de ejecución de checkout**
- Zinc: API de compras en Amazon, Walmart, Target, Best Buy con cuentas administradas; nació para dropshipping y se reposicionó hacia agentes. Induced AI: automatización de navegador. CartAI: carrito/checkout embebible "marca blanca" para publishers y afiliados, compatible con ACP, UCP y agentes de navegador — [Rye, mar-2026](https://rye.com/blog/agentic-commerce-startups)
- Antler también lista a Firmly, Henry Labs, Rokt y Rye como "checkout por API" — [Antler](https://www.antler.co/blog/agentic-commerce-unleashing-the-autonomous-economy/)

**Pagos e identidad del agente**
- Nekuda: seed de US$5M (may-2025) liderado por Madrona con Amex Ventures y Visa Ventures; SDK con "Secure Agent Wallet" y "Agentic Mandates" — [Business Wire](https://www.businesswire.com/news/home/20250514808097/en/Nekuda-Raises-%245M-Led-by-Madrona-Together-with-Amex-Ventures-and-Visa-Ventures-to-Power-Agentic-Payments); [Rye](https://rye.com/blog/agentic-commerce-startups)
- Skyfire: US$9,5M en total (2024; Neuberger Berman, a16z CSX, Coinbase Ventures); protocolo KYAPay ("conocé a tu agente") — [Finextra](https://www.finextra.com/newsarticle/44621/skyfire-raises-85m-to-bring-autonomous-payments-to-ai-agents); [Rye](https://rye.com/blog/agentic-commerce-startups)
- Basis Theory: Serie B de US$33M (oct-2025, Costanoa; ~US$50M total), bóveda PCI agnóstica de procesador; lidera el Agentic Commerce Consortium (20+ empresas: Lithic, Skyfire, Rye, Crossmint, NewGen, Henry Labs, Channel3, Catalog) — [Rye](https://rye.com/blog/agentic-commerce-startups)
- Prava: API de pagos con tarjeta tokenizada y aprobación por passkey, integrada a Visa Intelligent Commerce — [Rye](https://rye.com/blog/agentic-commerce-startups)
- Visa informó "cientos" de transacciones agénticas en pilotos con Nekuda, PayOS, Ramp y Skyfire (dic-2025) — [Forrester](https://www.forrester.com/blogs/agentic-payments-in-b2c-commerce-where-we-are-now/)

**Agentes de compra del lado del consumidor (no son conectores, pero son clientes de la capa del medio)**
- Phia: Serie A de US$35M (ene-2026, Notable Capital); Remark: Serie A de US$16M (jul-2025) — [New Market Pitch](https://newmarketpitch.com/blogs/news/agentic-commerce-funding-trends) (fuente secundaria)

**Grandes plataformas (la competencia directa de la capa del medio)**
- Stripe co-desarrolló con OpenAI el Agentic Commerce Protocol (ACP) e impulsa Instant Checkout en ChatGPT — [Stripe](https://stripe.com/newsroom/news/stripe-openai-instant-checkout); [OpenAI](https://openai.com/index/buy-it-in-chatgpt/)
- Google lanzó el Universal Commerce Protocol (UCP) en NRF (ene-2026) con Etsy, Shopify, Target, Wayfair, Walmart; Stripe+Microsoft lanzaron Copilot Checkout (ene-2026) — [Forrester](https://www.forrester.com/blogs/agentic-payments-in-b2c-commerce-where-we-are-now/)
- Septiembre 2026: Meta lanzó su agente Muse con Link de Stripe (1M+ comercios); Stripe hizo "agent-ready" todas sus páginas de checkout alojadas (7,8M+ empresas); Shopify activó el checkout para agentes por defecto — [FinTech Weekly, oct-2026](https://www.fintechweekly.com/magazine/articles/agentic-commerce-launch-month-liability-risk-2026)
- Visa "Agentic Ready" (nov-2026): Adyen, Checkout.com, Fiserv, Global Payments, PayPal, Stripe, dLocal, Getnet y 140+ participantes — [Visa](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.22986.html)
- AWS AgentCore payments (dic-2026): checkout dentro del chat con Stripe, PayPal y Amazon Pay — [AWS](https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay/)
- Según Rye, OpenAI redujo luego el checkout nativo en ChatGPT y pasó a compras vía apps de minoristas (Instacart, Target) después de que solo ~12 comercios salieran en vivo — [Rye](https://rye.com/blog/agentic-commerce-startups) (afirmación de un actor interesado; no verificada en otra fuente)

### Inferences
- El "conector universal" puro (comprar en cualquier tienda sin que la tienda se integre) no logró ser un negocio independiente grande: Rye terminó dentro de una empresa de incentivos. El conector "del lado del comercio" (Firmly) sí atrae capital estratégico de pagos (J.P. Morgan, Mastercard).
- La idea "conector entre agentes y vendedores" ya existe en EE.UU. para minoristas B2C; la diferencia tendría que venir del tipo de vendedor (mayorista/distribuidor) y del mercado (LatAm), no del concepto.

### Gaps
- No encontré fuentes verificables sobre financiamiento de Henry Labs, Payman, Crossmint (para agentes), Spangle, Daydream, Onton, Bluefish de compras ni sobre las APIs agénticas de Klarna dentro del límite de búsquedas; no se incluyen datos sobre ellos.
- Precio del acuerdo Jolly–Rye: no divulgado.

## 2. Agregadores de catálogos y feeds para agentes

### Takeaway
Los gestores de feeds tradicionales (Feedonomics, Productsup, Rithum, Lengow, Salsify, Syndigo, Akeneo) ya envían catálogos a ChatGPT, Perplexity, Gemini y Copilot; Shopify abrió su Catalog a comercios que no usan Shopify. Aparecieron startups de "catálogo universal" (Channel3, Catalog, Swap Commerce). Ninguna de las fuentes muestra foco en catálogos mayoristas (B2B) ni en LatAm.

### Cited Findings
- Feedonomics (filial de Commerce.com/BigCommerce): "envía feeds a ChatGPT, Perplexity, Gemini, Copilot" con enriquecimiento por IA — [Feedonomics](https://feedonomics.com/product/agentic-commerce/); lanzó "Agentic Catalog Exports"; Dell sindicó 7.000 productos a ChatGPT — [Dealroom news](https://app.dealroom.co/news/feed/dell-syndicates-7-000-products-to-chatgpt-using-feedonomics-new-agentic-commerce-tool)
- Productsup: integración directa con ChatGPT y sindicación a Perplexity, Gemini y Copilot; mantiene un "tracker" de noticias del sector y reporta que OpenAI agregó anuncios basados en feed de productos dentro de ChatGPT — [Productsup](https://www.productsup.com/agentic-commerce-tracker/); [Productsup ChatGPT](https://www.productsup.com/featured-integrations/chatgpt/)
- OpenAI publica un esquema propio de feed de productos (campos obligatorios, variantes, envío, devoluciones) — [OpenAI developers](https://developers.openai.com/commerce/specs/file-upload/products); Lengow (Francia) también lo soporta — [Lengow](https://www.lengow.com/get-to-know-more/chatgpt-product-feed)
- Rithum (ex ChannelAdvisor) se posiciona con "la IA empieza por tu feed de productos" — [Rithum](https://www.rithum.com/resources/path-to-purchase-ai-commerce-era/)
- Salsify y Syndigo lanzaron integraciones "OpenAI Connect"; Syndigo publica datos compatibles con ACP sobre una red de 3.500+ minoristas; Akeneo se asoció con la Agentic Commerce Suite de Stripe y lanzó un servidor MCP — [Rye](https://rye.com/blog/agentic-commerce-startups)
- Shopify: Catalog API, Universal Cart y Checkout Kit; "Agentic Storefronts" permiten activar ChatGPT, Perplexity y Copilot desde un solo panel; su nuevo plan "Agentic" abre el Catalog a comercios que no son de Shopify — [Rye](https://rye.com/blog/agentic-commerce-startups)
- commercetools lanzó "Agent Gateway"; SAP presentó un agente de optimización de catálogo (10M+ ítems) en NRF 2026; Adobe Commerce soporta UCP y ACP — [Rye](https://rye.com/blog/agentic-commerce-startups)
- Channel3 (YC S25): seed de US$6M (dic-2025, Matrix); base de datos conectada de "todos los productos de internet", 50M+ productos; neutral respecto de la tienda; los comercios sincronizan su catálogo y Channel3 lo limpia y estructura; incluye infraestructura de afiliados para atribución — [SiliconANGLE](https://siliconangle.com/2025/12/10/channel3-raises-6m-make-every-single-product-sold-web-discoverable-ai-agents/); [PR Newswire](https://www.prnewswire.com/news-releases/channel3-secures-6m-seed-funding-to-build-the-infrastructure-behind-agentic-commerce-302637193.html)
- Catalog (getcatalog.ai): seed de US$3M (mar-2026) para catálogos legibles por agentes; Swap Commerce: Serie C de US$100M (ene-2026, ICONIQ) — [New Market Pitch](https://newmarketpitch.com/blogs/news/agentic-commerce-funding-trends)
- ReFiBuy (fundada por Scot Wingo, creador de ChannelAdvisor): seed de US$13,6M; plataforma de "Agentic Commerce Optimization" — [ReFiBuy](https://refibuy.ai/articles/refibuy-raises-13.6m-oversubscribed-seed-round-to-accelerate-agentic-commerce); [Hypepotamus](https://www.hypepotamus.com/refibuy-seed-round-agentic-commerce-optimization/)
- Dos modelos de datos: "opt-in" (el comercio empuja datos; cubre grandes marcas) vs "universal" (el agente extrae de cualquier tienda; cubre la cola larga) — [Rye](https://rye.com/blog/agentic-commerce-startups)

### Inferences
- El feed de productos se volvió el "pasaporte" para aparecer en agentes; quien ya gestiona el catálogo del comercio (ERP, PIM, feed manager) tiene ventaja natural para ser el conector.
- Para un distribuidor que ya tiene catálogo, precios por lista y stock en su propio sistema, publicar un feed/servidor MCP propio es técnicamente accesible; lo difícil es que los agentes lo descubran.

### Gaps
- No verifiqué movimientos concretos de Google Shopping Graph, Channable ni de los pools de datos GS1 hacia feeds para agentes (no aparecieron en las búsquedas).
- No hay datos públicos de precios de Feedonomics/Productsup para el canal IA.

## 3. Herramientas de "preparación para agentes" / GEO (visibilidad en ChatGPT, Gemini, Perplexity)

### Takeaway
Es el segmento más financiado y con más ingresos de toda la capa del medio: Profound vale US$1.800M y ya hubo dos compras (Scrunch por Sitecore, XFunnel por HubSpot). Es SaaS por suscripción orientado a marketing de grandes marcas; empieza a girar hacia comercio (fichas de producto, agentes de compra).

### Cited Findings
- Profound (Nueva York): Serie D de US$180M a valuación de US$1.800M (15/09/2026), liderada por Sequoia y Kleiner Perkins; total ~US$335M; 7 meses antes, Serie C de US$96M a US$1.000M; 1.000+ clientes empresariales; licencia conversaciones reales de paneles de consumidores con doble opt-in — [Dealroom](https://dealroom.co/charts/generative-engine-optimization-startups); [guptadeepak.com](https://guptadeepak.com/geo-compass/guides/geo-tooling-market-2026/); [Plate Lunch Collective](https://www.platelunchcollective.com/research/aeo-monitoring-tools)
- Profound pasó de ~125 a 517 empleados en 12 meses — [Lil Big Things](https://www.lilbigthings.com/post/fastest-growing-ai-search-visibility-companies)
- Bluefish (Nueva York): Serie B de US$43M (abr-2026; Threshold y NEA), US$68M total; ~10% del Fortune 500 como clientes (dato de la empresa); extendió el monitoreo de compras a Amazon Rufus y Alexa; lanzó "PDP Optimizer" que reescribe títulos y fichas de producto según cómo las describe la IA — [Adweek](https://www.adweek.com/media/11-best-funded-geo-startups-racing-to-win-ai-search/); [Plate Lunch Collective](https://www.platelunchcollective.com/research/aeo-monitoring-tools)
- Peec AI (Berlín): Serie A de US$21M (nov-2025, Singular), ~US$29M total (Adweek dice ~US$40M: discrepancia); superó US$20M de ingresos recurrentes anuales en nov-2026 (US$10M en mayo); 4.000+ clientes en 80+ países; plan inicial ~€89–95/mes — [Peec AI / GlobeNewswire](https://peec.ai/ai-search-geo-statistics); [Adweek](https://www.adweek.com/media/11-best-funded-geo-startups-racing-to-win-ai-search/); [Nick Lafferty](https://nicklafferty.com/blog/best-generative-engine-optimization-tools-2025/)
- Scrunch: US$26M levantados, comprada por Sitecore en junio 2026 por ~US$225M (cifra reportada por Bloomberg, no confirmada por Sitecore); HubSpot compró XFunnel (oct-2025, ~US$30M); Adobe completó la compra de Semrush (abr-2026) — [Dealroom](https://dealroom.co/charts/generative-engine-optimization-startups); [guptadeepak.com](https://guptadeepak.com/geo-compass/guides/geo-tooling-market-2026/)
- Siete startups GEO fundadas desde 2024 levantaron US$472M en total (Profound = US$334,5M) — [Dealroom](https://dealroom.co/charts/generative-engine-optimization-startups); el mercado tiene 100+ herramientas — [guptadeepak.com](https://guptadeepak.com/geo-compass/guides/geo-tooling-market-2026/)
- Otros: BrandLight (Serie A US$30M), Evertune, AthenaHQ, AirOps (~US$63M), Searchable, geoSurge, Goodie — [Plate Lunch Collective](https://www.platelunchcollective.com/research/aeo-monitoring-tools); [New Market Pitch](https://newmarketpitch.com/blogs/news/generative-engine-optimization-top-startups-valuation); [Lil Big Things](https://www.lilbigthings.com/post/fastest-growing-ai-search-visibility-companies)
- Específicos de comercio: Wildcard (YC) da visibilidad por SKU dentro de ChatGPT; Sitefire (YC) GEO; FERMÀT Serie B US$45M — [Rye](https://rye.com/blog/agentic-commerce-startups)

### Inferences
- GEO es hoy el único sub-segmento con ingresos probados a escala (Peec: US$20M ARR en <2 años), porque se vende como suscripción a presupuestos de marketing existentes, sin depender de que los agentes efectivamente compren.
- Está saturado en el segmento marcas/enterprise en inglés; no apareció ninguna herramienta GEO enfocada en mayoristas ni en catálogos B2B.

### Gaps
- No encontré herramientas GEO con foco declarado en LatAm o en español/portugués (Peec tiene clientes en 80+ países pero sin detalle por región).

## 4. Modelos de negocio y tarifas típicas

### Takeaway
Conviven cuatro modelos: comisión por transacción (las plataformas de IA cobran ~4% al comercio en ChatGPT vía Shopify), SaaS por suscripción (GEO, feeds), afiliados/comisión (Channel3, CartAI) y publicidad dentro del agente (OpenAI ya agregó anuncios de feed de productos). Las startups de conexión publican pocos precios.

### Cited Findings
- OpenAI: "los comercios pagan una pequeña comisión sobre compras completadas; es gratis para el usuario" — [OpenAI](https://openai.com/index/buy-it-in-chatgpt/)
- Comerciantes de Shopify pagan 4% sobre ventas hechas con el checkout de ChatGPT (ene-2026) — [PYMNTS](https://www.pymnts.com/commerce/ecommerce/2026/shopify-merchants-to-pay-4percent-fee-on-sales-made-through-chatgpt-checkout/); [Eric Seufert en X](https://x.com/eric_seufert/status/2014799782464598416). Una guía posterior indica que ChatGPT manda al comprador al checkout propio de la tienda y que Shopify "no lista comisión" para Agentic Storefronts — [Veliu](https://veliu.com/en/blog/shopify-agentic-storefronts-guide) (posible cambio de modelo tras el repliegue del checkout nativo; no confirmado)
- Publicidad: OpenAI amplía anuncios en ChatGPT con productos patrocinados basados en feed — [Productsup tracker](https://www.productsup.com/agentic-commerce-tracker/)
- Afiliados: Channel3 incluye infraestructura de afiliados para atribuir ventas (su fundador partió de querer cobrar comisión de afiliado) — [SiliconANGLE](https://siliconangle.com/2025/12/10/channel3-raises-6m-make-every-single-product-sold-web-discoverable-ai-agents/); CartAI se define como "Agentic Commerce as a Service" para publishers y afiliados — [Rye](https://rye.com/blog/agentic-commerce-startups)
- SaaS: Peec desde ~€89/mes; Profound y Bluefish a medida/enterprise — [Nick Lafferty](https://nicklafferty.com/blog/best-generative-engine-optimization-tools-2025/)
- Comparable de agentes de atención: Gorgias cobra US$0,90–1,00 por resolución más suscripción — [Fin AI](https://fin.ai/learn/what-is-agentic-commerce)
- WhatsApp: desde 01/08/2026 Meta cobra por tokens el agente IA nativo de WhatsApp Business (USD 2 por millón de tokens) — [comercioelectronico.lat](https://comercioelectronico.lat/guias/whatsapp-business-tiendas-latam-guia-2026/) (fuente secundaria, no verificada en Meta)

### Inferences
- Para un conector, el cobro por transacción solo funciona si hay volumen de compras agénticas, que hoy es bajo (ver punto 5). El SaaS (visibilidad + publicación de catálogo) da ingreso antes de que el volumen llegue.

### Gaps
- No encontré precios públicos de Rye, Firmly, Henry ni Channel3 (Rye tiene página de precios pero no se leyó).

## 5. Inversión, adquisiciones y riesgos (plataformas, protocolos, bloqueo, fracasos)

### Takeaway
La inversión crece en cantidad de empresas pero con rondas chicas (59% son seed). Los riesgos principales son reales y ya ocurrieron: plataformas que lo hacen solas (Stripe, Shopify, Google, PayPal), checkout nativo de ChatGPT con muy pocos comercios, Amazon bloqueando agentes, y volúmenes de compra todavía mínimos (~3% de transacciones).

### Cited Findings
- 25 empresas financiadas en 2026 (vs 22 y 17 en igual período de 2025 y 2024); sin rondas >US$100M se levantaron al menos US$390M (+16% interanual); 59% de las rondas son seed; solo 3 rondas de US$100M+ — [New Market Pitch](https://newmarketpitch.com/blogs/news/agentic-commerce-funding-trends) (fuente secundaria con metodología propia)
- Otras rondas: Sapiom US$15M seed + US$35M Serie A (2026; controles de qué puede comprar un agente); Omnichat US$10M Serie A (oct-2026; venta conversacional); Ralio US$2,5M; t54 Labs US$5M — [New Market Pitch](https://newmarketpitch.com/blogs/news/agentic-commerce-funding-trends)
- Adquisiciones: Jolly–Rye (sep-2026) — [Jolly](https://jolly.com/employers/newsroom/jolly-to-acquire-rye); Sitecore–Scrunch (~US$225M), HubSpot–XFunnel (~US$30M) — [Dealroom](https://dealroom.co/charts/generative-engine-optimization-startups); Meta compró Manus (dic-2025) — [Rye](https://rye.com/blog/agentic-commerce-startups)
- Según Rye, la capa de habilitación de comercios está "dominada por extensiones de plataformas (Shopify, commercetools, BigCommerce)" más que por startups — [Rye](https://rye.com/blog/agentic-commerce-startups)
- Adopción real: solo 3% de las transacciones de comercios encuestados (UK/EE.UU.) involucra agentes, aunque 89% se prepara (Checkout.com); 59% de las compras asistidas por IA terminan en Amazon; 93% de los comercios cree que el proveedor del agente debe cargar con la pérdida si el agente compra mal; solo 28% ofrecería todo su catálogo a agentes en iguales condiciones — [FinTech Weekly](https://www.fintechweekly.com/magazine/articles/agentic-commerce-launch-month-liability-risk-2026)
- Bloqueo: Amazon demandó a Perplexity (nov-2025) y obtuvo una medida cautelar (mar-2026) contra el agente Comet — [GeekWire](https://www.geekwire.com/2026/judge-blocks-perplexitys-ai-bot-from-shopping-on-amazon-in-early-test-of-agentic-commerce/); [CNBC](https://www.cnbc.com/2026/03/10/amazon-wins-court-order-to-block-perplexitys-ai-shopping-agent.html); el Noveno Circuito falló el 04/08/2026, descrito como una victoria "mucho más estrecha que el titular" para el acceso de agentes — [Health API Guy](https://healthapiguy.substack.com/p/amazon-v-perplexity-agents-are-legalized); Amazon bloquea decenas de agentes incl. ChatGPT — [CNBC](https://www.cnbc.com/2026/03/10/amazon-wins-court-order-to-block-perplexitys-ai-shopping-agent.html); en sep-2026 empezó a bloquear compras del agente Muse de Meta — [FinTech Weekly](https://www.fintechweekly.com/magazine/articles/agentic-commerce-launch-month-liability-risk-2026)
- Protocolos: hay seis (ACP, UCP, AP2, MCP, A2A, Visa TAP) y todos requieren que el comercio se sume; la cola larga de millones de tiendas queda invisible — [Rye](https://rye.com/blog/agentic-commerce-startups)
- Forter registró +50% de fraude con ataques automatizados y un salto enorme de tráfico agéntico al lanzarse ChatGPT Agent — [Rye](https://rye.com/blog/agentic-commerce-startups)

### Inferences
- El riesgo de que "lo haga la plataforma" es el más fuerte para un conector genérico B2C en EE.UU.: Stripe, Shopify, PayPal y Google ya ofrecen "una sola integración para todos los agentes".
- Los protocolos abiertos abaratan la conexión técnica (commoditización); el valor se mueve a tener los comercios conectados y sus datos limpios, y a resolver confianza/responsabilidad.

### Gaps
- No encontré cierres (shutdowns) documentados de startups de esta capa en 2025–2026; el único "final" verificado es la venta de Rye.

## 6. Huecos concretos: mayoristas B2B, LatAm, comercios sin Shopify/ERP heredado, vendedores por WhatsApp, pagos en efectivo o a plazo

### Takeaway
Ninguna de las startups verificadas apunta a mayoristas/distribuidores ni a LatAm; todas trabajan con minoristas B2C en inglés y con tarjeta. El B2B es donde los analistas esperan el mayor volumen (Gartner: US$15 billones intermediados por agentes en 2028), y LatAm muestra tráfico de agentes creciendo rápido con tiendas poco preparadas. Ese cruce (distribuidor B2B + LatAm + WhatsApp + cuenta corriente) aparece vacío en las fuentes revisadas.

### Cited Findings
**B2B / mayoristas**
- Gartner: los agentes intermediarán más de US$15 billones (trillion) de compras B2B para 2028 (pronóstico) — [FinTech Weekly](https://www.fintechweekly.com/magazine/articles/agentic-commerce-launch-month-liability-risk-2026); Mirakl cita a Gartner: 90% de las compras B2B intermediadas por agentes para 2028 — [Mirakl](https://www.mirakl.com/blogs/b2b/preparing-for-agentic-commerce-b2b-practical-readiness-framework/)
- FinTech Weekly concluye que la primera economía de agentes probablemente sea B2B, "software comprando a software con presupuestos y mandatos definidos" — [FinTech Weekly](https://www.fintechweekly.com/magazine/articles/agentic-commerce-launch-month-liability-risk-2026)
- Lo que hay en B2B es contenido de consultoras y plataformas (Deloitte, Mirakl, BigCommerce, Salesforce), no startups conectoras dedicadas — [Deloitte](https://www.deloitte.com/us/en/what-we-do/capabilities/applied-artificial-intelligence/articles/b2b-agentic-commerce.html); [BigCommerce](https://www.bigcommerce.com/blog/agentic-commerce-platforms/); [ImpaqX](https://impaqx.com/insights/articles/agentic-commerce-future-wholesale-distribution)
- Pagos B2B: Ramp usa Visa Intelligent Commerce para automatizar pagos de facturas; Billtrust, HighRadius y Versapay (cuentas por cobrar B2B) se sumaron a Visa Agentic Ready — [Rye](https://rye.com/blog/agentic-commerce-startups); [Visa](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.22986.html)

**América Latina**
- El tráfico generado por IA en e-commerce de LatAm creció 4.700% entre 2024 y 2025 (Signifyd); los pedidos con señales de bot +51% — [VTEX, nov-2026](https://www.vtex.com/es-mx/noticias/agentes-de-ia-los-nuevos-internautas-no-humanos)
- Estudio de Google Cloud sobre 30 e-commerce grandes de LatAm: solo 2 de 14 chatbots de retail mexicano completan una venta; 21 de 30 no dan resultados relevantes en búsqueda semántica; 24 de 30 no cargan en 2,5 s — [VTEX](https://www.vtex.com/es-mx/noticias/agentes-de-ia-los-nuevos-internautas-no-humanos)
- VTEX reporta que MODO (billetera de los bancos argentinos) se integró con ChatGPT para comprar y pagar (sep-2026) — [VTEX, enlace a nota](https://www.vtex.com/es-mx/noticias/agentes-de-ia-los-nuevos-internautas-no-humanos) (no leí la nota completa)
- dLocal (CEO Pedro Arnt) respaldó AP2 de Google como forma de unificar medios de pago fragmentados de mercados emergentes, incluidos métodos locales; dLocal y Getnet están en Visa Agentic Ready — [Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol); [Visa](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.22986.html)
- dLocal soporta en Argentina efectivo (Rapipago, Pago Fácil), QR interoperable, MODO y BNPL — [dLocal docs](https://docs.dlocal.com/docs/argentina)
- Mercado Libre desplegó con Wonderful un agente en WhatsApp para autos usados en México: 99% de conversaciones sin intervención humana — [Mercado Libre](https://news.mercadolibre.com/en/wonderful-and-mercado-libre-deploy-AI-agents-mexico)
- Existe un servidor MCP comunitario que conecta agentes con Mercado Pago (links de pago, reembolsos) — [Glama](https://glama.ai/mcp/servers/ar-agents/ar-agents)
- Plataformas de agentes IA para WhatsApp en LatAm (TecnoChat, Botzila, Chattigo, Aivo, Weni, Botmaker) son de atención/venta conversacional, no conectores con agentes de compra externos — [TecnoChat](https://tecnochat.com/blog/ia/6-plataformas-de-agente-ia-para-whatsapp-en-latam-2026-comparativa-honesta)

**Comercios fuera de Shopify / cola larga**
- Los protocolos requieren opt-in y la "cola larga de millones de tiendas" queda invisible; casi nadie une datos de producto con ejecución de compra en una sola integración — [Rye](https://rye.com/blog/agentic-commerce-startups)

### Inferences
- Huecos con más sentido para un conector nuevo (inferencia propia sobre lo encontrado):
  1. Catálogo mayorista legible por agentes: precios por lista/cliente, mínimos de compra, bultos, stock por depósito, condiciones de pago; nadie lo ofrece como servicio.
  2. Conector desde ERPs/sistemas de facturación locales (no Shopify) hacia ACP/UCP/MCP, en español y portugués.
  3. Pago a plazo/cuenta corriente y efectivo en flujos agénticos: los protocolos están pensados para tarjeta tokenizada; los medios locales (MODO, Mercado Pago, QR, efectivo) entran por terceros como dLocal, pero no para crédito comercial B2B.
  4. Puente WhatsApp ↔ agentes: el vendedor latinoamericano vende por WhatsApp; ningún conector verificado traduce ese canal al mundo de los protocolos.
- Riesgo de estos huecos: el volumen agéntico real en LatAm y en B2B todavía no está medido; puede tardar en llegar, por lo que conviene un modelo que cobre por suscripción/servicio desde el inicio.

### Gaps
- No encontré ninguna startup verificada dedicada a "agentes ↔ mayoristas/distribuidores" ni a "agentes ↔ comercios LatAm"; la ausencia en estas búsquedas no prueba que no exista.
- No hay datos de volumen de compras agénticas en LatAm (solo crecimiento de tráfico).
- No verifiqué movimientos agénticos propios de Mercado Libre/Mercado Pago, Tiendanube/Nuvemshop o VTEX como conectores (más allá de su contenido editorial).
