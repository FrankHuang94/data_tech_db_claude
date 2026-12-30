# 31. Analytical Engine Challengers and Legacy Platforms
> **Status:** mixed public/private · **HQ:** various (see snapshot table) · **Founded:** various (see snapshot table) · **Latest valuation/market cap:** ClickHouse $15B post-money (press-reported, Jan 2026); Palantir $443B and Teradata $3.24B market cap (2026-12-02) · **Last verified:** 2026-12-03

## TL;DR

- **Two groups, one fight.** Open-source and cloud challengers (ClickHouse, DuckDB and MotherDuck, Trino and Starburst, Dremio, Firebolt, Druid and Pinot vendors) attack specific workloads on price-performance. Incumbents (Teradata, Cloudera, SAP, IBM, and Vertica, now owned by Rocket Software) defend large installed bases with long contracts. Both are squeezed by Databricks, Snowflake and the hyperscalers ([Ch 25](ch25-databricks.md), [Ch 26](ch26-snowflake.md), [Ch 28](ch28-hyperscaler-data-platforms.md)).
- **ClickHouse is the breakout challenger.** It raised $400M at a **$15B** valuation in January 2026 (press-reported), 2.4x its May 2025 mark, and says it passed **$250M ARR with more than 4,000 customers** in May 2026 (company-stated). Observability and AI-agent telemetry are the growth engines. In November 2026 it also bought **Xata**, made its own Managed Postgres GA and signed a five-year framework with AWS under which it says it will invest more than $1.5B on AWS (company-stated).[^ch-seriesd][^ch-arr][^ch-xata][^ch-aws]
- **The independents are being absorbed, mostly below their 2022 marks.** SAP bought **Dremio** (closed 2026-07-06) for about **€0.5B in cash**, per SAP's half-year report, roughly 0.3x Dremio's $2B 2022 valuation (our arithmetic). **MongoDB bought Firebolt** (closed 2026-11-16) for about $164M in cash net of about $85M of cash acquired, against a ~$1.4B 2022 mark. AWS completed its purchase of **DuckLabs** in September 2026 and on 2026-12-01 previewed **Amazon Athena powered by DuckDB**; DuckDB itself stays MIT-licensed under the DuckDB Foundation. OpenText sold **Vertica** to Rocket Software for $150M.[^sap-h1][^mdb-10q][^aws-duck][^athena-duck][^vertica-sale] Starburst is now the largest independent Trino vendor, and its last priced round dates from 2022.
- **Legacy is cheap for a reason.** Teradata trades at about **1.7x EV/TTM revenue** after Q3 2026 revenue fell 4%, while **Palantir** trades at about **59x EV/TTM revenue** after Q3 2026 growth of 96%, or ~51x EV/NTM on the FY2026 guidance basis per `data/public_comps.csv` (stockanalysis, close 2026-12-02). Palantir's Foundry [ontology](../glossary.md#ontology) is effectively a semantic layer with operational write-back, sold to executives as an AI operating system.[^comps-tdc][^comps-pltr]
- **Everpure angle.** On-prem lakehouse engines (Starburst, Dremio, Cloudera, self-managed ClickHouse) are the natural software partners for on-prem S3 object storage. Everpure has public FlashBlade reference work with Dremio and Starburst. Dremio's move into SAP changes who sits across the table in that partnership, and Dell already embeds Starburst in its own AI Data Platform.[^dremio-pure][^starburst-ep][^dell-starburst]

## Snapshot table

| Company | Status / owner | HQ / founded | Leader (public record) | Scale marker | Latest valuation or market cap | Key backers / owner |
|---|---|---|---|---|---|---|
| ClickHouse | Private; bought Xata (2026-11-09) | Spun out of Yandex; incorporated Sept 2021[^ch-inc] | Aaron Katz (CEO)† | >$250M ARR, >4,000 customers (May 2026, company-stated)[^ch-arr] | $15B post-money (Jan 2026, press-reported; no later priced round found)[^ch-seriesd] | Dragoneer (D), Khosla (C), Index, Benchmark[^ch-seriesc][^ch-inc] |
| DuckDB / DuckLabs | MIT project; DuckLabs part of AWS (since Sept 2026) | Amsterdam; CWI research 2018, Labs spun out 2021[^duck-history] | Hannes Mühleisen, Mark Raasveldt (founders) | >30 staff (2026); duckdb.org >8M monthly unique visitors (company-stated)[^duck-history][^duck-40k] | Terms undisclosed[^aws-duck] | AWS (acquirer); IP held by DuckDB Foundation |
| MotherDuck | Private | Seattle; 2022† | Jordan Tigani (CEO)† | Not disclosed | ~$400M post-money (Sept 2023, press-reported)[^motherduck] | Felicis, a16z |
| Starburst | Private | Boston; 2017† | Justin Borgman (CEO)† | Not disclosed | $250M Series D at ~$3.35B (Feb 2022, press-reported)[^starburst-d] | Alkeon (lead, D) |
| Dremio | Acquired by SAP (closed 2026-07-06) | Santa Clara; 2015† | Integrated into SAP Business Data Cloud | Not disclosed | ≈€0.5B cash consideration (SAP half-year report; ≈$590M, estimate); last private mark $2B (Series E, Jan 2022, company-stated)[^sap-h1][^dremio-e] | SAP (owner) |
| Firebolt | Acquired by MongoDB (closed 2026-11-16) | Tel Aviv / US; 2019† | Benjamin Wagner (CEO at the sale; co-founder Eldad Farkash gave up the role in 2025)† | Not disclosed | ~$164M cash net of ~$85M cash acquired (MongoDB 10-Q); last private mark ~$1.4B (Series C, Jan 2022, press-reported)[^mdb-10q][^firebolt] | MongoDB (owner) |
| Teradata (TDC) | Public, NYSE | San Diego; 1979† | Steve McMillan (CEO)† | ~$1.67B TTM revenue (GAAP); total ARR $1.512B, cloud ARR $700M (Q3 2026, company-stated)[^tdc-q3] | $3.24B market cap, $2.90B EV (2026-12-02)[^comps-tdc] | Public float |
| Cloudera | Private (KKR, CD&R since 2021) | Santa Clara; 2008† | Charles Sansbury (CEO)† | No audited figures since going private | $5.3B take-private equity value (2021)[^ma-cloudera] | KKR, Clayton Dubilier & Rice |
| Palantir (PLTR) | Public, Nasdaq | Aventura, Florida (Denver until early 2026); 2003† | Alex Karp (CEO)† | Q3 2026 revenue $2.31B, +96% (GAAP); ~$7.29B TTM[^pltr-q3][^comps-pltr] | $443B market cap, $433B EV (2026-12-02)[^comps-pltr] | Public float |
| SAP (SAP) | Public, NYSE / Xetra | Walldorf; 1972† | Christian Klein (CEO)† | Q3 2026 revenue €10.27B, cloud +26% (IFRS)[^comps-sap] | $237B market cap (2026-12-02)[^comps-sap] | Public float |
| IBM (IBM) | Public, NYSE | Armonk; 1911† | Arvind Krishna (CEO)† | Q3 2026 revenue $17.1B; Data +19% incl. Confluent (GAAP)[^comps-ibm] | $239B market cap (2026-12-02)[^comps-ibm] | Public float |
| Vertica | Rocket Software (Bain Capital portfolio company) since 2026-05-11 | Massachusetts; 2005 (as Vertica Systems) | n/a (inside Rocket) | ~$80M revenue in OpenText's FY2025 (to Jun 2025, company-stated)[^vertica-sale] | $150M cash sale price (announced 2026-02-02)[^vertica-sale] | Rocket Software |

*Figure 31.1 — Snapshot. Cells marked † (HQ, founding year, CEO) are background facts; the CEOs and Palantir's new head office were re-checked on 2026-12-30.[^ceo-check] Everything else is footnoted. The challengers disclose almost nothing audited; only ClickHouse publishes a recent ARR floor. Three of the rows (Dremio, Firebolt, Vertica) now have disclosed exit prices, and all three are far below the earlier private or public marks. The public incumbents span two orders of magnitude in value, which tells you more about growth expectations than about installed base.*

## Origin story and strategic arc

The companies in this chapter come from three waves. Each wave began with an engine that a large internet company or research lab built for its own needs. Each ended with incumbents buying the survivors.

**Wave 1: MPP appliances (1980s–2011).** Teradata sold shared-nothing [massively parallel processing](../glossary.md#massively-parallel-processing) warehouses as hardware-plus-software appliances to banks, retailers and telecoms. The column-store and appliance startups of the 2000s mostly sold out within about a year of each other: SAP bought Sybase ($5.8B, 2010), IBM bought Netezza ($1.7B, 2010), HP bought Vertica (2011) and Teradata bought the rest of Aster Data ($263M, 2011).[^ma-sybase][^ma-netezza][^ma-vertica][^ma-aster] [Ch 5](../01-data-systems-foundations/ch05-analytical-engines.md) explains the columnar and vectorized execution that these engines pioneered. This chapter does not repeat it.

**Wave 2: Hadoop and SQL-on-Hadoop (2008–2021).** Cloudera (founded 2008) and Hortonworks commercialized Apache Hadoop. Facebook engineers created **Presto** in 2012 to run interactive SQL over the company's Hadoop warehouse, and released it under the Apache License in 2013.[^trino-rename][^presto-psf] Teradata responded by buying SQL-on-Hadoop teams (Hadapt, 2014) and a Hadoop consultancy (Think Big, 2014).[^ma-hadapt][^ma-thinkbig] The Hadoop distributors never built a cloud service in time. Cloudera and Hortonworks merged in an all-stock deal valued at a combined $5.2B (closed January 2019), MapR's assets went to HPE in 2019, and KKR and CD&R took Cloudera private for about $5.3B in 2021.[^ma-hortonworks][^ma-mapr][^ma-cloudera]

**Wave 3: Open engines for the cloud and the laptop (2016–2026).** Yandex open-sourced ClickHouse, the engine behind its Metrica web-analytics product, in June 2016.[^ch-history] Presto's creators left Facebook, set up the Presto Software Foundation in January 2019, and renamed their fork **Trino** in December 2020 after Facebook trademarked the Presto name under the Linux Foundation.[^trino-rename] DuckDB began at CWI Amsterdam in 2018 and was demonstrated at SIGMOD 2019.[^duck-history] ClickHouse, Inc. was incorporated with a $50M Series A in September 2021, and DuckDB Labs spun out of CWI in July 2021.[^ch-inc][^duck-history] The 2026 consolidation round then began: SAP–Dremio, AWS–DuckLabs, OpenText's sale of Vertica to Rocket Software and, in November, MongoDB–Firebolt.[^sap-dremio][^aws-duck][^vertica-sale][^mdb-firebolt]

Palantir sits outside these waves. It was founded in 2003 for intelligence analysis, built Foundry for commercial customers, listed directly on the NYSE in September 2020 (it moved its listing to Nasdaq in November 2024) and launched its Artificial Intelligence Platform (AIP) in 2023. These dates are settled background knowledge. Its "data platform" is an application-layer construct, the ontology, rather than a query engine.

```mermaid
timeline
    title Analytical engines, challengers and legacy, 2008 to 2026
    2008 : Cloudera founded : Hadoop goes commercial
    2010 : SAP buys Sybase : IBM buys Netezza
    2011 : HP buys Vertica : Teradata buys Aster Data
    2012 : Presto created at Facebook : Druid open-sourced
    2013 : Presto released under Apache License
    2014 : Teradata buys Hadapt and Think Big
    2016 : ClickHouse open-sourced by Yandex : Apache Arrow launched
    2017 : Starburst founded : Vertica moves to Micro Focus
    2019 : Presto Software Foundation : DuckDB 0.1 at SIGMOD : Cloudera and Hortonworks merger closes
    2020 : PrestoSQL renamed Trino : Palantir direct listing
    2021 : ClickHouse Inc incorporated : DuckDB Labs spun out : Cloudera taken private
    2022 : MotherDuck partners with DuckDB Labs
    2023 : Palantir launches AIP
    2024 : DuckDB 1.0 : ClickHouse buys PeerDB
    2025 : SAP Business Data Cloud with Databricks : ClickHouse valued at 6.35 billion dollars : SAP adds BigQuery and Snowflake to BDC
    2026 : ClickHouse valued at 15 billion dollars : Rocket buys Vertica : SAP buys Dremio : AWS buys DuckLabs : DuckDB 2.0 : MongoDB buys Firebolt : Athena on DuckDB preview
```

*Figure 31.2 — Three waves: appliances bought by systems vendors (2010–11), Hadoop distributions consolidated and taken private (2019–21), and open engines raising venture money, then being absorbed (2026), along with a last legacy engine (Vertica) changing hands. Dates are from the cited sources; Druid 2012, Starburst 2017 and Palantir AIP 2023 rest on settled background knowledge, and SAP Business Data Cloud (February 2025) is confirmed by SAP's later partner announcements.[^sap-snow]*

## Product and technology

### ClickHouse

ClickHouse is a vectorized column store whose core table engine, [MergeTree](../glossary.md#mergetree), writes each insert as a sorted, immutable "part" and merges parts in the background. A sparse primary index points to blocks of 8,192 rows, so a query on a time range reads only the blocks it needs. That design came from Yandex Metrica, which needed sub-second custom reports over raw events rather than pre-aggregated cubes. Yandex documents a 374-server cluster holding over 20 trillion rows for that product.[^ch-history][^ch-paper] The VLDB 2024 paper by the core team is the best single description.[^ch-paper]

ClickHouse Cloud runs a variant called SharedMergeTree, which keeps all table data in shared object storage and makes compute replicas stateless.[^ch-smt] Self-managed ClickHouse still runs well on local NVMe, which is why it shows up in on-prem observability stacks. The product strategy since 2024 has been to add the pieces around the engine: Postgres change-data capture (PeerDB), an observability UI (HyperDX, now ClickStack) and LLM tracing (Langfuse).[^ch-peerdb][^ch-hyperdx][^ch-langfuse] The thesis is simple. Logs, traces and agent telemetry are wide, append-heavy event tables, and ClickHouse is the cheapest fast engine for wide, append-heavy event tables.

In November 2026 the strategy widened from analytics to the operational database. On 2026-11-09 ClickHouse made **ClickHouse Managed Postgres** generally available on AWS (Google Cloud in private preview) and bought **Xata**, a Berlin company whose agent-oriented Postgres service offers instant branching and scale-to-zero; terms were not disclosed. Xata's features are to be folded into Managed Postgres "in the coming months". The same day it launched ClickHouse Observability in public beta and ClickHouse Security in private preview.[^ch-xata] Two weeks later ClickHouse expanded its AWS relationship into a five-year framework: ClickHouse says it will invest more than $1.5B in software, services and solutions on AWS, AWS go-to-market funding rises to up to four times the December 2024 level, and its AWS customer count has quadrupled since then (all company-stated; a framework, not disclosed committed spend).[^ch-aws] The pattern is the one Databricks and Snowflake followed: own Postgres for the application, and keep its data one hop from the analytical engine.

### DuckDB and MotherDuck

DuckDB is an [in-process database](../glossary.md#in-process-database): a library that runs inside a Python notebook, an application or a browser, with no server. It brings a vectorized engine to the place where an analyst already works. It reads Parquet, CSV, Iceberg and Delta files directly, including files on S3.[^duck-history] The commercial argument is that most analytical queries are small. MotherDuck's analysis of Amazon's public Redshift fleet dataset found only about 0.03% of queries scanned more than 10 TB (vendor analysis).[^md-redshift][^redset] DuckDB 2.0 (October 21, 2026) added a client-server protocol called Quack, asynchronous I/O and a VARIANT type.[^duck-200] That moves DuckDB beyond the "single process" box for the first time.

The organization is unusual. The **DuckDB Foundation** owns the intellectual property and keeps it under the MIT license. **DuckLabs** (renamed from DuckDB Labs in 2026) employs the core engineers. **MotherDuck** runs the managed cloud service and contracts with DuckLabs for engineering under a partnership announced in November 2022.[^duck-history] DuckLake, the team's table format that keeps lake metadata in a SQL database, reached 1.0 in April 2026 ([Ch 7](../01-data-systems-foundations/ch07-open-table-formats.md)).[^duck-history]

On August 26, 2026, AWS signed a definitive agreement to acquire DuckLabs; terms were not disclosed. The team stays in Amsterdam, and DuckDB, DuckLake and Quack stay MIT-licensed under the Foundation, which is adding a Technical Advisory Board.[^aws-duck][^duck-aws-blog] AWS frames DuckDB as agent-friendly and good at analyzing data in place on S3. The deal closed in September 2026: DuckLabs says it joined AWS that month, and Amazon's Q3 2026 release lists the purchase as done. Neither gives the day.[^ducklabs-close] By September–October 2026 AWS had shipped DuckDB-powered analytics inside Aurora PostgreSQL (per `data/ma_deals.csv`).[^aws-duck][^aurora-duck]

**Athena on DuckDB.** The first full AWS product came at re:Invent. On 2026-12-01 AWS put **Amazon Athena powered by DuckDB** into public preview in five regions, claiming up to 2x the speed of Athena engine v3 and up to 50% lower cost on queries scanning 100 GB or more (company claims). A distributed add-on called **DuckDB Scales** splits large queries across many nodes, and AWS says it will open-source it in 2027. AWS also says DuckDB is coming to EMR and Redshift during 2027; Athena-on-DuckDB GA is targeted for 2027, and AWS advises keeping production on engine v3 until then.[^athena-duck] DuckDB 2.0.1 LTS followed on the project's release calendar for 2026-11-20.[^duck-cal] [Ch 23](../03-ai-data-stack/ch23-real-time-analytics-htap.md) covers the technical side.

**What it means for MotherDuck.** The bull reading is that the engine MotherDuck depends on is now funded by the deepest pocket in cloud computing, and the license cannot be withdrawn. The bear reading is that MotherDuck's engineering partner now works for the hyperscaler most likely to build a competing serverless DuckDB service on S3, and with Athena on DuckDB, AWS has now previewed exactly that. MotherDuck has not publicly disclosed a priced round since its 2023 Series B (~$400M post-money, press-reported).[^motherduck] The questions to ask are whether the DuckLabs engineering contract survives the deal, and whether MotherDuck's differentiation (hybrid local-plus-cloud execution, sharing, a managed catalog) is enough without privileged access to the core team.

### Trino and Starburst

Trino is a distributed SQL engine with **no storage of its own**. A coordinator plans the query and workers pull data through connectors: Hive and Iceberg tables on object storage, plus relational databases, Kafka and many others. That makes it the standard engine for [query federation](../glossary.md#query-federation), meaning one SQL statement that joins data across systems without first copying it into a warehouse. Starburst, founded by former Teradata engineers who had maintained Presto there, sells Starburst Enterprise (self-managed) and Starburst Galaxy (SaaS). It markets the "Icehouse" pattern, its name for Trino plus Iceberg on object storage, and adds Warp Speed, which caches and indexes column data on worker SSDs (vendor-claimed speedups).[^warp] Dell's Data Lakehouse (GA spring 2024) is built on Starburst's engine under an OEM arrangement, and the relationship is still active: Dell's AI Data Platform is marketed as "powered by Starburst", with GPU-accelerated query and vector-indexing features announced at Dell Technologies World 2026 and targeted for 2026–27 (vendor claims).[^dell-starburst] Starburst itself launched an Enterprise Intelligence Platform aimed at agentic AI in May 2026 (analyst-reported).[^dell-starburst] Everpure publishes a "Scalable Lakehouse Analytics" reference architecture with FlashBlade, Iceberg and Starburst.[^starburst-ep]

### Dremio

Dremio built an Iceberg-native lakehouse engine on [Apache Arrow](../glossary.md#apache-arrow), the in-memory columnar standard it co-created in 2016.[^arrow-tlp] It added a Git-like catalog (Project Nessie, sold as Arctic) and later backed **Apache Polaris**, the Iceberg REST catalog that graduated to an Apache top-level project in 2026.[^polaris] Its pitch was self-service SQL on data lakes with reflections (materialized acceleration structures) instead of copies, deployable in any cloud or on-prem. That on-prem reach is why Everpure built a joint FlashBlade–Dremio solution for hybrid Iceberg lakehouses.[^dremio-pure] SAP bought Dremio to query non-SAP data alongside SAP data inside its Business Data Cloud, with agentic AI as the stated aim.[^sap-dremio] SAP's half-year report put the cash consideration at about **€0.5B** (closed 2026-07-06), alongside about €0.4B for Prior Labs and €1,076M total consideration for Reltio, and SAP guides to more than €100M of combined dilution to 2026 non-IFRS operating profit from Dremio and Prior Labs.[^sap-h1] At SAP TechEd (October 2026) SAP showed the result: native Apache Iceberg support in Business Data Cloud and a universal catalog built on Apache Polaris, plus Dremio query federation across SQL Server, MongoDB, Oracle and Postgres and Dremio's reflections. GA of these lakehouse capabilities is planned for Q1 2027.[^sap-teched26][^sap-ga]

### Real-time and other challengers (brief)

- **Firebolt** launched in 2020 as a cloud warehouse built for low-latency, high-concurrency analytics on sparse indexes. Its last priced round was a $100M Series C at a reported ~$1.4B in January 2022.[^firebolt] **MongoDB acquired it on 2026-11-16** for about $164M in cash, net of about $85M of cash acquired (MongoDB 10-Q), or roughly $249M of equity value and about a fifth of the 2022 mark (our arithmetic). Firebolt had raised about $270M in total (press-reported).[^mdb-10q][^mdb-firebolt] Its engine will run alongside MongoDB as automatically synced "real-time analytics", and Firebolt keeps serving existing customers for now. See [Ch 29](ch29-operational-database-vendors.md).
- **Imply** (Apache Druid) and **StarTree** (Apache Pinot) sell segment-based engines for user-facing, sub-second dashboards. Imply repositioned around Lumi, an "observability warehouse", in September 2025. StarTree's last disclosed round was a $47M Series B in 2022.[^imply-lumi][^startree][^druid-paper]

### Legacy platforms

- **Teradata** sells the original shared-nothing MPP warehouse, long branded Vantage. In May 2026 it relaunched the product as the **Autonomous Knowledge Platform** (GA July 2026), sold as Teradata Cloud on the hyperscalers (formerly VantageCloud) and as Teradata Factory on-prem.[^tdc-brand] ClearScape Analytics provides in-database analytics and ML. Its strength is mixed workload management for thousands of concurrent queries in large banks and telecoms.
- **Cloudera** sells a hybrid data platform: the old Hadoop-era stack (Spark, Hive, Impala, NiFi, Kafka) re-centred on Iceberg tables, the same software on-prem and in public clouds, plus a "private AI" pitch for running models next to regulated data. Since going private it has bought Verta (model management, announced 2024-06-03) and Octopai's lineage and catalog platform (agreement announced 2024-11-14), both for undisclosed prices,[^cloudera-ma] and Taikun, a Czech Kubernetes and multi-cloud management company (announced 2025-08-04; terms undisclosed), to run its platform in any cloud or datacentre.[^cloudera-taikun]
- **SAP** runs **HANA**, its in-memory column store, under S/4HANA. Datasphere is its data-warehouse service, and **Business Data Cloud** (BDC), launched in February 2025 with a Databricks partnership ("SAP Databricks"), is the umbrella that exposes SAP application data as governed data products. SAP sells SAP Databricks itself, as an OEM product paid for in BDC capacity units; the revenue split with Databricks is not disclosed.[^sap-bdc] SAP then added Google BigQuery (October 2025) and, on 4 November 2025, Snowflake: **SAP Snowflake** (a Snowflake account bought and provisioned through SAP) and **SAP BDC Connect for Snowflake** (zero-copy sharing with an existing account); both went GA on 2026-05-04.[^sap-snow][^sap-ga] By TechEd in October 2026 SAP listed Databricks, Snowflake, Google, AWS and Microsoft as BDC Connect zero-copy partners. Databricks (GA September 2025), Snowflake (May 2026) and BigQuery (July 2026) are live; Microsoft Fabric is planned for the end of Q1 2027 (press-reported) and Amazon Athena for H1 2027.[^sap-teched26][^sap-ga] Dremio is now SAP's own engine for non-SAP data in that umbrella, alongside the partner platforms.
- **IBM** sells Db2, Netezza Performance Server (the revived appliance) and **watsonx.data**, a lakehouse that launched (2023) on Presto and Spark over Iceberg and by December 2026 also listed OpenSearch (search) and Cassandra (operational data) as engines.[^wxd] IBM's 2025–26 deals for DataStax and Confluent show it buying the data layer for watsonx rather than building it.[^ibm-datastax][^ibm-confluent]
- **Vertica**, a column store from the C-Store research line, passed from HP to HPE to Micro Focus (2017) and, through OpenText's purchase of Micro Focus (closed January 2023), to OpenText.[^ma-vertica] OpenText then called it non-core and sold it to **Rocket Software**, a Bain Capital portfolio company, for **$150M in cash** (announced 2026-02-02, completed 2026-05-11). OpenText said Vertica brought in about $80M of revenue in its fiscal year to June 2025, so the price was under 2x revenue (our arithmetic).[^vertica-sale] HP's 2011 purchase has ended where many legacy engines end: with a mainframe-and-legacy software consolidator.

### Palantir's ontology

Palantir is not an analytical engine, but it competes for the same executive budget: "make our data useful for AI." Foundry integrates data from source systems through pipelines, then maps it into an **ontology**. The ontology has **object types** (Customer, Aircraft, Purchase Order) with properties, **link types** between objects, and **action types**, which are governed operations that change data and can write back to source systems.[^palantir-ontology] Applications, analysts and since 2023 AIP agents work against objects and actions rather than tables and SQL.

```mermaid
flowchart LR
    subgraph SRC["Source systems"]
        ERP["ERP such as SAP"]
        MES["Plant and sensor data"]
        CRM["CRM and tickets"]
        DOCS["Documents"]
    end
    subgraph INT["Integration layer"]
        PIPE["Pipelines and transforms<br/>versioned datasets"]
    end
    subgraph ONT["Ontology"]
        OBJ["Object types<br/>Customer, Order, Machine"]
        LNK["Link types<br/>Order belongs to Customer"]
        ACT["Action types<br/>reschedule order, open ticket"]
        FN["Functions and logic"]
    end
    subgraph USE["Consumers"]
        APPS["Operational apps<br/>Workshop, Quiver"]
        AIP["AIP agents and LLM tools"]
        HUM["Human approval"]
    end
    ERP --> PIPE
    MES --> PIPE
    CRM --> PIPE
    DOCS --> PIPE
    PIPE --> OBJ
    OBJ --> LNK
    OBJ --> FN
    LNK --> APPS
    FN --> AIP
    APPS --> ACT
    AIP --> HUM
    HUM --> ACT
    ACT -->|"write-back"| ERP
    ACT -->|"write-back"| CRM
```

*Figure 31.4 — Palantir's ontology model (redrawn concept, not Palantir's diagram). Data flows in through pipelines, becomes typed objects and links, and leaves as governed actions that write back to source systems. The write-back loop is what separates it from a read-only semantic layer.*

> **Bridge: digital twin.** An ontology is a digital twin of the enterprise rather than of a jet engine. In a fab, the twin mirrors each tool, lot and recipe, and the manufacturing execution system can push a recipe change back to the tool. Palantir does the same for orders, shipments and machines: objects mirror the real things, links mirror their relationships, and actions are the controlled "recipe changes" that flow back to ERP. A plain [semantic layer](../glossary.md#semantic-layer) ([Ch 14](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md)) is a read-only twin. It defines what "revenue" means but cannot change an order.

### Vendor comparison

| Vendor | Engine type | Storage model | Deployment | License / openness | Sweet-spot workload | Table formats | Ownership trend |
|---|---|---|---|---|---|---|---|
| ClickHouse | Vectorized columnar, MergeTree | Local NVMe or object storage (SharedMergeTree) | Self-managed, ClickHouse Cloud | Apache 2.0 core | Real-time, observability, AI telemetry; now Postgres too | Native; reads Iceberg and Delta | Independent, $15B; acquirer (Xata) |
| DuckDB / MotherDuck | In-process vectorized | Files; DuckLake; MotherDuck service | Library, browser, managed cloud; Athena (preview) | MIT (Foundation) | Single-node analytics, embedded, agents | Parquet, Iceberg, Delta, DuckLake | DuckLabs inside AWS |
| Trino / Starburst | Distributed SQL, no storage | Any lake or federated source | Self-managed, Galaxy SaaS, OEM | Apache 2.0 Trino; proprietary add-ons | Federation, Iceberg lakehouse | Iceberg, Delta, Hudi, Hive | Independent |
| Dremio | Arrow-based lakehouse engine | Iceberg on object storage | Cloud, on-prem | Open-core | Self-service lakehouse SQL | Iceberg first | Owned by SAP |
| Firebolt | Cloud warehouse with sparse indexes | Managed storage | SaaS, self-hosted; becoming MongoDB real-time analytics | Open core (company's term); free self-hosted edition[^fb-lic] | High-concurrency dashboards; analytics on live operational data | Managed | Owned by MongoDB (Nov 2026) |
| Druid / Imply, Pinot / StarTree | Segment-based with indexes | Local segments plus deep storage | Self-managed, SaaS | Apache 2.0 cores | User-facing sub-second analytics | Native segments | Independent |
| Teradata (ex-Vantage) | Shared-nothing MPP | Local or object storage | On-prem, hyperscaler clouds | Proprietary | Mixed workloads at high concurrency | Native; reads and writes Iceberg and Delta[^tdc-otf] | Public, ~1.7x EV/TTM; debt repaid |
| Cloudera | Spark, Impala, Hive, NiFi | HDFS or object storage | On-prem, public cloud, hybrid | Open-source components, subscription | Hybrid lakehouse, regulated data | Iceberg | PE-owned |
| SAP HANA / BDC | In-memory column store plus lake | In-memory; object storage in BDC | SAP cloud, on-prem HANA | Proprietary | SAP application analytics | Delta via Databricks; Iceberg via Dremio and Snowflake; BigQuery connector | Buying in and partnering |
| IBM Db2 / Netezza / watsonx.data | Row and MPP; Presto and Spark | Local; Iceberg on object storage | On-prem, IBM Cloud, hybrid | Proprietary plus open engines | Mainframe-adjacent and regulated | Iceberg | Buying in |
| Vertica (Rocket Software) | Columnar MPP | Local or object storage (Eon mode) | On-prem, cloud | Proprietary | Telecom, ad-tech analytics | Native; Parquet external | Sold by OpenText for $150M (2026) |
| Palantir Foundry | Ontology over integrated data | Foundry datasets plus connected sources | Cloud, on-prem, classified | Proprietary | Operational decisions, AI agents | Foundry datasets by default; Iceberg tables as an alternative, with its own Iceberg REST catalog[^pltr-iceberg] | Public, ~59x EV/TTM (~51x EV/NTM, FY2026 guide; 2026-12-02) |

*Figure 31.3 — Vendor table (12 vendors × 8 dimensions). The open engines differ mainly in where they sit (laptop, cluster, federation layer). The incumbents differ mainly in whose installed base they monetize.*

## How it makes money

**Open core plus cloud.** ClickHouse, Starburst and Dremio follow the [open core](../glossary.md#open-core) playbook: the engine is free, and the company charges for a managed service (compute and storage consumption) or an enterprise edition with security, governance and support. ClickHouse Cloud bills compute and storage separately on consumption. Starburst sells both Galaxy consumption and Enterprise subscriptions. The economics depend on converting a small share of a very large open-source user base. That works only when running the engine well at scale is hard, which it is for distributed ClickHouse and Trino and much less so for single-node DuckDB.

**The DuckDB exception.** DuckDB is easy to run, so there is little to monetize in operations. DuckLabs earned money from support and engineering contracts, MotherDuck sells collaboration and hybrid execution, and AWS can monetize DuckDB indirectly through S3 and Aurora consumption and, once Athena-on-DuckDB is GA, through Athena's per-query charges.[^duck-history][^aurora-duck][^athena-duck] That is why a hyperscaler was the natural buyer.

**Legacy maintenance annuities.** Teradata, Cloudera, IBM and Vertica earn recurring subscription and maintenance revenue from long-installed customers. The revenue behaves like a bond with slow amortization: high gross margin, low growth, renewal risk concentrated in a few hundred large accounts. Teradata's strategic metric is cloud ARR growing fast enough to offset on-prem attrition.

**Palantir's large-contract model.** Palantir sells enterprise and government contracts, often after short "bootcamps" that put a working use case on the prospect's own data in days. The company runs these at no or low cost to the prospect, mostly at its own expense, so they are a selling cost rather than a revenue line.[^pltr-10k] Its GAAP gross margin was about 85% on a trailing basis (84.7% TTM at 2026-12-02).[^comps-pltr] Revenue scales with the number of use cases built on the ontology, which makes net expansion the key driver.

> **Bridge: royalties and installed bases.** An open-source engine is like an open instruction set: free to adopt, so it spreads, but the owner earns only on what it adds on top. Teradata is the opposite, closer to a legacy fab running a mature node. Its customers are sticky because requalifying a process is expensive, volumes shrink slowly, margins on the remaining wafers are good, and the strategic question is whether to reinvest or harvest.

## Financials

Only the public companies publish audited numbers. Private figures below are company-stated or press-reported.

- **ClickHouse.** More than $250M ARR and more than 4,000 customers as of May 27, 2026, with ARR more than tripled year on year (company-stated).[^ch-arr] At the $15B January 2026 valuation, that implies roughly **60x** trailing ARR, before any growth since May (our arithmetic, estimate).[^ch-seriesd]
- **Teradata** (fiscal year = calendar year). Q3 2026 revenue was **$399M, down 4%** (GAAP), with recurring revenue of $359M (−2%). **Total ARR was $1.512B (+1%; +2% in constant currency)** and **public-cloud ARR $700M (+11%)**, 46% of the total (company-stated KPIs). Non-GAAP operating margin was 21.8%, long-term debt has been fully repaid, the FY2026 guide for total ARR growth of 2–4% was reaffirmed, and Q4 revenue is guided down 4–6%.[^tdc-q3] Trailing revenue is about **$1.67B** (GAAP), down from about $1.69B a quarter earlier.[^fin-tdc] Market cap $3.24B and enterprise value $2.90B (net cash) give about **1.7x EV/TTM revenue** (2026-12-02).[^comps-tdc] The cloud ARR is growing about 11%, but it is not yet large enough to stop total revenue shrinking.
- **Palantir** (fiscal year = calendar year). FY2025 revenue **$4.48B** (GAAP).[^fin-pltr] **Q3 2026 revenue was $2,313.4M, up 96%** (GAAP). **US commercial revenue of $984M (+148%) exceeded US government revenue ($953M, +96%) for the first time.** GAAP operating margin was 47% and adjusted operating margin 62% (non-GAAP), and Palantir raised its FY2026 revenue guide to **$8.530–8.534B** (company guidance).[^pltr-q3] Trailing revenue is about $7.29B. Market cap $443.0B and EV $432.6B (2026-12-02) give about **59x EV/TTM revenue** and ~51x EV/NTM on the FY-guide proxy (about 41x if the Q4 guide is annualised; our arithmetic).[^comps-pltr]
- **SAP** (FY = calendar year). Q3 2026 total revenue **€10.27B** (IFRS), cloud revenue +26%, current cloud backlog €24.14B (+28%). Market cap about $237B (2026-12-02, down from $274B on 2026-10-30).[^comps-sap] SAP's half-year report also disclosed what it paid for its 2026 data deals: about €0.5B for Dremio, about €0.4B for Prior Labs and €1,076M for Reltio.[^sap-h1]
- **IBM** (FY = calendar year). Q3 2026 revenue **$17.1B** (GAAP, +6% constant currency), with the Data line up 19%, inflated by the Confluent acquisition (closed March 17, 2026). Market cap about $239B (2026-12-02).[^comps-ibm][^ibm-confluent]

![Horizontal bar chart on a log scale comparing latest valuation or market cap at the 2026-12-02 close: Palantir $443B, IBM $239B and SAP $237B market caps; ClickHouse $15B private post-money (Jan 2026); Starburst $3.4B private post-money (Feb 2022); Teradata $3.2B market cap; Dremio $2.0B and Firebolt $1.4B last private marks before their 2026 acquisitions by SAP and MongoDB; MotherDuck $0.4B private post-money (Sept 2023)](../assets/charts/ch31_valuations.png)

*Figure 31.5 — Latest valuation or market cap, mixed bases. ClickHouse, a private challenger, is valued at about 4.6x Teradata's market cap with roughly one-seventh of its revenue (company-stated ARR versus Teradata's GAAP TTM revenue, so the bases differ). Starburst's and Firebolt's bars are press-reported 2022 marks; Dremio's and Firebolt's bars are last private marks, and their 2026 sale prices (≈€0.5B and ~$164M net of cash) were far lower. StarTree has no disclosed valuation. Source: `scripts/charts/ch31_valuations.py` from `data/private_funding.csv` and `data/public_comps.csv` (public market caps at the 2026-12-02 close).[^sap-h1][^mdb-10q]*

**Why Palantir is an outlier, worked example.** At about 59x EV/TTM revenue, suppose Palantir's EV stayed at $433B and the market eventually paid a still-generous 15x revenue. Revenue would have to reach about $28.8B, or about 4.0x the ~$7.29B TTM base. At 50% annual growth that takes about 3.4 years, and at 30% about 5.2 years (our arithmetic; illustrative, not a forecast). The 96% growth of Q3 2026 shortened the runway: in October the same calculation needed 4.7x and 3.8 years at 50%. Snowflake, by contrast, trades at about 16.6x EV/NTM revenue (2026-12-02; see [Ch 26](ch26-snowflake.md)). The market is paying for Palantir's growth to stay high for years, plus operating leverage. It is not paying for a database. Note that the 59x figure is EV over trailing revenue; on the FY2026 guide proxy in `data/public_comps.csv` it is ~51x, and on an annualised Q4 guide about 41x.

## Customers and go-to-market

**Bottom-up versus top-down.** The open engines win developers first. ClickHouse is chosen by platform engineers building observability or customer-facing analytics. DuckDB enters through a `pip install` in a notebook, and its website drew more than 8 million unique visitors a month in mid-2026 (company-stated).[^duck-40k] Trino enters through data-platform teams that need to query many systems at once. The commercial motion follows adoption, which keeps acquisition cost low but makes conversion uncertain.

**Incumbents sell to the CIO.** Teradata, IBM, SAP and Cloudera sell multi-year contracts to central IT in regulated industries. Their customers prize workload management, security certifications and support more than list price per query. SAP's go-to-market advantage is unique: it owns the application whose data everyone wants, so Business Data Cloud and Dremio can be sold as the native way to use SAP data with AI.[^sap-dremio]

**Palantir sells to the operator.** Palantir sells to the COO, the plant manager or the defense program office, usually with a use case and a deadline. Its partner ecosystem now includes the data platforms it once bypassed. It is a consumer of warehouse data as much as a competitor.

**OEM and embedding.** Starburst's Dell relationship, DuckDB inside Aurora and pg_duckdb inside Postgres show the open engines spreading through other vendors' products.[^aurora-duck] For a storage vendor, OEM is the important route. An engine embedded in an appliance or a storage platform reaches customers without a separate sales cycle.

## M&A and investments

| Date | Acquirer | Target | Value | What it bought | Outcome |
|---|---|---|---|---|---|
| 2010-05 | SAP | Sybase | $5.8B (disclosed) | ASE and IQ databases | IQ lived on beside HANA[^ma-sybase] |
| 2010-09 | IBM | Netezza | $1.7B (disclosed) | Warehouse appliance | Rebranded, then revived as Netezza Performance Server[^ma-netezza] |
| 2011-02 | HP | Vertica | Undisclosed | Column store | Moved to Micro Focus (2017), then OpenText (2023)[^ma-vertica] |
| 2011-03 | Teradata | Aster Data (remaining 89%) | $263M (disclosed) | MapReduce-style analytics | Folded into Vantage[^ma-aster] |
| 2014 | Teradata | Hadapt assets; Think Big | Undisclosed | SQL-on-Hadoop team; Hadoop services | Hadoop pivot did not stick[^ma-hadapt][^ma-thinkbig] |
| 2018-10 | Cloudera | Hortonworks | $5.2B combined equity (all-stock) | End of Hadoop price war | Growth stalled; taken private[^ma-hortonworks] |
| 2021-06 | KKR and CD&R | Cloudera | ~$5.3B ($16/share) | Take-private | Private since Oct 2021[^ma-cloudera] |
| 2024-07 | ClickHouse | PeerDB | Undisclosed | Postgres CDC | Shipped in ClickPipes[^ch-peerdb] |
| 2025-03 | ClickHouse | HyperDX | Undisclosed | Observability UI | Became ClickStack's UI[^ch-hyperdx] |
| 2025-08 | Cloudera | Taikun | Undisclosed | Kubernetes and multi-cloud management | Czech team becomes a European development hub[^cloudera-taikun] |
| 2026-01 | ClickHouse | Langfuse | Undisclosed | LLM observability | Announced with the $400M raise[^ch-langfuse] |
| 2026-02 | Rocket Software | Vertica (from OpenText) | $150M cash (disclosed) | Column-store MPP and its customer base | Completed 2026-05-11; ~1.9x Vertica's ~$80M revenue (our arithmetic)[^vertica-sale] |
| 2026-05 | SAP | Dremio | ≈€0.5B cash (SAP half-year report; ≈$590M, estimate) | Iceberg lakehouse engine | Closed 2026-07-06; into Business Data Cloud; ~0.3x its 2022 mark[^sap-dremio][^sap-h1] |
| 2026-08 | AWS | DuckLabs | Undisclosed | DuckDB core team | Completed Sept 2026 (day not disclosed); projects stay MIT under Foundation; Athena on DuckDB preview Dec 2026[^aws-duck][^ducklabs-close][^athena-duck] |
| 2026-11 | ClickHouse | Xata | Undisclosed | Agent-native Postgres (branching, scale-to-zero) | Folded into ClickHouse Managed Postgres (GA the same day)[^ch-xata] |
| 2026-11 | MongoDB | Firebolt | ~$164M cash net of ~$85M cash acquired (10-Q) | Real-time analytics engine | Closed 2026-11-16; ~a fifth of its 2022 mark on an equity basis (our arithmetic)[^mdb-10q][^mdb-firebolt] |

*Figure 31.6 — Deal table. The buyer types repeat: application and systems vendors buy engines (2010–11 and again in 2026), private equity and PE-backed consolidators buy slowing platforms (Cloudera, Vertica), an operational database vendor now buys an analytics engine (MongoDB–Firebolt), and the one well-funded challenger (ClickHouse) buys adjacent tools to become a platform. ClickHouse also bought LibreChat (announced 2025-11-04) and RunReveal (2026-09-01), terms undisclosed.[^ch-librechat]*

**What the 2026 exits paid.** Three of the 2026 deals disclosed a price, and they tell a consistent story about 2021–22 marks.

| Target (buyer) | Last mark before the deal (date, basis) | Exit price (basis) | Exit ÷ last mark (our arithmetic) | Read-across |
|---|---|---|---|---|
| Dremio (SAP) | $2.0B post-money (Jan 2022, company-stated) | ≈€0.5B cash, ≈$590M (SAP half-year report; FX estimate) | ~0.3x | A strategic Iceberg engine and catalog bought well below its venture mark |
| Firebolt (MongoDB) | ~$1.4B post-money (Jan 2022, press-reported) | ~$164M cash net of ~$85M cash acquired; ~$249M gross (MongoDB 10-Q) | ~0.18x gross; ~0.12x net of cash | Less than the ~$270M Firebolt had raised; late investors lost money |
| Vertica (Rocket Software) | No separate mark (inside OpenText) | $150M cash (disclosed) | ~1.9x revenue (~$80M, company-stated) | Legacy engines clear at low single-digit revenue multiples |
| DuckLabs (AWS) | No priced round | Undisclosed | n/a | The hyperscaler bought the team; the licence stayed MIT |
| Xata (ClickHouse) | Not disclosed | Undisclosed | n/a | Tuck-in for agent-oriented Postgres features |

*Figure 31.6a — 2026 exit prices against last marks. Sources: SAP Half-Year Report 2026, MongoDB 10-Q, OpenText releases, AWS and ClickHouse announcements.[^sap-h1][^mdb-10q][^mdb-firebolt][^vertica-sale][^ducklabs-close][^ch-xata] For contrast, ClickHouse's own $15B January 2026 mark is about 60x its company-stated ARR; the table shows what happens to challengers whose growth did not justify their marks.*

**Why SAP bought Dremio.** SAP's customers want to combine SAP data with everything else for AI agents. The Databricks, BigQuery and Snowflake partnerships gave SAP lakehouse reach but put powerful partners between SAP and the customer's non-SAP data.[^sap-snow] Owning an Iceberg engine and a Polaris-aligned catalog gives SAP its own control point for that "everything else". Forrester described the move as SAP targeting the AI data control plane.[^sap-dremio] The integration risk is cultural. Dremio's value came from being neutral and deployable anywhere, and an SAP-owned Dremio will be judged on whether it stays that way. The price matters as much as the logic. At about €0.5B (≈$590M at the ECB rate used in our dataset, an estimate), SAP paid roughly 0.3x Dremio's $2B 2022 valuation.[^sap-h1] The buyer got a strategic engine cheaply because the independent market for lakehouse engines had stopped paying 2022 prices.

**Why MongoDB bought Firebolt.** MongoDB's customers build applications and agents that need to act on live data, and until now the analytical half of that work left MongoDB for Snowflake, Databricks or ClickHouse. Firebolt gives it a low-latency engine that runs beside the operational store and syncs automatically. That is HTAP by acquisition and the reverse of the Postgres land grab described in [Ch 29](ch29-operational-database-vendors.md). The price, about $164M of cash net of Firebolt's own cash, was small for MongoDB (under 1% of its enterprise value) and a loss for Firebolt's 2022 investors.[^mdb-10q][^mdb-firebolt]

**Why AWS bought DuckLabs.** DuckDB had become the default local engine for data scientists and, increasingly, for AI agents that need to analyze a file quickly. AWS gets the core team, a way to put fast analytics into every service that touches S3, and an answer to the "small data" argument that eats into Redshift and EMR. It paid with a governance promise: the code stays MIT under an independent Foundation.[^duck-aws-blog] Three months after the deal completed, the product logic became visible: Athena, AWS's serverless SQL service, is being rebuilt on DuckDB, and AWS plans to bring DuckDB to EMR and Redshift in 2027.[^athena-duck]

## Competitive position

```mermaid
quadrantChart
    title Openness vs growth momentum (author judgment, not measured data)
    x-axis Proprietary with installed base --> Open source and cloud-native
    y-axis Low growth momentum --> High growth momentum
    quadrant-1 Open challengers with momentum
    quadrant-2 Proprietary growers
    quadrant-3 Harvest and defend
    quadrant-4 Open but stalled
    ClickHouse: [0.85, 0.88]
    DuckDB MotherDuck: [0.92, 0.72]
    Starburst Trino: [0.72, 0.45]
    Dremio in SAP: [0.62, 0.50]
    Firebolt in MongoDB: [0.50, 0.30]
    Imply Druid: [0.70, 0.30]
    StarTree Pinot: [0.74, 0.36]
    Palantir: [0.15, 0.92]
    SAP BDC: [0.30, 0.58]
    Cloudera: [0.45, 0.28]
    Teradata: [0.12, 0.12]
    IBM data: [0.28, 0.48]
    Vertica in Rocket: [0.18, 0.12]
```

*Figure 31.7 — Positioning (author judgment). Openness does not by itself produce momentum: ClickHouse and DuckDB have it, Druid and Pinot vendors largely do not. Palantir is the proprietary exception. Momentum for private companies is inferred from disclosed ARR, funding and deal activity; for public companies from reported growth.*

**ClickHouse vs. Databricks and Snowflake.** ClickHouse wins latency-sensitive, high-concurrency event analytics on cost. With Managed Postgres and Xata it now also copies their move into operational databases, and its AWS framework gives it a hyperscaler co-sell channel of the kind the two larger platforms already have.[^ch-xata][^ch-aws] Databricks is building a real-time engine and buying security analytics, and Snowflake bought Observe, both aimed at ClickHouse's observability beachhead ([Ch 25](ch25-databricks.md), [Ch 26](ch26-snowflake.md)). ClickHouse's defence is price-performance and an open-source base the platforms cannot replicate.

**Starburst vs. Dremio vs. the platforms.** Both sold "query the lake where it lives, including on-prem". Dremio's sale to SAP leaves Starburst as the main independent federation and Iceberg engine vendor for hybrid estates. Starburst published commentary on the deal soon after it was announced.[^starburst-dremio] The structural threat to both is that Databricks, Snowflake and the clouds now all read Iceberg, and catalog federation ([Ch 8](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)) erodes the federation niche. Athena on DuckDB adds a cheap, serverless option for lake SQL on AWS at the low end.

**Teradata and Cloudera vs. migration tools.** The main competitor to Teradata is the migration project. Databricks bought BladeBridge in 2025 and made its code-conversion tools free for migrations, explicitly including Teradata.[^bladebridge] Every reduction in migration cost raises Teradata's churn risk. Teradata's Q3 2026 numbers show the race: cloud ARR grew 11% to $700M, but total ARR grew only 1% and revenue fell 4%.[^tdc-q3]

**Palantir vs. everyone and no one.** Palantir competes with Databricks' and Snowflake's agent products for the "AI on enterprise data" narrative, yet often runs on top of their data. Its moat is the ontology plus forward-deployed engineering, not storage or compute.

## Why it's winning / bull case

1. **ClickHouse has a growth engine the platforms underrate.** Observability data is growing faster than business data, and AI agents add traces and evaluations. ARR more than tripling to over $250M (company-stated) suggests the pull is real.[^ch-arr]
2. **Open engines are becoming infrastructure.** DuckDB inside Aurora and now Athena, Trino inside Dell's AI Data Platform and IBM's watsonx.data, and Arrow everywhere mean these engines will be around for decades regardless of which companies capture the profit.[^aurora-duck][^athena-duck][^dell-starburst]
3. **On-prem and sovereign demand favours the hybrid vendors.** A vendor-commissioned Cloudera survey reported that 66% of respondents had repatriated AI workloads from public cloud in the prior 12 months, and AWS itself launched a European Sovereign Cloud in January 2026.[^cloudera-survey][^aws-esc] Cloudera, Teradata, Starburst and SAP-Dremio all sell software that runs where the data must stay.
4. **Legacy cash flows are cheap.** At about 1.7x EV/TTM revenue with net cash and its long-term debt repaid, Teradata is priced for decline. Total ARR is still growing slightly (+1% in Q3 2026) and cloud ARR by 11%, so any stabilization of revenue makes it a classic value or take-private candidate. Vertica's sale at under 2x revenue shows where such assets clear. No take-private process has been announced (checked 2026-12-30). The activist on record, Lynrock Lake, won two board seats and accepted a standstill in February 2026; it had cut its stake from 10.0% to 6.6% by July, and by its terms the standstill ran out around 15 December 2026.[^tdc-lynrock][^comps-tdc][^tdc-q3][^vertica-sale]
5. **Palantir proves the semantic layer can be worth more than the engine.** The ontology turns data into decisions with write-back, which is where agents create value. Q3 2026 revenue growth of 96%, with US commercial up 148% and now larger than US government, supports the thesis.[^pltr-q3]

## Risks / bear case and open questions

1. **Challenger valuations ran ahead of revenue.** ClickHouse at roughly 60x trailing ARR needs years of very high growth. The 2026 exits show what 2022 marks are worth: Dremio sold for about 0.3x and Firebolt for about a fifth of their last private valuations (our arithmetic). Starburst's and StarTree's 2021–22 marks have not been re-priced and likely sit above what the companies would fetch today.[^ch-seriesd][^sap-h1][^mdb-10q]
2. **The platforms absorb niches.** Every engine feature that matters (Iceberg reads, vectorized execution, federation, real-time ingest) is now on the Databricks and Snowflake roadmaps. A challenger needs a workload where it is several times cheaper, not merely faster.
3. **Hyperscaler gravity.** AWS owning DuckDB's core team could squeeze MotherDuck and other DuckDB-based startups, as AWS services have squeezed other open-source vendors before. Athena on DuckDB, in preview since 2026-12-01, is the first direct test.[^athena-duck]
4. **Legacy decline is structural.** Teradata's revenue has been roughly flat to down for years, and free migration tooling accelerates exits.[^bladebridge] Cloudera's private status hides its trajectory, and PE ownership implies a sale or relisting within a few years.
5. **Palantir's multiple has no margin of safety.** At about 59x EV/TTM revenue, a growth slowdown would compress the multiple sharply. The worked example above shows how much revenue must still arrive.
6. **Open questions.** Does the MotherDuck engineering contract with DuckLabs survive inside AWS, and does Athena on DuckDB reach GA in 2027? Will SAP keep Dremio deployable on non-SAP, on-prem estates? Will MongoDB keep selling Firebolt as a standalone product? Can Teradata's cloud ARR (+11%) outgrow on-prem attrition before revenue declines force a sale? Does Starburst raise, sell or partner next?

## Relevance to Everpure

> **Storage bridge.** Every engine in this chapter except Palantir can read Iceberg or Parquet from S3-compatible object storage. Trino, Dremio and Cloudera use the object store as the system of record and lean on SSD caches. ClickHouse uses local NVMe for hot parts and object storage for the bulk. What these engines need from an on-prem store is high aggregate throughput for range GETs, fast metadata operations and strong consistency. See the companion *Everpure Tech Atlas* for FlashBlade object performance.

The public record shows Everpure (formerly Pure Storage; NYSE: P) with a joint FlashBlade–Dremio solution brief for hybrid Iceberg lakehouses (2024) and a Starburst reference architecture on its partner pages.[^dremio-pure][^starburst-ep] It also shows Everpure moving up the stack through the 1touch acquisition, whose data discovery and classification technology became Everpure Data Intelligence.[^everpure-1touch] On-prem lakehouse engines are the software that makes on-prem S3 storage useful for analytics and AI. In practice they are the main reason an enterprise buys a large object store for analytics.

**Options a strategy team might evaluate, based on public information:**

| Option | What it would mean | Why it could matter | Watch-outs |
|---|---|---|---|
| Re-paper the Dremio partnership with SAP | Treat SAP Business Data Cloud as the partner and position FlashBlade as the on-prem landing zone for SAP and non-SAP Iceberg data, using BDC's new Polaris-based catalog (GA planned Q1 2027) | SAP's installed base is huge and regulated; on-prem SAP estates need a lake | SAP may favour hyperscaler storage (AWS, Google and Microsoft are all BDC Connect partners); Dremio's on-prem priority inside SAP is unknown |
| Deepen the Starburst relationship | Joint Icehouse-on-FlashBlade offering, possibly OEM-style as with Dell | Starburst is now the main independent hybrid engine; neutral to Databricks and Snowflake | Starburst's funding position is opaque; Dell is a direct storage competitor that markets its AI Data Platform as "powered by Starburst" |
| Certify self-managed ClickHouse on Everpure | Validated tiering of ClickHouse cold parts to on-prem S3, aimed at observability and AI telemetry | ClickHouse is the fastest-growing challenger; telemetry volume is large and sovereign-sensitive | ClickHouse's growth is mainly in its own cloud service |
| Partner with Cloudera and Teradata for hybrid AI | Reference designs for Cloudera's Iceberg lakehouse and Teradata on object storage | Both sell to regulated industries that want data on-prem; a vendor survey reports repatriation[^cloudera-survey] | Both have shrinking or opaque growth; partner value depends on their pipelines |
| Link Data Intelligence to engine catalogs | Push 1touch-derived classification tags into Polaris, Iceberg REST catalogs or Trino policies | Turns storage-side metadata into enforcement in the engines that query it | Catalog vendors are building their own classification ([Ch 8](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)) |

*Figure 31.8 — Partnership options (public information only). SAP's ownership of Dremio is the biggest change: a neutral engine partner has become part of an application vendor with its own cloud and hyperscaler alliances.*

For the broader pattern of storage vendors moving up the stack, see [Ch 45](../06-history-and-future/ch45-storage-moving-up-the-stack.md). For on-prem lakehouse economics, see [Ch 24](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md).

## Conversation playbook

**Three questions for product managers, executives or partners**

1. *To SAP or Dremio:* "Will Dremio remain sold and supported as a standalone, on-prem Iceberg engine for non-SAP data, and on what storage certifications?" *A good answer* names a product line, a support commitment and a partner program, rather than "everything moves into Business Data Cloud."
2. *To Starburst:* "What share of your revenue is self-managed or hybrid versus Galaxy, and how do OEM partners like Dell sit alongside storage partners?" *A good answer* gives a direction and explains channel conflict rules honestly.
3. *To ClickHouse:* "What share of your $250M-plus ARR is observability and AI telemetry, and how much runs self-managed with object-storage tiering?" *A good answer* separates Cloud from self-managed and names the tiering architecture.

**Three questions for engineers or partner architects**

1. "For Trino or Dremio on on-prem S3, what is the bottleneck at scale: GET throughput, LIST and metadata calls, or cache misses?" *Good:* specific numbers on request rates and cache hit ratios, not "it depends."
2. "In ClickHouse, how are cold parts moved to object storage, and what happens to p99 latency when a query touches them?" *Good:* a clear description of storage policies, caching and expected latency.
3. "How does a Palantir action write back to SAP, and how are failures and permissions handled?" *Good:* a description of the transaction boundary and audit trail, not a demo.

**What good answers sound like.** They separate the open-source project from the company, give revenue labels (ARR, run-rate, GAAP), and admit where the platforms now match the challenger. They treat the catalog and the deployment location as the strategic levers, not the engine benchmark.

**Don't say this**

- "DuckDB was acquired by AWS." *AWS bought DuckLabs, the company (completed in September 2026); DuckDB stays MIT-licensed under the independent DuckDB Foundation. Athena on DuckDB is an AWS service in preview, not a change of licence.*
- "ClickHouse makes $15B." *$15B is a press-reported post-money valuation; ARR is above $250M (company-stated).*
- "Trino and Presto are the same project." *They share an origin, but Trino is the creators' fork, renamed in December 2020; Presto continues at the Linux Foundation.*
- "Palantir trades at 59x forward revenue." *About 59x is EV over trailing revenue (2026-12-02); on the FY2026 guide proxy it is ~51x, and on an annualised Q4 guide about 41x.*
- "Teradata is a cloud company now." *Cloud ARR is growing, but most revenue still comes from the on-prem and hybrid installed base.*
- "Dremio is a neutral partner." *Since mid-2026 it is part of SAP.*
- "SAP never disclosed what it paid for Dremio." *SAP's half-year report gives about €0.5B in cash.*
- "Firebolt is an independent challenger." *MongoDB acquired it on 2026-11-16.*
- "Vertica belongs to OpenText." *OpenText sold it to Rocket Software for $150M; the deal completed 2026-05-11.*

## Key terms

- [Ontology](../glossary.md#ontology) — a governed model of business objects, links and actions; Palantir's core abstraction.
- [Write-back](../glossary.md#write-back) — an analytical or AI application changing data in the source system, not just reading it.
- [Digital twin](../glossary.md#digital-twin) — a live software model that mirrors physical or business entities and can act on them.
- [Semantic layer](../glossary.md#semantic-layer) — shared, governed definitions of business metrics and entities.
- [MergeTree](../glossary.md#mergetree) — ClickHouse's core table engine of sorted, immutable parts merged in the background.
- [In-process database](../glossary.md#in-process-database) — a database that runs as a library inside the application, such as DuckDB.
- [Query federation](../glossary.md#query-federation) — querying data across several systems in place, without copying it first.
- [Icehouse](../glossary.md#icehouse) — Starburst's term for a lakehouse built on Trino and Iceberg.
- [Open core](../glossary.md#open-core) — a business model with a free open-source core and paid proprietary features or services.
- [Take-private](../glossary.md#take-private) — the purchase of a listed company, usually by private equity, which then delists it.
- [OEM](../glossary.md#oem) — an arrangement in which one vendor embeds another's product inside its own offering.
- [Hybrid data platform](../glossary.md#hybrid-data-platform) — one data software stack that runs both on-prem and in public clouds.
- [Massively parallel processing](../glossary.md#massively-parallel-processing) — spreading a query across many nodes that each own a slice of data.
- [Apache Arrow](../glossary.md#apache-arrow) — the standard in-memory columnar format, co-created by Dremio.
- [Lakehouse](../glossary.md#lakehouse) — warehouse-grade management and performance on open files in object storage.
- [Data sovereignty](../glossary.md#data-sovereignty) — rules requiring data to stay and be processed within a jurisdiction.

## Sources

[^ch-seriesd]: Bloomberg, "ClickHouse Lands $15 Billion Valuation in AI Database Race," https://bloomberg.com/news/articles/2026-01-16/clickhouse-lands-15-billion-valuation-in-ai-database-race, published 2026-01-16; Business Wire release via Standard-Journal, https://www.standard-journal.com/ap/business/article_fc7656bf-059e-533c-9dae-7646b95fb9eb.html, 2026-01-16; retrieved 2026-11-01 (via `data/private_funding.csv`). Press-reported valuation; $400M Series D led by Dragoneer.
[^ch-seriesc]: Bloomberg, "Khosla-Led Deal Values Data Startup ClickHouse at $6.35 Billion," https://bloomberg.com/news/articles/2025-05-29/khosla-led-deal-values-data-startup-clickhouse-at-6-35-billion, published 2025-05-29; retrieved 2026-11-01 (via `data/private_funding.csv`). Press-reported.
[^ch-arr]: ClickHouse via Business Wire, "ClickHouse Tops $250M ARR and 4,000 Customers…," https://www.businesswire.com/news/home/20260527813115/en/, published 2026-05-27; retrieved 2026-11-01 (via `data/staging/merged/ch23-company_financials.csv` and Ch 23). Company-stated ARR, a lower bound.
[^ch-inc]: ClickHouse via Business Wire, "ClickHouse, Inc. Announces Incorporation, Along With $50M In Series A Funding," https://businesswire.com/news/home/20210920005219/en/, published 2021-09-20; retrieved 2026-11-01 (via Ch 23).
[^ch-history]: ClickHouse documentation, "ClickHouse history," https://clickhouse.com/docs/about-us/history (source: github.com/ClickHouse/clickhouse-docs, docs/about-us/history.md), living document; retrieved 2026-11-01. Yandex Metrica origin and cluster figures are company-stated; the open-sourcing month is not stated there.
[^ch-paper]: R. Schulze, T. Schreiber, I. Yatsishin, R. Dahimene, A. Milovidov, "ClickHouse — Lightning Fast Analytics for Everyone," PVLDB 17(12): 3731–3744, https://www.vldb.org/pvldb/vol17/p3731-schulze.pdf, published 2024; retrieved 2026-11-01.
[^ch-smt]: ClickHouse documentation, "SharedMergeTree," https://clickhouse.com/docs/cloud/reference/shared-merge-tree, n.d.; retrieved 2026-11-01 (via Ch 23).
[^ch-peerdb]: TechCrunch, "Real-time database startup ClickHouse acquires PeerDB to expand its Postgres support," https://techcrunch.com/2024/07/30/real-time-database-startup-clickhouse-acquires-peerdb-to-expand-its-postgres-support, published 2024-07-30; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^ch-hyperdx]: ClickHouse blog, "ClickHouse acquires HyperDX: the future of open-source observability," https://clickhouse.com/blog/clickhouse-acquires-hyperdx-the-future-of-open-source-observability, published 2025-03-13; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^ch-langfuse]: ClickHouse blog, "ClickHouse acquires Langfuse," https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability, published 2026-01-16; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^ceo-check]: Leadership re-checked 2026-12-30: ClickHouse, https://clickhouse.com/company/our-story; MotherDuck, https://motherduck.com/blog/; Starburst, https://www.starburst.io/about/; Firebolt (Benjamin Wagner), MongoDB Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/1441816/000162828026074373/a2026-11x17xblogpost.htm, 2026-11-17, with the 2025 handover from Eldad Farkash to Hemanth Vedagarbha at https://www.prnewswire.com/il/news-releases/firebolt-appoints-hemanth-vedagarbha-to-ceo-as-global-expansion-accelerates-302543592.html; Teradata, Q3 2026 release (see tdc-q3); Cloudera, https://www.cloudera.com/about/leadership.html; Palantir (CEO and Aventura, Florida office), Form 10-Q, https://www.sec.gov/Archives/edgar/data/1321655/000132165526000048/pltr-20260930.htm, filed 2026-11-03, and FY2025 Form 10-K, which lists Denver as the former address; SAP, https://www.sap.com/about/company/leadership.html; IBM, https://newsroom.ibm.com/arvind-krishna.
[^ch-librechat]: ClickHouse, "ClickHouse acquires LibreChat…," https://clickhouse.com/blog/clickhouse-acquires-librechat, published 2025-11-04; ClickHouse, "ClickHouse welcomes RunReveal," https://clickhouse.com/blog/clickHouse-welcomes-runreveal, published 2026-09-01; retrieved 2026-12-30. Terms undisclosed.
[^duck-history]: DuckDB, "DuckDB and Its Ecosystem" (history page), https://duckdb.org/history/ (source: github.com/duckdb/duckdb-web, history.md), living document; retrieved 2026-11-01. Covers 2018 start at CWI, DuckDB 0.1 at SIGMOD 2019, DuckDB Labs spin-off 2021-07-14, DuckDB Foundation 2021, MotherDuck partnership 2022-11, DuckDB 1.0 on 2024-06-03, DuckLake 1.0 on 2026-04-13, DuckLabs rename and >30 staff (2026), AWS announcement 2026-08-26 and DuckDB 2.0 on 2026-10-21. Company-stated.
[^duck-aws-blog]: M. Raasveldt, H. Mühleisen, "DuckLabs to Join AWS, Projects to Remain Open Source," DuckDB blog, https://duckdb.org/2026/08/26/ducklabs-to-join-aws.html (source: github.com/duckdb/duckdb-web, _posts/2026-08-26-ducklabs-to-join-aws.md), published 2026-08-26; retrieved 2026-11-01. States expected effectiveness in early September 2026.
[^aws-duck]: Amazon, "AWS to acquire DuckLabs, the Amsterdam-based company behind DuckDB," https://www.aboutamazon.com/news/company-news/aws-ducklabs, published 2026-08-26; The Register, "AWS buys DuckLabs, the people behind the popular in-process OLAP database," https://www.theregister.com/databases/2026/08/26/aws-buys-ducklabs-the-people-behind-the-popular-in-process-olap-database/5292590, 2026-08-26; retrieved 2026-11-01 (via Ch 23 and integrator note). Terms undisclosed; completion indicated by the AWS News Blog roundup of 2026-08-31 (see ducklabs-close).
[^duck-40k]: DuckDB blog, "Thank You for 40 000 Stars on GitHub," https://duckdb.org/2026/08/05/github-40k-stars.html (source: github.com/duckdb/duckdb-web), published 2026-08-05; retrieved 2026-11-01. Visitor figures are company-stated.
[^duck-200]: DuckDB blog, "Announcing DuckDB 2.0.0 LTS," https://duckdb.org/2026/10/21/announcing-duckdb-200.html (source: github.com/duckdb/duckdb-web), published 2026-10-21; retrieved 2026-11-01.
[^motherduck]: The Register, "MotherDuck funding," https://theregister.com/2023/09/21/motherduck_funding/, published 2023-09-21; retrieved 2026-11-01 (via `data/private_funding.csv`). $52.5M Series B; ~$400M post-money is press-reported.
[^md-redshift]: MotherDuck blog, "Redshift Files: The Hunt for Big Data," https://motherduck.com/blog/redshift-files-hunt-for-big-data/, published 2024-08-07; retrieved 2026-12-30. Vendor analysis.
[^redset]: A. van Renen et al., "Why TPC Is Not Enough: An Analysis of the Amazon Redshift Fleet," PVLDB 17(11), https://vldb.org/pvldb/vol17/p3694-saxena.pdf, published 2024; retrieved 2026-11-01 (via Ch 23).
[^aurora-duck]: AWS documentation, "How Aurora PostgreSQL analytics works," https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-analytics-how-it-works.html, n.d.; retrieved 2026-11-01 (via Ch 23).
[^trino-rename]: M. Traverso, D. Sundstrom, D. Phillips, "We're rebranding PrestoSQL as Trino," Trino blog, https://trino.io/blog/2020/12/27/announcing-trino.html (source: github.com/trinodb/trino.io, _posts/2020-12-27-announcing-trino.md), published 2020-12-27; retrieved 2026-11-01. Presto created at Facebook in 2012; Presto Software Foundation January 2019; Linux Foundation Presto Foundation September 2019.
[^presto-psf]: Trino (Presto Software Foundation), "Presto Software Foundation launch," https://trino.io/blog/2019/01/31/presto-software-foundation-launch.html (source: github.com/trinodb/trino.io), published 2019-01-31; retrieved 2026-11-01. States Presto was released under the Apache License in 2013.
[^starburst-d]: StartupIntros, "Starburst Series D," https://startupintros.com/news/2022-02-01-starburst-series-d, 2022-02; retrieved 2026-11-01 (via `data/private_funding.csv`; aggregator source). ~$3.35B valuation is press-reported and reviewer-confirmed as settled pre-2025 fact; correction staged in `data/staging/review-part-4b-private_funding.csv`.
[^warp]: Starburst, "Announcing the public preview of Warp Speed in Starburst Galaxy," https://www.starburst.io/blog/announcing-warp-speed-starburst-galaxy/, 2023; retrieved 2026-11-01 (via Ch 24). Speedups are vendor claims.
[^starburst-ep]: Everpure, "Technology Alliance Partners: Starburst," https://www.everpuredata.com/la/partners/technology-alliance-partners/starburst.html, n.d.; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^starburst-dremio]: Starburst blog, "Dremio acquired by SAP," https://starburst.io/blog/dremio-acquired-by-sap/, 2026; retrieved 2026-11-01 (listed in `meta/sources.md`; page not re-read this session).
[^dremio-e]: Dremio, "Dremio raises $160M in Series E, doubles valuation to $2 billion," https://www.dremio.com/newsroom/dremio-raises-160m-in-series-e-doubles-valuation-to-2-billion, published 2022-01-25; retrieved 2026-11-01 (via `data/private_funding.csv`). Company-stated.
[^sap-dremio]: Dremio newsroom, "SAP to Acquire Dremio to Unify SAP and Non-SAP Data to Power Agentic AI," https://www.dremio.com/newsroom/sap-to-acquire-dremio-to-unify-sap-and-non-sap-data-to-power-agentic-ai/, published 2026-05-04; CIO.com, https://www.cio.com/article/4166881/sap-to-acquire-data-lakehouse-vendor-dremio.html, 2026-05; Forrester, "SAP is targeting the AI data control plane," https://www.forrester.com/blogs/sap-is-targeting-the-ai-data-control-plane/, 2026-05; retrieved 2026-11-01 (via `meta/research-briefing.md` and `meta/sources.md`). Closed 2026-07-06 per SAP's Half-Year Report 2026 (see sap-h1).
[^dremio-pure]: Dremio partner page, https://www.dremio.com/partners/pure-storage/, n.d.; Pure Storage/Dremio solution brief, https://dremio.com/wp-content/uploads/2024/10/Dremio-Pure-Storage-Solutions-Brief-1.pdf, 2024-10; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^arrow-tlp]: Dremio, "The Origin and History of Apache Arrow," https://www.dremio.com/blog/origin-and-history-of-apache-arrow, n.d. (states top-level announcement 2016-02-17); retrieved 2026-11-01 (via Ch 6).
[^polaris]: Apache Software Foundation, "The Apache Software Foundation graduates two open source projects from incubator," https://news.apache.org/foundation/entry/the-apache-software-foundation-graduates-two-open-source-projects-from-incubator, published 2026-03-05; retrieved 2026-11-01 (via `meta/sources.md`).
[^firebolt]: `data/private_funding.csv`, Firebolt row (Series C, January 2022; ~$100M at ~$1.4B, press-reported), as of 2026-11-01. Reviewer-confirmed as settled pre-2025 fact; primary URL not retrieved; correction staged in `data/staging/review-part-4b-private_funding.csv`.
[^fb-lic]: Firebolt, "About Firebolt" ("Open core"), https://www.firebolt.io/about, and FAQ (Firebolt Core, the free self-hosted edition), https://www.firebolt.io/faq, living documents; Firebolt blog, "Introducing Firebolt Core" (engine then kept closed-source), https://www.firebolt.io/blog/introducing-firebolt-core, published 2025-06-23; retrieved 2026-12-30. Licence text not reviewed.
[^imply-lumi]: Imply via Business Wire, "Imply Launches Imply Lumi: The Industry's First Observability Warehouse," https://www.businesswire.com/news/home/20250908960771/en, published 2025-09-08; retrieved 2026-11-01 (via Ch 23). "First" is the company's claim.
[^startree]: BigDATAwire, "StarTree uncorks $47 million for Pinot," https://www.hpcwire.com/bigdatawire/2022/08/29/startree-uncorks-47-million-for-pinot/, published 2022-08-29; retrieved 2026-11-01 (via `data/private_funding.csv`).
[^druid-paper]: F. Yang et al., "Druid: A Real-time Analytical Data Store," SIGMOD 2014, http://static.druid.io/docs/druid.pdf, published 2014-06; retrieved 2026-11-01 (via Ch 23).
[^palantir-ontology]: Palantir, "Ontology overview," Foundry documentation, https://www.palantir.com/docs/foundry/ontology/overview/, living document; retrieved 2026-11-01 (via Ch 19).
[^comps-pltr]: stockanalysis.com, "Palantir statistics," https://stockanalysis.com/stocks/pltr/statistics/, close 2026-12-02; retrieved 2026-12-03 (via `data/public_comps.csv`). Market cap $442.96B, EV $432.63B, TTM revenue $7.29B (EV/TTM 59.4x), EV/NTM 50.7x on the FY2026 guide midpoint ($8.532B), ~40.8x on the Q4 guide ×4 (estimates), TTM GAAP gross margin 84.7%. Market data. Earlier snapshot (2026-10-30): $442.43B, EV $433.23B, 70.3x EV/TTM.
[^fin-pltr]: stockanalysis.com, Palantir revenue and statistics, https://stockanalysis.com/stocks/pltr/revenue/ and https://stockanalysis.com/stocks/pltr/statistics/, data as of 2026-10-30; retrieved 2026-11-01 (via `data/company_financials.csv`). FY2025 revenue $4.48B and TTM to Q2 2026 $6.16B, GAAP.
[^comps-tdc]: stockanalysis.com, "Teradata statistics," https://stockanalysis.com/stocks/tdc/statistics/, close 2026-12-02; retrieved 2026-12-03 (via `data/public_comps.csv`). Market cap $3.24B, EV $2.90B, TTM revenue $1.67B (1.7x). Earlier snapshot (2026-10-28): $3.19B, EV $2.88B, TTM $1.69B.
[^fin-tdc]: stockanalysis.com, "Teradata revenue," https://stockanalysis.com/stocks/tdc/revenue/, data as of 2026-10-23; retrieved 2026-11-01 (via `data/company_financials.csv`). TTM GAAP revenue.
[^comps-sap]: stockanalysis.com, "SAP statistics," https://stockanalysis.com/stocks/sap/statistics/, close 2026-12-02 ($236.6B market cap; $273.8B on 2026-10-30), retrieved 2026-12-03; SAP SE Form 6-K, Q3 2026 quarterly statement, https://www.sec.gov/Archives/edgar/data/0001000184/000110465926118617/tm2628113d1_ex99-1.htm, published 2026-10-21; retrieved 2026-11-01 (via `data/public_comps.csv`). IFRS figures.
[^comps-ibm]: stockanalysis.com, IBM statistics, https://stockanalysis.com/stocks/ibm/statistics/, close 2026-12-02 ($238.8B market cap), retrieved 2026-12-03; IBM Form 8-K Ex. 99.1 (Q3 2026), https://www.sec.gov/Archives/edgar/data/0000051143/000005114326000093/ibm-20261021xex991.htm, published 2026-10-21; retrieved 2026-11-01 (via `data/public_comps.csv`). GAAP.
[^ibm-confluent]: StockTitan (IBM press release), "IBM completes acquisition of Confluent," https://www.stocktitan.net/news/IBM/ibm-completes-acquisition-of-confluent-making-real-time-data-the-lbuwdbharsqe.html, published 2026-03-17; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^ibm-datastax]: DBTA, "IBM Officially Closes Acquisition of DataStax," https://www.dbta.com/Editorial/News-Flashes/IBM-Officially-Closes-Acquisition-of-DataStax-169711.aspx, published 2025-05; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^wxd]: IBM, "IBM watsonx.data," https://www.ibm.com/products/watsonx-data, living document; retrieved 2026-12-30. Company-stated.
[^ma-sybase]: SAP investor release, "SAP to acquire Sybase," https://www.sap.com/investors/en/financial-news/ad-hoc-news/2010/05/934992.html, published 2010-05-12; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^ma-netezza]: WilmerHale, "Netezza to be acquired for $1.7 billion in cash," https://www.wilmerhale.com/en/insights/news/netezza-to-be-acquired-for-1-7-billion-in-cash-september-22-2010, published 2010-09-22; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^ma-vertica]: TechCrunch, "HP acquires data management and real-time analytics company Vertica," https://techcrunch.com/2011/02/14/hp-acquires-data-management-and-real-time-analytics-company-vertica/, published 2011-02-14; retrieved 2026-11-01 (via `data/ma_deals.csv`; later ownership per CSV notes; OpenText ownership via the Micro Focus purchase, closed January 2023, is settled pre-2025 fact).
[^ma-aster]: Teradata Form 8-K (Aster Data merger agreement), https://www.sec.gov/Archives/edgar/data/0000816761/000119312511054332/d8k.htm, published 2011-03-03; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^ma-hadapt]: BigDATAwire, "Teradata acquires Revelytix, Hadapt," https://bigdatawire.com/2014/07/22/teradata-acquires-revelytix-hadapt, published 2014-07-22; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^ma-thinkbig]: SiliconANGLE, "Teradata buys out the hottest Hadoop consultancy in Silicon Valley," https://siliconangle.com/2014/09/04/teradata-buys-out-the-hottest-hadoop-consultancy-in-silicon-valley/, published 2014-09-04; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^ma-hortonworks]: TechCrunch, "Cloudera and Hortonworks announce $5.2 billion merger," https://techcrunch.com/2018/10/03/cloudera-and-hortonworks-announce-5-2-billion-merger, published 2018-10-03; retrieved 2026-11-01 (via `data/ma_deals.csv`). Combined equity value, not a price paid.
[^ma-mapr]: HPE press release, "HPE advances its intelligent data platform with acquisition of MapR business assets," https://hpe.com/us/en/newsroom/press-release/2019/08/hpe-advances-its-intelligent-data-platform-with-acquisition-of-mapr-business-assets.html, published 2019-08-05; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^ma-cloudera]: `data/ma_deals.csv`, KKR and CD&R take-private of Cloudera ($5.3B, $16/share, announced 2021-06-01, closed 2021-10-08); pre-mid-2025 background knowledge, reviewer-confirmed as settled fact.
[^bladebridge]: Databricks press release, "Databricks acquires BladeBridge technology and talent," https://www.databricks.com/company/newsroom/press-releases/databricks-acquires-bladebridge-technology-and-talent, published 2025-02-05; retrieved 2026-11-01 (via `data/ma_deals.csv`).
[^cloudera-survey]: Virtualization Review, "Cloudera survey: 66 percent repatriated AI workloads from public cloud," https://virtualizationreview.com/articles/2026/08/12/cloudera-survey-66-percent-repatriated-ai-workloads-from-public-cloud.aspx, published 2026-08-12; retrieved 2026-11-01 (via Ch 24). Vendor-commissioned survey.
[^aws-esc]: Amazon press release, "AWS Launches AWS European Sovereign Cloud and Announces Expansion Across Europe," https://press.aboutamazon.com/2026/1/aws-launches-aws-european-sovereign-cloud-and-announces-expansion-across-europe, published 2026-01-14; retrieved 2026-11-01 (via Ch 24).
[^sap-bdc]: SAP News Center, "SAP and Databricks Open a Bold New Era of Data and AI," https://news.sap.com/2025/02/sap-databricks-open-bold-new-era-data-ai/, published 2025-02-13; Databricks blog, "Introducing SAP Databricks" (sold by SAP on Azure, AWS and Google Cloud), https://www.databricks.com/blog/introducing-sap-databricks; SAP, "Breaking Down the SAP BDC Pricing Model" (SAP Databricks listed as OEM, capacity units), https://assets.dm.ux.sap.com/sap-user-groups/pdfs/260416_breaking_down_the_sap_bdc_pricing_model.pdf, dated 2026-04-16; retrieved 2026-12-30. Company-stated.
[^sap-snow]: SAP News, "SAP and Snowflake…" (SAP Snowflake; SAP BDC Connect for Snowflake), https://news.sap.com/2025/11/sap-snowflake-data-enterprise-ai-business-data-fabric/, published 2025-11-04; Business Wire, 2025-11-04; retrieved 2026-11-01 via `meta/verified-facts.md` #12. Planned availability dates are company-stated.
[^sap-ga]: Snowflake Docs, release note "SAP BDC Zerocopy Connector (General availability)" (covers SAP Snowflake and SAP BDC Connect for Snowflake), https://docs.snowflake.com/en/release-notes/2026/other/2026-05-04-Snowflake-SAP-zerocopy-integration, 2026-05-04; Databricks, September 2025 release notes (SAP BDC Connector GA 2025-09-10), https://docs.databricks.com/aws/en/release-notes/product/2025/september; Google Cloud, "SAP and Google Cloud launch BDC Connect for BigQuery," https://cloud.google.com/blog/products/sap-google-cloud/sap-and-google-cloud-launch-bdc-connect-for-bigquery, published 2026-07-27; SAP, Sapphire 2026 innovation guide (Amazon Athena planned H1 2027), https://www.sap.com/topics/events/sapphire/innovation-news-guide-2026, and TechEd 2026 innovation guide (lakehouse capabilities planned Q1 2027), https://www.sap.com/topics/events/teched/innovation-news-guide-2026; heise online (Microsoft Fabric planned for the end of Q1 2027; press-reported), https://www.heise.de/news/SAP-bleibt-Vertragspartner-Databricks-Funktionen-wandern-in-Business-Data-Cloud-11540369.html, published 2026-11-27; retrieved 2026-12-30.
[^everpure-1touch]: World Wide Technology (reposting Pure Storage release), "Pure Storage rebrands to Everpure and announces intent to acquire 1touch," https://www.wwt.com/news/pure-storage-rebrands-to-everpure-and-announces-intent-to-acquire-1touch, published 2026-02-23; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^sap-h1]: SAP SE, Half-Year Report 2026, Form 6-K Ex. 99.2, https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm, published 2026-07-23; retrieved 2026-12-03 (via refresh note r4-product and `data/ma_deals.csv`). IFRS: Dremio closed 2026-07-06, cash consideration about €0.5B; Prior Labs closed 2026-07-16, about €0.4B; Reltio total consideration €1,076M; >€100M combined 2026 non-IFRS operating-profit dilution from Dremio and Prior Labs (company guidance). USD conversion (≈$590M for Dremio) is an estimate at the ECB rate of 1.1770 used in the dataset.
[^sap-teched26]: SAP News, "Advancing SAP Lakehouse and New Data Fabric Innovations in SAP Business Data Cloud," https://news.sap.com/2026/10/sap-lakehouse-new-data-fabric-innovations-sap-bdc-autonomous-enterprise/, published 2026-10-29; retrieved 2026-12-03 (via refresh note r4-product). Company-stated.
[^mdb-10q]: MongoDB, Inc., Form 10-Q for the quarter ended 2026-10-31, Note 12 (subsequent events), https://www.sec.gov/Archives/edgar/data/0001441816/000162828026076464/mdb-20261031.htm, filed 2026-12; retrieved 2026-12-03. Firebolt Analytics Inc. acquired 2026-11-16 for total consideration of approximately $164M in cash, net of approximately $85M cash acquired, subject to adjustments (GAAP disclosure); ~$249M gross and the ratio to the 2022 mark are our arithmetic.
[^mdb-firebolt]: MongoDB blog, "MongoDB acquires Firebolt," https://mongodb.com/company/blog/news/mongodb-acquires-firebolt, published 2026-11-17; Calcalist, https://www.calcalistech.com/ctechnews/article/anq8b3yg3, published 2026-11-17 (price well below the $1.4B 2022 valuation; ~$270M raised; press-reported); `meta/verified-facts.md` item 24; retrieved 2026-12-03.
[^vertica-sale]: OpenText, "OpenText to divest Vertica for US$150 million," https://www.opentext.com/about/press-releases/opentext-to-divest-vertica-for-us150-million, published 2026-02-02 (Form 8-K: https://www.sec.gov/Archives/edgar/data/1002638/000100263826000011/pressreleaseverticadivesti.htm); OpenText, "OpenText completes US$150 million divestiture of Vertica to Rocket Software," https://www.opentext.com/uk/about/press-releases/opentext-completes-us-150-million-divestiture-of-vertica-to-rocket-software, published 2026-05-11; retrieved 2026-12-03. Price disclosed (before taxes, fees and adjustments); ~$80M revenue in OpenText's FY2025 (ended 2025-06-30) company-stated; multiple our arithmetic.
[^athena-duck]: Amazon, "2026 AWS re:Invent News Briefing," https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates, published 2026-11-30 (live-updated); GeekWire, "Amazon's DuckDB bet takes shape as AWS rebuilds Athena data service around the popular database," https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/, published ~2026-12-01; retrieved 2026-12-03. Public preview; speed and cost figures are company claims; 2027 GA and open-sourcing plans company-stated.
[^ducklabs-close]: DuckLabs, company site ("DuckLabs joined Amazon Web Services in September 2026"), https://ducklabs.com/; Amazon.com, Inc., Q3 2026 results, Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm, published 2026-10-29; AWS News Blog, weekly roundup of 2026-08-31 (definitive agreement signed), https://aws.amazon.com/blogs/aws/aws-weekly-roundup-welcome-ducklabs-to-the-team-agentic-resource-discovery-ard-and-more-august-31-2026/; InfoQ, "Amazon acquires DuckLabs," https://www.infoq.com/news/2026/10/amazon-acquires-ducklabs, published 2026-10-17; retrieved 2026-12-30. Exact closing day not disclosed.
[^duck-cal]: DuckDB, "Release calendar," https://duckdb.org/release_calendar, living document; retrieved 2026-12-03 (DuckDB 2.0.1 LTS listed for 2026-11-20; 1.5.x support extended to March 2027).
[^ch-xata]: ClickHouse blog, "ClickHouse Managed Postgres is generally available, and ClickHouse acquires Xata," https://clickhouse.com/blog/managed-postgres-ga-xata-acquisition, published 2026-11-09; Runtime Wire, "ClickHouse acquires Xata and ships Managed Postgres as it builds beyond analytics," https://runtimewire.com/article/clickhouse-acquires-xata-and-ships-managed-postgres-as-it-builds-beyond, ~2026-11-09; retrieved 2026-12-03. Terms undisclosed; GA and preview labels company-stated.
[^ch-aws]: ClickHouse blog, "ClickHouse expands AWS strategic collaboration to scale unified enterprise AI data stack," https://clickhouse.com/blog/clickhouse-expands-aws-strategic-collaboration-scale-unified-enterprise-ai-data-stack, published 2026-11-23; retrieved 2026-12-03. Company-stated framework (>$1.5B over five years), not disclosed committed spend.
[^tdc-q3]: Teradata Corporation, Form 8-K Ex. 99.1, Q3 2026 results, https://www.sec.gov/Archives/edgar/data/0000816761/000162828026071034/tdc09302026exhibit991.htm, published 2026-11-05; retrieved 2026-12-03 (via refresh note r1-public and `data/company_financials.csv`). Revenue GAAP; ARR company-stated KPI; margins non-GAAP; guidance company guidance.
[^tdc-brand]: Teradata, "Introducing the Teradata Autonomous Knowledge Platform," https://www.teradata.com/press-releases/2026/introducing-the-autonomous-knowledge-platform, published 2026-05-07; Teradata, "Teradata Autonomous Knowledge Platform Reaches General Availability Across Cloud and On-Premises," https://www.teradata.com/press-releases/2026/teradata-autonomous-knowledge-platform-availability, published 2026-07-15; product page, https://www.teradata.com/platform/cloud; VantageCloud and AI Factory renames press-reported by IT Leaders (Impress, Japanese), https://it.impress.co.jp/articles/-/29384; retrieved 2026-12-30.
[^tdc-otf]: Teradata, "Open Table Formats," https://www.teradata.com/platform/open-table-formats, living document; retrieved 2026-12-30. Company-stated.
[^tdc-lynrock]: Teradata, Form 8-K on the Cooperation Agreement, https://www.sec.gov/Archives/edgar/data/816761/000162828026007274/tdc-20260210.htm, filed 2026-02-11; Lynrock Lake, Schedule 13D amendments, https://www.sec.gov/Archives/edgar/data/816761/000092189526000319/primary_doc.xml (10.0%, 2026-02-12) and https://www.sec.gov/Archives/edgar/data/816761/000092189526001779/primary_doc.xml (6.6%, 2026-07-08); 2027 nomination window from the 2026 proxy statement, https://www.sec.gov/Archives/edgar/data/816761/000081676126000011/tdc-20260325.htm; retrieved 2026-12-30. The mid-December end of the standstill is our arithmetic from the agreement's terms.
[^pltr-q3]: Palantir Technologies Inc., Form 8-K Ex. 99.1, Q3 2026 results, https://www.sec.gov/Archives/edgar/data/0001321655/000132165526000045/a2026q3ex991pressrelease.htm, published 2026-11-02; retrieved 2026-12-03 (via refresh note r1-public and `data/company_financials.csv`). Revenue and segment revenue GAAP; adjusted operating margin non-GAAP; FY2026 guide company guidance.
[^pltr-iceberg]: Palantir, Foundry documentation, "Iceberg tables," https://www.palantir.com/docs/foundry/data-integration/iceberg-tables, and "Iceberg tables: Overview," https://www.palantir.com/docs/foundry/iceberg/overview, living documents; retrieved 2026-12-30.
[^pltr-10k]: Palantir Technologies Inc., Form 10-K for FY2025 (calendar), https://www.sec.gov/Archives/edgar/data/1321655/000132165526000011/pltr-20251231.htm, filed 2026-02-17; retrieved 2026-12-30. Bootcamps and pilots provided "at no or low cost initially."
[^cloudera-taikun]: Cloudera, "Cloudera Acquires Taikun to Deliver Cloud Experience to Data Anywhere for AI Everywhere," https://www.cloudera.com/about/news-and-blogs/press-releases/2025-08-04-cloudera-acquires-taikun-to-deliver-cloud-experience-to-data-anywhere-for-ai-everywhere.html, published 2025-08-04; retrieved 2026-12-03. Terms undisclosed.
[^cloudera-ma]: Cloudera, "Cloudera Makes Bold Bet on Strategic Acquisition of Verta's Operational AI Platform," https://www.cloudera.com/about/news-and-blogs/press-releases/2024-06-03-cloudera-acquires-verta.html, published 2024-06-03; Cloudera via GlobeNewswire (AAP), "Cloudera to Acquire Octopai's Platform…," https://www.aap.com.au/aapreleases/globenewswire9273697/, published 2024-11-14 (closing then expected by the end of that month); retrieved 2026-12-30. No price in either release.
[^dell-starburst]: Dell Technologies blog, "Two Years In: How Dell and Starburst are Removing the Data Bottleneck for Enterprise AI," https://www.dell.com/en-us/blog/two-years-in-how-dell-and-starburst-are-removing-the-data-bottleneck-for-enterprise-ai/, published 2026 (Dell Technologies World 2026); Starburst blog, "Powered by Starburst: Dell AI Data Platform with NVIDIA," https://starburst.io/blog/starburst-dell-nvidia, 2026; Futurum Group, analysis of Starburst's Enterprise Intelligence Platform (2026-05-28), https://futurumgroup.com/?p=90705; retrieved 2026-12-03. Performance figures and GA timing are vendor claims.
