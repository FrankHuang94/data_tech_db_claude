=== history F
title: Sixty years of databases: every era had a new winner
toc: A short history: nine eras
lead: The technology kept changing, yet SQL has lived for fifty years. What really brought down the giants was not new technology but new ways of charging and delivering.
refs: 42, 43
src: Codd 1970; Stonebraker 2005, and with Pavlo 2024; `data/private_funding.csv` (funding of the modern data stack); market caps 2026-12-02.

| Era | What was new | Winners | Losers | Lesson for strategists |
|---|---|---|---|---|
| 1960–70s navigational | Records strung together with pointers | IBM | Other mainframe vendors | Hard-wired paths are fast but cannot answer new questions |
| 1970–90s relational | SQL and the optimizer | Oracle, IBM, Microsoft | Ingres, Sybase | The fastest to commercialize beat the inventors |
| 1980–2010s warehouse | Dedicated appliances | Teradata | A crowd of appliance vendors | Once compute can be rented, those who sell boxes fall first |
| 2003–12 NoSQL | Scaling out, flexible structure | MongoDB, DynamoDB | Many startups | The data model is not a moat; the way it is delivered is |
| 2006–19 Hadoop | Clusters of cheap machines | Cloud object storage, Parquet | Cloudera, MapR | When several firms sell the same free software, all that is left is a price war |
| 2009– Spark | In-memory computing | **Databricks** | MapReduce | The same code is worth vastly more as a cloud service |
| 2010–20 cloud warehouse | Storage separated from compute | **Snowflake**, BigQuery | Teradata, Netezza | An architecture that can be metered is the precondition for consumption pricing |
| 2016–24 lakehouse | Open table formats | Databricks, Snowflake, dbt | Point tools | Open formats push value toward the catalog |
| 2021– AI and agents | Embeddings, tool calling | Postgres platforms, incumbents that followed fast | Standalone vector databases | New data types are absorbed quickly; trusted context is scarce |

:::cols c2
### What does not change
1. **Interfaces outlive implementations.** SQL is like the x86 instruction set: the microarchitecture underneath has been replaced countless times.
2. **Relational absorbs its challengers.** Objects, XML, JSON, vectors: each ended up as one of its column types.
3. **Every platform shift divides the profit pool anew.** From licenses to appliances, to subscriptions, to consumption pricing.

|||
### The most expensive lesson
Teradata pioneered the massively parallel warehouse; today its market cap is $3.24B. Snowflake came more than thirty years later and is worth $105.30B. The technical goal was the same. The difference is that Teradata’s customers, sales force and income statement were all tied to selling equipment, so it **could not disrupt itself**.
:::/cols

## The modern data stack: a full circle in ten years

{{flow:
2012–15 Rise|Redshift and Snowflake make compute cheap
→2016–21 Unbundling|a dozen or so point tools, soaring valuations
→2022–24 Reckoning|customers tire of the cost of integration
→!2025–26 Rebundling|platforms and consolidators take the harvest
}}

Disclosed funding in six core categories fell from about $1.2B in 2021 to $50M in 2023 (our data). The critics were right: customers buy results, not an architecture diagram full of logos. Only three kinds survived: **platforms** (Databricks, Snowflake), **consolidators** (Fivetran) and **control points** (catalog, semantic layer).

:::key
“This time is different” is usually right about the technology and wrong about the business. To judge a new wave, ask first: does it change who pays, how they pay, or whom they pay?
:::

:::ev
Storage has lived through every one of these eras, from direct-attached disks to arrays to object storage. It was never eliminated, but several times it was **pushed behind an interface**. The question today is the same: when the data platform becomes the customer’s main interface, how does a storage vendor stay visible and irreplaceable?
:::

=== trends F
title: 2026–2032: ten trends, and the arguments against them
toc: Trends 2026–2032
lead: What we hold with high confidence: agents become the main users, engines converge, catalogs collect the rent, and object storage becomes the common base.
refs: 44
src: Likelihood and timing are our judgment (estimate); the reasoning is in Ch 44 of the full atlas; MCP figures are company-stated (2025-12-09).

{{dia:trends|Orange is high likelihood, blue is medium or medium to high. Near term means 2026–27, mid term 2028–29.}}

| Trend | Likely winners | Likely losers | What would prove us wrong |
|---|---|---|---|
| T1 Agents become the main users | Governed platforms, ClickHouse, Postgres | BI charged by the seat | Agents’ share of queries is still stagnant in 2028 |
| T2 Engines converge | Databricks, Snowflake, the cloud providers’ Postgres | Single-purpose engines | Best-of-breed products linked by CDC prove cheaper |
| T3 Catalogs capture value | Unity, Horizon, the cloud providers’ catalogs | Proprietary formats | Changing catalogs becomes commonplace |
| T4 GPU data processing | NVIDIA, GPU clouds, high-bandwidth storage | Very large CPU-only jobs | By the end of 2028 no major platform ships a generally available GPU SQL engine |
| T5 Unstructured data queryable | Platforms with AI functions built in | Standalone parsing APIs | Permission leaks keep files out of AI, or long-context models bypass the platforms |
| T6 Sovereign data | Sovereign clouds, on-premises lakehouses | Platforms that are public-cloud only | On-premises AI clusters stay confined to labs |
| T7 Semantics as control point | Platforms’ semantic layers, Palantir | BI that is only dashboards | Models understand company databases without any context |
| T8 Consolidation and IPOs | Strategic buyers, security platforms | Independents without scale | Independents go public in a wave at high multiples, or antitrust blocks platform deals |
| T9 Usage pricing for agents | Vendors that always charged by usage | Applications built on seats | “Seat plus AI” bundles win out in renewals |
| T10 Object storage as the base | S3 and fully compatible storage | Local-disk architectures | The need for low latency pulls data back to local disks |

:::cols c2
### Two judgments that differ from the consensus
**Standalone vector databases will not become a large category.** They will become a feature that is everywhere.

**SQL will not disappear.** Agents will not replace SQL; they will become an important new author of it, because SQL can be inspected, audited and optimized.

|||
### Where the demand for sovereignty flows
The worry about data sovereignty is real, but most of the spending will go to the cloud providers’ “sovereign regions”, not to data centers customers build themselves. The on-premises opening is concentrated in regulated industries, very large data sets and work close to GPUs.
:::/cols

:::note
**What the December update changed.** The evidence kept moving in these directions, and no likelihood label was altered. The platforms have all launched ontology or semantic products; MongoDB–Firebolt and ClickHouse–Xata confirm that engines are converging; consolidation has spread to the security platforms.
:::

:::key
All of it in one line: **storage gets cheap, engines become replaceable, the catalog holds the keys, semantics fixes the meaning, and agents do the consuming.**
:::

:::ev
The best match with Everpure’s public moves is T10 (object storage as the base), T3 and T7 (governance and semantic context), and the demand for on-premises performance that comes with T4 and T6. The largest uncertainty is T6: how much of sovereign and on-premises AI will really land in customers’ own data centers.
:::
