# 0.3 What's New: December 2026 Refresh
> **Depth:** L1 · **Reading time:** ~10 min · **Last verified:** 2026-12-03 · **Prerequisites:** [0.1 How to use this atlas](ch00-1-how-to-use.md), [0.2 The one-page market map](ch00-2-market-map.md)

## TL;DR

- **This edition moves the atlas from 2026-11-01 to 2026-12-03.** Market data is now the 2026-12-02 close, `data/ma_deals.csv` holds 174 deals (146 before) and `data/private_funding.csv` holds 117 rounds (110 before). Chapters that changed carry "Last verified: 2026-12-03".[^ma-csv][^funding-csv][^comps-dec]
- **Results were strong and multiples fell.** Snowflake's product revenue grew 45% in Q3 FY2027 and Everpure's revenue grew 51%, yet most data and infrastructure software multiples compressed between the October snapshots and 2026-12-02. Snowflake was at 16.6x EV/NTM revenue, Datadog at 14.1x and Everpure at about 7.0x (estimates, 2026-12-02).[^sf-q3][^ep-q3][^comps-dec]
- **Security platforms became the largest buyers.** CrowdStrike agreed to buy Zscaler at about $43.9B enterprise value (disclosed; pending), now the largest deal in the dataset. Palo Alto Networks agreed to pay $4.5B for Applied Compute.[^crwd-zs][^panw-ac]
- **Operational and analytical databases kept converging.** MongoDB bought the analytics engine Firebolt and ClickHouse bought the Postgres company Xata. Chroma agreed to join Replit, which is shutting Chroma Cloud: the first exit in the 2022–23 vector-database cohort.[^mdb-fb][^ch-xata][^chroma]
- **The last closed Databricks mark is still $190B.** The WSJ (2026-11-20) and Bloomberg (2026-12-02) reported talks at about $225B and $232B. Both are press-reported, and no round has closed.[^db-wsj][^db-bbg]
- **Later note, 2026-12-16 (after this edition closed).** Databricks announced $4B of funding at a **$236B valuation**, led by TPG, and a fiscal Q3 (Aug–Oct 2026) revenue run-rate above **$8B**, growing more than 70%. All of it is company-stated, and the release does not say whether $236B is pre- or post-money. The other chapters now use these figures; this one keeps what was known on 2026-12-03.[^db-dec26]

## Why this matters

This industry reprices monthly. In about five weeks, Snowflake, MongoDB, Salesforce and Everpure reported a quarter. The deal file gained 28 deals, and seven existing rows were corrected for status, value or process. AWS and Microsoft held their main annual conferences, and Snowflake held its own. A reader who quotes the November edition would now be wrong on Snowflake's guidance, on Everpure's multiple and on who owns DuckDB.

This page is the change log, written for someone who already read the atlas. Each item gives the new fact with its label, then a link to the chapter that now covers it. Two lessons recur. Strong operating results did not stop multiples from compressing, so a multiple needs its date as well as its basis. And many "pending" deals in the November edition have since closed. Before quoting a deal, check its status.

For Everpure (formerly Pure Storage; NYSE: P), the refresh brings a record quarter: revenue of $1.46B, up 51%, and a record non-GAAP operating margin of 23.6% (company-stated). It also adds a missed item: the September 2026 Financial Analyst Meeting set a preliminary FY2028 outlook.[^ep-q3][^ep-fam] Even so, the market cap at the 2026-12-02 close was about 15% below the November edition's 2026-10-01 snapshot, and the multiple gap to software peers widened ([Ch 37](../05-business-and-economics/ch37-public-comps-valuation.md), [Ch 45](../06-history-and-future/ch45-storage-moving-up-the-stack.md)).

## Market and results

```mermaid
timeline
    title November 2026 in the data industry
    1 to 7 Nov : Palantir Q3 revenue up 96 percent : Snowflake Expedition launches Business Ontology : CrowdStrike to buy Fiddler and Dreadnode : Datadog guides Q4 slower
    8 to 14 Nov : ClickHouse buys Xata and ships Managed Postgres : Mercor raises at 20 billion dollars : Databricks launches always-on Genie : LangChain raises at 3 billion dollars
    15 to 22 Nov : Microsoft Ignite makes Azure HorizonDB GA : MongoDB buys Firebolt : Everpure Q3 revenue up 51 percent : Palo Alto to buy Applied Compute : WSJ reports Databricks talks near 225 billion : Chroma Cloud stops accepting writes
    23 to 30 Nov : CrowdStrike agrees to buy Zscaler : S3 Tables adds PutRows : AWS reInvent opens
    1 to 3 Dec : MongoDB and Snowflake and Salesforce report Q3 : Athena on DuckDB enters preview : Bloomberg reports Databricks talks near 232 billion
```

*Figure 0.3.1 — Five weeks of change. The deal and product news clustered around three vendor events (Expedition, Ignite, re:Invent) and two earnings weeks. Sources: footnotes in the sections below.*

The table puts the numbers that moved side by side. Each row keeps its label, because a guidance raise, a market multiple and a private mark move for different reasons.

| Metric | November edition (as of 2026-11-01) | December edition (as of 2026-12-03) | Label | Chapter |
|---|---|---|---|---|
| Snowflake product revenue growth, latest quarter | +37% (Q2 FY2027) | +45% (Q3 FY2027) | GAAP | [26](../04-company-deep-dives/ch26-snowflake.md) |
| Snowflake FY2027 product revenue guide | $6.07B (+36%) | $6,232M (+39%) | Company guidance | [26](../04-company-deep-dives/ch26-snowflake.md) |
| Snowflake NRR / customers above $1M | 126% / 828 | 129% / 906 | Company-stated KPIs | [36](../05-business-and-economics/ch36-unit-economics-kpis.md) |
| Snowflake EV/NTM revenue | 16.9x (2026-10-30) | 16.6x (2026-12-02, pre-results close) | Estimate | [37](../05-business-and-economics/ch37-public-comps-valuation.md) |
| MongoDB revenue growth / FY2027 guide | +30% / $2.99–3.03B | +24% / $3,055–3,060M | GAAP / company guidance | [29](../04-company-deep-dives/ch29-operational-database-vendors.md) |
| Datadog / MongoDB / Palantir EV/NTM | 21.5x / 9.0x / 53.1x | 14.1x / 6.4x / 50.7x | Estimate | [37](../05-business-and-economics/ch37-public-comps-valuation.md) |
| Comps regression (EV/NTM on growth) | 4.1 + 0.19 × g, R² 0.38, n = 24 | 4.2 + 0.12 × g, R² 0.30, n = 23 | Estimate | [37](../05-business-and-economics/ch37-public-comps-valuation.md) |
| Everpure revenue growth, latest quarter | +38% (Q2 FY2027) | +51% (Q3 FY2027) | GAAP | [45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) |
| Everpure FY2027 revenue guide | $5.03–5.07B | $5.20–5.21B | Company guidance | [45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) |
| Everpure market cap / EV/NTM | $43.79B / ~8.5x (2026-10-01) | $37.19B / ~7.0x (2026-12-02) | Market data / estimate | [37](../05-business-and-economics/ch37-public-comps-valuation.md) |
| Everpure Subscription ARR / RPO | $2.1B / $4.1B | $2.2B / $4.2B | Company-stated / GAAP | [36](../05-business-and-economics/ch36-unit-economics-kpis.md) |
| Databricks last closed valuation | $190B | $190B; talks reported at ~$225–232B | Company-stated / press-reported | [25](../04-company-deep-dives/ch25-databricks.md) |
| Mercor / LangChain latest priced round | $10B / $1.25B | $20B / $3B | Company-stated | [20](../03-ai-data-stack/ch20-training-data-supply-chain.md), [21](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md) |
| Largest deal in `data/ma_deals.csv` | IBM–Red Hat, $34B (2018) | CrowdStrike–Zscaler, ~$43.9B EV (pending) | Disclosed | [39](../05-business-and-economics/ch39-ma-history.md) |
| Dataset size: deals / funding rounds | 146 / 110 | 174 / 117 | Dataset count | [0.1](ch00-1-how-to-use.md) |

*Figure 0.3.2 — Before and after. Operating numbers mostly improved while market multiples fell; the private marks rose. Sources: the footnotes in this chapter and the November-edition values in `data/*.csv`.[^comps-dec][^sf-q3][^ep-q3][^mdb-q3]*

**Snowflake** grew product revenue 45% to $1,681.7M in Q3 FY2027 (Aug–Oct 2026; GAAP), its fourth straight quarter of acceleration. Net revenue retention rose to 129% from 126%, and customers above $1M of trailing product revenue rose to 906 (company-stated KPIs). The FY2027 product-revenue guide went to $6,232M (+39%), the third raise of the year. The non-GAAP product gross-margin guide was cut to 73.5% because AI workloads cost more to serve. Brad Floering became CFO on 2026-12-01.[^sf-q3][^sf-cfo] See [Ch 26](../04-company-deep-dives/ch26-snowflake.md) and [Ch 27](../04-company-deep-dives/ch27-databricks-vs-snowflake.md).

**MongoDB** went the other way. Revenue rose 24% to $781.7M (GAAP, Q3 FY2027), down from 30% in Q2. Atlas grew 29% and made up about 77% of revenue (estimate). The FY2027 guide rose to $3,055–3,060M (company guidance). Dev Ittycheria is still interim CEO.[^mdb-q3] See [Ch 29](../04-company-deep-dives/ch29-operational-database-vendors.md).

**Salesforce** grew revenue 13% to $11.63B in Q3 FY2027 (GAAP), including $470M from Informatica. It did not update the combined Agentforce and Data 360 ARR it had given in Q2 (about $3.9B, company-stated), so that remains the last disclosed figure. Instead it reported a new segment, "Data 360, Platform & Other", at $3.70B, up 26% in constant currency.[^crm-q3] See [Ch 34](../04-company-deep-dives/ch34-application-giants-data-platforms.md).

Elsewhere, Palantir grew 96% (GAAP, Q3 2026) and raised its FY2026 guide to $8.53B.[^pltr-q3] Datadog grew 35% but guided Q4 to about 25%, and its multiple fell from 21.5x to 14.1x.[^ddog-q3][^comps-dec] NetApp grew 35% on all-flash demand while its non-GAAP gross margin fell to 66.5%.[^ntap-q2] C3.ai withdrew its FY2027 guidance[^c3] ([Ch 31](../04-company-deep-dives/ch31-analytical-engine-challengers-legacy.md), [Ch 37](../05-business-and-economics/ch37-public-comps-valuation.md), [Ch 45](../06-history-and-future/ch45-storage-moving-up-the-stack.md)).

The comps regression flattened. EV/NTM revenue against growth now fits at about 4.2 + 0.12 × growth with an R² of 0.30 across 23 companies. In November it was 4.1 + 0.19 × growth with an R² of 0.38 across 24 (estimate; Palantir excluded both times).[^comps-dec] Growth explains even less of the spread than before ([Ch 37](../05-business-and-economics/ch37-public-comps-valuation.md)).

![Scatter chart of EV/NTM revenue against latest-quarter revenue growth for about 25 public data and infrastructure software companies as of 2026-12-02, with Palantir at about 51x as an outlier, Snowflake at 16.6x and 43 percent growth above the fitted line, and Everpure at 7.0x and 51 percent growth well below it](../assets/charts/comps_ev_ntm_vs_growth.png)

*Figure 0.3.3 — The comps scatter after the refresh. Everpure is the fastest grower in the set apart from Palantir, yet trades below the line. Its residual is about −3.3x (estimate). Source: `data/public_comps.csv`, close 2026-12-02.*

## Private markets

The private marks moved more than the public ones. **Mercor** raised $750M at $20B on 2026-11-10, double its October 2025 price. The valuation is company-stated, and Mercor did not say whether it is pre- or post-money.[^mercor] See [Ch 20](../03-ai-data-stack/ch20-training-data-supply-chain.md) and [Ch 32](../04-company-deep-dives/ch32-ai-native-data-companies.md). **LangChain** raised $300M at $3B, led by CapitalG (company-stated, 2026-11-13).[^langchain] **Modal Labs** raised $750M at $15.75B in October and states a run-rate above $1B (press-reported valuation; company-stated run-rate).[^modal] Both are covered in [Ch 21](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md).

**Databricks** has not closed a new round. The WSJ reported early talks at about $225B on 2026-11-20. Bloomberg then reported talks to raise $2–3B at about $232B, with TPG in discussions to lead (2026-12-02). Both are press-reported.[^db-wsj][^db-bbg] On the August run-rate of more than $7B (company-stated), $232B would be about 33x, against about 27x for the closed $190B round (estimates). No Q3 run-rate had been disclosed by 2026-12-03 ([Ch 25](../04-company-deep-dives/ch25-databricks.md)). *Later note:* the round and the Q3 figure were both announced on 2026-12-16, at $236B and above $8B (about 29.5x, our arithmetic).[^db-dec26]

**Cyera** raised a $400M extension "valued at over $12B" in September, which the November edition missed. That figure is company-stated.[^cyera-gs] **Eon**, a cloud-backup company now selling backup data as an AI source, raised $250M at a $7B valuation in a round led by Georgian, up from $4B a year earlier. Eon's own announcement gives both figures (company-stated).[^eon] See [Ch 33](../04-company-deep-dives/ch33-governance-catalog-security-companies.md).

![Horizontal bar chart of the latest private valuation marks for data and AI-data companies excluding Databricks, led by VAST Data at 30 billion dollars, Scale AI at 29 billion, Mercor at 20 billion, Modal Labs at 15.8 billion and ClickHouse at 15 billion](../assets/charts/private_marks_latest.png)

*Figure 0.3.4 — Latest private marks after the refresh. Mercor, Modal and LangChain are new or higher. The Eon bar is a company-stated December 2026 figure. Several marks from 2021–22 (Fivetran, Collibra, Cockroach Labs, dbt Labs, Starburst) have never been re-priced. Source: `data/private_funding.csv`.*

## M&A and deal status

**Security buyers moved to the top of the size table.** CrowdStrike agreed to buy Zscaler in an all-stock deal worth about $43.9B of enterprise value. Holders receive 1.135 CrowdStrike shares per Zscaler share, about a 34% premium. Closing is expected in the second half of CrowdStrike's FY2028 (Aug 2027–Jan 2028).[^crwd-zs] CrowdStrike also agreed to buy Fiddler AI ($400.0M, disclosed) and closed Dreadnode ($77.2M).[^crwd-fd] Palo Alto Networks agreed to buy Applied Compute, a post-training and inference platform, for $4.5B in stock.[^panw-ac] Agent observability and model adaptation are now being bought as security features ([Ch 33](../04-company-deep-dives/ch33-governance-catalog-security-companies.md), [Ch 21](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md), [Ch 39](../05-business-and-economics/ch39-ma-history.md)).

**Databases bought across the OLTP–OLAP line.** MongoDB acquired Firebolt on 2026-11-16 for about $164M in cash, net of about $85M of cash acquired (disclosed in its 10-Q). That is a fraction of Firebolt's $1.4B 2022 valuation (press-reported).[^mdb-fb] ClickHouse bought Xata and made its own Managed Postgres generally available the same day.[^ch-xata] Chroma agreed to join Replit (terms undisclosed). Chroma Cloud stopped accepting writes on 2026-11-22 and stops serving reads on 2026-12-22, while the open-source database stays Apache 2.0.[^chroma] See [Ch 29](../04-company-deep-dives/ch29-operational-database-vendors.md), [Ch 31](../04-company-deep-dives/ch31-analytical-engine-challengers-legacy.md), [Ch 23](../03-ai-data-stack/ch23-real-time-analytics-htap.md) and [Ch 18](../03-ai-data-stack/ch18-embeddings-and-vector-search.md).

**Pipelines, quality and governance.** Cribl bought Tero ([Ch 13](../02-pipelines-and-governance/ch13-data-quality-observability-lineage.md)), and Collibra bought trail ML for AI governance ([Ch 33](../04-company-deep-dives/ch33-governance-catalog-security-companies.md)).[^cribl][^collibra] Apple took a licence-and-hire deal with Ascend.io (press-reported), which is winding down its pipeline service ([Ch 12](../02-pipelines-and-governance/ch12-transformation-and-orchestration.md)).[^apple-ascend] Elastic agreed to buy HoneyHive ([Ch 21](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md)).[^elastic] NetApp completed PEAK:AIO, adding AI metadata services next to its arrays ([Ch 45](../06-history-and-future/ch45-storage-moving-up-the-stack.md)).[^ntap-peak]

```mermaid
flowchart LR
    subgraph N["Pending or announced in the November edition"]
        A1["AWS and DuckLabs"]
        A2["Prefect and Dagster"]
        A3["Snowflake and Natoma"]
        A4["Progress and Domo assets"]
        A5["ServiceNow and data.world"]
        A6["Proofpoint and Varonis"]
        A7["Nscale and Anyscale"]
    end
    subgraph C["Closed by 2026-12-03"]
        C1["DuckLabs part of AWS"]
        C2["Dagster part of Prefect"]
        C3["Natoma closed, 128.3M dollars"]
        C4["Domo is now Huckleberry.ai"]
        C5["data.world closed in Q3 2025"]
    end
    subgraph P["Still pending"]
        P1["Varonis vote on 2026-12-22"]
        P2["Anyscale closes with Nscale IPO"]
        P3["New deal, CrowdStrike and Zscaler"]
        P4["New deal, Palo Alto and Applied Compute"]
    end
    A1 --> C1
    A2 --> C2
    A3 --> C3
    A4 --> C4
    A5 --> C5
    A6 --> P1
    A7 --> P2
```

*Figure 0.3.5 — Deal status, then and now. Five November "pending" or "closing not found" labels became "closed". Two deals are still pending, and two large new ones joined them. Dynatrace–Arize is not shown because the November edition had missed the deal altogether (see the corrections table). Source: `data/ma_deals.csv` rows as of 2026-12-03.*

The status changes are as follows:

- AWS–DuckLabs closed in September 2026, according to DuckLabs' own site. On 2026-08-31 AWS still described it as a signed agreement. Neither company has published the exact day (checked 2026-12-30).[^ducklabs]
- Prefect–Dagster has completed; the date is not published.[^dagster]
- Snowflake–Natoma closed on 2026-06-03 at $128.3M of preliminary purchase consideration (disclosed, 10-Q).[^natoma]
- Dynatrace–Arize closed on 2026-10-01 at $915M (disclosed).[^dt-arize]
- Progress closed its $400M purchase of Domo's platform on 2026-09-22, and Domo is now Huckleberry.ai (Nasdaq: HUCK).[^prog-domo]
- Varonis holders vote on the Proofpoint deal on 2026-12-22. *Later note (2026-12-30): holders approved the deal on 2026-12-22, and Proofpoint completed it on 2026-12-28.*[^varonis-proxy]
- Nscale's S-1/A discloses the Anyscale price as $1.65B in Nscale equity, with closing tied to Nscale's IPO.[^nscale]

SAP's half-year report put a value on Dremio (cash of about €0.5B, roughly $590M at our conversion, estimate), Reltio (€1,076M) and Prior Labs (about €0.4B).[^sap-h1] See [Ch 39](../05-business-and-economics/ch39-ma-history.md) and [Ch 34](../04-company-deep-dives/ch34-application-giants-data-platforms.md).

![Bubble chart of the largest data-infrastructure deals from 2007 to 2026 on a log scale, with CrowdStrike–Zscaler at about 44 billion dollars now the largest, above IBM–Red Hat and Cisco–Splunk, and Proofpoint–Varonis and Palo Alto–Applied Compute among the 2026 deals](../assets/charts/ma_top_deals_timeline.png)

*Figure 0.3.6 — CrowdStrike–Zscaler now tops the deal chart. It is a security deal with a data-protection component, not a pure data-layer deal, so read it the way the atlas reads Cisco–Splunk: as a deal at the edge of the data category ([Ch 39](../05-business-and-economics/ch39-ma-history.md)). Source: `data/ma_deals.csv` (disclosed or press-reported values).*

## Products and platforms

- **AWS re:Invent** put Amazon Athena on DuckDB in public preview, the first product from the DuckLabs deal. AWS plans to bring DuckDB to EMR and Redshift through 2027 ([Ch 28](../04-company-deep-dives/ch28-hyperscaler-data-platforms.md), [Ch 31](../04-company-deep-dives/ch31-analytical-engine-challengers-legacy.md)).[^aws-reinvent] S3 Tables gained a PutRows API that streams rows straight into Iceberg tables ([Ch 7](../01-data-systems-foundations/ch07-open-table-formats.md), [Ch 24](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)).[^s3-putrows]
- **Microsoft Ignite** made Azure HorizonDB generally available and previewed a serverless Fabric HorizonDB that mirrors into OneLake. Azure Databricks can now store Unity Catalog managed tables natively in OneLake ([Ch 28](../04-company-deep-dives/ch28-hyperscaler-data-platforms.md), [Ch 29](../04-company-deep-dives/ch29-operational-database-vendors.md)).[^ignite]
- **Snowflake** replaced BUILD with "Expedition 2026" and introduced a Business Ontology in private preview, a governed source of business meaning for its agents ([Ch 26](../04-company-deep-dives/ch26-snowflake.md), [Ch 14](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md)).[^sf-expedition] Oracle will offer Snowflake as a first-party OCI service; no launch date or pricing has been given ([Ch 40](../05-business-and-economics/ch40-gtm-partnerships.md)).[^sf-oci]
- **Databricks** launched an "always-on" Genie and made Genie and Genie Ontology generally available ([Ch 25](../04-company-deep-dives/ch25-databricks.md)).[^db-genie] **Google** made semantic-model support in its Knowledge Catalog generally available ([Ch 8](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)).[^gcp]
- **Standards.** The 2026-07-28 MCP specification made the protocol core stateless ([Ch 22](../03-ai-data-stack/ch22-agents-and-data.md)).[^mcp] The Open Semantic Interchange became Apache Ossie, now in the Apache Incubator ([Ch 14](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md)).[^ossie] Kafka reached 4.3.2, still without diskless topics ([Ch 11](../02-pipelines-and-governance/ch11-streaming-and-event-platforms.md)).[^kafka]

The pattern is semantic. Between late October and mid-November, Snowflake, Databricks, Google, Microsoft, Oracle and SAP each shipped, previewed or announced an ontology or semantic catalog for agents.[^ignite][^oracle-aiw][^sap-teched] That supports the atlas's claim that meaning, not storage or compute, is the contested layer ([Ch 44](../06-history-and-future/ch44-future-trends.md)).

## Everpure

Everpure's Q3 FY2027 (quarter ended 2026-11-01) set records for quarterly revenue and non-GAAP operating margin (23.6%, company-stated). Revenue was $1,459.8M, up 51% (GAAP). Product revenue rose 77% to $947.8M, while subscription services revenue grew 19% to $512.0M. Subscription ARR reached $2.2B (+20%, company-stated) and RPO $4.2B (+44%).[^ep-q3] The FY2027 revenue guide rose for the third time, to $5.20–5.21B, and the non-GAAP operating-income guide to $1.08–1.09B (company guidance). A design win at a second top-five hyperscaler was "secured", with shipments expected around mid-2027.[^ep-q3][^ep-call]

The cost of that mix is margin. Non-GAAP gross margin fell to 69.2% from 74.1% a year earlier, and the market cap was $37.19B at the 2026-12-02 close, against $43.79B in the November edition. EV/NTM revenue fell from about 8.5x to about 7.0x (estimate).[^ep-q3][^comps-dec] Read that against the comps chart above. Most of the growth came from product revenue, and the market appears to be paying a hardware multiple for it. It has not yet re-rated the stock for data software.

Two items were missed in November. At the 2026-09-23 Financial Analyst Meeting, Everpure gave a preliminary FY2028 outlook (FY2028 ≈ Feb 2027–Jan 2028) of $7.0–7.3B revenue and $1.7–1.9B non-GAAP operating income. It also named four growth vectors, one of them "Modern Data Software", and targeted about 20% of revenue from the three new vectors by FY2030 (company-stated).[^ep-fam] On 2026-09-30 it added native MCP access to Data Intelligence, so agents can query its data catalogs, and announced PureKVA on FlashBlade for KV-cache staging (vendor claims).[^ep-dm] [Ch 45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) carries the detail. Options remain framed as ones a strategy team might evaluate, based on public information.

## Corrections to the November edition

| November edition said | Corrected to | Basis | Chapter |
|---|---|---|---|
| Progress–Domo asset sale pending, close expected by 2026-11-30 | Closed 2026-09-22; Domo renamed Huckleberry.ai (HUCK) | Company releases[^prog-domo] | [37](../05-business-and-economics/ch37-public-comps-valuation.md), [14](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md) |
| Arize independent (Series C) | Acquired by Dynatrace, $915M, closed 2026-10-01 | Disclosed[^dt-arize] | [21](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md) |
| Supabase at $10.65B (Oct 2026, single source) | Oct 2026 extension of $150M, valuation not disclosed; $10.5B (Jun 2026) stays the last priced mark | Company-stated amount; press-reported mark[^supabase] | [29](../04-company-deep-dives/ch29-operational-database-vendors.md) |
| Cyera $12B press-reported; latest round June 2026 | $12B company-stated; $400M extension in Sep 2026 | Company-stated[^cyera-gs] | [33](../04-company-deep-dives/ch33-governance-catalog-security-companies.md) |
| Snowflake–Natoma ~$110M, close not confirmed | $128.3M preliminary consideration; closed 2026-06-03 | Disclosed (10-Q)[^natoma] | [26](../04-company-deep-dives/ch26-snowflake.md) |
| SAP–Dremio price undisclosed | About €0.5B cash consideration | Disclosed (IFRS)[^sap-h1] | [39](../05-business-and-economics/ch39-ma-history.md) |
| ServiceNow–data.world closing date not found | Closed in Q3 2025 per ServiceNow (day not given) | Company-stated[^ma-csv] | [34](../04-company-deep-dives/ch34-application-giants-data-platforms.md) |
| No FY2028 Everpure outlook | $7.0–7.3B revenue; $1.7–1.9B non-GAAP operating income (preliminary) | Company outlook[^ep-fam] | [45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) |

*Figure 0.3.7 — Corrections. Most were status changes the November sweep missed because they happened before its window or were announced quietly. The rest were weakly sourced figures replaced by filings.*

## What did not change

Several anchors held. Databricks' last closed mark is still $190B and its last stated run-rate is still above $7B (company-stated, August 2026). Neither should be overwritten until a round closes or a new figure is published.[^db-aug] (Both were overtaken on 2026-12-16; see the later note at the top.) MongoDB still has an interim CEO.[^mdb-q3] Proofpoint–Varonis and Nscale–Anyscale are still pending (later note: Varonis closed on 2026-12-28).[^varonis-proxy][^nscale] Gartner's DBMS market sizes are unchanged, and so are the EU Data Act dates. On the EU Digital Omnibus, the Council has adopted its position, but Parliament has not, so GDPR applies as written ([Ch 15](../02-pipelines-and-governance/ch15-governance-security-privacy.md)).[^omnibus]

The thesis did not change either, and the month's evidence supports it. Value is moving toward catalogs, semantic context and agent access. Point tools keep being absorbed: Chroma Cloud is closing, Ascend.io is winding down, and Firebolt sold for a fraction of its last mark. Storage vendors keep buying the metadata layer next to the bytes, as NetApp did with PEAK:AIO. The [market map](ch00-2-market-map.md) has been relabelled for the ownership changes above.

## Key terms

- [Enterprise value](../glossary.md#enterprise-value) — equity value plus debt minus cash; the basis of the CrowdStrike–Zscaler headline.
- [EV to NTM revenue](../glossary.md#ev-to-ntm-revenue) — the comps multiple used throughout the atlas, always dated.
- [Net revenue retention](../glossary.md#net-revenue-retention) — the cohort spend ratio Snowflake reported at 129%.
- [Remaining performance obligations](../glossary.md#remaining-performance-obligations) — contracted revenue not yet recognised.
- [Revenue run-rate](../glossary.md#revenue-run-rate) — annualised recent revenue; Databricks' only disclosed scale metric.
- [Post-money valuation](../glossary.md#post-money-valuation) — the private price that the Databricks talks would reset.
- [All-stock merger](../glossary.md#all-stock-merger) — a deal paid in the buyer's shares, as in CrowdStrike–Zscaler.
- [License-and-hire](../glossary.md#license-and-hire) — licensing a company's technology and hiring its team without buying it (Apple–Ascend.io).
- [Feature absorption](../glossary.md#feature-absorption) — a product category becoming a platform feature (Chroma Cloud).
- [Ontology](../glossary.md#ontology) — a governed model of business objects and meanings, now shipped by most platforms.
- [Model Context Protocol](../glossary.md#model-context-protocol) — the agent-to-data standard whose 2026-07-28 revision removed protocol sessions.
- [Subscription ARR](../glossary.md#subscription-arr) — Everpure's recurring-revenue KPI ($2.2B in Q3 FY2027).

## Sources

[^ma-csv]: AI Data Atlas dataset `data/ma_deals.csv` (174 deals, the final row count: 171 dated 2010 to 2026-11-23 plus three 2007 BI deals; a duplicate Rocket Software–Vertica row found during the 2026-12-03 merge has been removed; each row carries its own source URL, value basis and status), merged 2026-12-03 from the refresh staging files; retrieved 2026-12-03. The ServiceNow–data.world row cites ServiceNow's press room, https://www.servicenow.com/de/company/media/press-room/workflow-data-fabric-ai-agents.html (closed Q3 2025; day not stated). Later note (2026-12-30): four more closed deals were added (ClickHouse–LibreChat, CoreWeave–Bufstream, ClickHouse–RunReveal and EDB–Altinity), so the file now holds 178 deals.
[^funding-csv]: AI Data Atlas dataset `data/private_funding.csv` (117 rounds; valuation basis per row), merged 2026-12-03; retrieved 2026-12-03.
[^comps-dec]: AI Data Atlas dataset `data/public_comps.csv`, rows as of 2026-12-02 (stockanalysis.com statistics pages, e.g., https://stockanalysis.com/stocks/snow/statistics/ and https://stockanalysis.com/stocks/p/statistics/), with November-edition values from the same file as of 2026-10-01 to 2026-10-30 (retrieved 2026-11-01); retrieved 2026-12-03. EV/NTM multiples and the regression (Palantir, Confluent and Domo excluded) are estimates; NTM is mostly a fiscal-year-guidance proxy. Snowflake, Salesforce and C3.ai prices predate their 2026-12-02 after-hours releases.
[^sf-q3]: Snowflake Inc., Form 8-K Exhibit 99.1, "Snowflake Reports Financial Results for the Third Quarter of Fiscal 2027," https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000046/fy2027q3earnings.htm, published 2026-12-02 (reprint: https://finance.yahoo.com/markets/stocks/articles/snowflake-reports-financial-results-third-210500698.html); retrieved 2026-12-03. GAAP revenue; NRR and customer counts company-stated; guidance company-stated. FY2027 = Feb 2026–Jan 2027.
[^sf-cfo]: Snowflake Inc., Form 8-K (CFO transition), https://www.sec.gov/Archives/edgar/data/0001640147/000162828026076732/snow-20261127.htm, filed 2026-11-27; retrieved 2026-12-03.
[^mdb-q3]: MongoDB, Inc., "MongoDB, Inc. Announces Third Quarter Fiscal 2027 Financial Results," https://investors.mongodb.com/news-releases/news-release-details/mongodb-inc-announces-third-quarter-fiscal-2027-financial, published 2026-12-01; retrieved 2026-12-03. GAAP; Atlas share is our arithmetic ($605.4M ÷ $781.7M, estimate). FY2027 = Feb 2026–Jan 2027.
[^crm-q3]: Salesforce, "Salesforce Delivers Record Third Quarter Fiscal 2027 Results," https://investor.salesforce.com/news/news-details/2026/Salesforce-Delivers-Record-Third-Quarter-Fiscal-2027-Results/default.aspx, published 2026-12-02; retrieved 2026-12-03. GAAP; segment growth in constant currency; the ~$3.9B Q2 ARR is from the Q2 FY2027 release (2026-08-26).
[^pltr-q3]: Palantir Technologies Inc., Form 8-K Exhibit 99.1 (Q3 2026), https://www.sec.gov/Archives/edgar/data/0001321655/000132165526000045/a2026q3ex991pressrelease.htm, published 2026-11-02; retrieved 2026-12-03. GAAP revenue $2,313.4M; FY2026 guide $8.530–8.534B (company guidance).
[^ddog-q3]: Datadog, Inc., Form 8-K Exhibit 99.1 (Q3 2026), https://www.sec.gov/Archives/edgar/data/0001561550/000162828026069792/ex-991x20260930x8k.htm, published 2026-11-04; retrieved 2026-12-03. GAAP revenue $1,197.1M; Q4 guide $1.19–1.20B.
[^ntap-q2]: NetApp, Inc., Form 8-K Exhibit 99.1 (Q2 FY2027, quarter ended 2026-10-30), https://www.sec.gov/Archives/edgar/data/0001002047/000119312526483686/ntap-ex99_1.htm, published 2026-12-01; retrieved 2026-12-03. GAAP revenue $2,300M; non-GAAP gross margin 66.5%.
[^ep-q3]: Everpure, Inc., Form 8-K Exhibit 99.1, "Everpure Announces Third Quarter Fiscal 2027 Financial Results," https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm, published 2026-11-18; retrieved 2026-12-03. GAAP and non-GAAP as labelled; Subscription ARR company-stated; FY2027 ≈ Feb 2026–Jan 2027.
[^ep-call]: The Motley Fool, "Everpure (P) Q3 2027 Earnings Call Transcript," https://www.fool.com/earnings/call-transcripts/2026/11/19/everpure-p-q3-2027-earnings-call-transcript/, published 2026-11-19; retrieved 2026-12-03. Press-reported transcript (shipment timing).
[^ep-fam]: Everpure press release, "Everpure's Expanding Business Model Fuels New Long-Term Outlook," https://www.everpuredata.com/company/newsroom/press-releases/expanding-business-model-fuels-new-long-term-outlook.html, published 2026-09-23; retrieved 2026-12-03. Preliminary outlook, not formal guidance.
[^ep-dm]: Everpure press release, "Everpure Announces New Data Management Capabilities for Production AI at Scale," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-new-data-management-capabilities-for-production-ai.html, published 2026-09-30; retrieved 2026-12-03. Vendor claims.
[^db-wsj]: The Next Web, "Databricks in early talks to raise at a $225bn valuation, WSJ reports," https://thenextweb.com/news/databricks-valuation-225bn-funding-talks-ghodsi-ipo, published 2026-11-21 (reporting the WSJ of 2026-11-20); retrieved 2026-12-03. Press-reported talks.
[^db-bbg]: Bloomberg, "Databricks in Talks for $232 Billion Value With New Funding," https://www.bloomberg.com/news/articles/2026-12-02/databricks-in-talks-for-232-billion-value-with-new-funding, published 2026-12-02 (paywalled; details via Sulat, https://news.sulat.com/2026/12/03/databricks-funding-round/, published 2026-12-03); retrieved 2026-12-03. Press-reported talks; pre- or post-money not confirmed.
[^db-dec26]: Databricks, "Databricks Surpasses $8 Billion Revenue Run-Rate, Growing >70% Year-Over-Year," https://www.databricks.com/company/newsroom/press-releases/databricks-surpasses-8-billion-revenue-run-rate-growing-70-year, published 2026-12-16; retrieved 2026-12-30. Company-stated and unaudited; $4B at a $236B valuation, led by TPG. The release does not say whether $236B is pre- or post-money. Multiples on it are our arithmetic.
[^db-aug]: Databricks, "Databricks Grows >80% YoY, Surpasses $7B Revenue Run-Rate…," https://www.databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales, published 2026-08-13; retrieved 2026-12-03. Company-stated run-rate and valuation.
[^mercor]: Reuters via Investing.com, "AI training startup Mercor valued at $20 billion in latest funding round," https://www.investing.com/news/stock-market-news/ai-training-startup-mercor-valued-at-20-billion-in-latest-funding-round-5016179, published 2026-11-10; retrieved 2026-12-03. Company-stated valuation.
[^langchain]: LangChain blog, "Series C," https://www.langchain.com/blog/series-c, published 2026-11-13; retrieved 2026-12-03. Company-stated.
[^modal]: The Next Web, "Modal raises $750M at $15.75bn valuation as run rate tops $1bn," https://thenextweb.com/news/modal-750m-series-d-15-75bn-valuation, published 2026-10-14; retrieved 2026-12-03. Valuation press-reported; run-rate company-stated.
[^cyera-gs]: Goldman Sachs Asset Management, press release on its $400M investment in Cyera, https://am.gs.com/en-au/advisors/news/press-release/2026/cyera-goldman-sachs-400m-investment-agentic-enterprise, published 2026-09-22; retrieved 2026-12-03. Company-stated ("over $12 billion").
[^eon]: Eon (Ofir Ehrlich), "Eon Raises $250M to Expand the Autonomous Data Foundation for the AI Era," https://www.eon.io/blog/eon-raises-250m-to-expand-the-autonomous-data-foundation-for-the-ai-era, page updated 2026-12-11; retrieved 2026-12-30. Company-stated. The post does not say whether $7B is post-money; press reports dated 2026-12-02 call the round a Series E and the valuation post-money.
[^supabase]: SiliconANGLE, "Database startup Supabase raises $150M, acquires Turso," https://siliconangle.com/2026/10/02/database-startup-supabase-raises-150m-acquires-turso/, published 2026-10-02; Verdict, https://www.verdict.co.uk/supabase-150m-funding-turso-acquisition/, published 2026-10-05; retrieved 2026-12-03.
[^crwd-zs]: CrowdStrike Holdings and Zscaler, joint release, Form 8-K Exhibit 99.1, https://www.sec.gov/Archives/edgar/data/0001535527/000110465926130785/tm2630454d1_ex99-1.htm, published 2026-11-23; Zscaler Form 8-K exhibit, https://www.sec.gov/Archives/edgar/data/0001713683/000119312526471211/d115803dex991.htm, published 2026-11-23; retrieved 2026-12-03. Disclosed; CrowdStrike FY2028 = Feb 2027–Jan 2028.
[^panw-ac]: Palo Alto Networks, Form 8-K Exhibit 99.2, https://www.sec.gov/Archives/edgar/data/0001327567/000132756726000030/ex992pressrelease_november.htm, published 2026-11-18; retrieved 2026-12-03. Disclosed, all-stock, subject to adjustments.
[^crwd-fd]: CrowdStrike, "CrowdStrike to Acquire Fiddler to Deliver Agent Observability," https://www.crowdstrike.com/en-us/press-releases/crowdstrike-to-acquire-fiddler-to-deliver-agent-observability/, published 2026-11-03; CrowdStrike Form 10-Q for the quarter ended 2026-10-31, https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000038/crwd-20261031.htm; retrieved 2026-12-03. Disclosed.
[^mdb-fb]: MongoDB blog, "MongoDB acquires Firebolt," https://mongodb.com/company/blog/news/mongodb-acquires-firebolt, published 2026-11-17; MongoDB Form 10-Q for the quarter ended 2026-10-31, https://www.sec.gov/Archives/edgar/data/0001441816/000162828026076464/mdb-20261031.htm (filed 2026-12-01; subsequent-events note: closed 2026-11-16, ~$164M cash net of ~$85M cash acquired, disclosed); Calcalist, https://www.calcalistech.com/ctechnews/article/anq8b3yg3, published 2026-11-17; retrieved 2026-12-03. The $1.4B 2022 valuation is press-reported.
[^ch-xata]: ITPro, "ClickHouse expands enterprise platform with Xata acquisition," https://www.itpro.com/business/acquisition/clickhouse-expands-enterprise-platform-with-xata-acquisition, published ~2026-11-09; Runtime Wire, https://runtimewire.com/article/clickhouse-acquires-xata-and-ships-managed-postgres-as-it-builds-beyond, published ~2026-11-09; retrieved 2026-12-03. Terms undisclosed.
[^chroma]: Dealroom, "Replit buys Chroma to give its agents memory, shuts cloud in 60 days," https://dealroom.co/news/167742-replit-buys-chroma-to-give-its-agents-memory-shuts-cloud-in-60-days/, published 2026-10-28; retrieved 2026-12-03. Terms undisclosed; announcement ~2026-10-23.
[^cribl]: Channel Insider, "Cribl acquires Tero," https://www.channelinsider.com/channel-business/mergers-and-acquisitions/cribl-tero-acquisition-observability/, published ~2026-11-10; retrieved 2026-12-03. Terms undisclosed.
[^collibra]: Collibra press release, "Collibra Acquires trail ML to Automate AI Governance from Policy to Production," https://www.collibra.com/company/newsroom/press-releases/collibra-acquires-trail-ml-to-automate-ai-governance-from-policy-to-production, published 2026-10-05; retrieved 2026-12-03.
[^apple-ascend]: MacRumors, "Apple Acquires Ascend.io," https://macrumors.com/2026/10/30/apple-acquires-ascend-io/, published 2026-10-30; retrieved 2026-12-03. Press-reported from a European Commission notice; no price.
[^elastic]: Elastic N.V. release (Business Wire via Finviz), "Elastic Reports Second Quarter Fiscal 2027 Financial Results," https://finviz.com/news/425525/elastic-reports-second-quarter-fiscal-2027-financial-results, published 2026-11-19; retrieved 2026-12-03. HoneyHive terms undisclosed.
[^ntap-peak]: HPCwire/BigDATAwire, "NetApp Completes Acquisition of PEAK:AIO," https://www.hpcwire.com/bigdatawire/this-just-in/netapp-completes-acquisition-of-peakaio/, published 2026-11-02; retrieved 2026-12-03. Terms undisclosed.
[^ducklabs]: AWS News Blog, "AWS Weekly Roundup: Welcome DuckLabs to the team…," https://aws.amazon.com/blogs/aws/aws-weekly-roundup-welcome-ducklabs-to-the-team-agentic-resource-discovery-ard-and-more-august-31-2026/, published 2026-08-31; and DuckLabs home page, https://ducklabs.com, n.d.; retrieved 2026-12-30.
[^dagster]: Dagster Labs homepage banner, "Dagster is now part of Prefect," https://dagster.io/, retrieved 2026-12-03.
[^natoma]: Snowflake Inc., Form 10-Q for the quarter ended 2026-07-31, https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000037/snow-20260731.htm, filed 2026-09; Snowflake IR release, https://investors.snowflake.com/news/news-details/2026/Snowflake-Announces-Intent-to-Acquire-Natoma-Providing-Secure-Connectivity-For-The-Agentic-Enterprise/default.aspx, published 2026-05-27; retrieved 2026-12-03. Disclosed preliminary purchase consideration.
[^dt-arize]: Dynatrace press release, "Dynatrace completes acquisition of Arize," https://dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize, published 2026-10-01; retrieved 2026-12-03. Disclosed, subject to adjustments.
[^prog-domo]: GlobeNewswire via FinancialContent, "Progress Software Completes Acquisition of Domo's AI and Data Platform Business," https://www.financialcontent.com/article/gnwcq-2026-9-22-progress-software-completes-acquisition-of-domos-ai-and-data-platform-business, published 2026-09-22; Nasdaq Trader notice, https://www.nasdaqtrader.com/TraderNews.aspx?id=ECA2026-672, published 2026-09-23; retrieved 2026-12-03.
[^varonis-proxy]: Varonis Systems, Inc., definitive proxy statement (DEFM14A), https://www.sec.gov/Archives/edgar/data/1361113/000121390026120640/ea0310652-03.htm, published 2026-11-16; retrieved 2026-12-03. Closed 2026-12-28: Proofpoint press release, https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-completes-acquisition-varonis, published 2026-12-28; stockholder approval on 2026-12-22: Varonis Form 8-K, https://www.sec.gov/Archives/edgar/data/1361113/000121390026131948/ea0316198-8k_varonis.htm; retrieved 2026-12-30.
[^nscale]: Nscale, Form S-1/A, https://www.sec.gov/Archives/edgar/data/0002110365/000119312526458722/ck0002110365-20261112.htm, filed 2026-11-12; retrieved 2026-12-03. Disclosed consideration in Nscale equity.
[^sap-h1]: SAP SE, Half-Year Report 2026 (Form 6-K Exhibit 99.2), https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm, published 2026-07-23; retrieved 2026-12-03. IFRS; the USD figure for Dremio uses the ECB rate of 1.1770 (2026-05-07) and is an estimate.
[^aws-reinvent]: Amazon, "2026 AWS re:Invent News Briefing," https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates, published 2026-11-30 (live-updated); GeekWire, "Amazon's DuckDB bet takes shape as AWS rebuilds Athena…," https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/, published 2026-12-01; retrieved 2026-12-03. Company-stated status (public preview).
[^s3-putrows]: AWS What's New, "Amazon S3 Tables now support writing rows directly into Apache Iceberg tables at up to 80% lower cost," https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/, published 2026-11-29; retrieved 2026-12-03. Cost figure is a vendor claim.
[^ignite]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/, published 2026-11-17; retrieved 2026-12-03.
[^sf-expedition]: Snowflake press release, "Snowflake Helps Enterprises Deploy AI Agents with Trusted Business Context and Built-In Controls," https://www.snowflake.com/en/news/press-releases/expedition-2026-business-ontology-ai-gateway/, published 2026-11-03; retrieved 2026-12-03 (via search summary; direct fetch blocked).
[^sf-oci]: Oracle press release, "Oracle Expands Native AI and Data Services on OCI with Snowflake," https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/, published 2026-10-27; retrieved 2026-12-03.
[^db-genie]: Databricks press release, "Databricks Launches New Always-on Genie: Autonomous AI for Complex Enterprise Work," https://www.databricks.com/company/newsroom/press-releases/databricks-launches-new-always-genie-autonomous-ai-complex, published 2026-11-11; retrieved 2026-12-03.
[^gcp]: Google Cloud blog, "What's new across Google's Agentic Data Cloud," https://cloud.google.com/blog/products/databases/whats-new-across-googles-agentic-data-cloud, published 2026-11-04; retrieved 2026-12-03.
[^mcp]: Model Context Protocol, "Key Changes" (2026-07-28 specification changelog), https://modelcontextprotocol.io/specification/2026-07-28/changelog, published 2026-07-28; retrieved 2026-12-03.
[^ossie]: Apache Ossie (incubating), "Updates," https://ossie.apache.org/updates/, entry dated 2026-07-10; retrieved 2026-12-03.
[^kafka]: Apache Kafka, "Apache Kafka 4.3.2 Release Announcement," https://kafka.apache.org/blog/2026/10/23/apache-kafka-4.3.2-release-announcement/, published 2026-10-23; retrieved 2026-12-03.
[^omnibus]: Council of the EU, "Digital rulebook: Council agrees position to simplify data protection, privacy and cyber reporting rules," https://www.consilium.europa.eu/en/press/press-releases/2026/10/21/digital-rulebook-council-agrees-position-to-simplify-data-protection-privacy-and-cyber-reporting-rules/, published 2026-10-21; retrieved 2026-12-03.
[^c3]: C3.ai, Inc., Form 8-K Exhibit 99.1 (Q2 FY2027 results), https://www.sec.gov/Archives/edgar/data/0001577526/000157752626000186/ex991-fy27xq2earnings.htm, published 2026-12-02; retrieved 2026-12-03. FY2027 guidance withdrawn; C3.ai FY ends Apr 30.
[^oracle-aiw]: Oracle press release, "Oracle Advances Autonomous AI Lakehouse with Business Semantic Layer and Expanded Support for Iceberg Data," https://www.oracle.com/news/announcement/ai-world-oracle-advances-autonomous-ai-lakehouse-with-business-semantic-layer-and-expanded-support-for-iceberg-data-2026-10-26/, published 2026-10-26; retrieved 2026-12-03. Semantic layer announced for delivery "within 12 months".
[^sap-teched]: SAP News, "Advancing SAP Lakehouse and New Data Fabric Innovations in SAP Business Data Cloud…," https://news.sap.com/2026/10/sap-lakehouse-new-data-fabric-innovations-sap-bdc-autonomous-enterprise/, published 2026-10-29; retrieved 2026-12-03. BDC Ontology Manager introduced; native Iceberg and a Polaris-based catalog.
