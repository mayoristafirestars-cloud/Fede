# Comercio agéntico a nivel mundial: jugadores, plataformas y tamaño de mercado (al 12-dic-2026)

Notas de investigación. Fecha de corte: 12 de diciembre de 2026. Todo lo anterior a 2026 se marca como [2025]. "LIVE" = funcionando para usuarios; "ANUNCIADO" = prometido o en piloto. Fuente de cada dato al lado. Varias fuentes secundarias son blogs de proveedores de marketing (Presenc, Gladly, Veliu, etc.): se marcan como "secundaria" y conviene preferir la primaria que ellas citan.

---

## 1. OpenAI / ChatGPT (shopping research, Instant Checkout, apps, Wallet)

### Takeaway
OpenAI lanzó compra dentro del chat (Instant Checkout) en sept-2025, la retiró en marzo-2026 por baja conversión y pocos comercios activos, y hoy apuesta a **descubrimiento** (feeds de productos vía ACP, gratis para el comercio) + **apps de minoristas** dentro de ChatGPT (Walmart) + **ChatGPT Wallet** (nov-2026, piloto limitado) que paga en el checkout propio del comercio.

### Cited Findings
- [2025] 29-sep-2025: lanzamiento de Instant Checkout con vendedores de Etsy (EE.UU.) y "más de un millón de comercios Shopify (Glossier, SKIMS, Spanx, Vuori) próximamente"; publica el Agentic Commerce Protocol (ACP) con Stripe. "Merchants pay a small fee on completed purchases" — [OpenAI](https://openai.com/index/buy-it-in-chatgpt/); [CNBC](https://www.cnbc.com/2025/09/29/chatgpt-instant-checkout-etsy-shopify.html)
- La comisión nunca se publicó oficialmente; analistas la estimaron en la zona 1–5% más el costo de Stripe (2,9% + US$0,30) — [Retailgentic, secundaria](https://www.retailgentic.com/p/chatgpt-instant-checkout-deep-dive). Un post de LinkedIn menciona "4% fee on Shopify sales" — [LinkedIn, no verificado](https://www.linkedin.com/posts/juozas_updated-my-agentic-commerce-readiness-tracker-activity-7508512336815738880-itcL).
- Principios de marzo-2026: OpenAI se repliega del checkout nativo; 24-mar-2026 publica el nuevo enfoque "discovery-first": el comercio usa su propio checkout, ACP se usa para feeds — [CNBC](https://www.cnbc.com/2026/03/24/openai-revamps-shopping-experience-in-chatgpt-after-instant-checkout.html); [OpenAI "Powering product discovery"](https://openai.com/index/powering-product-discovery-in-chatgpt/); [Modern Retail "What went wrong"](https://www.modernretail.co/technology/what-went-wrong-with-chatgpts-instant-checkout/)
- Motivos del fracaso: Walmart dijo que los artículos comprados dentro de ChatGPT convertían ~1/3 de lo que convertían los clics hacia walmart.com; solo ~12 a ~30 comercios llegaron a estar activos; problemas con inventario en tiempo real, promociones, fidelidad y retiro en tienda; Etsy tuvo millones de publicaciones disponibles y poco volumen — [Presenc AI, secundaria (cita Modern Retail, DC360)](https://presenc.ai/research/chatgpt-instant-checkout-shutdown-analysis-2026); [MarTech](https://martech.org/walmart-says-chatgpt-checkout-converted-3x-worse-than-its-own-website/); [Forrester citando Wired](https://www.forrester.com/blogs/agentic-payments-in-b2c-commerce-where-we-are-now/)
- Integraciones de feed ACP nombradas en el relanzamiento de marzo: Target, Sephora, Nordstrom, Lowe's, Best Buy, The Home Depot, Wayfair. Apps de marcas dentro de ChatGPT: Walmart, Etsy, Instacart, DoorDash, Expedia, Lowe's — [Presenc AI, secundaria](https://presenc.ai/research/chatgpt-instant-checkout-shutdown-analysis-2026)
- **Cómo se lista un comercio hoy (LIVE):** página oficial para comercios: "Share your product feed"; formulario de solicitud con lista de espera; "If you sell through Shopify or Etsy, your catalog is already integrated, and no additional setup or application is required"; formatos SFTP, API y plataformas de feeds; portal self-service prometido "later this year". **Comisión:** "There are no fees on purchases that start in ChatGPT"; "no fees for purchases made on your site or app". Shopping "currently live for ChatGPT users in the U.S." — [chatgpt.com/merchants (consultada 12-dic-2026)](https://chatgpt.com/merchants/)
- Las apps son opcionales, "best suited for larger merchants" — [chatgpt.com/merchants](https://chatgpt.com/merchants/)
- **ChatGPT Wallet (ANUNCIADO/piloto, 13-nov-2026):** con American Express, Chase, Mastercard y Visa; permite a los agentes "dots" pagar en el checkout existente del comercio; despliegue limitado a suscriptores Pro en EE.UU.; el usuario aprueba cada compra con biometría; credencial tokenizada; no se nombraron comercios participantes. También publicó un "Commerce Partner Playbook" (verificar negocio en ChatGPT, feeds, Web Bot Auth en CDN/firewall, WebMCP); socios de pago Adyen, Checkout.com, Stripe y antifraude Forter, Riskified, Sardine, Signifyd — [Digital Commerce 360](https://www.digitalcommerce360.com/2026/11/16/openai-chatgpt-wallet-for-ai-purchases-through-retailer-checkouts/); [OpenAI](https://openai.com/index/introducing-chatgpt-wallet/); [OpenAI Commerce docs](https://developers.openai.com/commerce)
- Uso: OpenAI dice ~1.200 millones de personas usan ChatGPT por semana (nov-2026) — [Digital Commerce 360](https://www.digitalcommerce360.com/2026/11/16/openai-chatgpt-wallet-for-ai-purchases-through-retailer-checkouts/)
- ACP sigue vivo (Apache 2.0, OpenAI+Stripe); última versión estable fechada 17-abr-2026 agregó carrito, feed, órdenes, autenticación y soporte MCP — [Presenc AI, secundaria](https://presenc.ai/research/chatgpt-instant-checkout-shutdown-analysis-2026); [repo ACP](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol)
- Visa y OpenAI anunciaron colaboración para pagos iniciados por agentes (jun-2026) — [Digital Commerce 360](https://www.digitalcommerce360.com/2026/06/12/visa-openai-agent-led-payments/)

### Inferences
- Para un comercio, hoy ChatGPT funciona como "buscador/vidriera" gratuita, no como canal de venta con comisión. El riesgo/costo está en la calidad del feed, no en fees.
- La lección del retiro: los consumidores prefieren terminar la compra donde está su carrito, su cuenta y su programa de puntos.

### Gaps
- No hay cifra oficial de cuántos comercios tienen feed activo en ChatGPT, ni de volumen de compras originadas en ChatGPT.
- No se confirmó el porcentaje exacto de comisión que cobraba Instant Checkout.

---

## 2. Google (AI Mode, Gemini, agentic checkout, "Let Google Call", Merchant Center, UCP)

### Takeaway
Google es el jugador con la vía de alta más clara para comercios: Merchant Center + Universal Commerce Protocol (UCP). El checkout dentro de AI Mode/Gemini está LIVE en EE.UU. para comercios elegibles y se está expandiendo (YouTube, BigCommerce, más países); Europa "viene".

### Cited Findings
- [2025] 13-nov-2025: en EE.UU. lanza shopping en la app Gemini, "Let Google Call" (Duplex + Gemini llama a tiendas cercanas para preguntar stock, precio y promociones y responde por mail/SMS) y "agentic checkout" (cuando el precio rastreado cae dentro del presupuesto, Google compra en el sitio del comercio con Google Pay, previa confirmación del usuario), con Wayfair, Chewy, Quince y algunos comercios Shopify — [Google blog](https://blog.google/products-and-platforms/products/shopping/agentic-checkout-holiday-ai-shopping/); [TechCrunch](https://techcrunch.com/2025/11/13/google-expands-ai-shopping-with-conversational-search-agentic-checkout-and-an-ai-that-calls-stores-for-you/); [Momentic, secundaria](https://momenticmarketing.com/ai-updates/gemini-in-search-ai-mode-holiday-shopping-2025-11)
- Ene-2026: lanzamiento de UCP, estándar abierto para todo el recorrido (descubrimiento, compra, posventa); primera implementación de referencia: checkout en listados elegibles en AI Mode y Gemini para comercios de EE.UU. — [Google blog](https://blog.google/products/ads-commerce/agentic-commerce-ai-tools-protocol-retailers-platforms/); [Google Developers](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/); [ucp.dev](http://ucp.dev/)
- Cómo se suma un comercio: integrar UCP vía Merchant Center (API, MCP o A2A) para activar un botón de checkout en listados elegibles de AI Mode y Gemini — [Google Merchant Center Help](https://support.google.com/merchants/answer/16837055?hl=en); [Google Developers UCP](https://developers.google.com/merchant/ucp)
- May-2026 (Google Marketing Live): expansión de UCP, "Universal Cart" (guardar productos de varios comercios y pagar con Google Pay o checkout del comercio), futuras reservas de hotel en AI Mode y pedidos de comida en Maps; menciones a Australia, Canadá, Reino Unido — [Search Engine Land](https://searchengineland.com/google-expands-universal-commerce-protocol-and-launches-new-agentic-shopping-tools-478113)
- Sep-2026: Google agrega transferencia de carrito al sitio del comercio y pruebas de flujo; Tapestry (Coach, Kate Spade) vende directo desde Search/AI Mode/Gemini — [Chain Store Age](https://chainstoreage.com/google-upgrades-universal-commerce-protocol-adds-retail-ai-tools)
- Oct-2026 Newegg integra checkout UCP — [Digital Commerce 360](https://www.digitalcommerce360.com/2026/10/12/newegg-adds-google-ucp-checkout-integration/); dic-2026 BigCommerce habilita UCP para comercios elegibles — [TradingView/GlobeNewswire](https://www.tradingview.com/news/tradingview:2beadedd6b63d:0-commerce-enables-google-ai-checkout-for-eligible-bigcommerce-merchants/)
- Dic-2026: checkout UCP disponible en Gemini, AI Mode y listados orgánicos de Search, y se extiende a anuncios de YouTube; los comercios Shopify lo administran en "Sales channels > Agentic > Google AI Mode and Gemini" con opción de exclusión manual — [Search Engine Journal](https://www.searchenginejournal.com/google-expands-ucp-checkout-youtube-ads-ecommerce-platforms/601252/)
- Shopify: el despliegue de Google cubre 3 países (nov-2026) — [ecomm.design, secundaria](https://ecomm.design/best-agentic-ai-platforms-for-ecommerce/)
- Europa: Zalando dice que estará "desde el inicio" cuando Google lance comercio agéntico en Europa (es decir, aún no lanzado allí a nov-2026) — [Vogue Business](https://www.vogue.com/article/is-zalandos-new-ai-agent-a-blueprint-for-the-future-of-retail)

### Inferences
- Merchant Center es el "punto de entrada" más estándar y gratuito para aparecer en IA de Google; para checkout dentro de Google se necesita UCP (directo o vía plataforma: Shopify, BigCommerce).

### Gaps
- No encontré comisión publicada de Google por checkout UCP (no aparece ninguna en las fuentes revisadas; Shopify lista solo costos de procesamiento de pago).
- No encontré cifras 2026 de usuarios de AI Mode/Gemini específicas de shopping.

---

## 3. Amazon (Rufus → Alexa for Shopping, Buy for Me, Alexa+, bloqueo a agentes externos)

### Takeaway
Amazon construye su propio agente (Rufus, rebautizado "Alexa for Shopping" en 2026) y **bloquea agentes externos que no se identifican** (Perplexity Comet, Meta Muse), mientras su propio "Buy for Me" compra en sitios ajenos. En tribunales, la Corte de Apelaciones del 9º Circuito anuló en agosto-2026 la medida cautelar que Amazon había ganado contra Perplexity.

### Cited Findings
- Rufus: usado por 300 millones de clientes en 2025, "nearly $12 billion in incremental annualized sales" (estimación propia de Amazon, reporte Q4-2025, feb-2026); clientes que usan Rufus 60% más propensos a completar compra; Q1-2026: usuarios mensuales +115% interanual, engagement +400% — [Modern Retail](https://www.modernretail.co/technology/amazon-says-its-ai-shopping-assistant-is-gaining-traction-with-rufus-users-up-115/); [Amazon Q4 2025 release (SEC)](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000002/amzn-20251231xex991.htm)
- Rufus pasó a llamarse "Alexa for Shopping" (2026) — [AISell, secundaria](https://aisell.com/article/amazon-rufus-explained-what-it-means-for-sellers-in-2026); [Tinuiti](https://tinuiti.com/blog/amazon/alexa-for-shopping/). Usuarios de Alexa for Shopping tienen ticket 40% mayor que no usuarios — [ClickPost citando CX Dive, secundaria](https://www.clickpost.ai/en-us/blog/agentic-commerce-statistics)
- Buy for Me: agente de Amazon que compra en sitios de otras marcas; Amazon lo llama "experimento" y dice que no cobra comisión; generó quejas de marcas que no querían ser listadas/scrapeadas (ene-2026) — [CNBC](https://www.cnbc.com/2026/01/06/amazons-ai-shopping-tool-sparks-backlash-from-some-online-retailers.html)
- [2025] Nov-2025: Amazon demanda a Perplexity por el navegador Comet (acceso a cuentas de clientes sin identificarse como agente) — [Reuters](https://www.reuters.com/business/retail-consumer/perplexity-receives-legal-threat-amazon-over-agentic-ai-shopping-tool-2025-11-04/)
- 10-mar-2026: jueza federal (N.D. Cal.) otorga medida cautelar a Amazon — [CNBC](https://www.cnbc.com/2026/03/10/amazon-wins-court-order-to-block-perplexitys-ai-shopping-agent.html). 4-ago-2026: el 9º Circuito **anula** la cautelar: Amazon "is unlikely to succeed" en probar que Perplexity "accedió" a sus computadoras en el sentido de la ley CFAA; aclara que Amazon conserva la posibilidad de regular el acceso mediante sus términos de servicio; caso devuelto a primera instancia — [9th Cir. opinión](https://cdn.ca9.uscourts.gov/datastore/opinions/2026/08/04/26-1444.pdf); [CourtListener](https://www.courtlistener.com/docket/72502129/amazoncom-services-llc-v-perplexity-ai-inc/)
- 20/21-sep-2026: Amazon bloquea a Meta Muse ("Continued access by an unauthorized AI agent violates Amazon's Conditions of Use") porque Muse no se identifica y guardaría credenciales — [GeekWire](https://www.geekwire.com/2026/amazon-blocks-metas-muse-ai-assistant-in-new-standoff-over-agentic-shopping/); [CBS News](https://www.cbsnews.com/news/meta-ai-agent-muse-shopping/). Se reportaron luego conversaciones para levantar el bloqueo — [TechCrunch vía Facebook](https://www.facebook.com/techcrunch/posts/amazon-and-meta-reportedly-in-talks-to-lift-blockade-on-ai-agent-muse/1494664145860781/)
- 23-sep-2026: Amazon abre Seller Central a agentes externos identificados; primero un plugin beta de Selling Partner para Claude (Anthropic) — [Idukki, secundaria](https://idukki.io/blog/amazon-blocks-meta-muse-agent-legitimacy)

### Inferences
- La regla de facto que se está imponiendo: el agente que **se identifica** y entra por un canal acordado es aceptado; el que navega disfrazado de humano es bloqueado.

### Gaps
- Estado exacto de Alexa+ como canal de compra y cifras actualizadas de Buy for Me no verificados con fuente primaria.

---

## 4. Otros agentes de consumo: Perplexity, Microsoft, Meta, Anthropic, Apple

### Takeaway
Meta Muse (sept-2026) es el agente de compras de consumo de más rápido crecimiento; Microsoft tiene Copilot Checkout (ene-2026, EE.UU., sin comisión); Perplexity hace compras gratis con PayPal; Anthropic lanzó Claude Duet (oct-2026) con compras vía Shop Pay/Stripe Link. De Apple no se encontró producto agéntico de compras.

### Cited Findings
- **Perplexity** [2025]: 25-nov-2025 relanza compras agénticas gratis para todos los usuarios de EE.UU. con PayPal; >5.000 comercios; el comercio PayPal es merchant of record (maneja atención y devoluciones); antes existía "Buy with Pro" (nov-2024) donde Perplexity intermediaba — [eMarketer](https://www.emarketer.com/content/perplexity-agentic-shopping-relaunch-paypal-black-friday); [Digital Commerce 360](https://www.digitalcommerce360.com/2025/11/19/perplexity-agentic-commerce-experience-to-expand-to-free-users/); [PayPal](https://about.pypl.com/news-details/2025/PayPal-Launches-Agentic-Commerce-Services-to-Power-AI-Driven-Shopping/default.aspx)
- **Microsoft**: 8-ene-2026 Copilot Checkout con Stripe (y PayPal, Shopify); además "Brand Agents" para comercios Shopify — [GeekWire](https://www.geekwire.com/2026/microsoft-launches-copilot-checkout-joining-the-ai-shopping-race-against-amazon-google-and-openai/); [Microsoft Advertising](https://about.ads.microsoft.com/en/blog/post/january-2026/conversations-that-convert-copilot-checkout-and-brand-agents); [Stripe](https://stripe.com/newsroom/news/microsoft-copilot-and-stripe). Alta vía Microsoft Merchant Center con feed compatible UCP, o vía PayPal/Stripe/Shopify; compradores EE.UU., USD; "No commission today; PSP fees apply" — [WisePIM, secundaria](https://wisepim.com/reports/ai-shopping-feed-requirements). Estado tras la fusión de apps Copilot (ago-sep 2026) "no confirmado" — [Autopilot Brand, secundaria](https://www.autopilotbrand.com/resources/ai-shopping-assistants)
- **Meta Muse**: lanzado 8-sep-2026, agente personal que compra, reserva y hace trámites; encabezó las tiendas de apps; Shopify anunció checkout agéntico para Muse con Shop Pay (21-sep) — [CNBC](https://www.cnbc.com/2026/09/21/meta-muse-personal-ai-agent-downloads.html); [Meta](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/); [Idukki, secundaria](https://idukki.io/blog/amazon-blocks-meta-muse-agent-legitimacy). Bancos y minoristas de EE.UU. bloquean agentes como Muse (oct-2026) — [Vogue Business tracker](https://www.vogue.com/story/technology/the-vogue-business-ai-tracker). Prueba virtual de ropa en Muse (24-nov-2026) — [Vogue Business](https://www.vogue.com/story/technology/the-vogue-business-ai-tracker). Expansión de Muse a Europa anunciada 7-dic-2026 — [TipRanks](https://www.tipranks.com/news/article/shopify-stocks-shop-valuation-leaves-no-margin-of-safety). Meta aspiraría a cobrar un porcentaje de las transacciones de Muse — [BigGo resumiendo a Ben Thompson/Stratechery, secundaria](https://finance.biggo.com/news/8f61b1d185119ead)
- **Anthropic/Claude**: 27-oct-2026 "Claude Duet", agente que compra en nombre del consumidor con Shop Pay y Stripe Link, y ayuda a comercios a montar/gestionar tiendas Shopify — [Vogue Business tracker](https://www.vogue.com/story/technology/the-vogue-business-ai-tracker). Square lanzó integraciones con ChatGPT y Claude (jul-2026) — [Digital Commerce 360](https://www.digitalcommerce360.com/2026/07/01/square-agentic-commerce-integrations-chatgpt-claude/). Plugin beta de Amazon Selling Partner para Claude (sep-2026) — [Idukki, secundaria](https://idukki.io/blog/amazon-blocks-meta-muse-agent-legitimacy). Walmart en conversaciones para llevar Sparky a Claude (mar-2026, reporte de prensa) — [Forrester citando The Tech Buzz](https://www.forrester.com/blogs/agentic-payments-in-b2c-commerce-where-we-are-now/)
- Una "estadística" por plataforma (participación de sesiones y compras completadas por agentes: Alexa for Shopping 30,9%, Muse 33,4%, Claude 2,6%…) — [First Page Sage](https://firstpagesage.com/seo-blog/agentic-commerce-statistics/). **Baja confiabilidad**: agencia SEO, sin metodología verificable; no usar como dato duro.

### Inferences
- Los agentes "personales" (Muse, Duet, dots de OpenAI) tienden a pagar con billeteras que ya tienen la tarjeta (Shop Pay, Stripe Link, PayPal, ChatGPT Wallet): los medios de pago se vuelven el carril de confianza.

### Gaps
- **Apple**: no encontré ninguna función de compra agéntica lanzada o anunciada por Apple (Siri/Apple Pay) en las fuentes revisadas.
- Cifras de uso/compras de Muse, Duet y Copilot Checkout: no hay datos oficiales.

---

## 5. Minoristas y plataformas (Walmart, Shopify, Etsy, Target, Instacart, Klarna, eBay, Zalando, Mercado Libre, China)

### Takeaway
Los grandes minoristas prefieren **su propio agente** (Walmart Sparky, Zalando Assistant, Qwen en Taobao, Mercado Libre) y llevarlo dentro de los chats ajenos, en lugar de ceder el checkout. Shopify es la "tubería" que pone a millones de tiendas en todas las IA a la vez, encendido por defecto y sin comisión extra.

### Cited Findings
- **Walmart / Sparky**: 24-mar-2026 app de Walmart con Sparky dentro de ChatGPT (vinculación de cuenta, fidelidad, pagos Walmart), reemplazando Instant Checkout — [Retail Dive](https://www.retaildive.com/news/walmart-sparky-chatgpt-instant-checkout/815647/). Piloto: usuarios de Sparky en ChatGPT convierten ~70% de lo que convierte walmart.com — [Forrester citando The Tech Buzz](https://www.forrester.com/blogs/agentic-payments-in-b2c-commerce-where-we-are-now/). Q1 FY27 (may-2026): Sparky en walmart.com, app y tiendas, español, recompra automática — [Digital Commerce 360](https://www.digitalcommerce360.com/2026/05/22/walmart-sparky-agent-ai-sales-supply-chain/). Sep-2026: Sparky ayuda a hacer checkout y atención al cliente; los modelos de frontera "most often" redirigen (deep-link) a Walmart — [Walmart, transcripción Goldman Sachs](https://corporate.walmart.com/content/dam/corporate/documents/newsroom/events/2026-goldman-sachs-global-retailing-conference/Walmart_Goldman_Sachs_Global_Retailing_2026_Corrected_Transcript.pdf). Walmart apuesta a UCP; formatos publicitarios dentro de Sparky en prueba — [Walmart Connect](https://www.walmartconnect.com/resources/articles/2025/the-next-generation-of-ai-powered-retail-media)
- **Shopify**: Agentic Storefronts anunciado 10-dic-2025 [2025] — [Shopify Winter '26](https://www.shopify.com/news/winter-26-edition-agentic-storefronts); 24-mar-2026 "millions of merchants can sell to ChatGPT users", gestión central para ChatGPT, Copilot, AI Mode y Gemini — [Shopify](https://www.shopify.com/news/agentic-commerce-momentum). Encendido por defecto para tiendas elegibles; cubre también Meta; ChatGPT manda al checkout propio, Copilot/Google/Meta usan checkout directo de Shopify (sin suscripciones, bundles, personalizados, retiro local ni píxeles); plan "Agentic" de US$0/mes para marcas sin tienda online — [Shopify Help](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts); [Veliu, secundaria](https://veliu.com/en/blog/shopify-agentic-storefronts-guide). Sin fees adicionales más allá del procesamiento de pago — [Prepvia, secundaria](https://www.prepvia.com/blogs/agentic-commerce-shopify-inventory-fulfillment)
- Shopify Q3-2026: tráfico IA a tiendas ×2,6 interanual; órdenes originadas en IA ×3,3; compradores IA convierten 64% más que búsqueda orgánica; búsquedas con Shopify Catalog convierten 2× — [PPC Land](https://ppc.land/shopify-revenue-gains-32-to-3-7bn-as-ai-referred-orders-rise-3-3x/); [Retail Dive](https://www.retaildive.com/spons/how-enterprise-brands-are-retooling-commerce-platforms-to-capture-ai-shoppe/873905/). Q1-2026: sesiones referidas por chatbots ×8 interanual — [Shopify](https://www.shopify.com/enterprise/blog/ai-search-insights). BFCM 2026: órdenes desde canales IA ×6,6 vs 2025 — [TipRanks](https://www.tipranks.com/news/article/shopify-stocks-shop-valuation-leaves-no-margin-of-safety). Shopify no publica la base absoluta — [PPC Land](https://ppc.land/shopify-revenue-gains-32-to-3-7bn-as-ai-referred-orders-rise-3-3x/)
- **Etsy**: primer socio de Instant Checkout [2025] (acción +16% el día del anuncio) — [CNBC](https://www.cnbc.com/2025/09/29/chatgpt-instant-checkout-etsy-shopify.html); poco volumen real — [Presenc AI, secundaria](https://presenc.ai/research/chatgpt-instant-checkout-shutdown-analysis-2026); catálogo integrado por defecto en ChatGPT — [chatgpt.com/merchants](https://chatgpt.com/merchants/)
- **Target, Instacart**: Target con feed ACP en ChatGPT; Instacart con app en ChatGPT — [Presenc AI, secundaria](https://presenc.ai/research/chatgpt-instant-checkout-shutdown-analysis-2026)
- **Zalando (Europa)**: 3-nov-2026 lanza "Zalando Extended": su agente comprará en otros comercios (piloto con Westwing; checkout asistido por IA en 2027); 22 millones de clientes usaron Zalando Assistant en 2026 (13 millones en el último trimestre); se dice nº1 destino de moda referido por IA en Europa gracias a GEO; probó anuncios dentro de ChatGPT en Reino Unido — [Reuters](https://www.reuters.com/business/retail-consumer/retailer-zalando-beats-quarterly-sales-expectations-it-taps-ai-agents-2026-11-03/); [Vogue Business](https://www.vogue.com/article/is-zalandos-new-ai-agent-a-blueprint-for-the-future-of-retail)
- **Mercado Libre (LatAm)**: el CEO dice que destina "lots of engineers" a construir agentes y asistente de compras propios por el riesgo de desintermediación; asistente de Mercado Pago resolvió 87% de interacciones sin humano, >9 millones de conversaciones en 4T-2025 — [BNamericas](https://www.bnamericas.com/en/features/mercado-libre-details-ai-strategy-and-next-steps)
- **China / Alibaba**: 15-ene-2026 Qwen App integra Taobao, Taobao Instant Commerce, Alipay, Fliggy, Amap; pagos dentro del chat (en prueba pública) — [Reuters](https://www.reuters.com/world/china/alibaba-upgrades-qwen-app-order-food-book-travel-2026-01-15/); [Alibaba Cloud](https://www.alibabacloud.com/blog/alibaba%E2%80%99s-qwen-app-advances-agentic-ai-strategy-by-turning-core-ecosystem-services-into-executable-ai-capabilities_602801). Ene-2026 Alipay lanza "Agentic Commerce Trust Protocol" con pago instantáneo y autorización delegada — [Forrester](https://www.forrester.com/blogs/agentic-payments-in-b2c-commerce-where-we-are-now/). 11-may-2026 Qwen conectado a todo el catálogo Taobao/Tmall (>4.000 millones de productos), asistente Qwen dentro de Taobao, rastreador de precio que compra solo al llegar al objetivo — [Alibaba Group](https://www.alibabagroup.com/document-1991231293551017984); [Reuters](https://www.reuters.com/world/asia-pacific/alibaba-integrate-qwen-ai-with-taobao-launch-agentic-shopping-source-says-2026-05-10/). Compite con Doubao de ByteDance — [Jing Daily](https://jingdaily.com/posts/alibaba-takes-major-step-to-link-taobao-shopping-to-main-ai-app)
- **Medios de pago**: Visa Intelligent Commerce Connect (abr-2026), Mastercard Agent Connect (sep-2026); piloto B2B Visa+BILL+Billtrust para pago de facturas por agentes (oct-2026) — [Digital Commerce 360](https://www.digitalcommerce360.com/2026/11/16/openai-chatgpt-wallet-for-ai-purchases-through-retailer-checkouts/)

### Inferences
- En China la compra agéntica avanza dentro de ecosistemas cerrados (un mismo grupo tiene IA, marketplace y billetera), lo que evita el conflicto de "agente externo bloqueado" que se ve en EE.UU.

### Gaps
- Klarna, eBay, Rakuten, Coupang, Instacart (cifras), JD.com: no obtuve datos verificados 2026 en esta ronda.
- No hay cifras de ventas atribuibles al canal agéntico de Alibaba.

---

## 6. Tamaño de mercado y proyecciones

### Takeaway
Las proyecciones varían enormemente según qué se cuente ("influido" vs "completado" por un agente). EE.UU. 2030: US$190–385 mil millones (Morgan Stanley, 10–20% del e-commerce) a US$300–500 mil millones (Bain, 15–25%); McKinsey habla de US$0,9–1 billón (EE.UU.) y US$3–5 billones globales de ingresos "orquestados". La realidad de 2026: mucho "influido", muy poco "completado".

### Cited Findings
- **McKinsey** [oct-2025]: a 2030, US$900.000 millones–1 billón (trillion) de ingresos minoristas B2C "orquestados" en EE.UU.; US$3–5 billones globales; basado en datos del US Census y tasas de adopción proyectadas — [McKinsey](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-agentic-commerce-opportunity-how-ai-agents-are-ushering-in-a-new-era-for-consumers-and-merchants); reiterado ene-2026 — [McKinsey "automation curve"](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-automation-curve-in-agentic-commerce)
- **Morgan Stanley** [dic-2025]: US$190–385 mil millones del gasto e-commerce de EE.UU. en 2030 (caso base 10%, optimista 20%); alimentos y bienes de consumo masivo, el mayor motor; ~23% de estadounidenses compró algo vía IA en el último mes — [Morgan Stanley](https://www.morganstanley.com/insights/articles/agentic-commerce-market-impact-outlook)
- **Bain** [dic-2025]: US$300–500 mil millones en EE.UU. en 2030 (15–25% del e-commerce); definición: compras iniciadas, influidas o completadas por agentes de terceros o del minorista, **excluyendo** búsqueda/descubrimiento asistido por IA; 30–45% de consumidores de EE.UU. ya usa IA generativa para investigar productos — [Bain](https://www.bain.com/insights/2030-forecast-how-agentic-ai-will-reshape-us-retail-snap-chart/). Bain may-2026: la IA es hasta 1/4 del tráfico referido de algunos minoristas pero <1% del tráfico total — [Bain vía Gladly](https://www.bain.com/insights/agentic-ai-in-retail-how-autonomous-shopping-redefining-customer-journey/)
- **Juniper Research** (abr-2026): título de su comunicado indica ~US$1,5 billones globales a 2030; describe 2025–2026 como "only pilot deployments" — [Juniper](https://www.juniperresearch.com/press/agentic-commerce-set-to-generate-15-trillion-globally-by-2030-as-payments-infrastructure-leaders-revealed/); [Gladly, secundaria](https://www.gladly.ai/resources/customer-service-reports-guides/leveraging-ai-automation/state-of-agentic-commerce/)
- **BCG**: en Europa las referencias de agentes externos eran <1% de las visitas a fines de 2025, podrían llegar a 5% a fines de 2026 — [BCG](https://www.bcg.com/publications/2026/retailers-win-ai-shopping-agents)
- **Mastercard Europa** (sep-2026): 1 de cada 10 personas usará rutinariamente agentes de IA para comprar y pagar en 2030 — [Mastercard](https://www.mastercard.com/news/europe/en/newsroom/press-releases/en/2026/mastercard-report-predicts-that-one-in-10-people-will-routinely-use-ai-agents-to-shop-and-pay-by-2030/)
- **Salesforce, Cyber Week 2026** (global): IA y agentes influyeron US$77.500 millones de un récord de US$352.400 millones de ventas online (~1 de cada 4 dólares); tráfico referido por IA +93%; quienes interactuaron con el agente de la marca gastaron 54% más; marcas con agente propio crecieron 69% más rápido; ~1/3 de minoristas tiene agente propio. "Influido" ≠ "completado" — [Salesforce](https://www.salesforce.com/news/press-releases/2026/12/03/cyber-week-results-2026/); [CX Dive](https://www.customerexperiencedive.com/news/ai-influenced-nearly-1-in-4-spent-during-cyber-week/876575/). [2025] Holiday 2025: Salesforce midió US$262.000 millones de ventas online globales influidas por IA — [Shop-Eat-Surf](https://shop-eat-surf-outdoor.com/news/record-breaking-results-how-ai-influenced-262-billion-in-online-holiday-sales/615892/)
- **Adobe** (EE.UU.): tráfico IA a sitios de retail +100% en Black Friday 2026 y +91% en Cyber Monday; +127% en la temporada hasta el 25-nov; pronóstico de temporada +130%; ventas online navideñas EE.UU. pronosticadas US$275.100 millones (+6,7%) — [CMSWire](https://www.cmswire.com/digital-experience/who-won-black-friday-conversions-ai-in-a-landslide/); [Digital Commerce 360](https://www.digitalcommerce360.com/2026/11/25/adobe-online-holiday-spending-data/); [Adobe](https://business.adobe.com/resources/holiday-shopping-report). "US$13.100 millones" de ventas de Black Friday vinculadas a tráfico IA (titular NY Post) — [NY Post](https://nypost.com/2026/11/28/us-news/black-friday-sees-13-1-billion-in-online-sales-driven-by-ai-traffic-report/)
- Stripe Link: gasto ×99 desde septiembre (agentes); Ben Thompson critica que se mide solo el checkout — [BigGo resumiendo Stratechery, secundaria](https://finance.biggo.com/news/8f61b1d185119ead)
- Participación de órdenes e-commerce de EE.UU. completadas por agentes en Q3-2026: 0,68% — [ClickPost, secundaria, sin metodología primaria verificada](https://www.clickpost.ai/en-us/blog/agentic-commerce-statistics)
- Informes tipo "Mordor Intelligence" (US$60.430 millones en 2026 para "agentic AI in retail") miden gasto en software, no ventas — [Mordor](https://www.mordorintelligence.com/industry-reports/agentic-artificial-intelligence-in-retail-and-ecommerce-market); no comparables.

### Inferences
- El rango 2030 para EE.UU. (US$190 mil millones a US$1 billón) refleja definiciones distintas: Morgan Stanley y Bain cuentan compras hechas por agentes; McKinsey cuenta ingresos "orquestados" (mucho más amplio). El número "influido" de Salesforce sirve para medir tendencia, no venta del agente.

### Gaps
- No encontré cifras B2B específicas (Gartner/Forrester) de comercio agéntico entre empresas con fuente primaria accesible; solo el piloto Visa-BILL de pagos de facturas.
- eMarketer: hay gráfico citado por Modern Retail/Digiday (nov-2026) pero no obtuve la cifra — [Modern Retail](https://www.modernretail.co/technology/in-graphic-detail-welcome-to-the-agentic-commerce-quarter/).
- Gartner: solo predicción de marketing (60% de marcas usará IA agéntica para interacciones 1 a 1 en 2028) — [Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-01-15-gartner-predicts-60-percent-of-brands-will-use-agentic-ai-to-deliver-streamlined-one-to-one-interactions-by-2028).

---

## 7. Adopción y confianza del consumidor

### Takeaway
Mucha gente usa IA para **investigar** (25–51% según encuesta), muy poca la deja **pagar sola** (~5–9%). Se confía más en el agente del propio comercio que en uno externo.

### Cited Findings
- NIQ: 51% de consumidores de EE.UU. usó al menos una herramienta de IA para comprar en el último mes (sep-2026); 5% usó agentes totalmente autónomos para hacer pedidos (may-2026) — [NIQ sep-2026](https://nielseniq.com/global/en/news-center/2026/majority-of-u-s-consumers-now-use-ai-to-shop-niq-finds/); [NIQ may-2026](https://nielseniq.com/global/en/news-center/2026/42-of-consumers-now-use-ai-tools-to-shop-niq-data-shows/)
- Rango de encuestas de "usa IA para comprar": Capgemini 25% (12 países, ene-2026), Adyen 35%, McKinsey 38% (FR/DE/UK), Adobe 39%, IBM+NRF 45% (23 países), Riskified 73% — [Gladly, recopilación secundaria con enlaces primarios](https://www.gladly.ai/resources/customer-service-reports-guides/leveraging-ai-automation/state-of-agentic-commerce/); [McKinsey Europa](https://www.mckinsey.com/capabilities/quantumblack/our-insights/europes-agentic-commerce-moment-decision-influence-is-here-execution-is-coming); [IBM+NRF](https://newsroom.ibm.com/2026-01-07-ibm-nrf-study-brands-and-retailers-navigate-a-new-reality-as-ai-shapes-consumer-decisions-before-shopping-begins)
- Accenture: 32% dejaría que un agente decida qué comprar (pagando ellos); 9% abierto a compra totalmente autónoma — [Accenture](https://www.accenture.com/gb-en/insights/consulting/talk-my-ai-agent). Spreedly: 64% no permitiría que la IA gaste sin aprobación — [PR Newswire](https://www.prnewswire.com/news-releases/survey-63-of-americans-open-to-letting-ai-choose-brands-for-20-savings-302893826.html). Klaviyo: solo 6% cómodo con que un agente compre por ellos — [CMSWire](https://www.cmswire.com/digital-experience/who-won-black-friday-conversions-ai-in-a-landslide/)
- Bain: los compradores confían 3× más en el agente del sitio del minorista que en uno de terceros para completar transacciones — [Bain](https://www.bain.com/insights/agentic-ai-in-retail-how-autonomous-shopping-redefining-customer-journey/)
- Europa (McKinsey, mar-2026): usos principales: comparar marcas/precios/reseñas 63%, aprender del producto 55%, descubrir 46% — [McKinsey](https://www.mckinsey.com/capabilities/quantumblack/our-insights/europes-agentic-commerce-moment-decision-influence-is-here-execution-is-coming)
- Salesforce: la mayoría abandona un asistente de IA tras 2–3 errores — [DesignRush citando Salesforce](https://news.designrush.com/openai-chatgpt-wallet-ai-agents-cyber-week)

### Inferences
- El "sí" del consumidor hoy es a la IA como asesor, no como comprador autónomo; diseñar para "el humano aprueba el pago" es lo realista 2026-2027.

### Gaps
- Pocas encuestas de América Latina (no encontré datos específicos de Argentina).

---

## 8. Qué reportan los comercios: conversión, visibilidad de pequeños, GEO/AEO

### Takeaway
El tráfico que llega desde IA es chico en volumen (<1% del total) pero convierte mejor que el resto (+31% a +72% según Adobe en distintos períodos). Para comercios chicos, la visibilidad depende de tener el catálogo legible por máquinas (feeds completos, precio/stock al día) y de estar en plataformas que sindican a todas las IA (Shopify Catalog, Merchant Center).

### Cited Findings
- Adobe: tráfico IA convertía 23% peor en Prime Day 2025; 31% mejor en holiday 2025; 54% mejor y 53% más ingreso por visita en may-2026; 40% mejor en Prime Day 2026 — [Adobe Prime Day 2026](https://business.adobe.com/blog/2026-prime-day-insights); [Adobe Q3 report](https://business.adobe.com/resources/sdk/.q3-ai-traffic-trends-report/q3-2026-ai-sourced-traffic-insights.pdf). Black Friday 2026: compradores IA convirtieron 68% mejor; Cyber Monday 72% mejor — [CMSWire](https://www.cmswire.com/digital-experience/who-won-black-friday-conversions-ai-in-a-landslide/)
- 69% dice que es menos probable devolver un artículo comprado con ayuda de IA — [Adobe Q2 2026](https://business.adobe.com/resources/sdk/.2026-q2-ai-traffic-report/q2-2026-adi-ai-sourced-traffic-insights.pdf)
- Shopify: AI convierte 64% más que búsqueda orgánica; Stanley 1913 ×5 órdenes referidas por IA; ILIA casi ×3 — [Retail Dive](https://www.retaildive.com/spons/how-enterprise-brands-are-retooling-commerce-platforms-to-capture-ai-shoppe/873905/); [Shopify agentic holiday 2026](https://www.shopify.com/news/agentic-holiday-2026)
- Solo ~1 de cada 5 comercios estadounidenses que prueban herramientas agénticas tiene ≥80% del catálogo como dato estructurado legible por máquina; casi la mitad mide visitas/transacciones de agentes — [PayPal Agentic Commerce Pulse](https://www.paypal.com/us/brc/article/agentic-commerce-pulse-report-findings)
- Recomendaciones prácticas: feed completo, precios y stock coincidentes con el sitio, reseñas de terceros, medir "share of recommendation" — [Presenc AI, secundaria](https://presenc.ai/research/chatgpt-instant-checkout-shutdown-analysis-2026). Zalando atribuye su liderazgo en referencias de IA a GEO — [Vogue Business](https://www.vogue.com/article/is-zalandos-new-ai-agent-a-blueprint-for-the-future-of-retail)
- Verificación de agentes: Web Bot Auth (firmas) y configurar CDN/firewall/antifraude para no rechazar compras legítimas de agentes — [Digital Commerce 360 sobre playbook de OpenAI](https://www.digitalcommerce360.com/2026/11/16/openai-chatgpt-wallet-for-ai-purchases-through-retailer-checkouts/)
- Minoristas: 85% no usa sistemas multiagente (TCS); 51% de ejecutivos cita falta de expertise (IBM+NRF); ~68% espera desplegar IA agéntica en 12–24 meses (Deloitte) — [TCS](https://www.tcs.com/who-we-are/newsroom/press-release/tcs-global-study-identifies-critical-gaps-ai-adoption-retailers); [IBM+NRF](https://newsroom.ibm.com/2026-01-07-ibm-nrf-study-brands-and-retailers-navigate-a-new-reality-as-ai-shapes-consumer-decisions-before-shopping-begins); [Deloitte](https://www.deloitte.com/global/en/industries/consumer/perspectives/global-retail-industry-outlook.html)

### Inferences
- Para un distribuidor/mayorista, la palanca barata y de largo plazo es tener el catálogo estructurado y exportable a varios formatos (feed ACP de OpenAI, Merchant Center/UCP de Google, Microsoft Merchant Center) mediante adaptadores, sin atarse a uno solo.

### Gaps
- No hay datos de conversión de IA para B2B/mayoristas ni para mercados latinoamericanos.
- Las cifras de Adobe usan bases de comparación distintas en cada reporte; leer como tendencia.
