# Protocols and technical standards for agentic commerce (state as of Dec 2026)

Source-quality note for the report writer: primary sources (ucp.dev, agenticcommerce.dev, Visa, Linux Foundation, Cloudflare, Shopify, Google blog, OpenAI) are marked [P]. Many 2026 details come only from secondary blogs or trackers, marked [S], and should be presented as "reported". Several dates conflict between sources; the conflicts are listed below.

## 1. MCP (Model Context Protocol) and commerce MCP servers

### Takeaway
MCP is now a neutral open standard under the Linux Foundation's Agentic AI Foundation (AAIF). In commerce it is the generic transport or "plug" that agents use to call merchant tools, but it has no commerce semantics of its own. Those semantics live in UCP and ACP, which both offer MCP as a transport binding.

### Cited Findings
- On Dec 9, 2025 the Linux Foundation announced the Agentic AI Foundation, with Anthropic's MCP, Block's goose and OpenAI's AGENTS.md as founding projects. Platinum members are AWS, Anthropic, Block, Bloomberg, Cloudflare, Google, Microsoft and OpenAI. — [Linux Foundation press release [P]](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation); [InfoQ](https://www.infoq.com/news/2025/12/agentic-ai-foundation); [ITPro](https://www.itpro.com/software/open-source/anthropic-says-mcp-will-stay-open-neutral-and-community-driven-after-donating-project-to-linux-foundation)
- AAIF announced 97 new members on Apr 2, 2026. AAIF materials refer to an MCP spec revision dated 2026-07-28 that is focused on stateless and horizontally scalable deployments. — [AAIF llms-full.txt [P]](https://aaif.io/llms-full.txt) (search summary; not verified line by line)
- MCP is one of the transports for UCP. "Commerce-specific semantics live in UCP, not MCP." — [Shopify, how agentic commerce works [P]](https://www.shopify.com/blog/how-agentic-commerce-works)
- ACP lets merchants publish checkout configurations "via MCP or a REST API". — [agenticcommerce.dev [P]](https://www.agenticcommerce.dev/)
- Commerce platform MCP servers:
  - BigCommerce has an MCP server in beta; its "B2B storefront for MCP" is "coming soon". — [McFadyen, Oct 2026 [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
  - Coupa exposes 30+ tools via MCP, including to Microsoft Copilot. — [McFadyen [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Mercado Pago has a beta "commerce agents checkout" that integrates Checkout Pro into AI agents (including a Claude Code plugin) and publishes llms.txt documentation. — [Mercado Pago developers news [P]](https://www.mercadopago.com.ar/developers/en/news)
- Anthropic published a commerce agent blueprint with two open-source agents on Sep 2, 2026. — [McFadyen [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)

### Inferences
- For a platform like Fede, an MCP server is the cheapest generic way to be agent-accessible, including for B2B and wholesale. Selling inside ChatGPT, Gemini or Copilot, however, requires speaking UCP and/or ACP on top of it.

### Gaps
- I did not verify current details of Shopify's "Storefront MCP" or "Catalog MCP" endpoints by name; search results only covered Shopify Catalog and Agentic Storefronts.
- I did not verify PayPal, Stripe or Square MCP server feature lists in this pass.
- The MCP spec version history for 2026 was not confirmed from modelcontextprotocol.io.

## 2. ACP — Agentic Commerce Protocol (OpenAI + Stripe)

### Takeaway
ACP launched Sep 29, 2025 with ChatGPT Instant Checkout. The spec continues (open, Apache 2.0, still labelled beta, latest stable 2026-04-17), but OpenAI retired native in-chat Instant Checkout in March 2026 and shifted ChatGPT to product discovery plus merchant or app checkout. ACP's flagship use case therefore shrank.

### Cited Findings
- **Launch:** Instant Checkout launched Sep 29, 2025, starting with US Etsy sellers, with Shopify merchants "coming". ACP was released as an open standard co-developed with Stripe. — [OpenAI, "Buy it in ChatGPT" [P]](https://openai.com/index/buy-it-in-chatgpt/); [Stripe newsroom [P]](https://stripe.com/newsroom/news/stripe-openai-instant-checkout)
- **Spec:** ACP is an open standard (Apache 2.0) developed by Stripe and OpenAI.
  - It supports checkout initiated by agents. Businesses can accept or decline transactions per agent, per transaction or with custom logic.
  - Delegated payment means agents never see raw credentials.
  - It covers physical and digital goods, subscriptions and asynchronous purchases.
  - The merchant stays merchant of record.
  - OpenAI was the first implementing AI platform; Stripe was the first payment service provider, via its Shared Payment Token.
  - Source: [agenticcommerce.dev [P]](https://www.agenticcommerce.dev/)
- **Version and status:** The latest stable version is reported as 2026-04-17, still "beta". It added carts, a Feed API, orders, delegated 3DS2 and an MCP transport binding. Meta is reported as a lead maintainer alongside OpenAI and Stripe from about Apr 24, 2026. — [agenticcommerceprotocol.info [S]](https://agenticcommerceprotocol.info/standards/acp); [Swell [S]](https://www.swell.is/content/agentic-commerce-protocol-explained) (not confirmed on the primary site, which shows no version history)
- **Instant Checkout pulled back (Mar 2026):** OpenAI said "Instant checkout is transitioning to apps, where purchases can occur more seamlessly". ChatGPT now prioritizes search and discovery.
  - Walmart launched an in-ChatGPT app with account linking, loyalty and Walmart payments.
  - Shopify continues syndicating its merchants to ChatGPT.
  - The OpenAI statement reportedly used the words "temporary" and "scale back".
  - Sources: [TechCrunch, Mar 24, 2026](https://techcrunch.com/2026/03/24/openais-plans-to-make-chatgpt-more-like-amazon-arent-going-so-well); [Forrester](https://www.forrester.com/blogs/what-it-means-that-the-leader-in-agentic-commerce-just-pulled-back); [MacRumors, Mar 25, 2026](https://www.macrumors.com/2026/03/25/chatgpt-revamps-shopping-features/); [Modern Retail](https://www.modernretail.co/technology/what-went-wrong-with-chatgpts-instant-checkout/); [Retail Gazette](https://www.retailgazette.co.uk/blog/2026/03/openai-pivots-chatgpt-shopping-strategy-after-instant-checkout-underwhelms/)
- **Low conversion:** Walmart's in-chat purchases converted at about one third the rate of click-out transactions. — [McFadyen [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/) (originally reported elsewhere; not traced to primary)
- **Shopify and ChatGPT today:** ChatGPT product discovery is on by default for eligible Shopify stores. Checkout happens on the merchant's store, in ChatGPT's in-app browser or a new tab. — [Shopify [P]](https://www.shopify.com/blog/how-agentic-commerce-works)
- **Fees:** A 4% OpenAI fee on Instant Checkout was reported by one secondary source only. — [eco.com [S]](https://eco.com/support/en/articles/14845478-acp-agentic-commerce-protocol-explained) (unverified; treat as unconfirmed)
- **Stripe:** Stripe's Agentic Commerce Suite shipped Dec 11, 2025. Shared Payment Token (SPT) lets merchants charge without the agent seeing the card. — [bankingnewsai [S]](https://www.bankingnewsai.com/fintech/stripe/agentic-commerce)

### Inferences
- ACP remains relevant as an open spec and for the OpenAI and Meta ecosystem, plus product feeds for ChatGPT discovery. Its "checkout inside the chat" model lost momentum in 2026.

### Gaps
- No primary-source ACP announcement from Oct–Nov 2026 was found. Current ChatGPT merchant counts and current OpenAI fees are unknown.
- Whether ACP checkout is live in any market outside the US is unclear: one tracker says "North America only" [S].

## 3. Google: UCP, AP2, A2A

### Takeaway
UCP (announced Jan 11, 2026 at NRF with Shopify) became the broadest-backed commerce protocol of 2026. It has dated releases (2026-04-08, 2026-08-25), a council-based governance and co-developers including Amazon, Microsoft, Meta, Salesforce and Stripe. Its live checkout surface (Google AI Mode and Gemini) is still mostly limited to the US. AP2 is the payment-mandate layer that UCP uses; it moved to the FIDO Alliance in 2026. A2A is a transport option.

### Cited Findings
- **UCP scope:** Open standard, Apache 2.0, on GitHub. Its capabilities are:
  - Catalog: search, browse and batch lookup.
  - Cart: multi-item.
  - Checkout: sessions covering pricing, tax and complex logic.
  - Identity linking: OAuth 2.0.
  - Order: webhooks for status, tracking and returns.
  - Payments: AP2 mandates and verifiable credentials.
  - Lodging and food flows.
  - Transports: REST and JSON-RPC, with MCP and A2A built in. The merchant stays merchant of record.
  - Source: [ucp.dev [P]](https://ucp.dev)
- **UCP backers (ucp.dev):**
  - Shopping co-developers: Google, Shopify, Etsy, Wayfair, Target, Walmart, Amazon, Microsoft, Meta, Salesforce, Stripe.
  - Lodging co-developers: Amadeus, Booking.com, Expedia, Hilton, Marriott, Trip.com.
  - Food co-developers: DoorDash, Square, Toast, Uber Eats.
  - About 50 endorsers, including Adyen, Amex, Best Buy, Klarna, Mastercard, PayPal, Home Depot, Visa and Worldpay.
  - Source: [ucp.dev [P]](https://ucp.dev)
- **UCP timeline** (compiled from [Bogozi blog, Oct 9, 2026 [S]](https://blog.bogozi.com/universal-commerce-protocol-update/), which links primary sources):
  - Mar 19, 2026: Cart, Catalog and Identity Linking announced. — [Google blog [P]](https://blog.google/products-and-platforms/products/shopping/ucp-updates/)
  - Apr 8, 2026: Release v2026-04-08 adds cart, catalog search and lookup, OAuth identity linking and request/response signing. — [GitHub release [P]](https://github.com/Universal-Commerce-Protocol/ucp/releases/tag/v2026-04-08)
  - Apr 21, 2026: Microsoft Merchant Center "UCP-ready feeds" become generally available in the US. — [Microsoft Advertising [P]](https://about.ads.microsoft.com/en/blog/post/april-2026/win-across-all-three-eras-of-the-web)
  - Apr 24–28, 2026: Amazon, Meta, Microsoft, Stripe and Salesforce take Tech Council seats; Stripe joins the Governing Council. — [UCP announcements [P]](https://ucp.dev/documentation/announcements/)
  - May 19, 2026: Google "Universal Cart" launches, with Nike, Sephora, Target and Walmart, and plans for Canada, Australia, UK, YouTube, hotels and food. — [Google blog [P]](https://blog.google/products-and-platforms/products/shopping/google-shopping-cart/)
  - Jun 17, 2026: Shopify Spring '26 Edition makes merchants UCP-enabled by default and adds "Agentic Storefronts" to manage AI channels. — [Shopify [P]](https://www.shopify.com/news/spring-26-edition-merchant)
  - Jul–Sep 2026: Food, Lodging and Payments councils add DoorDash, Uber Eats, Toast, Booking.com, Expedia, Marriott, Hilton, PayPal and Adyen.
  - Aug 25, 2026: Release v2026-08-25 adds 3DS2, payment schedules, split payments, loyalty, policies, location search and fractional quantities. It includes a breaking change to the fulfillment schema. — [GitHub release [P]](https://github.com/Universal-Commerce-Protocol/ucp/releases/tag/v2026-08-25)
  - Sep 25, 2026: Draft hotel booking capability.
  - Oct 2026: Salesforce Commerce Cloud UCP general availability is slated. — [Salesforce [P]](https://www.salesforce.com/news/stories/salesforce-google-cloud-unify-infrastructure-and-agents/)
  - Oct 2, 2026: Merchant Center onboarding docs are updated; checkout eligibility defaults to false. — [Google developers [P]](https://developers.google.com/merchant/ucp/guides/overview/merchant-center)
  - Google's help page now puts Canada and Australia in "next year". — [Merchant Center Help [P]](https://support.google.com/merchants/answer/16992327?hl=en); this conflicts with a [secondary claim [S]](https://eco.com/support/en/articles/14839408-universal-commerce-protocol-ucp-explained) that checkout went live in Canada in Nov 2026.
- **How merchants plug in:** Shopify merchants are enabled by default. Other merchants onboard through Google Merchant Center (UCP checkout eligibility) or a platform such as Salesforce Commerce Cloud or commercetools. — [Google developers [P]](https://developers.google.com/merchant/ucp/guides/overview/merchant-center); [Shopify [P]](https://www.shopify.com/news/spring-26-edition-merchant)
- **Adoption numbers:** A third-party tracker counted 8,000+ verified UCP stores by mid-June 2026, about 99% on Shopify. — [genready.ai [S]](https://genready.ai/blog/ucp-explained-8000-stores-joined-googles-ai-shopping-protocol-in-5-months-should-yours) (unofficial)
- **Fees:** Google AI Mode, Gemini and Microsoft Copilot are reported as charging no extra fees to Shopify merchants. — [search summary of Shopify/trade press [S]](https://thepaypers.com/payments/news/shopify-launches-agentic-storefronts-across-major-ai-platforms)
- **AP2 (Agent Payments Protocol):**
  - Announced by Google in Sep 2025 with 60+ partners, including Mastercard, PayPal, Adyen, Coinbase and Amex.
  - Uses signed "mandates" (intent and cart) as verifiable credentials.
  - Has an A2A x402 extension for crypto payments.
  - Moved to the FIDO Alliance in 2026; the date varies by source between early 2026, April and May.
  - The spec is reported at v0.2 in mid-2026.
  - Sources: [McFadyen [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/) ("moved to the FIDO Alliance in April"); [botoi [S]](https://botoi.com/blog/ap2-agent-payments-protocol-developer-guide/); [OpenHermit [S]](https://www.openhermit.com/blog/agent-payment-protocols-compared)
  - Revolut Pay announced AP2 compatibility for UK/EEA in Jan 2026. — [eco.com [S]](https://eco.com/support/en/articles/15192002-ap2-protocol-explained-google-s-agentic-commerce-standard-2026)
- **A2A (Agent2Agent):** Listed as a built-in UCP transport. — [ucp.dev [P]](https://ucp.dev). No further A2A commerce detail was gathered in this pass.

### Inferences
- UCP is the closest thing to a "winner" for the full purchase flow in 2026. It has more co-developers than ACP (including Microsoft, Amazon and Meta), it is on by default for millions of Shopify stores, and it has a formal governance structure.
- The Aug 2026 release made breaking changes, so integrations require ongoing maintenance.

### Gaps
- No official Google count of UCP merchants or transaction volumes was found.
- A2A's governance status (Linux Foundation, 2025) was not re-verified here.

## 4. Network and payment protocols: Visa, Mastercard, PayPal, x402, Stripe SPT and MPP

### Takeaway
The card networks are building agent identity (both use Cloudflare's Web Bot Auth / HTTP Message Signatures) plus agent-bound tokens. They act as "protocol-agnostic" acceptance layers on top of UCP and ACP. x402 (HTTP 402 stablecoin micropayments) gained Linux Foundation governance in 2026 but real commerce volume is small. Stripe sits on several sides at once: ACP, SPT, x402 support and MPP with Tempo.

### Cited Findings
- **Visa Trusted Agent Protocol (TAP):** Announced Oct 2025, published on the Visa Developer Center and GitHub. It lets merchants cryptographically distinguish trusted shopping agents from malicious bots. — [Visa press release [P]](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.21716.html); [GitHub visa/trusted-agent-protocol [P]](https://github.com/visa/trusted-agent-protocol); [Visa developer [P]](https://developer.visa.com/capabilities/trusted-agent-protocol/overview)
- **Visa Intelligent Commerce Connect:** Merchants can accept payments initiated via TAP, MPP, ACP and UCP. — [Visa press release [P]](https://corporate.visa.com/en/sites/visa-perspectives/press-releases/visa-intelligent-commerce-connect-ai-shopping-for-businesses.html)
- **Shared identity layer:** Both Visa TAP and Mastercard Agent Pay use Cloudflare's Web Bot Auth (RFC 9421 HTTP Message Signatures; Ed25519 keys published in a directory). — [Cloudflare blog [P]](https://blog.cloudflare.com/secure-agentic-commerce)
- **Mastercard Agent Pay:**
  - "Agentic Tokens" are network tokens bound to a specific agent.
  - The Agent Pay Acceptance Framework was introduced Oct 16, 2025.
  - A pilot is running with Banco Nación in Argentina.
  - Sources: [whatisagenticcommerce wiki [S]](https://whatisagenticcommerce.com/wiki/mastercard-agent-pay); [iProUP [S]](https://www.iproup.com/finanzas/70397-mercado-libre-tiendanube-y-tarjetas-ya-prueban-compras-agenticas-en-argentina); [Mastercard LAC [P]](https://www.mastercard.com/lac/es/news-and-trends/stories/2026/agentic-commerce-standards.html)
- **Visa Intelligent Commerce in Latin America:** Being advanced with Santander in Argentina, Brazil, Chile, Mexico and Uruguay. — [iProUP [S]](https://www.iproup.com/finanzas/70397-mercado-libre-tiendanube-y-tarjetas-ya-prueban-compras-agenticas-en-argentina)
- **x402:**
  - Coinbase and Cloudflare announced the x402 Foundation on Sep 23, 2025.
  - It moved under the Linux Foundation, with backers including Google, Stripe, AWS, Visa and Mastercard. The date is Apr 2, 2026 per CoinDesk and Bloomberg; another outlet says Jul 14, 2026 with 40 members.
  - Sources: [CoinDesk [P-press]](https://www.coindesk.com/tech/2026/04/02/coinbase-s-ai-payments-system-joins-linux-foundation-gathers-support-from-google-stripe-aws-and-others); [Bloomberg](https://www.bloomberg.com/news/articles/2026-04-02/coinbase-cloudflare-stripe-push-to-shape-future-of-ai-money); [TechTimes](https://www.techtimes.com/articles/320813/20260717/visa-mastercard-stripe-back-open-standard-letting-ai-agents-pay-autonomously.htm)
  - Volume: Coinbase reportedly cited 165M transactions and about $50M cumulative by late Apr 2026. A tracker says about half are gamified, with about $28K per day of real volume. — [presenc.ai [S]](https://presenc.ai/research/x402-protocol-adoption-tracker-2026) (unreliable for real commerce)
- **Stripe Machine Payments Protocol (MPP):** Launched with Paradigm alongside the Tempo blockchain. Stripe also supports x402 and introduced "Machine Payments" in preview in Feb 2026. — [Bloomberg via Advisor Perspectives](https://www.advisorperspectives.com/articles/2026/04/02/coinbase-cloudflare-stripe-push-future-ai-money)

### Inferences
- The card networks' strategy is to be neutral across protocols: whoever wins at the commerce layer, payment rides on tokenized cards with agent identity. For merchants this means accepting via their existing acquirer.
- The Mercado Pago executive quoted in iProUP says the same: merchants keep processing through their usual acquirer.

### Gaps
- No primary data on live Visa or Mastercard agentic transaction volumes in 2026.
- PayPal's agentic protocol-level work (it is a UCP endorser, on the UCP Payments council and an AP2 partner) was not detailed in this pass.

## 5. Discovery layer: feeds, schema.org, llms.txt, NLWeb, bot access

### Takeaway
Discovery runs mainly through structured product feeds and catalogs: Google Merchant Center, Microsoft Merchant Center's "UCP-ready feeds", the ACP/OpenAI feed and Shopify Catalog syndication. Supporting standards are schema.org, llms.txt and NLWeb. Access control is shifting to cryptographically signed agents (Web Bot Auth) and paid crawling (HTTP 402).

### Cited Findings
- Shopify Catalog syndicates merchant products to AI partners. Shopify describes it as "list once" and automatically syndicate to current and future AI partners. — [Shopify news [P]](https://www.shopify.com/news/ai-commerce-at-scale)
- Microsoft Merchant Center "UCP-ready feeds" became generally available in the US in Apr 2026. — [Microsoft Advertising [P]](https://about.ads.microsoft.com/en/blog/post/april-2026/win-across-all-three-eras-of-the-web)
- The ACP Feed API was added in the 2026-04-17 version. — [agenticcommerceprotocol.info [S]](https://agenticcommerceprotocol.info/standards/acp)
- NLWeb (Microsoft, open) is a standard protocol for natural-language queries on websites. Cloudflare offers NLWeb tools plus an MCP server, llms.txt and a search API as an AI index per customer domain. — [Cloudflare blog [P]](https://blog.cloudflare.com/an-ai-index-for-all-our-customers/)
- llms.txt and llms-full.txt are machine-readable site maps for LLMs. Cloudflare and Mercado Pago publish them. — [Cloudflare docs [P]](https://developers.cloudflare.com/ai-crawl-control/llms-full.txt); [Mercado Pago [P]](https://www.mercadopago.com.ar/developers/en/news)
- **Cloudflare Pay per crawl** (private beta since Jul 2025):
  - Unpaid crawlers get an HTTP 402 response.
  - Crawlers must authenticate with Web Bot Auth.
  - A Discovery API for verified crawlers was added Dec 10, 2025.
  - Sources: [Cloudflare blog [P]](https://blog.cloudflare.com/introducing-pay-per-crawl/); [Cloudflare changelog [P]](https://developers.cloudflare.com/changelog/2025-12-10-pay-per-crawl-enhancements/)
- Web Bot Auth is an IETF Internet-Draft, not yet a final standard. — [eco.com [S]](https://eco.com/support/en/articles/15192005-agent-identity-verification-how-ai-agents-authenticate-purchases-in-2026)

### Inferences
- A clean product feed with GTIN, price, currency, stock and shipping, plus schema.org Product/Offer markup, remains the foundation; every protocol consumes it.

### Gaps
- I did not verify measured adoption of llms.txt or NLWeb.
- I did not verify whether AI agents actually read llms.txt for shopping.
- The 2026 status of Cloudflare Pay per crawl was not confirmed.

## 6. B2B and wholesale standards

### Takeaway
None of the consumer protocols (ACP, UCP, AP2, MCP) supports the core B2B elements of wholesale. Missing are:
- customer-specific price lists or contract pricing
- account hierarchies
- approval chains
- purchase orders
- net or credit terms
- quotes
- punchout or EDI mappings

B2B agent buying in 2026 runs through procurement suites (Coupa, SAP Ariba, JAGGAER) and existing cXML/OCI punchout, EDI and e-invoicing. MCP is used as a bridge.

### Cited Findings
- Across ACP, UCP, AP2 and MCP, McFadyen found no support for contract pricing, account hierarchy, entitlements, approval chains, purchase orders, net terms, or punchout and EDI mappings. These protocols "assume a public price, an individual buyer and card payment". — [McFadyen, updated Oct 13, 2026 [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- **Shopify Agentic Storefronts and B2B:** Storefronts use D2C prices, B2B pricing is hidden and B2B-only products are excluded automatically. — [McFadyen [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- **B2B vendor products:**
  - Coupa: 450+ customers running agents in production; 30+ tools via MCP.
  - SAP: Joule agents across Ariba and Fieldglass (Jun 2026).
  - Salesforce Agentforce Commerce: generally available late Jun 2026, with a B2B Buyer Agent for reorders over WhatsApp/SMS and cart-to-quote.
  - commercetools: B2B Intake Agent (Jun 2026).
  - Adobe: negotiable quotes and PO workflows, but no published Commerce MCP link.
  - Conexiom: order automation across about 40 ERPs.
  - Source: [McFadyen [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Enterprise buying runs through cXML/OCI punchout inside Ariba and Coupa, with contract pricing pre-applied. Suppliers are told to treat punchout catalogs and supplier network profiles as agent entry points. — [eLogic [S]](https://elogic.co/blog/ai-agents-b2b-buying/); [cXML (Wikipedia)](https://en.wikipedia.org/wiki/CXML)
- **Forecasts:**
  - Gartner: 90% of B2B buying AI-agent intermediated by 2028, more than $15T.
  - Forrester: 20% of B2B sellers will need to handle agent-led quote negotiations in 2026.
  - Source: [McFadyen [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/) (forecasts cited secondhand)

### Inferences
- For a wholesale distributor platform there is no open protocol for agent buying of customer-specific prices, minimum orders, credit terms or quotes. This is a gap that a proprietary MCP server or API, plus mapping to cXML/UBL/PEPPOL where clients use them, would have to fill.

### Gaps
- I found no evidence of GS1, PEPPOL or UBL being formally bridged to ACP or UCP, or of any working group on B2B extensions to UCP or ACP. This is absence of evidence from limited searching, not confirmation.
- I did not check whether UCP's 2026-08-25 "split payments / payment schedules" could model credit terms.

## 7. Who is winning by late 2026: convergence or fragmentation?

### Takeaway
The picture is partial convergence by layers:
- **Transport:** MCP (Linux Foundation) is the de facto plug.
- **Commerce flow:** UCP has the broadest coalition and is on by default on Shopify. ACP persists mainly as OpenAI/Meta's spec and a feed source, after ChatGPT dropped native checkout.
- **Payments:** Card networks (Visa TAP, Mastercard Agent Pay) position as protocol-agnostic and use Web Bot Auth. AP2 sits in FIDO. x402 and MPP compete for machine/stablecoin micropayments.

Fragmentation remains between UCP and ACP and among payment rails. Actual agent-completed purchase volume is still small, and conversion is weaker than click-out.

### Cited Findings
- Visa Intelligent Commerce Connect accepts TAP, MPP, ACP and UCP, a sign that payment networks are hedging across protocols. — [Visa [P]](https://corporate.visa.com/en/sites/visa-perspectives/press-releases/visa-intelligent-commerce-connect-ai-shopping-for-businesses.html)
- Shopify supports both: UCP is on by default, and it syndicates to ChatGPT, which is ACP-related, plus Copilot and Gemini, all managed from one "Agentic Storefronts" admin. — [Shopify [P]](https://www.shopify.com/news/spring-26-edition-merchant); [Shopify [P]](https://www.shopify.com/blog/how-agentic-commerce-works)
- Adobe committed to both major protocols in Feb 2026. — [McFadyen [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Forrester framed OpenAI's March retreat as "the leader in agentic commerce just pulled back". — [Forrester](https://www.forrester.com/blogs/what-it-means-that-the-leader-in-agentic-commerce-just-pulled-back)
- Gartner expects more than 40% of agentic AI projects to be canceled by the end of 2027. — [McFadyen [S]](https://mcfadyen.com/articles/b2b-agentic-commerce-what-works-now/)
- Mercado Libre and Mercado Pago treat UCP, AP2 and ACP as a shared language while merchants keep their usual acquirer. In Argentina, agent-initiated payments are still at controlled tests. — [iProUP [S]](https://www.iproup.com/finanzas/70397-mercado-libre-tiendanube-y-tarjetas-ya-prueban-compras-agenticas-en-argentina)

### Inferences
- The likely winning strategy for a platform is to keep its catalog, prices, stock and orders in a neutral internal model and expose it through adapters:
  - an MCP server
  - a UCP endpoint or Merchant Center feed
  - an ACP/OpenAI feed
  - a punchout/EDI bridge for B2B buyers
- This matches the "adapters, not lock-in" principle.

### Gaps
- No authoritative cross-protocol market-share data exists.
- No official 2026 figures exist for transaction volumes completed by agents via UCP or ACP.
