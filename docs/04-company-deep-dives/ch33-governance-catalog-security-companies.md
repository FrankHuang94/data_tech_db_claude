# 33. Governance, Catalog and Data-Security Companies
> **Status:** mixed public/private · **HQ:** various (US, Belgium, Israel) · **Founded:** 2005–2021 · **Latest valuation/market cap:** Cyera "over $12B" post-money (company-stated; Series G Jun 2026, flat extension Sep 2026); Varonis sold to Proofpoint at ~$6.3B transaction value / ~$5.71B equity value (disclosed, closed 2026-12-28) · **Last verified:** 2026-12-03

## TL;DR

- **Two businesses share one problem.** *Business catalogs* (Collibra, Alation, Atlan, data.world, Informatica's catalog) help people find and trust data. *Data-security* vendors, the [DSPM](../glossary.md#data-security-posture-management) (data security posture management) group of Cyera, BigID, Varonis, Securiti, Sentra and others, find sensitive data and who can reach it. Both start by discovering and classifying data. [Ch 8](../01-data-systems-foundations/ch08-catalogs-and-metastores.md) and [Ch 15](../02-pipelines-and-governance/ch15-governance-security-privacy.md) explain the mechanisms; this chapter covers the companies, their prices and who buys them.
- **Catalogs are being squeezed.** Databricks Unity Catalog, Snowflake Horizon, Microsoft Purview and Google's Knowledge Catalog (formerly Dataplex) bundle "good enough" governance into the platform bill. The independent marks are stale: Collibra $5.25B (2021), Alation $1.7B (2022), Atlan $750M (2024). The independents now buy AI-governance features to stay relevant (Alation–Numbers Station, 2025; Collibra–trail ML, October 2026). Two independents went to application vendors: ServiceNow bought data.world (announced May 2025; closed July 2025) and Salesforce bought Informatica (~$8B, closed November 2025).[^collibra][^alation][^atlan][^alation-ns][^collibra-trail][^dataworld][^infa-close]
- **Security is being consolidated, at higher prices and larger scale.** Proofpoint bought Varonis for about **$6.3B** in transaction value (about **$5.71B** equity value), or about **8.5x** calendar-2026 revenue guidance on the headline figure and ~7.7x on equity value (estimates); the deal closed on 2026-12-28. Veeam paid **$1.725B** for Securiti. Palo Alto bought Dig ($255.4M of purchase consideration in its 10-Q, against a ~$400M headline) and Proofpoint bought Normalyze. Cyera, the main independent left, went from $3B to "over **$12B**" post-money in 19 months, held that price in a $400M extension in September 2026, and bought Oasis Security for **$1B** (company-stated, closed September 2026). Then on 2026-11-23 **CrowdStrike agreed to buy Zscaler** in an all-stock deal worth about **$43.9B** in enterprise value, the largest security deal in the atlas. The security platforms that buy DSPM are themselves consolidating.[^varonis-8k][^varonis-proxy][^securiti][^dig][^normalyze][^cyera-g][^cyera-gext][^cyera-oasis][^crwd-zs]
- **Four kinds of buyer, four different reasons.** Security platforms want data context for threat and identity products, and now buy AI-agent tooling too (CrowdStrike–Fiddler, Palo Alto–Applied Compute). Backup vendors want to sell "know what is in your copies." Application vendors want governed data for their own agents. Storage, the newest buyer, wants classification at the layer that holds every byte.[^crwd-ai][^panw-ac]
- **Everpure's move was small and early.** The **$125.0M** cash purchase of 1touch (announced 2026-02-23, closed 2026-05-07, GAAP per 10-Q) is about **0.3%** of Everpure's **$37.19B** market cap (2026-12-02). It is a fraction of what Veeam, Cyera and Proofpoint paid, and it buys the discovery and classification core without a security sales force. Since September 2026 the product, Data Intelligence, exposes its catalog and sensitivity labels to agents through MCP.[^ep-10q][^ep-comps][^ep-dm]

## Snapshot table

| Company | Category | Founded / HQ | CEO (public record) | Status, Dec 2026 | Latest mark (basis, date) | Traction disclosed (label) |
|---|---|---|---|---|---|---|
| Collibra | Business catalog and governance | 2008 / Brussels and New York | Felix Van de Maele | Private | $5.25B post-money, Series G (press-reported, Nov 2021)[^collibra] | None found since 2021 |
| Alation | Business catalog | 2012 / Redwood City, CA | Satyen Sangani | Private | $1.7B, Series E (press-reported, Nov 2022)[^alation] | $340M total raised (press-reported) |
| Atlan | Active-metadata catalog | 2019 / New York and Singapore | Prukalpa Sankar (co-CEO) | Private | $750M, Series C (company-stated, May 2024)[^atlan] | No ARR disclosed |
| data.world | Knowledge-graph catalog | 2016 / Austin, TX | n/a | ServiceNow (announced May 2025; closed July 2025)[^dataworld][^now-dw-close] | Undisclosed | n/a |
| Cyera | DSPM plus DLP, AI-agent identity | 2021 / New York and Tel Aviv | Yotam Segev | Private; bought Oasis Security ($1B, closed Sep 2026) | "Over $12B" post-money, Series G (Jun 2026) and $400M extension (Sep 2026), company-stated[^cyera-g][^cyera-gext] | ~80x ARR implied at Series G (press-reported, disputed by company) |
| BigID | Discovery, privacy, DSPM | 2016 / New York | Dimitri Sirota | Private | "Over $1B", Series E (company-stated, Mar 2024)[^bigid] | Not disclosed |
| Varonis (VRNS) | Data security, access governance | 2005 / New York area; IPO 2014 | Yaki Faitelson | Proofpoint (closed 2026-12-28); no longer listed | ~$6.3B transaction value, ~$5.71B equity value, $49.75/share cash (disclosed, Oct 2026)[^varonis-8k] | Q3 2026 revenue $189.5M, +17% (GAAP); SaaS ARR $774.6M, +42% (company-stated)[^varonis-q3] |
| Securiti | Privacy ops, DSPM, AI governance | 2018–19 / San Jose, CA | Rehan Jalil (now Veeam President of Security and AI) | Veeam (closed Dec 2025) | $1.725B (disclosed)[^securiti] | ~600 employees joined Veeam (company-stated) |
| Sentra | Cloud DSPM | 2021 / Tel Aviv and New York | Yoav Regev | Private | $50M Series B (undisclosed valuation, Apr 2025)[^sentra] | >$100M raised (company-stated) |
| Immuta | Policy enforcement (ABAC) | 2015 / Boston | Matthew Carroll | Private | $100M Series E (valuation undisclosed, Jun 2022)[^immuta] | Not disclosed |
| 1touch | Discovery, classification, semantic context | 2017 / New York, with R&D in Israel[^onetouch-profile] | n/a | Everpure (closed May 2026) | $125.0M cash (GAAP, 10-Q)[^ep-10q] | Not disclosed |

*Figure 33.1 — Snapshot. The independent catalog marks are three to five years old, while the security marks are from 2025–26. That gap is the chapter's thesis in one table. Founding and HQ cells are from public company profiles. CEO cells were checked on 2026-12-30 and show no change since mid-2025 at Collibra, Alation, Cyera, BigID or Varonis.[^bg]*

## Origin story and strategic arc

**Wave 1: compliance software (2005–2018).** Varonis started in 2005 by analysing who could open which files on Windows shares, which is the access problem in unstructured data. Collibra spun out of a Brussels university research group in 2008 to manage business glossaries and data stewardship for banks facing post-crisis regulation. Alation (2012) made the catalog a search engine that learned from query logs which tables people actually used. GDPR, applied from May 2018, then created a market for finding personal data at scale. BigID (2016) and Securiti (2018–19) were built for that job: data-subject requests, consent and erasure.[^bg]

**Wave 2: cloud sprawl and the 2021 marks (2019–2022).** Cloud migration scattered copies of data across thousands of buckets and accounts, and venture money priced governance as core infrastructure. Collibra's Series G at $5.25B in November 2021 doubled its valuation in about a year, and Alation raised at $1.7B in 2022.[^collibra][^alation] Cyera (2021) and Sentra were founded on a different premise. Instead of asking stewards to document data, they scan cloud stores directly, without agents, and rank exposures. That is the DSPM model.

**Wave 3: bundling and consolidation (2023–2026).** Three things happened at once. The platforms built governance in: Unity Catalog and Horizon became the place where permissions are enforced, so the catalog question moved to them ([Ch 8](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)). Security platforms bought DSPM start-ups as features. And generative AI turned classification into a precondition for deploying agents and retrieval indexes, which lifted the prices paid for scaled security vendors.

```mermaid
timeline
    title Governance, catalog and DSPM deals, 2022 to 2026
    2022 : Immuta raises 100 million Series E : Alation raises at 1.7 billion
    2023 : Databricks buys Okera : Rubrik buys Laminar : Palo Alto buys Dig
    2024 : CrowdStrike buys Flow : Databricks buys Tabular : Tenable buys Eureka : Cyera buys Trail : Proofpoint buys Normalyze
    2025 : Datadog buys Metaplane : Alation buys Numbers Station : ServiceNow buys data.world : Commvault buys Satori : Salesforce agrees Informatica, closes November : Snowflake buys Select Star : Veeam closes Securiti
    2026 : Everpure buys 1touch : Snowflake buys Natoma : Cyera at 12 billion : Cyera buys Oasis : Collibra buys trail ML : Proofpoint buys Varonis : Boomi buys Elementary : CrowdStrike agrees Zscaler
```

*Figure 33.2 — Deal timeline. The small DSPM tuck-ins of 2023–24 were followed by large platform deals in 2025–26, ending with a security platform buying another security platform (CrowdStrike–Zscaler, pending). Sources: `data/ma_deals.csv` and `data/private_funding.csv`.[^okera][^dspm-tuckins][^dig][^tabular][^cyera-trail][^normalyze][^metaplane][^alation-ns][^dataworld][^commvault-satori][^infa-close][^select-star][^securiti][^ep-10q][^natoma][^cyera-g][^cyera-oasis][^collibra-trail][^varonis-8k][^boomi][^crwd-zs]*

## Product and technology

The mechanics (classification pipelines, ABAC, credential vending, lineage) are covered in [Ch 15](../02-pipelines-and-governance/ch15-governance-security-privacy.md) and [Ch 8](../01-data-systems-foundations/ch08-catalogs-and-metastores.md). For a buyer, three product facts matter more than the algorithms.

**Where the scanner runs.** Business catalogs mostly read *metadata*: schemas, query logs, BI lineage and dbt models. They rarely open the data itself. DSPM tools open the data, at least by sampling it, because they must prove a column or file really holds card numbers. That makes DSPM heavier to run, more expensive and more valuable to security buyers. It is also why a storage vendor's scanner is interesting: it can read content where the bytes sit, without egress.

**Structured versus unstructured.** Catalogs grew up on tables. Varonis grew up on file shares, and the cloud DSPM vendors cover both. AI is shifting the value toward unstructured data, because retrieval indexes are built from PDFs, slides and email rather than warehouse tables.

**Write-back.** A tag has value only where policy is enforced. Independent tools therefore compete on how well they push classifications into Unity Catalog, Horizon, Purview or an identity system. A tool that cannot write back becomes a report.

| Vendor | Category | Owner / status | Latest valuation or deal (basis, date) | Business model | Structured / unstructured | Deployment | AI positioning |
|---|---|---|---|---|---|---|---|
| Collibra | Business catalog, governance | Independent | $5.25B (press-reported, 2021)[^collibra] | Enterprise subscription | Mainly structured | SaaS | Governance of AI use cases and models; trail ML (Oct 2026) adds AI-governance automation[^collibra-trail] |
| Alation | Business catalog | Independent | $1.7B (press-reported, 2022)[^alation] | Enterprise subscription | Mainly structured | SaaS, some self-managed | Catalog as agent context; bought Numbers Station (May 2025, undisclosed)[^alation-ns] |
| Atlan | Active-metadata catalog | Independent | $750M (company-stated, 2024)[^atlan] | Platform subscription | Mainly structured | SaaS | Metadata "context layer" for agents |
| data.world | Knowledge-graph catalog | ServiceNow (closed July 2025) | Undisclosed (announced 2025-05)[^dataworld][^now-dw-close] | Being folded into Workflow Data Fabric | Structured | SaaS | Semantic grounding for LLM answers ([Ch 14](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md)) |
| Informatica CDGC | Catalog in data-management suite | Salesforce | ~$8B equity value (disclosed, closed 2025-11-18)[^infa-close] | Pooled consumption units (IPUs)[^infa-ipu] | Structured | SaaS, hybrid | Feeds Data 360 (formerly Data Cloud) and Agentforce; counted in Data 360 ARR[^crm-q2fy27] |
| Microsoft Purview | Catalog plus data security | Microsoft | Bundled | Per-user (M365) plus usage | Both; deepest in M365 | Cloud | DSPM for AI, Copilot oversight; Copilot DLP for unlabelled files and agent data security (previews, Nov 2026)[^purview-dspm][^ignite26] |
| Google Knowledge Catalog | Platform catalog | Google | Bundled | Usage-based | Mainly structured | Cloud | Context for Gemini agents; semantic models GA and metadata federation with Atlan and Collibra (Nov 2026)[^gcp-kc][^gcp-adc26] |
| Unity Catalog | Platform catalog | Databricks | Bundled in DBUs | Platform consumption | Both (tables, volumes, models) | Cloud | Unity AI Gateway for agent traffic[^uc-2026] |
| Snowflake Horizon | Platform catalog | Snowflake | Bundled in credits | Platform consumption | Mainly structured | Cloud | Select Star and Natoma deals; Business Ontology (private preview, Nov 2026)[^select-star][^natoma][^snow-ontology] |
| Cyera | DSPM plus DLP | Independent | Over $12B (company-stated, 2026-06; flat extension 2026-09)[^cyera-g][^cyera-gext] | Subscription | Both | SaaS, agentless | DLP for AI data flows (Trail); AI-agent and non-human identity (Oasis)[^cyera-trail][^cyera-oasis] |
| BigID | Discovery, privacy, DSPM | Independent | "Over $1B" (company-stated, 2024)[^bigid] | Subscription | Both | SaaS or self-hosted | AI data governance |
| Varonis | Data security, access governance | Proofpoint (closed 2026-12-28) | ~$6.3B transaction value; ~$5.71B equity value (disclosed, 2026-10)[^varonis-8k] | SaaS subscription | Mostly unstructured, expanding | SaaS (converted from on-prem) | Copilot and AI-agent access risk |
| Securiti | Privacy ops, DSPM | Veeam | $1.725B (disclosed, 2025-12)[^securiti] | Subscription, now cross-sold | Both | Hybrid | AI data governance on backup data |
| Sentra | Cloud DSPM | Independent | Undisclosed ($50M Series B, 2025)[^sentra] | Subscription | Both | Cloud | AI data-exposure monitoring |
| Normalyze | Cloud DSPM | Proofpoint | Undisclosed (2024)[^normalyze] | Folded into suite | Both | Cloud | Part of Proofpoint data security |
| Dig Security | Cloud DSPM, DDR | Palo Alto Networks | $255.4M (GAAP, closed 2023-12-05)[^dig] | Folded into Prisma Cloud | Both | Cloud | Part of Prisma Cloud and Cortex |
| 1touch | Discovery, classification, context | Everpure | $125.0M cash (GAAP, 2026)[^ep-10q] | Now Everpure Data Intelligence | Both | Hybrid, incl. third-party storage | Native MCP interface for agents and security tools (announced 2026-09-30, available Oct 2026)[^ep-oct][^ep-dm] |
| Immuta | Policy enforcement | Independent | Undisclosed ($100M Series E, 2022)[^immuta] | Subscription | Structured | SaaS overlay on platforms | Agent data provisioning |
| Privacera | Policy enforcement (Ranger lineage) | Independent | Undisclosed ($50M Series B, 2021)[^privacera] | Subscription | Structured | SaaS or self-hosted | AI access governance |

*Figure 33.3 — Vendor matrix. Independents survive where they span many platforms or hold content the platforms cannot see, such as unstructured data, SaaS and on-prem. "AI positioning" summarises each vendor's public messaging in the author's words, not tested capability.*

## How it makes money

**Catalogs are seat-and-scope software.** Independent catalogs sell annual subscriptions. Price rises with the number of people using the product and the number of systems or assets it connects to. That model worked while the catalog was a destination product where stewards spent their day. It weakens when the platform's own catalog already shows lineage and permissions for free, because the buyer's question becomes "what do I get above Unity Catalog?" The honest answer is cross-platform scope: one glossary and one lineage graph across Snowflake, Databricks, SAP, Salesforce and the BI tools. That sells to the largest enterprises but is harder to land in mid-market accounts that run one platform.

**DSPM is sold on volume and risk.** DSPM vendors price on the estate they scan, whether data stores, cloud accounts or data volume. The economic buyer is the CISO, whose budget is larger and less discretionary than the chief data officer's. Expansion follows data growth and new clouds, which explains the higher multiples. The cost side is scanning compute. Amazon Macie's list price starts at $1.00 per GB inspected and falls to $0.25 above 500 TB a month, which implies about $0.4M to fully scan a petabyte in one month (estimate).[^macie] Independent vendors cut that cost with sampling and incremental scans. Those methods drive gross margin.

**Platforms monetise governance indirectly.** Unity Catalog and Horizon are "free" in the sense that their cost is recovered through compute (DBUs and credits). Snowflake documents a planned charge of 0.5 credits per million Iceberg REST catalog calls.[^horizon-irc] Microsoft sells Purview's data security largely through Microsoft 365 per-user licences, which is the hardest bundle for any independent to price against.

| Model | Pricing unit (typical) | Who buys | Expansion driver | Margin and risk dynamics | Basis |
|---|---|---|---|---|---|
| Independent business catalog (Collibra, Alation, Atlan) | Annual subscription. List prices: Collibra $170,000 a year, Alation from $60,000, Atlan by quote only[^aws-mkt] | CDO, data governance office | More domains, users and sources | High software margin; churn risk when platform catalogs are "good enough" | List prices (2026-12-30); scaling by users and sources is author's summary |
| Suite consumption (Informatica IDMC/CDGC) | Pre-paid pooled IPUs across services[^infa-ipu] | CIO, data platform team | Usage across integration, quality, catalog | Pooling eases cross-sell; usage can fall in downturns | Company blogs |
| Platform-native catalog (Unity, Horizon) | Bundled; recovered via DBUs or credits; some API metering[^horizon-irc] | Platform owner | Platform consumption | Zero marginal price to the customer: the squeeze on independents | Vendor docs |
| Hyperscaler governance (Purview, Knowledge Catalog, Macie) | Per-user M365 licences; usage-based scanning; $1.00/GB inspected for Macie[^macie][^gsdp] | CISO and CIO, often in an enterprise agreement | Seats and data scanned | Bundled into enterprise agreements | List prices where shown |
| Independent DSPM (Cyera, BigID, Sentra) | Annual subscription. Cyera lists bands by data volume: $50,000 a year up to 25 TB, $100,000 up to 100 TB, $250,000 up to 250 TB; BigID lists $175,000 for a base tier, then custom quotes[^aws-mkt] | CISO | Data growth, new clouds, DLP add-ons | Scanning compute is the main COGS lever | List prices (2026-12-30); Sentra not public |
| Data-security SaaS (Varonis) | SaaS subscription; historically per-user | CISO | Conversion from on-prem, new modules | Gross margin dipped in transition (77.7% non-GAAP Q2 2026 vs 80.6%)[^varonis-q2] | Company filings |
| Bundled in backup or storage (Veeam–Securiti, Rubrik, Everpure) | Add-on SKU on protected or stored data | Infrastructure and security teams | Installed base attach | Cross-sell into existing accounts; low CAC | Not public; author's summary |

*Figure 33.4 — Business models. The pricing unit decides who signs the purchase order: catalogs sell to the data office, DSPM sells to the CISO, and the bundles sell through an existing contract. List prices are 12-month public offers on AWS Marketplace; large customers negotiate private offers. Of these vendors only Cyera publishes what moves the price (data volume). Cells marked "author's summary" reflect common public descriptions.*

## Financials

Only one company in this group still reported as an independent public company in 2026, and it was taken private on 2026-12-28.

### Varonis: a SaaS transition, then a sale

Since about 2023, Varonis has been converting customers from perpetual and term licences for self-hosted software to SaaS. The conversion masks growth: when a customer moves, revenue recognised up front under term licences becomes ratable SaaS revenue. In Q2 2026 (April–June 2026; Varonis reports on a calendar year), total revenue was **$180.0M**, up 18% from $152.2M (GAAP). SaaS revenue was **$171.7M**, about 95% of the total. SaaS ARR was **$726.0M**, up 52%, but only about 25% excluding conversions (company-stated). Non-GAAP gross margin fell to **77.7%** from 80.6% a year earlier, because hosting costs moved onto Varonis's books.[^varonis-q2] In Q3 2026 (July–September), revenue was **$189.5M**, up 17% (GAAP; our arithmetic against $161.6M), and SaaS ARR reached **$774.6M**, up 42%, or about 24% excluding conversions (company-stated). Term-licence revenue has almost disappeared ($1.2M against $24.8M a year earlier), so the transition is nearly complete. Because of the pending deal there was no call and no guidance.[^varonis-q3]

Proofpoint, which is owned by Thoma Bravo, agreed on 2026-10-15 to buy Varonis for **$49.75 per share in cash**. That is about **$6.3B** of transaction value (the headline figure) and about **$5.71B** of equity value. At signing, closing was expected in the first half of 2027; it came sooner, on **2026-12-28**.[^varonis-8k][^varonis-proxy] The definitive proxy (filed 2026-11-16) reconciles the two figures. Proofpoint expected to need about **$6.315B** in total, covering the merger consideration, repayment of certain existing Varonis debt, amounts payable on Varonis's convertible notes, and transaction fees. It planned to fund this with $3.861B of committed equity, up to $1.25B of committed debt, and cash on hand at both companies.[^varonis-proxy] So the headline is a sources-and-uses total, not an enterprise value.

Valuation on each basis (all estimates, our arithmetic):

- **Headline, $6.3B:** about **8.5x** the midpoint of Varonis's calendar-2026 revenue guidance ($735–739M) and about **8.1x** Q3 SaaS ARR.
- **Equity value, $5.71B:** about **7.7x** and **7.4x** respectively.
- **Rough enterprise value:** deduct ~$0.41B of net cash (cash and investments $938M less debt $528M, per stockanalysis on 2026-12-02) from the equity value. That gives about $5.3B, or about **7.2x** guided revenue.[^comps]

**Deal process.**

- **Vote:** Varonis stockholders approved the merger on **2026-12-22**. About 86.5M shares voted for it and 0.5M against, out of 115.3M outstanding, so holders of 75% of all shares said yes. A majority of outstanding shares was needed.
- **Clearances and closing:** HSR notifications were filed on 2026-10-19, and antitrust and foreign-investment clearances were also needed in Australia, France, Italy, Luxembourg and the UK. The merger closed on **2026-12-28**, about ten weeks after signing.
- **Termination fees (never triggered):** $211.7M payable by Varonis and $423.3M payable by Proofpoint.
- **Market pricing:** VRNS closed at $49.19 on 2026-12-02, a spread of about 1.1% to the offer, so the market already expected the deal to close. The shares stopped trading on Nasdaq at closing.[^varonis-proxy][^comps]

### Cyera: the scarcity mark

Cyera's four priced rounds in 19 months trace one of the steepest valuation curves in this atlas. The fifth raise broke the pattern.

```mermaid
xychart-beta
    title "Cyera post-money valuation by round, USD billions"
    x-axis ["Series D Nov 2024", "Series E Jun 2025", "Series F Jan 2026", "Series G Jun 2026", "G extension Sep 2026"]
    y-axis "USD billions" 0 --> 14
    bar [3, 6, 9, 12, 12]
```

*Figure 33.5 — Cyera's valuation quadrupled in 19 months, across $300M, $540M, $400M and $600M raises, then held flat: the $400M Series G extension led by Goldman Sachs Alternatives (September 2026) was priced at "over $12B", and the press reported an unchanged share price. The Series D, Series G and extension values are company-stated; the Series E (led by Georgian, Greenoaks and Lightspeed) and Series F values are press-reported. Source: `data/private_funding.csv`.[^cyera-d][^cyera-e][^cyera-f][^cyera-g][^cyera-gext]*

The press reported the Series G at about 80x ARR, and a Cyera spokesperson disputed that figure.[^cyera-g] Secondary sources give conflicting ARR numbers, so we state none. On our sum of the CSV rows, Cyera has raised more than **$2.7B**, about $1.4B of it in 2026 across three raises. That is more than Securiti's entire sale price. The capital is funding acquisitions: Trail Security ($162M, cash and stock, 2024) and **Oasis Security** (announced 2026-07-28 as a letter of intent; valued by Cyera at $1B, of which roughly $700M in cash per Calcalist). The deal closed on 2026-09-03.[^cyera-trail][^cyera-gext][^cyera-oasis] Oasis secures non-human identities: the service accounts, API keys and AI agents that touch data. Buying it makes Cyera a consolidator as well as a target. A scarce asset that pairs a ~$1B acquisition with a flat follow-on round is widening its moat before an exit, not chasing a higher mark. It also means a future buyer would inherit two integrations, Trail and Oasis (our reading).

### Precedent multiples

| Deal or mark | Date | Value | Multiple | Basis of multiple | Label |
|---|---|---|---|---|---|
| Proofpoint–Varonis | 2026-10-15 (closed 2026-12-28) | ~$6.3B transaction value; ~$5.71B equity value[^varonis-8k][^varonis-proxy] | ~8.5x CY2026 revenue guide (~7.7x on equity value; ~7.2x on rough EV); ~8.1x Q3 SaaS ARR | $6.3B (or $5.71B, or ~$5.3B) ÷ $737M midpoint; ÷ $774.6M SaaS ARR | Estimate (our calculation) |
| Varonis trading, post-announcement | 2026-12-02 | EV ~$5.26B[^comps] | 7.1x EV/NTM revenue | NTM proxy = FY guide midpoint; trades ~1.1% below the offer | Estimate; traded on deal spread until closing |
| CrowdStrike–Zscaler (adjacent: zero-trust security platform) | 2026-11-23 (pending) | ~$43.9B enterprise value, all-stock[^crwd-zs] | Not computed here | Zscaler revenue not in the atlas dataset | Disclosed value |
| Palo Alto–Applied Compute (adjacent: model post-training) | 2026-11-18 (pending) | $4.5B, all-stock[^panw-ac] | ~45x run-rate | $4.5B ÷ $100M annualised run-rate (company-stated, Nov 2026) | Estimate |
| Cyera–Oasis Security | 2026-07-28 (closed 2026-09-03) | $1B (company-stated)[^cyera-oasis] | Not computable | Oasis revenue not disclosed | Company-stated |
| Dynatrace–Arize (adjacent: AI observability) | 2026-10-01 (closed) | $915M (disclosed)[^dt-arize] | Not computable | ~200bp of Dynatrace's FY2027 ARR growth guide comes from Arize (company-stated) | Disclosed value |
| CrowdStrike–Fiddler (adjacent: agent observability) | 2026-11-03 (pending) | $400.0M base consideration (disclosed)[^crwd-ai] | Not computable | Revenue not disclosed | Disclosed value |
| Cyera Series G and extension | 2026-06 and 2026-09 | Over $12B post-money[^cyera-g][^cyera-gext] | ~80x ARR at Series G | Press-reported; disputed by company | Press-reported multiple; company-stated valuation |
| Salesforce–Informatica | 2025-11-18 (closed) | ~$8B equity[^infa-close] | ~4.9x CY2024 revenue | $8B ÷ $1.64B CY2024 GAAP revenue[^infa-fy24] | Estimate |
| Veeam–Securiti | 2025-12-11 (closed) | $1.725B[^securiti] | Not computable | Securiti revenue not disclosed | Disclosed value only |
| Palo Alto–Chronosphere (adjacent: observability) | 2025-11-19 | $3.35B[^chronosphere] | ~21x ARR | Press-reported (Calcalist) | Press-reported |
| Databricks–Tabular (catalog control) | 2024-06 | ~$2B[^tabular] | ~$50M per employee (~40 staff) | Price ÷ headcount; no revenue | Press-reported; estimate |
| Palo Alto–Dig | 2023-12-05 (closed) | $255.4M purchase consideration (~$400M headline)[^dig] | Not computable | Pre-revenue-scale start-up | GAAP (10-Q) |
| Everpure–1touch | 2026-05-07 (closed) | $125.0M cash[^ep-10q] | ~0.3% of acquirer market cap | $125.0M ÷ $37.19B (2026-12-02) | Estimate (our calculation) |
| Tenable–Eureka | 2024-06 | $29.2M cash[^dspm-tuckins] | Not computable | Tuck-in | GAAP (10-Q) |
| Public comps for context | 2026-12-02 | Rubrik 12.1x, Everpure 7.0x, Commvault 5.1x, Dynatrace 5.8x EV/NTM[^comps] | — | NTM proxies per `data/public_comps.csv` | Estimate |

*Figure 33.6 — Precedent multiples. Scaled, slower-growth assets clear at 5–9x revenue (Informatica, Varonis). Scarce high-growth DSPM is priced on option value (Cyera). AI-model assets bought by security platforms clear at run-rate multiples in the tens (Applied Compute ~45x). Most tuck-ins disclose no revenue, so their "multiple" is really a price for team and technology. Public multiples fell between October and December 2026 (Rubrik 16.0x to 12.1x; Everpure 8.5x to 7.0x), so precedent deals now look richer against trading comps.*

> **Bridge: finance.** Read Varonis and Cyera as the two ends of one curve. Varonis at ~8.5x is a cash-flow buyer (a Thoma Bravo-owned platform) paying for a converted SaaS base with a company-stated SaaS renewal rate above 90%.[^varonis-q2] Cyera at a reported ~80x is a growth-equity price for the last large independent, closer to a call option on being the asset every security platform eventually needs. A strategic buyer should calibrate against Varonis, not Cyera.

## Customers and go-to-market

The two halves sell to different people. **Catalogs sell to the chief data officer** and the governance office, usually in a regulated enterprise: banks, insurers, pharma. Deals are long, involve workshops on business glossaries, and depend on systems integrators. The pitch has moved from "find your data" to "make your data usable by AI agents," because a catalog's descriptions, certifications and lineage are what an agent needs to avoid confident wrong answers ([Ch 22](../03-ai-data-stack/ch22-agents-and-data.md)).

**DSPM sells to the CISO.** It is a security purchase, often triggered by a cloud audit, a breach in the news or a board question about Copilot. Microsoft Copilot rollouts were a strong 2024–26 trigger. Before turning on an assistant that can read every SharePoint site, a security team wants to know which sites hold payroll or health data and who can open them. Varonis and Purview both lean on that use case.[^purview-dspm]

**Channels decide outcomes.** Independents increasingly sell through cloud marketplaces and alongside platform partners: catalogs as "the layer above Unity and Horizon," DSPM as "the layer across AWS, Azure, Google and SaaS." Acquired vendors gain the parent's channel overnight. Securiti now sells through Veeam's installed base, and Dig and Normalyze through Palo Alto's and Proofpoint's. That cross-sell is the main synergy acquirers cite.

## M&A and investments

### Who buys what, and why

```mermaid
flowchart LR
    subgraph SEC["Security platforms"]
        PANW["Palo Alto Networks"]
        PFPT["Proofpoint"]
        CRWD["CrowdStrike"]
        TENB["Tenable"]
    end
    subgraph BAK["Backup and data protection"]
        VEEAM["Veeam"]
        RBRK["Rubrik"]
        CVLT["Commvault"]
    end
    subgraph STO["Storage"]
        EP["Everpure"]
    end
    subgraph PLAT["Data platforms"]
        DBX["Databricks"]
        SNOW["Snowflake"]
    end
    subgraph APP["Application vendors"]
        CRM["Salesforce"]
        NOW["ServiceNow"]
    end
    PANW -->|"2023"| DIG["Dig Security"]
    PFPT -->|"2024"| NORM["Normalyze"]
    PFPT -->|"2026"| VRNS["Varonis"]
    CRWD -->|"2024"| FLOW["Flow Security"]
    CRWD -->|"2026 pending"| ZS["Zscaler"]
    TENB -->|"2024"| EUR["Eureka"]
    VEEAM -->|"2025"| SECU["Securiti"]
    RBRK -->|"2023"| LAM["Laminar"]
    CVLT -->|"2025"| SAT["Satori Cyber"]
    EP -->|"2026"| ONE["1touch"]
    DBX -->|"2023"| OKE["Okera"]
    DBX -->|"2024"| TAB["Tabular"]
    SNOW -->|"2025"| SEL["Select Star"]
    SNOW -->|"2026"| NAT["Natoma"]
    CRM -->|"2025"| INFA["Informatica"]
    NOW -->|"2025"| DW["data.world"]
```

*Figure 33.7 — Consolidation map. Security buyers take DSPM, backup and storage buyers take discovery and classification, platforms take catalog and policy technology, and application vendors take whole catalog companies. Dates are announcement years; Proofpoint–Varonis closed on 2026-12-28, and CrowdStrike–Zscaler is pending. Zscaler, once a possible DSPM buyer, is now a target.*

**Security platforms (Palo Alto, Proofpoint, CrowdStrike, Tenable).** These buyers want the *data* dimension of risk. A firewall alert or a phished user matters more when the system knows the user could reach, say, tens of thousands of patient files. Their deals were mostly small tuck-ins (Dig, Flow, Eureka, Normalyze) until Proofpoint–Varonis, which is a scale bet that human-centric security (email, insider risk) and data-access governance belong together.[^normalyze][^varonis-8k][^dspm-tuckins] Zscaler built data protection into its zero-trust cloud, and our dataset holds no Zscaler DSPM acquisition. It is now on the other side of the table: CrowdStrike's pending all-stock purchase brings Zscaler's data-protection business into CrowdStrike's platform (see below).[^crwd-zs]

**Backup and data protection (Veeam, Rubrik, Cohesity, Commvault).** A backup system already holds a copy of everything, indexed and versioned. Classifying those copies lets the vendor sell "know what is in your backups," sharper ransomware triage and AI-ready data curation without touching production. Veeam's $1.725B for Securiti is the largest such bet, and Rubrik–Laminar ($104.9M, GAAP, 2023) was the first.[^securiti][^dspm-tuckins] Cohesity spent its capital on Veritas's data-protection business, a scale deal rather than a feature deal.[^cohesity] Commvault announced on 2025-07-24 that it would buy **Satori Cyber**, a data and AI security company covering discovery, classification and access control for databases, warehouses and AI systems (terms undisclosed), and later reported the deal completed.[^commvault-satori] Private money is backing the same thesis. Eon, a cloud-backup start-up that pitches backup copies as an AI-ready data source, raised $250M at a $7B valuation in December 2026, in a round led by Georgian (company-stated).[^eon]

**Storage (Everpure).** This is the backup logic applied one layer earlier, to primary data. It is covered below.

**Data platforms (Databricks, Snowflake).** The platforms buy technology to deepen their own catalogs: Okera for policy, Tabular for format control, Select Star for discovery and lineage, and Natoma for agent and MCP governance. They do not buy independent catalogs at scale, because their strategy is to make that layer free.[^okera][^tabular][^select-star][^natoma]

**Application vendors (Salesforce, ServiceNow).** These buyers want governed enterprise data feeding *their* agents, so they do not depend on Snowflake or Databricks for context. Salesforce bought the whole Informatica suite, including its catalog (CDGC), integration and master data management. ServiceNow agreed to buy data.world for its knowledge-graph catalog (May 2025, terms undisclosed), two months after agreeing to buy Moveworks. ServiceNow's filings say the deal closed in July 2025, and in March 2026 ServiceNow added Pyramid Analytics as an analytics layer on the same fabric.[^infa-close][^dataworld][^now-dw-close] data.world plugs into **Workflow Data Fabric**, which ServiceNow introduced in October 2024 and which runs on **RaptorDB Pro**, its own high-performance database (a separate asset from data.world); a "Workflow Data Network" of 100+ data partners followed in May 2025.[^now-wdf] Observability deals sit next door: Datadog–Metaplane and Boomi–Elementary show data-quality tools being absorbed in the same way ([Ch 13](../02-pipelines-and-governance/ch13-data-quality-observability-lineage.md)).[^metaplane][^boomi]

> **Bridge: semiconductors.** DSPM is to data what in-line inspection and metrology are to a fab. Neither makes the product. Both tell you where the defects are before they become yield loss (or a breach). Equipment makers folded inspection into their platforms because measurement is worth more next to the process tool than as a separate box. Security platforms are buying DSPM for the same reason: detection is worth more when the platform can also enforce a fix.

> **Bridge: test and analytics.** Backup vendors buying DSPM resemble test-equipment makers adding yield analytics. The tester already sees every die, so analytics on test data is a natural, high-margin attach. The backup system already sees every copy of every file, so classification on backup data is the same kind of attach: low acquisition cost, existing installed base, and a new buyer (security) for an old asset (the copy).

### Integration outcomes so far

Dig became part of Prisma Cloud's DSPM. Okera's team was absorbed into Unity Catalog governance. Metaplane became Datadog's data observability. Securiti's founder became Veeam's President of Security and AI, which signals a product line rather than a feature. 1touch relaunched within six weeks of closing as Everpure Data Intelligence, and by October 2026 it had a native MCP interface.[^dig][^okera][^metaplane][^securiti][^ep-cw][^ep-dm] No deal in this group has yet been publicly written down. Integration risk shows up instead as slower independent roadmaps after the deal, which is hard to see from outside.

### The autumn 2026 wave: platforms buying platforms, and AI tooling as a security feature

Between July and November 2026 the consolidation changed scale. Three moves matter for this chapter.

```mermaid
timeline
    title Security and AI-data consolidation, July to November 2026
    Jul 2026 : Cyera agrees to buy Oasis Security for about 1 billion dollars
    Aug 2026 : Dynatrace agrees to buy Arize for 915 million dollars, closed Oct 1
    Oct 2026 : Proofpoint agrees to buy Varonis for about 6.3 billion dollars : Collibra buys trail ML
    Nov 2026 : CrowdStrike agrees to buy Fiddler for 400 million dollars and buys Dreadnode : Palo Alto agrees to buy Applied Compute for 4.5 billion dollars : CrowdStrike agrees to buy Zscaler for about 43.9 billion dollars
```

*Figure 33.8 — Five months, roughly $57B of announced value (our sum of the disclosed or company-confirmed figures shown, dominated by Zscaler). Data security, AI-agent observability and model tooling are being bought by security and observability platforms rather than staying independent. Sources: `data/ma_deals.csv`.[^cyera-oasis][^dt-arize][^varonis-8k][^collibra-trail][^crwd-ai][^panw-ac][^crwd-zs]*

- **CrowdStrike–Zscaler: the buyers consolidate.** On 2026-11-23 CrowdStrike agreed to acquire Zscaler. Each Zscaler share converts into 1.135 CrowdStrike shares, about $260.41 per share and a ~34% premium to the 2026-11-20 close. That puts the enterprise value at about **$43.9B** (disclosed). CrowdStrike holders would own ~84.1% of the combined company and Zscaler holders ~15.9%. Founder Jay Chaudhry, who holds ~34% of Zscaler, signed a voting agreement. Closing is expected in the second half of CrowdStrike's FY2028 (Aug 2027–Jan 2028).[^crwd-zs] For data security, the point is the buyer count, not the endpoint-plus-network logic. If the deal closes, two of the large security platforms that might buy a scaled DSPM vendor become one. The combined company would own endpoint telemetry, Flow Security's DSPM and Zscaler's in-line data protection. Cyera's list of plausible strategic exits gets shorter, and the remaining buyers get more pricing power. In our judgment those are Palo Alto, Microsoft, Proofpoint and a combined CrowdStrike.
- **AI tooling is now bought as a security feature.** CrowdStrike agreed to buy Fiddler AI, an agent-observability vendor, for $400.0M base consideration (disclosed), and closed the purchase of Dreadnode, an AI red-teaming start-up, for $77.2M (disclosed) on 2026-11-20. Palo Alto Networks agreed to buy **Applied Compute**, a post-training and inference platform for open-weight models, for $4.5B in stock. That is about 45x the $100M run-rate Applied Compute had stated two weeks earlier (company-stated; our arithmetic).[^crwd-ai][^panw-ac] In the same window, the observability vendor Dynatrace closed its $915M Arize acquisition for AI evaluation.[^dt-arize] The governance question in [Ch 15](../02-pipelines-and-governance/ch15-governance-security-privacy.md) is shifting from "what data is sensitive" to "what is this agent doing with it", and the security platforms want to answer both.
- **The independents buy, too.** Cyera's $1B purchase of Oasis (non-human and agent identity) and Collibra's purchase of trail ML (automated checks against the EU AI Act, ISO 42001 and the NIST AI RMF, plus runtime policy enforcement where agents run) show the remaining independents extending into agent governance before the platforms take it.[^cyera-oasis][^collibra-trail]

## Competitive position

```mermaid
quadrantChart
  title "Catalog depth vs security depth (author judgment)"
  x-axis "Shallow catalog and governance" --> "Deep catalog and governance"
  y-axis "Shallow security and DSPM" --> "Deep security and DSPM"
  quadrant-1 "Converged governance and security"
  quadrant-2 "Security-first DSPM"
  quadrant-3 "Point tools"
  quadrant-4 "Catalog-first governance"
  "Collibra": [0.85, 0.22]
  "Alation": [0.80, 0.14]
  "Atlan": [0.78, 0.18]
  "Informatica": [0.82, 0.32]
  "Unity Catalog": [0.72, 0.45]
  "Snowflake Horizon": [0.68, 0.40]
  "Microsoft Purview": [0.62, 0.74]
  "Knowledge Catalog": [0.58, 0.28]
  "Cyera": [0.22, 0.90]
  "BigID": [0.45, 0.72]
  "Varonis": [0.18, 0.84]
  "Securiti": [0.50, 0.68]
  "Sentra": [0.14, 0.74]
  "Immuta": [0.40, 0.55]
  "Everpure Data Intelligence": [0.32, 0.42]
```

*Figure 33.9 — Positioning by catalog depth and security depth (author judgment, not measured data). Microsoft Purview is the only vendor credibly in the upper right at scale. That is the competitive problem for both halves: catalogs must add security, DSPM vendors must add governance, and Microsoft bundles both.*

**Catalogs vs the platforms.** Unity Catalog and Horizon already hold the permissions, lineage and usage data that independent catalogs crawl. Each added discovery features in 2025–26: Snowflake through Select Star, Databricks through Domains and metric views.[^select-star][^uc-2026] In November 2026 all three large platforms moved further into business context, which is the independents' own pitch. Snowflake introduced a **Business Ontology** in Horizon (private preview), which governs official business definitions and serves only approved ones to its agents. Databricks made Genie Ontology generally available. Google's Knowledge Catalog made semantic-model support GA and federates metadata with Atlan and Collibra.[^snow-ontology][^dbx-genie][^gcp-adc26] The last item matters most to independents. Google is treating them as sources to federate, not rivals to displace, and that is the best case for a neutral catalog. Independents differentiate on breadth. One customer may run Snowflake and Databricks plus SAP, Salesforce and Power BI, and only a neutral catalog spans all of them. Atlan has been the growth story among independents, pitching "active metadata," meaning metadata that triggers actions (alerts, policy changes, agent context) rather than sitting in a portal. Its 2024 Series C at $750M was raised as Collibra's 2021 mark aged.[^atlan] We found no priced round for Collibra since 2021. We also found no company statement or press report of layoffs at Collibra or Alation in 2023–2026 (checked 2026-12-30); only anonymous employee reviews mention them. On the security side, BigID let go about 150 of its 650 staff in May 2026 (press-reported).[^bigid-cuts] Collibra and Alation have kept buying AI capability: Alation bought Numbers Station (May 2025), an 18-person team building data agents, and Collibra bought trail ML (October 2026).[^alation-ns][^collibra-trail]

**DSPM vs the security platforms.** Cyera competes with what Palo Alto, CrowdStrike, Proofpoint and Microsoft bundle; a combined CrowdStrike–Zscaler would add in-line data protection to that bundle. Cyera's defence is depth and speed: broad coverage across clouds, SaaS and on-prem, DLP through Trail, and agent identity through Oasis.[^crwd-zs][^cyera-oasis] BigID competes on breadth of privacy workflows and self-hosted deployment, which matters for regulated buyers. Varonis's edge has been unstructured file permissions on-prem and in Microsoft 365, the hardest data to clean up.

**The hyperscalers.** Microsoft is the most dangerous competitor for everyone in this chapter. It owns the identity system (Entra), the content (Microsoft 365), the AI assistant (Copilot) and Purview, so it can classify, enforce and audit in one licence. At Ignite in November 2026 it previewed Copilot data-loss prevention that blocks sensitive files even when they are unlabelled, plus data security for AI agents on Windows endpoints.[^ignite26] Google's Knowledge Catalog and AWS's Macie and Glue are narrower and tied to their own clouds.[^gcp-kc][^macie]

## Why it's winning / bull case

1. **AI made classification a gate, not a chore.** Every retrieval index and agent rollout raises the same question about what the data is and who may see it. Boards now ask it, so budgets moved from "governance someday" to "before Copilot goes live."
2. **Prices prove strategic value.** Four buyer types competed for assets in 24 months, and the ~8.5x Varonis multiple (headline basis; ~7.7x on equity value) came from a financial-sponsor-owned buyer, not a hype-cycle strategic. The largest security deal on record, CrowdStrike–Zscaler (~$43.9B EV), shows platform buyers still pay for breadth late in the cycle.[^crwd-zs]
3. **Unstructured data is the open frontier.** Platform catalogs govern tables well and documents poorly. The vendors that classify files, email and SaaS content cover the data AI consumes most.
4. **Neutrality has real demand.** Multi-platform enterprises do not want their governance owned by their warehouse vendor, which leaves room for at least one or two independent catalogs.

## Risks / bear case and open questions

1. **Bundling.** Unity Catalog, Horizon and Purview arrive at zero marginal price. The independent catalog market could shrink to the largest regulated multi-platform estates.
2. **Valuation overhang.** The 2021–22 catalog marks ($5.25B, $1.7B) probably sit above today's clearing prices, and down rounds or structured exits are plausible. Cyera's $12B prices in near-flawless execution. Its flat September 2026 extension suggests the step-ups have paused. Public security and data-protection multiples also fell between October and December 2026 (Rubrik 16.0x to 12.1x EV/NTM), so private marks now sit further above public comparables.[^cyera-gext][^comps]
3. **Feature, not company.** Most DSPM deals were tuck-ins at undisclosed prices, which suggests buyers see DSPM as a feature. Varonis is the exception because it is a scaled business with a converted SaaS base.
4. **Scanning cost and accuracy.** Content scanning at petabyte scale is expensive, and false positives erode trust. Vendors that sample aggressively miss things, and vendors that do not sample cost too much.
5. **Concentration of buyers.** If CrowdStrike–Zscaler closes, fewer security platforms will be bidding for scaled data-security assets, which weakens exit pricing for independents.[^crwd-zs]
6. **Open questions.** Now that Proofpoint owns Varonis, does it sell data security as a separate product or bundle it with email and insider-risk tools? Does ServiceNow keep data.world as a standalone catalog? Does Salesforce keep Informatica's catalog neutral toward Snowflake and Databricks? Does Cyera IPO, or sell to a security platform?[^varonis-proxy]

## Relevance to Everpure

**What Everpure said, publicly.** On 2026-02-23, the day it renamed itself, Pure Storage announced the intent to acquire 1touch. It described 1touch as data-intelligence software that discovers, classifies and adds semantic context to data, and framed the goal as moving customers from controlling their data to understanding it, so it becomes "AI-ready."[^ep-wwt] The deal closed on 2026-05-07 for $125.0M in cash (GAAP, per 10-Q).[^ep-10q] At Accelerate in June 2026 the technology relaunched as **Data Intelligence**. Trade coverage says it discovers and classifies structured and unstructured data across Everpure arrays, third-party storage, public clouds and SaaS without copying the data.[^ep-cw] A 2026-09-30 release, with availability stated for October 2026, added native MCP integration, so AI agents and security tools can query live catalogs in natural language and see each dataset's sensitivity class. It also added "privacy-first" file intelligence, which reports who can reach each file share and how stale it is without reading file contents, and turnkey deployment through Pure1. Trade coverage called the latter a metadata-only File Edition.[^ep-dm][^ep-oct] The Q3 FY2027 results (2026-11-18) list Data Intelligence under an "Advancing Data Primacy" heading but disclose no separate revenue for it. The only 1touch-specific figure is $125.3M of net acquisition cash in the nine-month cash-flow statement; goodwill rose from $365.1M to $462.3M.[^ep-q3]

**Sizing the bet.** $125.0M is about 0.3% of Everpure's $37.19B market cap (2026-12-02) and about 20% of its FY2026 free cash flow of $616M (non-GAAP; FY2026 ≈ Feb 2025–Jan 2026). Against the current year it is smaller still: Everpure guides FY2027 non-GAAP operating income to $1.08–1.09B.[^ep-comps][^ep-q4][^ep-q3] It is about one-fourteenth of Veeam's price for Securiti, about one-eighth of Cyera's for Oasis, and about 2% of Proofpoint's for Varonis. Everpure bought the discovery and classification core and its connectors, not a security sales force or a privacy-operations suite.

| Counterparty | Relationship today (public info) | Options a strategy team might evaluate |
|---|---|---|
| Cyera, BigID, Sentra | Overlap on discovery and classification | Partner: feed storage-side tags into their posture engines; avoid a CISO-led head-to-head |
| Varonis (Proofpoint) | Overlap on unstructured file data | Watch the Proofpoint integration (closed 2026-12-28); Varonis's on-prem file heritage is closest to Everpure's installed base |
| CrowdStrike (with Zscaler, pending), Palo Alto | Security platforms adding data protection and AI-agent tooling | Partner: offer storage-side sensitivity tags and file-access signals as inputs to platform DLP and agent controls, through standard interfaces (MCP, APIs) |
| Veeam–Securiti, Rubrik, Commvault, Cohesity | Backup partners on Everpure arrays and competitors in data intelligence | Co-exist: primary-data classification vs backup-copy classification; agree whose tags win |
| Unity Catalog, Horizon, Purview, Knowledge Catalog | Enforcement points; Databricks Storage Ecosystem partnership ([Ch 25](ch25-databricks.md)) | Integrate: publish Data Intelligence tags where policy is enforced |
| Collibra, Alation, Atlan | Business-context layer above storage | Integrate: supply content-level classification that metadata crawlers cannot produce |

*Figure 33.10 — Compete and partner map for Everpure Data Intelligence. These are options based on public information only, not statements about Everpure plans.*

> **Bridge: EDA.** A business catalog is to a data estate what design-data-management tools are to a chip team: they track which version of which block went into which tapeout, who owns it and what it depends on. Those tools became valuable inside EDA suites because they sit next to the design flow. Storage-resident classification makes the same bet, that context is worth more next to the bytes than in a separate portal.

> **Storage bridge.** A primary array sees shadow copies (snapshots, clones, scratch volumes) that no catalog registered. That is the structural argument for classification in storage. The constraints are scan load on production systems and writing tags out to external catalogs. See the companion *Everpure Tech Atlas* for snapshot and metadata mechanics.

## Conversation playbook

**Three questions for governance or DSPM vendor executives or partners**

1. "What share of new ARR comes from customers already running Unity Catalog, Horizon or Purview, and what do they buy from you on top?" *A good answer* names specific capabilities, such as cross-platform lineage or unstructured coverage, and gives a win-rate or attach trend rather than "we're complementary."
2. "What is your scanning cost per terabyte classified, and how has sampling changed gross margin?" *A good answer* separates first scan from incremental scans and admits the accuracy trade-off.
3. "Which buyer type has approached you or your peers: security platform, backup vendor, storage vendor or application vendor? What did each value?" *A good answer* distinguishes channel synergy from technology value.

**Three questions for engineers or partner architects**

1. "How do your classifications get written back to the enforcement point: Unity Catalog tags, Snowflake tags, Purview labels?" *Good:* named APIs, sync latency and conflict rules.
2. "For unstructured data, do you read content in place or copy it out, and what load does a full scan put on a primary array?" *Good:* concrete throughput limits and throttling controls.
3. "How do you resolve detections to an individual for DSAR (data-subject request) and erasure, across structured and unstructured stores?" *Good:* entity-resolution method and measured precision.

**What good answers sound like.** They state the buyer (CDO or CISO), the pricing unit, and where tags are enforced. They admit that platform catalogs are "good enough" for single-platform shops and place the vendor's value in breadth or content depth.

**Don't say this**

- "Collibra is worth $5B." *That is a 2021 private mark; no priced round has been found since.*
- "Cyera trades at 80x ARR." *The ~80x figure was press-reported and disputed by the company, and Cyera is private, so it does not trade.*
- "Proofpoint paid $5.7B for Varonis." *About $6.3B is the transaction (headline) value and ~$5.71B the equity value; say which basis you mean.*
- "Everpure bought a DSPM company to compete with Cyera." *Public statements frame 1touch as discovery, classification and semantic context for AI-ready data, not as a security product.*
- "Unity Catalog makes business catalogs obsolete." *It squeezes them; multi-platform enterprises still buy neutral catalogs.*
- "Varonis is still an independent public company." *Proofpoint, owned by Thoma Bravo, closed the purchase on 2026-12-28, earlier than the first-half-2027 date given at signing.*
- "Zscaler is a likely buyer of a DSPM vendor." *It is the target of CrowdStrike's pending all-stock deal (~$43.9B enterprise value), announced 2026-11-23.*
- "Cyera keeps marking up every six months." *The September 2026 $400M extension was flat at "over $12B".*

## Key terms

- [Business catalog](../glossary.md#business-catalog) — a searchable inventory of data assets with business definitions, owners and certifications.
- [Data catalog](../glossary.md#data-catalog) — the registry of data assets, owners, lineage and access policies across the stack.
- [Technical catalog](../glossary.md#technical-catalog) — the metastore on the query hot path that holds table metadata and enforces access.
- [Active metadata](../glossary.md#active-metadata) — metadata that triggers actions (alerts, policy changes, agent context) instead of only being displayed.
- [Data security posture management](../glossary.md#data-security-posture-management) — continuous discovery of sensitive data, who can reach it and where it is exposed.
- [Data classification](../glossary.md#data-classification) — labelling data by content and sensitivity so policy can act on it.
- [Data access governance](../glossary.md#data-access-governance) — analysing and right-sizing who can access which data, especially file shares and SaaS.
- [Data loss prevention](../glossary.md#data-loss-prevention) — controls that detect and block sensitive data leaving approved boundaries.
- [Data detection and response](../glossary.md#data-detection-and-response) — real-time alerting on unusual access to sensitive data.
- [Attribute-based access control](../glossary.md#attribute-based-access-control) — policy evaluated against tags on data and attributes of users.
- [Agentless scanning](../glossary.md#agentless-scanning) — scanning cloud data through provider APIs and snapshots without installing software on hosts.
- [Shadow data](../glossary.md#shadow-data) — copies of data that exist outside governed, inventoried systems.
- [Model Context Protocol](../glossary.md#model-context-protocol) — an open protocol for connecting AI agents to tools and data sources.
- [Precedent transaction](../glossary.md#precedent-transaction) — a past acquisition used as a valuation benchmark via its implied multiple.
- [Take-private](../glossary.md#take-private) — acquisition of a public company, often by a private-equity-backed buyer, that delists it.
- [Unity Catalog](../glossary.md#unity-catalog) — Databricks' governance catalog for data and AI assets.

## Sources

[^collibra]: CNBC, "Collibra doubles valuation as investors chase next cloud winner," https://www.cnbc.com/2021/11/09/collibra-doubles-valuation-as-investors-chase-next-cloud-winner.html, published 2021-11-09; retrieved 2026-11-01 (per `data/private_funding.csv`; $250M Series G at $5.25B post-money, press-reported). No later priced round found (`meta/research-notes-funding.md`).
[^alation]: Blocks & Files, "Alation E round," https://blocksandfiles.com/2022/11/03/alation-e-round/, published 2022-11-03; retrieved 2026-11-01 ($123M Series E at $1.7B, total raised $340M, press-reported).
[^atlan]: Datanami, "Atlan plants itself in the middle of the data governance map with $105M round," https://www.datanami.com/2024/05/09/atlan-plants-itself-in-the-middle-of-the-data-governance-map-with-105m-round, published 2024-05-09; retrieved 2026-11-01 ($105M Series C at $750M, GIC and Meritech; no 2025–26 round confirmed).
[^dataworld]: TechCrunch, "ServiceNow acquires data.world two months after acquiring Moveworks," https://techcrunch.com/2025/05/07/servicenow-acquires-data-world-two-months-after-acquiring-moveworks, published 2025-05-07; retrieved 2026-11-01. Terms undisclosed. Closing: see the ServiceNow press-room note below.
[^now-wdf]: ServiceNow investor-relations releases on Workflow Data Fabric (introduced 2024-10-23) and RaptorDB Pro, and Knowledge 2025 announcements (Workflow Data Network, data.world agreement), ServiceNow IR PDFs at s205.q4cdn.com/537566246/; Constellation Research, constellationr.com; retrieved 2026-11-01 via `meta/verified-facts.md` #18. Company-stated.
[^crm-q2fy27]: Salesforce, Q2 FY2027 results and investor deck (quarter ended 2026-07-31): Data 360 ARR $2.4B including $1.1B Informatica Cloud ARR, company-stated, https://s205.q4cdn.com/626266368/files/doc_financials/2027/q2/, published 2026-08-26; retrieved 2026-11-01 via `meta/verified-facts.md` #19.
[^infa-close]: Salesforce via Business Wire (FinancialContent), "Salesforce Completes Acquisition of Informatica," https://markets.financialcontent.com/clarkebroadcasting.mymotherlode/article/bizwire-2025-11-18-salesforce-completes-acquisition-of-informatica, published 2025-11-18; Bloomberg Law, "Salesforce Reaches an $8 Billion Deal to Buy Informatica," https://news.bloomberglaw.com/tech-and-telecom-law/salesforce-agrees-to-buy-informatica-in-deal-worth-8-billion, published 2025-05-27; retrieved 2026-11-01. Informatica CY2024 revenue for the ~4.9x estimate: see the next note.
[^infa-ipu]: Informatica blogs, "Announcing Consumption Pricing for Informatica Intelligent Data Management Cloud," https://www.informatica.com/blogs/announcing-consumption-pricing-for-informatica-intelligent-data-management-cloud.html, publication date not captured; retrieved 2026-11-01.
[^varonis-8k]: Varonis Systems, Inc., Form 8-K Exhibit 99.1 (merger agreement with Proofpoint), SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0001361113/000121390026109901/ea030861001ex99-1.htm, published 2026-10-15; SiliconANGLE, "Proofpoint agrees to buy data security company Varonis for $6.3B in cash," https://siliconangle.com/2026/10/15/proofpoint-agrees-to-buy-data-security-company-varonis-for-6-3b-in-cash/, published 2026-10-15; retrieved 2026-11-01. $49.75/share cash; ~$6.3B is the transaction value (headline) and ~$5.71B the equity value (8-K; `meta/verified-facts.md` #14); at signing, close was expected in 1H 2027. Multiples are our estimates from `data/public_comps.csv`.
[^varonis-q2]: Varonis Systems, "Varonis Announces Second Quarter 2026 Financial Results," https://s203.q4cdn.com/582009126/files/doc_news/Varonis-Announces-Second-Quarter-2026-Financial-Results-2026.pdf, published 2026-07-28; retrieved 2026-11-01. GAAP revenue; SaaS ARR and renewal rate company-stated; gross margin non-GAAP (per `data/public_comps.csv`).
[^comps]: Atlas dataset `data/public_comps.csv` (Varonis, Rubrik, Commvault, Dynatrace, Everpure rows), as_of 2026-12-02, citing stockanalysis.com statistics pages, e.g., https://stockanalysis.com/stocks/vrns/statistics/ and https://stockanalysis.com/stocks/rbrk/statistics/ (VRNS close $49.19; cash and investments $938M; debt $528M); earlier snapshot 2026-10-01 to 2026-11-01 for the October multiples quoted; retrieved 2026-12-03. NTM revenue is a guidance or TTM proxy (estimate).
[^securiti]: Veeam via Business Wire, "Veeam Completes Acquisition of Securiti AI to Create the Industry's First Trusted Data Platform for Accelerating Safe AI at Scale," https://www.businesswire.com/news/home/20251211040418/en/Veeam-Completes-Acquisition-of-Securiti-AI-to-Create-the-Industrys-First-Trusted-Data-Platform-for-Accelerating-Safe-AI-at-Scale, published 2025-12-11; retrieved 2026-11-01. $1.725B disclosed; ~600 employees and Rehan Jalil's role company-stated; announced 2025-10-21 and completed 2025-12-11 per the corrected `data/ma_deals.csv` row (retrieved 2026-12-03).
[^dig]: Palo Alto Networks, Form 10-Q for the quarter ended 2024-01-31, https://www.sec.gov/Archives/edgar/data/1327567/000132756724000005/panw-20240131.htm, filed 2024-02-21 (total purchase consideration $255.4M, of which $247.6M cash; closed 2023-12-05; GAAP); Palo Alto Networks press release, https://www.paloaltonetworks.com/company/press/2023/palo-alto-networks--announces-intent-to-acquire-cloud-security-start-up-dig-security, published 2023-10-31 (announcement); retrieved 2026-12-30. The ~$400M headline appears in the press and on the company's own acquisitions page, https://www.paloaltonetworks.com/cyberpedia/palo-alto-networks-strategic-acquisitions, but is not the accounting price. Replacement equity worth $72.0M was also issued, of which $7.8M counts as consideration and the rest is expensed later.
[^normalyze]: Proofpoint, "Proofpoint Signs Definitive Agreement to Acquire Normalyze," https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-signs-definitive-agreement-acquire-normalyze, published 2024-10-29; retrieved 2026-11-01. Terms undisclosed.
[^cyera-d]: Cyera press release, "Data Security Leader Cyera Secures $300 Million in Series D Funding, Reaching a $3 Billion Valuation," https://www.cyera.com/press-releases/data-security-leader-cyera-secures-300-million-in-series-d-funding-reaching-a-3-billion-valuation, published 2024-11-20; retrieved 2026-12-30. Led by Accel and Sapphire Ventures; valuation company-stated.
[^cyera-e]: SiliconANGLE, "AI-native data security firm Cyera raises $540M at $6B valuation," https://siliconangle.com/2025/06/11/ai-native-data-security-firm-cyera-raises-540m-6b-valuation, published 2025-06-11; retrieved 2026-12-30. Series E led by Georgian, Greenoaks and Lightspeed Venture Partners; press-reported.
[^cyera-f]: StorageNewsletter, "Cyera raised $400 million at $9 billion valuation," https://www.storagenewsletter.com/2026/01/06/cyera-raised-400-million-at-9-billion-valuation/, published 2026-01-06; retrieved 2026-11-01 (Blackstone-led; total >$1.7B raised, press-reported).
[^cyera-g]: Cyera press release, "Cyera raises $600 million at $12 billion valuation to continue building the trust layer for the AI era," https://www.cyera.com/press-releases/cyera-raises-600-million-at-12-billion-valuation-to-continue-building-the-trust-layer-for-the-ai-era, published 2026-06-10; SecurityWeek, "Cyera raises $600 million at $12 billion valuation," https://www.securityweek.com/cyera-raises-600-million-at-12-billion-valuation/amp/, published 2026-06; retrieved 2026-12-03. Valuation company-stated; Evolution Equity Partners lead per `data/private_funding.csv`; the ~80x ARR multiple was press-reported and disputed by a Cyera spokesperson.
[^cyera-trail]: Cyera, "Cyera acquires Trail Security for $162M, redefining AI-powered data security with comprehensive data loss prevention," https://www.cyera.com/press-releases/cyera-acquires-trail-security-for-162m-redefining-ai-powered-data-security-with-comprehensive-data-loss-prevention, published 2024-10-17; retrieved 2026-11-01.
[^aws-mkt]: AWS Marketplace public offers, 12-month list prices: Cyera Cloud Data Security Platform, https://aws.amazon.com/marketplace/pp/prodview-mc6f4tbu6otj4; BigID Next ("Discovery Foundation L1"), https://aws.amazon.com/marketplace/pp/prodview-amwni2x4cfajs; Collibra Data Intelligence Platform, https://aws.amazon.com/marketplace/pp/prodview-6gqg3yc2e2rsu; Alation Data Catalog ("starting at"), https://aws.amazon.com/marketplace/pp/prodview-ylge6fq43dtg6; Atlan (private offer only), https://aws.amazon.com/marketplace/pp/prodview-4qh23e5eiqwow; live pages, retrieved 2026-12-30. List prices, not what large customers pay.
[^bigid]: Foley & Lardner, "Foley represents Riverwood Capital as lead investor in Series E round for BigID," https://www.foley.com/news/2024/03/foley-represents-riverwood-capital-as-lead-investor-in-series-e-round-for-bigid/, published 2024-03; retrieved 2026-11-01. $60M; valued "over $1B" (company-stated).
[^sentra]: Sentra via Business Wire, Series B announcement, https://www.businesswire.com/news/home/20250422569273/en, published 2025-04-22; retrieved 2026-11-01 ($50M led by Key1 Capital; >$100M total raised, company-stated).
[^immuta]: Immuta via Business Wire, "Immuta Raises $100 Million in Series E Funding," https://www.businesswire.com/news/home/20220608005624/en, published 2022-06-08; Immuta newsroom, https://www.immuta.com/newsroom/press-releases/; retrieved 2026-11-01.
[^privacera]: Insight Partners, "Privacera Secures $50 Million Series B…," https://www.insightpartners.com/ideas/privacera-secures-50-million-series-b-advances-cloud-first-data-governance-and-security-across-global-organizations/, published 2021-03; retrieved 2026-11-01.
[^dspm-tuckins]: Tenable Holdings, Form 10-Q for the quarter ended 2024-09-30 (Eureka: $29.2M cash, net of $0.4M cash acquired), https://www.sec.gov/Archives/edgar/data/1660280/000166028024000153/tenb-20240930.htm, published 2024-11; retrieved 2026-11-01. CrowdStrike, Form 10-Q for the quarter ended 2024-04-30 (Flow Security: closed 2024-03-26, $96.4M cash, net of $0.8M cash acquired, plus $0.5M of replacement awards), https://www.sec.gov/Archives/edgar/data/1535527/000153552724000013/crwd-20240430.htm, filed 2024-06-05; Rubrik, Form 10-K for fiscal 2025 (ended 2025-01-31), https://www.sec.gov/Archives/edgar/data/1943896/000194389625000012/rbrk-20250131.htm, filed 2025-03-20 (Laminar: acquired August 2023 for purchase consideration of $104.9M, of which $90.8M cash and the rest stock; a further $23.8M held back is expensed as service pay; GAAP); TechCrunch, https://techcrunch.com/2023/08/08/rubrik-laminar-cloud-security/, published 2023-08-08 (announcement); retrieved 2026-12-30.
[^okera]: Futurum Group, "Databricks Acquires Okera," https://futurumgroup.com/insights/databricks-acquires-okera, published 2023-05; retrieved 2026-11-01.
[^tabular]: TechCrunch, "Databricks reportedly paid $2 billion in Tabular acquisition," https://techcrunch.com/2024/08/14/databricks-reportedly-paid-2-billion-in-tabular-acquisition, published 2024-08-14; Databricks press release (team of ~40), https://www.databricks.com/company/newsroom/press-releases/databricks-agrees-acquire-tabular-company-founded-original-creators, published 2024-06-04; retrieved 2026-11-01.
[^select-star]: Snowflake blog, "Snowflake to acquire Select Star," https://www.snowflake.com/en/blog/snowflake-acquire-select-star/, published 2025-11; retrieved 2026-11-01. Terms undisclosed.
[^natoma]: Snowflake Inc., Form 10-Q for the quarter ended 2026-07-31 (Natoma Labs closed 2026-06-03; preliminary purchase consideration $128.3M, mostly stock), https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000037/snow-20260731.htm; Snowflake IR release (announced 2026-05-27), https://investors.snowflake.com/news/news-details/2026/Snowflake-Announces-Intent-to-Acquire-Natoma-Providing-Secure-Connectivity-For-The-Agentic-Enterprise/default.aspx; via `data/ma_deals.csv` (corrected row); retrieved 2026-12-03. The $128.3M figure came from a search extract of the 10-Q per `meta/refresh-2026-12/r3-ma-findings.md`.
[^metaplane]: Datadog, "Datadog Brings Observability to Data Teams by Acquiring Metaplane," https://www.datadoghq.com/about/latest-news/press-releases/datadog-metaplane-acquisition/, published 2025-04-23; retrieved 2026-11-01. Terms undisclosed.
[^boomi]: iTWire (Business Wire), "Boomi acquires Elementary Data to bring trusted, governed data to the AI era," https://itwire.com/it-industry-news/deals/boomi-acquires-elementary-data-to-bring-trusted-governed-data-to-the-ai-era, published 2026-10-19; Calcalist, https://www.calcalistech.com/ctechnews/article/b1zgj8mnzg, 2026-10 ($40–45M, press-reported); retrieved 2026-11-01.
[^chronosphere]: SecurityWeek, "Palo Alto Networks to acquire observability platform Chronosphere in $3.35 billion deal," https://securityweek.com/palo-alto-networks-to-acquire-observability-platform-chronosphere-in-3-35-billion-deal/, published 2025-11-19; retrieved 2026-11-01. ~21x ARR per Calcalist (press-reported, per `data/ma_deals.csv`).
[^cohesity]: Cohesity, press release on completing the Veritas data-protection combination, https://www.cohesity.com/press/, published 2024-12-10; retrieved 2026-11-01 (per `data/ma_deals.csv`; combined-company valuation >$7B is not a deal price).
[^ep-wwt]: World Wide Technology (reposting Pure Storage press release), "Pure Storage rebrands to Everpure and announces intent to acquire 1touch," https://www.wwt.com/news/pure-storage-rebrands-to-everpure-and-announces-intent-to-acquire-1touch, published 2026-02-23; retrieved 2026-11-01.
[^ep-10q]: Everpure, Inc., Form 10-Q for the quarter ended 2026-05-03 (1touch closed 2026-05-07; $125.0M stated cash consideration, subject to adjustments and escrow), SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0001474432/000147443226000061/pstg-20260503.htm, published 2026-06; Cleary Gottlieb, "Everpure Completes Acquisition of 1touch," https://www.clearygottlieb.com/news-and-insights/news-listing/everpure-completes-acquisition-of-1touch, published 2026-05-11; retrieved 2026-11-01.
[^ep-cw]: Computer Weekly, "Everpure aims to bridge AI data gap with Universal Data Intelligence," https://www.computerweekly.com/news/366644438/Everpure-aims-to-bridge-AI-data-gap-with-Universal-Data-Intelligence, published 2026-06; Everpure via PR Newswire, "Everpure Unveils Data-Primacy Architecture for the AI Era," https://www.prnewswire.com/news-releases/everpure-unveils-data-primacy-architecture-for-the-ai-era-302803097.html, published 2026-06-17; retrieved 2026-11-01.
[^ep-oct]: HPCwire/AIwire, "Everpure enhances Data Intelligence to bolster customer AI projects," https://www.hpcwire.com/aiwire/2026/10/07/verpure-enhances-data-intelligence-to-bolster-customer-ai-projects/, published 2026-10-07; retrieved 2026-11-01 (trade press).
[^ep-comps]: Atlas dataset `data/public_comps.csv`, Everpure row: market cap $37.19B as of 2026-12-02 (close $111.62), from https://stockanalysis.com/stocks/p/statistics/; earlier snapshot $43.79B as of 2026-10-01; retrieved 2026-12-03. 0.3% = $125.0M ÷ $37.19B (estimate).
[^ep-q4]: Everpure, Q4 FY2026 earnings press release (8-K Ex. 99.1), https://www.sec.gov/Archives/edgar/data/1474432/000147443226000015/pstg-ex991q4fy2026.htm, published 2026-02-25; retrieved 2026-11-01. FY2026 free cash flow $616M (non-GAAP).
[^purview-dspm]: Microsoft Learn, "Microsoft Purview Data Security Posture Management (DSPM) for AI," https://learn.microsoft.com/en-us/purview/dspm-for-ai, living document; retrieved 2026-11-01.
[^gcp-kc]: Google Cloud docs, "Knowledge Catalog (formerly Dataplex) overview," https://docs.cloud.google.com/dataplex/docs/overview, accessed 2026-11-01; retrieved 2026-11-01.
[^uc-2026]: Databricks blog, "What's new with Unity Catalog at Data + AI Summit 2026," https://www.databricks.com/blog/whats-new-unity-catalog-data-ai-summit-2026, published 2026-06; retrieved 2026-11-01.
[^horizon-irc]: Snowflake documentation, "Access Apache Iceberg tables with an external engine through Snowflake Horizon Catalog," https://docs.snowflake.com/en/user-guide/tables-iceberg-access-using-external-query-engine-snowflake-horizon, n.d.; retrieved 2026-11-01 (0.5 credits per million calls, planned 2026, list price subject to change).
[^macie]: AWS, "Amazon Macie pricing," https://aws.amazon.com/macie/pricing/, living document; US East list prices from the AWS price file, https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/macie/USD/current/macie.json: $1.00/GB for the first 50 TB a month, $0.50/GB for the next 450 TB, $0.25/GB above 500 TB; retrieved 2026-12-30. About $0.4M per PB is our arithmetic (estimate).
[^gsdp]: Google Cloud, "Sensitive Data Protection pricing," https://cloud.google.com/sensitive-data-protection/pricing, living document; retrieved 2026-11-01.
[^bg]: Founding years and headquarters are from public company profiles and were not individually re-opened. CEOs: Collibra, https://www.collibra.com/company/leadership; Alation release, https://www.alation.com/news-and-press/alation-appoints-rick-baker-as-chief-operating-officer/, 2026-04-07; Atlan, https://atlan.com/context-and-chaos/experts/prukalpa-sankar/; Cyera, https://www.cyera.com/about; BigID in Globes, https://en.globes.co.il/en/article-1001544054, 2026-05-26; Varonis in the merger release of 2026-10-15 (see the Varonis 8-K note); Sentra, https://www.sentra.io/about; Immuta, https://www.immuta.com/company/; retrieved 2026-12-30. Alation–Numbers Station is sourced in its own note.
[^bigid-cuts]: Globes, "AI forces Israeli unicorn BigID to lay off 150," https://en.globes.co.il/en/article-1001544054, published 2026-05-26; CTech (Calcalist), https://www.calcalistech.com/ctechnews/article/b1lzc87ezl, published 2026-05-26 (about 20% of staff; the company calls it a move to an AI-first operating model); retrieved 2026-12-30. Press-reported.
[^varonis-proxy]: Varonis Systems, Inc., Definitive Proxy Statement (DEFM14A), SEC EDGAR, https://www.sec.gov/Archives/edgar/data/1361113/000121390026120640/ea0310652-03.htm, filed 2026-11-16; Varonis PREM14A, https://www.sec.gov/Archives/edgar/data/0001361113/000121390026116540/ea0310652-01.htm, filed 2026-11-05; retrieved 2026-12-03. Total funds required ~$6,315M including fees and expenses, repayment of certain existing debt and amounts payable on convertible notes; $3,861M committed equity; up to $1.25B committed debt (JPMorgan, UBS; no financing condition); special meeting 2026-12-22 (record date 2026-11-16); HSR filed 2026-10-19; clearances in Australia, France, Italy, Luxembourg and the UK; termination fees $211.7M (company) and $423.3M (parent). Disclosed. Closed 2026-12-28: Proofpoint press release, https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-completes-acquisition-varonis, published 2026-12-28; stockholder approval on 2026-12-22: Varonis Form 8-K, https://www.sec.gov/Archives/edgar/data/1361113/000121390026131948/ea0316198-8k_varonis.htm; retrieved 2026-12-30.
[^varonis-q3]: Varonis Systems, "Varonis Announces Third Quarter 2026 Financial Results" (Finviz reprint), https://finviz.com/news/414720/varonis-announces-third-quarter-2026-financial-results, published 2026-11-03; via `data/public_comps.csv`; retrieved 2026-12-03. Revenue $189.5M GAAP (growth vs $161.6M is our arithmetic); SaaS ARR $774.6M (+42%; +24% excluding conversions) company-stated; no call or guidance because of the pending merger.
[^cyera-gext]: Goldman Sachs Asset Management press release, "Cyera ... $400M investment ... agentic enterprise," https://am.gs.com/en-au/advisors/news/press-release/2026/cyera-goldman-sachs-400m-investment-agentic-enterprise, published 2026-09-22; via `data/private_funding.csv`; retrieved 2026-12-03. "Valued at over $12 billion" (company-stated); unchanged share price and ~$1.4B raised in 2026 press-reported (TNW). Total raised >$2.7B is our sum of CSV rows.
[^cyera-oasis]: TechCrunch, "Cyera agrees to acquire Oasis Security for $1B to safeguard proliferating AI agents," https://techcrunch.com/2026/07/28/cyera-agrees-to-acquire-Oasis-Security-for-1B-to-safeguard-proliferating-ai-agents/, published 2026-07-28; SecurityWeek, "Cyera acquiring Oasis Security in $1 billion deal," https://www.securityweek.com/cyera-acquiring-oasis-security-in-1-billion-deal/, 2026-07; retrieved 2026-12-03. Cyera, "Cyera Completes Acquisition of Oasis Security," https://www.cyera.com/press-releases/cyera-completes-acquisition-of-oasis-security, published 2026-09-03; retrieved 2026-12-30 (completion; value of $1 billion, company-stated). ~$700M cash plus stock per Calcalist (press-reported); announced as a letter of intent.
[^crwd-zs]: CrowdStrike/Zscaler joint release, Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001535527/000110465926130785/tm2630454d1_ex99-1.htm, published 2026-11-23; Zscaler 8-K/425, https://www.sec.gov/Archives/edgar/data/0001713683/000119312526471211/d115803dex991.htm; `meta/verified-facts.md` item 23; retrieved 2026-12-03. All-stock, 1.135 CRWD shares per ZS share (~$260.41; ~34% premium to the 2026-11-20 close); ~$43.9B enterprise value (disclosed); ~84.1%/15.9% pro forma ownership; voting agreement by Jay Chaudhry (~34% holder); $1.4B termination fee payable by Zscaler in specified cases (CrowdStrike 10-Q); close expected 2H CrowdStrike FY2028 (Aug 2027–Jan 2028; CrowdStrike FY ends Jan 31).
[^crwd-ai]: CrowdStrike press releases, "CrowdStrike to Acquire Fiddler to Deliver Agent Observability," https://www.crowdstrike.com/en-us/press-releases/crowdstrike-to-acquire-fiddler-to-deliver-agent-observability/, and "CrowdStrike to acquire Dreadnode," https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-acquire-dreadnode-advance-ai-trust-and-deliver, both published 2026-11-03; CrowdStrike Form 10-Q for the quarter ended 2026-10-31, https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000038/crwd-20261031.htm; via `data/ma_deals.csv`; retrieved 2026-12-03. Fiddler $400.0M base consideration (disclosed; close expected Q4 CrowdStrike FY2027, Nov 2026–Jan 2027); Dreadnode $77.2M total ($74.6M cash net of cash acquired plus $2.6M replacement awards; disclosed), closed 2026-11-20.
[^panw-ac]: Palo Alto Networks, Form 8-K Ex. 99.2, https://www.sec.gov/Archives/edgar/data/0001327567/000132756726000030/ex992pressrelease_november.htm, published 2026-11-18; CSO Online, "Palo Alto Networks bets $4.5B on enterprise AI with Applied Compute acquisition," https://csoonline.com/article/4250669/palo-alto-networks-bets-4-5b-on-enterprise-ai-with-applied-compute-acquisition.html, published 2026-11-18; via `data/ma_deals.csv`; retrieved 2026-12-03. $4.5B all-stock, subject to adjustments (disclosed); close expected PANW fiscal Q3 2027 (Feb–Apr 2027; PANW FY ends Jul 31). Applied Compute's $100M annualised run-rate and $3.25B valuation (2026-11-02) are company-stated per press summaries; ~45x is our estimate.
[^dt-arize]: Dynatrace press releases, "Dynatrace intends to acquire Arize," https://www.dynatrace.com/news/press-release/dynatrace-intends-to-acquire-arize/, published 2026-08-13, and "Dynatrace completes acquisition of Arize," https://dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize, published 2026-10-01; Dynatrace Q2 FY2027 release (Finviz reprint), https://finviz.com/news/414002/dynatrace-reports-second-quarter-fiscal-year-2027-financial-results, published 2026-11-03; retrieved 2026-12-03. $915M subject to adjustments (~$815M cash); ~200bp of the FY2027 ARR guide (company-stated; Dynatrace FY ends Mar 31).
[^collibra-trail]: Collibra press release, "Collibra acquires trail ML to automate AI governance from policy to production," https://www.collibra.com/company/newsroom/press-releases/collibra-acquires-trail-ml-to-automate-ai-governance-from-policy-to-production, published 2026-10-05; via `data/ma_deals.csv`; retrieved 2026-12-03. Terms undisclosed.
[^commvault-satori]: Commvault press release, "Commvault Announces Intent to Acquire Data and AI Security Company Satori Cyber," https://www.commvault.com/news/commvault-announces-intent-to-acquire-data-and-ai-security-company-satori-cyber, published 2025-07-24; Commvault blog, "Commvault closes acquisition of Satori," https://www.commvault.com/blogs/commvault-closes-acquisition-of-satori, 2025; Commvault Form 8-K (Q2 FY2026 release noting completion), https://www.sec.gov/Archives/edgar/data/1169561/000116956125000083/q2fy26pressrelease.htm; retrieved 2026-12-03. Terms undisclosed.
[^alation-ns]: Alation press release, "Alation Acquires Numbers Station, Unlocking a New Era of Agentic Workflows," https://www.alation.com/news-and-press/alation-acquires-numbers-station-unlocking-new-era-of-agentic-workflows/, published 2025-05-20; GeekWire, https://www.geekwire.com/2025/alation-acquires-numbers-station-an-ai-data-analysis-startup-backed-by-madrona/, 2025-05-20 (18-person team, press-reported); retrieved 2026-12-03. Terms undisclosed.
[^infa-fy24]: Informatica Inc., Form 8-K Ex. 99.1, "Informatica Reports Fourth Quarter and Full-Year 2024 Financial Results," https://www.sec.gov/Archives/edgar/data/0001868778/000186877825000004/infa-2024q4x8k_ex991.htm, published 2025-02-13; retrieved 2026-12-03. FY2024 (calendar) GAAP total revenue $1.64B (+2.8%).
[^now-dw-close]: ServiceNow, second-quarter 2025 results (Form 8-K, Ex. 99.1), https://www.sec.gov/Archives/edgar/data/1373715/000137371525000274/erq2fy25.htm, published 2025-07-23 (data.world closed in July 2025); ServiceNow Form 10-K for 2025, https://www.sec.gov/Archives/edgar/data/1373715/000137371526000007/now-20251231.htm, filed 2026-01-29 (same month; not material); retrieved 2026-12-30. The exact day is not disclosed. ServiceNow, "Pyramid Analytics" (announced 2026-02-12; closed 2026-03-10), https://www.servicenow.com/workflow/news/pyramid-analytics-expanding-data-driven-ai.html; via `data/ma_deals.csv`; retrieved 2026-12-03.
[^onetouch-profile]: PitchBook company profile, "1touch.io," https://pitchbook.com/profiles/company/227656-99, n.d.; Start-Up Nation Central, "1touch.io," https://finder.startupnationcentral.org/company_page/1touch-io, n.d.; retrieved 2026-12-03. Founded 2017; New York headquarters with Israeli operations (aggregator profiles; not a company filing).
[^ep-dm]: Everpure press release, "Everpure Announces New Data Management Capabilities for Production AI at Scale," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-new-data-management-capabilities-for-production-ai.html, published 2026-09-30 (PR Newswire mirror https://www.prnewswire.com/news-releases/everpure-announces-new-data-management-capabilities-for-production-ai-at-scale-302893569.html); retrieved 2026-12-03. Availability in October 2026 company-stated.
[^ep-q3]: Everpure, Form 8-K Ex. 99.1, "Everpure Announces Third Quarter Fiscal 2027 Financial Results," https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm, published 2026-11-18; `meta/verified-facts.md` item 25; retrieved 2026-12-03. Quarter ended 2026-11-01 (FY2027 ≈ Feb 2026–Jan 2027); nine-month net acquisition cash $125.3M and goodwill $462.3M (from $365.1M), GAAP; FY2027 non-GAAP operating income guide $1.08–1.09B (company guidance).
[^ignite26]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/, published 2026-11-17; retrieved 2026-12-03. Purview items in preview (company-stated).
[^gcp-adc26]: Google Cloud blog, "What's new across Google's Agentic Data Cloud," https://cloud.google.com/blog/products/databases/whats-new-across-googles-agentic-data-cloud, published 2026-11-04; retrieved 2026-12-03. Knowledge Catalog semantic-model support GA; metadata federation with Snowflake, Databricks Unity Catalog, Atlan, Collibra and Oracle (company-stated).
[^snow-ontology]: Snowflake press release, "Snowflake Helps Enterprises Deploy AI Agents with Trusted Business Context and Built-In Controls," https://www.snowflake.com/en/news/press-releases/expedition-2026-business-ontology-ai-gateway/, published 2026-11-03; Snowflake blog, "Business Ontology: Governed Context for AI," https://www.snowflake.com/en/blog/business-ontology-context/, published 2026-11-03; retrieved 2026-12-03 via `meta/refresh-2026-12/r4-product-findings.md` (search snippets; direct fetch returned 403). Private preview (company-stated).
[^dbx-genie]: Databricks press release, "Databricks Launches New Always-on Genie: Autonomous AI for Complex Enterprise Work," https://www.databricks.com/company/newsroom/press-releases/databricks-launches-new-always-genie-autonomous-ai-complex, published 2026-11-11; retrieved 2026-12-03. Genie and Genie Ontology GA (company-stated).
[^eon]: Eon, "Eon Raises $250M to Expand the Autonomous Data Foundation for the AI Era," https://www.eon.io/blog/eon-raises-250m-to-expand-the-autonomous-data-foundation-for-the-ai-era, announced 2026-12-01; TechCrunch, "AI data startup Eon raises $250M at $7B valuation," https://techcrunch.com/2026/12/01/ai-data-startup-eon-raises-250m-at-7b-valuation/, published 2026-12-01; retrieved 2026-12-30. Company-stated; led by Georgian, with Swish Ventures, Sequoia, Lightspeed, Greenoaks and Elad Gil. The press calls it a Series E; ARR grew more than tenfold in a year, with no figure disclosed. Prior round: $300M Series D at $4B (December 2025).
