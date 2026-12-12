# Comercio agéntico en América Latina (foco Argentina, Brasil, México) — estado a diciembre de 2026

Notas de investigación (fecha de corte: 12-dic-2026). Marcadores: **[VIVO]** = funcionando con transacciones/usuarios reales; **[PILOTO]** = prueba controlada; **[ANUNCIADO]** = comunicado sin servicio abierto o despliegue gradual; **[ANTERIOR]** = dato de 2025 o antes.
Cobertura de fuentes: buena para Argentina (Mercado Libre, Tiendanube, MODO, belo, Visa/Mastercard) y pagos en Brasil; débil para México (salvo Tiendanube), regulación argentina y plataformas B2B mayoristas. Lo no verificado está en "Gaps".

## 1. Mercado Libre y Mercado Pago: ¿qué hacen con agentes de IA?

### Takeaway
Mercado Libre eligió el modelo "jardín cerrado": desde octubre/diciembre de 2026 **prohíbe** (por términos de uso y robots.txt) que agentes externos (ChatGPT, Claude, Perplexity, Amazon) recorran o compren en su sitio, y construye su propio agente de compras (en prueba en Brasil). La única puerta abierta a agentes externos es el servidor MCP de Mercado Pago, pensado para desarrolladores que integran pagos, no para compradores.

### Cited Findings
- **[VIVO, dic-2026]** El robots.txt de Mercado Libre bloquea en todas las páginas a Amazonbot, PerplexityBot, Perplexity-User, ClaudeBot, Claude-User, GPTBot y ChatGPT-User — [Infobae, 5-dic-2026](https://www.infobae.com/tecno/2026/12/05/mercado-libre-prohibe-a-chatgpt-claude-y-perplexity-entrar-a-su-sitio-para-comprar-por-los-usuarios/)
- El CEO Ariel Szarfsztejn dijo en la presentación de resultados del 3T-2026 que la prioridad es "crear la mejor experiencia de agentes dentro de Mercado Libre" y que no planea ofrecer su inventario a plataformas externas — [Infobae](https://www.infobae.com/tecno/2026/12/05/mercado-libre-prohibe-a-chatgpt-claude-y-perplexity-entrar-a-su-sitio-para-comprar-por-los-usuarios/); [Letra P](https://www.letrap.com.ar/letrae/economia-digital/mercado-libre-bloquea-los-agentes-inteligencia-artificial-que-amenazan-la-crema-su-negocio-n5428746)
- Los términos y condiciones de Mercado Libre Argentina vigentes desde el 15-oct-2026 (cláusula 12) prohíben usar "agentes… incluidos los basados en inteligencia artificial, que actúen de forma autónoma o semiautónoma" sin autorización expresa; la cláusula 7 prevé suspender o inhabilitar la cuenta del infractor. Según La Radio Pública, "semiautónoma" alcanza incluso al agente que arma el carrito y pide confirmación — [Diego Ceredi (blog, resumen con enlaces a T&C)](https://www.diegoceredi.com/blog/pagos-agenticos-argentina-mercado-libre-tiendanube); [T&C Mercado Libre](https://www.mercadolibre.com.ar/ayuda/terminos-y-condiciones-de-uso_991); [La Radio Pública, 8-dic-2026](https://laradiopublica.com.ar/mercado-libre-chatgpt-claude-perplexity-agentes-ia-comprar-terminos-de-uso/)
- En Brasil, Mercado Libre no entrega su catálogo a plataformas externas y prueba un agente de compras propio con parte de sus usuarios **[PILOTO]** — [Infobae citando a StartSe](https://www.infobae.com/tecno/2026/12/05/mercado-libre-prohibe-a-chatgpt-claude-y-perplexity-entrar-a-su-sitio-para-comprar-por-los-usuarios/)
- Mercado Pago publicó un servidor MCP para que asistentes como Claude o ChatGPT se conecten a sus sistemas de pago; está destinado a desarrolladores que integran pagos, no a compradores **[VIVO]** — [Infobae](https://www.infobae.com/tecno/2026/12/05/mercado-libre-prohibe-a-chatgpt-claude-y-perplexity-entrar-a-su-sitio-para-comprar-por-los-usuarios/)
- Mercado Libre también tiene un servidor MCP para desarrolladores/vendedores (integración de publicaciones vía IDEs agénticos) — [Mercado Libre Tech, Medium](https://medium.com/mercadolibre-tech/boosting-store-integration-mcp-and-agentic-ides-for-mercado-libre-listings-6bf616a914f2)
- Mercado Pago sumó un asistente de IA en su app (con "decenas de funciones") — [Diego Ceredi resumiendo iProUP](https://www.diegoceredi.com/blog/pagos-agenticos-argentina-mercado-libre-tiendanube); nota original [iProUP, 12-ago-2026](https://www.iproup.com/finanzas/70397-mercado-libre-tiendanube-y-tarjetas-ya-prueban-compras-agenticas-en-argentina) (el cuerpo de iProUP no cargó; solo se verificó título/fecha)
- Explicación de un desarrollador (Maximiliano Firtman) sobre el motivo: los agentes "compran lo mejor para el usuario y no lo mejor para el vendedor", lo que amenaza el negocio de publicidad y priorización de Mercado Libre — [Infobae citando a Letra E](https://www.infobae.com/tecno/2026/12/05/mercado-libre-prohibe-a-chatgpt-claude-y-perplexity-entrar-a-su-sitio-para-comprar-por-los-usuarios/)
- Amazon sigue la misma estrategia: bloqueó a Muse (Meta) y Grok en sept-2026, limita a agentes de OpenAI/Anthropic/Perplexity/Google y demandó a Perplexity por Comet — [Infobae](https://www.infobae.com/tecno/2026/12/05/mercado-libre-prohibe-a-chatgpt-claude-y-perplexity-entrar-a-su-sitio-para-comprar-por-los-usuarios/)

### Inferences
- Los grandes marketplaces de la región no van a ser "proveedores" de agentes externos: quieren ser el agente. Esto deja un espacio para que vendedores y mayoristas que **no** quieren depender solo de Mercado Libre tengan su propio catálogo legible por agentes (vía UCP/MCP) fuera del marketplace.
- Para un vendedor que también vende en Mercado Libre, el canal agéntico externo tendrá que salir de su propio catálogo/sistema, no de Mercado Libre.

### Gaps
- No se encontró ningún acuerdo público Mercado Libre–OpenAI o Mercado Libre–Google para compras agénticas (sí existe uso de Google Vertex AI Search, ver [Google Cloud video](https://www.facebook.com/googlecloud/videos/mercado-libres-next-big-thing-vertex-ai-search-hear-how-vertex-ai-search-helps-m/2732697933582550/), sin fecha verificada).
- No se verificó el detalle técnico del servidor MCP de Mercado Pago (herramientas expuestas, fecha de lanzamiento) en documentación oficial.
- Nombre, alcance y fecha del agente de compras propio de Mercado Libre: sin fuente primaria.

## 2. Plataformas de e-commerce: Tiendanube/Nuvemshop, VTEX y otros

### Takeaway
Tiendanube es el actor latinoamericano más avanzado y abierto: en diciembre de 2026 empezó a conectar sus ~180.000 tiendas a asistentes de IA vía **Universal Commerce Protocol (UCP)** en Argentina, Brasil, México, Colombia y Chile (despliegue gradual; el pago sigue en la tienda). VTEX se posiciona para grandes marcas y B2B con soporte UCP y control de qué agentes entran. Los números de ventas agénticas son aún muy chicos (0,25%–0,58% de órdenes) pero crecen rápido y con mejor ticket.

### Cited Findings
- **[ANUNCIADO/despliegue gradual, 1-dic-2026, México]** Tiendanube empezó a habilitar la conexión directa entre sus tiendas y asistentes de IA: consultan inventario en tiempo real, calculan envíos y arman carritos; en la primera fase el pago se completa en la tienda; sin costo ni configuración; las ventas aparecen como "Agentic" en el panel — [PR Newswire, Tiendanube, 1-dic-2026](https://www.prnewswire.com/mx/comunicados-de-prensa/tiendanube-abre-sus-tiendas-a-las-compras-hechas-por-asistentes-de-ia-en-mexico-302954182.html)
- La integración se basa en UCP, cuyo consejo técnico incluye a Google, Amazon, Meta, Microsoft, Salesforce y Stripe — [PR Newswire, Tiendanube](https://www.prnewswire.com/mx/comunicados-de-prensa/tiendanube-abre-sus-tiendas-a-las-compras-hechas-por-asistentes-de-ia-en-mexico-302954182.html)
- México: pedidos intermediados por asistentes pasaron de 135 (1S-2025) a 902 (1S-2026), ×6,7; en octubre de 2026 fueron 0,58% de las órdenes (vs 0,21% un año antes); ticket promedio 16% superior (MXN 1.936 vs 1.672) — [PR Newswire, Tiendanube](https://www.prnewswire.com/mx/comunicados-de-prensa/tiendanube-abre-sus-tiendas-a-las-compras-hechas-por-asistentes-de-ia-en-mexico-302954182.html)
- Visitas de agentes de IA a tiendas Tiendanube en LatAm: de 42 mil (ene-2025) a más de 1,5 millones de accesos mensuales (oct-2026) — [PR Newswire, Tiendanube](https://www.prnewswire.com/mx/comunicados-de-prensa/tiendanube-abre-sus-tiendas-a-las-compras-hechas-por-asistentes-de-ia-en-mexico-302954182.html)
- **[ANUNCIADO, 9-dic-2026]** La conexión UCP se extiende a más de 180.000 marcas en Argentina, Brasil, México, Colombia y Chile, con despliegue gradual sin fecha por país/tienda — [Mazalán Comunicaciones](https://mazcom.com.ar/es/tiendanube-ucp/); [InfoTecnología, 9-dic-2026](https://www.infotecnologia.info/nota/tiendanube-se-anima-a-lo-que-mercado-libre-no-abre-sus-tiendas-a-los-agentes-de-ia-el-pago-sigue-en-manos-del-usuario); [FashionNetwork](https://pe.fashionnetwork.com/news/Tiendanube-integra-un-protocolo-que-permite-realizar-compras-a-traves-de-asistentes-de-inteligencia-artificial,1892076.html) (vía resumen de [Diego Ceredi](https://www.diegoceredi.com/blog/pagos-agenticos-argentina-mercado-libre-tiendanube))
- Operaciones originadas en asistentes en Tiendanube: ×19 en 2026, USD 10 millones, 0,25% de las ventas; la empresa proyecta ~USD 4.000 millones procesados en LatAm en 2026 (la mitad en Argentina) e invierte ~USD 20 millones/año en IA — [Ámbito, 3-dic-2026](https://www.ambito.com/negocios/tiendanube-invierte-us20-millones-anuales-inteligencia-artificial-y-anticipa-el-futuro-del-comercio-electronico-n6352169)
- Ventas de tiendas Tiendanube originadas en ChatGPT: de ~USD 230.000 (1S-2025) a >USD 2 millones (1S-2026) — dato publicado en contenido patrocinado [Infobae Inhouse, 2-oct-2026](https://www.infobae.com/inhouse/2026/10/02/comercio-agentico-como-la-inteligencia-artificial-esta-cambiando-las-compras-online/) (tratar con cautela: es publicidad)
- Cyber Monday 2026 (Argentina): visitas desde ChatGPT/Gemini/Claude/Perplexity/Copilot se triplicaron (≥30.000 sesiones el primer día), órdenes desde asistentes +180%, conversión ~1,4% vs 1,10% promedio — [iProfesional](https://www.iprofesional.com/tecnologia/468259-como-inteligencia-artificial-esta-cambiando-forma-comprar-cybermonday-2026); órdenes originadas en IA +182% y ticket 68% mayor en los tres días — [Bank Magazine](https://bankmagazine.com.ar/cyber-monday-facturo/)
- Tiendanube ofrece agentes propios: Chat Nube (agente de IA en WhatsApp que atiende, recomienda y cierra ventas) y Lumi (agente para el comerciante que actúa dentro de la tienda) **[VIVO]** — [Tiendanube blog](https://www.tiendanube.com/blog/comercio-agentico/); Chat Nube disponible para cualquier tienda desde julio de 2026 según [Web Booster](https://webbooster.com.co/comercio-agentico-ia-compras/) citando [DPL News](https://dplnews.com/comercio-agentico-tiendanube-mexico-lanza-chat-con-ia-en-whatsapp/)
- Tiendanube anunció (jul-2026) que sus 180 mil tiendas podrán operarse desde Claude — [PR Newswire, Tiendanube](https://www.prnewswire.com/mx/comunicados-de-prensa/en-el-marco-del-dia-nacional-de-la-ia-mexico-enfrenta-una-brecha-mientras-tiendanube-operara-180-mil-tiendas-desde-claude-302826957.html) (solo título verificado)
- Cofundador de Tiendanube Alejandro Vázquez: "Sería irresponsable dejar en manos de la inteligencia artificial las decisiones importantes de un negocio" — [Ámbito](https://www.ambito.com/negocios/tiendanube-invierte-us20-millones-anuales-inteligencia-artificial-y-anticipa-el-futuro-del-comercio-electronico-n6352169)
- VTEX ofrece una solución "Agentic Commerce" para vender en canales de IA, con control de acceso por agente (Muse, ChatGPT, Gemini, agentes no verificados) — [VTEX](https://www.vtex.com/en-us/solutions/business-needs/agentic-commerce)
- VTEX soporta UCP (agentes en Gemini y Google AI Mode descubren productos y hacen pedidos), tiene un MCP para desarrolladores y "AI Workspace" con agentes internos (catálogo, promociones, asignación de pedidos); maneja B2C, B2B y marketplaces — [Kibo Commerce (comparativa, fuente de competidor)](https://www.kibocommerce.com/blog/best-enterprise-ecommerce-platforms-agentic-commerce/). Otra comparativa dice que VTEX no anunció soporte ACP/ChatGPT — [ecomm.design](https://ecomm.design/best-agentic-ai-platforms-for-ecommerce/)
- VTEX (nov-2026) sostiene que el comercio agéntico aún no gana en el checkout y que el valor hoy está en agentes internos (categorías, precios, promociones); recuerda que OpenAI retiró Instant Checkout de ChatGPT en marzo de 2026 y que solo ~30 comercios de Shopify lo habían activado — [VTEX News, 1-nov-2026](https://www.vtex.com/en-us/news/where-agentic-commerce-pays-off-today)

### Inferences
- El estándar que se impone en la región para catálogo → agente es **UCP** (Google y aliados), usado por Tiendanube y VTEX. Un conector regional debería hablar UCP (y MCP) desde el día uno, no un formato propio.
- La fase actual es "el agente arma el carrito, la persona paga en la tienda": el riesgo de pagos autónomos todavía no existe en la práctica.
- Tiendanube cubre bien al minorista D2C, pero no se encontró evidencia de funciones agénticas específicas para venta mayorista B2B (listas de precios por cliente, cuenta corriente, pedidos recurrentes a comercios).

### Gaps
- Magalu, Americanas, Rappi, iFood, Walmart México, Falabella, Coppel: no se encontraron fuentes verificadas en esta sesión sobre iniciativas agénticas a dic-2026.
- Detalle de VTEX B2B agéntico (nombres de producto, clientes LatAm) solo vía comparativas de terceros; falta fuente primaria de VTEX.

## 3. WhatsApp: comercio conversacional y B2B

### Takeaway
WhatsApp es la superficie de compra natural en la región (93% de smartphones en Brasil), y ya hay casos B2B masivos (Yalo con Coca-Cola FEMSA). Pero Meta cerró la API de WhatsApp Business a asistentes de IA "de propósito general" desde el 15-ene-2026: solo se permiten agentes de IA para tareas comerciales concretas (pedidos, atención, reservas), salvo en el EEE y Brasil, donde reguladores forzaron excepciones. Meta además vende su propio agente (Meta Business Agent, cobrado por tokens).

### Cited Findings
- Desde el 15-ene-2026 los términos de WhatsApp Business no permiten a proveedores de modelos de IA distribuir asistentes generales en WhatsApp; Meta aclaró que no afecta a empresas que usan IA para atender a sus clientes — [TechCrunch, 18-oct-2025](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/) **[ANTERIOR: anuncio 2025, vigencia 2026]**
- Brasil ordenó a Meta suspender esa política (ene-2026); también hubo acciones en la UE, Italia y Turquía — [TechCrunch](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/) (enlace interno a nota del 13-ene-2026)
- Los Business Solution Terms modificados el 6-mar-2026 mantienen la prohibición con excepción para el EEE y Brasil; prohíben usar datos de la plataforma para entrenar modelos (salvo ajuste fino exclusivo de la empresa); Meta Business Agent se factura por tokens desde julio de 2026 — [Moment of People](https://www.momentofpeople.com/blog/politica-whatsapp-chatbots-ia) (con enlaces a [Business Solution Terms](https://www.whatsapp.com/legal/business-solution-terms))
- Meta cobra a "AI Providers" que envían mensajes de servicio a usuarios de Brasil (+55) desde el 11-mar-2026 — [Meta for Developers](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ai-providers)
- Los bots estructurados (atención, consultas de pedidos, turnos) siguen permitidos — [Alibaba Cloud guía](https://www.alibabacloud.com/help/en/chatapp/use-cases/whatsapp-ai-policy-2026-guide); [Turn.io](https://learn.turn.io/l/en/article/khmn56xu3a-whats-app-s-2026-ai-policy-explained)
- Muse, el agente de Meta, se lanzó en UE, Brasil y otros mercados — [TechCrunch](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/)
- Yalo: Coca-Cola FEMSA digitalizó más de 1 millón de tiendas vía Yalo, con 600.000 enviando pedidos mensuales por WhatsApp; Yalo opera el agente "Oris"; contratos solo enterprise sin precio público — [Rework (comparativa)](https://resources.rework.com/tools/ai-agents/best-ai-agents-for-whatsapp-2026)
- WhatsApp está instalado en más del 93% de los smartphones de Brasil — [Juspay citando Statista](https://juspay.io/en-br/blog/agentic-commerce-and-payments-for-brazil-and-latam)
- Hay muchos proveedores chicos en español ofreciendo agentes de WhatsApp para distribuidoras (toman pedidos con catálogo, stock y precios reales): Vianta, QuickMayorista, Thikaa, SintonAI, WA Ventas — [Vianta](https://www.vianta.ai/soluciones/ia-para-distribuidoras); [QuickMayorista](https://quickmayorista.com/producto/ia); [Thikaa](https://thikaa.com/solutions/wholesale-distributor?lang=es); [SintonAI](https://sintonai.com/agente-whatsapp-distribuidores); [Lezac WA Ventas](https://lezacconsultoria.com/wa-ventas)

### Inferences
- Para mayoristas, el "agente de pedidos por WhatsApp" ya es un mercado saturado de proveedores chicos; la diferencia no está en el bot sino en estar conectado al sistema real del mayorista (stock, listas de precios por cliente, cuenta corriente, facturación).
- La política de Meta favorece a un software del propio mayorista que use IA para sus clientes (permitido) frente a un agente general de terceros (restringido fuera de Brasil/EEE).

### Gaps
- BEES (AB InBev), Treble, Jelou, Zenvia, Blip: no se verificaron novedades 2026 en esta sesión.
- Cifras de Yalo/FEMSA vienen de una comparativa de terceros, no de fuente primaria; fecha no verificada.

## 4. Pagos: Pix, redes de tarjetas, billeteras

### Takeaway
Las redes de tarjetas ya hicieron pilotos reales en la región (Visa+Santander en 5 países, Mastercard+Banco Nación en Argentina) y Visa amplió "Agentic Ready" a LatAm. En Argentina el primer caso comercial real es **MODO + Frávega dentro de ChatGPT** (sept-2026), con aprobación humana por QR. Brasil tiene la mejor infraestructura (Pix como API, Pix Automático como precedente de pago sin presencia del usuario). En todos los casos vivos, la persona aprueba cada pago.

### Cited Findings
- **[PILOTO, 12-mar-2026]** Santander y Visa completaron las primeras transacciones agénticas controladas de LatAm en Argentina, Brasil, Chile, México y Uruguay con Visa Intelligent Commerce — [Santander](https://www.santander.com/en/press-room/press-releases/2026/03/santander-and-visa-deliver-latin-americas-first-end-to-end-payments-powered-by-ai-agents)
- Visa afirma que más del 70% de los consumidores latinoamericanos ya integró la IA en su recorrido de compra — [Santander citando investigación de Visa](https://www.santander.com/en/press-room/press-releases/2026/03/santander-and-visa-deliver-latin-americas-first-end-to-end-payments-powered-by-ai-agents)
- Las reglas de Visa (edición 18-abr-2026) exigen que un "Agentic Payment Provider" se inscriba en Visa Intelligent Commerce, verifique la identidad del titular y obtenga su reconocimiento de responsabilidad por las acciones del agente; Visa también hizo un piloto B2B de facturas con BILL y Billtrust (oct-2026) — [Banking News AI](https://www.bankingnewsai.com/fintech/visa/agentic-commerce)
- Visa amplió el programa Agentic Ready a LatAm (abril/mayo 2026) — [Visa IR](https://investor.visa.com/news/news-details/2026/Visa-Announces-Global-Expansion-of-Agentic-Ready-Program/default.aspx) (vía [Juspay](https://juspay.io/en-br/blog/agentic-commerce-and-payments-for-brazil-and-latam)); primera fase preparó a 55+ emisores de 14 mercados; en nov-2026 la fase de aceptación sumó en Argentina a Getnet, Fiserv y Payway (en prueba) — [Bank Magazine](https://bankmagazine.com.ar/agentic-ready/); [eBizLatam](https://ebizlatam.com/visa-amplia-agentic-ready-para-comercio-con-ia-en-argentina/)
- **[PILOTO, mar-2026]** Banco Nación fue el primer banco de la región en probar Mastercard Agent Pay, en entorno controlado, con consentimiento por huella o rostro — [Diego Ceredi (resumen)](https://www.diegoceredi.com/blog/pagos-agenticos-argentina-mercado-libre-tiendanube); Mastercard confirma transacciones agénticas en vivo en LatAm con Santander — [Mastercard Developers](https://developer.mastercard.com/merchant-cloud/documentation/tutorials-and-guides/ai-revolution/14/)
- **[VIVO, un solo comercio, 23/24-sep-2026]** MODO (billetera de 30–35 bancos argentinos, 25M+ usuarios, 1M comercios) lanzó "Comercio Agéntico Abierto": buscar, comparar y pagar dentro de ChatGPT; primer y único comercio: Frávega; pago confirmado por la persona escaneando QR; los datos de tarjeta no se comparten con OpenAI; más comercios recién en 2027 — [Infobae, 24-sep-2026](https://www.infobae.com/economia/2026/09/24/cambios-en-el-e-commerce-la-billetera-de-los-bancos-se-integra-con-chatgpt-para-elegir-comprar-y-pagar-un-producto-con-ia/); [Bloomberg Línea](https://www.bloomberglinea.com/latinoamerica/argentina/la-billetera-de-los-bancos-argentinos-se-integra-con-chatgpt-como-seran-las-compras-ia-con-modo/)
- CEO de MODO, Rafael Soto: "No estamos con un objetivo comercial, pero sí de aprendizaje" — [Bloomberg Línea](https://www.bloomberglinea.com/latinoamerica/argentina/la-billetera-de-los-bancos-argentinos-se-integra-con-chatgpt-como-seran-las-compras-ia-con-modo/)
- **[ANUNCIADO/lista de espera, oct-2026]** belo (fintech argentina) lanzó "Agentic Banking" (MCP v1.0): un agente puede operar la cuenta (saldos, cambio de monedas ARS/USD/BRL/cripto, tarjeta) con aprobación humana en cada movimiento; pagos Pix "próximamente" — [belo Agentic](https://agentic.belo.app/); [Más Industrias, 8-oct-2026](https://masindustrias.com.ar/belo-lanza-una-plataforma-para-que-agentes-de-ia-operen-cuentas-financieras/)
- Pix: 54,7% de todas las transacciones financieras de Brasil en 2S-2025; ~79,8 mil millones de transacciones en 2025 (R$35 billones) **[ANTERIOR]** — [Juspay citando BCB/IstoÉ Dinheiro](https://juspay.io/en-br/blog/agentic-commerce-and-payments-for-brazil-and-latam)
- Pix Automático (Resolución BCB 402, vigente desde 16-jun-2025) crea el primer marco de pagos ejecutados sin el usuario presente (parámetros y límites previos, revocación); no es un mecanismo agéntico nativo pero sirve de precedente regulatorio **[ANTERIOR]** — [Juspay](https://juspay.io/en-br/blog/agentic-commerce-and-payments-for-brazil-and-latam)
- Pix se extendió a 8 países adicionales el 3-ago-2026 — [Wikipedia](https://en.wikipedia.org/wiki/Pix_(payment_system)) (fuente secundaria, verificar)
- Juspay: el flujo agéntico más natural en Brasil es WhatsApp + Pix; el cuello de botella no serán los pagos sino la preparación de APIs de comercios, la localización de plataformas de agentes y la confianza — [Juspay, mayo-2026](https://juspay.io/en-br/blog/agentic-commerce-and-payments-for-brazil-and-latam)
- Mastercard + Alchemy presentaron AgentCard (credencial virtual para agentes con topes por comercio/categoría) en sept-2026, sin mención a Argentina — [Diego Ceredi (resumen)](https://www.diegoceredi.com/blog/pagos-agenticos-argentina-mercado-libre-tiendanube)

### Inferences
- Para B2B mayorista, el pago no es el cuello de botella inmediato: la mayoría de las compras mayoristas en Argentina se pagan por transferencia/cuenta corriente. Un conector debe registrar "pedido generado por agente" y dejar el pago al medio habitual (transferencia, QR, link de pago) con aprobación humana, igual que MODO/belo/Tiendanube.
- El patrón regional consolidado en 2026 es "el agente prepara, la persona aprueba". Diseñar con ese supuesto es compatible con las reglas de Visa y con los pilotos bancarios.

### Gaps
- México: SPEI/CoDi/DiMo y pagos agénticos — sin fuentes en esta sesión.
- Argentina: transferencias 3.0 / QR interoperable del BCRA aplicados a agentes — sin fuentes.
- dLocal, EBANX, Ualá, Naranja X: no se verificaron iniciativas agénticas.
- Uso de Pix por agentes de IA: solo análisis de Juspay; no se encontró norma del BCB específica para agentes.

## 5. Uso de ChatGPT/Gemini para compras en LatAm

### Takeaway
El uso de asistentes de IA para descubrir productos crece rápido en la región (tráfico de agentes ×35 en Tiendanube), pero la compra "dentro del chat" es marginal y OpenAI retiró Instant Checkout en marzo de 2026. Hoy el canal es principalmente: el asistente recomienda → la persona compra en la tienda.

### Cited Findings
- OpenAI retiró Instant Checkout de ChatGPT en marzo de 2026; Forrester lo llamó la primera corrección visible del hype; completar la compra dentro del asistente era la función menos usada — [VTEX News](https://www.vtex.com/en-us/news/where-agentic-commerce-pays-off-today)
- Más de 70% de consumidores latinoamericanos integró IA en su recorrido de compra (dato de Visa) — [Santander](https://www.santander.com/en/press-room/press-releases/2026/03/santander-and-visa-deliver-latin-americas-first-end-to-end-payments-powered-by-ai-agents)
- En México, 4 de cada 10 consumidores ya usan IA (según Tiendanube) — [DPL News](https://dplnews.com/tiendanube-las-marcas-deben-aprender-a-venderle-a-la-ia-agentica/) (solo extracto)
- Visitas desde ChatGPT a tiendas Tiendanube ×15 en año y medio (ago-2026) — [Infobae/PR Newswire, 20-ago-2026](https://www.infobae.com/america/agencias/2026/08/20/los-consumidores-ya-le-preguntan-a-chatgpt-que-comprar-openai-abre-la-puerta-a-los-anuncios-y-tiendanube-prepara-a-las-tiendas/)
- La conversión del tráfico desde asistentes supera al promedio (1,4% vs 1,10%, Cyber Monday Argentina) — [iProfesional](https://www.iprofesional.com/tecnologia/468259-como-inteligencia-artificial-esta-cambiando-forma-comprar-cybermonday-2026)

### Inferences
- Para B2B, el valor más cercano es que el catálogo del mayorista sea legible por agentes (para que un comerciante que le pregunta a ChatGPT/Gemini "¿quién me vende X en Santa Rosa?" lo encuentre), más que el checkout autónomo.

### Gaps
- Disponibilidad oficial por país de las funciones de compra de ChatGPT y de Gemini/AI Mode (checkout UCP) en Argentina, Brasil y México: no verificado. La checkout UCP de Google se describía como para comercios de EE.UU. ([gominimal](https://gominimal.ai/blog/agentic-commerce-ai-agents-ecommerce)); no se confirmó expansión a LatAm.

## 6. Regulación (Argentina, Brasil, México) y factura electrónica

### Takeaway
No hay en la región una ley específica de comercio agéntico. Brasil sigue sin aprobar su marco de IA (PL 2338/2023, aprobado por el Senado en dic-2024, aún sin dictamen en Diputados a nov-2026). Lo que hoy regula en la práctica son: términos privados (Mercado Libre, Meta), reglas de redes de tarjetas (Visa) y antitrust (Brasil contra Meta).

### Cited Findings
- PL 2338/2023 (marco legal de IA de Brasil): aprobado en el Senado el 10-dic-2024 **[ANTERIOR]** — [Agência Senado](https://www12.senado.leg.br/noticias/videos/2024/12/marco-da-inteligencia-artificial-e-aprovado-em-plenario-e-vai-a-camara); en la Cámara, en Comisión Especial (presidente Luisa Canziani, relator Aguinaldo Ribeiro), con proyectos anexados hasta nov-2026 y **sin dictamen ni fecha de votación** — [Cámara de Diputados](https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262); [IA Locus, consultado 12-nov-2026](https://ialocus.com.br/blog/post-pl-2338-marco-legal-ia-brasil-2026.html); "sin avance en año electoral" — [Futuro da Saúde](https://futurodasaude.com.br/pl-de-ia-congresso-sem-avanco/)
- Brasil (CADE/regulador) ordenó a Meta suspender la prohibición de chatbots de IA de terceros en WhatsApp (ene-2026) — [TechCrunch](https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/)
- Las reglas de Visa (abr-2026) exigen verificación de identidad y aceptación de responsabilidad del titular por las acciones del agente — [Banking News AI](https://www.bankingnewsai.com/fintech/visa/agentic-commerce)
- Pix Automático (Res. BCB 402) como marco de consentimiento y límites para pagos sin el usuario presente **[ANTERIOR]** — [Juspay](https://juspay.io/en-br/blog/agentic-commerce-and-payments-for-brazil-and-latam)
- Mercado Libre usa sus T&C (oct-2026) para prohibir agentes autónomos o semiautónomos sin autorización — [Diego Ceredi (resumen)](https://www.diegoceredi.com/blog/pagos-agenticos-argentina-mercado-libre-tiendanube)

### Inferences
- Un conector debe guardar evidencia de consentimiento (quién autorizó, límites, qué agente actuó) por si la regulación llega; es barato hacerlo ahora y caro agregarlo después.

### Gaps
- Argentina: BCRA y agentes, Defensa del Consumidor (Ley 24.240) aplicada a compras por agentes, reforma de la Ley 25.326 de datos personales — no verificados en esta sesión.
- México: regulación de IA / CNBV / Banxico sobre pagos agénticos — no verificado.
- Factura electrónica (ARCA, NF-e, CFDI) como fuente de datos B2B para agentes — no se buscaron fuentes; queda pendiente.

## 7. Mayoristas y distribución en Argentina: digitalización y oportunidades

### Takeaway
La digitalización mayorista en Argentina se da sobre todo por WhatsApp, con muchos proveedores chicos de "bot de pedidos". No se encontró una plataforma que conecte el catálogo de distribuidoras pymes a agentes de IA externos (UCP/MCP). Tiendanube y VTEX lo hacen para minoristas/grandes marcas; Mercado Libre lo prohíbe.

### Cited Findings
- Oferta de agentes de WhatsApp para distribuidoras en español (pedidos con stock y precios reales, lectura de remitos, cobranza): Vianta ("listo en 14 días"), QuickMayorista, Thikaa, SintonAI (cuota fija), WA Ventas — [Vianta](https://www.vianta.ai/soluciones/ia-para-distribuidoras); [QuickMayorista](https://quickmayorista.com/producto/ia); [Thikaa](https://thikaa.com/solutions/wholesale-distributor?lang=es); [SintonAI](https://sintonai.com/agente-whatsapp-distribuidores); [Lezac](https://lezacconsultoria.com/wa-ventas)
- Yalo/Coca-Cola FEMSA muestra que el pedido B2B por WhatsApp a escala funciona (1M tiendas, 600 mil con pedidos mensuales) — [Rework](https://resources.rework.com/tools/ai-agents/best-ai-agents-for-whatsapp-2026)
- El e-commerce representaría apenas ~10% del consumo en Argentina — [Letra P (titular)](https://www.letrap.com.ar/letrae/economia-digital/miren-mercado-libre-el-comercio-electronico-vuela-pero-representa-apenas-10-del-consumo-n5425682)

### Inferences
- **Dónde encaja un "conector entre agentes de IA y mayoristas":**
  1. Publicar el catálogo del mayorista (stock, precios por lista/cliente, mínimos de compra, zonas de entrega) en UCP y MCP, para que agentes externos (ChatGPT, Gemini, Claude, agentes de compras de comercios) puedan consultar y armar pedidos — lo que Tiendanube hace para minoristas pero nadie hace para distribuidoras pymes.
  2. Agente propio por WhatsApp (permitido por Meta por ser de tarea concreta) conectado al mismo núcleo.
  3. Pedido generado por agente = borrador que el mayorista o el comprador aprueban (patrón "el agente prepara, la persona decide"), con registro de consentimiento y auditoría.
  4. Pago por medios existentes (transferencia, QR interoperable, link de pago, Pix en Brasil) como adaptadores por país.
- Riesgo: Mercado Libre, Meta y Tiendanube pueden extender su oferta a B2B; la ventaja de un actor local está en la integración profunda con el sistema de gestión y la factura electrónica del mayorista.

### Gaps
- Nivel de digitalización de mayoristas argentinos (datos de CAME/CACE): no se encontraron cifras.
- Plataformas B2B existentes (Mercos en Brasil, "Tiendanube mayorista", otras): no verificadas.

## 8. Startups y financiamiento

### Takeaway
No se encontraron rondas de inversión verificadas para startups latinoamericanas de comercio agéntico en esta sesión. Los movimientos visibles son de grandes actores (Tiendanube, MODO, belo, Visa, Mastercard, bancos).

### Cited Findings
- belo organizó un Buildathon de agentes (28-oct-2026) — [Diego Ceredi (resumen)](https://www.diegoceredi.com/blog/pagos-agenticos-argentina-mercado-libre-tiendanube)
- Tiendanube invierte ~USD 20 millones anuales en IA — [Ámbito](https://www.ambito.com/negocios/tiendanube-invierte-us20-millones-anuales-inteligencia-artificial-y-anticipa-el-futuro-del-comercio-electronico-n6352169)

### Inferences
- El espacio B2B agéntico en LatAm parece poco financiado y fragmentado (muchos proveedores chicos de bots), lo que es oportunidad y también señal de que el mercado aún no está validado.

### Gaps
- Rondas de Yalo, Treble, Jelou u otras en 2026; startups específicas de comercio agéntico en LatAm: sin datos verificados.
