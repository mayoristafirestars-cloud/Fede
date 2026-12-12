# Pagos, confianza, fraude, identidad y regulación del comercio agéntico (mundial, a diciembre 2026)

Nota de método: investigación hecha el 12-12-2026 con búsqueda web (unas 16 consultas o lecturas de página). Muchas fuentes de 2026 son blogs y agregadores con fechas que no coinciden entre sí; se marca cuando la fuente es secundaria o cuando hay contradicciones. "Anunciado" = comunicado o programa de prueba; "En vivo" = funciona con clientes reales y dinero real.

## 1. Redes de tarjetas (Visa, Mastercard, Amex): qué exigen y en qué estado están, incluida América Latina

### Takeaway
Visa y Mastercard construyeron el "carril" principal: credenciales tokenizadas atadas a un agente concreto, más firma criptográfica del agente (Web Bot Auth) para que el comercio sepa quién llama. A fines de 2026 todo sigue en pilotos o programas de preparación ("Agentic Ready"), sin disponibilidad general anunciada; en América Latina hubo transacciones de prueba en entornos controlados (Argentina, Brasil, Chile, México, Uruguay) en marzo de 2026.

### Cited Findings
- Visa Intelligent Commerce (VIC) se presentó en abril de 2025; abre la red de Visa a desarrolladores de agentes que buscan, recomiendan y pagan por el consumidor — [PYMNTS](https://www.pymnts.com/partnerships/2026/santander-and-visa-launch-latam-agentic-payments-project/)
- VIC emite credenciales tokenizadas ligadas a un agente específico; Mastercard Agent Pay es un marco de confianza que le avisa al banco emisor cuándo interviene un agente y qué se le pidió hacer — [Biometric Update, 9-12-2026](https://www.biometricupdate.com/202612/banks-seek-to-shift-ai-agent-losses-to-consumers-as-regulators-question-authorization)
- Visa publicó el Trusted Agent Protocol (TAP) en octubre de 2025 junto con Cloudflare — [Banking News AI (secundaria)](https://www.bankingnewsai.com/fintech/visa/agentic-commerce)
- TAP de Visa y el marco de tokens agénticos de Mastercard hacen que el agente firme sus pedidos web con Web Bot Auth — [Endertech (secundaria)](https://endertech.com/blog/who-pays-for-fraud-ai-agent-orders)
- **LatAm, Visa:** 12-03-2026, Visa y Santander completaron transacciones agénticas piloto en Argentina, Brasil, Chile, México y Uruguay con VIC; en Brasil el agente compró chocolates, en los otros cuatro países libros. Estado: piloto — [PYMNTS](https://www.pymnts.com/partnerships/2026/santander-and-visa-launch-latam-agentic-payments-project/)
- 10 días antes, Santander y Mastercard reportaron el primer pago agéntico "en vivo" de Europa, en entorno controlado con Agent Pay — [PYMNTS](https://www.pymnts.com/partnerships/2026/santander-and-visa-launch-latam-agentic-payments-project/)
- **LatAm, Mastercard:** en diciembre de 2025 anunció que Agent Pay se lanzaría en América Latina y el Caribe a partir de 2026 — [Mastercard LatAm, dic-2025](https://www.mastercard.com/news/latin-america/en/newsroom/press-releases/pr-en/2025/december/mastercard-unveils-agent-pay-in-latin-america-and-the-caribbean/)
- En marzo de 2026 Mastercard informó transacciones completadas en la región, todas "en entornos controlados" con Agent Pay, y que casi 100% de los emisores de LatAm ya estaban habilitados con su tecnología de tokens agénticos — [Mastercard LatAm, mar-2026](https://www.mastercard.com/news/latin-america/en/newsroom/press-releases/pr-en/2026/march/mastercard-advances-agentic-payments-in-latin-america-and-the-caribbean-with-live-transactions-completed-across-the-region/) (no se pudo abrir la página completa, error 403; dato tomado del resumen de búsqueda)
- Según un análisis de Juspay, las primeras transacciones agénticas autenticadas "en vivo" de Mastercard fueron en Asia (Hong Kong, Tailandia), no en LatAm, y la expansión de Visa en LatAm es "Agentic Ready", no comercio en vivo — [Juspay](https://juspay.io/en-br/blog/agentic-commerce-and-payments-for-brazil-and-latam)
- Visa extendió su programa Agentic Ready de emisores a comercios, PSPs y adquirentes, con más de 140 participantes (noviembre de 2026; fuentes difieren entre 17 y 19 de noviembre); no anuncia disponibilidad general — [OneSafe (secundaria)](https://www.onesafe.io/blog/visa-agentic-ready-140-partners-klarna-adyen-agent-checkout); [Spreedly](https://www.spreedly.com/guides/agentic-payments-landscape-protocols-network-program-psp)
- Un programa latinoamericano de pagos iniciados por agentes reporta más de 55 emisores de 14 mercados integrados; su segunda fase apunta a adquirentes, PSPs y comercios — [Noticias NEO](https://noticiasneo.com/article/234433)
- Visa lanzó Agentic Ready en Brasil con cinco emisores y procesadores en la primera etapa — [Ecosistema Startup](https://ecosistemastartup.com/agentes-de-ia-ya-pagan-solos-brasil-y-visa-lo-hicieron/)
- Visa Intelligent Commerce Connect figura "en piloto con socios seleccionados", sin fecha de disponibilidad general — [Banking News AI (secundaria)](https://www.bankingnewsai.com/fintech/visa/agentic-commerce)
- **Amex:** lanzó el ACE Developer Kit en abril de 2026 para desarrolladores seleccionados (registro de agentes y contexto de carrito aún en desarrollo) y prometió proteger a los titulares ante cargos erróneos hechos por agentes registrados en Amex, sin fecha de vigencia; en octubre de 2026 habría presentado "Intent Intelligence" sin socios nombrados — [Spreedly](https://www.spreedly.com/guides/agentic-payments-landscape-protocols-network-program-psp); [SuperMoney](https://www.supermoney.com/ai-agent-unauthorized-payment-liability)

### Inferences
- Qué le piden a un comercio en la práctica: (a) aceptar tokens de red agénticos vía su PSP/adquirente, (b) reconocer y no bloquear agentes firmados (Web Bot Auth/TAP), (c) conservar la evidencia del pedido (qué pidió el usuario) para disputas. Al agente/desarrollador: registrarse ante la red, firmar sus pedidos y operar con credenciales tokenizadas acotadas.
- En LatAm el uso real es casi nulo: son pruebas de concepto con bancos grandes (Santander). Una distribuidora argentina no necesita hoy nada de esto para operar, pero sí conviene que su PSP esté en la lista "Agentic Ready".

### Gaps
- No encontré los requisitos técnicos oficiales (documentación de desarrollador) de Visa TAP o Mastercard Agent Pay para comercios; no se leyeron directamente.
- No encontré anuncios de Visa o Mastercard específicos de México más allá del piloto regional de Santander.
- No hay cifras públicas de volumen de transacciones agénticas en tarjetas.

## 2. PSPs y billeteras: Stripe, PayPal, Adyen, Checkout.com, Worldpay, Klarna, Affirm, Mercado Pago

### Takeaway
Stripe es el más avanzado (Agentic Commerce Suite + Shared Payment Tokens, en vista previa); el gran tropiezo de 2026 fue que OpenAI redujo su "Instant Checkout" en marzo por baja adopción y poca flexibilidad, y el mercado volvió a "descubrir en la IA, pagar en el sitio del comercio". Mercado Pago no tiene producto agéntico público que haya podido encontrar.

### Cited Findings
- Stripe lanzó el Agentic Commerce Suite (diciembre 2025) para vender a través de agentes con una sola integración — [Stripe Newsroom](https://stripe.com/newsroom/news/agentic-commerce-suite)
- Shared Payment Tokens (SPT): credencial limitada a un vendedor, con tope de monto y vencimiento; el agente recoge los datos de pago pero el vendedor procesa el cobro. Disponibilidad reportada como vista previa en EE.UU., Canadá y 32 países/territorios europeos (fuentes contradictorias sobre si es "single-use" o GA) — [agenticcommerce.report (secundaria)](https://agenticcommerce.report/ai-agent-payment-apis/); [c9group (secundaria)](https://c9group.dev/en/articles/agentic-payments-visa-mastercard-stripe-ai-agents)
- En marzo de 2026 Stripe habría extendido los SPT a tokens de Mastercard Agent Pay y Visa Intelligent Commerce, más Affirm y Klarna — [dupple / nextaipress (secundaria)](https://nextaipress.com/stripe-agentic-commerce-suite-explained/)
- Microsoft Copilot Checkout (enero 2026) correría sobre Stripe ACS, con PayPal y Shopify como socios — [Seresa (secundaria)](https://seresa.io/blog/marketing-pixels-tags/stripe-agentic-commerce-suite-is-the-payment-layer-copilot-checkout-runs-on)
- Stripe Sessions 2026 tuvo sesión dedicada al comercio agéntico — [Stripe Sessions](https://stripe.com/sessions/2026/agentic-commerce-under-the)
- **OpenAI:** el 24-03-2026 OpenAI dijo que la primera versión de Instant Checkout "no ofrecía la flexibilidad" buscada; los comercios ahora pueden usar su propio checkout y OpenAI se concentra en descubrimiento. Estimaciones de comercios que llegaron a estar en vivo: ~12 a ~30. ACP sigue como estándar abierto Apache 2.0, ahora para pocos minoristas grandes — [Rye](https://rye.com/blog/openai-chatgpt-checkout-agentic-commerce); [Growthcentr](https://www.growthcentr.com/how-to-sell-on-chatgpt-in-2026/); [Digital Applied](https://www.digitalapplied.com/blog/ai-agentic-commerce-discover-in-ai-buy-on-site-2026)
- Se reportó (no confirmado por OpenAI) que la conversión de Walmart en Instant Checkout fue tres veces menor que en su propio sitio — [Rye](https://rye.com/blog/openai-chatgpt-checkout-agentic-commerce)
- **PayPal:** en octubre de 2025 anunció adopción de ACP para ChatGPT; su Agent Toolkit permite cobrar pagos de agentes con la configuración PayPal existente; "Agent Ready" y "Store Sync" se despliegan vía alianzas con OpenAI y Google; acceso por formulario — [agentspay / nevermined (secundarias)](https://nevermined.ai/blog/best-platforms-agentic-payments)
- **Adyen + Klarna:** noviembre 2026, Klarna es el primer medio no-tarjeta en "Adyen Agentic"; comercios que ya ofrecen Klarna lo activan sin integración nueva; el comprador confirma cada compra; basado en el "open payment handler" publicado por Klarna — [Morningstar/Business Wire](https://www.morningstar.com/news/business-wire/20261120480359/adyen-merchants-can-now-offer-klarna-in-ai-agent-checkout); [PYMNTS](https://www.pymnts.com/commerce/ecommerce/2026/adyen-taps-klarna-to-enable-agentic-commerce-payment-options-beyond-cards/)
- Adyen se sumó a Visa Agentic Ready para probar tokens agénticos — [Spreedly](https://www.spreedly.com/guides/agentic-payments-landscape-protocols-network-program-psp)
- **Worldpay:** documentación de integración ACP en vivo, socio aprobado de OpenAI Instant Checkout, colabora con Google en UCP; **Checkout.com:** estado poco claro, en listas de socios tempranos de Visa TAP, sin ruta propia de alta — [Spreedly](https://www.spreedly.com/guides/agentic-payments-landscape-protocols-network-program-psp); [Clinkbill (secundaria)](https://clinkbill.com/blog/agentic-commerce-merchant-stack-psp)
- **Affirm:** no encontré lanzamiento agéntico propio salvo su inclusión en SPT de Stripe (secundaria) — ver arriba.
- **Mercado Pago:** no encontré nada específico sobre un agente de compras o producto agéntico de Mercado Pago en 2026 — [búsqueda sin resultados relevantes; ver Ecosistema Startup como contexto](https://ecosistemastartup.com/agentes-de-ia-obligan-a-sector-pagos-a-rehacer-antifraude/)

### Inferences
- La lección de OpenAI 2026 es importante para un intermediario nuevo: el cuello de botella no fue el pago sino los datos de catálogo y la flexibilidad del checkout del comercio. El comercio quiere seguir siendo "dueño" del cliente y del checkout.
- Para mayoristas en LatAm, el PSP relevante (Mercado Pago, bancos locales) todavía no ofrece un carril agéntico; la integración real pasa por API propias y medios locales (transferencia, Pix, cuenta corriente).

### Gaps
- No pude leer la documentación oficial de Stripe sobre países y estado exacto de SPT (fuentes secundarias se contradicen).
- Sin datos oficiales de PayPal sobre volumen o países de "Agent Ready".
- Sin información de Mercado Pago, Ualá, Nubank, dLocal o EBANX sobre producto agéntico.

## 3. Carriles de stablecoins y cripto para agentes: x402, Bridge, Skyfire, Crossmint, Circle

### Takeaway
x402 (Coinbase) es el estándar cripto con más tracción en número de operaciones, pero son micropagos (~USD 0,30 de promedio), con volumen acumulado de apenas ~USD 50 millones y fuerte sospecha de que la mayoría es ruido/pruebas. Es útil para pagar APIs y datos entre máquinas, no para compras mayoristas.

### Cited Findings
- Coinbase: a fines de abril de 2026, ~165 millones de transacciones x402 acumuladas, ~USD 50 millones de volumen y 69.000 agentes activos; promedio ~USD 0,30 por pago — [Eco (secundaria)](https://eco.com/support/en/articles/14839402-x402-protocol-explained); [Spark](https://www.spark.money/research/x402-protocol-ai-agent-payments)
- Chainalysis (octubre 2026): más de 138 millones de transacciones x402 solo en la red Base de Coinbase — [Brave New Coin](https://bravenewcoin.com/insights/coinbases-x402-records-138-5m-transactions-chainalysis-shows-ai-agents-reshaping-crypto-payments); [CoinCentral](https://coincentral.com/ai-agents-gain-ground-as-x402-passes-138-million-transactions214628-2)
- Una cifra de mitad de 2026 habla de 205 millones de transacciones y USD 53 millones, sin fuente primaria clara — [Wikipedia x402](https://en.wikipedia.org/wiki/X402)
- Estimación atribuida a TRM Labs: solo 0,6 % a 7,5 % del volumen x402 sería comercio agéntico genuino (dato vía post de GitHub, tomar con cautela) — [GitHub Ricosworks1](https://github.com/Ricosworks1/blockchain-payment-flow-analysis/releases/tag/deep-dive-138m-ai-agent-payments-x402-oct-2026)
- AWS agregó pagos x402 a sus herramientas de agentes (mayo 2026); x402 pasó a la Linux Foundation bajo una x402 Foundation con Coinbase, Cloudflare y AWS; Google integró x402 en AP2 — [Wikipedia x402](https://en.wikipedia.org/wiki/X402); [TechFlow](https://www.techflowpost.com/en-US/article/34585)

### Inferences
- "Mucho conteo, poco dinero": 165 millones de operaciones por USD 50 millones totales es menos de lo que factura una distribuidora mediana. Es hype en volumen, real como infraestructura de micropagos.
- Para B2B en Argentina las stablecoins (USDC/USDT) ya se usan informalmente para cobros en dólares, pero no encontré evidencia de agentes comprando mercadería mayorista con x402.

### Gaps
- No investigué en esta tanda Stripe/Bridge, Skyfire, Crossmint ni Circle con fuentes propias: sin datos citables de volumen o clientes.
- No hay auditoría independiente de las cifras de x402.

## 4. "Conocé a tu agente" (KYA): identidad y autenticación de agentes

### Takeaway
Se está formando una capa de evidencia en dos niveles: (1) identidad del agente en la web (Cloudflare Web Bot Auth, firmas HTTP, adoptado por Visa TAP y Mastercard) y (2) prueba de lo que el humano autorizó (mandatos firmados de AP2 de Google). Ninguno de los dos resuelve todavía quién paga si algo sale mal.

### Cited Findings
- Web Bot Auth: el agente firma sus pedidos HTTP con clave privada; el comercio o CDN verifica la clave pública, en vez de confiar en IP o "user agent" — [Endertech](https://endertech.com/blog/who-pays-for-fraud-ai-agent-orders); [Prosopo](https://prosopo.io/blog/ai-agent-identity/)
- AP2 (Google, septiembre 2025) usa registros firmados ("mandatos": de intención, de carrito/checkout y de pago) para mostrar qué aprobó el comprador; AP2 deja la resolución de disputas fuera de alcance — [Endertech](https://endertech.com/blog/who-pays-for-fraud-ai-agent-orders); [Rzifi](https://rzifi.com/blog/agentic-commerce-chargebacks-liability/)
- KYA se define como la versión agente del KYC: verificar identidad, alcance permitido y límites de comportamiento antes de transaccionar — [Profitable Media](https://www.profitablemedia.com/agentic-payments/)
- NIST NCCoE publicó el 27-10-2026 diez principios de diseño para identidad de agentes (propuesta); reconoce que la tecnología actual no cumple los diez — [Biometric Update](https://www.biometricupdate.com/202612/banks-seek-to-shift-ai-agent-losses-to-consumers-as-regulators-question-authorization)
- Proof lanzó en septiembre 2026 una credencial digital verificable con identidad IAL2 y protocolo x401 para agentes; sin banco cliente nombrado — [Biometric Update](https://www.biometricupdate.com/202612/banks-seek-to-shift-ai-agent-losses-to-consumers-as-regulators-question-authorization)
- Encuesta RSA (2.551 empresas, 9 países): solo 33,1 % ata más de la mitad de sus agentes a un humano identificable; 78,6 % tarda una hora o más (o no puede) revocar el acceso de un agente — [Biometric Update](https://www.biometricupdate.com/202612/banks-seek-to-shift-ai-agent-losses-to-consumers-as-regulators-question-authorization)
- Google UCP (versión 2025-08-25 según un blog) incluye vinculación de identidad para que el agente compre como cuenta empresa conocida — [UCP Checker](https://ucpchecker.com/blog/ucp-b2b-net-30-step-by-step) (nota: la fecha 2025-08-25 parece inconsistente con el resto; posible error de la fuente)

### Inferences
- Hay al menos cuatro estándares compitiendo (ACP de OpenAI/Stripe, AP2 y UCP de Google, TAP de Visa, x402); un intermediario que traduzca entre ellos y guarde la evidencia (quién, qué autorizó, con qué límites) tiene lugar.
- La mayoría de las empresas no puede revocar rápido un agente: "botón de apagado" y límites por agente son una necesidad concreta.

### Gaps
- No leí directamente el blog de Cloudflare ni la especificación AP2; datos de segunda mano.
- No encontré registros públicos de agentes de Visa/Mastercard consultables (cantidad de agentes registrados).

## 5. Fraude y disputas: contracargos, traslado de responsabilidad, bloqueo de bots (Amazon vs Perplexity)

### Takeaway
No existe todavía una regla de red publicada específica para contracargos de compras hechas por agentes; el supuesto prudente es que el comercio paga. Los bancos de EE.UU. empezaron a pasar la responsabilidad al cliente en sus términos (Wells Fargo, JPMorgan, Citi), mientras Amex promete lo contrario para agentes registrados. En la justicia, la Corte del Noveno Circuito (agosto 2026) dijo que cuando un usuario dirige al agente, quien "accede" es el usuario, debilitando el bloqueo de agentes por parte de comercios como Amazon.

### Cited Findings
- A noviembre 2026, los materiales públicos de Visa, Mastercard y AP2 revisados no fijan una regla de disputa específica para compras de agentes; OpenAI, Google y Shopify dicen que el comercio sigue siendo "merchant of record" — [Endertech](https://endertech.com/blog/who-pays-for-fraud-ai-agent-orders); [Chargeflow](https://www.chargeflow.io/blog/ai-agent-chargeback-liability)
- Wells Fargo: Online Access Agreement vigente desde 24-11-2026 hace al cliente "único responsable" de lo que hagan los agentes que autoriza; JPMorgan Chase modificó en octubre su contrato para responsabilizar al cliente por uso no autorizado de IA; Citi indica que usar agentes puede afectar el reintegro tras un compromiso de cuenta; Bank of America advierte no compartir credenciales pero permite compras con tarjeta por agentes; Morgan Stanley limita agentes externos a solo lectura — [Biometric Update (cita Reuters 7-12-2026)](https://www.biometricupdate.com/202612/banks-seek-to-shift-ai-agent-losses-to-consumers-as-regulators-question-authorization)
- Encuesta ABA/Morning Consult (4.402 adultos EE.UU.): 19 % dice que un agente de IA le pidió claves bancarias o número de tarjeta — [Biometric Update](https://www.biometricupdate.com/202612/banks-seek-to-shift-ai-agent-losses-to-consumers-as-regulators-question-authorization)
- RSA: servicios financieros con 52,1 % de tasa de incidentes con agentes vs 40,7 % general — [Biometric Update](https://www.biometricupdate.com/202612/banks-seek-to-shift-ai-agent-losses-to-consumers-as-regulators-question-authorization)
- Amex (abril 2026) prometió proteger a titulares ante transacciones erróneas de agentes registrados en Amex — [SuperMoney](https://www.supermoney.com/ai-agent-unauthorized-payment-liability)
- Solo 21 % de consumidores le daría al agente permiso de cerrar la compra sin intervención (informe Global Payments) — [Noticias NEO / Ecosistema Startup](https://noticiasneo.com/article/234433)
- **Amazon vs Perplexity (Comet):** 10-03-2026, la jueza Maxine Chesney otorgó medida cautelar a Amazon (prohibió crear cuentas para acceso de agentes y ordenó destruir datos) — [CNBC](https://www.cnbc.com/2026/03/10/amazon-wins-court-order-to-block-perplexitys-ai-shopping-agent.html); [GeekWire](https://www.geekwire.com/2026/judge-blocks-perplexitys-ai-bot-from-shopping-on-amazon-in-early-test-of-agentic-commerce/)
- 04-08-2026, el Noveno Circuito anuló la cautelar: Amazon probablemente no gane por la ley CFAA ni por la ley californiana; cuando el usuario dirige a Comet, quien accede es el usuario, no Perplexity; fallo atado a la arquitectura concreta de Comet — [Troutman Privacy](https://www.troutmanprivacy.com/2026/08/ninth-circuit-holds-human-user-not-developer-of-ai-agent-responsible-for-websites-accessed/); [Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/us-court-overturns-amazon-injunction-135004000.html)
- Según un rastreador, se negó la revisión en pleno el 10-09-2026 y Perplexity pidió desestimar la demanda ampliada el 14-10-2026 (no verificado con segunda fuente) — [AI Lawsuit Tracker](https://ailawsuittracker.com/cases/amazon-com-services-llc-v-perplexity-ai-inc-3-25-cv-09514/)
- La Bundeskartellamt (autoridad de competencia alemana) advirtió sobre agentes de compra — [PPC Land](https://ppc.land/bundeskartellamt-warns-ai-shopping-agents-may-shop-for-their-owners) (contenido no leído en detalle)

### Inferences
- El riesgo hoy se reparte así: comercio = contracargo; banco = intenta pasarlo al cliente; red = ofrece tokens y evidencia pero no regla de responsabilidad; desarrollador del agente = casi nada (salvo Amex con agentes registrados). Quien ofrezca garantía o seguro sobre errores del agente llena un vacío.
- El fallo del Noveno Circuito empuja a los comercios a pasar de "bloquear agentes" a "verificar y cobrar a agentes" (Web Bot Auth, tarifas, catálogos para agentes).

### Gaps
- No hay estadísticas públicas de tasa de contracargos en compras agénticas.
- No verifiqué el estado procesal de Amazon vs Perplexity posterior a octubre 2026.

## 6. Regulación: UE, EE.UU., Reino Unido, Brasil, México, Argentina, India

### Takeaway
En ningún país encontré una ley específica de pagos agénticos vigente a diciembre 2026. Se aplican las reglas generales (autorización del pago, autenticación fuerte, defensa del consumidor, datos personales) y los reguladores están "estudiando". Los movimientos más concretos: PSR europeo (autenticación y fraude), cartas del Congreso de EE.UU. a la CFPB (respuesta 15-12-2026), California revisando los términos bancarios, Banxico advirtiendo riesgo en su Informe de Estabilidad, e India con pilotos UPI y un "Unified Agent Protocol" en preparación.

### Cited Findings
**Unión Europea**
- PSD3/PSR: propuesta de la Comisión del 28-06-2023; acuerdo político provisional el 27-11-2025 — [Norton Rose Fulbright](https://www.nortonrosefulbright.com/en/knowledge/publications/cedd39c6/psd3-and-psr-from-provisional-agreement-to-2026-readiness); [Parlamento Europeo](https://www.europarl.europa.eu/legislative-train/theme-an-economy-that-works-for-people/file-revision-of-eu-rules-on-payment-services)
- El PSR mantiene autenticación fuerte de dos factores, permite dos factores biométricos combinados; proveedores técnicos de autenticación responden si fallan (art. 59); pasar la autenticación no prueba por sí solo que el pagador autorizó (art. 55(2)), clave para pagos de agentes — [Security Boulevard](https://securityboulevard.com/2026/12/psd3-and-the-psr-where-sca-now-reaches-logins-payees-and-new-devices/)
- Las reglas de autenticación, responsabilidad por fraude y monitoreo siguen aplicando cuando el pago se hace "en nombre" del cliente (no hay régimen específico de agente delegado) — [Freshfields](https://www.freshfields.com/en/our-thinking/blogs/risk-and-compliance/psd3-psr-what-the-eus-new-payments-rules-mean-for-your-business-102mrom)
- Una fuente secundaria dice que aplicaría desde el 20-11-2026; no confirmado contra el texto final — [Dotfile (secundaria)](https://www.dotfile.com/resources/psd3-compliance-complete-guide)
- La Ley de IA de la UE fija un marco por riesgo pero no trata directamente la responsabilidad por pagos — [arXiv 2607.00245](https://arxiv.org/pdf/2607.00245)

**Estados Unidos**
- Regulación E: responsabilidad del consumidor por transferencias no autorizadas topeada en USD 50 o USD 500 según rapidez del aviso; ningún contrato puede imponer más — [Biometric Update](https://www.biometricupdate.com/202612/banks-seek-to-shift-ai-agent-losses-to-consumers-as-regulators-question-authorization)
- Darle credenciales a un agente suele contar como autorización, por lo que su compra no sería "no autorizada" aunque exceda lo querido — [SuperMoney](https://www.supermoney.com/ai-agent-unauthorized-payment-liability)
- Consumer Bankers Association: no está claro si autorizar a un agente es autoridad real, implícita o aparente — [CBA White Paper, ene-2026](https://consumerbankers.com/wp-content/uploads/2026/01/CBA-Agentic-Symposium-White-Paper-2026-01v2.pdf)
- Sin guía de la CFPB sobre agentes a principios de noviembre 2026 — [Security Boulevard](https://securityboulevard.com/2026/11/your-ai-agent-bought-the-wrong-thing-who-pays/)
- Sen. Ruben Gallego (2-12-2026) escribió a CFPB, OCC, FDIC y Fed; respuestas al 15-12-2026; pregunta por Reg E, Z, CC y la regla 1033 de datos financieros. Reps. Waters y Pettersen (9-12-2026) pidieron al FSOC tratar riesgos de IA. California (Rohit Chopra, ex director de la CFPB) examina si los nuevos términos bancarios trasladan más de lo legal. Se espera 1 a 2 años para resolver la responsabilidad — [Biometric Update](https://www.biometricupdate.com/202612/banks-seek-to-shift-ai-agent-losses-to-consumers-as-regulators-question-authorization)

**Reino Unido**
- PSD3/PSR no aplican directamente; el Reino Unido tiene sus propias reglas de autenticación fuerte y Confirmation of Payee — [Adyen](https://www.adyen.com/knowledge-hub/psd3)

**Brasil**
- No encontré norma del BCB específica para agentes de IA en Pix; el BC dice estar estudiando IA y computación cuántica — [Finsiders](https://finsidersbrasil.com.br/tecnologia-para-fintechs/bc-estuda-regulacao-para-ia-e-criptografia-quantica/); [Cryptoid](https://cryptoid.com.br/governo-digital-government/banco-central-traca-caminho-cauteloso-para-regulacao-de-ia/)
- El MED (mecanismo de devolución del Pix) no fue pensado para errores de agentes; el gobierno acogió recomendación de crear un marco de responsabilidad para agentes autónomos y un estándar "know your agent"; se menciona el sandbox del BC — [JOTA](https://www.jota.info/opiniao-e-analise/colunas/fronteiras-concorrencia-regulacao/pagamentos-agenticos-e-a-regulacao-de-quem-decide-pelo-pagador)
- Brasil no tiene régimen jurídico específico para responsabilidad en transacciones autónomas de IA — [Finsiders](https://finsidersbrasil.com.br/regulamentacao/avanco-dos-agentes-de-ia-esbarra-na-falta-de-regulamentacao/)
- Jornada Sin Redirección (Pix por Open Finance sin salir de la app) obligatoria desde 06-02-2026 (Resolución BCB 541/2025); con Pix Automático disponible al público desde 22-04-2026 — [Pluggy](https://www.pluggy.ai/blog/open-finance-2026-novidades); [Open Finance Brasil](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/2090642069/v.23.00.00+Pix+Autom+tico+via+hybrid+flow)
- Desde 22-06-2026 el cliente puede compartir saldo y límite de crédito al vincular Pix por aproximación o transferencias automáticas — [Luby (secundaria)](https://finfy.luby.com.br/blog/open-finance-libera-saldo-antes-do-pagamento-o-que-muda-no-pix/)

**México**
- Informe de Estabilidad Financiera de Banxico (junio 2026) dedica un capítulo a riesgos de agentes de IA y recomienda a supervisores (CNBV) actuar; señala a América Latina como la región más expuesta, con 89 % de instituciones reportando incidentes — [dplnews](https://dplnews.com/?p=274827)
- SPEI: más de 7.300 millones de transferencias en 2025 por ~600 billones de pesos — [Cronista México](https://www.cronista.com/mexico/finanzas-economia/pagos-digitales-en-mexico-avanzan-pero-su-adopcion-sigue-rezagada-pese-a-infraestructura-solida-banxico)
- J.P. Morgan Payments ve lejana la adopción masiva; la validación humana seguirá central — [Milenio](https://amp.milenio.com/negocios/morgan-payments-ve-lejana-implementacion-pagos-agenticos)

**Argentina**
- El BCRA actualizó el marco de proveedores de servicios de pago pero no tiene norma específica para pagos agénticos; rigen las generales — [Ecosistema Startup](https://ecosistemastartup.com/agentes-de-ia-obligan-a-sector-pagos-a-rehacer-antifraude/)
- Las finanzas abiertas argentinas aún no tienen estándares técnicos — [Ecosistema Startup](https://ecosistemastartup.com/agentes-de-ia-obligan-a-sector-pagos-a-rehacer-antifraude/)
- La Ley 25.326 de datos personales alcanza los datos que maneja el agente; los proveedores de pago están bajo el BCRA — [Diego Ceredi](https://www.diegoceredi.com/blog/comercio-agentico)
- Argentina fue uno de los cinco países del piloto Visa–Santander (marzo 2026) — [PYMNTS](https://www.pymnts.com/partnerships/2026/santander-and-visa-launch-latam-agentic-payments-project/)

**India**
- Piloto NPCI + Razorpay + OpenAI (09-10-2025): compras en ChatGPT con UPI Circle y Reserve Pay; Axis Bank y Airtel Payments Bank; BigBasket primer comercio; aprobación del usuario en cada pago — [Medianama](https://www.medianama.com/2025/10/223-razorpay-npci-openai-agentic-payments-upi-chagpt/); [Electronic Payments International](https://www.electronicpaymentsinternational.com/news/india-launches-pilot-for-agentic-ai-payments/)
- Febrero 2026: pagos UPI agénticos dentro de Claude con Zomato, Swiggy y Zepto, piloto limitado sobre Reserve Pay — [Appbrew (secundaria)](https://www.appbrew.com/blogs/ai-agents-and-upi)
- UPI Circle permite delegar autoridad de pago a un usuario secundario (incluido un agente); Reserve Pay bloquea fondos para varios débitos, tope reportado ~₹10.000 por hasta 90 días; NPCI prepara un "Unified Agent Protocol" sin fecha pública al 05-11-2026 — [Yahoo Finance (cita Reuters)](https://finance.yahoo.com/technology/ai/articles/india-eyes-ai-driven-upi-084800065.html); [Abstraxn](https://abstraxn.com/blogs/india-agent-trust-layer-upi-mandate-gap)
- Pine Labs lanzó P3P (protocolo agéntico sobre UPI) en junio 2026 — [Merces Atlas (secundaria)](https://atlas.merces.ai/orbit/npci-upi-agentic/)

### Inferences
- India es el modelo más interesante para LatAm: el sistema público de pagos inmediatos (UPI) agrega "delegación con tope y plazo" (Circle + Reserve Pay). El equivalente natural sería Pix Automático/JSR en Brasil y, a futuro, transferencias en Argentina; no encontré nada equivalente anunciado por BCRA.
- Para un negocio argentino, hoy aplican: Ley de Defensa del Consumidor (24.240) en ventas a consumidor final, Ley 25.326 de datos, normas BCRA de PSP; en B2B entre empresas rige el Código Civil y Comercial (mandato/representación).

### Gaps
- No encontré posiciones 2026 de la FCA (Reino Unido), de la FTC ni leyes estatales específicas de EE.UU. sobre agentes de compra (más allá de California revisando términos bancarios).
- No verifiqué la fecha exacta de aplicación del PSR ni obligaciones concretas de la Ley de IA europea para agentes de pago.
- Argentina: no encontré comunicaciones del BCRA sobre agentes, ni sobre "Transferencias 3.0" aplicadas a agentes; no encontré análisis específicos de la Ley 24.240 aplicada a errores de agentes.
- No leí directamente normas del BCB ni de Banxico (solo coberturas de prensa).

## 7. Problemas sin resolver que un intermediario nuevo podría atacar, en especial B2B (crédito, facturas, cuenta corriente, net-30)

### Takeaway
Los protocolos agénticos actuales (ACP, AP2, UCP, x402) están pensados para compras con tarjeta de consumidor; casi no soportan precios por contrato, aprobaciones internas, órdenes de compra, cuenta corriente ni pago a 30/60 días. Ese hueco B2B, más el de "quién garantiza el error del agente", es la oportunidad más clara.

### Cited Findings
- McFadyen no encontró en ACP, UCP, AP2 ni MCP soporte para precios por contrato, jerarquía de cuentas, cadenas de aprobación, órdenes de compra, plazos de pago ni EDI; concluye que un agente externo comprando a crédito todavía no está resuelto — [McFadyen Digital](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- UCP de Google sería el más avanzado: vinculación de identidad (agente compra como cuenta empresa) y extensión "Payment Terms" para pagar contra factura; cotizaciones, órdenes de compra y factura como instrumento siguen como propuestas abiertas — [UCP Checker](https://ucpchecker.com/blog/ucp-b2b-net-30-step-by-step)
- Los vendedores probablemente se encuentren con agentes de compra primero a través de los sistemas de compras (procurement) de sus clientes; Coupa reporta más de 450 clientes con sus agentes en producción — [McFadyen Digital](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Proveedores de plazos de pago ya lo venden: Resolve ofrece 30/45/60 días y adelanta hasta 100 % de la factura (marketing propio) — [Resolve](https://resolvepay.com/)
- PYMNTS plantea que un agente podría adelantar pagos para capturar descuentos por pronto pago cuando el rendimiento supera una tasa objetivo (posibilidad, no realidad) — [PYMNTS](https://www.pymnts.com/news/b2b-payments/2026/agentic-ai-could-make-net-30-obsolete/)
- 78,6 % de empresas tarda una hora o más (o no puede) revocar un agente; solo 33,1 % ata la mayoría de sus agentes a un humano — [Biometric Update](https://www.biometricupdate.com/202612/banks-seek-to-shift-ai-agent-losses-to-consumers-as-regulators-question-authorization)
- Datos de catálogo inconsistentes entre millones de comercios fueron parte del fracaso de Instant Checkout — [Rye](https://rye.com/blog/openai-chatgpt-checkout-agentic-commerce)
- Validación humana seguirá central (JP Morgan Payments, México); "alucinaciones" son la principal barrera para dar autonomía (SAP México) — [Milenio](https://amp.milenio.com/negocios/morgan-payments-ve-lejana-implementacion-pagos-agenticos); [Cronista](https://www.cronista.com/mexico/finanzas-economia/mas-alla-del-spei-evertec-apuesta-a-que-la-ia-masifique-pagos-digitales-en-mexico/)

### Inferences
Problemas abiertos donde un intermediario podría aportar (inferencia propia a partir de lo anterior):
1. **Mandato B2B con límites**: quién de la empresa compradora autorizó al agente, hasta qué monto, qué rubros, qué proveedores; con firma y registro auditable (similar a AP2 pero con aprobaciones internas y orden de compra).
2. **Crédito y cuenta corriente para agentes**: límite de crédito por cliente consultable por API, saldo de cuenta corriente, plazos (30/60 días), cheques/echeqs en Argentina; ningún protocolo grande lo resuelve.
3. **Garantía de error del agente**: cobertura o seguro cuando el agente pide mal (cantidad, producto); hoy el riesgo cae en el comercio o en el cliente.
4. **Catálogo legible por agentes con precios por cliente/lista** y disponibilidad real, en varias monedas e impuestos por país.
5. **Conciliación**: unir pedido del agente, factura electrónica (ARCA, SAT, SEFAZ…), cobro (transferencia, Pix, SPEI, tarjeta) y cuenta corriente.
6. **Rieles locales**: conectar agentes con Pix Automático (Brasil), SPEI (México) y transferencias (Argentina), que las redes de tarjeta no cubren.

### Gaps
- No encontré productos B2B agénticos específicos de Visa Commercial o Mastercard Commercial.
- No encontré datos de adopción de agentes de compra en mayoristas/distribuidoras de LatAm.
- No hay evidencia de proveedores de crédito comercial (BNPL B2B) integrados a protocolos agénticos en LatAm.
