# Recorrido técnico de una compra hecha por un agente de IA (de la consulta al pedido confirmado) y rutas para obtener catálogos — estado a diciembre de 2026, global

Notas de investigación (fecha de consulta de todas las fuentes: 12-dic-2026 salvo que se indique otra). Cobertura: dos casos — (A) consumidor que busca un producto en varias tiendas; (B) comercio que repone y compara mayoristas (precio por volumen, mínimo de compra, unidades por bulto, precio por cliente, cuenta corriente, plazos de entrega).
Leyenda de estado: **[disponible]** = en producción/documentado públicamente; **[acceso piloto]** = lista de espera o acceso restringido; **[anunciado]** = solo anuncio.

## 1. Identidad del producto entre catálogos (GTIN, MPN+marca, GS1, agrupamiento, coincidencia por ML, variantes, catálogos mayoristas sin GTIN)

### Takeaway
El GTIN sigue siendo la llave principal, pero es opcional en los feeds de agentes (OpenAI) y no existe en gran parte del catálogo mayorista; por eso las plataformas grandes (Shopify Catalog) resuelven la identidad con agrupamiento por LLM priorizando precisión sobre cobertura. Ningún proveedor publicó en las fuentes revisadas una cifra de exactitud verificable. UCP (Google/Shopify) agregó en 2026 un modelo formal de "base de venta" (unidad, escala, incremento) que sirve directamente para bultos y fraccionados.

### Cited Findings
- GS1 ofrece "Verified by GS1" para buscar y verificar GTIN (UPC/EAN), GLN, empresa y SSCC contra los registros GS1; responde si el número está bien formado, si fue emitido por GS1, y si los datos de licencia/producto coinciden con los del consultante; GS1 dice que ese nivel básico "suele alcanzar a muchos marketplaces para validar que un nuevo listado corresponde a datos que ya existen en su catálogo" — [GS1 Verified by GS1](https://www.gs1.org/services/verified-by-gs1)
- La consulta gratuita de Verified by GS1 está limitada a 30 búsquedas por día (GS1 US y GS1 UK) — [GS1 US](https://www.gs1us.org/tools/gs1-company-database-gepir); [GS1 UK](https://www.gs1uk.org/our-services/data-services/verified-by-gs1/search-verified-by-gs1). (El acceso masivo por API es un servicio aparte; no verifiqué precio ni condiciones.)
- En el feed de productos de OpenAI el `gtin` es **opcional**; en Google Merchant el GTIN es obligatorio cuando el fabricante lo asignó — [CommerceClarity, comparación de campos](https://commerceclarity.com/blog/chatgpt-product-feed-required-fields) (fuente secundaria; la especificación oficial está en [OpenAI Product feed schema](https://developers.openai.com/commerce/specs/file-upload/products)).
- Shopify (blog de ingeniería, 17-jun-2026): Shopify Catalog agrupa "miles de millones de listados de millones de tiendas" sin un esquema compartido; asigna a cada grupo un Universal Product Identifier (UPI); usa un LLM con salidas estructuradas para decidir qué atributos definen el producto y cuáles son variantes; empieza agrupando dentro de cada tienda antes de cruzar tiendas; y **prioriza precisión sobre recall** para no unir productos distintos — [Shopify Engineering, "Clustering billions of products for agentic commerce with Catalog API"](https://shopify.engineering/catalog-clustering)
- El Catalog API de Shopify expone el "Global Catalog" para búsqueda entre todos los comerciantes Shopify, y un "Storefront Catalog" limitado a una tienda — [shopify.dev/docs/agents](https://shopify.dev/docs/agents); [Charle Agency (secundaria)](https://www.charleagency.com/articles/shopify-ucp/). Las herramientas que lo envuelven advierten que los resultados "son estimaciones, no un inventario exhaustivo" y que los IDs del Global Catalog no sirven en el Storefront Catalog (son espacios de ID distintos) — [descripción de capacidades Shopify Catalog en el índice Alexandria/Firecrawl, consultado 12-dic-2026](https://shopify.dev/docs/agents) (inferido del contrato de herramienta; confirmar en la doc oficial).
- UCP (versión 2026-08-25): cada ítem tiene una **base de venta** (`quantity_unit` con `unit` —código por defecto `C62` = "unidad"—, `scale` e `increment` opcional). El negocio es la autoridad; la plataforma "DEBERÍA" descubrir la base de venta en el catálogo antes de comprar. **Está prohibida la conversión silenciosa**: si la cantidad pedida está en otra unidad, el negocio convierte visiblemente (con mensaje de advertencia) o rechaza de forma recuperable. El `increment` (granularidad de pedido) permite armar selectores de cantidad; si llega una cantidad fuera del incremento el negocio puede aceptarla, ajustarla al múltiplo (con mensaje) o rechazarla. `item.price` es por una unidad entera de la base de venta; si la base de precio difiere (ej. precio por libra, venta por unidad), debe informarse `unit_price` — [UCP Checkout spec](https://ucp.dev/latest/specification/shopping/checkout/)
- Conclusión relevante para bultos: el mecanismo `increment` de UCP es el lugar natural para "solo se vende en múltiplos de 12" (unidades por bulto), y la regla de "no reinterpretar en silencio" cubre el error clásico unidad-vs-bulto — [UCP Checkout spec](https://ucp.dev/latest/specification/shopping/checkout/)
- Mercado Libre: el producto de catálogo aparece en URLs como `/p/MLM19122847?pdp_filters=item_id:MLM5241332460`, es decir, un ID de producto de catálogo (`/p/…`) que agrupa publicaciones (`item_id`) de varios vendedores — [Octoparse, ejemplos de URLs](https://www.octoparse.es/blog/api-o-scraping-para-mercadolibre) (fuente secundaria; la doc oficial de catálogo no fue leída).

### Inferences
- Para el caso B (mayoristas sin GTIN, con códigos internos), la ruta realista es una tabla de equivalencias por empresa (código proveedor ↔ código propio ↔ GTIN si existe), alimentada por coincidencia asistida (LLM/embeddings) con confirmación humana, imitando el criterio de Shopify de "precisión antes que cobertura": un falso positivo en mayorista es comprar el bulto equivocado.
- Conviene modelar en Fede la base de venta al estilo UCP (unidad, escala, incremento, unidades por bulto) para que el día que un agente compre vía UCP la traducción sea directa.

### Gaps
- No encontré cifras publicadas y verificables de exactitud (precisión/recall) de Shopify Catalog, Google Shopping Graph, Amazon, Syndigo, 1WorldSync, Crossing Minds o Lily AI. Tampoco leí papers académicos de product matching (p. ej. benchmarks WDC Products / Ditto) en esta pasada.
- No verifiqué la documentación oficial de schema.org `ProductGroup`/`hasVariant`/`variesBy`, variantes de Shopify (límites de opciones/variantes) ni el modelo oficial de "productos de catálogo" de Mercado Libre.
- No verifiqué condiciones/precio del acceso por API a GS1 (GS1 Registry Platform / Verified by GS1 API) ni la cobertura de GS1 Argentina.

## 2. Frescura de precio y stock (feeds vs. API en tiempo real; qué pasa si el precio cambia entre cotización y pago)

### Takeaway
Los feeds son para descubrir; el precio que vale es el que devuelve el comerciante en la sesión de checkout. ACP y UCP hacen que cada respuesta de checkout sea el estado "autoritativo" del carrito, y AP2 firma el carrito aprobado para que lo que el usuario vio sea lo que paga. El intervalo de refresco "cada 15 minutos" del feed de OpenAI circula mucho pero no aparece en la documentación vigente.

### Cited Findings
- Varias guías afirman que OpenAI acepta refrescos del feed "cada 15 minutos" — [Lengow](https://www.lengow.com/get-to-know-more/chatgpt-product-feed); [iPullRank](https://ipullrank.com/ecommerce-chatgpt-product-feeds). **Contradicho** por una revisión del 20-nov-2026 de la doc oficial: "no hay intervalo de refresco publicado; cada entrega es una foto completa; OpenAI no dijo cada cuánto vuelve a leer un archivo alojado"; formatos actuales JSONL, CSV y TSV (no XML); entrega por carga manual, URL HTTPS alojada o SFTP; 11 campos obligatorios (los 9 básicos + `target_countries` y `store_country`) — [ContextHints, 20-nov-2026](https://www.contexthints.com/guide/chatgpt-product-feed.html). Doc oficial: [OpenAI Product feed schema](https://developers.openai.com/commerce/specs/file-upload/products).
- En el feed OpenAI `availability` admite `in_stock, out_of_stock, pre_order, backorder, unknown`; valores vacíos o no reconocidos rechazan la fila; `price` es importe + moneda (ej. `79.99 USD`) — [CommerceClarity](https://commerceclarity.com/blog/chatgpt-product-feed-required-fields)
- ACP: la API de checkout (versión `2025-09-29`) debe devolver el **estado autoritativo del carrito en cada respuesta**; montos en enteros de unidad mínima; moneda ISO 4217; `messages[]` con entradas `info`/`error` — [Agentic Checkout Specification (espejo ACPLib)](https://acplib.com/en/specification/checkout/); referencia oficial [agenticcommerce.dev/docs/reference/checkout](https://www.agenticcommerce.dev/docs/reference/checkout)
- Problema abierto en ACP: el comprador ve un precio de oferta en el agente pero al crear la sesión el vendedor devuelve el precio normal ("el comprador ve +USD 20 en checkout sin explicación"); se propuso enviar un "precio sugerido" al crear el checkout — [GitHub ACP issue #197](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol/issues/197)
- UCP: estados de checkout `incomplete`, `requires_escalation`, `ready_for_complete`, `complete_in_progress`, `completed`, `canceled` (este último por sesión inválida o vencida, desde cualquier estado); la respuesta del negocio es autoritativa; existe `expires_at` — [UCP Checkout spec](https://ucp.dev/latest/specification/shopping/checkout/)
- AP2 (modo humano presente): cuando el usuario aprueba el carrito firma un **Cart Mandate**, "registro seguro e inmutable de los ítems y el precio exactos, para que lo que ves sea lo que pagás" — [Google Cloud blog, anuncio AP2](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol). En UCP+AP2 el `complete` lleva un `checkout_mandate` firmado ("prueba firmada de los términos del checkout") y un `payment_mandate` dentro del token — [UCP Overview 2026-04-08](http://ucp.dev/2026-04-08/specification/overview/)
- Amazon Buy for Me: Amazon muestra un "Total estimado" (precio, envío e impuestos estimados) y el comerciante fija el "Total del pedido"; el cliente acepta pagar la diferencia; si el Total del pedido supera en más de USD 15 al estimado, el cliente recibe un aviso (texto truncado en la fuente) ; "los precios mostrados pueden no ser el precio actual del sitio del comerciante" — [Amazon Buy for Me Terms of Use, act. 2-sep-2026](https://www.amazon.com/gp/help/customer/display.html?nodeId=TvONBJQDmg1tTiTKVC)

### Inferences
- Diseño recomendado para un intermediario: feed/caché para buscar y comparar, y una "re-cotización" obligatoria contra el vendedor (API o checkout session) antes de mostrar el total final al humano. En B2B esto es aún más necesario porque el precio depende del cliente (lista de precios).

### Gaps
- No verifiqué en la doc oficial de Google Merchant Center los tiempos de procesamiento de feeds ni la política de "precio/stock desactualizado" (desaprobación por discrepancia con la landing page).
- No verifiqué si ACP resolvió formalmente el issue #197 en una versión posterior a 2025-09-29.

## 3. Envío e impuestos (costo total puesto en destino)

### Takeaway
En ACP y UCP el comerciante calcula impuestos y envío y los devuelve en la sesión de checkout (líneas `tax`, `fulfillment`, `totals`); el agente no calcula impuestos. La especificación ACP deja expresamente fuera la configuración de impuestos.

### Cited Findings
- ACP: cada `line_item` trae `base_amount, discount, subtotal, tax, total`; `fulfillment_options[]` trae costo, `carrier`, `earliest_delivery_time`/`latest_delivery_time`; `totals[]` con tipos `items_base_amount | items_discount | subtotal | discount | fulfillment | tax | fee | total`. "Fuera de alcance: autorización/captura del PSP, devoluciones/cambios, configuración de impuestos, modelado de fraude." El comerciante sigue siendo **sistema de registro** de pedidos, pagos, impuestos y cumplimiento — [Agentic Checkout Specification](https://acplib.com/en/specification/checkout/)
- UCP: el checkout soporta "lógica de carrito compleja, precios dinámicos, cálculo de impuestos" con `fulfillment.methods[]`, destinos y grupos por línea — [ucp.dev](https://ucp.dev/)
- Amazon Buy for Me: total estimado = precio + envío + impuestos estimados; el comerciante define el total final — [Amazon Buy for Me Terms](https://www.amazon.com/gp/help/customer/display.html?nodeId=TvONBJQDmg1tTiTKVC)

### Inferences
- Para Argentina (IVA, percepciones de IVA/IIBB que dependen de la condición fiscal y padrones del comprador), el cálculo tiene que quedar del lado del vendedor/ERP y viajar como líneas `tax`/`fee` en la sesión; el agente necesita saber la condición fiscal del comprador (dato de cuenta B2B, requiere autenticación).

### Gaps
- No verifiqué documentación de Avalara, Stripe Tax ni APIs de cotización de envío (Shippo, EasyPost, Andreani/OCA/Correo Argentino), ni reglas de percepciones IIBB/IVA ni aranceles transfronterizos. Queda pendiente para otra pasada.

## 4. Autenticación y autorización (qué es público y qué no; OAuth; cuentas B2B; mandatos AP2; dónde aprueba el humano)

### Takeaway
La lectura de catálogo general es pública o semi-pública (feeds, Catalog API), pero precio por cliente, carrito y pedido requieren identidad: ACP exige `Authorization: Bearer` + firma opcional; UCP tiene "Identity Linking" (OAuth) para datos del comprador autenticado; Mercado Libre cerró búsqueda y detalle de ítems sin token. El humano aprueba en el carrito cerrado (AP2 humano presente) o por adelantado con límites (AP2 humano no presente); UCP agrega escalamiento a la web del comerciante (`continue_url`) cuando hace falta revisión.

### Cited Findings
- ACP: encabezados `Authorization: Bearer <token>` (obligatorio), `API-Version` (obligatorio), `Idempotency-Key`, `Request-Id`, `Signature` (base64url sobre JSON canónico) y `Timestamp` (recomendados); TLS 1.2+; webhooks verificados con HMAC (`Merchant-Signature`); no registrar PAN/CVC — [Agentic Checkout Specification](https://acplib.com/en/specification/checkout/)
- ACP: pagos sobre los rieles del comerciante (su PSP); pago delegado opcional en especificación aparte; proveedor de ejemplo `stripe`, método `card` — [ACPLib](https://acplib.com/en/specification/checkout/); [Stripe docs ACP](https://docs.stripe.com/agentic-commerce/protocols/acp)
- UCP: los instrumentos de pago guardados por el comprador con el negocio requieren una solicitud autenticada por el usuario — ver "Identity Linking" — [UCP Checkout spec](https://ucp.dev/latest/specification/shopping/checkout/)
- UCP: severidades `requires_buyer_input` (falta información que no se puede dar por API → derivar por `continue_url`) y `requires_buyer_review` (el checkout está completo pero política/regulación exige autorización del comprador antes de crear el pedido, ej. "pedidos de más de USD 500 requieren verificación adicional", primera compra) → estado `requires_escalation` — [UCP Checkout spec](https://ucp.dev/latest/specification/shopping/checkout/)
- UCP transporta por MCP (JSON-RPC `tools/call` con `create_checkout`) además de REST; el agente se identifica con un perfil (`ucp-agent.profile`); negociación de versión/capacidades — [UCP Overview](https://ucp.dev/latest/)
- AP2 v0.2: modo **Humano presente** — el usuario ve y aprueba explícitamente el checkout cerrado y el pago; modo **Humano no presente** — el usuario aprueba un conjunto de restricciones (mandatos "abiertos") y el agente arma y aprueba el checkout cerrado y el Payment Mandate en su nombre — [AP2 Specification v0.2](https://ap2-protocol.org/ap2/specification/); [AP2 Flows](https://ap2-protocol.org/ap2/flows/)
- Mercado Libre API: según prueba de terceros, sin token quedan abiertos metadatos (sitios, categorías) pero búsqueda y detalle de ítems devuelven 403 (incluso con Bearer inválido); límite por Client ID y endpoint con error 429; más cuota se pide al equipo comercial con evidencia de uso — [Octoparse](https://www.octoparse.es/blog/api-o-scraping-para-mercadolibre) (fuente secundaria con interés comercial en scraping); hilo de desarrolladores argentinos reportando 403 repentinos en endpoints — [Reddit r/devsarg](https://www.reddit.com/r/devsarg/comments/1jovh3s/quien_de_ustedes_rompi%C3%B3_las_apis_de_mercadolibre/)
- Tiendanube/Nuvemshop: apps con OAuth 2 de código de autorización (tokens bearer que no vencen), límite "leaky bucket" — [API Evangelist](https://github.com/api-evangelist/nuvemshop-tiendanube) — de 40 solicitudes con recarga de 2/s (10× en planes Next/Evolution) — [Nekt docs](https://docs.nekt.com/sources/nuvemshop) (ambas secundarias); scopes de facturación configurados en el Partners Portal — [Tiendanube API docs 2025-03](https://tiendanube.github.io/api-documentation/resources/billing)
- Amazon Creators API (sucesor de PA-API 5): autenticación OAuth 2.0 client credentials en lugar de AWS SigV4 — [dev.to](https://dev.to/th3nate/amazon-pa-api-v5-is-shutting-down-april-30-2026-here-is-what-changes-at-the-auth-layer-22ek) (secundaria)

### Inferences
- Caso A (consumidor): catálogo público + checkout autenticado por agente (token de plataforma) + aprobación humana del carrito.
- Caso B (mayorista): casi todo es "detrás de login": la lista de precios por cliente, mínimos y condiciones de pago dependen de la cuenta de empresa; el agente necesita un vínculo OAuth con la cuenta B2B del comprador en cada proveedor (o que el proveedor publique un servidor MCP/UCP con identity linking).

### Gaps
- No leí la página oficial de Identity Linking de UCP ni la especificación de Delegated Payment de ACP (token de pago acotado por monto/comerciante/vencimiento).
- No verifiqué cómo Shopify B2B expone por API la cuenta de empresa del comprador (Customer Account API / company locations).

## 5. Confirmación, cancelación, devoluciones, doble cobro, disputas: quién es comerciante de registro y responsable; idempotencia; webhooks

### Takeaway
En todos los modelos revisados el **comerciante es el vendedor y responsable** del pedido, envío, devoluciones e impuestos; la plataforma del agente (OpenAI, Google, Amazon) actúa como intermediaria/agente del comprador. La protección contra doble cobro viene de las claves de idempotencia (ACP y UCP las especifican con reglas concretas) y el estado posterior se informa por webhooks de pedido.

### Cited Findings
- ACP: el comerciante sigue siendo sistema de registro de pedidos, pagos, impuestos y cumplimiento; el pedido se procesa en su stack y el cobro por su PSP — [ACPLib](https://acplib.com/en/specification/checkout/)
- ACP: `Idempotency-Key` recomendado (obligatorio en certificación para create/complete); repetición con misma clave y mismos parámetros devuelve el resultado original; misma clave con parámetros distintos → **409** `idempotency_conflict` — [ACPLib](https://acplib.com/en/specification/checkout/)
- ACP: `complete` DEBE crear un pedido y devolver `order` con `id`, `checkout_session_id`, `permalink_url`; `cancel` devuelve 405 si ya está completado/cancelado; webhooks `order_create` y `order_update` obligatorios hacia la plataforma — [ACPLib](https://acplib.com/en/specification/checkout/)
- UCP: si el `complete` no tuvo respuesta, la plataforma debe reintentar **la misma solicitud con la misma clave de idempotencia** y NO usar una clave nueva; un nuevo intento de completar tras volver a `ready_for_complete` DEBE usar clave nueva aunque el contenido no cambie; mientras está `complete_in_progress` la respuesta NO contiene `order`; nuevas actualizaciones durante ese estado deben rechazarse dejando el checkout sin cambios; hay "Replay Protection" en la especificación de firmas — [UCP Checkout spec](https://ucp.dev/latest/specification/shopping/checkout/)
- Amazon Buy for Me: "estás comprando directamente al Comerciante"; Amazon actúa "como tu agente"; el comerciante es el vendedor; entrega, devoluciones, cambios y atención las gestiona la tienda de la marca; Amazon usa un email "relay" único por compra para recibir y reenviar confirmaciones; el comerciante cobra el Total del pedido — [Amazon Buy for Me Terms, 2-sep-2026](https://www.amazon.com/gp/help/customer/display.html?nodeId=TvONBJQDmg1tTiTKVC); [About Amazon, 3-abr-2025](https://www.aboutamazon.com/news/retail/amazon-shopping-app-buy-for-me-brands). Estado: [disponible] en la app de Amazon EE.UU. para marcas seleccionadas (lanzado como prueba en abr-2025).
- Google UCP en AI Mode/Gemini: Google lo presenta como "empezando por compra directa", el comerciante mantiene control de datos del cliente, usa recursos de Merchant Center, checkout nativo o embebido, y hay **lista de espera** para acceso anticipado — [Google for Developers, UCP](https://developers.google.com/merchant/ucp) → estado [acceso piloto].

### Inferences
- Para un intermediario como Fede: si actúa solo como agente (como Amazon Buy for Me), la responsabilidad comercial queda en el proveedor, pero igual debe guardar evidencia (carrito aprobado, mandato, ID de pedido, webhooks) para disputas.

### Gaps
- No verifiqué el modelo de Perplexity (Instant Buy / PayPal) ni las reglas de contracargos y disputas de Stripe para pagos delegados ACP.
- No leí la especificación de Orders/webhooks de UCP (eventos de envío, devolución, reembolso).

## 6. Rutas para que un intermediario obtenga datos de catálogo (APIs oficiales, feeds, scraping, protocolos de agentes)

### Takeaway
Las rutas oficiales casi siempre exigen que el dueño de la tienda autorice la app (OAuth de vendedor) y sus términos prohíben redistribuir o almacenar el contenido fuera de lo necesario; la comparación de precios entre tiendas ajenas no está habilitada como uso general en las APIs de vendedor. Las rutas "abiertas" a nivel global para el caso A son el Catalog API de Shopify y los protocolos (UCP/ACP) donde el comerciante opta por participar. Amazon cerró PA-API 5 en 2026 y la reemplazó por Creators API, solo para afiliados.

### Cited Findings
- **Shopify Catalog API** [disponible]: acceso directo al Global Catalog para búsqueda de productos "cuando no necesitás cuentas, carritos ni checkout"; para comprar se usa UCP — [shopify.dev/docs/agents](https://shopify.dev/docs/agents); Shopify anunció UCP co-desarrollado con Google — [Shopify News](https://www.shopify.com/news/ai-commerce-at-scale)
- **Amazon PA-API 5**: deprecada y reemplazada por **Creators API**; "integraciones nuevas y existentes deben migrar" — [Amazon PA-API 5 Deprecation Notice](https://webservices.amazon.com/paapi5/documentation/); fechas reportadas: deprecación 30-abr-2026, retiro 15-may-2026 — [dev.to](https://dev.to/th3nate/amazon-pa-api-v5-is-shutting-down-april-30-2026-here-is-what-changes-at-the-auth-layer-22ek) (secundaria); Creators API abierta solo a Amazon Associates — [usenaive.ai](https://usenaive.ai/blogs/amazon-product-api-alternative) (secundaria).
- **Mercado Libre**: la página oficial de términos para desarrolladores (`developers.mercadolibre.com.ar/es_ar/terminos-y-condiciones`, enlazada desde el aviso de privacidad de Mercado Libre) devolvió **404** el 12-dic-2026 — [Mercado Libre Privacy](https://www.mercadolibre.com/privacy) (enlace) / prueba de scraping propia. Como referencia del mismo grupo, los **Términos para Desarrolladores de Mercado Pago** prohíben: comercializar o sublicenciar la API, "crear una Aplicación que funcione sustancialmente de la misma manera que la API y ofrecer su uso a terceros", distribuir o publicar el contenido fuera de la propia Aplicación, almacenar el contenido para fines no permitidos, eludir límites técnicos y exceder un volumen razonable; solo permiten "copias intermedias" limitadas y estrictamente necesarias, que deben borrarse cuando ya no se necesitan; el desarrollador es el único responsable frente a usuarios de su app — [Mercado Pago Developers T&C (UY)](https://www.mercadopago.com.uy/developers/es/docs/resources/legal/terms-and-conditions); [versión MX](https://www.mercadopago.com.mx/developers/es/docs/resources/legal/terms-and-conditions)
- Mercado Libre, acceso técnico: búsqueda e ítems requieren token; rate limit por Client ID/endpoint (429); ampliación de cuota vía equipo comercial — [Octoparse](https://www.octoparse.es/blog/api-o-scraping-para-mercadolibre) (secundaria). Hay un "Developer Partner Program" enlazado desde el portal — [developers.mercadolibre.com.ar](https://developers.mercadolibre.com.ar/)
- **Tiendanube/Nuvemshop**: OAuth por tienda, leaky bucket 40 req / 2 por segundo (×10 en Next/Evolution), facturación de apps vía Partners Portal — [Nekt](https://docs.nekt.com/sources/nuvemshop); [API Evangelist](https://github.com/api-evangelist/nuvemshop-tiendanube); [Tiendanube API docs](https://tiendanube.github.io/api-documentation/resources/billing)
- **Feeds**: el feed de OpenAI se entrega por carga, URL HTTPS o SFTP en JSONL/CSV/TSV — [ContextHints](https://www.contexthints.com/guide/chatgpt-product-feed.html); se describe ACP como cuatro piezas estandarizadas: feed de productos, endpoints de checkout que aloja el comerciante, webhooks de pedido y pago delegado — [Swell](https://www.swell.is/content/agentic-commerce-protocol-explained) (secundaria)
- **UCP** transporta por REST y por MCP — [UCP Overview](https://ucp.dev/latest/)

### Inferences
- Para Mercado Libre y Tiendanube, un comparador de precios de tiendas de terceros no tiene una vía oficial clara: las APIs están pensadas para que el vendedor gestione su propia cuenta. La vía legítima para Fede es que cada proveedor/cliente autorice la app sobre **su propia** tienda y use esos datos para su propia operación, no redistribuirlos.
- Riesgo de dependencia alto en todas las rutas (cambios de términos, 403 repentinos, retiro de PA-API): conviene el patrón de adaptadores que ya pide CLAUDE.md.

### Gaps
- No pude leer el texto vigente de los términos de la API de Mercado Libre (404) ni los términos de apps de Tiendanube (Partner agreement); no puedo afirmar si prohíben expresamente comparación de precios.
- No verifiqué VTEX (Intelligent Search / Catalog API), WooCommerce REST, eBay Browse API (límites y licencia), Google Content API → Merchant API, ni costos/rate limits de Creators API.

## 7. Especificidades B2B (Shopify B2B, punchout cXML, EDI 850/855/856, PEPPOL, RFQ)

### Takeaway
Los estándares B2B de pedido existen hace décadas y mapean uno a uno (pedido → confirmación → aviso de despacho → factura), pero ninguno de los protocolos de agentes revisados (ACP, UCP, AP2) cubre todavía de forma nativa listas de precios por cliente, cotización/RFQ ni cuenta corriente; UCP sí cubre unidades/incrementos. Shopify B2B tiene precio por empresa, reglas de cantidad, escalas por volumen y términos net, pero no límite de crédito.

### Cited Findings
- cXML ↔ EDI: `OrderRequest` = EDI 850 (y 860 para cambios), `ConfirmationRequest` = EDI 855, `ShipNoticeRequest` = EDI 856, `InvoiceDetailRequest` = EDI 810; PunchOut permite al comprador navegar el sitio del proveedor desde su sistema de compras — [ecom-specialist, cXML](https://www.ecom-specialist.com/resources/cxml/)
- PEPPOL: BIS Ordering 3 y BIS Order Agreement 3.0 (acuerdo de pedido con adjuntos) — [Peppol BIS Order Agreement 3.0](https://docs.peppol.eu/poacc/upgrade-3/profiles/42-orderagreement/); OpenPeppol publicó "Advanced Ordering" con nuevas transacciones Order Change (T114) y Order Cancellation — [OpenPeppol](https://peppol.org/bis-for-advanced-ordering-is-now-released/)
- Shopify B2B: términos de pago net (30/60) incluidos en planes que soportan B2B — [Softitland](https://softitland.com/insights/shopify-b2b-wholesale-options/) (secundaria); B2B ya disponible en Basic/Grow/Advanced además de Plus — [migraciones.io](https://migraciones.io/en/blogs/shopify-blog/b2b-on-shopify-without-plus-new-features-for-your-business) (secundaria); escalas de volumen con límite de 10 tramos por precio — [Copiara](https://copiara.com/blog/shopify-b2b-catalog-limits-by-plan) (secundaria); Shopify **no** impone límite de crédito sobre la deuda pendiente (se resuelve con apps) — [Shopify Community](https://community.shopify.com/t/how-to-set-credit-limits-for-shopify-b2b-customers-on-net-30-terms/719059)
- Ejemplo de mercado mayorista con datos útiles para agentes: las ofertas de 1688 exponen escala de precios, mínimo de pedido y variantes — [contrato de herramienta 1688 en índice Alexandria/Firecrawl](https://www.1688.com) (descripción de capacidad, no doc oficial de 1688).

### Inferences
- Para el caso B, un "agente de reposición" necesita: (1) catálogo del proveedor con base de venta e incremento (estilo UCP); (2) precio por cliente autenticado; (3) reglas de cantidad/MOQ y escalas; (4) condiciones de pago (cuenta corriente) y límite de crédito; (5) plazo de entrega por depósito. Los puntos 2, 4 y 5 hoy no están estandarizados en protocolos de agentes y habría que modelarlos como extensiones (UCP admite extensiones por capacidades con espacio de nombres propio).

### Gaps
- No leí la doc oficial de Shopify (GraphQL Admin API: `PriceList`, `QuantityRule`, `quantityPriceBreaks`, `PaymentTermsTemplate`, `Company/CompanyLocation`), ni hay fuentes sobre RFQ programático estándar (ej. cXML `QuoteRequest`) en esta pasada.
- No verifiqué si UCP o ACP publicaron extensiones B2B (listas de precios, crédito, factura a plazo) a diciembre 2026.
