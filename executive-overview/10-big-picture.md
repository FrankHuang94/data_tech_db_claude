=== ten A
title: Ten things you must know
lead: The whole industry in one sentence: data became open, so value moved from where data is stored to where it is explained and controlled.
refs: 0.2, 8, 27, 37, 39, 44, 45
src: Databricks press releases 2026-08-13 and 2026-12-16; Snowflake 8-K 2026-12-02; Everpure press release 2026-11-18 and 10-Q (2026-06); `data/ma_deals.csv`.

1. **The data industry does one job:** it moves records from business systems to a place where they can be analyzed, explains them clearly, and hands them to people or AI. Every layer has its own specialists.
2. **Separating storage from compute is the most important architecture decision of the past fifteen years.** Data sits in cheap object storage and compute is switched on when needed. Snowflake was built on this idea; today everyone works this way.
3. **Open formats won.** Parquet files plus Iceberg or Delta table formats let any engine read the same copy of the data. Lock-in no longer comes from the files.
4. **Lock-in moved up to the catalog.** Whoever manages a table’s pointer, permissions and lineage stands on the path every engine must take. It is the most important control point today.
5. **Two independent platforms lead.** Databricks has a revenue run-rate above $8B, growing more than 70% (company-stated, December 2026); Snowflake has quarterly product revenue of $1.68B, up 45% (GAAP, Aug–Oct 2026). Their products have largely converged.
6. **Cloud providers are landlords and rivals at once.** Databricks and Snowflake run on AWS, Azure and Google Cloud, pay them as a cost, and fight them for customers.
7. **AI agents are the new users.** They query more often, are less patient, and create databases on their own. What they lack most is trusted context: definitions, permissions and lineage.
8. **The middle layer is being bought up.** Informatica, Confluent, Neon, Tabular, DuckLabs and Dremio all belong to larger platforms now, and security companies became the biggest buyers of late 2026.
9. **Valuation follows growth, but growth alone is not enough.** It explains only about 30% of the valuation differences among public comparables (our regression, 2026-12-02); the rest may come from retention, margin structure and AI exposure (our judgment).
10. **Storage companies are all moving up.** Everpure bought 1touch for $125.0M (GAAP, closed May 2026). It bought the ability to understand data, not a query engine. Precedents suggest that buying a whole engine is the riskiest route; whether buying metadata capability works better remains to be proven.

:::key
To explain this industry without losing the thread, follow this line: **storage → formats → catalog → engines → semantics → agents**. The further left, the more open and the more like a commodity; the further right, the closer to decisions and the fiercer the contest.
:::

:::warn
The three figures people get wrong most often: $8B is Databricks’ run-rate, not GAAP revenue. $236B is the valuation of a private round announced on 2026-12-16, not a market cap, and the company did not say whether it is pre-money or post-money. $190B is the previous round, from August 2026, and is out of date.
:::

=== numbers A
title: Key numbers at a glance
toc: Key numbers
lead: Learn these 20 numbers and their labels and you can follow most conversations in the industry.
refs: 0.2, 0.3, 26, 28, 37, 41
src: Company results and press releases, Aug–Dec 2026; market data at the 2026-12-02 close (before Snowflake’s Q3 results); Gartner 2025-05 and 2025-12.

## Platforms and cloud

{{kpi4:
>$8B|Databricks revenue run-rate, up >70% year on year|company-stated, unaudited; Aug–Oct 2026
$236B|Databricks’ latest funding valuation; $190B in August|company-stated; announced 2026-12-16
$1.68B|Snowflake quarterly product revenue, up 45%|GAAP; Q3 FY2027 (Aug–Oct 2026)
129%|Snowflake net revenue retention (NRR)|company-stated; Q3 FY2027
$46.0B|AWS quarterly revenue, up 39%|GAAP segment; Jul–Sep 2026
$30.7B|Google Cloud quarterly revenue, up 103%|GAAP segment, includes sales of TPU systems; same quarter
+48%|Microsoft Azure growth, year on year|GAAP; Q1 FY2027 (Jul–Sep 2026)
$638B|Oracle remaining performance obligations (RPO)|company-stated; 2026-11-30, $664B a quarter earlier
}}

## Valuation and deals

{{kpi4:
16.6x|Snowflake EV / next 12 months’ revenue|estimate; 2026-12-02
≈29.5x|Databricks valuation ÷ run-rate|estimate; not directly comparable with the figure to the left
5.6x|Median multiple of 24 comparable companies; 6.7x in October|estimate; 2026-12-02
0.12x|Extra multiple per point of growth, R² = 0.30|our regression, 23 companies
$43.9B|CrowdStrike buying Zscaler, the largest deal in our data|disclosed, all stock, pending
≈$11B|IBM buying Confluent, about 9.4x FY2025 revenue|disclosed; closed March 2026
$119.7B|Global database market in 2024; $161B forecast for 2026|Gartner estimate / forecast
$15B|ClickHouse valuation; ARR above $250M|press-reported; ARR is company-stated
}}

## Everpure

{{kpi4:
$1.46B|Quarterly revenue, up 51% year on year|GAAP; Q3 FY2027 (ended 2026-11-01)
$5.20–5.21B|FY2027 revenue guidance, raised for the third time this year|company guidance; 2026-11-18
≈7.0x|EV / next 12 months’ revenue; market cap $37.19B|estimate; 2026-12-02
$125.0M|Cash paid for 1touch, about 0.3% of market cap|GAAP (10-Q); closed 2026-05-07
}}

:::note
**Three traps in reading these.** First, the cloud providers’ fast growth comes mainly from AI compute; none of the four reports data-product revenue separately. Second, Snowflake’s multiple is a listed company’s enterprise value over revenue derived from guidance, while Databricks’ is the equity value of a private round over a self-reported run-rate: both numerator and denominator differ. Third, most valuations have come down: between October and December, 18 of the 24 multiples fell.
:::

=== map A
title: The market on one page
toc: Market map on one page
lead: The industry can be drawn as nine layers. The largest companies are trying to occupy all nine; everyone else defends one or two.
refs: 0.2, 25–34
src: `data/public_comps.csv` (2026-12-02), `data/private_funding.csv`, `data/ma_deals.csv`.

{{stack:
9&ensp;Agents and applications|Palantir, Salesforce, ServiceNow, SAP, Workday|Win through business processes and the right to write back; Palantir market cap $443B
8&ensp;AI data|Pinecone, Weaviate, Qdrant, Zilliz; Unstructured, Reducto; Scale AI, Mercor, Snorkel|Mercor $20B (company-stated, 2026-11); Scale AI ≈$29B implied (press-reported, 2025-06)
7&ensp;Semantic layer, BI|Power BI, Tableau, Looker; Sigma, Omni, ThoughtSpot, Cube, AtScale|Front ends are becoming commodities; business definitions gain value
6&ensp;Pipelines, streaming|Fivetran + dbt Labs, Airbyte, Redpanda, Astronomer; Confluent (IBM), Informatica (Salesforce)|The most thoroughly consolidated layer
5&ensp;Analytics platforms, engines|Databricks, Snowflake, ClickHouse, Starburst, Teradata; BigQuery, Redshift, Fabric|Independents against cloud providers, head on
4&ensp;Operational databases|Oracle, MongoDB, Supabase, Redis, Cockroach Labs; Aurora, Spanner, HorizonDB|Postgres is the default for new applications
!3&ensp;Catalog, governance|Unity Catalog, Horizon / Polaris, Glue, Purview; Collibra, Atlan; Cyera, BigID, Varonis (Proofpoint)|Today’s control point. Everpure entered through 1touch
2&ensp;Table, file formats|Iceberg, Delta Lake, Hudi; Parquet, Arrow, Lance|Open standards, hard to charge for by themselves
!1&ensp;Infrastructure and object storage|AWS, Azure, Google Cloud; Everpure, NetApp, Dell, VAST Data, MinIO|The base of everything; VAST $30B (company-stated, 2026-04)
}}

:::cols c3
### Who covers the most
**Microsoft, AWS and Google** have their own product in almost every layer. **Databricks and Snowflake** started in layer 5 and spread both ways; they now cover most of layers 2 to 9 but do not own layer 1.

|||
### Who is most exposed
Companies that do one thing and sit in the path of a platform’s expansion: standalone vector databases, connectors, catalogs. Once the feature is given away free, pricing power is gone.

|||
### Who can hold out
Those that sit on a path everyone must take (catalog, identity), are an order of magnitude faster (ClickHouse), or own the right to write to business systems (SAP, Salesforce).
:::/cols

:::ev
Everpure’s core business is layer 1. Data Intelligence (formerly 1touch) extends it to layer 3, and Data Stream and PureKVA touch part of layer 8. Companies in layers 4 and 5 are both a source of workloads and partners.
:::

=== journey A
title: The journey of a byte: from an order to an AI answer
toc: The journey of a byte
lead: An order passes through six to eight systems before AI can talk about it. Almost every hop changes its shape and arrives a little later; most also add a copy.
refs: 1, 9, 11, 22
src: Latencies are the typical magnitudes given in Ch 1 of the full atlas and vary widely by implementation; drawn for this overview.

{{pic:journey|Eight shapes of the same order. Each of the first five steps leaves a copy; step 6 only explains and guards, and copies nothing. Close-ups: steps 1–2 on [[p:pic-internals]], step 4 on [[p:pic-parquet]] and [[p:pic-commit]], step 6 on [[p:pic-semantic]], step 7 on [[p:pic-hnsw]].}}

:::cols c2
### Why move it so many times
Because no engine does everything well. Recording orders must be fast and exact and touches a few rows at a time; analysis scans billions of rows but reads only a few columns; AI retrieval looks for content by similarity. The three access patterns make conflicting demands on disk, memory and indexes, so the systems split apart and pipelines appeared.

|||
### What moving costs
Every copy costs four things: extra storage, delay, a chance of error, and one loss of permissions. The last is the most overlooked: once data leaves its source system, the original access controls usually do not travel with it. That is where governance companies make their living.
:::/cols

## Four workloads, four temperaments

| Workload | Typical action | What it asks of storage | Examples |
|---|---|---|---|
| OLTP (transactions) | Change a few rows in milliseconds, never lose one | Small random reads and writes; low latency when the log is flushed | Oracle, PostgreSQL, MySQL |
| OLAP (analytics) | Scan huge numbers of rows, read a few columns | Large sequential reads; throughput | Snowflake, BigQuery, Databricks SQL |
| Streaming | Process each event as it arrives | Continuous sequential writes, kept for days | Kafka, Flink |
| AI | Prepare training data, embed, retrieve | Throughput and random reads equally | Spark / Ray, vector indexes, feature stores |

:::key
From 2005 to 2020 different workloads **split** the stack; since 2020 it has been **coming back together**. Most product launches and deals today are fights over who controls the combined layer.
:::

:::ev
Storage lies beneath every hop and governance runs across every hop. Those two horizontal layers are exactly where Everpure’s public moves are, which also explains its interest in where data comes from, what it is and who may see it.
:::

=== value A
title: Why value is moving up
lead: When formats are open, storage is cheap and engines are replaceable, only the layers that know what data means and who may use it can charge a premium.
refs: 7, 8, 14, 39, 44
src: Pricing power is our judgment, shown for illustration, not measured data; deal values are in `data/ma_deals.csv`.

{{dia:value_shift|The lower in the stack, the more like a commodity; the higher, the closer to decisions. The number of blocks shows only relative strength.}}

## The argument in three steps

1. **With open formats, files no longer lock anyone in.** Data stored in Oracle or Teradata used to need a rebuild to get out. Today one Iceberg table can be read by Snowflake, Spark, Trino and DuckDB at the same time, so engines can be compared on price.
2. **The catalog became the toll booth.** Engines can be swapped, but each must first ask the catalog: where is the latest version of the table, am I allowed, give me a temporary key. Changing catalogs means rebuilding every policy and all the lineage, which costs far more.
3. **Agents magnify the value of “meaning”.** A person who sees a suspicious number asks a colleague; an agent does not. Models keep getting cheaper, but data that is defined, authorized and traceable does not.

## The money has already voted

| Period | The layer in play | Landmark deals (label) |
|---|---|---|
| 2024 | Table formats | Databricks–Tabular, ≈$2B (press-reported) |
| 2025 | Postgres and AI talent | Databricks–Neon, ≈$1B (press-reported); Snowflake–Crunchy Data, $164.5M (10-Q); Meta–Scale AI 49%, $14.3B (press-reported) |
| 2025–26 | Context for agents | Salesforce–Informatica, ≈$8B (disclosed); IBM–Confluent, ≈$11B (disclosed) |
| 2026 | Security and data intelligence | Everpure–1touch, $125.0M (GAAP); Proofpoint–Varonis, ≈$6.3B (closed 2026-12-28); CrowdStrike–Zscaler, ≈$43.9B (pending) |

:::warn
“Value is moving up” does not mean “the bottom is worthless”. The bottom is huge, and AI brings new demands for performance: Everpure’s product revenue grew 77% year on year in Aug–Oct 2026 (GAAP). More precisely, the bottom earns money from scale and performance and the top from control, and the two are valued by different logic.
:::

:::note
**Know the counter-argument too.** Catalog interfaces are being standardized as well (Iceberg REST, Apache Polaris), so catalogs may become commodities themselves. We still lean toward the catalog capturing value, because an open API does not carry away the policies, lineage and business meaning already written into it. If companies start changing catalogs as often as they change engines, this view is wrong.
:::
