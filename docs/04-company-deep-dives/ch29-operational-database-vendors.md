# 29. Operational Database Vendors
> **Status:** mixed public/private · **HQ:** various (Oracle: Austin, TX; MongoDB: New York, NY; most challengers: San Francisco Bay Area) · **Founded:** 1977 (Oracle) to 2021 (Neon) · **Latest valuation/market cap:** Oracle $334.19B market cap (2026-12-02); MongoDB $21.81B market cap, $19.47B EV, 6.4x EV/NTM revenue (2026-12-02); Supabase $10.5B post-money (press-reported, Jun 2026; Oct 2026 extension unpriced) · **Last verified:** 2026-12-03

## TL;DR

- **The market.** Operational databases ([OLTP](../glossary.md#oltp)) record the business: orders, payments, accounts, sessions. They sit inside a database management system (DBMS) market that Gartner sized at **$119.7B in 2024, up 13.4%** (analyst estimate). Hyperscalers and Oracle take most of that revenue, while PostgreSQL has become the default engine for new applications.[^gartner][^so25]
- **Two incumbents, one standard.** Oracle earns its database money mainly from support on a decades-old installed base, which behaves like an annuity. MongoDB is the only scaled, independent, public pure play in the category. It reported **$781.7M of Q3 FY2027 revenue (Aug–Oct 2026), up 24% (GAAP)**, after a re-acceleration to 30% in Q2 FY2027 from a 19% trough in Q3 FY2026. Atlas grew 29% for the third quarter running and reached about 77% of revenue, and full-year guidance was raised again, to $3,055–3,060M. MongoDB is still between permanent CEOs: CJ Desai, CEO from November 2025, left for Meta on 2026-09-28, and former CEO Dev Ittycheria returned as interim CEO. In November it made its first analytics-engine purchase, **Firebolt** (about $164M in cash net of about $85M of cash acquired, per its 10-Q). Everyone else either runs on Postgres or competes against it.[^mdb-q3][^mdb-10q-q3][^mdb-qtr][^mdb-ceo]
- **The Postgres land grab.** In 2025–26 the analytical platforms bought their way into OLTP. Databricks bought Neon (~$1B, press-reported) and turned it into Lakebase. Snowflake bought Crunchy Data ($164.5M purchase consideration per its 10-Q, against ~$250M press-reported) and launched Snowflake Postgres. Supabase reached a **$10.5B** valuation (press-reported, Jun 2026) on the back of developers and AI coding agents creating databases. In November 2026 ClickHouse joined in by buying **Xata** and making its own Managed Postgres GA, and Microsoft made **Azure HorizonDB** GA.[^neon-deal][^crunchy][^supabase-f][^ch-xata][^ignite26]
- **Licensing is a pricing lever, not a moral question.** MongoDB (2018), Cockroach Labs (2019, 2024), Redis (2024) and ScyllaDB (2024) all tightened their licences to stop cloud providers reselling their work. Redis partly reversed course in 2025 by adding AGPLv3, after AWS and Google backed the **Valkey** fork. The independents that survived without a cloud of their own were mostly sold: DataStax to IBM, Couchbase to Haveli, SingleStore to Vector Capital.[^redis][^valkey][^datastax][^couchbase][^singlestore]
- **Everpure angle.** Operational databases are the classic block-storage workload on FlashArray. The move to cloud-managed and serverless Postgres, with storage rebuilt as a log service over object storage (Aurora, Neon/Lakebase), shifts where durability lives. That creates both a risk to on-prem block demand and options around Kubernetes data services (Portworx), fast database cloning and object-backed database storage.[^neon-arch]

## Snapshot table

| Company | Ownership / status | CEO (as found) | Scale marker | Basis / date | Valuation / market cap |
|---|---|---|---|---|---|
| Oracle | Public (NYSE: ORCL); FY ends May 31 | Co-CEOs Clay Magouyrk and Mike Sicilia (since 2025-09-22)[^orcl-ceo] | Q2 FY2027 (Sep–Nov 2026) revenue $22.1B, +38%; OCI $10.0B, +146%; RPO $638B | GAAP; 8-K 2026-12-14[^orcl-q2] | $334.19B market cap, $466.25B EV, 5.2x EV/NTM (2026-12-02)[^comps-orcl] |
| MongoDB | Public (Nasdaq: MDB); FY ends Jan 31 | Dev Ittycheria, **interim** President & CEO (since 2026-09-28, after CJ Desai, CEO from 2025-11-10, left for Meta); still interim at the 2026-12-01 results[^mdb-ceo][^mdb-q3] | Q3 FY2027 revenue $781.7M, +24%; FY2027 guide $3,055–3,060M | GAAP; company guidance[^mdb-q3] | $21.81B market cap, $19.47B EV, 6.4x EV/NTM (2026-12-02)[^comps-mdb] |
| Supabase | Private, VC-backed | Paul Copplestone (co-founder) | No revenue disclosed; >13M developers (company-stated) | n/d | $10.5B post-money (Jun 2026, latest priced mark); $150M extension Oct 2026 led by GIC, valuation not disclosed[^supabase-f][^supabase-turso] |
| Neon → Databricks Lakebase | Acquired by Databricks (announced May 2025) | n/a (inside Databricks) | Lakebase >$100M run-rate (Jul 2026) | Company-stated run-rate[^db-7b] | ~$1B deal (press-reported)[^neon-deal] |
| Crunchy Data → Snowflake Postgres | Acquired by Snowflake (Jun 2025) | n/a (inside Snowflake) | Snowflake Postgres GA (Feb 2026) | Company-stated[^sf-pg] | $164.5M purchase consideration (10-Q); ~$250M press-reported (WSJ)[^crunchy] |
| Redis Inc. | Private, VC-backed | Rowan Trollope | No revenue disclosed | n/d | >$2B (Series G, $110M led by Tiger Global, Apr 2021; company-stated)[^redis-g] |
| Couchbase | Private (Haveli take-private closed Sep 2025) | n/d | Last public FY revenue $209.5M, +16% (FY2025, ended 2025-01-31) | GAAP, pre-delisting[^couchbase-fy25] | ~$1.5B equity value at $24.50/share (~7x trailing revenue, our arithmetic)[^couchbase] |
| Cockroach Labs | Private, VC-backed | Spencer Kimball (co-founder) | No revenue disclosed | n/d | $5B (Series F, Dec 2021; press-reported)[^crdb-f] |
| SingleStore | Private (Vector Capital majority buyout, closed Oct 2025) | Raj Verma | No revenue disclosed | n/d | ~$500M equity (Bloomberg sources, not company-stated)[^singlestore] |
| DataStax | Acquired by IBM (closed May 2025) | n/a | n/d | n/d | Undisclosed deal value[^datastax] |
| Xata → ClickHouse Managed Postgres | Acquired by ClickHouse (2026-11-09) | n/a (inside ClickHouse) | ClickHouse Managed Postgres GA on AWS the same day | Company-stated[^ch-xata] | Undisclosed |

*Figure 29.1 — Snapshot (data as of 2026-12-02/03). Only Oracle and MongoDB publish audited numbers. Every private valuation here is a 2021 mark, a press-reported figure or a deal price, so read them as indicators, not fair values.*

## Origin story and strategic arc

### Market structure in four layers

The operational database market has a simple shape once you strip out the brand names.

**Layer 1: the commercial relational incumbents.** Oracle Database, Microsoft SQL Server and IBM Db2 still run most of the world's systems of record: ERP, core banking, billing, telecom. Their revenue is mostly maintenance and support on licences sold years ago, plus a migration path into each vendor's own cloud. DB-Engines' popularity ranking, which counts web mentions, jobs and search interest rather than revenue, still lists Oracle, MySQL (also owned by Oracle) and SQL Server as the top three, with PostgreSQL fourth and MongoDB fifth (December 2026). PostgreSQL is now less than half a point behind SQL Server, 689.2 against 689.7.[^dbe-jul]

**Layer 2: the hyperscalers' managed databases.** Amazon RDS and Aurora, Azure SQL and Azure Database for PostgreSQL, Google Cloud SQL, AlloyDB and Spanner, plus DynamoDB and Cosmos DB. These are now the largest channel for new OLTP capacity. Gartner put cloud services at 55% of the DBMS market in 2022, and an AWS summary of Gartner's 2025 research puts them at 64% of the $119.7B market of 2024 (analyst estimates).[^gartner-cloud] [Ch 28](ch28-hyperscaler-data-platforms.md) covers the hyperscalers in depth.

**Layer 3: the independents.** MongoDB is the scaled survivor. Around it sits a ring of venture-backed specialists: distributed SQL (Cockroach Labs, Yugabyte, PingCAP), in-memory and key-value (Redis, Aerospike), wide-column (ScyllaDB, DataStax), and multi-model or HTAP engines (Couchbase, SingleStore). Most raised at 2021 valuations and have since been sold, taken private or left without a new priced round.

**Layer 4: the Postgres ecosystem.** PostgreSQL itself is a community project under a permissive licence that no company controls. Commercial value comes from what you wrap around it: managed services (Supabase, Neon, Crunchy, PlanetScale, EDB, plus every hyperscaler) and extensions (pgvector, PostGIS, TimescaleDB, Citus). Developer surveys show the result. In Stack Overflow's survey, PostgreSQL usage rose from 48.7% of respondents in 2024 to 55.6% in 2025, the highest of any database. In H1 2026 PostgreSQL gained the most DB-Engines score of any system.[^so24][^so25][^dbe-h1]

### The strategic arc, 2018–2026

The arc since 2018 has three movements. **First, the open-source vendors tried to defend themselves from the clouds** by changing licences. Amazon, Microsoft and Google were selling managed versions of MongoDB, Redis and Elasticsearch without paying the projects' sponsors. **Second, the hyperscalers answered with forks and in-house engines**: DocumentDB, and later Valkey. **Third, from 2025, AI changed the buyer.** Coding agents and "vibe-coding" tools started creating databases by the thousand. Analytical platforms then decided that whoever owns the operational database owns the new applications, and bought Postgres companies to get one.

```mermaid
timeline
    title Operational database licensing changes and deals, 2018 to 2026
    2018 : MongoDB adopts SSPL : MongoDB buys mLab to move users onto Atlas
    2019 : Microsoft buys Citus Data : CockroachDB moves to BSL : YugabyteDB goes fully Apache 2.0
    2021 : Cockroach Labs raises at 5 billion dollars : Couchbase IPO
    2023 : MongoDB Atlas Vector Search GA
    2024 : Redis drops BSD for RSAL and SSPL : Linux Foundation launches Valkey : CockroachDB ends free Core edition : ScyllaDB goes source-available
    2025 : MongoDB buys Voyage AI : IBM buys DataStax : Redis 8 adds AGPLv3 : Databricks buys Neon : Snowflake buys Crunchy Data : Haveli takes Couchbase private : Vector Capital buys SingleStore : CJ Desai becomes MongoDB CEO
    2026 : Supabase valued at 10.5 billion dollars : Lakebase and Snowflake Postgres GA : Databricks buys Electric : Desai leaves MongoDB for Meta and Ittycheria returns as interim CEO : Supabase buys Turso : ClickHouse buys Xata : MongoDB buys Firebolt : Azure HorizonDB GA
```

*Figure 29.2 — Licensing changes cluster in 2018–2019 and 2024; acquisitions cluster in 2025–2026. The first wave was about defending against cloud resellers. The second is about owning the database that AI-built applications start on. MongoDB's purchase of Firebolt and EDB's of Altinity (both November 2026) are the first moves in the opposite direction, with operational database vendors buying analytics businesses.*[^edb-altinity][^mdb-firebolt][^ch-xata][^mdb-sspl][^crdb-license][^yb-license][^redis-2024][^valkey][^scylla][^redis][^neon-deal][^crunchy][^couchbase][^singlestore][^electric][^supabase-turso]

> **Bridge: relicensing as a royalty-schedule change.** A licence switch from Apache or BSD to SSPL, BSL or RSAL is economically like an IP licensor rewriting its royalty schedule for one class of licensee. End users who self-host keep paying nothing. The class that monetises the IP at scale, a cloud provider offering the database as a service, is now told to pay or to open-source its entire service stack, which no hyperscaler will do. As in semiconductor IP, the licensor's leverage depends on switching cost. When the licensee can fund a compatible alternative (Valkey for Redis, DocumentDB for MongoDB's API), the schedule change pushes the largest licensee out of the ecosystem instead of raising royalties.

## Product and technology

### Oracle: the converged incumbent

Oracle Database is the reference relational engine: row store, [MVCC](../glossary.md#mvcc) via undo segments, Real Application Clusters for shared-disk scale-out, and Exadata engineered systems that push SQL filtering down into storage servers. Oracle's product strategy is **convergence**. One engine handles relational, JSON, graph, spatial and vector data, so customers never need a second database. At Oracle AI World in October 2025 the flagship became **Oracle AI Database 26ai** (successor to 23ai), with vector search and AI features inside the engine.[^orcl-aiworld] The other strategic move is **multicloud**. Oracle now runs Exadata hardware inside other clouds' datacenters, as Oracle Database@Azure (28 regions), Database@Google Cloud (8 regions, 9 more planned) and Database@AWS.[^orcl-aiworld][^orcl-azure] That design keeps databases on Oracle's own infrastructure and licences while letting the application move to another cloud. It also explains why Oracle's cloud numbers now include database revenue that used to be on-prem support. [Ch 28](ch28-hyperscaler-data-platforms.md) covers OCI and the AI-infrastructure build-out.

### MongoDB: the document model as a business

MongoDB stores [documents](../glossary.md#document-database): self-contained JSON-like records (BSON on disk) whose shape matches the objects in application code. A customer order with its line items and shipping address is one document, read and written in one operation, with no joins. The schema lives in the application, which lets developers ship without migrations. The cost comes when many-to-many relationships dominate. Since version 4.0 (2018) MongoDB has offered multi-document ACID transactions, which removed the main objection from enterprise architects.[^mdb-10k] Horizontal scale comes from sharding on a shard key, with replica sets for high availability.

The product is sold three ways:

- **Atlas**, the managed cloud service on AWS, Azure and Google Cloud. Launched in 2016, it was **73% of FY2026 revenue** (Feb 2025–Jan 2026), up from 70% in FY2025 (company-stated).[^mdb-ars] In Q3 FY2027 Atlas-related revenue was $605.4M, about 77% of the quarter's total (10-Q revenue disaggregation; percentage our arithmetic).[^mdb-10q-q3]
- **Enterprise Advanced (EA)**, a self-managed subscription with management tooling, security features and support, used by banks and governments that keep data on-premises or in their own cloud accounts.
- **Community Edition**, free under the [SSPL](../glossary.md#sspl), which is the top of the funnel.

The AI layer was built in three steps. **Atlas Vector Search** reached GA in December 2023. It stores embeddings beside the operational documents and searches them with an approximate-nearest-neighbour index.[^mdb-vs] The **Voyage AI** acquisition ($220M, February 2025) added embedding and reranking models, so MongoDB can generate the vectors as well as store them. That gives it some say over retrieval quality, not only storage.[^voyage] In June 2026 vector search and full-text search reached GA in the free self-managed Community Edition, which pushes AI retrieval down the funnel to developers who never touch Atlas.[^mdb-vs]

The fourth step is analytics. On 2026-11-17 MongoDB said it had **acquired Firebolt**, an Israeli-founded real-time analytics engine built for low-latency, high-concurrency queries; its 10-Q dates the closing to 2026-11-16. Firebolt's engine will run alongside the operational database and stay in sync automatically, so customers get "real-time analytics" without building a pipeline. MongoDB says the capability arrives "in the coming months" (waitlist), and Firebolt keeps serving its existing customers meanwhile.[^mdb-firebolt][^mdb-10q-q3] The logic is [HTAP](../glossary.md#htap) by acquisition: if applications and agents need to act on live data, the operational database vendor wants to answer the analytical question too, instead of shipping the data to Snowflake or Databricks first. MongoDB also joined the Linux Foundation's Agentic AI Foundation as a Gold member in October 2026.[^aaif]

### The Postgres ecosystem: a standard with an extension bus

PostgreSQL's commercial advantage is architectural. Its **extension** mechanism lets third parties add data types, index methods, functions and even storage behaviour without forking the core. That is why one engine now covers JSON documents (JSONB, since 2014), vectors (pgvector), geospatial (PostGIS), time series (TimescaleDB) and sharding (Citus).[^pg-jsonb][^pgvector] PostgreSQL 18 (September 2025) added an asynchronous I/O subsystem, a sign that the core still improves on its own yearly release cycle.[^pg18]

```mermaid
flowchart LR
    subgraph CORE["Community core"]
        PG["PostgreSQL<br/>PostgreSQL License, yearly releases"]
    end
    subgraph EXT["Extensions"]
        VEC["pgvector<br/>embeddings"]
        GIS["PostGIS<br/>geospatial"]
        TS["TimescaleDB<br/>time series, Tiger Data"]
        CIT["Citus<br/>sharding, Microsoft"]
    end
    subgraph HYP["Hyperscaler services"]
        AWS["AWS: RDS, Aurora, Aurora DSQL"]
        AZ["Azure: Flexible Server, HorizonDB GA"]
        GCP["Google: Cloud SQL, AlloyDB"]
    end
    subgraph IND["Independent services"]
        SUPA["Supabase<br/>10.5B dollar valuation"]
        PS["PlanetScale<br/>Postgres on Metal NVMe"]
        EDB["EDB<br/>Bain Capital owned"]
    end
    subgraph ACQ["Acquired by data platforms"]
        NEON["Neon to Databricks Lakebase"]
        CRUNCHY["Crunchy Data to Snowflake Postgres"]
        ELEC["Electric PGlite to Databricks"]
        XATA["Xata to ClickHouse Managed Postgres"]
    end
    PG --> VEC
    PG --> GIS
    PG --> TS
    PG --> CIT
    PG --> AWS
    PG --> AZ
    PG --> GCP
    PG --> SUPA
    PG --> PS
    PG --> EDB
    PG --> NEON
    PG --> CRUNCHY
    PG --> ELEC
    PG --> XATA
    CIT -.->|"acquired 2019"| AZ
    VEC -.->|"bundled by all"| SUPA
```

*Figure 29.3 — The Postgres ecosystem: one community core, an extension layer that adds AI and other data types, and three tiers of managed services. The 2025–26 acquisitions moved the most innovative independent tier into Databricks, Snowflake and, with Xata in November 2026, ClickHouse. Azure HorizonDB moved from preview to GA at Ignite 2026.*[^citus][^horizondb][^ignite26][^dsql-ga][^planetscale][^neon-deal][^crunchy][^electric][^ch-xata]

> **Bridge: extensions as a chiplet ecosystem.** Postgres extensions work like chiplets around a standard die-to-die interface such as UCIe. The core engine is the base die. The extension API (hooks, custom types, index access methods, table access methods) is the interface specification. Third parties build specialised "chiplets", such as a vector index or a geospatial type, that drop into any compliant package without a new tape-out of the core. As with UCIe, the standard interface shifts value to whoever assembles the package (the managed service) and whoever builds the most-demanded chiplet (pgvector, Citus). It also commoditises the base die: nobody can charge a premium for PostgreSQL itself.

**The managed-service designs differ in where storage lives.** Classic managed Postgres (RDS, Cloud SQL, Supabase, Crunchy) runs the stock engine on a VM with network block storage. **Aurora** (2017) and **Neon** (2021) disaggregate the engine. Compute ships only its [write-ahead log](../glossary.md#write-ahead-log) to a storage service, which rebuilds pages and, in Neon's case, tiers them into object storage.[^neon-arch] That design enables [database branching](../glossary.md#database-branching) (a copy-on-write clone at a log position) and [scale to zero](../glossary.md#scale-to-zero). Both matter when software agents create thousands of short-lived databases. **PlanetScale** went the other way. Its "Metal" offering runs Postgres and MySQL on locally attached NVMe instead of network block storage and gets durability from replication, trading elasticity for latency.[^planetscale] PlanetScale's MySQL business rests on **Vitess**, the sharding layer built at YouTube and graduated by the CNCF in 2019.[^vitess]

### The specialists

- **Redis** is an in-memory data-structure server used as a cache, session store, rate limiter and message broker. Redis 8 (May 2025) folded the former modules (JSON, search, time series, probabilistic structures) into the core and added vector sets, so it now competes for semantic caching and [agent memory](../glossary.md#agent-memory).[^redis]
- **Valkey** is the Linux Foundation fork of Redis 7.2.4, launched in March 2024 with backing from AWS, Google Cloud, Oracle and others. AWS and Google now offer Valkey-based managed caches.[^valkey]
- **CockroachDB, YugabyteDB and TiDB** are distributed SQL ([NewSQL](../glossary.md#newsql)) engines built on Raft consensus. CockroachDB and YugabyteDB speak the Postgres wire protocol, TiDB speaks MySQL's. [Ch 4](../01-data-systems-foundations/ch04-distributed-databases.md) explains the mechanics.
- **Couchbase** is a JSON document database with a memory-first architecture, a SQL-like query language (SQL++) and mobile sync. **SingleStore** is an [HTAP](../glossary.md#htap) engine combining an in-memory rowstore with a disk columnstore. **ScyllaDB** is a C++ rewrite of Apache Cassandra. **DataStax** commercialised Cassandra as Astra DB and owned the Langflow agent-building tool. **Aerospike** is a flash-optimised key-value and document store used in ad tech, fraud and telecom.

## How it makes money

The category runs on four revenue models, and each one implies different margins and different exposure to AI.

| Model | Pricing unit | Revenue recognition | Gross margin driver | Examples |
|---|---|---|---|---|
| Perpetual licence + annual support | Per processor core (with a core factor) or named user; support priced as a percentage of the licence | Licence upfront; support ratably | Near-100% on support; no infrastructure cost | Oracle, SQL Server, Db2 |
| Term subscription (self-managed) | Annual or multi-year subscription per server or core | Licence portion recognised upfront under ASC 606, support ratably, so revenue is lumpy | High; no infrastructure cost | MongoDB Enterprise Advanced, Couchbase, EDB, Redis Enterprise software |
| Consumption cloud service | Instance-hours, storage, I/O, data transfer; commit-and-draw-down contracts | As consumed | Cloud infrastructure sits in COGS; margin depends on utilisation | MongoDB Atlas, Supabase, Neon/Lakebase, Redis Cloud, CockroachDB Cloud |
| Hyperscaler bundled service | Instance-hours or serverless request units | As consumed | Captured by the cloud provider, not the engine's author | RDS, Aurora, AlloyDB, ElastiCache for Valkey |

*Figure 29.4 — Business models. The independents' long-run problem is the bottom row. When a cloud provider bundles a compatible engine, the database's author captures none of the margin.*

### Oracle: the support annuity

Oracle's database economics rest on support. Customers buy a perpetual licence, typically priced per processor core, and then pay annual support historically set at about **22% of the net licence fee**, rising with inflation clauses.[^orcl-sig] Support renews at very high rates because migrating a core banking or ERP database is a multi-year, high-risk project. Oracle does not break out database revenue alone. Its "cloud services and license support" line, which mixes database and application support with cloud, was **$44.0B of FY2025's $57.4B total revenue** (FY ended May 31, 2025; GAAP), up 12%, against 8% growth for the company.[^orcl-fy25]

> **Bridge: semiconductor IP maintenance.** Oracle's support stream behaves like the maintenance and royalty tail of a semiconductor IP portfolio. Once a design is taped out on a given CPU core or interface IP, the customer keeps paying for as long as the chip ships, because re-spinning onto different IP is expensive and risky. Valuation follows the same logic. Price it as a declining annuity with high renewal (low churn), modest price escalators, and a terminal value that depends on how fast the installed base migrates elsewhere. Database@Azure, Google and AWS are Oracle's way of keeping the annuity alive when the application tier leaves for another cloud.

### MongoDB: consumption plus lumpy term licences

**Atlas** bills by cluster tier (instance size, memory, storage), I/O and data transfer, metered hourly. Large customers sign annual commitments that they draw down. Revenue tracks usage, so a quarter's Atlas growth reflects how hard existing applications are working and how many new ones went live, not how many contracts were signed. **Enterprise Advanced** is a term licence. Under ASC 606 the licence portion of a multi-year deal is recognised when the term starts, so a large EA renewal can swing a quarter's revenue. That is why Q4, when big EA deals concentrate, can show a lower Atlas share (72% in Q4 FY2026, company-stated on the earnings call) than the full year (73%).[^mdb-call][^mdb-ars]

Atlas carries lower gross margin than EA because MongoDB pays AWS, Azure and Google for the underlying machines. That is the same royalty-to-foundry shift described for Databricks serverless in [Ch 25](ch25-databricks.md). The blended result was a **74% GAAP and 76% non-GAAP gross margin** in Q2 FY2027, slipping to **74.6% non-GAAP** in Q3 FY2027 as the Atlas mix rose to about 77%.[^mdb-q2][^mdb-q3] Each point of mix shift toward Atlas costs gross margin, even as it improves revenue quality.

### The Postgres services: who gets paid

Because the engine is free, Postgres vendors are paid for operations, developer experience and adjacency. Supabase bundles Postgres with authentication, file storage, realtime subscriptions and edge functions, and charges per project plus usage. Neon (now Lakebase) charges for compute-hours and storage, and scale-to-zero means an idle database costs almost nothing. That is what made it cheap enough for agents to create databases by the thousand. EDB sells enterprise Postgres subscriptions and Oracle-compatibility tooling to firms leaving Oracle. The hyperscalers earn the most from Postgres, through RDS, Aurora, Azure and Cloud SQL instance-hours, without owning the project.

## Financials

### Oracle (context only)

Oracle's consolidated numbers are now driven by AI infrastructure, not databases. In Q1 FY2027 (Jun–Aug 2026) total revenue was about $19.35B (GAAP), OCI revenue grew 121%, and remaining performance obligations reached $664B. A quarter later (Sep–Nov 2026) revenue was $22.1B, OCI grew 146% to $10.0B, and RPO eased to $638B.[^orcl-q2] Oracle guided FY2027 revenue to at least $90B. Trailing free cash flow was about −$28.7B because capex exceeded operating cash flow.[^comps-orcl] At 5.2x EV/NTM revenue (2026-12-02 close, NTM from the guidance floor; 5.7x on 2026-10-23), the market is valuing a leveraged AI-capacity build with a database annuity underneath. It is not valuing a database company.[^comps-orcl]

### MongoDB

![Bar chart of MongoDB total GAAP revenue by fiscal year from $0.59B in FY2021 to about $2.46B in FY2026, with growth slowing from about 48% to about 20% and then re-accelerating to 23%](../assets/charts/mongodb_revenue.png)

*Figure 29.5 — MongoDB annual revenue (GAAP). Revenue roughly quadrupled from FY2021 to FY2026, but growth slowed from ~48% to ~19% (FY2025) before re-accelerating to ~23% in FY2026 (Feb 2025–Jan 2026). Source: `data/company_financials.csv`.*

![Two-panel chart of MongoDB quarterly GAAP revenue from $368M in Q1 FY2024 to $782M in Q3 FY2027, with year-over-year growth falling to about 13% in Q2 FY2025 and 19% in Q3 FY2026 before rising to 27% in Q4 FY2026 and about 30% in Q2 FY2027, then easing to 24% in Q3 FY2027](../assets/charts/ch29_mongodb_atlas.png)

*Figure 29.6 — Quarterly view. Growth troughed at 13% in Q2 FY2025 and 19% in Q3 FY2026, then re-accelerated to 27% and ~30% before easing to 24% in Q3 FY2027 (Q1 FY2027 $687.6M, +25%; Q3 FY2027 $781.7M, +24%).[^mdb-q1][^mdb-q3] Source: `data/ch29_mongodb_quarterly.csv`, from MongoDB's quarterly earnings releases (Form 8-K).*[^mdb-qtr]

| Metric | Q3 FY2027 (Aug–Oct 2026; latest) | Q2 FY2027 (May–Jul 2026) | Basis | Source |
|---|---|---|---|---|
| Total revenue | $781.7M, +24% YoY | $771.8M, +30% YoY | GAAP | [^mdb-q3][^mdb-q2] |
| Subscription / services revenue | $757.7M / $24.0M | $747.1M / $24.6M | GAAP | [^mdb-q3][^mdb-q2] |
| Atlas revenue growth | +29% YoY | +29% YoY | Company-stated | [^mdb-q3][^mdb-q2] |
| Atlas share of revenue | ~77% ($605.4M per 10-Q) | ~73% ($565.9M per 10-Q); 73% FY2026; 70% FY2025 | 10-Q disaggregation; percentages our arithmetic or company-stated | [^mdb-10q-q3][^mdb-ars][^mdb-q2] |
| Enterprise Advanced and other | +10% YoY | +36% YoY | Company-stated | [^mdb-q3][^mdb-q2] |
| Gross margin | 74.6% non-GAAP | 74% GAAP / 76% non-GAAP | GAAP / non-GAAP | [^mdb-q3][^mdb-q2] |
| Operating income | $34.1M GAAP; $161.0M non-GAAP (20.6% margin) | $28.4M GAAP; non-GAAP margin 24% (vs 15% a year earlier) | GAAP / non-GAAP | [^mdb-q3][^mdb-q2] |
| Net income | $61.0M | $40.9M | GAAP | [^mdb-q3][^mdb-q2] |
| Free cash flow | $169.2M | $137.6M | Non-GAAP | [^mdb-q3][^mdb-q2] |
| Customers | >71,900 total; >70,600 on Atlas; 3,080 with ≥$100K ARR | >70,600 total; >69,300 on Atlas; 2,999 with ≥$100K ARR | Company-stated KPI | [^mdb-q3][^mdb-q2] |
| Guidance | FY2027 $3,055–3,060M (raised); Q4 FY2027 $814–819M; FY2027 non-GAAP operating income $641.7–645.7M | FY2027 $2.99–3.03B; Atlas ~27%; Q3 $756–761M | Company guidance | [^mdb-q3][^mdb-q2] |
| EV / NTM revenue | 6.4x (EV $19.47B ÷ $3.058B guide midpoint, 2026-12-02) | 9.0x (EV $27.14B ÷ $3.01B, 2026-10-20) | Market data; NTM proxy | [^comps-mdb] |

*Figure 29.7 — MongoDB key figures, latest two quarters. Both quarters per the earnings releases and 10-Qs filed with the SEC. The two quarters show the effect of term-licence timing: Q2 included lumpy upfront Enterprise Advanced licence revenue (EA +36%), Q3 did not (EA +10%), so total growth fell from 30% to 24% while Atlas held at 29%. Q3 revenue still beat the $756–761M guide by about $21–26M, and the full-year guide has now been raised at each of the three reports this fiscal year (Q1: $2.92–2.96B).[^mdb-q1]*

**Why growth re-accelerated.** Three forces combined, in roughly this order of importance:

1. **Atlas consumption recovered.** In FY2024–25, customers optimised cloud spending and new workloads ramped slowly, so Atlas growth slid from 32% in Q1 FY2025 to 27%, 26% and then a low of 24% in Q4 FY2025. It recovered to 26%, 29%, 30% and 29% through the four quarters of FY2026 (company-stated).[^mdb-qtr] Atlas grew 29% in each of Q1, Q2 and Q3 FY2027 on a much larger base (company-stated), and on 2026-12-01 management raised its full-year Atlas growth forecast to approximately 28%, from 27% (company guidance).[^mdb-q1][^mdb-q2][^mdb-q3] On a mix of roughly three-quarters, Atlas alone contributes about 21–22 points of total growth (0.73–0.75 × 29%, our arithmetic). That is why the Q3 slowdown to 24% matters less than it looks: almost all of it came from the non-Atlas quarter of the business.
2. **Enterprise Advanced stopped being a drag.** FY2025 carried tough comparisons from unusually large multi-year EA deals recognised upfront the year before, which management flagged as a headwind. It sized FY2024's extra multi-year licence revenue at about $40M, on top of more than $40M from unused Atlas commitments that would fall to almost nothing in FY2025 (company-stated). That is visible in Q2 FY2025's 13% growth in Figure 29.6: non-Atlas subscription revenue fell 13% in that quarter, to $124.1M (GAAP, percentage our arithmetic). A further $50M of lost multi-year revenue was flagged for FY2026 (press-reported), and non-Atlas subscription revenue fell 7% in Q3 FY2026, the quarter of the 19% trough.[^mdb-multiyear] Once those comparisons passed, the non-Atlas quarter of the business stopped subtracting from growth, and Q4 FY2026 (+27%) shows EA contributing again. The same mechanism now works in reverse: Q2 FY2027's strong EA quarter (+36%) set up Q3's +10%, and Q4 will be compared against a Q4 FY2026 that was itself EA-heavy.
3. **New AI-era workloads.** MongoDB argues that AI applications need flexible schemas and vector retrieval next to operational data, and that Voyage's models improve retrieval quality.[^voyage][^mdb-vs] The cleaner evidence is Atlas's acceleration. No AI-specific revenue figure is disclosed, so treat attribution to AI as management narrative plus correlation.

**Leadership.** Dev Ittycheria, CEO since 2014, handed over to **Chirantan "CJ" Desai**, previously president of product and engineering at Cloudflare. MongoDB announced the change on 2025-11-03, effective 2025-11-10. Desai's tenure was short: on **2026-09-28 he stepped down to join Meta**, and **Ittycheria was appointed interim President and CEO** while the board searches for a permanent successor. The Q3 FY2027 release on 2026-12-01 still named Ittycheria as interim, and no permanent appointment had been announced by 2026-12-03.[^mdb-ceo][^mdb-q3] The interim CEO has not been a caretaker: the Firebolt purchase closed seven weeks into his second tenure.[^mdb-10q-q3] Re-acceleration began in the quarters around the first transition, so it rests mainly on go-to-market changes made under Ittycheria, who is now back in charge. For an analyst the issue is execution risk and the length of the search, not a change of strategy: the interim CEO built the current Atlas-first model. A CEO departure after ten months is still a governance yellow flag worth probing.

**Valuation.** At 6.4x EV/NTM revenue (2026-12-02; NTM proxied by the FY2027 guide midpoint), MongoDB trades at well under half Snowflake's 16.6x (2026-12-02 close, before Snowflake's Q3 release; same guide-proxy method). Six weeks earlier the comparison was 9.0x against 16.9x; MongoDB's market cap fell about 26% between the two snapshots, from $29.5B to $21.8B, while Snowflake's barely moved. The growth gap now explains more of the discount than it did in October. Snowflake's product revenue accelerated to +45% in Q3 FY2027, while MongoDB's total growth slowed to +24%, and its FY2027 guide midpoint implies about 24% for the year (our arithmetic, $3,057.5M ÷ ~$2,460M). Per point of growth, MongoDB trades at about 0.27x against Snowflake's 0.39x (our arithmetic). Gross margin does not explain the gap: MongoDB's 74.6% non-GAAP margin is above Snowflake's 72.6% non-GAAP product margin in the same quarter. The rest of the discount reflects leadership uncertainty while the CEO search continues, and the view that operational databases are more exposed to free, hyperscaler-run Postgres than analytical platforms are. Stock-based compensation, which non-GAAP figures exclude, weighs on both companies.[^comps-mdb][^comps-sf][^mdb-q3]

### The private Postgres and NoSQL companies

No private vendor in this chapter publishes audited revenue. The valuation marks tell the story instead. Supabase went from $2B (April 2025) to $5B (October 2025) to $10.5B (June 2026), with investors explicitly buying "agentic infrastructure". Its $150M October 2026 extension, led by GIC, disclosed no valuation; an earlier single-source report of $10.65B looks like simple addition and should not be used. Supabase says more than 13M developers use it and that about 70% of new databases are created by agents or AI tools (company-stated).[^supabase-e][^supabase-f][^supabase-turso] Cockroach Labs' $5B mark dates from December 2021 with no later priced round found.[^crdb-f] Couchbase, SingleStore and DataStax exited through private equity or a strategic buyer, and the marks that can be checked point to weak outcomes. Couchbase went private at $24.50 a share, four years after an IPO at $24.00.[^couchbase] SingleStore put its own valuation above $1.3B in July 2022 (company-stated); the 2025 buyout was reported at about $500M of equity (press-reported).[^singlestore] DataStax was valued at $1.6B in June 2022 (press-reported), and IBM did not disclose what it paid.[^datastax]

## Customers and go-to-market

**Oracle** sells top-down to CIOs, through enterprise licence agreements and audits. Licence compliance reviews are a well-known lever for converting audit exposure into cloud commitments. Its customers are the Global 2000's systems of record, where the database is a cost to minimise, not a platform to build on.

**MongoDB** runs a two-speed motion. A self-serve developer funnel (Community Edition, the Atlas free tier, university programmes) feeds an enterprise field sales force selling Atlas commitments and EA. MongoDB had more than 65,200 customers at the end of FY2026 and more than 71,900 at the end of Q3 FY2027, of which more than 70,600 used Atlas and 3,080 had at least $100K of ARR (company-stated).[^mdb-q4][^mdb-q3] The hyperscaler marketplaces are partners too: Atlas is sold through AWS, Azure and Google marketplaces, so customers can burn down cloud commitments.

**The Postgres challengers** are developer-led, and increasingly agent-led. Supabase positions itself as the default backend for AI app builders and says about 70% of new databases on its platform are now created by agents or AI tools (company-stated, October 2026).[^supabase-turso] Neon said, when Databricks bought it, that more than 80% of the databases created on its platform were provisioned automatically by AI agents (company-stated).[^neon-deal] That one statistic explains most of the 2025–26 deal flow. If agents create databases, the platform that agents default to captures the new workload without a sales call.

## M&A and investments

| Date | Acquirer | Target | Value | Rationale | Outcome |
|---|---|---|---|---|---|
| Oct 2018 | MongoDB | mLab | $68M (disclosed) | Buy the largest third-party MongoDB host | Users migrated to Atlas; mLab retired[^mlab] |
| Jan 2019 | Microsoft | Citus Data | Undisclosed | Distributed Postgres for Azure | Became Azure Cosmos DB for PostgreSQL; extension stays open source[^citus] |
| Feb 2025 | MongoDB | Voyage AI | $220M (disclosed; cash and stock) | Embedding and reranking models | Integrated into Atlas Vector Search[^voyage] |
| Feb–May 2025 | IBM | DataStax | Undisclosed | Astra DB vector/NoSQL and Langflow for watsonx | Closed 2025-05-28[^datastax] |
| May 2025 | Databricks | Neon | ~$1B (press-reported) | Serverless Postgres for agents | Lakebase; >$100M run-rate by Jul 2026[^neon-deal][^db-7b] |
| Jun 2025 | Snowflake | Crunchy Data | $164.5M (10-Q; ~$250M press-reported) | Enterprise Postgres | Snowflake Postgres GA Feb 2026; mirroring into Snowflake[^crunchy][^sf-pg] |
| Jun–Sep 2025 | Haveli Investments | Couchbase | ~$1.5B ($24.50/share cash) | PE take-private of a slower-growth NoSQL vendor | Closed 2025-09-24; delisted[^couchbase] |
| Sep–Oct 2025 | Vector Capital | SingleStore | ~$500M equity (Bloomberg sources) | Control buyout | Closed 2025-10-16 (company-stated); Vector holds the majority, while GV, Dell Technologies Capital and IBM stay invested[^singlestore] |
| Oct 2025 | Databricks | Mooncake Labs | Undisclosed | Postgres-to-columnar mirroring | Absorbed into Lakebase[^mooncake] |
| Aug 2026 | Databricks | Electric (PGlite) | Undisclosed | Embedded/local Postgres for agent sandboxes | Announced; completion not reported as of 2026-12-03[^electric] |
| Oct 2026 | Supabase | Turso | Undisclosed | SQLite-based agent database | Announced with a $150M raise; Turso's site says it is now part of Supabase (opened 2026-12-30). Closing date and price not published[^supabase-turso] |
| Nov 2026 | EDB | Altinity | Undisclosed | ClickHouse-based real-time analytics for EDB Postgres AI | Announced 2026-11-05; Altinity's engineers join EDB[^edb-altinity] |
| Nov 2026 | ClickHouse | Xata | Undisclosed | Agent-native Postgres: instant branching, scale-to-zero | Closed; folded into ClickHouse Managed Postgres (GA the same day)[^ch-xata] |
| Nov 2026 | MongoDB | Firebolt | ~$164M cash, net of ~$85M cash acquired (10-Q) | Real-time analytics engine next to the operational database | Closed 2026-11-16; "real-time analytics" on waitlist[^mdb-firebolt][^mdb-10q-q3] |

*Figure 29.8 — Deals. Three patterns stand out. Analytical platforms are buying Postgres (Neon, Crunchy, Mooncake, Electric, and now ClickHouse–Xata). Private equity or strategic buyers are absorbing NoSQL vendors that lacked a cloud of their own (Couchbase, SingleStore, DataStax). And in November 2026 the direction reversed for the first time, with operational database vendors buying analytics businesses (EDB–Altinity, MongoDB–Firebolt). Source: `data/ma_deals.csv`, `data/private_funding.csv`.*

**Integration outcomes so far.** Neon is the clearest success. Lakebase passed a company-stated $100M run-rate about 14 months after the deal was announced.[^db-7b] Crunchy's price is a lesson in reading press reports: the 10-Q shows $164.5M of cash against ~$250M reported at announcement.[^crunchy] MongoDB's buy-the-host pattern (mLab, 2018) was repeated across the industry, and Voyage is a newer "buy the model" variant. IBM's DataStax purchase is a bet that Langflow and vector search pull watsonx into AI application builds. Its success is not yet visible in IBM's disclosures.

**Firebolt shows what 2022 marks are worth in 2026.** Firebolt raised a Series C at about $1.4B in January 2022 and about $270M in total (both press-reported). MongoDB paid about $164M in cash net of about $85M of Firebolt's own cash, so roughly $249M of equity value, less than total capital raised and about a fifth of the 2022 post-money (our arithmetic on the 10-Q figures).[^mdb-10q-q3][^mdb-firebolt] For MongoDB it is a cheap option on analytics: about 0.8% of its own enterprise value. For Firebolt's late investors it is a loss. The deal is the clearest public price so far for a 2021–22 analytics challenger that did not find a breakout workload (see [Ch 31](ch31-analytical-engine-challengers-legacy.md)).

## Competitive position

### Vendor matrix

| Vendor | Data model | License | Deployment | Owner / status | Latest valuation / market cap (date) | Revenue / growth (labelled) | AI features |
|---|---|---|---|---|---|---|---|
| Oracle Database | Converged relational (JSON, graph, vector) | Proprietary | On-prem, Exadata, OCI, Database@Azure/Google/AWS | Public (ORCL) | $334.19B mkt cap (2026-12-02) | Q1 FY2027 ~$19.35B total, OCI +121% (GAAP, all Oracle) | AI Database 26ai: in-database vectors and agents; Deep Trust controls for agents (Oct 2026) |
| MongoDB | Document | SSPL (Community); commercial (EA, Atlas) | Atlas on 3 clouds; self-managed | Public (MDB) | $21.81B mkt cap (2026-12-02) | Q3 FY2027 $781.7M, +24% (GAAP) | Atlas Vector Search; Voyage embeddings; Community vector search; Firebolt real-time analytics (waitlist) |
| PostgreSQL (community) | Relational + extensions | PostgreSQL License (permissive) | Anywhere | Community project | n/a | n/a | pgvector |
| Supabase | Postgres backend platform | Apache 2.0 / MIT components | Cloud; self-host | Private | $10.5B post-money (Jun 2026) | n/d | Default backend for AI app builders; owns Turso |
| Neon / Lakebase | Serverless Postgres | Apache 2.0 (Neon) | Databricks cloud | Databricks | ~$1B deal (May 2025) | Lakebase >$100M run-rate (company-stated, Jul 2026) | Agent-created databases; branching |
| Crunchy / Snowflake Postgres | Postgres | Postgres License | Snowflake cloud | Snowflake | $164.5M deal (Jun 2025) | n/d | Mirroring into Snowflake AI stack |
| PlanetScale | MySQL (Vitess) and Postgres | Vitess Apache 2.0; service proprietary | Cloud; Metal NVMe | Private | Last disclosed round: $50M Series C led by Kleiner Perkins (Nov 2021); valuation not disclosed[^planetscale-c] | n/d | n/d |
| EDB | Enterprise Postgres | Postgres License + proprietary tools | On-prem, cloud | Bain Capital (majority since 2022) | n/d | n/d | EDB Postgres AI platform; ClickHouse analytics through Altinity (bought Nov 2026)[^edb-altinity] |
| Redis | In-memory key-value, vectors | RSALv2 / SSPLv1 / AGPLv3 (Redis 8) | Redis Cloud; software | Private | >$2B (Apr 2021, company-stated) | n/d | Vector sets; semantic caching; agent memory |
| Valkey | In-memory key-value | BSD-3 | AWS, Google, self-host | Linux Foundation | n/a | n/a | Vector search through the official valkey-search module (since Jul 2025) |
| Couchbase | Document, memory-first | BSL 1.1 (server source, since v7.0) | Capella cloud; self-managed; mobile | Haveli (private) | ~$1.5B take-private (Sep 2025) | $209.5M FY2025 (GAAP, last public year); n/d since delisting | AI Data Plane (GA Jun 2026; formerly Capella AI Services) |
| CockroachDB | Distributed SQL (Postgres wire) | Proprietary enterprise licence (free under $10M revenue) | Self-hosted; Cockroach Cloud | Private | $5B (Dec 2021) | n/d | Vector indexing (GA since v25.4) |
| YugabyteDB | Distributed SQL (Postgres-compatible) | Apache 2.0 | Self-hosted; managed | Private | >$1.3B (Oct 2021, company-stated) | n/d | Bundled pgvector with a distributed vector index |
| TiDB (PingCAP) | Distributed SQL (MySQL-compatible), HTAP | Apache 2.0 | Self-hosted; TiDB Cloud | Private | n/d | n/d | Vector search (public preview; TiDB Cloud Starter and self-managed v8.4+) |
| SingleStore | HTAP (row + column) | Proprietary | Cloud; self-managed | Vector Capital (private) | ~$500M equity (Sep 2025, Bloomberg) | n/d | Vector functions |
| ScyllaDB | Wide-column (Cassandra-compatible) | Source-available from release 2025.1 (announced Dec 2024) | Cloud; self-managed | Private | n/d | n/d | Vector search (GA Jan 2026, ScyllaDB Cloud only) |
| DataStax | Wide-column (Cassandra), vector | Apache 2.0 (Cassandra); service proprietary | Astra DB cloud | IBM | Undisclosed (May 2025) | n/d | Astra vector; Langflow |
| Aerospike | Key-value / document, flash-optimised | Proprietary enterprise; community edition | Self-managed; cloud | Private | $109M growth round led by Sumeru (Apr 2024; Series E per press); valuation not disclosed | n/d | Native vector type and distance ranking, no vector index (Database 8.2.1, Dec 2026) |
| ClickHouse Managed Postgres (incl. Xata) | Postgres | Postgres License; service proprietary | ClickHouse Cloud (GA on AWS; GCP private preview) | ClickHouse (private, $15B, Jan 2026, press-reported) | Xata price undisclosed (Nov 2026) | n/d | Branching and scale-to-zero for agents (planned from Xata) |

*Figure 29.9 — Vendor matrix (19 vendors × 7 dimensions; data as of 2026-12-03, AI features and licences rechecked 2026-12-30).[^matrix-docs] "n/d" = not disclosed. Revenue exists only for the two public companies. AI features are mostly vector search, which makes them table stakes rather than differentiators. Sources: `data/public_comps.csv`, `data/private_funding.csv`, `data/ma_deals.csv`, and the footnotes in this chapter.*

### Positioning

```mermaid
quadrantChart
    title Developer momentum vs enterprise installed base (author judgment)
    x-axis Small enterprise installed base --> Large enterprise installed base
    y-axis Low developer momentum --> High developer momentum
    quadrant-1 Entrenched and growing
    quadrant-2 Developer darlings
    quadrant-3 Niche or consolidating
    quadrant-4 Cash-generating incumbents
    Oracle: [0.92, 0.22]
    MongoDB: [0.62, 0.66]
    Hyperscaler Postgres: [0.80, 0.80]
    Supabase: [0.20, 0.92]
    Lakebase: [0.30, 0.70]
    Snowflake Postgres: [0.35, 0.45]
    PlanetScale: [0.18, 0.58]
    Redis: [0.58, 0.48]
    Valkey: [0.40, 0.55]
    CockroachDB: [0.33, 0.30]
    Couchbase: [0.36, 0.16]
    YugabyteDB: [0.22, 0.25]
```

*Figure 29.10 — Positioning (author judgment, not measured data). Momentum has moved to managed Postgres. MongoDB is the one independent that combines a large enterprise base with developer pull. Oracle's quadrant is profitable but shrinking in relative terms.*

**MongoDB vs. hyperscaler Postgres.** This is the decisive contest. Every major cloud now offers Postgres with JSONB and pgvector, so "documents plus vectors" is no longer unique to MongoDB. MongoDB's defence is developer ergonomics, a single API across three clouds and on-prem, and retrieval quality from Voyage. Its exposure is architects who decide "one Postgres for everything".

**Oracle vs. everyone.** Oracle rarely loses existing systems of record quickly, but it rarely wins new applications either. Its answer is to sell database capacity inside the clouds where applications are moving, and to bundle AI so that "keep the data where it is" becomes the AI story.

**Data platforms vs. the independents.** Lakebase and Snowflake Postgres are not trying to beat Supabase on developer experience. They are trying to make operational data land in the lakehouse or warehouse without a separate pipeline, through [data mirroring](../glossary.md#data-mirroring). That is a threat to the change-data-capture vendors in [Ch 30](ch30-data-movement-streaming-companies.md) as much as to the database vendors.

## Why it's winning / bull case

1. **MongoDB re-accelerated at $3B scale, and Atlas is holding.** Growth went from 19% (Q3 FY2026) to ~30% (Q2 FY2027) and was 24% in Q3 FY2027 against a tough licence comparison, with Atlas at 29% for three straight quarters and full-year guidance raised at each report to $3,055–3,060M.[^mdb-q3][^mdb-q2][^mdb-qtr] GAAP operating income and net income are now positive, and Q3 free cash flow was $169.2M. At 6.4x NTM, a bull argues the market has priced in more slowdown than the Atlas numbers show.
2. **AI multiplies the number of databases.** Agents and AI app builders create databases programmatically. Neon's >80% agent-created statistic and Supabase's 5x valuation step-up in 14 months are the evidence.[^neon-deal][^supabase-f] More applications mean more operational databases, and operational data is what AI agents need as fresh context.
3. **Oracle's annuity is extremely durable.** Oracle's cloud services and license support line was $44.0B of FY2025's $57.4B revenue (GAAP).[^orcl-fy25] Support on mission-critical databases renews through recessions, and multicloud lets Oracle keep it even as customers move to Azure or AWS.[^orcl-aiworld]
4. **Vector search pulled AI into the operational tier.** Storing embeddings beside the transactional record removes a sync pipeline to a separate vector database. That favours the incumbents with the data (Oracle, MongoDB, Postgres services) over standalone vector databases (see [Ch 32](ch32-ai-native-data-companies.md)).

## Risks / bear case and open questions

1. **Postgres commoditises the engine.** When the engine is free and every cloud runs it, margin flows to the platform (AWS, Databricks, Snowflake), not to engine specialists. MongoDB's discount to Snowflake partly prices this in.[^comps-mdb]
2. **The independents' exit record is weak.** DataStax, Couchbase and SingleStore all sold to strategic or PE buyers. Cockroach Labs has no priced round since 2021. Licence tightening did not produce a second MongoDB.[^datastax][^couchbase][^singlestore][^crdb-f]
3. **Relicensing invites forks.** Redis's 2024 switch produced Valkey, which AWS and Google now sell, and Redis added AGPLv3 within 14 months.[^valkey][^redis] Any vendor that tightens terms must assume the largest cloud will fund a fork.
4. **MongoDB's total growth depends on lumpy licences and an unproven analytics bet.** Q3 FY2027 growth fell to 24% as Enterprise Advanced slowed to +10%. Firebolt is MongoDB's first analytics-engine purchase, made under an interim CEO, and it pits MongoDB against Snowflake, Databricks and ClickHouse in real-time analytics.[^mdb-q3][^mdb-firebolt]
5. **Agent-created databases may be low-value.** Thousands of throwaway databases on scale-to-zero pricing may produce little revenue each. Whether agent volume converts into durable paid workloads is unproven. Lakebase's $100M run-rate is the best public data point.[^db-7b]
6. **Oracle's balance sheet now carries the AI build.** With EV of ~$466B against a ~$334B market cap (2026-12-02) and negative trailing FCF, the database annuity is funding, and exposed to, an AI-capacity bet.[^comps-orcl]
7. **Open questions.** What share of MongoDB's Atlas growth comes from AI workloads? Does the Firebolt engine ship inside Atlas on time, and is it priced separately? Does Supabase disclose revenue before an IPO? Does Snowflake Postgres gain traction against Lakebase, ClickHouse Managed Postgres and Azure HorizonDB? Who becomes MongoDB's permanent CEO after Desai's 2026-09-28 exit, and does the search change priorities or delay decisions?

## Relevance to Everpure

> **Storage bridge.** OLTP databases are the archetypal block workload: small random I/O, latency-sensitive commits (each one waits for a write-ahead-log flush), and snapshots and clones used for backup and test/dev. That is the core FlashArray business. Disaggregated designs such as Aurora and Neon move durability, replication and page materialisation into the database vendor's own log-and-page service, often backed by object storage. Local-NVMe designs such as PlanetScale Metal bypass shared storage entirely. See the companion *Everpure Tech Atlas* for block protocols and snapshot mechanics.

**What changes.** Three shifts reduce the classic "database on a SAN array" footprint over time. First, new applications default to cloud-managed Postgres, where the hyperscaler supplies storage. Second, Oracle's multicloud model places Exadata, with its own storage servers, inside Azure, Google and AWS, so even Oracle workloads that leave the customer datacenter do not land on customer-owned arrays.[^orcl-azure] Third, serverless Postgres turns database storage into a WAL service plus object storage.[^neon-arch] The counterweight is that the installed base of Oracle, SQL Server and self-managed Postgres in enterprise datacenters is enormous and migrates slowly, and regulated industries keep systems of record on-premises.

**Options a strategy team might evaluate, based on public information:**

| Option | What it would mean | Why it could matter | Watch-outs |
|---|---|---|---|
| Make FlashArray clones the on-prem answer to "database branching" | Package instant, space-efficient database clones for Oracle, SQL Server and Postgres as a developer and agent self-service feature | Branching is a headline feature of Neon/Lakebase; array snapshots already deliver it at the storage layer | Needs database-aware tooling and APIs that agents can call, not just array snapshots |
| Use Portworx for Postgres on Kubernetes | Position Portworx (acquired 2020, ~$370M) as the data layer for self-managed Postgres operators and Data Services | Many enterprises run Postgres on Kubernetes to avoid hyperscaler lock-in[^portworx] | Hyperscaler managed Postgres is simpler for most teams |
| Support object-backed database storage on FlashBlade | Validate Neon-style (open-source) page servers and lakehouse mirroring targets on FlashBlade's S3 interface | If serverless Postgres goes hybrid or sovereign, it needs fast on-prem object storage | No public on-prem Lakebase plan; speculative |
| Partner with independent database vendors on-prem | Joint reference architectures with EDB, MongoDB EA, Couchbase or Redis Enterprise software | These vendors' self-managed customers are exactly the on-prem buyers | Each vendor's growth is cloud-first |
| Extend Data Intelligence to operational databases | Use the 1touch-based discovery and classification on database estates, including Oracle and SQL Server connectors | Everpure's Data Intelligence already lists SQL Server and Oracle connectors[^everpure-di] | Database vendors and catalogs (Unity Catalog, Horizon) add their own classification |

*Figure 29.11 — Options (public information only). The compete risk is gradual: each new application born on cloud-managed Postgres is one that never reaches an on-prem array.*

See [Ch 24](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md) for data gravity and [Ch 45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) for storage vendors moving up the stack.

## Conversation playbook

**Three questions for vendor PMs or executives**

1. (MongoDB) "How much of Atlas's re-acceleration comes from new workloads versus consumption growth in existing ones, and how do you identify AI workloads in your telemetry?" *A good answer* separates new-workload and existing-workload growth, gives a definition of an "AI workload" (for example, vector index usage), and admits attribution is approximate. A follow-up on Firebolt: "Will real-time analytics be priced as Atlas consumption or as a separate product, and which competitor's workloads do you expect to win?"
2. (Postgres platforms) "What share of databases created on your platform are created by agents, how many survive 30 days, and what is the revenue per surviving database?" *A good answer* gives cohort survival and conversion, not just creation counts.
3. (Oracle) "For Database@Azure deals, how are licence, support and infrastructure revenue split between Oracle and Microsoft, and does BYOL support continue?" *A good answer* explains bring-your-own-licence versus licence-included, and who books which revenue.

**Three questions for engineers or partner architects**

1. "Where does durability live in your Postgres service: on network block storage, on local NVMe with replication, or in a WAL service over object storage? What is the commit latency at p99?" *Good:* a specific architecture and a measured number, plus failure-mode behaviour.
2. "How do you branch a 5 TB production database for testing, and how long does it take?" *Good:* copy-on-write at a log position or a storage snapshot, in seconds, with a clear story for masking sensitive data.
3. "Which vector index types do you support (HNSW, IVF, DiskANN), and do vector queries respect the same transactions and access controls as the rest of the data?" *Good:* named index types, honest recall/latency trade-offs, and yes on transactional consistency.

**What good answers sound like.** They distinguish engine from service, separate consumption from term-licence revenue, label run-rates versus GAAP, and treat vector search as table stakes rather than a moat.

**Don't say this**

- "MongoDB doesn't do transactions." *Multi-document ACID transactions have existed since version 4.0 (2018).*
- "Redis is closed source now." *Redis 8 added AGPLv3, an OSI-approved licence, alongside RSALv2 and SSPLv1; Valkey remains BSD.*
- "Postgres is owned by [vendor]." *No company owns PostgreSQL; vendors own services, extensions and forks.*
- "Oracle is a legacy database company." *Its valuation is now driven by OCI and AI infrastructure (RPO $638B at November 30, 2026); the database is the annuity underneath.*
- "CJ Desai is MongoDB's CEO." *Desai left for Meta on 2026-09-28; Dev Ittycheria is interim President and CEO while a permanent successor is sought (still interim as of 2026-12-03).*
- "MongoDB is a pure OLTP company." *It bought Firebolt, a real-time analytics engine, in November 2026.*
- "Supabase was valued at $10.65B in October." *The October 2026 extension disclosed no valuation; $10.5B (June 2026) is the latest priced mark.*
- "Snowflake paid $250M for Crunchy." *That was press-reported; the 10-Q shows $164.5M cash consideration.*
- "Supabase revenue is $X." *Supabase does not disclose revenue; only valuations are public.*

## Key terms

- [OLTP](../glossary.md#oltp) — online transaction processing: many small, fast, correct reads and writes.
- [Document database](../glossary.md#document-database) — stores self-contained JSON-like records, such as MongoDB.
- [Key-value store](../glossary.md#key-value-store) — retrieves an opaque value by its key, such as Redis or Valkey.
- [Valkey](../glossary.md#valkey) — the Linux Foundation's BSD-licensed fork of Redis 7.2.4 (2024).
- [NewSQL](../glossary.md#newsql) — distributed SQL databases with ACID transactions at horizontal scale.
- [HTAP](../glossary.md#htap) — one system serving transactional and analytical workloads on fresh data.
- [MVCC](../glossary.md#mvcc) — keeping several row versions so readers and writers do not block each other.
- [Write-ahead log](../glossary.md#write-ahead-log) — the durable change log written before a transaction commits.
- [Data mirroring](../glossary.md#data-mirroring) — vendor-managed continuous replication of an operational database into an analytics platform.
- [SSPL](../glossary.md#sspl) — MongoDB's Server Side Public License, which requires a provider offering the software as a service to open-source its whole service stack.
- [AGPL](../glossary.md#agpl) — the GNU Affero General Public License, an OSI-approved copyleft licence that extends source-sharing duties to network use.
- [Business Source License](../glossary.md#business-source-license) — a source-available licence that restricts production use for a period before converting to open source.
- [Source-available license](../glossary.md#source-available-license) — a licence that publishes source code but restricts use, typically against competing hosted services.
- [Postgres extension](../glossary.md#postgres-extension) — an add-on module that adds types, indexes or functions to PostgreSQL without forking it.
- [pgvector](../glossary.md#pgvector) — the open-source Postgres extension for storing and searching embeddings.
- [Database branching](../glossary.md#database-branching) — creating an instant copy-on-write clone of a database at a point in its history.
- [Scale to zero](../glossary.md#scale-to-zero) — shutting a database's compute down when idle so it costs almost nothing.
- [Term license](../glossary.md#term-license) — a time-limited software licence whose licence portion is recognised upfront under ASC 606.
- [Agent memory](../glossary.md#agent-memory) — persistent state an AI agent stores and retrieves across sessions.
- [Support annuity](../glossary.md#support-annuity) — recurring maintenance revenue on an installed base of perpetual licences.
- [Embedding](../glossary.md#embedding) — a numeric vector representing meaning, so similar items sit close together.

## Sources

[^gartner]: AI Data Atlas dataset `data/market_sizes.csv`, DBMS 2024 row ($119.7B, +13.4%), sourced to Gartner market-share abstract, https://www.gartner.com/en/documents/6494271, published 2025-05; retrieved 2026-11-01. Analyst estimate; full report paywalled.
[^gartner-cloud]: Gartner, "Magic Quadrant for Cloud Database Management Systems," 2023-12-18, reprint hosted by Databricks, https://databricks.com/sites/default/files/2024-09/magic-quadrant-for-c-784704-ndx.pdf (55% of the overall 2022 market); Amazon Web Services via TechTarget, "AWS Named a Cloud Database Leader," https://www.techtarget.com/hub/asset/1784143272_204, published 2026-07-15 (64% of $119.7B; vendor summary of Gartner's 2025 edition); retrieved 2026-12-30. Analyst estimates; same 64% share as [Ch 41](../05-business-and-economics/ch41-market-sizing.md).
[^so24]: Stack Overflow, "2024 Developer Survey — Technology: Databases," https://survey.stackoverflow.co/2024/technology#1-databases, published 2024-07; figure (48.7% all respondents) as reported by DevClass, https://www.devclass.com/development/2024/08/02/little-sign-of-migration-from-c-or-c-to-rust-in-latest-dev-survey-but-postgresql-is-winning-against-mysql/1622783, published 2024-08-02; retrieved 2026-11-01.
[^so25]: Stack Overflow, "2025 Developer Survey — Technology: Databases," https://survey.stackoverflow.co/2025/technology#1-databases, published 2025-07; 55.6% of all respondents and 58.2% of professional developers, read from the survey page's own chart; retrieved 2026-12-30.
[^dbe-h1]: Redgate, "DB-Engines: PostgreSQL leads H1 2026 database growth as data platforms gain momentum," https://www.red-gate.com/our-company/newsroom/press-releases/db-engines-postgresql-leads-h1-2026-database-growth-as-data-platforms-gain-momentum/, published 2026-06; retrieved 2026-11-01.
[^dbe-jul]: DB-Engines, "DB-Engines Ranking," https://db-engines.com/en/ranking, December 2026 edition (Oracle 1,068.8; MySQL 812.9; SQL Server 689.7; PostgreSQL 689.2; MongoDB 366.2); same table at HelloGitHub, https://hellogithub.com/report/db-engines; retrieved 2026-12-30. Popularity index, not revenue.
[^mdb-q2]: MongoDB, Inc., "MongoDB, Inc. Announces Second Quarter Fiscal 2027 Financial Results," Form 8-K Exhibit 99.1, https://www.sec.gov/Archives/edgar/data/1441816/000162828026059794/mdb-073126xex991xrelease.htm, published 2026-09-01, and Form 10-Q for the quarter ended 2026-07-31, https://www.sec.gov/Archives/edgar/data/1441816/000162828026059830/mdb-20260731.htm, filed 2026-09-01; retrieved 2026-12-30. Atlas +29% and EA and other +36% (company-stated); Atlas-related revenue $565.9M, 73% of the total (10-Q); net income $40.9M GAAP; non-GAAP operating margin 24% vs 15%; Q3 guide $756–761M; more than 69,300 Atlas customers. FY2027 = Feb 2026–Jan 2027.
[^mdb-q4]: MongoDB, Inc., Form 8-K Exhibit 99.1, Q4 and FY2026 results, https://www.sec.gov/Archives/edgar/data/1441816/000162828026013199/mdb-13126xex991xrelease.htm, published 2026-03-02; retrieved 2026-11-01. GAAP; customer count company-stated.
[^mdb-ars]: MongoDB, Inc., Annual Report to Shareholders FY2026, SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0001441816/000162828026036431/ars.htm, filed 2026-05-19; retrieved 2026-12-30. Atlas share of revenue 73% (FY2026) and 70% (FY2025), company-stated.
[^mdb-multiyear]: The Motley Fool, "MongoDB (MDB) Q4 2024 Earnings Call Transcript," https://www.fool.com/earnings/call-transcripts/2024/03/07/mongodb-mdb-q4-2024-earnings-call-transcript/, published 2024-03-07 (FY2025 outlook; company-stated). Non-Atlas ("other") subscription revenue, GAAP: Form 10-Q for the quarter ended 2024-07-31 ($124.1M vs $142.1M), https://www.sec.gov/Archives/edgar/data/1441816/000144181624000188/mdb-20240731.htm, and for the quarter ended 2025-10-31 ($138.7M vs $149.6M), https://www.sec.gov/Archives/edgar/data/1441816/000162828025054768/mdb-20251031.htm. FY2026 headwind of $50M: The Motley Fool via Yahoo Finance, "Why MongoDB Stock Lost 34% in March," https://finance.yahoo.com/news/why-mongodb-stock-lost-34-171919811.html, published 2025-04-08 (press-reported); retrieved 2026-12-30.
[^mdb-call]: The Motley Fool, "MongoDB (MDB) Q4 2026 Earnings Call Transcript," https://www.fool.com/earnings/call-transcripts/2026/03/02/mongodb-mdb-q4-2026-earnings-call-transcript/, published 2026-03-02; retrieved 2026-11-01. Atlas 72% of Q4 revenue, company-stated.
[^mdb-qtr]: AI Data Atlas dataset `data/ch29_mongodb_quarterly.csv` (MongoDB quarterly earnings releases filed as 8-K exhibits, SEC EDGAR, https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001441816&type=8-K), as_of 2026-12-30. GAAP; Atlas growth rates company-stated. Every quarter checked against its own release, linked row by row in the dataset.
[^mdb-10k]: MongoDB, Inc., annual reports on Form 10-K (business description: Atlas, Enterprise Advanced, Community; history including Atlas launch 2016 and multi-document transactions in 4.0), SEC EDGAR, https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001441816&type=10-K; retrieved 2026-11-01 (canonical citation, not live-fetched).
[^mdb-ceo]: MongoDB, Inc., "MongoDB Announces CEO Transition," https://www.mongodb.com/company/newsroom/press-releases/mongodb-announces-ceo-transition, published 2026-09-28 (Desai departs for Meta; Ittycheria interim President & CEO); retrieved 2026-12-03 via refresh note r4-product. Earlier: MongoDB, Inc., "MongoDB Announces Leadership Transition," https://www.mongodb.com/press/mongodb-announces-leadership-transition (also https://investors.mongodb.com), published 2025-11-03 (Desai named President & CEO effective 2025-11-10); StorageNewsletter, "MongoDB Announces CEO Transition," published 2026-09 (Desai departs for Meta; Ittycheria appointed interim President & CEO; permanent search under way); both per `meta/verified-facts.md` item 9 (live-verified by the integrator 2026-11-01); retrieved 2026-11-01. Company-stated.
[^mdb-vs]: Constellation Research, "MongoDB Atlas Vector Search, Atlas Search Nodes generally available," https://www.constellationr.com/insights/news/mongodb-atlas-vector-search-atlas-search-nodes-generally-available, published 2023-12-04; MongoDB, "Now GA: MongoDB Search and Vector Search for Community Edition," https://www.mongodb.com/products/updates/now-ga-mongodb-search-and-vector-search-for-community-edition/, published 2026-06-30; retrieved 2026-11-01.
[^mdb-sspl]: MongoDB, "Server Side Public License FAQ," https://www.mongodb.com/legal/licensing/server-side-public-license/faq, published 2018-10 (SSPL announced 2018-10-16); retrieved 2026-11-01 (canonical citation, not live-fetched).
[^voyage]: Seeking Alpha, "MongoDB acquires Voyage AI for $220M to boost AI search," https://seekingalpha.com/news/4412466-mongodb-acquires-voyage-ai-for-220m-to-boost-ai-search, published 2025-02-24; retrieved 2026-11-01 (matches `data/ma_deals.csv`).
[^mlab]: VentureBeat, "MongoDB to acquire cloud database provider mLab for $68 million," https://venturebeat.com/ai/mongodb-to-acquire-cloud-database-provider-mlab-for-68-million, published 2018-10-09; retrieved 2026-11-01.
[^comps-mdb]: AI Data Atlas dataset `data/public_comps.csv`, MongoDB row (market cap $21.81B, EV $19.47B, NTM revenue $3.058B from the FY2027 guide midpoint, 6.4x), stockanalysis.com statistics page, close 2026-12-02, and MongoDB Q3 FY2027 release; retrieved 2026-12-03. Earlier snapshot: $29.5B, EV $27.14B, 9.0x (2026-10-20). Market data; NTM is a guidance-derived proxy.
[^comps-sf]: AI Data Atlas dataset `data/public_comps.csv`, Snowflake row (EV $106.66B, NTM revenue $6.43B, 16.6x; close 2026-12-02, before the Q3 FY2027 release), retrieved 2026-12-03; earlier snapshot 16.9x (2026-10-30). Snowflake Q3 FY2027 (Aug–Oct 2026) results: product revenue $1,681.7M (+45%), total $1,735.4M (+43%), non-GAAP product gross margin 72.6%, Snowflake Form 8-K exhibit, https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000046/fy2027q3earnings.htm, published 2026-12-02 (`meta/verified-facts.md` item 26); retrieved 2026-12-03.
[^orcl-q2]: Oracle Corp., Form 8-K Exhibit 99.1, Q2 FY2027 results (quarter ended 2026-11-30), https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm, published 2026-12-14; retrieved 2026-12-30.
[^comps-orcl]: AI Data Atlas dataset `data/public_comps.csv`, Oracle row (market cap $334.19B, EV $466.25B, 5.2x EV/NTM on the "at least $90B" FY2027 guide, close 2026-12-02, retrieved 2026-12-03; earlier snapshot $382.45B, EV $514.52B, 5.7x on 2026-10-23; Q1 FY2027 revenue ~$19.35B, OCI +121%, RPO $664B; TTM FCF −$28.72B), stockanalysis.com 2026-10-23 and StorageNewsletter, "Oracle fiscal 1Q27 financial results," https://storagenewsletter.com/2026/09/23/oracle-fiscal-1q27-financial-results, published 2026-09-23; retrieved 2026-11-01. Oracle FY ends May 31.
[^orcl-fy25]: Oracle Corporation, "Oracle Announces Fiscal 2025 Fourth Quarter and Fiscal Full Year Financial Results," https://investor.oracle.com/investor-news/news-details/2025/Oracle-Announces-Fiscal-2025-Fourth-Quarter-and-Fiscal-Full-Year-Financial-Results/default.aspx, published 2025-06-11; Oracle Form 10-K FY2025 (cloud services and license support $44,029M vs $39,383M), https://www.sec.gov/Archives/edgar/data/1341439/000095017025087926/orcl-20250531.htm; retrieved 2026-12-03. GAAP; FY2025 = Jun 2024–May 2025; total revenue $57.4B (+8%), cloud services and license support $44.0B (+12%).
[^orcl-sig]: Oracle, "Oracle Technology Global Price List," https://www.oracle.com/a/ocom/docs/corporate/pricing/technology-price-list-070617.pdf, dated 2026-09-15 (Database Enterprise Edition: $47,500 licence and $10,450 annual support per processor, i.e. 22%; list prices); Oracle, "Technical Support Policies," https://www.oracle.com/support/policies.html, n.d.; retrieved 2026-12-30.
[^orcl-aiworld]: Oracle, "Oracle Database@Google Cloud adds new Oracle AI Database services," https://www.oracle.com/news/announcement/ai-world-oracle-database-at-google-cloud-adds-new-oracle-ai-database-services-2025-10-14/, published 2025-10-14; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^orcl-azure]: Oracle, "Oracle Database@Azure powers cloud migrations for organizations across the world," https://www.oracle.com/news/announcement/ai-world-oracle-database-at-azure-powers-cloud-migrations-for-organizations-across-the-world-2025-10-14/, published 2025-10-14; retrieved 2026-11-01.
[^neon-deal]: Databricks, "Databricks Agrees to Acquire Neon to Deliver Serverless Postgres for Developers + AI Agents," https://www.databricks.com/company/newsroom/press-releases/databricks-agrees-acquire-neon-help-developers-deliver-ai-systems, published 2025-05-14 (more than 80% of databases on Neon created automatically by AI agents, from Neon's internal telemetry; company-stated); TechCrunch, "Databricks to buy open source database startup Neon for $1B," https://techcrunch.com/2025/05/14/databricks-to-buy-open-source-database-startup-neon-for-1b/, published 2025-05-14 (~$1B; press-reported); retrieved 2026-12-30.
[^neon-arch]: Neon, "Neon architecture" (docs), https://neon.tech/docs/introduction/architecture-overview, n.d.; Neon blog, "Get page at LSN," https://neon.com/blog/get-page-at-lsn, n.d.; retrieved 2026-11-01.
[^db-7b]: Databricks, "Databricks Grows >80% YoY, Surpasses $7B Revenue Run-Rate, Scales Lakebase, Genie and Unity AI Gateway," https://www.databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales, published 2026-08-13; retrieved 2026-11-01. Company-stated run-rate, unaudited.
[^crunchy]: Snowflake Inc., Form 10-Q for the quarter ended 2025-10-31 (Crunchy Data consideration $164.5M), https://www.sec.gov/Archives/edgar/data/1640147/000164014725000211/snow-20251031.htm, published 2025-12; TechCrunch, "Snowflake to acquire database startup Crunchy Data," https://www.techcrunch.com/2025/06/02/snowflake-to-acquire-database-startup-crunchy-data/, published 2025-06-02; retrieved 2026-11-01.
[^sf-pg]: Flexera, "Snowflake Summit 2026 recap," https://www.flexera.com/blog/perspectives/snowflake-summit-2026/, published 2026-06; Snowflake engineering blog, "How we pushed CDC into Postgres, and turned replication into clockwork," https://www.snowflake.com/en/blog/engineering/postgres-to-snowflake-replication-mirroring/, published 2026-10-20; retrieved 2026-11-01.
[^electric]: InfoWorld, "Databricks acquires Electric to bring local Postgres databases to agentic apps," https://www.infoworld.com/article/4209184/databricks-acquires-electric-to-bring-local-postgres-databases-to-agentic-apps.html, published 2026-08-11; retrieved 2026-11-01.
[^mooncake]: Databricks, "Mooncake Labs joins Databricks to accelerate vision for Lakebase," https://www.databricks.com/blog/mooncake-labs-joins-databricks-accelerate-vision-lakebase, published 2025-10; retrieved 2026-11-01.
[^supabase-e]: TechCrunch, "Supabase nabs $5B valuation four months after hitting $2B," https://techcrunch.com/2025/10/03/supabase-nabs-5b-valuation-four-months-after-hitting-2b/, published 2025-10-03; retrieved 2026-11-01. Press-reported.
[^supabase-f]: Orrick, "Supabase Raises $500 Million at $10.5 Billion Valuation to Accelerate Lead in Agentic Infrastructure," https://www.orrick.com/en/News/2026/06/Supabase-Raises-500-Million-at-10-5-Billion-Valuation-to-Accelerate-Lead-in-Agentic-Infrastructure, published 2026-06; retrieved 2026-11-01. Press-reported (counsel announcement).
[^supabase-turso]: SiliconANGLE, "Database startup Supabase raises $150M, acquires Turso," https://siliconangle.com/2026/10/02/database-startup-supabase-raises-150m-acquires-turso/, published 2026-10-02; NBR, "Supabase raises another US$150m," https://www.nbr.co.nz/tech/supabase-raises-another-us150m/, published 2026-10-03 (reported $10.65B, single source; superseded); Verdict, "Supabase raises $150M and acquires Turso," https://www.verdict.co.uk/supabase-150m-funding-turso-acquisition/, published 2026-10-05 (GIC lead; no valuation disclosed); retrieved 2026-12-03. Usage figures company-stated. BARC Deal Radar still listed Turso as "planned" on 2026-11-25 (https://barc.com/?p=162184).
[^planetscale]: PlanetScale, "PlanetScale for Postgres is now GA," https://planetscale.com/blog/planetscale-for-postgres-is-generally-available, published 2025; InfoQ, "PlanetScale Metal Postgres," https://infoq.com/news/2025/10/planetscale-metal-postgres, published 2025-10; retrieved 2026-11-01.
[^vitess]: Cloud Native Computing Foundation, "CNCF announces Vitess graduation," https://www.cncf.io/announcements/2019/11/05/cloud-native-computing-foundation-announces-vitess-graduation/, published 2019-11-05; retrieved 2026-11-01.
[^citus]: Microsoft, "Microsoft acquires Citus Data, re-affirming its commitment to open source and accelerating Azure PostgreSQL performance and scale," https://blogs.microsoft.com/blog/2019/01/24/microsoft-acquires-citus-data-re-affirming-its-commitment-to-open-source-and-accelerating-azure-postgresql-performance-and-scale/, published 2019-01-24; retrieved 2026-11-01.
[^horizondb]: Microsoft Azure blog, "Azure at Microsoft Ignite 2025: all the intelligent cloud news explained," https://azure.microsoft.com/en-us/blog/azure-at-microsoft-ignite-2025-all-the-intelligent-cloud-news-explained/, published 2025-11; retrieved 2026-11-01 (Azure HorizonDB preview).
[^dsql-ga]: AWS, "Amazon Aurora DSQL is now generally available," https://aws.amazon.com/about-aws/whats-new/2025/05/amazon-aurora-dsql-generally-available, published 2025-05-27; retrieved 2026-11-01.
[^pg-jsonb]: PostgreSQL Global Development Group, "PostgreSQL 9.4 release notes," https://www.postgresql.org/docs/release/9.4.0/, published 2014-12-18; retrieved 2026-11-01 (canonical citation).
[^pgvector]: PostgreSQL Global Development Group, "pgvector 0.8.0 Released!," https://www.postgresql.org/about/news/pgvector-080-released-2952/, published 2024-11; retrieved 2026-11-01.
[^pg18]: PostgreSQL Global Development Group, "PostgreSQL 18 Released!," https://www.postgresql.org/about/news/postgresql-18-released-3142/, published 2025-09-25; retrieved 2026-11-01.
[^redis]: Phoronix, "Redis 8.0 Released: Now Tri-Licensed With AGPLv3," https://www.phoronix.com/news/Redis-8.0-Goes-AGPLv3, published 2025-05-01; SD Times, "Open source wins again! Redis adds GNU AGPL license to its offering," https://sdtimes.com/os/open-source-wins-again-redis-adds-gnu-agpl-license-to-its-offering/, published 2025-05; retrieved 2026-11-01.
[^redis-2024]: Redis, "Redis Adopts Dual Source-Available Licensing," https://redis.io/blog/redis-adopts-dual-source-available-licensing/, published 2024-03-20; retrieved 2026-11-01 (canonical citation, not live-fetched).
[^redis-g]: Redis Labs via Business Wire, "Redis Labs Raises $110 Million Led by Tiger Global Management," https://www.businesswire.com/news/home/20210407005330/en/Redis-Labs-Raises-110-Million-Led-by-Tiger-Global-Management, published 2021-04-07 (also https://redis.io/press/redis-labs-110-million-series-g-led-by-tiger-global/); retrieved 2026-12-03. Company-stated valuation "more than $2 billion"; SoftBank Vision Fund 2 and TCV participated; a separate $200M secondary is not part of the round. CEO per the Redis leadership page, https://redis.io/company/team/, retrieved 2026-12-30.
[^valkey]: Linux Foundation, "Linux Foundation Launches Open Source Valkey Community," https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community, published 2024-03-28; retrieved 2026-11-01 (canonical citation, not live-fetched; list of backers per the announcement).
[^scylla]: ScyllaDB, "Why We're Moving to a Source Available License," https://www.scylladb.com/2024/12/18/why-were-moving-to-a-source-available-license/, published 2024-12-18; retrieved 2026-12-30. Effective with ScyllaDB Enterprise 2025.1; version 6.2 is the last AGPL release.
[^crdb-license]: Cockroach Labs, "Enterprise license update," https://cockroachlabs.com/enterprise-license-update, published 2024-08-15; SiliconANGLE, https://siliconangle.com/2024/08/15/cockroach-labs-changes-self-hosting-license-single-enterprise-model/, published 2024-08-15; retrieved 2026-11-01.
[^crdb-f]: CNBC, "Software start-up Cockroach Labs doubles valuation in latest funding," https://www.cnbc.com/2021/12/16/software-start-up-cockroach-labs-doubles-valuation-in-latest-funding.html, published 2021-12-16; retrieved 2026-11-01 (matches `data/private_funding.csv`).
[^matrix-docs]: Pages behind the rechecked cells in Figure 29.9, retrieved 2026-12-30. EDB: Bain Capital case study (2022 majority recapitalisation alongside Great Hill Partners; status active), https://baincapital.com/technology/case-studies/edb.html; EDB Postgres AI documentation, https://www.enterprisedb.com/docs/edb-postgres-ai/latest/. Valkey: "Introducing Vector Search To Valkey," https://valkey.io/blog/introducing-valkey-search/, published 2025-07-07. Couchbase: BSL 1.1 per its IPO prospectus, https://www.sec.gov/Archives/edgar/data/1845022/000119312521221914/d73036d424b4.htm, dated 2021-07-21; AI Data Plane general availability, https://www.nasdaq.com/press-release/couchbase-launches-ai-data-plane-operational-data-foundation-agentic-enterprise-2026, published 2026-06-30, and documentation release notes (formerly AI Services), https://docs.couchbase.com/ai/reference/release-notes.md. CockroachDB: v25.4 release notes, https://www.cockroachlabs.com/docs/releases/v25.4. Yugabyte: Series C blog (over $1.3B, company-stated), https://www.yugabyte.com/blog/yugabyte-raises-188-million-series-c-to-make-distributed-sql-ubiquitous/, published 2021-10-28; pgvector documentation, https://docs.yugabyte.com/stable/additional-features/pg-extensions/extension-pgvector/. TiDB: vector search documentation, https://docs.pingcap.com/ai/vector-search-overview/. ScyllaDB: vector search general availability, https://www.scylladb.com/press-release/scylladb-brings-massive-scale-vector-search-to-real-time-ai/, published 2026-01-20; documentation (ScyllaDB Cloud only), https://docs.scylladb.com/manual/stable/features/vector-search.html. Aerospike: funding release ("growth capital"), https://aerospike.com/news/aerospike-closes-109m-in-growth-capital-from-sumeru-equity-partners/, published 2024-04-04; TechCrunch (calls it a Series E), https://techcrunch.com/2024/04/04/aerospike-raises-100m-for-its-real-time-database-platform-to-capitalize-on-the-ai-boom/, published 2024-04-04; Database 8.2.1 release notes, https://aerospike.com/docs/database/release/8-2-1.md, published 2026-12-10.
[^edb-altinity]: EDB, "EDB Acquires Altinity to Bring Together the Two Leading Open Source Databases, Advancing Its Sovereign AI Data System and Reducing Overall Costs for Customers," https://enterprisedb.com/press-releases/edb-acquires-altinity-bring-together-two-leading-open-source-databases-advancing-its, published 2026-11-05; retrieved 2026-12-30. Altinity sells software, managed services and support for ClickHouse; no price in the release.
[^yb-license]: Yugabyte, "Why We Changed YugabyteDB Licensing to 100% Open Source," https://www.yugabyte.com/blog/why-we-changed-yugabyte-db-licensing-to-100-open-source/, published 2019-07; retrieved 2026-11-01.
[^couchbase]: Couchbase, "Haveli Investments Completes Acquisition of Couchbase," Form 8-K Exhibit 99.1, https://www.sec.gov/Archives/edgar/data/1845022/000114036125035929/ef20055964_ex99-1.htm, published 2025-09-24; announcement, Form 8-K Exhibit 99.1, https://www.sec.gov/Archives/edgar/data/1845022/000119312525143735/d934361dex991.htm, published 2025-06-20; IPO price of $24.00, prospectus, https://www.sec.gov/Archives/edgar/data/1845022/000119312521221914/d73036d424b4.htm, dated 2021-07-21; retrieved 2026-12-30. $24.50/share cash; all-cash transaction valued at approximately $1.5B (disclosed).
[^datastax]: DBTA, "IBM Officially Closes Acquisition of DataStax," https://www.dbta.com/Editorial/News-Flashes/IBM-Officially-Closes-Acquisition-of-DataStax-169711.aspx, published 2025-05/06; retrieved 2026-11-01. Announced 2025-02-25, closed 2025-05-28; value undisclosed. June 2022 round ($115M at a $1.6B valuation, press-reported): TechCrunch, https://techcrunch.com/2022/06/15/datastax-proves-its-still-possible-to-raise-nine-figures-at-higher-valuation-in-2022, published 2022-06-15; retrieved 2026-12-30.
[^singlestore]: SingleStore, "A New Chapter for SingleStore: Accelerating Our Growth with Vector Capital," https://www.singlestore.com/blog/a-new-chapter-for-singlestore-accelerating-our-growth-with-vector-capital/, published 2025-10-16 (buyout closed); "SingleStore Announces Growth Buyout Led by Vector Capital," https://www.singlestore.com/media-hub/releases/singlestore-announces-growth-buyout-led-by-vector-capital/, published 2025-09-10 (majority ownership; terms not disclosed); 2022 valuation, https://www.singlestore.com/blog/celebrating-singlestore-successes/, published 2022-07 (company-stated); retrieved 2026-12-30. ~$500M equity per people familiar: Bloomberg, https://www.bloomberg.com/news/articles/2025-09-10/google-and-dell-backed-singlestore-nears-sale-to-vector-capital, published 2025-09-10; retrieved 2026-11-01 (press-reported, not company-stated).
[^portworx]: AI Data Atlas dataset `data/ma_deals.csv`, Pure Storage (now Everpure)–Portworx row (announced 2020-09-16, ~$370M, company announcement); confirmed by live search for Ch 39 per `meta/verified-facts.md` item 22; retrieved 2026-12-03.
[^everpure-di]: Techzine, "Stop vectorizing garbage: inside Everpure's smart AI data pipeline," https://www.techzine.eu/blogs/infrastructure/144105/stop-vectorizing-garbage-inside-everpures-smart-ai-data-pipeline/, published 2026-06; Computer Weekly, "Everpure aims to bridge AI data gap with Universal Data Intelligence," https://www.computerweekly.com/news/366644438/Everpure-aims-to-bridge-AI-data-gap-with-Universal-Data-Intelligence, published 2026-06; retrieved 2026-11-01.
[^mdb-q3]: MongoDB, Inc., "MongoDB, Inc. Announces Third Quarter Fiscal 2027 Financial Results," Form 8-K Exhibit 99.1, https://www.sec.gov/Archives/edgar/data/1441816/000162828026076462/mdb-103126xex991xrelease.htm, and Exhibit 99.2 (management quarterly overview), https://www.sec.gov/Archives/edgar/data/1441816/000162828026076462/q3managementcommentary-leg.htm, published 2026-12-01; retrieved 2026-12-30. Q3 FY2027 = Aug–Oct 2026; revenue, operating income and net income GAAP; non-GAAP gross margin, non-GAAP operating income and FCF non-GAAP; customer counts and Atlas growth company-stated; guidance company guidance. Interim CEO named in the release. The full-year Atlas growth forecast of approximately 28% (previously 27%) is company guidance in Exhibit 99.2.
[^mdb-10q-q3]: MongoDB, Inc., Form 10-Q for the quarter ended 2026-10-31, https://www.sec.gov/Archives/edgar/data/0001441816/000162828026076464/mdb-20261031.htm, filed 2026-12; retrieved 2026-12-03. Note 8 (Atlas-related revenue $605,416 thousand for the quarter); Note 12, subsequent events (Firebolt Analytics Inc. acquired 2026-11-16 for total consideration of approximately $164M in cash, net of approximately $85M cash acquired, subject to customary adjustments; purchase price allocation to be completed in Q4 FY2027). GAAP disclosure; the ~$249M gross figure is our arithmetic.
[^mdb-q1]: MongoDB, Inc., "MongoDB, Inc. Announces First Quarter Fiscal 2027 Financial Results," Form 8-K Exhibit 99.1, https://www.sec.gov/Archives/edgar/data/1441816/000162828026038798/mdb-043026xex991xrelease.htm, published 2026-05-28; Form 10-Q for the quarter ended 2026-04-30 (Atlas share of revenue), https://www.sec.gov/Archives/edgar/data/1441816/000162828026039150/mdb-20260430.htm; retrieved 2026-12-30. Q1 FY2027 (Feb–Apr 2026) revenue $687.6M (+25%, GAAP); Atlas +29% and 75% of revenue (company-stated); FY2027 guide raised to $2.92–2.96B.
[^mdb-firebolt]: MongoDB blog, "MongoDB acquires Firebolt," https://mongodb.com/company/blog/news/mongodb-acquires-firebolt, published 2026-11-17; Calcalist, https://www.calcalistech.com/ctechnews/article/anq8b3yg3, published 2026-11-17 (price well below the 2022 $1.4B valuation; ~$270M raised in total; press-reported); `meta/verified-facts.md` item 24; retrieved 2026-12-03.
[^ch-xata]: ClickHouse blog, "ClickHouse Managed Postgres is generally available, and ClickHouse acquires Xata," https://clickhouse.com/blog/managed-postgres-ga-xata-acquisition, published 2026-11-09; ITPro, https://www.itpro.com/business/acquisition/clickhouse-expands-enterprise-platform-with-xata-acquisition, ~2026-11-09; retrieved 2026-12-03. Terms undisclosed; Managed Postgres GA on AWS, GCP in private preview (company-stated).
[^ignite26]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/, published 2026-11-17; retrieved 2026-12-03. Azure HorizonDB GA; AI features and Fabric mirroring in preview (company-stated).
[^orcl-ceo]: Oracle Corporation, "Oracle Corporation Announces Promotion of Clay Magouyrk and Mike Sicilia to CEOs; Safra Catz Appointed Executive Vice Chair of the Board of Directors," https://investor.oracle.com/investor-news/news-details/2025/Oracle-Corporation-Announces-Promotion-of-Clay-Magouyrk-and-Mike-Sicilia-to-CEOs-Safra-Catz-Appointed-Executive-Vice-Chair-of-the-Board-of-Directors/default.aspx, published 2025-09-22; both appeared as co-CEOs at Oracle's Nashville groundbreaking, https://oracle.com/news/announcement/oracle-celebrates-groundbreaking-on-future-global-headquarters-in-nashville-2026-11-10/, 2026-11-10; retrieved 2026-12-03.
[^couchbase-fy25]: Couchbase, Inc., "Couchbase Announces Fourth Quarter and Fiscal 2025 Financial Results," https://www.couchbase.com/press-releases/couchbase-announces-fourth-quarter-and-fiscal-2025-financial-results/, published 2025-02-25; Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/1845022/000184502225000005/base-20250225xexx991.htm; retrieved 2026-12-03. GAAP; FY2025 = Feb 2024–Jan 2025; revenue $209.5M (+16%), subscription $200.4M.
[^planetscale-c]: PlanetScale via Business Wire, PlanetScale $50M Series C led by Kleiner Perkins, https://www.businesswire.com/news/home/20211116005566/en, published 2021-11-16; retrieved 2026-12-03. Company-stated; total raised $105M; valuation not disclosed; no later priced round found.
[^aaif]: Linux Foundation, "Agentic AI Foundation Surpasses 300 Members in Less Than One Year," https://www.linuxfoundation.org/press/agentic-ai-foundation-surpasses-300-members-in-less-than-one-year, published 2026-10-22; retrieved 2026-12-03.
