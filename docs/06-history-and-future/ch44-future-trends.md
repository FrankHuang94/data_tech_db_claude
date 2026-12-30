# 44. Future Trends, 2026–2032
> **Depth:** L2 · **Reading time:** ~22 min · **Last verified:** 2026-12-03 · **Prerequisites:** [Ch 42 — History of databases](ch42-history-of-databases.md), [Ch 43 — The modern data stack](ch43-modern-data-stack.md)

## TL;DR

- **The thesis of this chapter: value is moving up.** Storage bytes and generic compute are becoming cheaper and more interchangeable. Value is moving toward the layers that decide what data *means* and who may use it: catalogs, semantic context, governance and the agents that consume data. Every forecast below is the author's judgment (an **estimate**). Each one is anchored to evidence already sourced in Parts 1–4 and comes with a falsifier.
- **High-likelihood, near-term calls:** agents become the fastest-growing consumers of enterprise data. OLTP, OLAP, vector and search keep converging on Postgres-plus-lakehouse platforms. Iceberg becomes the default storage contract while catalogs capture the rents. Object storage becomes the substrate under almost every engine. Vendors add consumption meters next to seats.
- **Medium-likelihood calls:** GPU-accelerated SQL and ETL become mainstream only for a minority of large jobs. Sovereignty grows, but much of that demand goes to hyperscaler "sovereign clouds" rather than to on-prem.
- **Calls against the consensus:** standalone vector databases will not become a large independent category, and SQL will not disappear. Agents are becoming a major new *writer* of SQL (estimate; no vendor yet discloses the share).
- **What changed in the December 2026 update:** the evidence moved toward the theses, and no likelihood label changed. Every major platform now ships an ontology or semantic-context product (Databricks Genie Ontology GA; Snowflake Business Ontology in private preview; Google semantic models GA). Engine convergence got two new deals (MongoDB–Firebolt, ClickHouse–Xata) and Azure HorizonDB went GA. Consolidation reached security platforms (CrowdStrike–Zscaler, ~$43.9B EV, pending). Databricks announced a $4B round at $236B on 2026-12-16, up from $190B in August, and Snowflake's product revenue growth re-accelerated to 45%.[^genie-ga][^sf-ontology][^gcp-kc][^crwd-zs][^db-dec26][^sf-q3]
- **For Everpure:** the trends with the best odds (object storage as substrate, governed agent access, semantic context at the data layer) line up with the company's public moves: Data Intelligence (1touch, with an MCP interface since October 2026), Data Stream, PureKVA and the OpenSharing connector for the Databricks Storage Ecosystem (private preview). The detailed options analysis is in [Ch 45](ch45-storage-moving-up-the-stack.md).

## Why this matters (business + Everpure lens)

A corporate-development team underwrites the future, not the present. An acquisition closed in 2027 pays back over 2028–2032. A partnership signed today depends on which platforms will still matter then. This chapter turns the mechanisms explained in Parts 1–4 into ten forecasts. Each has a likelihood, a timing window, winners, losers, signposts and a falsifier. Together they form a scorecard the reader can update quarterly instead of a story to believe.

For a storage company moving up the stack, the stakes are concrete. Over the past five years the infrastructure layer has gained database features: conditional writes, managed tables and native vectors in the object store itself ([Ch 24](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)). Meanwhile the platforms above it have started reaching down to govern on-prem data in place.[^storage-eco] The useful question is not whether storage matters. It is which software layers a storage vendor can credibly own, which it should partner for, and which it should leave alone. Each trend below ends with a one-line Everpure implication, written as options a strategy team might evaluate, based on public information.

**How to read the forecasts.** *Likelihood* is the author's subjective probability that the thesis holds by the end of its timing window: High (≥70%), Medium (40–70%), Low (<40%). *Timing* is when the thesis becomes observable in public data: near (2026–27), mid (2028–29) or long (2030–32). All likelihoods and timings are estimates.

## How it works

### The radar: ten trends on one page

```mermaid
quadrantChart
    title Future-trends radar, author estimate as of Dec 2026
    x-axis "Near term 2026-27" --> "Long term 2030-32"
    y-axis "Lower impact x likelihood" --> "Higher impact x likelihood"
    quadrant-1 "Plan for it, arrives later"
    quadrant-2 "Act now"
    quadrant-3 "Watch cheaply"
    quadrant-4 "Option value only"
    T1 Agents as consumers: [0.45, 0.9]
    T2 Engine convergence: [0.35, 0.78]
    T3 Catalogs capture value: [0.2, 0.85]
    T4 GPU data processing: [0.62, 0.42]
    T5 Unstructured queryable: [0.3, 0.7]
    T6 Sovereign data: [0.4, 0.6]
    T7 Semantic control point: [0.5, 0.74]
    T8 Consolidation and IPOs: [0.28, 0.62]
    T9 Consumption pricing: [0.55, 0.66]
    T10 Object storage substrate: [0.22, 0.92]
```

*Figure 44.1 — SV-17, the future-trends radar. The x-axis is when the trend becomes visible in public data (left = 2026–27, right = 2030–32). The y-axis is impact on data-industry economics multiplied by likelihood. The top-left quadrant is where a strategy team should already be acting. All placements are the author's estimates.*

The radar is deliberately crude. It ranks trends by the product of "how much it changes the economics" and "how likely it is", and spreads them by when the evidence becomes decisive. Two trends sit at the top left because the evidence is already strong: object storage as the substrate (T10) and catalogs as the control point (T3). GPU data processing (T4) sits lowest because its impact depends on one unresolved bottleneck, which is I/O.

### Trend 1 — Agents become the primary data consumer

**Thesis.** By 2029, AI agents issue most queries and tool calls against governed enterprise data stores. Humans still set intent, but most traffic is machine-generated.

**Evidence today.** The [Model Context Protocol](../glossary.md#model-context-protocol) (MCP) had more than 97 million monthly SDK downloads and more than 10,000 active servers when Anthropic donated it to the [Agentic AI Foundation](../glossary.md#agentic-ai-foundation) in December 2025 (company-stated).[^mcp-donate] Google made a remote MCP server for BigQuery generally available at Next '26.[^bq-mcp] Databricks positions Unity AI Gateway as governance for agent traffic.[^db-7b] On the write side, Neon said agents provisioned more than 80% of its databases (company-stated, May 2025).[^neon-dbx] The late-2026 disclosures point the same way. AWS said at re:Invent that agent deployments on AgentCore in Q3 2026 were double those of the previous three quarters combined, and Salesforce reported 7.2B "agentic work units" in its Q3 FY2027 (Aug–Oct 2026), both company-stated usage metrics with their own definitions.[^aws-reinvent26][^crm-q3]

**Mechanism.** One human question becomes a chain of dependent calls: schema lookup, metric query, drill-down, retrieval and verification. Agents also run continuously, not during office hours. Even modest adoption therefore multiplies query counts. It also shifts the bottleneck from engine throughput to context and governance. Text-to-SQL accuracy falls from 91.2% on Spider 1.0 to 21.3% on the enterprise-style Spider 2.0 for the same setup,[^spider2] so the winners will be the systems that supply schema, meaning and permissions, not the ones that only execute SQL quickly.

```mermaid
flowchart LR
    U["One business question"] --> A["Agent planner"]
    A --> M["MCP tool calls"]
    M --> C["Catalog: schema and permissions"]
    M --> S["Semantic layer: metric definitions"]
    M --> Q1["SQL query 1"]
    M --> Q2["SQL query 2 to n"]
    M --> R["Vector and document retrieval"]
    C --> G["Governance: identity, row filters, audit, cost caps"]
    S --> G
    Q1 --> G
    Q2 --> G
    R --> G
    G --> E["Engines on open tables in object storage"]
```

*Figure 44.2 — Agent query fan-out. One question becomes many governed calls, and each one passes the identity, policy and cost controls. Query volume rises by a multiple. The value sits in the catalog, the semantic layer and the governance box, not in the engine alone.*

**Call.** Likelihood High. Timing mid (2028–29) for "majority of queries". **Winners:** platforms with a governed catalog and metering (Databricks, Snowflake, hyperscalers), low-latency engines such as ClickHouse ([Ch 23](../03-ai-data-stack/ch23-real-time-analytics-htap.md)), and Postgres-for-agents vendors. **Losers:** seat-priced BI front ends and engines priced for a few expensive queries. **Signposts:** a vendor discloses the agent share of queries or DBUs/credits; Databricks' managed MCP servers reach GA (Snowflake's managed MCP server has been GA since November 2025; Databricks' entered public preview in January 2026, and its Genie One MCP server went GA in September 2026);[^mcp-ga] a first large published agent data-exfiltration incident. **Falsifier:** by the end of 2028, no major platform reports agents as more than a quarter of query volume, or security incidents push enterprises to cap agents at read-only sandboxes. **Everpure implication:** agents create many small, bursty reads and short-lived databases, so the option to evaluate is pairing the storage layer with identity-aware access and audit, rather than competing for the agent front end.

### Trend 2 — OLTP, OLAP, vector and search converge

**Thesis.** Most new applications will run on a small set of unified engines: Postgres with extensions for operational work, a lakehouse for analytics, and a managed bridge between the two on one copy of data. Specialised engines survive at the extremes of scale and latency.

**Evidence today.** The land grab for Postgres priced this thesis in 2025–26. Databricks paid about $1B for Neon (press-reported), and the resulting Lakebase passed a $100M run-rate (company-stated).[^neon-dbx][^db-7b] Snowflake paid $164.5M in cash for Crunchy Data (10-Q disclosure).[^crunchy] Supabase raised at $10.5B post-money (press-reported).[^supabase-f] Microsoft previewed Azure HorizonDB in November 2025 and made it generally available at Ignite in November 2026, alongside a serverless Fabric HorizonDB preview that mirrors into OneLake.[^horizondb][^ignite26] In November 2026 the convergence also ran through M&A in both directions: ClickHouse, an analytics engine, bought the Postgres company Xata as its Managed Postgres reached GA, and MongoDB, an operational database, bought the Firebolt analytics engine.[^ch-xata][^mdb-firebolt] Databricks announced LTAP, which runs Lakebase and the lakehouse on one copy of data, as "coming soon" at DAIS 2026.[^dais26] Earlier HTAP moves include Snowflake Hybrid Tables (GA on AWS, November 2024), pg_duckdb and DuckDB-powered analytics inside Aurora PostgreSQL.[^sf-hybrid][^pgduckdb][^aurora-duck] AWS has since rebuilt Athena on DuckDB (public preview, December 2026).[^athena-duckdb]

```mermaid
flowchart LR
    subgraph OLD["2015-2022: one engine per workload"]
        O1["OLTP database"]
        O2["Warehouse"]
        O3["Vector database"]
        O4["Search cluster"]
        O5["Stream processor"]
    end
    subgraph NEW["2027-2032: unified engines"]
        N1["Postgres plus extensions<br/>vector, columnar, search"]
        N2["Lakehouse engines<br/>SQL, Python, AI functions"]
        N3["Real-time layer<br/>streams and mirroring"]
    end
    S["Open tables on object storage<br/>Iceberg and Delta, one copy"]
    O1 --> N1
    O3 --> N1
    O4 --> N1
    O2 --> N2
    O5 --> N3
    N1 --> S
    N2 --> S
    N3 --> S
```

*Figure 44.3 — Convergence. Five workload-specific engines collapse into three engine families that share one copy of data in open tables on object storage. The extremes (hyperscale OLTP, sub-10 ms analytics) keep specialised engines.*

**Mechanism.** The cost of keeping copies in sync (pipelines, CDC, reconciliation and duplicate governance) rises with every new engine. Agents make it worse, because they need fresh operational state and history in the same reasoning loop. Postgres wins the operational side because its extension model absorbs new data types (pgvector is the archetype) without a new database, and because every model has been trained on a great deal of Postgres SQL.

**Call.** Likelihood High (rechecked December 2026; the new deals strengthen it). Timing near-to-mid. **Winners:** Databricks, Snowflake, hyperscaler Postgres services, Supabase, ClickHouse. **Losers:** single-workload engines without a distribution partner, and integration tooling whose job is moving copies between engines. **Signposts:** LTAP ships GA; Lakebase and Snowflake Postgres run-rate disclosures; MongoDB's growth relative to Postgres services ([Ch 29](../04-company-deep-dives/ch29-operational-database-vendors.md)). **Falsifier:** LTAP slips past 2027 and Lakebase growth stalls, showing that customers prefer best-of-breed engines connected by CDC. **Everpure implication:** convergence concentrates both the transactional and analytical tiers on one storage contract (open tables, WAL tiering to object storage), which favours a vendor certified under both.

### Trend 3 — Open formats commoditise storage; catalogs capture value

**Thesis.** By 2027 Iceberg (with Delta interoperating) is the default storage contract for analytical data, and storage becomes swappable. The [technical catalog](../glossary.md#technical-catalog) becomes the control point, because it holds commit rights, credentials, policy and usage telemetry.

**Evidence today.** Databricks paid a press-reported ~$2B for Tabular, a company with ~$37M of funding.[^tabular] Snowflake donated Polaris, which became an Apache top-level project in early 2026.[^polaris-tlp] AWS built managed Iceberg into S3 itself (S3 Tables, December 2024).[^s3tables] Iceberg v3 arrived across AWS services in December 2025.[^iceberg-v3] DuckLake 1.0 (April 2026) offered a database-backed alternative.[^ducklake] Catalog fees remain tiny: Glue charges $1.00 per 100,000 objects a month above the free tier,[^glue-pricing] and Snowflake plans to bill 0.5 credits per million Horizon Iceberg REST calls.[^horizon-irc] The value lies in control, not in fees. Federation arrived in late 2026: Databricks and Google announced two-way catalog federation between Unity Catalog and Google's lakehouse catalog, and SAP said Business Data Cloud now supports native Iceberg with a universal catalog built on Apache Polaris.[^uc-gcp][^sap-teched]

**Mechanism.** See [Ch 7](../01-data-systems-foundations/ch07-open-table-formats.md) and [Ch 8](../01-data-systems-foundations/ch08-catalogs-and-metastores.md). An open format separates the bytes from the engine, so engines compete for each workload. But every read and write must still ask the catalog for permission and a credential. Whoever runs the catalog sees all traffic, sets policy and is the default place to attach lineage, classification and semantic context.

> **Bridge: standards-essential patents and ISA ownership.** An open table format is like an open instruction set such as RISC-V: nobody collects a royalty on the format, and anyone can build a compliant engine. The catalog is like the holder of standards-essential patents in cellular. Every compliant device must deal with it, and the open interface (the [Iceberg REST catalog](../glossary.md#iceberg-rest-catalog) spec plays the FRAND role) limits, but does not remove, the holder's leverage. Arm earns royalties because it owns the ISA everyone targets. Catalog owners earn the governance and AI workloads attached to the namespace everyone targets.

**Call.** Likelihood High. Timing near. **Winners:** Unity Catalog, Horizon/Polaris, hyperscaler catalogs; neutral catalogs only where multi-platform buyers insist on them. **Losers:** proprietary storage formats, and business catalogs without a place on the read/write path ([Ch 33](../04-company-deep-dives/ch33-governance-catalog-security-companies.md)). **Signposts:** catalog federation between Unity and Polaris; adoption of server-side scan planning; catalog-level pricing; SAP's use of Dremio's catalog after the acquisition (partly answered: SAP's October 2026 TechEd chose a Polaris-based universal catalog).[^sap-dremio][^sap-teched] **Falsifier:** the Iceberg REST spec makes catalogs genuinely swappable, catalog switching becomes routine, and value moves to engines or agents instead. **Everpure implication:** if the bucket is a commodity, the option is table awareness (a REST catalog endpoint, compaction, credential vending) or deep certification under the dominant catalogs, rather than staying a passive bucket.

### Trend 4 — GPU-accelerated data processing goes mainstream (partly)

**Thesis.** By 2029 GPU execution is a standard option in major Spark, Velox/Presto and vector-index services, but it handles a minority of data-processing spend: large joins, ETL at petabyte scale, and index builds.

**Evidence today.** NVIDIA claims speedups of up to ~150x for `cudf.pandas` and ~12x for GPU-native Velox on a DGX B200 (vendor claims).[^cudf-pandas][^velox-gpu] FINRA reported a 14x speedup and 90% cost savings on one Spark workload (customer/vendor-stated).[^finra] An OpenSearch GPU index build fell from about 274 to 29 minutes (project benchmark).[^cuvs] Presto published GPU nightly images in June 2026.[^presto-gpu] NetApp bought DataPelago to put GPU data processing at the storage layer.[^datapelago]

**Mechanism and counter-evidence.** GPUs win when the work is compute-bound and the data fits the device's memory hierarchy. Most queries are small: an analysis of Amazon's Redshift fleet data found only about 0.03% scan more than 10 TB.[^md-redshift][^redset] Many jobs wait on storage and network, not on arithmetic. A GPU fed by a slow object store is an idle GPU.

**Call.** Likelihood Medium. Timing mid. **Winners:** NVIDIA (cuDF/cuVS), clouds with spare GPU capacity, storage with GPU-direct data paths. **Losers:** CPU-only engines on the largest ETL jobs. **Signposts:** a GPU-backed SQL warehouse SKU from a major platform; the GPU share of Spark runtime in Databricks or EMR disclosures; GPU rental prices falling enough to make data processing an off-peak use for inference fleets. **Falsifier:** no major warehouse or lakehouse ships a GA GPU SQL engine by the end of 2028. **Everpure implication:** the bottleneck argument favours storage. Feeding GPUs at line rate is a storage problem, so the option is to be the certified data path (GPUDirect, cuObject) rather than to build engines.[^cuobject]

### Trend 5 — Unstructured data becomes queryable

**Thesis.** By 2028, documents, images and audio are queried with the same SQL and governance as tables. Parsing, embedding and extraction become built-in functions, priced per page or per token.

**Evidence today.** Snowflake's `AI_PARSE_DOCUMENT` handles files of up to 2,000 pages, and Databricks ships `ai_parse_document` (Beta).[^sf-parse][^dbx-parse] Snowflake put generative AI inside SQL with Cortex AISQL (public preview, 2025).[^aisql] Parsing prices are falling: hyperscaler OCR lists at about $1.50 per 1,000 pages, and Reducto's r-1 at about one cent a page for agentic parsing (company-stated).[^textract][^reducto-r1] The commonly cited share of unstructured data is about 90%, but that figure comes from a vendor-sponsored estimate.[^idc-box]

**Mechanism.** Once a model can turn a page into rows and vectors for under a cent, a document is just a table that has not been parsed yet. The hard part moves to [ACL propagation](../glossary.md#acl-propagation) and incremental sync, which require knowing who may see each chunk and keeping indexes current as files change ([Ch 17](../03-ai-data-stack/ch17-unstructured-data-processing.md)).

**Call.** Likelihood High. Timing near-to-mid. **Winners:** data platforms with AI functions; multimodal formats such as [Lance](../glossary.md#lance); content platforms with permission graphs. **Losers:** standalone parsing APIs without distribution, which face [feature absorption](../glossary.md#feature-absorption). **Signposts:** AI-function share of platform consumption; GA of multimodal table types; per-page price declines. **Falsifier:** permission failures (Copilot-style oversharing) make enterprises keep unstructured data out of AI pipelines, or long-context models bypass the data platform entirely. **Everpure implication:** most unstructured bytes already sit on file and object storage, so Data Stream and Data Intelligence give it the data-gravity argument. The option is to be the place permissions and change events originate.[^data-stream]

### Trend 6 — Sovereign and on-prem AI data

**Thesis.** Regulation and AI factories make data locality a buying criterion. Sovereignty is a High-likelihood trend. On-prem *share* gains are only Medium, because hyperscalers are selling sovereignty too.

**Evidence today.** AWS launched its European Sovereign Cloud in January 2026.[^aws-esc] The EU's AI Omnibus moved standalone high-risk AI obligations to 2 December 2027.[^ai-omnibus] EU Data Act cloud-switching charges must fall to zero from 12 January 2027, under a regulation that has applied since 12 September 2025.[^eu-data-act] A vendor-commissioned Cloudera survey found 66% of respondents had repatriated some AI workloads in the past 12 months.[^cloudera-survey] The NVIDIA AI Data Platform reference design underpins storage-vendor offers such as Everpure's Data Stream.[^aidp][^data-stream]

**Mechanism.** GPU clusters are expensive to leave idle, and moving petabytes across a WAN is slow and billed ([Ch 24](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)). Regulators increasingly ask where data and models physically sit and who can be compelled to hand them over. Both forces pull compute to the data.

**Call.** Likelihood Medium (on-prem share), High (sovereignty as a requirement). Timing near-to-mid. **Winners:** sovereign-cloud regions, on-prem lakehouse stacks (Iceberg, Trino/Starburst, Dremio inside SAP), storage vendors in NVIDIA designs. **Losers:** cloud-only platforms without in-region or customer-managed options. **Signposts:** Databricks and Snowflake on-prem and sovereign SKUs; hyperscaler capex shifting to sovereign regions; national AI-factory procurements. **Falsifier:** hyperscaler sovereign regions absorb almost all of the demand and on-prem AI clusters stay confined to labs and neoclouds. **Everpure implication:** the option is to pair on-prem object storage with the governance and catalog connections (OpenSharing, Iceberg REST) that let cloud platforms query it in place.[^everpure-os]

### Trend 7 — Semantic context and data intelligence become the control point

**Thesis.** By 2029 the layer that records what data means (semantic models, ontologies, classification and lineage) is where agent accuracy is won, and it becomes as strategic as the catalog.

**Evidence today.** In data.world's 2023 study, GPT-4 accuracy on enterprise questions rose from 16.7% to 54.2% when the data was given a knowledge-graph representation.[^dw-bench] dbt's 2026 benchmark reports 98–100% for the Semantic Layer versus 84–90% for text-to-SQL (vendor-run).[^dbt-bench] Open Semantic Interchange launched in September 2025 and finalised its specs in January 2026.[^osi-launch][^osi-v1] Microsoft previewed Fabric IQ in 2025 and made parts of it GA in Copilot and Fabric apps at Ignite 2026.[^ignite25][^ignite26] Databricks announced Genie Ontology at DAIS 2026 and made it GA on November 11, 2026; it was renamed Unity Ontology in December.[^dais26][^genie-ga] Snowflake added a Business Ontology to Horizon in private preview (November 2026), and Google made semantic-model support GA in its Knowledge Catalog across BigQuery, Looker, Databricks, Snowflake, dbt and SAP.[^sf-ontology][^gcp-kc] The Open Semantic Interchange specification moved to the Apache Incubator as Apache Ossie in July 2026.[^ossie] Palantir, the ontology vendor, trades at about 51x EV/NTM revenue (FY2026 guide basis, 2026-12-02).[^comps] Data-intelligence assets are expensive: Cyera at $12B (private round, company-stated), Varonis at ~$6.3B (transaction value; ~$5.71B equity value; closed 2026-12-28), Securiti at $1.725B (disclosed), and Everpure's $125.0M for 1touch (GAAP cash consideration).[^cyera-g][^varonis-8k][^securiti][^ep-10q]

**Mechanism.** For this task, frontier models are increasingly interchangeable. Context is not. An agent that knows "net revenue" is defined net of refunds, that a column holds personal data, and that a table is deprecated gives correct answers, and safe ones. Whoever maintains that context is consulted on every agent call.

**Call.** Likelihood Medium-High, unchanged. The November 2026 launches make the thesis look closer to High, but none of them yet bills semantic objects separately or shows an accuracy gain in a third-party benchmark, so we hold the label until one does. Timing near-to-mid. **Winners:** platform semantic layers (metric views, semantic views, Genie Ontology, Business Ontology, Fabric IQ), Palantir, data-security platforms with classification at scale, and the merged Fivetran + dbt. **Losers:** dashboards whose only moat was their semantic model; standalone glossaries. **Signposts:** OSI adoption in shipping products; semantic objects billed separately; M&A for classification assets. **Falsifier:** models reach roughly 80%+ on Spider 2.0-style enterprise benchmarks over raw schemas, making semantic layers optional, or OSI makes semantics so portable that nobody can charge for it. **Everpure implication:** classification and context at the layer that holds every byte is the 1touch thesis. The option is to feed that context into platform catalogs rather than to build a rival semantic layer.

### Trend 8 — Consolidation continues; the IPO window reopens selectively

**Thesis.** Strategic buyers keep absorbing the middle of the stack, and a few scaled independents list between 2027 and 2029.

**Evidence today.** IBM closed Confluent (~$11B) in March 2026, Salesforce closed Informatica (~$8B) in November 2025, Fivetran and dbt Labs merged (combined ARR "approaching $600M", company-stated), SAP bought Dremio (closed July 2026; ~€0.5B cash per its half-year report), AWS bought DuckLabs, and Proofpoint bought Varonis (closed December 2026).[^ibm-cflt][^infa-close][^fivetran-dbt][^sap-dremio][^aws-duck][^varonis-8k] The pace rose in late 2026. CrowdStrike agreed to buy Zscaler in an all-stock deal at ~$43.9B of enterprise value (disclosed, pending), security-platform consolidation at the largest scale in the atlas dataset. MongoDB bought Firebolt, ClickHouse bought Xata, and Replit agreed to absorb Chroma and shut its cloud service, the first exit among the 2022–23 vector-database start-ups.[^crwd-zs][^mdb-firebolt][^ch-xata][^replit-chroma] Databricks closed a round at $190B in August 2026, about 27x its >$7B company-stated run-rate. After press reports of talks at ~$225B and then ~$232B, it announced $4B at a $236B valuation led by TPG on 2026-12-16, about 29.5x a run-rate now above $8B and growing more than 70% (company-stated; multiples are our arithmetic).[^db-7b][^db-talks][^db-dec26] Snowflake's product revenue growth re-accelerated for a fourth straight quarter, to 45% in Q3 FY2027 (Aug–Oct 2026, GAAP), with NRR at 129%, and it traded at 16.6x EV/NTM revenue on 2026-12-02 before the results.[^sf-q3][^comps-sf] PitchBook's analysis put Databricks' operating value nearer $68.7B (estimate).[^ms] ClickHouse ($15B, press-reported; >$250M ARR, company-stated), VAST ($30B, company-stated) and Cyera ($12B) are the next cohort.[^ch-seriesd][^ch-arr][^vast-f][^cyera-g]

| Scenario | Databricks outcome | Consolidation pattern | Signposts that it is happening | Estimated probability (author) |
|---|---|---|---|---|
| **Bull** | Lists in 2027–28 at or above the $236B private mark of December 2026; audited growth ≥50% and gross margin near 80% validate the private mark | IPO re-rates the category; ClickHouse, Fivetran + dbt and Cyera list by 2028; Snowflake re-rates upward | Public S-1 with audited margins; strong lock-up performance; follow-on S-1s | ~25% |
| **Base** | Lists in 2027–28 at roughly $150–230B, below the December 2026 mark; serverless COGS shows margin below 80% | Steady strategic M&A (hyperscalers, SAP, Salesforce, IBM, security platforms); one or two other IPOs | Run-rate growth decelerating toward 50%; margin disclosure in S-1; more tender offers before listing | ~50% |
| **Bear** | Delays past 2028 or lists well below its August 2026 mark ($190B); multiple compresses toward Snowflake's | IPO window shuts; independents sell to strategics at lower multiples; vector and catalog pure plays fold into platforms | Growth below 40%; down-round tenders; AI spending pullback; rising price competition with Fabric and BigQuery | ~25% |

*Figure 44.4 — Databricks IPO and consolidation scenarios. Probabilities and valuation ranges are the author's estimates; the December 2026 update raised the Bull and Base ranges on the press-reported round talks, and the Bull threshold moved again to the $236B announced on 2026-12-16. The probabilities are unchanged. Ghodsi has called 2026 a poor year to list and, in November 2026, said Databricks will go public but not during the current AI volatility (both press-reported). We found no public S-1 as of 2026-12-03. A confidential submission would not be visible.*[^ipo][^db-talks][^db-dec26][^ms]

**Call.** Likelihood High (consolidation; rechecked December 2026 and reinforced by CrowdStrike–Zscaler). For a Databricks IPO by end-2028 the scenarios in Figure 44.4 imply roughly 75% (Bull plus Base), which is High at the low end of the band; the bear case is where the thesis fails. A new private round at a higher mark cuts both ways: it validates the valuation but also reduces the need to list soon. Timing near-to-mid. **Winners:** buyers with distribution (hyperscalers, application giants, security platforms). **Losers:** sub-scale independents in absorbed categories. **Signposts:** a public Databricks S-1; whether the reported round closes, and at what mark; take-private or strategic bids for scaled independents; antitrust review of platform deals, starting with CrowdStrike–Zscaler. **Falsifier:** a wave of independent IPOs at premium multiples with no strategic takeouts, or antitrust blocks on platform acquisitions. **Everpure implication:** targets in classification, catalogs and data movement are being priced by security and application buyers. A storage buyer's edge is integration with the data path, not price.

### Trend 9 — Pricing shifts from seats to consumption and agent outcomes

**Thesis.** By 2030 most incremental data and AI software revenue is metered (credits, DBUs, actions) rather than per seat. True *outcome* pricing (per resolved case) stays a minority, because outcomes are hard to audit.

**Evidence today.** Salesforce launched Agentforce at $2 per conversation (2024) and added Flex Credits at $0.10 per action (2025). Both were still list prices in December 2026, next to flat per-user add-ons, so one vendor now sells three meters at once.[^af-price] Salesforce's market cap fell about 21% year over year and Workday's about 27% (October 2026), while Palantir traded near 70x EV/TTM revenue at the time.[^comps] Data platforms have always metered (Snowflake credits, Databricks DBUs), and catalogs are adding per-call meters.[^horizon-irc] Two late-2026 data points show the meter's side effects. Snowflake cut its FY2027 non-GAAP product gross-margin guide to 73.5% from 74% because AI workloads carry lower margins, and Salesforce stopped disclosing Agentforce and Data 360 ARR in Q3 FY2027 while adding a usage metric, agentic work units.[^sf-q3][^crm-q3]

**Mechanism.** Agents decouple work from headcount. A seat price is an annuity indexed to the customer's employee count. A meter is a toll on volume. Vendors switch to tolls before the seat count shrinks ([Ch 34](../04-company-deep-dives/ch34-application-giants-data-platforms.md)).

**Call.** Likelihood High (consumption), Low-Medium (outcome pricing). Timing mid. **Winners:** consumption-native platforms. **Losers:** seat-heavy BI and application vendors that move slowly. **Signposts:** the share of Agentforce-style revenue in disclosures (Salesforce's Q3 FY2027 move to usage metrics makes this harder to track); hybrid "credit pools" at renewals; finance teams demanding agent cost caps; AI-driven gross-margin dilution at consumption vendors. **Falsifier:** premium seat tiers with bundled AI (the ServiceNow pattern) remain the dominant model through 2029. **Everpure implication:** Evergreen//One already prices storage as a service. An option is to meter the data-intelligence layer per object classified or per governed query, which would align revenue with agent activity.

### Trend 10 — Object storage becomes the universal database substrate

**Thesis.** By 2028, almost every new database, stream and vector index keeps its durable state on S3-compatible object storage, with local flash and memory as caches.

**Evidence today.** S3 gained strong consistency (December 2020), conditional writes (August and November 2024), a low-latency tier (Express One Zone), managed tables (S3 Tables) and native vectors (S3 Vectors, GA December 2025, up to 2B vectors per index, vendor-stated).[^s3-consistency][^s3-cond][^s3-ifmatch][^s3-express][^s3tables][^s3-vectors] Confluent paid $135.1M for WarpStream, a Kafka-compatible engine built on object storage (10-Q disclosure).[^warpstream] NVIDIA Dynamo tiers the [KV cache](../glossary.md#kv-cache) from HBM down to networked storage, and NVIDIA's CMX defines a flash context-memory tier.[^dynamo-kv][^nvidia-cmx] At re:Invent 2026 AWS added a PutRows API that streams rows straight into S3 Iceberg tables and put a DuckDB-based Athena into preview.[^s3t-2026][^athena-duckdb] The counter-evidence is in Apache Kafka itself: version 4.3 (May 2026) shipped without the proposed diskless, object-storage-native topics, so Kafka-on-S3 still means a separate engine such as WarpStream.[^kafka43]

**Mechanism.** Once the store offers [compare-and-swap](../glossary.md#compare-and-swap) semantics, a database can treat it as its log and its disk. Compute becomes stateless and elastic, and the database becomes "metadata plus caches over objects". The same logic now covers inference: KV state that does not fit in HBM spills to flash and object tiers.

**Call.** Likelihood High. Timing near. **Winners:** hyperscaler object stores, S3-compatible platforms that match the full API, cache and tiering layers. **Losers:** shared-nothing engines tied to local disks; block-only storage for analytics. **Signposts:** on-prem S3 stores supporting conditional writes and table/vector APIs; Kafka-on-S3 share of new streaming deployments; KV-cache tiering in inference benchmarks. **Falsifier:** latency-critical OLTP and inference stay on local NVMe, and object storage remains a cold tier. **Everpure implication:** this is the strongest trend for a storage vendor, but only if FlashBlade tracks S3's database-grade features (conditional writes, tables, streaming row ingest, vectors) and KV-tier integrations such as PureKVA, which Everpure said would be available on FlashBlade in October 2026.[^everpure-kva][^ep-dm]

### Value migration: the picture behind all ten trends

```mermaid
flowchart BT
    subgraph L1["Commoditising: falling price per unit"]
        B1["Raw capacity and bytes"]
        B2["Generic compute and engines"]
        B3["File and table formats"]
    end
    subgraph L2["Contested: control points"]
        C1["Catalogs and governance"]
        C2["Semantic context and classification"]
    end
    subgraph L3["Accruing value: where agents meet data"]
        D1["Agent platforms and metering"]
        D2["Applications priced on outcomes"]
    end
    B1 --> B2
    B2 --> B3
    B3 --> C1
    C1 --> C2
    C2 --> D1
    D1 --> D2
```

*Figure 44.5 — Value migration, 2026–2032 (author estimate). As formats open up and object storage commoditises, pricing power moves from bytes and engines toward the catalog, semantic context and agent layers. A storage vendor's path up the stack runs through the middle box.*

> **Bridge: semiconductors.** The AI server shows the same pattern. A decade ago the CPU was the value center of a server bill of materials. In AI systems a growing share of value accrues to the accelerator and its HBM stacks, while the host CPU, chassis and commodity DRAM matter less. Value did not vanish; it moved to the part that defines system performance. In data infrastructure that part is moving from the storage engine to the layer that defines meaning and access. A storage company moving up the stack is like a memory maker that learned to sell HBM: same physics, closer to the binding constraint.

### Things that won't happen (author's contrarian calls)

**Standalone vector databases will not become a large independent category.** Vector search is now a feature of Postgres, MongoDB, Elastic, the platforms and S3 itself.[^s3-vectors] Pinecone's last priced round ($750M post-money) dates from 2023, and Qdrant's 2026 Series B was $50M (press-reported).[^pinecone-b][^qdrant] Expect one or two to survive as specialists, with the rest acquired (estimate). *Falsifier:* a pure-play vector vendor discloses more than $500M ARR by 2030.

**SQL will not end.** Agents write SQL at machine rates, and semantic layers compile to SQL. SQL becomes the machine-to-machine interface, the way machine code persisted after compilers took over most of the writing. *Falsifier:* a major platform's agent traffic moves mostly to a non-SQL query interface.

**The format war will not restart.** Iceberg and Delta now interoperate, and the fight has moved to catalogs. *Falsifier:* a major vendor ships a proprietary format that its engines read materially faster.

**The cloud warehouse will not be repatriated wholesale.** Repatriation is selective: AI training and retrieval data, regulated data and steady-state workloads move. Elastic analytics stays in the cloud. *Falsifier:* by 2029 a major cloud data platform reports a sustained decline in cloud consumption that it attributes to customers moving analytics on-prem, or its customer-managed/on-prem offering takes a material share of new bookings.

## Design choices and trade-offs

| Forecast | Strongest counter-thesis (steelman) | Why we still lean the other way | What would flip us |
|---|---|---|---|
| T1 Agents as primary consumer | Agent pilots stall on accuracy and security, as chatbots did in 2017–2019 | MCP adoption and agent-created databases are already measurable | Agent share flat in vendor disclosures through 2028 |
| T2 Convergence | Best-of-breed engines connected by CDC are cheaper and faster | Copy and governance costs rise with every engine, and agents need one view | LTAP and Lakebase stall |
| T3 Catalogs capture value | Iceberg REST makes catalogs swappable, so they commoditise too | Policy, lineage and context make switching costly even when the API is open | Routine catalog migrations |
| T4 GPU data processing | Most queries are small and I/O-bound | We agree, hence Medium likelihood | GPU SQL becomes default for mid-size jobs |
| T6 Sovereign on-prem | Hyperscaler sovereign regions take the demand | Sovereignty and data gravity favour local AI factories for the largest data sets | On-prem AI clusters stay confined to labs |
| T7 Semantic control point | Models learn schemas directly; semantics become optional | Enterprise benchmarks still show large context gaps | Raw-schema accuracy above ~80% on Spider 2.0 |
| T9 Outcome pricing | Buyers reject unpredictable meters | Consumption is already the data-platform norm | Seat-plus-AI bundles dominate renewals |

*Figure 44.6 — Each forecast against its best counter-argument. The right-hand column is the falsifier to monitor.*

## Who's who

| Trend | Likelihood | Timing | Likely winners | Likely losers | Key signposts |
|---|---|---|---|---|---|
| T1 Agents as primary consumer | High | Mid | Governed platforms, ClickHouse, Postgres-for-agents | Seat-priced BI, slow engines | Agent share of queries; Databricks managed MCP GA |
| T2 Engine convergence | High | Near–mid | Databricks, Snowflake, Supabase, ClickHouse, hyperscaler Postgres | Single-workload engines | LTAP GA; Lakebase run-rate; Firebolt inside MongoDB |
| T3 Catalogs capture value | High | Near | Unity, Horizon/Polaris, hyperscaler catalogs | Proprietary formats; off-path catalogs | Catalog federation and pricing |
| T4 GPU data processing | Medium | Mid | NVIDIA, GPU clouds, GPU-direct storage | CPU-only ETL at the largest scale | GA GPU SQL SKUs |
| T5 Unstructured queryable | High | Near–mid | Platforms with AI functions, Lance, content platforms | Standalone parsing APIs | AI-function consumption share |
| T6 Sovereign data | Medium–High | Near–mid | Sovereign regions, on-prem lakehouse, NVIDIA-design storage | Cloud-only platforms | Sovereign SKUs; AI-factory deals |
| T7 Semantic control point | Medium–High | Near–mid | Platform semantic layers, Palantir, DSPM leaders | Dashboard-only BI | OSI in products; classification M&A |
| T8 Consolidation and IPOs | High / High (low end, ~75%) | Near–mid | Strategic acquirers, security platforms | Sub-scale independents | Databricks S-1; take-outs |
| T9 Consumption pricing | High / Low–Medium | Mid | Consumption-native vendors | Seat-heavy apps | Credit pools at renewal |
| T10 Object storage substrate | High | Near | S3 and full-API S3-compatible stores | Local-disk shared-nothing | Conditional-write and vector APIs on-prem |

*Figure 44.7 — The trend table: likelihood, timing, winners, losers and signposts in one view (author estimates). Company-level detail is in [Part 4](../04-company-deep-dives/ch25-databricks.md).*

## History and trajectory

```mermaid
timeline
    title Evidence trail behind the forecasts
    2020 : S3 strong consistency
    2024 : Databricks buys Tabular : S3 conditional writes : S3 Tables launch : MCP launched
    2025 : Databricks buys Neon : Snowflake buys Crunchy Data : OSI launched : MCP donated to AAIF : S3 Vectors GA
    2026 : Polaris becomes top-level project : IBM closes Confluent : Fivetran and dbt close merger : Databricks at 236 billion : AWS buys DuckLabs : Proofpoint buys Varonis : MongoDB buys Firebolt : CrowdStrike to buy Zscaler
```

*Figure 44.8 — The forecasts extrapolate a dated trail. Between 2024 and 2026 the industry bought formats, then Postgres, then context, while the object store gained database features underneath.*[^mcp-launch][^tabular][^s3-cond][^s3tables][^neon-dbx][^crunchy][^osi-launch][^mcp-donate][^s3-vectors][^polaris-tlp][^ibm-cflt][^fivetran-dbt][^db-7b][^aws-duck][^varonis-8k][^mdb-firebolt][^crwd-zs]

The long arc in [Ch 42](ch42-history-of-databases.md) is one of separation followed by rebundling. Storage separated from compute (Snowflake, 2012–2016), formats separated from engines (Iceberg and Delta, 2017–2024), and the modern data stack unbundled into dozens of tools before consolidating ([Ch 43](ch43-modern-data-stack.md)). The 2026–2032 phase is a rebundling around control points: whoever owns the catalog and the context rebuilds the suite on top of open storage.

## Numbers that matter

| Metric | Value | Basis | Source / date |
|---|---|---|---|
| MCP monthly SDK downloads / active servers | >97M / >10,000 | Company-stated | Anthropic, 2025-12-09[^mcp-donate] |
| Text-to-SQL accuracy, Spider 1.0 vs Spider 2.0 | 91.2% vs 21.3% | Academic paper | Lei et al., 2025-03[^spider2] |
| Neon databases created by agents | >80% | Company-stated | 2025-05[^neon-dbx] |
| Databricks run-rate and growth | >$8B, >70% YoY (fiscal Q3, Aug–Oct 2026); >$7B, >80% in Q2 | Company-stated run-rate, unaudited | Databricks, 2026-12-16[^db-dec26][^db-7b] |
| Databricks valuation | $236B (~29.5x run-rate) | Latest private mark, company-stated; pre- or post-money not stated; multiple is an estimate | Databricks, 2026-12-16[^db-dec26] |
| Databricks August 2026 round | $190B post-money (~27x run-rate then) | Company-stated; multiple is an estimate | Databricks, 2026-08-13[^db-7b] |
| Snowflake EV/NTM revenue | 16.6x (16.9x on 2026-10-30) | Market data; NTM from guidance; pre-results close | `public_comps.csv`, 2026-12-02[^comps-sf] |
| Snowflake product revenue growth, Q3 FY2027 | +45% ($1.68B; fourth straight acceleration); NRR 129% | GAAP; NRR company-stated | Snowflake 8-K, 2026-12-02[^sf-q3] |
| CrowdStrike–Zscaler | ~$43.9B EV, all-stock | Disclosed, pending | 8-K, 2026-11-23[^crwd-zs] |
| Lakebase run-rate | >$100M | Company-stated run-rate | Databricks, 2026-08-13[^db-7b] |
| Supabase valuation | $10.5B post-money | Press-reported | Orrick, 2026-06[^supabase-f] |
| Databricks–Tabular | ~$2B | Press-reported | TechCrunch, 2024-08-14[^tabular] |
| S3 Vectors scale | 2B vectors per index | Vendor-stated | AWS, 2025-12[^s3-vectors] |
| Redshift queries scanning >10 TB | ~0.03% | Vendor analysis of public dataset | MotherDuck / PVLDB 2024[^md-redshift][^redset] |
| AI workloads repatriated (12 months) | 66% of respondents | Vendor-commissioned survey | Cloudera, 2026-08[^cloudera-survey] |
| Enterprise SQL accuracy, raw vs knowledge graph | 16.7% → 54.2% | Preprint (vendor authors) | data.world, 2023-11[^dw-bench] |
| IBM–Confluent | ~$11B | Disclosed | IBM, closed 2026-03-17[^ibm-cflt] |
| Cyera valuation | $12B post-money ("over $12B" after a $400M extension, Sep 2026) | Company-stated | Cyera, 2026-06; Goldman Sachs, 2026-09-22[^cyera-g] |
| Everpure–1touch | $125.0M cash | GAAP disclosure (10-Q) | Everpure 10-Q, 2026-06[^ep-10q] |
| Agentforce unit price | $2 per conversation or $0.10 per action | Company list prices | Salesforce price page, checked 2026-12-30[^af-price] |

*Figure 44.9 — Numbers that matter: the evidence points behind the forecasts. Run-rates are company-stated; private marks are not public enterprise values; survey and benchmark figures are vendor-sponsored unless stated.*

## Storage bridge

> **Storage bridge.** Six of the ten trends (T2, T3, T5, T6, T7, T10) raise the strategic value of the layer that holds the bytes, but only if that layer exposes database-grade semantics (conditional writes, table and vector APIs, change events, permission metadata) and plugs into the catalogs and semantic layers above it. The risk runs the other way too: S3 Tables and S3 Vectors show a hyperscaler can absorb table and vector features into the store itself. Options a strategy team might evaluate, based on public information, are developed in [Ch 45](ch45-storage-moving-up-the-stack.md). See the companion *Everpure Tech Atlas* for protocol and performance detail.

## Conversation playbook

**Questions for a PM**

1. "What share of your queries, or of your credits/DBUs, comes from agents today, and how do you measure it?"
2. "If a customer moves its Iceberg tables to another catalog, what do they lose: policy, lineage, semantic definitions or usage history?"
3. "Which of your meters will grow if your customers' headcount shrinks?"

**Questions for an engineer**

1. "Which S3 features does your engine require: conditional writes, strong consistency, a low-latency tier? Does it run on an S3-compatible on-prem store?"
2. "For a GPU-accelerated job, where is the bottleneck after the switch: compute, PCIe, network or storage?"
3. "How does a permission change on a source file reach the chunks and vectors derived from it, and how long does that take?"

**What good answers sound like.** They give measured shares rather than adjectives ("agents are 18% of query count and growing 4 points a quarter"), name the specific API primitive ("put-if-absent on the commit file"), and separate company-stated run-rates from audited revenue. Strong answers also volunteer what would prove them wrong.

**Don't say this**

- "Vector databases are the next big database category." Vector search became a feature; the independents raise small rounds.
- "Open formats mean no lock-in." Lock-in moved to the catalog and its policies.
- "GPUs will replace CPUs for SQL." Most queries are small and I/O-bound.
- "Databricks is worth $236B, so its IPO will price there." A preferred-stock private mark is not a public enterprise value, and the release does not say whether $236B is pre- or post-money.
- "Sovereignty means on-prem." Hyperscalers sell sovereign regions too.

## Going deeper

- Read the falsifiers, not the theses: build a quarterly tracker with one row per signpost in Figure 44.7.
- Spider 2.0 (Lei et al.) for the gap between benchmark and enterprise text-to-SQL.[^spider2]
- The Redset paper on real query-size distributions.[^redset]
- The Iceberg REST catalog spec and the OSI specs, which define the two contested interfaces.[^osi-v1]
- PitchBook's Databricks valuation analysis, for a sceptical bear case.[^ms]

## Key terms

- [Model Context Protocol](../glossary.md#model-context-protocol) — the open standard for connecting AI agents to tools and data.
- [Agentic AI Foundation](../glossary.md#agentic-ai-foundation) — the Linux Foundation fund that now stewards MCP.
- [Technical catalog](../glossary.md#technical-catalog) — the service that maps table names to metadata and controls commits, credentials and policy.
- [Iceberg REST catalog](../glossary.md#iceberg-rest-catalog) — the vendor-neutral HTTP API for Iceberg catalogs.
- [Semantic layer](../glossary.md#semantic-layer) — governed business definitions compiled into SQL.
- [Feature absorption](../glossary.md#feature-absorption) — when a platform adds a startup's product as a feature.
- [Compare-and-swap](../glossary.md#compare-and-swap) — an atomic update that succeeds only if the current value matches the expected one.
- [KV cache](../glossary.md#kv-cache) — stored attention keys and values for tokens already processed.
- [ACL propagation](../glossary.md#acl-propagation) — carrying source-file permissions through to derived chunks and vectors.
- [Lance](../glossary.md#lance) — an open columnar format and table spec for multimodal AI data.
- [Value migration](../glossary.md#value-migration) — the shift of profit pools from one layer of a value chain to another.
- [Signpost](../glossary.md#signpost) — an observable event that confirms or weakens a forecast.
- [Falsifier](../glossary.md#falsifier) — a stated outcome that would prove a forecast wrong.
- [Consumption-based pricing](../glossary.md#consumption-based-pricing) — charging per unit of usage (credits, DBUs, actions) rather than per seat.
- [Outcome-based pricing](../glossary.md#outcome-based-pricing) — charging per completed business result, such as a resolved case.
- [AI factory](../glossary.md#ai-factory) — a dedicated GPU cluster with its data and networking, built to produce AI output at scale.

## Sources

[^storage-eco]: Databricks blog, "Announcing the Databricks Storage Ecosystem: Governing the Enterprise Data Estate Wherever It Lives," https://www.databricks.com/blog/announcing-databricks-storage-ecosystem-governing-enterprise-data-estate-wherever-it-lives, published 2026-06-10; retrieved 2026-11-01 (as cited in Ch 25).
[^everpure-os]: Everpure blog, "Everpure OpenSharing Connector," https://blog.everpuredata.com/products/everpure-opensharing-connector/, published 2026-06; retrieved 2026-11-01. Vendor-stated; private preview from 2026-06-09 (as cited in Ch 25).
[^mcp-launch]: Anthropic, "Introducing the Model Context Protocol," https://www.anthropic.com/news/model-context-protocol, published 2024-11-25; retrieved 2026-11-01 (as cited in Ch 22; not re-fetched).
[^mcp-donate]: Anthropic, "Donating the Model Context Protocol and establishing the Agentic AI Foundation," https://anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation, published 2025-12-09; retrieved 2026-11-01. Company-stated download and server counts (as cited in Ch 22).
[^bq-mcp]: G-gen (Google Cloud partner), "Next '26 What's new in BigQuery," https://blog.g-gen.co.jp/entry/next-26-whats-new-in-bigquery, published 2026-04; retrieved 2026-11-01. Secondary source, in Japanese (via `meta/research-briefing.md`).
[^db-7b]: Databricks, "Databricks Grows >80% YoY, Surpasses $7B Revenue Run-Rate, Scales Lakebase, Genie and Unity AI Gateway," https://www.databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales, published 2026-08-13; retrieved 2026-11-01. Company-stated run-rate, unaudited; ~27x multiple is an estimate ($190B ÷ $7B) as computed in Ch 25.
[^neon-dbx]: TechRepublic, "Databricks to Acquire Neon in $1 Billion Deal to Boost AI-Driven Databases," https://www.techrepublic.com/article/news-databricks-neon-acquisition/, published 2025-05; Constellation Research, "Databricks acquires Neon, sees Postgres scaling key to agentic AI," https://www.constellationr.com/insights/news/databricks-acquires-neon-sees-postgres-scaling-key-agentic-ai, published 2025-05; retrieved 2026-11-01. Price press-reported; >80% figure company-stated.
[^spider2]: Fangyu Lei et al., "Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows," ICLR 2025, arXiv:2411.07763v2, https://arxiv.org/abs/2411.07763v2, published 2025-03-17; retrieved 2026-11-01.
[^crunchy]: Snowflake Inc., Form 10-Q for the quarter ended 2025-10-31 (Crunchy Data cash consideration $164.5M), https://www.sec.gov/Archives/edgar/data/1640147/000164014725000211/snow-20251031.htm, published 2025-12; retrieved 2026-11-01 (via `data/ma_deals.csv`; ~$250M press-reported figure superseded).
[^supabase-f]: Orrick, "Supabase Raises $500 Million at $10.5 Billion Valuation to Accelerate Lead in Agentic Infrastructure," https://www.orrick.com/en/News/2026/06/Supabase-Raises-500-Million-at-10-5-Billion-Valuation-to-Accelerate-Lead-in-Agentic-Infrastructure, published 2026-06; retrieved 2026-11-01. Press-reported.
[^horizondb]: Microsoft Tech Community, "Announcing Azure HorizonDB," https://techcommunity.microsoft.com/blog/adforpostgresql/-/4469710, published 2025-11; retrieved 2026-11-01. Preview at announcement; GA at Ignite 2026 per the Ignite 2026 Book of News.
[^dais26]: Flexera, "Databricks Data + AI Summit 2026 recap: Genie One, LTAP, Lakehouse RT and every major launch," https://www.flexera.com/blog/perspectives/databricks-data-ai-summit-2026-recap-genie-one-ltap-lakehouse-rt-and-every-major-launche/, published 2026-06; retrieved 2026-11-01. Secondary recap; product statuses per recap.
[^sf-hybrid]: Snowflake press release, "Snowflake's Unistore Unifies Transactional and Analytical Data with the General Availability of Hybrid Tables," https://www.businesswire.com/news/home/20241112313046/en/, published 2024-11-12; retrieved 2026-11-01.
[^pgduckdb]: BigDATAwire, "MotherDuck Launches Beta Extension to Enhance PostgreSQL with DuckDB Analytics," https://www.hpcwire.com/bigdatawire/2024/10/28/motherduck-launches-beta-extension-to-enhance-postgresql-with-duckdb-analytics/, published 2024-10-28; retrieved 2026-11-01.
[^aurora-duck]: AWS documentation, "How Aurora PostgreSQL analytics works," https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-analytics-how-it-works.html, n.d.; SiliconANGLE, https://siliconangle.com/?p=848849, published 2026-09-30; retrieved 2026-11-01 (as cited in Ch 23).
[^tabular]: TechCrunch, "Databricks reportedly paid $2 billion in Tabular acquisition," https://techcrunch.com/2024/08/14/databricks-reportedly-paid-2-billion-in-tabular-acquisition, published 2024-08-14; retrieved 2026-11-01. Press-reported; Tabular's ~$37M funding per `data/ma_deals.csv` and Ch 7.
[^polaris-tlp]: Apache Polaris blog, "Apache Polaris graduates to top-level project," https://polaris.apache.org/blog/2026/02/19/apache-polaris-graduates-to-top-level-project/, published 2026-02-19; ASF announcement, https://news.apache.org/foundation/entry/the-apache-software-foundation-graduates-two-open-source-projects-from-incubator, published 2026-03-05; retrieved 2026-11-01.
[^s3tables]: AWS News Blog, "New Amazon S3 Tables: Storage optimized for analytics workloads," https://aws.amazon.com/blogs/aws/new-amazon-s3-tables-storage-optimized-for-analytics-workloads/, published 2024-12-03; retrieved 2026-11-01.
[^iceberg-v3]: AWS Big Data Blog, "AWS analytics at re:Invent 2025: unifying data, AI and governance at scale," https://aws.amazon.com/blogs/big-data/aws-analytics-at-reinvent-2025-unifying-data-ai-and-governance-at-scale, published 2025-12; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^ducklake]: DuckDB blog, "DuckLake 1.0," https://duckdb.org/2026/04/13/ducklake-10.html, published 2026-04-13; retrieved 2026-11-01.
[^glue-pricing]: AWS, "AWS Glue pricing," https://aws.amazon.com/glue/pricing/, list-price page, n.d.; retrieved 2026-11-01.
[^horizon-irc]: Snowflake documentation, "Access Apache Iceberg tables with an external engine through Snowflake Horizon Catalog," https://docs.snowflake.com/en/user-guide/tables-iceberg-access-using-external-query-engine-snowflake-horizon, n.d.; retrieved 2026-11-01. Planned 2026 billing; list price, subject to change.
[^sap-dremio]: Dremio newsroom, "SAP to Acquire Dremio to Unify SAP and Non-SAP Data to Power Agentic AI," https://www.dremio.com/newsroom/sap-to-acquire-dremio-to-unify-sap-and-non-sap-data-to-power-agentic-ai/, published 2026-05-04; retrieved 2026-11-01. Terms undisclosed at announcement. Closed 2026-07-06 per SAP News, "SAP Completes Dremio Acquisition," https://news.sap.com/2026/07/sap-completes-dremio-acquisition/; cash consideration ≈ €0.5B per SAP's Half-Year Report 2026 (6-K Ex. 99.2, https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm, published 2026-07-23); retrieved 2026-12-03.
[^cudf-pandas]: NVIDIA Technical Blog, "RAPIDS cuDF Accelerates pandas Nearly 150x with Zero Code Changes," https://developer.nvidia.com/blog/rapids-cudf-accelerates-pandas-nearly-150x-with-zero-code-changes, published 2023-11; retrieved 2026-11-01. Vendor benchmark.
[^velox-gpu]: NVIDIA Technical Blog, "Accelerating Large-Scale Data Analytics with GPU-Native Velox and NVIDIA cuDF," https://developer.nvidia.com/blog/accelerating-large-scale-data-analytics-with-gpu-native-velox-and-nvidia-cudf, published 2025; retrieved 2026-11-01. Vendor claim.
[^finra]: DEV Community summary of AWS re:Invent 2025 session AIM279, "FINRA: accelerate massive data processing with NVIDIA on AWS EMR," https://dev.to/kazuya_dev/aws-reinvent-2025-finra-accelerate-massive-data-processing-with-nvidia-on-aws-emr-aim279-4cae, published 2025-12; retrieved 2026-11-01. Secondary summary; single workload.
[^cuvs]: OpenSearch, "GPU-accelerated vector search in OpenSearch: A new frontier," https://opensearch.org/blog/gpu-accelerated-vector-search-opensearch-new-frontier, published 2025; retrieved 2026-11-01. Project benchmark (10M × 768-d).
[^presto-gpu]: Presto Foundation blog, "GPU-Accelerated Presto C++ is Here: Nightly Images for NVIDIA GPUs," https://prestodb.io/blog/2026/06/24/gpu-accelerated-presto-c/, published 2026-06-24; retrieved 2026-11-01.
[^datapelago]: NetApp press release, "NetApp Acquires DataPelago, Making Data AI-Ready at the Infrastructure Layer," https://www.netapp.com/en/newsroom/press-releases/news-rel-20260716-210092/, published 2026-07-16; retrieved 2026-11-01. Terms undisclosed.
[^md-redshift]: MotherDuck blog, "Redshift Files: The Hunt for Big Data," https://motherduck.com/blog/redshift-files-hunt-for-big-data/, published 2024-08-07; retrieved 2026-12-30. Vendor analysis of public data.
[^redset]: A. van Renen et al., "Why TPC Is Not Enough: An Analysis of the Amazon Redshift Fleet," PVLDB 17(11), https://vldb.org/pvldb/vol17/p3694-saxena.pdf, published 2024; retrieved 2026-11-01.
[^cuobject]: NVIDIA, "NVIDIA cuObject: Accelerated CUDA libraries for Object Storage," https://docs.nvidia.com/gpudirect-storage/cuobject/index.html, dated 2026-01-12; retrieved 2026-11-01.
[^sf-parse]: Snowflake documentation, "AI_PARSE_DOCUMENT increased page limit to 2,000 pages," https://docs.snowflake.com/release-notes/2026/other/2026-04-30-ai-parse-document-2000-pages, published 2026-04-30; retrieved 2026-11-01.
[^dbx-parse]: Databricks documentation, "ai_parse_document function" (Beta), https://docs.databricks.com/aws/sql/language-manual/functions/ai_parse_document, living document; Databricks blog, "From PDFs to Production," https://www.databricks.com/blog/pdfs-production-announcing-state-art-document-intelligence-databricks-article, published 2025-11; retrieved 2026-11-01.
[^aisql]: Constellation Research, "Snowflake Summit 2025: Everything you need to know," https://www.constellationr.com/insights/news/snowflake-summit-2025-everything-you-need-know, published 2025-06; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^textract]: AWS, "Amazon Textract pricing," https://aws.amazon.com/textract/pricing/, living document; retrieved 2026-11-01. List price; varies by region (as cited in Ch 17).
[^reducto-r1]: Reducto, "Introducing r-1," https://reducto.ai/blog/parse-r-1-model, published 2026-09-01; retrieved 2026-12-30. Company-stated.
[^idc-box]: IDC (sponsored by Box), "Untapped Value: What Every Executive Needs to Know About Unstructured Data," IDC #US51128223, https://bitpipe.computerweekly.com/resource/1706846435_778, published 2023-08; retrieved 2026-11-01. Vendor-sponsored estimate.
[^data-stream]: Everpure via PR Newswire, "Everpure Unveils Data-Primacy Architecture for the AI Era," https://www.prnewswire.com/news-releases/everpure-unveils-data-primacy-architecture-for-the-ai-era-302803097.html, published 2026-06-17; Everpure newsroom, https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-data-stream.html, 2026-06-17; retrieved 2026-11-01.
[^aws-esc]: Amazon press release, "AWS Launches AWS European Sovereign Cloud and Announces Expansion Across Europe," https://press.aboutamazon.com/2026/1/aws-launches-aws-european-sovereign-cloud-and-announces-expansion-across-europe, published 2026-01-14; retrieved 2026-11-01.
[^ai-omnibus]: Council of the EU, "Artificial intelligence: Council and Parliament agree to simplify and streamline rules," https://www.consilium.europa.eu/en/press/press-releases/2026/05/07/artificial-intelligence-council-and-parliament-agree-to-simplify-and-streamline-rules/, published 2026-05-07; Future of Privacy Forum, "The AI Act implementation timeline: What changes under the AI Omnibus?," https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus/, 2026; retrieved 2026-11-01. Regulation (EU) 2026/1744 in force 2026-07-27 per `meta/research-briefing.md`.
[^eu-data-act]: Regulation (EU) 2023/2854 (Data Act), *Official Journal of the EU*, https://eur-lex.europa.eu/eli/reg/2023/2854/oj, published 2023-12-22 (Art. 29: switching charges abolished from 2027-01-12; Art. 50: applies from 2025-09-12); `meta/research-briefing.md`, section F; retrieved 2026-11-01 (canonical citation, not live-fetched; dates are settled law, reviewer-resolved 2026-11-01).
[^cloudera-survey]: Virtualization Review, "Cloudera survey: 66 percent repatriated AI workloads from public cloud," https://virtualizationreview.com/articles/2026/08/12/cloudera-survey-66-percent-repatriated-ai-workloads-from-public-cloud.aspx, published 2026-08-12; retrieved 2026-11-01. Vendor-commissioned survey.
[^aidp]: StorageNewsletter, "NVIDIA GTC 2025: Pure Storage Integrates NVIDIA AI Data Platform into FlashBlade," https://www.storagenewsletter.com/2025/03/19/nvidia-gtc-2025-pure-storage-integrates-nvidia-ai-data-platform-into-flashblade/, published 2025-03-19; retrieved 2026-11-01.
[^dw-bench]: Juan Sequeda, Dean Allemang, Bryon Jacob (data.world), "A Benchmark to Understand the Role of Knowledge Graphs on Large Language Model's Accuracy for Question Answering on Enterprise SQL Databases," arXiv:2311.07509, https://arxiv.org/abs/2311.07509, published 2023-11-13; retrieved 2026-11-01.
[^dbt-bench]: dbt Labs, "Semantic Layer vs. Text-to-SQL: 2026 benchmark update," https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026, published 2026-04; retrieved 2026-11-01. Vendor-run; 11 questions × 20 runs.
[^osi-launch]: Snowflake press release, "Snowflake, Salesforce, dbt Labs, and More, Revolutionize Data Readiness for AI with Open Semantic Interchange Initiative," https://snowflake.com/en/news/press-releases/snowflake-salesforce-dbt-labs-and-more-revolutionize-data-readiness-for-ai-with-open-semantic-interchange-initiative, published 2025-09-23; retrieved 2026-11-01.
[^osi-v1]: Snowflake blog, "Open Semantic Interchange's specs finalized," https://www.snowflake.com/en/blog/open-semantic-interchanges-specs-finalized/, published 2026-01-27; dbt Labs, "The OSI spec updates," https://www.getdbt.com/blog/the-osi-spec-updates, published 2026-01-29; retrieved 2026-11-01. Databricks joined OSI in January 2026 per `meta/research-briefing.md`.
[^ignite25]: Microsoft Azure blog, "Azure at Microsoft Ignite 2025: all the intelligent cloud news explained," https://azure.microsoft.com/en-us/blog/azure-at-microsoft-ignite-2025-all-the-intelligent-cloud-news-explained/, published 2025-11; retrieved 2026-11-01. Fabric IQ in preview.
[^comps]: AI Data Atlas dataset `data/public_comps.csv`: Palantir EV/NTM revenue 50.7x (FY2026 calendar-year guide midpoint $8.532B as NTM proxy; EV $432.6B; as of 2026-12-02, stockanalysis.com); the November 2026 edition used EV/TTM 70.3x (2026-10-30). Salesforce market cap down ~21% YoY (2026-10-30) and Workday down ~27% YoY (2026-10-16), as cited in Ch 34; retrieved 2026-12-03.
[^cyera-g]: Cyera press release, "Cyera Raises $600 Million at $12 Billion Valuation…," https://www.cyera.com/press-releases/cyera-raises-600-million-at-12-billion-valuation-to-continue-building-the-trust-layer-for-the-ai-era, published 2026-06; Goldman Sachs Asset Management press release (Cyera $400M investment, "valued at over $12 billion"), https://am.gs.com/en-au/advisors/news/press-release/2026/cyera-goldman-sachs-400m-investment-agentic-enterprise, published 2026-09-22; SecurityWeek, https://www.securityweek.com/cyera-raises-600-million-at-12-billion-valuation/amp/, 2026-06; retrieved 2026-12-03 (via `meta/refresh-2026-12/r2-private-findings.md`). Company-stated.
[^varonis-8k]: Varonis Systems, Inc., Form 8-K Exhibit 99.1 (merger agreement with Proofpoint), https://www.sec.gov/Archives/edgar/data/0001361113/000121390026109901/ea030861001ex99-1.htm, published 2026-10-15; SiliconANGLE, https://siliconangle.com/2026/10/15/proofpoint-agrees-to-buy-data-security-company-varonis-for-6-3b-in-cash/, 2026-10-15; retrieved 2026-11-01. Disclosed. Closed 2026-12-28: Proofpoint press release, https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-completes-acquisition-varonis, published 2026-12-28; stockholder approval on 2026-12-22: Varonis Form 8-K, https://www.sec.gov/Archives/edgar/data/1361113/000121390026131948/ea0316198-8k_varonis.htm; retrieved 2026-12-30.
[^securiti]: Veeam via Business Wire, "Veeam Completes Acquisition of Securiti AI…," https://www.businesswire.com/news/home/20251211040418/en/, published 2025-12-11; retrieved 2026-11-01. $1.725B disclosed.
[^ep-10q]: Everpure, Inc., Form 10-Q for the quarter ended 2026-05-03 (1touch closed 2026-05-07; $125.0M cash consideration), https://www.sec.gov/Archives/edgar/data/0001474432/000147443226000061/pstg-20260503.htm, published 2026-06; retrieved 2026-11-01. GAAP disclosure.
[^ibm-cflt]: Stock Titan (IBM press release), "IBM Completes Acquisition of Confluent…," https://www.stocktitan.net/news/IBM/ibm-completes-acquisition-of-confluent-making-real-time-data-the-lbuwdbharsqe.html, published 2026-03-17; ChannelWeb UK, https://www.channelweb.co.uk/news-network/2026/ibm-completes-11bn-confluent-acquisition, 2026-03; retrieved 2026-11-01. ~$11B enterprise value per `data/ma_deals.csv`.
[^infa-close]: Salesforce via Business Wire (FinancialContent), "Salesforce Completes Acquisition of Informatica," https://markets.financialcontent.com/clarkebroadcasting.mymotherlode/article/bizwire-2025-11-18-salesforce-completes-acquisition-of-informatica, published 2025-11-18; retrieved 2026-11-01. ~$8B equity value.
[^fivetran-dbt]: Fivetran press release, "Fivetran & dbt Labs Complete Merger to Create the Data Infrastructure for Trusted AI Agents," https://www.fivetran.com/press/fivetran-dbt-labs-complete-merger-to-create-the-data-infrastructure-for-trusted-ai-agents, published 2026-06-01; retrieved 2026-11-01. Combined ARR company-stated.
[^aws-duck]: Amazon, "AWS to acquire DuckLabs, the Amsterdam-based company behind DuckDB," https://www.aboutamazon.com/news/company-news/aws-ducklabs, published 2026-08-26; retrieved 2026-11-01. Terms undisclosed. Treated as closed: AWS News Blog weekly roundup "Welcome DuckLabs to the team," https://aws.amazon.com/blogs/aws/aws-weekly-roundup-welcome-ducklabs-to-the-team-agentic-resource-discovery-ard-and-more-august-31-2026/, published 2026-08-31; retrieved 2026-12-03; DuckLabs says it joined AWS in September 2026, https://ducklabs.com/, retrieved 2026-12-30.
[^comps-sf]: AI Data Atlas dataset `data/public_comps.csv`, Snowflake row (EV $106.66B, NTM revenue $6.43B from FY2027 product guidance grossed up, 16.6x), as of 2026-12-02 close, before the Q3 FY2027 release that evening; retrieved 2026-12-03. The November 2026 edition used 16.9x (2026-10-30).
[^ms]: Morningstar (republishing PitchBook analysis), "Ahead of an IPO, the Math Behind Databricks' $190 Billion Valuation Doesn't Add Up," https://www.morningstar.com/stocks/ahead-an-ipo-math-behind-databricks-190-billion-valuation-doesnt-add-up, published 2026 (after 2026-08-13); retrieved 2026-11-01. Estimate; figures from search summaries (as cited in Ch 25).
[^ipo]: Bloomberg (on Bloomberg Law), "Databricks CEO Plans to Avoid IPO During Year of Huge Offerings," https://news.bloomberglaw.com/capital-markets/databricks-ceo-plans-to-avoid-ipo-during-year-of-huge-offerings, published 2026-06-04 (reports Ghodsi's Bloomberg Television interview of the same day); retrieved 2026-12-30.
[^ch-seriesd]: Bloomberg, "ClickHouse Lands $15 Billion Valuation in AI Database Race," https://bloomberg.com/news/articles/2026-01-16/clickhouse-lands-15-billion-valuation-in-ai-database-race, published 2026-01-16; retrieved 2026-11-01. Press-reported.
[^ch-arr]: ClickHouse via Business Wire, "ClickHouse Tops $250M ARR and 4,000 Customers…," https://www.businesswire.com/news/home/20260527813115/en/, published 2026-05-27; retrieved 2026-11-01. Company-stated ARR.
[^vast-f]: Quartz, "Nvidia-backed VAST Data Series F at $30B," https://qz.com/nvidia-vast-data-series-f-billion-valuation-042226, published 2026-04-22; retrieved 2026-11-01. Company-stated; about half secondary.
[^af-price]: Salesforce, Agentforce announcement ($2 per conversation), https://www.salesforce.com/news/press-releases/2024/09/12/agentforce-announcement/, published 2024-09-12; Salesforce, Flex Credits announcement ($0.10 per action), https://www.salesforce.com/news/press-releases/2025/05/15/agentforce-flexible-pricing-news/, published 2025-05-15; Salesforce, "Agentforce Pricing" (both still listed), https://www.salesforce.com/agentforce/pricing/, n.d.; retrieved 2026-12-30 (as cited in Ch 34).
[^s3-consistency]: AWS, "Amazon S3 now delivers strong read-after-write consistency automatically for all applications," https://aws.amazon.com/about-aws/whats-new/2020/12/amazon-s3-now-delivers-strong-read-after-write-consistency-automatically-for-all-applications/, published 2020-12-01; retrieved 2026-11-01.
[^s3-cond]: AWS, "Amazon S3 now supports conditional writes," https://aws.amazon.com/about-aws/whats-new/2024/08/amazon-s3-conditional-writes/, published 2024-08-20; retrieved 2026-11-01.
[^s3-ifmatch]: AWS, "Amazon S3 adds new functionality for conditional writes," https://aws.amazon.com/about-aws/whats-new/2024/11/amazon-s3-functionality-conditional-writes, published 2024-11-25; retrieved 2026-11-01.
[^s3-express]: AWS News Blog, "New Amazon S3 Express One Zone high performance storage class," https://aws.amazon.com/blogs/aws/new-amazon-s3-express-one-zone-high-performance-storage-class/, published 2023-11-28; retrieved 2026-11-01.
[^s3-vectors]: AWS News Blog, "Top announcements of AWS re:Invent 2025," https://aws.amazon.com/blogs/aws/top-announcements-of-aws-reinvent-2025, published 2025-12; Blocks & Files, "AWS piles on S3 upgrades from vector search to 50 TB objects," https://www.blocksandfiles.com/ai-ml/2025/12/03/aws-piles-on-s3-upgrades-from-vector-search-to-50-tb-objects/1704690, published 2025-12-03; retrieved 2026-11-01. Vendor-stated.
[^warpstream]: AI Data Atlas dataset `data/ma_deals.csv`, Confluent–WarpStream row ($135.1M preliminary consideration per Confluent 10-Q; TechCrunch, https://techcrunch.com/2024/09/09/confluent-acquires-streaming-data-startup-warpstream/, published 2024-09-09); retrieved 2026-12-30.
[^dynamo-kv]: NVIDIA, "Dynamo Distributed KV Cache Manager," https://docs.nvidia.com/dynamo/latest/architecture/kv_cache_manager.html, living document; retrieved 2026-11-01.
[^nvidia-cmx]: NVIDIA, "CMX context memory storage platform," https://www.nvidia.com/en-us/data-center/ai-storage/cmx/, living document; Blocks & Files, "Nvidia standardizes GPU cluster KV cache offload to NVMe SSDs," https://blocksandfiles.com/2026/01/06/nvidia-standardizes-gpu-cluster-kv-cache-offload-to-nvme-ssds/, published 2026-01-06; retrieved 2026-11-01.
[^everpure-kva]: Everpure blog, "Pure KVA integrates NVIDIA Dynamo for scalable, low-latency LLM inference," https://blog.everpuredata.com/news-events/pure-kva-integrates-nvidia-dynamo-for-scalable-low-latency-llm-inference/, published 2025–2026; retrieved 2026-11-01. Vendor claims (as cited in Ch 19). Availability of PureKVA on FlashBlade in October 2026 is company-stated in Everpure's data-management release of 2026-09-30 (see the ep-dm source below); retrieved 2026-12-03.
[^pinecone-b]: Crunchbase News, "Pinecone raises $100M Series B," https://news.crunchbase.com/ai-robotics/startup-venture-funding-database-pinecone, published 2023-04-27; retrieved 2026-11-01. Valuation press-reported.
[^qdrant]: TechTarget, "Qdrant raises $50M in funding to fuel vector database growth," https://techtarget.com/searchdatamanagement/news/366640132/Qdrant-raises-50M-in-funding-to-fuel-vector-database-growth, published 2026-03; retrieved 2026-11-01. Press-reported (via `data/private_funding.csv`).
[^genie-ga]: Databricks press release, "Databricks Launches New Always-on Genie: Autonomous AI for Complex Enterprise Work," https://www.databricks.com/company/newsroom/press-releases/databricks-launches-new-always-genie-autonomous-ai-complex, published 2026-11-11; retrieved 2026-12-03 (via `meta/refresh-2026-12/r4-product-findings.md`). Genie and Genie Ontology GA; other items preview or beta.
[^sf-ontology]: Snowflake press release, "Snowflake Helps Enterprises Deploy AI Agents with Trusted Business Context and Built-In Controls," https://www.snowflake.com/en/news/press-releases/expedition-2026-business-ontology-ai-gateway/, published 2026-11-03; Snowflake blog, "Business Ontology: Governed Context for AI," https://www.snowflake.com/en/blog/business-ontology-context/, published 2026-11-03; retrieved 2026-12-03. Private preview.
[^gcp-kc]: Google Cloud blog, "What's new across Google's Agentic Data Cloud," https://cloud.google.com/blog/products/databases/whats-new-across-googles-agentic-data-cloud, published 2026-11-04; retrieved 2026-12-03. Semantic-model support in Knowledge Catalog GA; accuracy and token claims are Google's.
[^ossie]: Apache Ossie, "Updates," https://ossie.apache.org/updates/, entries dated 2026-07-10 (accepted into the Apache Incubator) and 2026-08-12; retrieved 2026-12-03.
[^crwd-zs]: CrowdStrike and Zscaler joint press release, Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001535527/000110465926130785/tm2630454d1_ex99-1.htm, published 2026-11-23; retrieved 2026-12-03 (per `meta/verified-facts.md` item 23). All-stock, ~$43.9B enterprise value at CrowdStrike's 2026-11-20 close; close expected 2H CrowdStrike FY2028 (Aug 2027–Jan 2028).
[^db-dec26]: Databricks, "Databricks Surpasses $8 Billion Revenue Run-Rate, Growing >70% Year-Over-Year," https://www.databricks.com/company/newsroom/press-releases/databricks-surpasses-8-billion-revenue-run-rate-growing-70-year, published 2026-12-16; retrieved 2026-12-30. Company-stated and unaudited; $4B at a $236B valuation, led by TPG. The release does not say whether $236B is pre- or post-money. Multiples on it are our arithmetic.
[^db-talks]: TheNextWeb, "Databricks in early talks to raise at a $225bn valuation, WSJ reports," https://thenextweb.com/news/databricks-valuation-225bn-funding-talks-ghodsi-ipo, published 2026-11-21; Bloomberg, "Databricks in Talks for $232 Billion Value With New Funding," https://www.bloomberg.com/news/articles/2026-12-02/databricks-in-talks-for-232-billion-value-with-new-funding, published 2026-12-02 (paywalled; details via Sulat, https://news.sulat.com/2026/12/03/databricks-funding-round/, 2026-12-03); retrieved 2026-12-03 (via `meta/refresh-2026-12/r2-private-findings.md`). Press-reported talks, not a closed round; pre- vs post-money unconfirmed. Ghodsi's IPO remarks (All-In podcast) per TheNextWeb. ~33x = $232B ÷ >$7B run-rate, our arithmetic.
[^sf-q3]: Snowflake Inc., Form 8-K exhibit, "Snowflake Reports Financial Results for the Third Quarter of Fiscal 2027," https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000046/fy2027q3earnings.htm, published 2026-12-02; full-text reprint at https://www.stocktitan.net/news/SNOW/snowflake-reports-financial-results-for-the-third-quarter-of-fiscal-ddl6hqg15r56.html; retrieved 2026-12-03. Q3 FY2027 = Aug–Oct 2026 (FY ends Jan 31). Product revenue $1.68B (+45%, GAAP); NRR 129% (company-stated); FY2027 non-GAAP product gross-margin guide 73.5% (from 74%).
[^aws-reinvent26]: Amazon, "2026 AWS re:Invent News Briefing," https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates, published 2026-11-30 (live-updated); retrieved 2026-12-03 (via `meta/refresh-2026-12/r4-product-findings.md`). Company-stated usage claims.
[^crm-q3]: Salesforce, "Salesforce Delivers Record Third Quarter Fiscal 2027 Results," https://investor.salesforce.com/news/news-details/2026/Salesforce-Delivers-Record-Third-Quarter-Fiscal-2027-Results/default.aspx, published 2026-12-02; retrieved 2026-12-03. Q3 FY2027 = Aug–Oct 2026; 7.2B agentic work units (company-stated); Agentforce + Data 360 ARR not disclosed for Q3 (FourWeekMBA, https://fourweekmba.com/ai-salesforce-skips-agentforce-arr-work-units-hit-7-2b-in-q3/, press-reported).
[^mcp-ga]: Snowflake release notes, "Nov 04, 2025: Snowflake-managed MCP server (General availability)," https://docs.snowflake.com/release-notes/2025/other/2025-11-04-cortex-agents-mcp, published 2025-11-04; Databricks release notes, January 2026 (managed MCP servers in Public Preview, 2026-01-27), https://docs.databricks.com/aws/en/release-notes/product/2026/january, and September 2026 (Genie One MCP server GA, 2026-09-25), https://docs.databricks.com/en/release-notes/product/2026/september.html; retrieved 2026-12-03. No Databricks managed-MCP GA note found as of 2026-12-03.
[^ignite26]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/, published 2026-11-17; retrieved 2026-12-03 (via `meta/refresh-2026-12/r4-product-findings.md`). Azure HorizonDB GA; Fabric HorizonDB preview; Fabric IQ integrations GA in Copilot and Fabric apps.
[^ch-xata]: ClickHouse blog, "Managed Postgres GA and the Xata acquisition," https://clickhouse.com/blog/managed-postgres-ga-xata-acquisition, published 2026-11-09; retrieved 2026-12-03. Terms undisclosed.
[^mdb-firebolt]: MongoDB blog, "MongoDB acquires Firebolt," https://mongodb.com/company/blog/news/mongodb-acquires-firebolt, published 2026-11-17; retrieved 2026-12-03 (per `meta/verified-facts.md` item 24). Price: ~$164M cash, net of ~$85M cash acquired (disclosed), MongoDB Form 10-Q, Note 12, https://www.sec.gov/Archives/edgar/data/0001441816/000162828026076464/mdb-20261031.htm, retrieved 2026-12-30.
[^replit-chroma]: Runtime Wire, "Chroma joins Replit to build a context layer for company agents," https://runtimewire.com/article/chroma-joins-replit-agent-context, published 2026-10-23; retrieved 2026-12-03. Terms undisclosed; Chroma Cloud wound down (writes stop 2026-11-22, reads 2026-12-22).
[^athena-duckdb]: GeekWire, "Amazon's DuckDB bet takes shape as AWS rebuilds Athena data service around the popular database," https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/, published 2026-12-01; Amazon re:Invent 2026 briefing (see aws-reinvent26 above); retrieved 2026-12-03. Public preview.
[^uc-gcp]: Databricks blog, "Advancing Catalog Interoperability with Unity Catalog and Google Cloud's Borderless Lakehouse," https://www.databricks.com/blog/advancing-catalog-interoperability-unity-catalog-and-google-clouds-borderless-lakehouse, published 2026-11-17; retrieved 2026-12-03.
[^sap-teched]: SAP News, "Advancing SAP Lakehouse and New Data Fabric Innovations in SAP Business Data Cloud…," https://news.sap.com/2026/10/sap-lakehouse-new-data-fabric-innovations-sap-bdc-autonomous-enterprise/, published 2026-10-29; retrieved 2026-12-03 (via `meta/refresh-2026-12/r4-product-findings.md`).
[^s3t-2026]: AWS What's New, "Amazon S3 Tables now support writing rows directly into Apache Iceberg tables at up to 80% lower cost," https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/, published 2026-11-29; retrieved 2026-12-03. Cost claim is AWS's.
[^kafka43]: Apache Kafka blog, "Apache Kafka 4.3.0 Release Announcement," https://kafka.apache.org/blog/2026/05/22/apache-kafka-4.3.0-release-announcement/, published 2026-05-22; retrieved 2026-12-03 (via `meta/refresh-2026-12/r4-product-findings.md`). KIP-1150/1163 (diskless topics) not shipped; 4.3.2 followed on 2026-10-23.
[^ep-dm]: Everpure press release, "Everpure Announces New Data Management Capabilities for Production AI at Scale," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-new-data-management-capabilities-for-production-ai.html, published 2026-09-30; retrieved 2026-12-03. Data Intelligence MCP integration and PureKVA on FlashBlade, available October 2026 (company-stated).
