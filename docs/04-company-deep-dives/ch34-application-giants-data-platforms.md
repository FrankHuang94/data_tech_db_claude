# 34. Data Platforms of the Application Giants
> **Status:** public: CRM, NOW, SAP, WDAY, PLTR · **HQ:** San Francisco (Salesforce), Santa Clara (ServiceNow), Walldorf (SAP), Pleasanton (Workday), Aventura, Florida (Palantir, formerly Denver) · **Founded:** 1999, 2004, 1972, 2005, 2003 · **Latest valuation/market cap:** $158.3B / $93.5B / $236.6B / $41.9B / $443.0B market cap (stockanalysis.com, close 2026-12-02; Salesforce before its after-hours results; see Snapshot table) · **Last verified:** 2026-12-03

> **Research note.** The web-search budget for this session was exhausted before live verification began. Figures below come from the Atlas datasets (`data/*.csv`, verified 2026-10), `meta/research-briefing.md` and the integrator's live-verified register (`meta/verified-facts.md`, 2026-11-01), which the independent review applied to the Salesforce, SAP, Workday and ServiceNow sections. The December 2026 refresh (retrieved 2026-12-03) updated market data to the 2026-12-02 close, added the Salesforce, ServiceNow and Workday Q3 results and SAP's disclosed deal values, and live-checked the Workday, Palantir, Oracle and ServiceNow product items. On 2026-12-30 the items still open were checked against original sources: SEC filings, vendor documentation, release notes and price pages.

## TL;DR

- **The thesis.** Agents need two things a warehouse cannot give them alone: context that spans systems, and permission to *write back* into the system of record. The application vendors hold the write path and the business semantics (what an "opportunity", "incident" or "cost center" means). Each one is now building a data layer so that its own agents, not Databricks' or Snowflake's, become the "system of intelligence".
- **The defence.** Seat-based pricing is exposed if agents do the work humans used to do. The market kept de-rating the seat model in late 2026. Between the October snapshots and the 2026-12-02 close, ServiceNow's market cap fell about 34%, SAP's about 14%, Salesforce's about 16% (before a further ~11% after-hours drop on its Q3 results) and Workday's about 9% (our arithmetic). Palantir, an ontology-and-agents vendor, held its value and trades near **51x EV/NTM revenue** (59x trailing).[^comps-crm][^comps-now][^comps-sap][^comps-wday][^comps-pltr] Owning the data layer lets vendors re-price around consumption and agent actions.
- **The deals.** Salesforce paid ~$8B for Informatica (closed November 2025), on top of MuleSoft ($6.5B), Tableau ($15.7B) and Own ($1.9B). ServiceNow bought Moveworks ($2.85B, closed December 2025), data.world (closed July 2025) and Pyramid Analytics (closed March 2026). Workday bought Paradox and Sana (each about $1B, closed late 2025). SAP's half-year report put numbers on its 2026 data buying: **Reltio** (master data, €1,076M total consideration), **Dremio** (~€0.5B cash) and **Prior Labs** (tabular foundation models, ~€0.4B cash), about €2.0B in total (our sum).[^ma-csv][^now-ir][^now-dw-close][^wday-paradox][^wday-sana][^sap-hy]
- **Zero-copy is a truce, not a merger.** App vendors and data platforms now expose tables to each other in place instead of exporting them. Salesforce runs bidirectional sharing with Snowflake, Databricks, BigQuery and Redshift, and in November 2026 its federation with Microsoft OneLake went GA. SAP embeds Databricks inside Business Data Cloud; its zero-copy connector to Snowflake went GA in May 2026, and at TechEd (October 2026) it listed Databricks, Snowflake, Google, AWS and Microsoft as BDC Connect partners. Workday's zero-copy link to Snowflake went GA in October 2026. Each side still wants to be the place where the agent runs.[^zcpn][^sf-snow][^ignite26][^snow-sapzc][^sap-teched][^wday-snow-ga]
- **The scorecard changed.** In Q3 FY2027 (Aug–Oct 2026) Salesforce grew revenue 13% (GAAP), about 9% excluding Informatica (estimate). It stopped disclosing the Agentforce + Data 360 ARR figure it had reported in Q2 (~$3.9B). In its place it introduced a "Data 360, Platform & Other" revenue line ($3.70B, +26% in constant currency) that bundles Informatica, MuleSoft and Tableau, and usage counts (7.2B Agentic Work Units).[^crm-q3fy27] Investors lost the cleanest read on organic data-cloud growth just as Informatica's contribution became visible.
- **Everpure angle.** SAP's data cloud runs on hyperscalers, while Salesforce, Workday and ServiceNow mix public cloud with their own equipment in leased data centres.[^app-infra] The on-prem openings are narrow but real: SAP now owns Dremio, an existing FlashBlade partner, and is making Iceberg native in BDC; sovereign deployments (SAP, Palantir, Oracle) need local infrastructure; and copies of SaaS data still need discovery and protection.[^briefing-a][^sap-teched]

## Snapshot table

| Company | Fiscal year | Market cap / EV | Revenue basis used | EV/revenue | Growth (basis) | Data and agent products |
|---|---|---|---|---|---|---|
| Salesforce (CRM) | Ends Jan 31 (FY2027 = Feb 2026–Jan 2027) | $158.3B / $192.7B | $46.33B FY2027 guide midpoint | 4.2x NTM proxy (4.25x TTM) | +13% Q3 FY2027 (GAAP; ~9% ex-Informatica, estimate) | Data 360 (formerly Data Cloud), Agentforce, Informatica, MuleSoft, Tableau |
| ServiceNow (NOW) | Calendar | $93.5B / $94.9B | $15.43B TTM | 6.2x TTM | +20.5% Q3 2026 (GAAP) | Workflow Data Fabric, RaptorDB Pro, data.world, Pyramid Analytics, Moveworks, Super Intelligence Control Tower |
| SAP (SAP) | Calendar | $236.6B / $236.7B | $44.73B TTM | 5.3x TTM | Total +13%; cloud +26% Q3 2026 (IFRS) | Business Data Cloud, Datasphere, SAP Databricks, SAP Snowflake, Reltio, Dremio, Prior Labs, Joule |
| Workday (WDAY) | Ends Jan 31 (FY2027 = Feb 2026–Jan 2027) | $41.9B / $42.5B | $10.67B FY2027 estimate (subscription guide plus services) | 4.0x NTM proxy | Subscription +12.8% Q3 FY2027 (GAAP) | Prism Analytics, Workday Data Cloud, Illuminate agents, Paradox, Sana |
| Palantir (PLTR) | Calendar | $443.0B / $432.6B | $8.53B FY2026 guide midpoint | 50.7x NTM proxy (59.4x TTM) | +96% Q3 2026 (GAAP); GM 84.7% TTM | Foundry, Ontology, AIP |

*Figure 34.1 — Snapshot. Market data from stockanalysis.com at the 2026-12-02 close, per `data/public_comps.csv`. Salesforce's close predates its after-hours Q3 release; the shares traded ~11% lower afterwards, implying roughly $141B (estimate). Revenue bases differ (TTM, guidance, and for Workday an estimate built from the subscription guide), so multiples are indicative only.[^comps-crm][^comps-now][^comps-sap][^comps-wday][^comps-pltr]*

## Origin story and strategic arc

### Why application vendors want the data layer

For twenty years the division of labour was stable. Applications such as CRM, IT service management (ITSM), ERP and HR captured transactions. Data teams copied those records into a warehouse to analyse them. Insight then flowed back by hand or through [reverse ETL](../glossary.md#reverse-etl). Agents break that arrangement in four ways.

1. **Agents need cross-system context.** A service agent resolving a billing dispute needs the CRM case, the ERP invoice, the contract PDF and the product-usage log. Whoever assembles that context first gets to host the agent.
2. **Agents need write-back.** Answering is not enough. The agent must issue the credit, close the ticket or change the purchase order, and those writes must obey the application's business rules and approval chains. Only the system of record can enforce those rules natively. A warehouse can read a copy of the order table, but it cannot safely change an order.
3. **The semantics live in the application.** In SAP, a "material", a "company code" and a document flow mean precise things encoded in thousands of tables. Once those records are flattened into a warehouse, much of that meaning is lost. Application vendors argue that their own metadata is the best [semantic layer](../glossary.md#semantic-layer) for agents, an argument covered in [Ch 14](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md).
4. **Seats are at risk.** If an agent handles 40% of service cases, the customer needs fewer human licences. Vendors that charge per seat must move to pricing per agent action or per unit of consumption before the seat count shrinks. Owning the data layer gives them new meters (data processed, records unified, agent actions) to replace the old one.

There is a defensive motive too. Databricks and Snowflake both pitch themselves as the enterprise "system of intelligence", where agents read governed data and act through APIs ([Ch 25](ch25-databricks.md), [Ch 26](ch26-snowflake.md)). If that model wins, CRM and ERP become thin transactional back ends, valued like utilities. The application vendors' answer is to run the agents themselves and make the data platforms a peer they share data with.

> **Bridge: vertical integration in silicon.** Apple moved the Mac from Intel to its own M-series chips because the layer underneath determined battery life, performance per watt and the developer experience. Application vendors building data clouds are making the same bet: whoever controls the layer beneath the agent controls the experience and the margin. The analogy carries a warning. Apple still buys wafers from TSMC. Salesforce, SAP and Workday still rent compute and storage from AWS, Azure and Google. They are integrating the design layer (semantics, metadata, agents), not the fab.

### The arc, 2018–2026

The move happened in three waves. From 2018 to 2019 the vendors bought integration and BI: MuleSoft, Datorama and Tableau. From 2022 to 2025 they built data clouds on top: Salesforce's customer data platform became Data Cloud (renamed Data 360 in October 2025), ServiceNow launched Workflow Data Fabric (October 2024), SAP launched Datasphere and then Business Data Cloud (February 2025), and Workday launched Workday Data Cloud (September 2025). In 2025 and 2026 they bought data management and agent front ends outright: Informatica, Moveworks, data.world, Paradox, Sana, Reltio, Dremio and Prior Labs.

```mermaid
timeline
    title Application-vendor data and agent acquisitions 2018 to 2026
    2018 : Salesforce buys MuleSoft for 6.5 billion dollars : Salesforce buys Datorama
    2019 : Salesforce buys Tableau for 15.7 billion dollars
    2022 : Salesforce launches the Genie customer data platform, later Data Cloud (now Data 360)
    2024 : Workday buys HiredScore and Evisort : Salesforce buys Own for 1.9 billion dollars : Agentforce launches : ServiceNow announces Workflow Data Fabric
    2025 : SAP launches Business Data Cloud with Databricks : ServiceNow buys Moveworks and data.world : Salesforce buys Informatica for about 8 billion dollars : Workday buys Paradox and Sana : Workday Data Cloud : SAP adds BigQuery and Snowflake : Data Cloud renamed Data 360
    2026 : ServiceNow buys Pyramid Analytics : SAP buys Reltio, Dremio and Prior Labs : Salesforce reports Data 360 ARR of 2.4 billion dollars, then stops disclosing it : Workday zero copy with Snowflake GA
```

*Figure 34.2 — The acquisition sequence moved down the stack, from BI and integration (2018–19) to catalogs, master data, tabular models and agent front ends (2024–26). Values from `data/ma_deals.csv`; the 2025 Workday Data Cloud, SAP partner and Data 360 items are from `meta/verified-facts.md`; the Paradox and Sana closings are from Workday's releases.[^ma-csv][^wday-dc][^sap-snow][^wday-paradox][^wday-sana][^sap-hy][^crm-q3fy27][^wday-snow-ga]*

## Product and technology

### The common architecture

Every vendor in this chapter is converging on the same four-layer design. The systems of record keep the transactions. A vendor-run data cloud holds harmonised copies or metadata, a catalog and the business semantics. Zero-copy links let external data platforms read those tables, and let the data cloud read the platforms' tables, without bulk export. Agents sit on top, reading through the data cloud and writing back through the application's own APIs and rules.

```mermaid
flowchart TB
    subgraph SOR["Systems of record"]
        CRM["CRM and service"]
        ERP["ERP and finance"]
        HCM["HR and payroll"]
        ITSM["IT and workflow"]
    end
    subgraph DC["App-vendor data cloud"]
        ING["Ingestion and integration<br/>MuleSoft, Informatica, connectors"]
        HARM["Harmonised data model<br/>profiles, data products"]
        CAT["Catalog and semantics<br/>metadata, lineage, policies"]
    end
    subgraph EXT["External data platforms"]
        SNOW["Snowflake"]
        DBX["Databricks"]
        BQ["Google BigQuery"]
    end
    subgraph AG["Agents"]
        AGT["Vendor agents<br/>Agentforce, Joule, Now Assist, Illuminate"]
        GOV["Agent governance<br/>trust layer, control tower"]
    end
    CRM --> ING
    ERP --> ING
    HCM --> ING
    ITSM --> ING
    ING --> HARM
    HARM --> CAT
    CAT <-->|"zero-copy query and share"| SNOW
    CAT <-->|"zero-copy query and share"| DBX
    CAT <-->|"zero-copy query and share"| BQ
    CAT --> AGT
    GOV --> AGT
    AGT -->|"write-back through app APIs and rules"| SOR
```

*Figure 34.3 — The app-vendor data layer. The decisive arrow is the last one: write-back through the application's business logic is what the data platforms cannot replicate.*

### Salesforce

Salesforce's data layer began as a customer data platform for marketing. It was relaunched at Dreamforce 2022 as "Genie" and then renamed **Data Cloud**.[^sf-dc-hist] It ingests CRM objects and external data into a lakehouse-style store, resolves identities into unified profiles, and exposes them to Agentforce, Tableau and the CRM apps. At Dreamforce in October 2025 (around 14 October) Salesforce renamed it **Data 360**, under an "Agentforce 360" umbrella.[^sf-d360]

Two features matter most. First, the **Zero Copy Partner Network** (April 2024) lets Data 360 (then Data Cloud) query Snowflake, Databricks, BigQuery and Redshift tables in place and expose its own objects back to them.[^zcpn] At launch only the Snowflake and BigQuery links were generally available; Databricks and Redshift were still in pilot.[^sf-snow] Second, **Informatica** (closed 2025-11-18, ~$8B equity value) brings an enterprise catalog, master data management (MDM), data quality and integration across non-Salesforce systems.[^infa] With MuleSoft, Salesforce now owns two of the three largest enterprise integration franchises ([Ch 10](../02-pipelines-and-governance/ch10-ingestion-and-integration.md)). **Agentforce**, announced in September 2024 and generally available from 2024-10-29, is the agent layer. It reasons over Data 360 context and acts through CRM flows and APIs, with a "trust layer" that masks data and logs prompts.[^af-launch]

The company-stated scale marker was **"Data Cloud and AI" annual recurring revenue (ARR)** of **$900M, up 120%**, at the end of FY2025 (Feb 2024–Jan 2025).[^sf-q4fy25] By **Q2 FY2027** (May–Jul 2026; reported 2026-08-26) Salesforce reported **Agentforce + Data 360 ARR of about $3.9B (up more than 210%)**, made up of Agentforce ARR above $1.5B (+>240%) and **Data 360 ARR of $2.4B (+>200%), which includes $1.1B of Informatica Cloud ARR**. It also reported 3.2B "Agentic Work Units" in the quarter (+97% quarter on quarter). Total Q2 revenue was $11.345B (+11%, GAAP), and the FY2027 revenue guide was then $46.10–46.40B.[^crm-q2fy27] Three cautions apply. All ARR figures are company-stated, not GAAP revenue. Excluding Informatica, Data 360 ARR is about $1.3B (our arithmetic), so much of the triple-digit growth is acquired. And in Q2 the Agentforce ARR definition was broadened to include Slackbot and "Headless 360", so the growth rate is not like-for-like. Salesforce also co-led the Open Semantic Interchange (OSI) with Snowflake in September 2025, which signals that it would rather share semantics than fight over them.[^osi]

**Q3 FY2027 changed what investors can see.** In the quarter to October 2026 (reported 2026-12-02), revenue was **$11.63B, up 13%** (GAAP), including **$470M from Informatica**. Without Informatica, growth was about 9% (estimate, our arithmetic). Salesforce did not repeat the Agentforce + Data 360 ARR figure. It introduced a GAAP revenue split instead:

- **Apps:** $7.40B, +9% in constant currency.
- **"Data 360, Platform & Other":** $3.70B, +26% in constant currency. This line bundles Data 360 with Informatica, MuleSoft and Tableau.

The usage metrics moved to volumes:

- **Agentic Work Units:** 7.2B in the quarter, with Q2 recast to 4.0B.
- **Data 360 ingestion:** 177 trillion records (+461%), of which 146 trillion arrived through Zero Copy.

Current remaining performance obligation (cRPO) was $33.6B, up 14%. Salesforce nudged its FY2027 revenue guide to $46.25–46.40B, of which Informatica contributes slightly more than 3 points, and guided Q4 revenue growth to 8–10%. The shares fell about 11% after hours.[^crm-q3fy27] Two readings follow.

- **Bull reading:** zero-copy volumes show the data layer in heavy use without being copied, which is the architecture this chapter describes.
- **Bear reading:** once Informatica is stripped out, the core is growing at high single digits. The best single disclosure of data-cloud momentum (ARR) has been replaced by a segment that mixes four businesses.

On product, Dreamforce 2026 (2026-09-15 to 17) added AIforce, an interface layer that carries Salesforce to other AI surfaces, and an **Agent Context Engine**, a shared context layer across agents. We could not confirm a GA date from Salesforce's own pages. The Data 360 MCP Server, which exposes about 200 Data 360 APIs (company-stated), was already GA in August.[^sf-df26] At Microsoft Ignite in November 2026, Data 360's federation with OneLake went GA, and a Data 360 shortcut into OneLake entered preview.[^ignite26]

### ServiceNow

ServiceNow introduced **Workflow Data Fabric** on 2024-10-23. It runs on **RaptorDB Pro**, ServiceNow's high-performance database (Postgres-derived, which ServiceNow markets as faster for its platform), and adds zero-copy connectors to external platforms and a catalog. In May 2025 (Knowledge 2025) ServiceNow launched a "Workflow Data Network" of more than 100 data partners. The release names zero-copy connectors for Databricks, Snowflake, BigQuery, Redshift, Oracle, SQL Server, Teradata and Cloudera (company-stated) but gives no release stage for each.[^now-ir][^now-wdf] The **data.world** acquisition (announced May 2025, terms undisclosed) adds a knowledge-graph catalog; it is a separate asset from RaptorDB Pro. It closed in July 2025, and ServiceNow called it not material to its accounts; no filing gives the day.[^dataworld][^now-dw-close] In February 2026 ServiceNow announced the purchase of **Pyramid Analytics**, an AI analytics, data-science and data-preparation platform, as an analytics layer on Workflow Data Fabric. It closed on 2026-03-10, terms undisclosed.[^now-dw-close] **Moveworks** ($2.85B, closed 2025-12-15 after a US Department of Justice second request) added an enterprise-search and agent front door used by employees across IT, HR and finance.[^moveworks] **AI Control Tower**, introduced at Knowledge 2025 to govern ServiceNow and third-party agents from one console, is now a shipping product renamed the **Super Intelligence Control Tower**. The Q3 2026 release says capabilities from the Armis and Veza acquisitions feed it, and on the call management said Control Tower net new ACV grew more than sixfold year over year (press-reported transcript).[^now-act][^now-q3]

ServiceNow's angle is workflow. Its records are tickets, approvals and change requests, the steps an agent must follow to act. GAAP revenue was $3.99B in Q2 2026, up 24%, and part of that growth may come from acquisitions.[^now-fin] In Q3 2026 (July–September) revenue was **$4,106M, up 20.5%** (GAAP), subscription revenue $3,988M (+21%) and cRPO $13.65B (+20.5%). ServiceNow raised its 2026 AI annual contract value (ACV) target to **$1.7B**, from $1B at the start of the year (company-stated), and guided FY2026 subscription revenue to $15.78–15.79B (+22.5%).[^now-q3] The AI numbers did not prevent a de-rating. ServiceNow's market cap fell about a third between 2026-10-01 and 2026-12-02, the steepest drop among the vendors in this chapter. We cannot separate company-specific causes from the sector-wide sell-off in seat-based software.[^comps-now]

### SAP

SAP announced **Business Data Cloud (BDC)** in February 2025 with Databricks as a partner.[^sap-bdc] BDC packages SAP application data as curated "data products" with SAP semantics intact. It folds in **Datasphere** (SAP's earlier data-warehouse service) and SAP Analytics Cloud. It also embeds **SAP Databricks**, a Databricks environment sold by SAP, with zero-copy sharing over Delta Sharing between the two. SAP then added Google BigQuery (October 2025) and, on 2025-11-04 at TechEd, Snowflake as a BDC solution extension: **SAP Snowflake** (an SAP-managed Snowflake inside BDC, GA planned Q1 2026) and **SAP BDC Connect for Snowflake** (zero-copy sharing, planned H1 2026). Snowflake was the third such deal after SAP Databricks and BigQuery.[^sap-snow] The zero-copy half shipped on schedule: Snowflake's release notes list the SAP BDC Zerocopy Connector as generally available on 2026-05-04. The same notice covers both routes: SAP customers without a Snowflake account can provision **SAP Snowflake** from SAP's own customer portal, and existing Snowflake customers connect through BDC Connect. The SAP-managed edition has therefore been orderable since May 2026, about a quarter later than planned.[^snow-sapzc] **Joule**, SAP's assistant, now hosts agents that act inside S/4HANA and SuccessFactors.

At **TechEd Berlin (2026-10-27 to 29)** SAP pushed BDC toward open formats.[^sap-teched]

- **Open formats:** native Apache Iceberg support and a universal catalog built on Apache Polaris. SAP plans general availability of these lakehouse features, including the Dremio engine, for Q1 2027.
- **Dremio inside BDC:** Dremio query federation across SQL Server, MongoDB, Oracle and Postgres, plus Dremio's Reflections acceleration.
- **Five zero-copy partners:** BDC Connect now names Databricks, Snowflake, Google, AWS and Microsoft, but two of the five are still plans. SAP announced the Microsoft Fabric link in November 2025 for Q3 2026; that date passed, and the target is now the end of Q1 2027 (heise, press-reported). SAP plans the AWS link, through Amazon Athena, for the first half of 2027.[^sap-fabric]
- **Master data and semantics:** SAP Reltio became generally available inside BDC, and SAP introduced a BDC Ontology Manager, with a beta planned for November 2026.
- **SAP Databricks:** Lakeflow, Agent Bricks, Unity Gateway and Lakebase are to be added, with no dates given.

**What SAP paid.** SAP made three data and AI acquisitions in 2026, and its Half-Year Report 2026 (IFRS) disclosed the prices.[^sap-hy]

- **Reltio** (cloud master data management): announced 2026-03-27 and closed 2026-05-07 for total consideration of **€1,076M**. That is €979M cash, €96M of replacement share awards and €1M other, plus a remeasured 3% prior stake worth €56M. Preliminary goodwill is €701M.
- **Dremio** (Iceberg lakehouse engine and catalog): announced 2026-05-04 alongside Prior Labs and closed 2026-07-06 for cash of **about €0.5B**.
- **Prior Labs** (tabular foundation models, which predict directly on business tables): closed 2026-07-16 for cash of **about €0.4B**.

SAP expects Dremio and Prior Labs together to dilute 2026 non-IFRS operating profit by more than €100M. At an ECB rate of 1.1770 the three deals come to roughly $1.27B, $0.59B and $0.47B (estimates; FX at the Dremio and Prior Labs closing dates not checked). Dremio's price stands out against its January 2022 Series E mark of $2B (company-stated, `data/private_funding.csv`). On the cash figure alone SAP paid roughly 30% of that, although non-cash elements may add to the total once SAP completes its purchase-price allocation. That is the clearest disclosed example in this atlas of a stale 2021–22 data-infrastructure mark clearing well below its peak.[^dremio][^sap-hy][^funding] For Everpure this is the most relevant deal in the chapter, because Dremio already had a joint hybrid-lakehouse solution with FlashBlade ([Ch 7](../01-data-systems-foundations/ch07-open-table-formats.md)).[^briefing-a] SAP reported Q3 2026 IFRS revenue of €10.27B and cloud revenue growth of 26%, with current cloud backlog of €24.14B (+28%).[^sap-q3]

### Workday

Workday's data history runs through **Platfora** (2016), which became **Prism Analytics**, a tool for blending external data with HR and finance records.[^ma-csv] In 2025 it repositioned around agents. It announced an **"Agent System of Record"** to register and govern its own and third-party agents.[^wday-agents] It bought **Paradox** (conversational recruiting for frontline hiring), which closed on 2025-10-01; Workday's release gave no price, but trade press cites an SEC filing putting it at $1.0B in cash (press-reported).[^wday-paradox] It also bought **Sana** (AI search, agents and learning) for about $1.1B (company-stated at signing), which closed on 2025-11-04.[^wday-sana] It had earlier bought HiredScore (February 2024) and Evisort (September 2024). At Workday Rising on 2025-09-16 it announced **Workday Data Cloud**, with zero-copy partners Databricks, Salesforce and Snowflake; Google BigQuery was added on 2025-11-19. Data Connect shares data both ways via Apache Iceberg, and Prism Analytics accepts inbound zero-copy queries. Snowflake describes the link as externally managed Iceberg tables that point to Parquet files held in Workday Data Cloud.[^wday-dc] The Snowflake link was the first with a dated general-availability notice, on 2026-10-07. Snowflake queries Workday Data Cloud tables in place, contacting Workday on each query so that results are fresh, with curated HR objects (worker, position, payroll) first and financial data to follow. Workday had planned early-adopter access in the first half of 2026 and GA later in the year; its own page now lists zero-copy access as available in Google BigQuery (GA 2026-11-02), Salesforce Data 360 and Snowflake. Databricks lags: its connector opened as a public beta on 2026-10-08, and Workday still lists it, with Amazon SageMaker, as early access.[^wday-snow-ga] Q2 FY2027 (May–Jul 2026) GAAP revenue was $2.649B, with subscription revenue up 13.9%.[^wday-q2] In Q3 FY2027 (Aug–Oct 2026) revenue was **$2.705B** (+11.2%) and subscription revenue $2.532B (+12.8%), both GAAP. The 12-month subscription backlog was $9.216B (+12.3%). Workday guided FY2027 subscription revenue to $9.958B (+13%) and Q4 subscription revenue to +10%, a deceleration. It cited about $150M of new AI annual contract value in the quarter (company-stated).[^wday-q3]

### Palantir

Palantir is the outlier: an application-and-agents company with no legacy system of record of its own. Its **Ontology** maps data from other systems into business objects (a "plant", a "shipment", a "claim") with properties, relationships and *actions*, meaning governed functions that write back to source systems. **AIP** (Artificial Intelligence Platform, 2023) lets language models operate on those objects and actions.[^pltr-aip] In effect Palantir builds the semantic and write-back layers described above on top of other vendors' records. That is why the market values it at about 59x trailing revenue (51x its FY2026 guidance) while the incumbents trade at 4–6x.[^comps-pltr] Its Q3 2026 revenue was $2.31B, up 96% (GAAP). For the first time US commercial revenue ($984M, +148%) exceeded US government revenue ($953M), which matters for this chapter because commercial customers are the ones choosing between Palantir and the application vendors' agents.[^pltr-q3] On 2025-03-13 Palantir and Databricks announced a strategic product partnership. It connects Palantir's AIP and Ontology to the Databricks Data Intelligence Platform through Unity Catalog and Delta Sharing, and named joint public- and private-sector users. Commercial terms were not disclosed.[^pltr-dbx] A similar partnership with Snowflake followed on 2025-10-16, with two-way, zero-copy access between Foundry and AIP and Snowflake's Iceberg tables.[^pltr-snow] [Ch 31](ch31-analytical-engine-challengers-legacy.md) covers the Ontology in depth.

### Microsoft Dynamics and Oracle Fusion (brief)

**Microsoft** has the simplest path because it owns the data platform too. Dynamics 365 and Power Platform data in Dataverse can be linked into **Fabric**'s OneLake, which mirrors Snowflake, Azure SQL and Cosmos DB as Delta tables. Fabric IQ, a semantic layer, entered preview in November 2025. At Ignite in November 2026 its integrations into Microsoft Copilot and Fabric apps went GA, and Azure HorizonDB, Microsoft's new PostgreSQL service, also went GA.[^fabric-mirror][^ignite][^ignite26] **Oracle** offers Fusion Data Intelligence (prebuilt analytics over Fusion ERP and HCM). At AI World on 2026-10-27 it added "Deep Insight" agents, planned for general availability within 12 months. Its agent builder is **AI Agent Studio for Fusion Applications**: introduced in March 2025, given a marketplace, multi-vendor model support and MCP in October 2025, and an agentic applications builder in March 2026, which Oracle says comes at no additional cost.[^oracle-fdi][^oracle-aas] It also offers its Autonomous AI Lakehouse (GA October 2025), which in October 2026 gained full create, update and delete on Iceberg tables plus a planned business semantic layer and AI data catalog "within 12 months". It also runs database services inside Azure, Google Cloud and AWS, and plans to offer Snowflake as a first-party OCI service.[^oracle-aiw][^oracle-lh26] Both can bundle the application, the data platform and the infrastructure, which none of the pure application vendors can.

| Vendor | Data product | Catalog / semantics | Zero-copy partners | Agent product | Pricing model (agents) | Key data acquisitions | Metric (labelled) |
|---|---|---|---|---|---|---|---|
| Salesforce | Data 360 (formerly Data Cloud) | Informatica catalog and MDM; Tableau Semantics | Snowflake, Databricks, BigQuery, Redshift; OneLake (federation GA Nov 2026) | Agentforce | Per conversation or per action (Flex Credits), plus per-user add-ons | MuleSoft, Tableau, Own, Informatica | "Data 360, Platform & Other" revenue $3.70B, +26% cc, Q3 FY2027 (GAAP segment incl. Informatica, MuleSoft, Tableau); last disclosed Data 360 ARR $2.4B, Q2 FY2027 (company-stated) |
| ServiceNow | Workflow Data Fabric, RaptorDB Pro | data.world knowledge graph (closed July 2025); CMDB | Databricks, Snowflake, BigQuery, Redshift, Oracle, SQL Server, Teradata, Cloudera (connectors named May 2025); Workflow Data Network of 100+ partners | Now Assist agents, Moveworks, Super Intelligence Control Tower | AI included in every package since April 2026 (Foundation, Advanced, Prime tiers), with a pool of AI usage on top of seats[^now-proplus] | Moveworks, data.world, Pyramid Analytics | Q3 2026 revenue $4.11B, +20.5% (GAAP); 2026 AI ACV target $1.7B (company-stated) |
| SAP | Business Data Cloud, Datasphere | SAP data products; Polaris-based universal catalog; Reltio MDM; BDC Ontology Manager | Databricks (embedded); BDC Connect with Snowflake (GA May 2026) and Google BigQuery; Microsoft Fabric (planned Q1 2027) and AWS (planned H1 2027)[^sap-fabric] | Joule agents | Capacity Units for BDC; AI Units per agent action[^sap-price] | Sybase (2010), Reltio, Dremio, Prior Labs (2026) | Cloud revenue +26%, Q3 2026 (IFRS) |
| Workday | Prism Analytics, Workday Data Cloud | Workday business objects | Snowflake (GA Oct 2026); BigQuery (GA Nov 2026); Salesforce Data 360 (available); Databricks (public beta Oct 2026) | Illuminate agents, Agent System of Record, Sana agents | Subscription plus Flex Credits (credits bought yearly, used per agent task)[^wday-flex] | Platfora, Evisort, Paradox, Sana | Subscription revenue +12.8%, Q3 FY2027 (GAAP) |
| Palantir | Foundry | Ontology (objects plus actions) | Databricks (partnership, Mar 2025), Snowflake (partnership, Oct 2025) | AIP | Large enterprise and government contracts | None material | Q3 2026 revenue $2.31B, +96% (GAAP) |
| Microsoft | Fabric, OneLake, Dataverse | Purview; Fabric IQ (integrations GA Nov 2026) | Mirrors Snowflake and others into OneLake; Data 360 federation | Copilot, Copilot Studio agents | Fabric capacity units; Copilot Credits for agents (replaced per-message billing on 2025-09-01)[^ms-credits] | Citus Data (database, 2019) | Fabric 19,000+ paying customers, 2025 (company-stated) |
| Oracle | Fusion Data Intelligence, Autonomous AI Lakehouse | Business semantic layer and AI data catalog planned within 12 months (Oct 2026) | Database@Azure, @Google Cloud, @AWS; Snowflake as a planned first-party OCI service | AI Agent Studio for Fusion Applications; Deep Insight agents (planned) | Agent Studio at no additional cost to Fusion customers (company-stated) | BlueKai, Datalogix (both exited) | OCI revenue +121%, Q1 FY2027 (GAAP, press-reported) |

*Figure 34.4 — Seven vendors, one architecture. The differences lie in where the semantics come from (own records, acquired catalogs, or an ontology over others' records) and who owns the infrastructure underneath.[^comps-now][^comps-sap][^comps-wday][^comps-pltr][^fabric-cust][^comps-orcl][^crm-q3fy27][^now-q3][^sap-teched][^snow-sapzc][^wday-snow-ga][^pltr-dbx][^oracle-aas][^oracle-lh26][^ignite26]*

### The zero-copy alliance graph

"Zero-copy" in this context usually means **federated query plus metadata sharing**. One platform gets credentials and a schema for the other's tables and reads them in place, sometimes caching results. Bulk data stays put, so there is no nightly export to reconcile. It is not free: queries still cross networks, the source platform still bills compute, and latency rises.

```mermaid
flowchart LR
    subgraph APPS["Application vendors"]
        SF["Salesforce Data 360"]
        NOW["ServiceNow Workflow Data Fabric"]
        SAP["SAP Business Data Cloud"]
        WD["Workday"]
        PL["Palantir Foundry"]
    end
    subgraph PLAT["Data platforms"]
        SN["Snowflake"]
        DB["Databricks"]
        BQ["Google BigQuery"]
        RS["Amazon Redshift"]
        OL["Microsoft OneLake"]
    end
    SF -->|"bidirectional, GA"| SN
    SF -->|"zero copy"| DB
    SF -->|"zero copy"| BQ
    SF -->|"zero copy"| RS
    SF -->|"federation GA, Nov 2026"| OL
    SAP -->|"SAP Databricks embedded"| DB
    SAP -->|"BDC zero-copy connector GA, May 2026"| SN
    SAP -->|"zero copy, Oct 2025"| BQ
    SAP -.->|"BDC Connect, planned Q1 2027"| OL
    NOW -->|"zero-copy connector"| DB
    NOW -->|"zero-copy connector"| SN
    NOW -->|"zero-copy connector"| BQ
    WD -->|"zero copy, beta Oct 2026"| DB
    WD -->|"zero copy via Iceberg, GA Oct 2026"| SN
    WD -->|"zero copy, available"| SF
    WD -->|"zero copy, GA Nov 2026"| BQ
    PL -->|"partnership, Mar 2025"| DB
    PL -->|"zero copy via Iceberg, Oct 2025"| SN
    OL -->|"mirroring"| SN
```

*Figure 34.5 — Who shares data with whom. Solid lines are confirmed in Atlas sources, either as GA or as a dated announcement. The dashed line is announced but has not shipped. Between November 2025 and December 2026 four links moved from announced to GA: SAP–Snowflake zero-copy (May 2026), Workday–Snowflake (October 2026), Workday–BigQuery (November 2026) and Salesforce–OneLake federation (November 2026). Databricks and Snowflake sit at the centre: every application vendor connects to both rather than pick a side.[^zcpn][^sf-snow][^sap-bdc][^sap-snow][^snow-sapzc][^sap-teched][^wday-dc][^wday-snow-ga][^pltr-dbx][^pltr-snow][^now-wdf][^sap-fabric][^ignite26][^fabric-mirror]*

> **Bridge: shared virtual memory.** Zero-copy sharing is the data-centre equivalent of shared virtual memory between a CPU and a GPU (CUDA unified memory, OpenCL SVM). Both devices address one virtual space, so the program passes a pointer instead of setting up a DMA copy. The IOMMU checks every access against page permissions, and the catalog's access policies play that role here. As with unified memory, the copy does not disappear. It becomes implicit: pages migrate on demand and hot data gets cached on the accessing side. Performance depends on access patterns, and the bandwidth bill (here, cloud egress and query compute) still arrives. Zero-copy removes the reconciliation problem, not the physics.

## How it makes money

The pricing shift runs from **seats** to **agent actions** and **data consumption**. Each vendor still sells seats, but adds new meters.

| Vendor | Old unit | New units (company-stated where shown) | Notes |
|---|---|---|---|
| Salesforce | Per user per month by edition | Agentforce at $2 per conversation (since 2024) or Flex Credits at $0.10 per action, sold as $500 per 100,000 credits (since 2025), both still listed in December 2026; Data 360 (formerly Data Cloud) credits for ingestion and processing | Per-action pricing ties revenue to agent work, not headcount[^af-price] |
| ServiceNow | Per fulfiller seat, by tier | Since 2026-04-09, three tiers that all include AI (Foundation, Advanced, Prime), with a pool of AI usage on top of seats. Until then the premium Pro Plus and Enterprise Plus tiers carried Now Assist and the AI agents | The upsell is now from AI assistance to autonomous agents; ServiceNow declined to disclose prices (press-reported)[^now-proplus] |
| SAP | Named users and full-use equivalents (FUE) | BDC Capacity Units; AI Units for premium AI, at 0.02 per standard and 0.05 per advanced agent action (list, December 2026). Base Joule is included in cloud subscriptions[^sap-price] | RISE with SAP subscription is the main cloud contract |
| Workday | Per employee per year (HCM) | Flex Credits, introduced in FY2026 (Feb 2025–Jan 2026): an annual purchase of credits that agents use up as they complete work[^wday-flex] | Employee-count pricing is less directly exposed to agents than service seats |
| Palantir | Enterprise and government contracts | Usage-based Foundry/AIP compute in some commercial deals | No seat base to defend |

*Figure 34.6 — Pricing units. The vendors are adding meters that grow with agent activity so revenue does not shrink with human headcount.*

**Worked example (illustrative, estimate).** A contact centre handles 1M conversations a year with 100 human agents. Assume seats cost $150 per user per month, or $180K a year. If AI agents resolve 40% of conversations (400,000) at an average of three actions each, Flex Credit pricing at $0.10 per action yields $120K. The $2-per-conversation price, which Salesforce still offers, would yield $800K. Meanwhile the customer may cut 30 seats, saving $54K. Two lessons follow. Agent pricing can more than replace lost seat revenue, but the choice of meter changes the bill by a factor of nearly seven: $2 against roughly $0.30 for the same conversation. At these list prices the break-even is 20 actions per conversation. Below that, buyers will pick Flex Credits and push the price toward the underlying model and compute cost.

> **Bridge: finance.** Seat pricing is an annuity indexed to the customer's headcount. Agent pricing is a toll on transaction volume. The swap reduces exposure to headcount cuts but adds volatility, the same consumption-revenue profile that makes Snowflake's quarters harder to forecast ([Ch 35](../05-business-and-economics/ch35-business-models.md)).

## Financials

| Company | Revenue figure | Basis | Growth | EV/revenue (date) |
|---|---|---|---|---|
| Salesforce | $11.63B Q3 FY2027 (Aug–Oct 2026), incl. $470M Informatica; $45.31B TTM; FY2027 guide $46.25–46.40B; Q2 was $11.345B (+11%) | GAAP; company guidance | +13% Q3 (~9% ex-Informatica, estimate) | 4.2x FY guide; 4.25x TTM (2026-12-02, pre-release price) |
| ServiceNow | $4.106B Q3 2026 (Jul–Sep); $15.43B TTM; FY2026 subscription guide $15.78–15.79B | GAAP; company guidance | +20.5% Q3 | 6.2x TTM (2026-12-02) |
| SAP | €10.27B Q3 2026 (Jul–Sep); $44.73B TTM (USD, stockanalysis) | IFRS | Cloud +26%; total ~13% | 5.3x TTM (2026-12-02) |
| Workday | $2.705B Q3 FY2027 (Aug–Oct 2026); FY2027 subscription guide $9.958B | GAAP; company guidance | +11.2% total; subscription +12.8% | 4.0x NTM proxy (2026-12-02) |
| Palantir | $2.31B Q3 2026; $7.29B TTM; FY2026 guide $8.530–8.534B; $4.48B FY2025 | GAAP; company guidance | +96% Q3 | 50.7x FY guide; 59.4x TTM (2026-12-02) |

*Figure 34.7 — Financial snapshot from `data/public_comps.csv` and `data/company_financials.csv`. SAP FY2026 guidance covers cloud and software only (€36.3–36.8B at constant currency). The Workday NTM proxy adds an estimated ~$0.71B of services to the subscription guide, because Workday no longer gives a total-revenue guide.[^comps-crm][^crm-q3fy27][^now-q3][^sap-q3][^wday-q3][^pltr-q3][^pltr-fin]*

```mermaid
xychart-beta
    title "EV to revenue multiple, 2 Dec 2026 (mixed TTM and guidance bases)"
    x-axis ["Workday", "Salesforce", "SAP", "ServiceNow", "Palantir"]
    y-axis "EV / revenue (x)" 0 --> 60
    bar [4.0, 4.2, 5.3, 6.2, 50.7]
```

*Figure 34.8 — The market prices the ontology-and-agents vendor at 8–13 times the multiple of the systems-of-record vendors. The incumbents' range compressed from 4.4–9.8x in October 2026 to 4.0–6.2x, mostly because ServiceNow de-rated. Source: `data/public_comps.csv`.*

The striking fact is relative scale. The four system-of-record vendors have a combined market cap of about $530B on about $117B of revenue (mixed TTM and guidance bases; Salesforce at its pre-release price). Palantir alone is worth $443B on about $8.5B of guided 2026 revenue.[^comps-pltr] By our arithmetic, investors value Palantir at about five-sixths of the four combined with about 7% of their revenue. In October the ratio was about two-thirds: the incumbents lost value while Palantir held its own. A bull reads that as proof the semantic-and-agent layer is where value is moving, and that the incumbents' data clouds are a rational response. A bear reads it as a Palantir-specific premium (growth of 96%, an ~85% GAAP gross margin, government demand) that the incumbents cannot claim by rebranding.

No vendor reports pure data-cloud revenue under GAAP. Salesforce's new "Data 360, Platform & Other" line ($3.70B in Q3 FY2027) is GAAP, but it mixes Data 360 with Informatica, MuleSoft and Tableau. Its last Data 360 and Agentforce ARR figures ($2.4B and >$1.5B in Q2 FY2027) were company-stated metrics with their own, recently broadened definitions, and Data 360 included $1.1B of acquired Informatica Cloud ARR. Salesforce did not update them in Q3.[^crm-q2fy27][^crm-q3fy27] ServiceNow reports an AI annual contract value (ACV) target rather than revenue: $1.7B for 2026, raised from $1B at the start of the year (company-stated). Workday cites quarterly new AI ACV (about $150M in Q3 FY2027, company-stated).[^now-q3][^wday-q3]

## Customers and go-to-market

The go-to-market advantage is the installed base. Every Salesforce, SAP and ServiceNow customer already has a contract, an admin team and a systems integrator. The data cloud is sold as an add-on to the CRM, ERP or ITSM renewal, often with credits bundled in. That is cheaper to sell than a new data platform, and it reaches the line-of-business buyer (head of service, CFO, CHRO) rather than the chief data officer.

The weakness is the mirror image. Chief data officers have spent a decade consolidating onto Snowflake or Databricks and resist a second data platform per application. The vendors therefore sell zero-copy as a reassurance: keep the lakehouse, and let the application's data cloud federate with it. SAP's approach goes furthest by selling Databricks itself inside BDC. Systems integrators such as Accenture and Deloitte run practices for both sides, which makes them kingmakers in deciding where an enterprise's agents live.

## M&A and investments

| Date | Acquirer | Target | Value | Rationale | Outcome |
|---|---|---|---|---|---|
| 2016-07 | Workday | Platfora | n/d | Analytics on HR and finance data | Became Prism Analytics[^ma-csv] |
| 2018-03 | Salesforce | MuleSoft | $6.5B (disclosed) | API-led integration | Integration Cloud; feeds Data 360[^ma-csv] |
| 2018-07 | Salesforce | Datorama | ~$800M (press-reported) | Marketing data integration | Marketing Cloud Intelligence[^ma-csv] |
| 2019-06 | Salesforce | Tableau | $15.7B (disclosed, all-stock) | BI and analytics | Tableau Next on Data 360[^ma-csv][^tableau-next] |
| 2024-09 | Salesforce | Own Company | $1.9B (disclosed, cash) | SaaS backup, recovery, archiving | Salesforce Backup offering[^ma-csv] |
| 2025-03 | ServiceNow | Moveworks | $2.85B (disclosed) | Agent and enterprise-search front door | Closed 2025-12-15[^moveworks] |
| 2025-05 | ServiceNow | data.world | n/d | Knowledge-graph catalog | Closed July 2025 (day not disclosed)[^dataworld][^now-dw-close] |
| 2025-05 | Salesforce | Informatica | ~$8B (disclosed, $25/share) | Catalog, MDM, quality, integration | Closed 2025-11-18[^infa] |
| 2025-08 | Workday | Paradox | $1.0B cash (per SEC filing, press-reported) | Conversational recruiting agents | Closed 2025-10-01[^wday-paradox] |
| 2025-09 | Workday | Sana | ~$1.1B (company-stated at signing) | AI search, agents and learning | Closed 2025-11-04[^wday-sana] |
| 2026-02 | ServiceNow | Pyramid Analytics | n/d | AI analytics and data preparation on Workflow Data Fabric | Closed 2026-03-10[^now-dw-close] |
| 2026-03 | SAP | Reltio | €1,076M total consideration (~$1.27B, estimate) (disclosed) | Cloud master data management for SAP and non-SAP data | Closed 2026-05-07; SAP Reltio GA in BDC[^sap-hy][^sap-teched] |
| 2026-05 | SAP | Dremio | ~€0.5B cash (~$0.59B, estimate) (disclosed) | Iceberg lakehouse engine and catalog | Closed 2026-07-06; into BDC[^dremio][^sap-hy] |
| 2026-05 | SAP | Prior Labs | ~€0.4B cash (~$0.47B, estimate) (disclosed) | Tabular foundation models for predictions on business data | Closed 2026-07-16[^sap-hy] |

*Figure 34.9 — Deal table. Salesforce has spent more than $32B on data-layer assets since 2018 (our sum of disclosed values: MuleSoft, Tableau, Own, Informatica, plus Datorama as reported). SAP spent about €2.0B on three data and AI assets in 2026, and Workday about $2.1B on two agent companies in 2025 (our sums of disclosed or reported values).[^ma-csv][^sap-hy][^wday-paradox][^wday-sana]*

The pattern is clear. Salesforce has bought its way into every layer from integration to BI to catalog and MDM. Its integration record is mixed: Tableau kept its brand but lost market momentum, while MuleSoft became connective tissue for Data 360. ServiceNow has bought smaller pieces and leaned on its single-platform engineering culture. SAP prefers partnerships (Databricks, BigQuery and, since November 2025, Snowflake), but in 2026 it bought three assets it could control: Reltio for master data, Dremio for an open Iceberg engine and Prior Labs for tabular prediction models. That is a build-out of the semantic and data-quality layer under Joule rather than a bet on any one data platform. The vendors' venture arms also hedge: Salesforce Ventures has backed Snowflake, Databricks and Supabase, and ServiceNow and Workday invested in Sigma Computing.[^funding]

## Competitive position

| Dimension | App giants (Salesforce, SAP, ServiceNow, Workday) | Databricks / Snowflake | Hyperscalers (Microsoft, Google, AWS) | Palantir |
|---|---|---|---|---|
| Owns write path | Yes, natively | No; via APIs and reverse ETL | Microsoft yes (Dynamics); others no | Via ontology actions over others' systems |
| Business semantics | Deep but siloed per application | Generic; semantic views and metric views | Fabric IQ, Looker (generic) | Customer-built ontology |
| Cross-system breadth | Weak outside own apps; buying it (Informatica, Dremio) | Strong; neutral hub | Strong within own cloud | Strong; integration-heavy deployments |
| Data scale and cost | Modest; often federates out | Best price-performance at scale | Owns infrastructure margin | Moderate |
| Agent distribution | Embedded in daily workflows | Developer and analyst tools | Copilot in Office and Teams | Executive and operations users |
| Infrastructure | Hyperscalers, plus equipment they run themselves in their own or co-located data centres | Hyperscalers | Own | Any cloud, on-prem, classified |

*Figure 34.10 — Competitive matrix (author judgment from public positioning). Each camp holds one asset the others lack. The app giants hold the write path, the platforms hold scale and neutrality, the hyperscalers hold infrastructure, and Palantir holds the cross-system ontology.*

```mermaid
quadrantChart
    title Write-back control vs cross-system data breadth (author judgment)
    x-axis Narrow data breadth --> Broad data breadth
    y-axis Read-only insight --> Native write-back
    quadrant-1 Agent control points
    quadrant-2 Siloed systems of record
    quadrant-3 Point tools
    quadrant-4 Neutral data hubs
    Salesforce: [0.55, 0.82]
    SAP: [0.50, 0.88]
    ServiceNow: [0.45, 0.78]
    Workday: [0.30, 0.75]
    Palantir: [0.78, 0.66]
    Microsoft: [0.72, 0.62]
    Databricks: [0.88, 0.30]
    Snowflake: [0.85, 0.25]
```

*Figure 34.11 — Positioning (author judgment, not measured data). The app vendors are moving right by acquiring breadth; the data platforms are moving up through operational databases and agent APIs. Palantir already sits near the target corner.*

## Why it's winning / bull case

1. **Write-back is a durable moat.** An agent that changes an order or a payroll record must respect approvals, audit trails and regulations that live in the application. That logic is hard to copy into a warehouse.
2. **Distribution is already paid for.** Agents embedded in screens that millions of users open every day reach adoption faster than a new platform.
3. **The acquisitions fill the gaps.** Informatica gives Salesforce cross-system MDM; Reltio and Dremio give SAP master data and an open Iceberg engine; data.world and Pyramid give ServiceNow a catalog and an analytics layer. Each closes the "you only see your own data" objection.
4. **Zero-copy lowers the switching argument.** Customers need not choose between the lakehouse and the application's data cloud, which reduces sales friction.
5. **Pricing can expand.** If agent meters replace seats at a higher total, as in the worked example, revenue per customer rises even as headcount falls.

## Risks / bear case and open questions

1. **The neutral hub may win.** Most enterprises have dozens of applications. An agent that needs data from all of them may live with the neutral platform, not inside one application vendor.
2. **Seat erosion may outrun agent revenue.** Within a year of launch Salesforce was offering the work of a $2 conversation at $0.10 per action. If AI cuts seats faster than agent volume grows, revenue shrinks.
3. **Integration risk on large deals, and flattering metrics.** Informatica is Salesforce's largest data deal since Tableau. Tableau's post-deal record, and the market cap decline, temper confidence. The headline Data 360 growth (+>200%) was mostly the acquisition: about $1.1B of the $2.4B was Informatica Cloud ARR, and Agentforce ARR was redefined in Q2 FY2027. Then in Q3 Salesforce stopped reporting the ARR figure. The new segment bundles Data 360 with three acquired businesses, and Informatica alone added $470M of revenue in the quarter. Investors still cannot see organic data-cloud growth on a like-for-like basis.[^comps-crm][^crm-q2fy27][^crm-q3fy27]
4. **Margins on consumption.** Data clouds running on hyperscalers carry infrastructure cost in COGS, which dilutes gross margin the way serverless does at Databricks ([Ch 25](ch25-databricks.md)).
5. **Open questions.** What is organic data-cloud growth once Informatica laps its 2025-11-18 close (from Q4 FY2027, Nov 2026–Jan 2027), and will Salesforce resume an ARR disclosure? How many SAP customers buy the SAP-managed "SAP Snowflake" edition rather than connect a Snowflake account they already have? What does SAP do with Dremio's open-source engine and its partner channel, including storage partners, once BDC itself is Iceberg-native (planned for Q1 2027)? When does Workday's Databricks link leave beta, and will the sharing stay bidirectional? Does ServiceNow's de-rating force a larger data or AI acquisition?

## Relevance to Everpure

> **Storage bridge.** App-vendor data clouds are multi-tenant SaaS services on hyperscaler object storage. The storage decision belongs to the vendor, not the customer. Storage leverage therefore appears only where data leaves the SaaS boundary: Iceberg/Delta tables shared out, backups, sovereign or on-prem deployments, and local copies for AI pipelines. See the companion *Everpure Tech Atlas* for object-storage and data-protection detail.

SAP's BDC runs on public cloud: AWS, Azure and Google Cloud. The other vendors run a mix. Workday hosts its applications on AWS and Google Cloud and in co-location data centres. Salesforce uses cloud providers, through Hyperforce, alongside infrastructure it designs and operates in third-party facilities. ServiceNow still serves customers mainly from its own equipment in co-located data centres, but expects to rely more on public cloud.[^app-infra] The openings for Everpure-type infrastructure follow from that: SAP's sovereign cloud, ServiceNow's own data-centre equipment and customer-hosted option, Palantir's on-prem and classified deployments, and Oracle's Cloud@Customer and dedicated regions.

SAP's sovereign cloud is the clearest of these. It comes in three forms: on selected hyperscalers, on SAP Cloud Infrastructure in SAP's own data-centre network, and **On-Site**, where SAP runs the infrastructure inside a data centre the customer owns or chooses. In Germany, SAP says capabilities for the public sector "will be available soon" on Delos Cloud. The data products are still catching up. In September 2025 SAP scheduled sovereign BDC capabilities in Australia for 2026, and we found no launch notice (checked 2026-12-30). At TechEd in October 2026 it planned to add Datasphere, AI Core and Joule to its sovereign cloud on AWS in the UK, Australia and Canada in Q4 2026.[^sap-sov]

Two late-2026 data points sharpen the picture.

- **Most of the data an app-vendor data cloud uses is not copied into it.** Of the 177 trillion records Data 360 ingested in Q3 FY2027, 146 trillion came through Zero Copy (company-stated). The data stays in Snowflake, Databricks or BigQuery, usually on hyperscaler object storage. The storage decision therefore sits with the lakehouse, not with Salesforce. For a storage vendor, that makes the lakehouse partnerships ([Ch 25](ch25-databricks.md), [Ch 26](ch26-snowflake.md)) the route to influence, more than the SaaS vendors themselves.[^crm-q3fy27]
- **SAP's BDC is moving to open formats.** SAP owns Dremio's federation engine and plans native Iceberg support with a Polaris-based catalog for Q1 2027. Any Iceberg engine can, in principle, read open tables wherever they sit, including on customer-managed S3-compatible storage. SAP has not said publicly whether BDC data products may live on customer-managed storage, so that is the question to ask.[^sap-teched]

**Options a strategy team might evaluate, based on public information:**

| Option | What it would mean | Why it could matter | Watch-outs |
|---|---|---|---|
| Deepen the Dremio relationship under SAP | Keep the FlashBlade plus Dremio hybrid-Iceberg design current as Dremio joins BDC (SAP paid ~€0.5B cash; native Iceberg and a Polaris-based catalog are planned for BDC in Q1 2027) | SAP customers wanting SAP data products next to on-prem data gain a supported pattern[^briefing-a][^sap-teched] | SAP may steer Dremio toward BDC in the cloud and narrow third-party channels; SAP guides Dremio and Prior Labs as dilutive, which may limit non-core partner investment |
| Target sovereign deployments | Position as infrastructure for sovereign SAP, Palantir and Oracle footprints | Sovereignty rules favour local, customer-controlled storage | Provider-led procurement; long cycles |
| Land shared-out tables on-prem | Be the S3-compatible home for Iceberg/Delta tables that zero-copy links read | Mirrors the Databricks OpenSharing play (Everpure is a launch partner)[^dbx-storage] | App vendors' zero-copy partners today are cloud platforms, not storage |
| Discover and classify SaaS-derived copies | Extend Data Intelligence (1touch) connectors to the copies of Salesforce, SAP and Workday data, and expose the labels to the vendors' agents through its MCP interface (Oct 2026) | Copies spread with reverse ETL and federation; classification is the governance gap; Salesforce already exposes Data 360 through an MCP server, so MCP is a shared interface[^briefing-a][^sf-df26] | Informatica (Salesforce), Reltio (SAP) and data.world (ServiceNow) now sell overlapping catalog and MDM capability |
| SaaS data resilience | Partner on backups of SaaS data held outside the SaaS vendor | Salesforce's Own deal shows the value of SaaS data protection[^ma-csv] | Salesforce now competes directly in Salesforce backup |

*Figure 34.12 — Options (public information only). The main threat is indirect: if agents and their data live inside SaaS clouds, less enterprise data lands on customer-owned infrastructure.*

See [Ch 45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) for storage vendors moving up the stack and [Ch 22](../03-ai-data-stack/ch22-agents-and-data.md) for why agents raise the value of write-back.

## Conversation playbook

**Questions for the vendors' product leaders**

1. "When an Agentforce or Joule agent needs data held in Databricks, does it query in place, cache it, or copy it, and who pays for that compute?" *Good:* a precise answer on federation versus caching, with latency and billing named.
2. "What share of agent actions write back to a system of record, as opposed to answering questions?" *Good:* a measured ratio, and an explanation of how approvals and audit apply.
3. "How do customers trade seat licences for agent consumption at renewal?" *Good:* real contract mechanics (credit pools, conversion rates), not a slogan.

**Questions for engineers and partners**

1. "Is zero-copy exposed through an open protocol (Iceberg REST, Delta Sharing, OpenSharing) or a proprietary connector?" *Good:* protocol names and where the metadata is authoritative.
2. "Where do BDC data products physically live, and can they reside on customer-managed object storage?" *Good:* a clear answer on which hyperscaler regions host them and any sovereign or on-prem options.
3. "How does the catalog reconcile application semantics with the lakehouse's own semantic layer?" *Good:* named mechanisms (OSI, metric views, ontology mappings) and an honest view of drift.

**What good answers sound like.** They separate reading from writing, name the protocol behind "zero-copy", and label metrics correctly (company-stated ARR versus GAAP revenue).

**Don't say this**

- "Zero-copy means no data moves." *Queries still move data across networks, and caches hold copies.*
- "Salesforce's Data Cloud revenue is $900M." *$900M was FY2025 "Data Cloud and AI" ARR. The last company-stated figure is Data 360 ARR of $2.4B (Q2 FY2027), including $1.1B of Informatica; Salesforce did not update it in Q3, and neither figure is GAAP revenue.*
- "SAP chose Databricks over Snowflake." *SAP embeds Databricks and added BigQuery (October 2025) and Snowflake (November 2025); it partners with all three, lists AWS and Microsoft as BDC Connect partners too, and owns Dremio.*
- "SAP's Dremio price was never disclosed." *SAP's Half-Year Report 2026 puts the cash consideration at about €0.5B, roughly 30% of Dremio's 2022 private mark.*
- "ServiceNow's data.world deal is still pending." *It closed in July 2025, and ServiceNow has since added Pyramid Analytics (closed March 2026).*
- "Palantir is a database company." *It sells an ontology and applications over other systems' data.*
- "App vendors will replace the lakehouse." *They federate with it; the contest is over where agents run.*

## Key terms

- [System of record](../glossary.md#system-of-record) — the application whose data is the authoritative version of a business fact.
- [System of intelligence](../glossary.md#system-of-intelligence) — the layer that combines data across systems so analytics and agents can decide and act.
- [Write-back](../glossary.md#write-back) — an agent or tool changing data in the source application, subject to its business rules.
- [Zero-copy data sharing](../glossary.md#zero-copy-data-sharing) — granting another platform query access to data in place, without bulk duplication.
- [Data Cloud](../glossary.md#data-cloud) — Salesforce's customer-data and lakehouse layer behind Agentforce, renamed Data 360 at Dreamforce in October 2025.
- [Agentforce](../glossary.md#agentforce) — Salesforce's AI agent platform, priced per conversation or per action.
- [Business Data Cloud](../glossary.md#business-data-cloud) — SAP's data service packaging application data as semantic data products, with Databricks embedded.
- [Workflow Data Fabric](../glossary.md#workflow-data-fabric) — ServiceNow's data layer combining RaptorDB, zero-copy connectors and a catalog.
- [Ontology](../glossary.md#ontology) — Palantir's model of business objects, relationships and actions mapped onto source data.
- [Master data management](../glossary.md#master-data-management) — maintaining one authoritative record for entities such as customers and products across systems.
- [Semantic layer](../glossary.md#semantic-layer) — shared business definitions of metrics and entities used by BI tools and agents.
- [Reverse ETL](../glossary.md#reverse-etl) — syncing modelled warehouse data back into operational applications.
- [Flex Credits](../glossary.md#flex-credits) — Salesforce's consumption currency for Agentforce actions.
- [Seat-based pricing](../glossary.md#seat-based-pricing) — charging per named user, which exposes vendors when agents replace users.

## Sources

[^comps-crm]: AI Data Atlas dataset `data/public_comps.csv`, Salesforce row as_of 2026-12-02 (market cap $158.32B and EV $192.70B at the $192.37 close, before the after-hours Q3 FY2027 release; NTM proxy = FY2027 guide midpoint $46.33B, EV/NTM 4.2x; EV/TTM 4.25x; after-hours $171.79, implying ~$141B, estimate), source https://stockanalysis.com/stocks/crm/statistics/; prior snapshot as_of 2026-10-30 (market cap $188.61B, 5.0x TTM); retrieved 2026-12-03. Percentage changes are our arithmetic.
[^comps-now]: AI Data Atlas dataset `data/public_comps.csv`, ServiceNow row as_of 2026-12-02 (market cap $93.45B, EV $94.91B, TTM revenue $15.43B, 6.2x; post-split share count), source https://stockanalysis.com/stocks/now/statistics/; prior snapshot as_of 2026-10-01 (market cap $142.4B, 9.8x); retrieved 2026-12-03.
[^comps-sap]: AI Data Atlas dataset `data/public_comps.csv`, SAP row as_of 2026-12-02 (market cap $236.60B, EV $236.71B, TTM revenue $44.73B in USD per stockanalysis, 5.3x), source https://stockanalysis.com/stocks/sap/statistics/; prior snapshot as_of 2026-10-30 (market cap $273.8B, 6.3x on a converted EUR TTM); retrieved 2026-12-03.
[^comps-wday]: AI Data Atlas dataset `data/public_comps.csv`, Workday row as_of 2026-12-02 (market cap $41.92B, EV $42.48B; NTM proxy $10.67B = FY2027 subscription guide $9.958B plus ~$0.71B services implied by the August total guide, estimate; 4.0x), source https://stockanalysis.com/stocks/wday/statistics/; prior snapshot as_of 2026-10-16 (market cap $45.99B, 4.4x); retrieved 2026-12-03.
[^comps-pltr]: AI Data Atlas dataset `data/public_comps.csv`, Palantir row as_of 2026-12-02 (market cap $442.96B, EV $432.63B; NTM proxy = FY2026 guide midpoint $8.532B, 50.7x; EV/TTM 59.4x on $7.29B; TTM GAAP gross margin 84.7%), source https://stockanalysis.com/stocks/pltr/statistics/; prior snapshot as_of 2026-10-30 (market cap $442.43B, 70.3x TTM); retrieved 2026-12-03.
[^comps-orcl]: AI Data Atlas dataset `data/public_comps.csv`, Oracle row (Q1 FY2027 = Jun–Aug 2026; OCI revenue +121%), sources https://stockanalysis.com/stocks/orcl/market-cap/ and https://storagenewsletter.com/2026/09/23/oracle-fiscal-1q27-financial-results, as of 2026-10-23; retrieved 2026-11-01.
[^ma-csv]: AI Data Atlas dataset `data/ma_deals.csv`, rows for Workday–Platfora (Workday blog, 2016-07-21), Salesforce–MuleSoft (Salesforce release, 2018-03-20), Salesforce–Datorama (Calcalist, 2018-07-16), Salesforce–Tableau (Cooley, 2019-06-10), Salesforce–Own (2024-09-05; training knowledge, not re-verified), ServiceNow–Moveworks, ServiceNow–data.world and Salesforce–Informatica; as of 2026-11-01.
[^infa]: Salesforce via Business Wire (FinancialContent), "Salesforce Completes Acquisition of Informatica," https://markets.financialcontent.com/clarkebroadcasting.mymotherlode/article/bizwire-2025-11-18-salesforce-completes-acquisition-of-informatica, published 2025-11-18; Bloomberg Law, "Salesforce Reaches an $8 Billion Deal to Buy Informatica," https://news.bloomberglaw.com/tech-and-telecom-law/salesforce-agrees-to-buy-informatica-in-deal-worth-8-billion, published 2025-05; retrieved 2026-11-01.
[^moveworks]: ServiceNow via Business Wire, "ServiceNow completes acquisition of Moveworks," https://www.businesswire.com/news/home/20251215128980/en/ServiceNow-completes-acquisition-of-Moveworks, published 2025-12-15; retrieved 2026-11-01.
[^dataworld]: TechCrunch, "ServiceNow acquires data.world two months after acquiring Moveworks," https://techcrunch.com/2025/05/07/servicenow-acquires-data-world-two-months-after-acquiring-moveworks, published 2025-05-07; retrieved 2026-11-01. Terms undisclosed; for the closing see the ServiceNow filings in the note on data.world and Pyramid Analytics.
[^dremio]: Dremio newsroom, "SAP to Acquire Dremio to Unify SAP and Non-SAP Data to Power Agentic AI," https://www.dremio.com/newsroom/sap-to-acquire-dremio-to-unify-sap-and-non-sap-data-to-power-agentic-ai/, published 2026-05-04; CIO.com, https://www.cio.com/article/4166881/sap-to-acquire-data-lakehouse-vendor-dremio.html, 2026-05; retrieved 2026-11-01 (via `meta/research-briefing.md`). Closing date and price: see the SAP Half-Year Report note.
[^briefing-a]: AI Data Atlas, `meta/research-briefing.md`, section A (Everpure Data Intelligence/1touch, FlashBlade–Dremio joint solution per https://www.dremio.com/partners/pure-storage/ and the 2024-10 solution brief), compiled 2026-11-01; retrieved 2026-11-01.
[^zcpn]: CIO.com, "Salesforce debuts Zero Copy Partner Network to ease data integration," https://www.cio.com/article/2095136/salesforce-debuts-zero-copy-partner-network-to-ease-data-integration.html, published 2024-04; retrieved 2026-11-01. Partner list at launch (Snowflake, Databricks, BigQuery, Redshift) is settled pre-2025 fact (reviewer-confirmed); later additions not re-checked.
[^sf-snow]: Salesforce press release, "Salesforce Unveils Zero Copy Partner Network, an Ecosystem Committed to Secure, Bidirectional Zero Copy Integration with Salesforce Data Cloud," https://www.salesforce.com/news/press-releases/2024/04/25/zero-copy-partner-network/, published 2024-04-25; retrieved 2026-12-30.
[^sf-dc-hist]: Salesforce press release, "Salesforce Announces Genie – a New Data Platform Powering the World's First Real-Time CRM," https://www.salesforce.com/news/press-releases/2022/09/20/genie-news/, published 2022-09-20; retrieved 2026-12-30.
[^af-launch]: Salesforce press releases on Agentforce: announcement, https://www.salesforce.com/news/press-releases/2024/09/12/agentforce-announcement/, published 2024-09-12; general availability, https://www.salesforce.com/news/press-releases/2024/10/29/agentforce-general-availability-announcement/, published 2024-10-29; retrieved 2026-12-30.
[^af-price]: Salesforce, Agentforce announcement ($2 per conversation), https://www.salesforce.com/news/press-releases/2024/09/12/agentforce-announcement/, published 2024-09-12; Salesforce, Flex Credits announcement ($0.10 per action; $500 per 100,000 credits), https://www.salesforce.com/news/press-releases/2025/05/15/agentforce-flexible-pricing-news/, published 2025-05-15; Salesforce, "Agentforce Pricing" (both models still listed; one org cannot use both), https://www.salesforce.com/agentforce/pricing/, n.d.; retrieved 2026-12-30. Company list prices.
[^sf-q4fy25]: Salesforce, "Salesforce Announces Fourth Quarter and Fiscal 2025 Results," https://www.salesforce.com/news/press-releases/2025/02/26/fy25-q4-earnings/, published 2025-02-26; retrieved 2026-12-30. Data Cloud and AI ARR $900M, up 120% YoY, company-stated; FY2025 = Feb 2024–Jan 2025.
[^sf-d360]: Salesforce product page and Dreamforce 2025 coverage (salesforceben.com; Tableau help) of the Data Cloud → Data 360 rename under Agentforce 360, ~2025-10-14; retrieved 2026-11-01 via `meta/verified-facts.md` #11 and `meta/research-briefing.md` integrator note.
[^crm-q2fy27]: Salesforce, Q2 FY2027 results release (investor.salesforce.com) and investor deck, https://s205.q4cdn.com/626266368/files/doc_financials/2027/q2/, published 2026-08-26; retrieved 2026-11-01 via `meta/verified-facts.md` #19. Revenue GAAP; ARR, Agentic Work Units and guidance company-stated; FY2027 = Feb 2026–Jan 2027.
[^osi]: Snowflake press release, "Snowflake, Salesforce, dbt Labs, and More, Revolutionize Data Readiness for AI with Open Semantic Interchange Initiative," https://snowflake.com/en/news/press-releases/snowflake-salesforce-dbt-labs-and-more-revolutionize-data-readiness-for-ai-with-open-semantic-interchange-initiative, published 2025-09-23; retrieved 2026-11-01.
[^tableau-next]: IT Brief UK, "Salesforce launches Tableau Next to automate data analysis," https://itbrief.co.uk/story/salesforce-launches-tableau-next-to-automate-data-analysis, published 2025-04; retrieved 2026-11-01.
[^now-wdf]: ServiceNow, "ServiceNow introduces Workflow Data Fabric, forging a new generation of AI-fueled productivity for the enterprise," https://s205.q4cdn.com/537566246/files/doc_news/ServiceNow-introduces-Workflow-Data-Fabric-forging-a-new-generation-of-AI-fueled-productivity-for-the-enterprise-10-23-2024-traffic-2024.pdf, published 2024-10-23 (RaptorDB Pro; zero-copy partnerships with Databricks and Snowflake); ServiceNow via Business Wire, "ServiceNow Enhances Its Workflow Data Fabric With New Ecosystem to Power AI agents and Workflows With Real-Time Intelligence," https://www.nasdaq.com/press-release/servicenow-enhances-its-workflow-data-fabric-new-ecosystem-power-ai-agents-and, published 2025-05-07 (connector list); retrieved 2026-12-30. Company-stated.
[^now-ir]: ServiceNow investor-relations releases on Workflow Data Fabric (2024-10-23), RaptorDB Pro and Knowledge 2025 (Workflow Data Network; data.world agreement, terms undisclosed), ServiceNow IR PDFs at s205.q4cdn.com/537566246/; Constellation Research, constellationr.com; Computer Weekly ("recent acquisition"); retrieved 2026-11-01 via `meta/verified-facts.md` #18. Company-stated.
[^now-act]: ServiceNow, Knowledge 2025 announcement of AI Control Tower (May 2025), ServiceNow newsroom https://www.servicenow.com/company/media/press-room.html (exact URL not captured); current name and status per the Q3 2026 release and Constellation Research, "ServiceNow Q3 mixed, but strong Control Tower demand," https://www.constellationr.com/insights/news/servicenow-q3-mixed-strong-control-tower-demand, 2026-10; retrieved 2026-12-03.
[^now-proplus]: ServiceNow, "ServiceNow moves beyond the sidecar AI era, giving customers a complete AI-native experience across all products and packages," https://s205.q4cdn.com/537566246/files/doc_news/ServiceNow-moves-beyond-the-sidecar-AI-era-giving-customers-a-complete-AI-native-experience-across-all-products-and-packages-2026.pdf, published 2026-04-09; TechTarget, "ServiceNow AI pricing change takes on enterprise ROI struggles," https://www.techtarget.com/it-infrastructure/news/366641692/ServiceNow-AI-pricing-change-takes-on-enterprise-ROI-struggles, published 2026-04-10 (tier names, usage pool and undisclosed prices, press-reported); ServiceNow, Form 8-K Ex. 99.1 (Q4 2024 results), https://www.sec.gov/Archives/edgar/data/1373715/000137371525000007/erq4fy24.htm, published 2025-01-29 (AI agents in Pro Plus and Enterprise Plus, shift toward consumption-based monetization); retrieved 2026-12-30.
[^app-infra]: Workday, Form 10-Q for Q3 FY2027, https://www.sec.gov/Archives/edgar/data/1327811/000132781126000058/wday-20261031.htm, published 2026-11-24; Salesforce, FY2026 Annual Report (Form 10-K), https://s205.q4cdn.com/626266368/files/doc_financials/2026/ar/Salesforce-FY26-Annual-Report_Bookmarked.pdf, 2026-03; ServiceNow, Form 10-K for FY2025, https://www.sec.gov/Archives/edgar/data/1373715/000137371526000007/now-20251231.htm, published 2026-01-29; SAP, "Open data ecosystem" (BDC on AWS, Azure and Google Cloud), https://www.sap.com/products/data-cloud/open-data-ecosystem.html, n.d.; retrieved 2026-12-30.
[^now-fin]: AI Data Atlas dataset `data/company_financials.csv`, ServiceNow Q2 2026 rows (total revenue $3.99B, +24.0%, GAAP via stockanalysis), source https://stockanalysis.com/stocks/now/revenue/, as of 2026-10-01; retrieved 2026-11-01.
[^sap-bdc]: SAP News Center, "SAP Debuts Business Data Cloud with Databricks to Turbocharge Business AI," https://news.sap.com/2025/02/sap-business-data-cloud-databricks-turbocharge-business-ai/, published 2025-02-13; retrieved 2026-12-30.
[^sap-price]: SAP, "SAP AI plans and pricing," https://www.sap.com/canada/products/artificial-intelligence/pricing.html (rates per agent action) and https://www.sap.com/products/artificial-intelligence/pricing.html (Base AI included, Premium AI in AI Units), n.d.; SAP, "Breaking down the SAP BDC pricing model" (SAP user groups), https://assets.dm.ux.sap.com/sap-user-groups/pdfs/260416_breaking_down_the_sap_bdc_pricing_model.pdf, 2026-04-16 (BDC core capacity in Capacity Units); retrieved 2026-12-30. Company-stated; SAP publishes no currency price per unit on these pages.
[^sap-snow]: SAP News, "SAP and Snowflake…" (SAP Snowflake; SAP BDC Connect for Snowflake; third partner after SAP Databricks and Google BigQuery), https://news.sap.com/2025/11/sap-snowflake-data-enterprise-ai-business-data-fabric/, published 2025-11-04; Business Wire, 2025-11-04; retrieved 2026-11-01 via `meta/verified-facts.md` #12. Planned GA dates company-stated.
[^sap-sov]: SAP, "SAP Sovereign Cloud," https://www.sap.com/products/security-and-sovereignty/sovereign-cloud.html, n.d.; SAP News Australia, "SAP expands Australian Sovereign Cloud capabilities as part of ongoing public sector investment," https://news.sap.com/australia/2025/09/03/sap-expands-australian-sovereign-cloud-capabilities-as-part-of-ongoing-public-sector-investment/, published 2025-09-03; SAP, "SAP TechEd Innovation News Guide 2026," https://www.sap.com/topics/events/teched/innovation-news-guide-2026, 2026-10; retrieved 2026-12-30. Company-stated plans.
[^sap-q3]: SAP SE, Form 6-K Ex. 99.1, Q3 2026 quarterly statement, https://www.sec.gov/Archives/edgar/data/0001000184/000110465926118617/tm2628113d1_ex99-1.htm, published 2026-10-21; via `data/public_comps.csv`; retrieved 2026-11-01. IFRS; FY = calendar year.
[^wday-agents]: Workday, "The Next Generation of Workforce Management is Here–Workday Unveils New Agent System of Record," https://investor.workday.com/files/doc_news/The-Next-Generation-of-Workforce-Management-is-HereWorkday-Unveils-New-Agent-System-of-Record-02-11-2025-2025.pdf, published 2025-02-11; retrieved 2026-12-30. Paradox and Sana are sourced in the next two notes.
[^wday-flex]: Workday, Form 10-K for FY2026, https://www.sec.gov/Archives/edgar/data/1327811/000132781126000014/wday-20260131.htm, published 2026-03-06; Workday, "Flex Credits," https://www.workday.com/en-us/ai-agents/ai-flex-credits.html, n.d.; retrieved 2026-12-30. Company-stated; the pages give no price per credit.
[^wday-dc]: Workday newsroom, "Workday Introduces Workday Data Cloud…," https://newsroom.workday.com/, published 2025-09-16, and BigQuery addition, Workday newsroom, published 2025-11-19; Snowflake blog on externally managed Iceberg tables over Workday Data Cloud, published 2025-10-28; retrieved 2026-11-01 via `meta/verified-facts.md` #17. Company-stated.
[^wday-q2]: Workday, "Workday Announces Fiscal 2027 Second Quarter Financial Results," https://investor.workday.com/news-and-events/press-releases/news-details/2026/Workday-Announces-Fiscal-2027-Second-Quarter-Financial-Results/default.aspx, published 2026-08-27; retrieved 2026-11-01. GAAP; FY2027 = Feb 2026–Jan 2027.
[^pltr-aip]: Palantir documentation, "AI Platform (AIP): Overview," https://www.palantir.com/docs/foundry/aip/overview/, n.d.; Palantir, Form 10-K for FY2023 (AIP first deployed in 2023), https://www.sec.gov/Archives/edgar/data/1321655/000132165524000022/pltr-20231231.htm, published 2024-02-20; Palantir, Form 10-K for FY2025 (principal office in Aventura, Florida; formerly Denver), https://www.sec.gov/Archives/edgar/data/1321655/000132165526000011/pltr-20251231.htm, published 2026-02-17; retrieved 2026-12-30.
[^pltr-fin]: AI Data Atlas dataset `data/company_financials.csv`, Palantir FY2025 total revenue $4.48B and TTM $6.16B (GAAP via stockanalysis), https://stockanalysis.com/stocks/pltr/revenue/, as of 2026-10-30; retrieved 2026-11-01.
[^ms-credits]: Microsoft Learn, "Copilot Studio licensing," https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing, and "Microsoft Fabric concepts and licenses," https://learn.microsoft.com/en-us/fabric/enterprise/licenses, n.d.; retrieved 2026-12-30.
[^fabric-mirror]: Microsoft Learn, "Mirroring in Microsoft Fabric," https://learn.microsoft.com/en-us/fabric/mirroring/overview, n.d.; cited in Ch 9; retrieved 2026-11-01.
[^ignite]: Microsoft Azure blog, "Azure at Microsoft Ignite 2025: all the intelligent cloud news explained," https://azure.microsoft.com/en-us/blog/azure-at-microsoft-ignite-2025-all-the-intelligent-cloud-news-explained/, published 2025-11; retrieved 2026-11-01.
[^fabric-cust]: Theobald Software, "SAP Meets Microsoft Fabric: Key Takeaways from FabCon 2025," https://theobald-software.com/en/blog/fabcon-2025, published 2025-04; retrieved 2026-11-01. Company-stated figure via secondary recap.
[^oracle-aiw]: Oracle press release, "Oracle Database@Google Cloud adds new Oracle AI Database services…," https://www.oracle.com/news/announcement/ai-world-oracle-database-at-google-cloud-adds-new-oracle-ai-database-services-2025-10-14/, published 2025-10-14; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^dbx-storage]: Databricks blog, "Announcing the Databricks Storage Ecosystem: Governing the Enterprise Data Estate Wherever It Lives," https://www.databricks.com/blog/announcing-databricks-storage-ecosystem-governing-enterprise-data-estate-wherever-it-lives, published 2026-06-10; retrieved 2026-11-01 (cited in Ch 25).
[^funding]: AI Data Atlas dataset `data/private_funding.csv` (Snowflake Series G 2020, Databricks Series G 2021, Supabase Series F 2026 and Sigma Computing Series E 2026 rows naming Salesforce Ventures, ServiceNow and Workday ventures), as of 2026-11-01; retrieved 2026-11-01.
[^wday-paradox]: Workday, "Workday Completes Acquisition of Paradox," https://investor.workday.com/news-and-events/press-releases/news-details/2025/Workday-Completes-Acquisition-of-Paradox-10-01-2025/default.aspx, published 2025-10-01 (terms not disclosed in the release); Staffing Industry Analysts, "Workday completes acquisition of conversational AI firm Paradox," https://www.staffingindustry.com/editorial/it-staffing-report/workday-completes-acquisition-of-conversational-ai-firm-paradox, 2025-10 (cites an August 2025 SEC filing: $1.0B cash; press-reported); retrieved 2026-12-03.
[^wday-sana]: Workday, "Workday Completes Acquisition of Sana," https://investor.workday.com/news-and-events/press-releases/news-details/2025/Workday-Completes-Acquisition-of-Sana-11-04-2025/default.aspx, published 2025-11-04; retrieved 2026-12-03. ~$1.1B for all outstanding shares per Workday's announcement of the agreement (company-stated at signing; final price not restated at closing).
[^wday-q3]: Workday, "Workday Announces Fiscal 2027 Third Quarter Financial Results," https://investor.workday.com/news-and-events/press-releases/news-details/2026/Workday-Announces-Fiscal-2027-Third-Quarter-Financial-Results/default.aspx, published 2026-11-24; via `data/public_comps.csv` and `data/company_financials.csv`; retrieved 2026-12-03. GAAP revenue and subscription revenue; 12-month subscription backlog and AI ACV company-stated; guidance company-stated; FY2027 = Feb 2026–Jan 2027.
[^wday-snow-ga]: Snowflake release notes, "Oct 7, 2026: Zero-copy integration for Workday Data Cloud (General availability)," https://docs.snowflake.com/release-notes/2026/other/2026-10-07-workday-data-cloud-zerocopy-ga, published 2026-10-07; Snowflake blog, "Workday Data Cloud and Snowflake zero-copy integration," https://www.snowflake.com/en/blog/workday-data-cloud-snowflake-zero-copy-integration/, 2026-10; Workday release of 2025-09-16 (early adopters 1H 2026; GA later in 2026, company-stated plan); retrieved 2026-12-03; Workday, "Workday Data Cloud," https://www.workday.com/en-us/why-workday/our-technology/data-cloud.html, n.d.; Databricks blog, "Announcing Workday Data Connect federation in Unity Catalog," https://www.databricks.com/blog/announcing-workday-data-connect-federation-unity-catalog, published 2026-10-08; Google Cloud, BigQuery release notes, entry of 2026-11-02 (Workday Data Lake as a remote catalog provider, GA), https://docs.cloud.google.com/bigquery/docs/release-notes; retrieved 2026-12-30.
[^crm-q3fy27]: Salesforce, "Salesforce Delivers Record Third Quarter Fiscal 2027 Results," https://investor.salesforce.com/news/news-details/2026/Salesforce-Delivers-Record-Third-Quarter-Fiscal-2027-Results/default.aspx, published 2026-12-02; via `data/company_financials.csv` and `meta/refresh-2026-12/r1-public-findings.md`; FourWeekMBA, https://fourweekmba.com/ai-salesforce-skips-agentforce-arr-work-units-hit-7-2b-in-q3/, ~2026-12-02 (absence of ARR, press-reported); retrieved 2026-12-03. Revenue, segment revenue, RPO/cRPO GAAP; Informatica contribution, Agentic Work Units and records ingested company-stated; guidance company-stated; ~9% ex-Informatica growth is our estimate; after-hours move from stockanalysis market data. Q3 FY2027 = Aug–Oct 2026.
[^sf-df26]: Salesforce news, "Salesforce Unveils AIforce," https://www.salesforce.com/news/stories/aiforce-announcement/, 2026-09 (Dreamforce 2026-09-15 to 17); Salesforce blog, "Turning data into trusted, shared context with the Agent Context Engine," https://www.salesforce.com/blog/agent-context-engine-trusted-shared-context/, 2026; Salesforce press release, "Salesforce Turns Enterprise Applications into Enterprise Capabilities," https://www.salesforce.com/ap/news/press-releases/2026/08/25/salesforce-turns-enterprise-applications-into-enterprise-capabilities/, published 2026-08-25 (Data 360 MCP Server GA, ~200 APIs, company-stated); retrieved 2026-12-03 via `meta/refresh-2026-12/r4-product-findings.md`.
[^now-q3]: ServiceNow, "ServiceNow Reports Third Quarter 2026 Financial Results" (Business Wire via Finviz), https://finviz.com/news/410638/servicenow-reports-third-quarter-2026-financial-results, published 2026-10-28; company 8-K, https://www.sec.gov/Archives/edgar/data/0001373715/000137371526000092/erq3fy26.htm; TradingKey transcript summary, https://www.tradingkey.com/news/transcripts/262249602-tradingkey (Control Tower net new ACV >6x, press-reported); retrieved 2026-12-03. Revenue, subscription revenue and cRPO GAAP; AI ACV target and subscription guidance company-stated.
[^now-dw-close]: ServiceNow, Form 10-Q for Q2 2025, https://www.sec.gov/Archives/edgar/data/1373715/000137371525000276/now-20250630.htm, published 2025-07-24, and Form 10-K for FY2025, https://www.sec.gov/Archives/edgar/data/1373715/000137371526000007/now-20251231.htm, published 2026-01-29 (both: data.world acquisition completed in July 2025, not material; day not stated); retrieved 2026-12-30; ServiceNow, "Pyramid Analytics" (announced 2026-02-12; closed 2026-03-10; terms undisclosed), https://www.servicenow.com/workflow/news/pyramid-analytics-expanding-data-driven-ai.html; via `data/ma_deals.csv`; retrieved 2026-12-03.
[^sap-hy]: SAP SE, Form 6-K Ex. 99.2 (Half-Year Report 2026, IFRS), https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm, published 2026-07-23; via `data/ma_deals.csv` (new and corrected rows); retrieved 2026-12-03. Reltio total consideration €1,076M (disclosed); Dremio cash ≈€0.5B and Prior Labs cash ≈€0.4B (disclosed, approximate; purchase-price allocation incomplete); >€100M combined 2026 non-IFRS operating-profit dilution (company guidance). USD conversions at the ECB reference rate of 1.1770 on 2026-05-07 (OJ C/2026/2470, https://eur-lex.europa.eu/eli/C/2026/2470/oj/eng/pdf) are estimates.
[^sap-teched]: SAP News, "Advancing SAP Lakehouse and New Data Fabric Innovations in SAP Business Data Cloud," https://news.sap.com/2026/10/sap-lakehouse-new-data-fabric-innovations-sap-bdc-autonomous-enterprise/, published 2026-10-29; retrieved 2026-12-30; SAP, "SAP TechEd Innovation News Guide 2026," https://www.sap.com/topics/events/teched/innovation-news-guide-2026, 2026-10 (lakehouse general availability planned for Q1 2027; Ontology Manager beta planned for November 2026); retrieved 2026-12-30. Company-stated.
[^sap-fabric]: SAP News, "SAP and Microsoft… SAP Business Data Cloud Connect for Microsoft Fabric," https://news.sap.com/2025/11/sap-bdc-connect-for-microsoft-fabric-business-insights-ai-innovation/, published 2025-11-18 (general availability then planned for Q3 2026); heise online, "SAP bleibt Vertragspartner: Databricks-Funktionen wandern in Business Data Cloud," https://www.heise.de/news/SAP-bleibt-Vertragspartner-Databricks-Funktionen-wandern-in-Business-Data-Cloud-11540369.html, published 2026-11-27 (end of Q1 2027, press-reported); SAP, "SAP Sapphire Innovation News Guide 2026," https://www.sap.com/topics/events/sapphire/innovation-news-guide-2026, 2026-05 (Amazon Athena link planned for H1 2027); retrieved 2026-12-30. No general-availability notice for either link was found (checked 2026-12-30).
[^snow-sapzc]: Snowflake release notes, "May 4, 2026: SAP BDC Zerocopy Connector (General availability)," https://docs.snowflake.com/en/release-notes/2026/other/2026-05-04-Snowflake-SAP-zerocopy-integration, published 2026-05-04 (covers both SAP Snowflake and SAP BDC Connect for Snowflake); retrieved 2026-12-30.
[^pltr-q3]: Palantir, Form 8-K Ex. 99.1 (Q3 2026 results), https://www.sec.gov/Archives/edgar/data/0001321655/000132165526000045/a2026q3ex991pressrelease.htm, published 2026-11-02; retrieved 2026-12-03. GAAP revenue $2,313.4M (+96%); US commercial $984M (+148%); US government $953M; FY2026 guide $8.530–8.534B (company guidance).
[^pltr-dbx]: Databricks press release, "Palantir and Databricks Announce Strategic Product Partnership to Deliver Secure and Efficient AI to Customers," https://www.databricks.com/company/newsroom/press-releases/palantir-and-databricks-announce-strategic-product-partnership, published 2025-03-13 (also PR Newswire, https://www.prnewswire.com/in/news-releases/palantir-and-databricks-announce-strategic-product-partnership-to-deliver-secure-and-efficient-ai-to-customers-302400756.html); retrieved 2026-12-03. Commercial terms not disclosed.
[^pltr-snow]: TechTarget, "Snowflake, Palantir team to simplify AI, insight generation," https://www.techtarget.com/searchdatamanagement/news/366632860/Snowflake-Palantir-team-to-simplify-AI-insight-generation, published 2025-10-16; Palantir documentation, "Snowflake" connector (virtual tables and Iceberg syncs generally available), https://www.palantir.com/docs/foundry/available-connectors/snowflake/, n.d.; retrieved 2026-12-30.
[^oracle-fdi]: Oracle press release, "Oracle Expands Fusion Data Intelligence with New Deep Insight Agents, Operational Analytics and AI Capabilities," https://www.oracle.com/news/announcement/ai-world-oracle-expands-fusion-data-intelligence-with-new-deep-insight-agents-operational-analytics-and-ai-capabilities-2026-10-27/, published 2026-10-27; retrieved 2026-12-03. GA "within the next 12 months" (company-stated plan).
[^oracle-aas]: Oracle press releases, "Oracle Introduces AI Agent Studio," https://www.oracle.com/ca-en/news/announcement/oracle-introduces-ai-agent-studio-2025-03-20/, published 2025-03-20; "Oracle Expands AI Agent Studio for Fusion Applications with New Marketplace, LLMs and Vast Partner Network," https://www.oracle.com/news/announcement/ai-world-oracle-expands-ai-agent-studio-for-fusion-applications-with-new-marketplace-llms-and-vast-partner-network-2025-10-15/, published 2025-10-15; "Oracle Expands AI Agent Studio for Fusion Applications with Agentic Applications Builder," https://www.oracle.com/sg/news/announcement/oracle-expands-ai-agent-studio-for-fusion-applications-with-agentic-applications-builder-2026-03-24/, published 2026-03-24 (no additional cost, company-stated); retrieved 2026-12-03.
[^oracle-lh26]: Oracle press releases, "Oracle Advances Autonomous AI Lakehouse with Business Semantic Layer and Expanded Support for Iceberg Data," https://www.oracle.com/news/announcement/ai-world-oracle-advances-autonomous-ai-lakehouse-with-business-semantic-layer-and-expanded-support-for-iceberg-data-2026-10-26/, published 2026-10-26, and "Oracle Expands Native AI and Data Services on OCI with Snowflake," https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/, published 2026-10-27; retrieved 2026-12-03 via `meta/refresh-2026-12/r4-product-findings.md`. Planned items, company-stated.
[^ignite26]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/, published 2026-11-17; retrieved 2026-12-03 via `meta/refresh-2026-12/r4-product-findings.md`. Data 360–OneLake federation GA; Data 360 shortcut into OneLake preview; Fabric IQ integrations GA; Azure HorizonDB GA (company-stated).
