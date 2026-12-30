=== models B
title: Data models and distribution: what data looks like and how many machines hold it
toc: Data models and distributed databases
lead: No model is cheap for every question, and no way of spreading data is free. Relational is still the default, and it keeps absorbing the others’ good ideas.
refs: 2, 4, 29, 42
src: Stack Overflow Developer Survey 2024 and 2025 (via Ch 2 of the full atlas); cross-region round trips are the medians published by Azure (retrieved 2026-12-30).

| Model | Think of | Good at | Bad at | Examples |
|---|---|---|---|---|
| Relational | Tables that refer to one another | Transactions, queries that combine data in any way | Scaling out at extreme size | Oracle, PostgreSQL |
| Document | A stack of JSON files | Application objects whose structure varies | Complex joins across documents | MongoDB |
| Key-value | Lockers: give a number, get the item | Very fast single reads and writes | Anything but “fetch by number” | Redis, DynamoDB |
| Wide-column | A big table that can always add columns | Massive writes, reads by primary key | Ad hoc analysis | Cassandra, Bigtable |
| Graph | Dots and lines | Many-hop links: fraud rings, ownership chains | Totals over a whole table | Neo4j |
| Time series | A journal with timestamps | Monitoring, IoT, market data | Frequent changes to history | InfluxDB, Timescale |
| Search | The index at the back of a book | Keywords, ranking by relevance | Strongly consistent transactions | Elasticsearch |
| Vector | Coordinates of meaning | Finding similar meaning | Exact matches and totals | Pinecone, pgvector |

:::cols c2
### Why SQL always wins in the end
Object, XML, document, key-value and vector databases each opened up a market; the relational engines then turned the useful part into a feature. Postgres today stores tables, JSON, geographic data and vectors, and was the database developers used most in both 2024 and 2025.

|||
### What that means for an investment view
A brand-new data model is rarely a lasting moat. More reliable are a way of delivering it (MongoDB’s Atlas), an order-of-magnitude lead in performance (ClickHouse), or control of permissions and meaning. Ask first: when will Postgres add this?
:::/cols

## Why use many machines: too big for one, must not stop, must be in several places

**Sharding** cuts the data up, for capacity. **Replication** keeps several copies, for availability. **Consensus** (Paxos, Raft) gets a majority of the copies to agree on the order of writes. Its price is that every write waits for a majority to confirm. With three copies that means the nearest one: about 70 ms for a round trip between the US coasts, about 85 ms across the Atlantic. If the user is far from the leader, add another round trip, for about 150 ms in all.

| Choice | When the network splits | Normally | Examples | Suits |
|---|---|---|---|---|
| Consistency first | The minority side refuses service | One more round trip | Spanner, CockroachDB, TiDB, Aurora DSQL | Ledgers, inventory, identity |
| Availability first | Both sides keep writing, reconcile later | Low latency first | Dynamo-style, Cassandra | Shopping carts, likes, logs |
| One primary, asynchronous copy | A failover may lose the last few seconds | Simplest and fastest | Traditional Postgres, MySQL | The great majority of enterprise applications |

:::note
**The technology is mature; the business is still a niche.** For most applications a single Postgres node is enough. The route that really took share is a different one: Aurora and Neon keep one writer and hand the log and data pages to distributed storage, which allows clones in seconds and scaling to zero when idle.
:::

:::ev
The data model sets the I/O pattern: key-value and graph mean small random reads, analytics means large sequential scans, and vector search lies in between. The “log is the database” design moves durability from block storage arrays to object storage and log services: a long-term risk for traditional database storage, and also a new opening.
:::

=== pic-raft B
title: How long a cross-ocean write really waits
toc: Picture · How long a cross-ocean write waits
lead: With three copies, the wait is set by the one nearest the leader, not by the farthest. Whom you put the leader next to matters more than buying more machines.
refs: 4
src: Round trips are the inter-region medians published by Azure, averaged over both directions; the commit rule is in the Raft paper.
see: Raft animation https://raft.github.io/; Azure latency table https://learn.microsoft.com/en-us/azure/networking/azure-network-latency

{{pic:raft|How long the same write takes under three placements. Across: the three sites. Down: time. Each slanted line is one message in flight.}}

{{rows:raft}}

**Worked example.** A wallet service with 5,000 payments a second puts each customer’s leader on that customer’s continent. European customers’ wait falls from about 152 ms to about 84 ms without buying a single machine. The price is slower transfers between continents, because the leaders of the two accounts are in different places.

:::key
Like a board of directors spread over several countries: two of three votes are enough, so you wait only for the colleague in the nearest time zone. Where the comparison fails: directors can delegate, copies cannot. They really have to be asked about every single write.
:::

:::status
**Documented**: the majority rule, the round-trip times. **Simplified**: one copy per site; disk writes, queueing and clock waits are ignored. **Inferred**: the three totals are calculated from the latency table.
:::

=== internals B
title: Inside a database: a storage engine plus a compiler
toc: Inside a database
lead: The upper half compiles SQL into an execution plan; the lower half decides how bytes reach the disk. Most arguments about performance concern only one of the two.
refs: 3
src: Explains mechanisms; no time-sensitive figures.

{{flow:
SQL statement|what you want
→Parse|check the syntax, build a tree
→!Optimize|list many ways, estimate the costs, pick the cheapest
→Execute|scan, filter, join, total
→Storage engine|pages, indexes, cache, log
}}

:::cols c2
### The optimizer is a compiler
One SQL statement can be run in thousands of different orders. From statistics the optimizer estimates how many rows each step will produce, then picks the plan with the lowest total cost. Its greatest weakness is a **wrong row estimate**: one bad guess can make a plan ten or even a hundred times slower. That is often why “the database suddenly got slow”.

|||
### Write the log first, change the data later
To commit a transaction, the database only has to append the change to the **write-ahead log (WAL)** and confirm that it is on disk; the data pages can wait. After a power cut it replays the log. So commit latency is essentially log-flush latency, which is a property of the storage. The log later also became the source for CDC.
:::/cols

{{dia:btree_lsm|A B-tree pays its cost at write time; an LSM-tree postpones it to background merging. Compare a file system that updates in place with a flash translation layer that writes elsewhere and reclaims later.}}

| | B-tree | LSM-tree |
|---|---|---|
| Used in | PostgreSQL, MySQL InnoDB, Oracle, SQL Server | RocksDB, Cassandra, and underneath quite a few distributed databases |
| Strengths | Steady reads, good range queries | High write throughput, good compression, kind to flash |
| Price | Random writes, gaps inside pages | Background merging takes up I/O; a read may check several levels |

:::cols c2
### ACID: four promises
**Atomicity**: all or nothing. **Consistency**: no constraint is broken. **Isolation**: concurrent transactions do not disturb each other. **Durability**: once confirmed, never lost. Isolation can be turned down for speed, and many production incidents happen because nobody knew what the default level was.

|||
### MVCC: readers do not block writers
Every change creates a new version and readers keep seeing the old snapshot. The benefit: a report never holds up an order. The price: old versions must be cleaned up. PostgreSQL leaves them in the table and relies on vacuum, which is also its most common operational pain.
:::/cols

:::key
The question that earns the most trust with a database engineer: “What is your write amplification, and does compaction keep up with peak writes?”
:::

=== pic-internals B
title: Nothing lost, no one waiting: the log and versions
toc: Picture · The log and row versions
lead: A commit writes only a very small log entry; the data page can wait. A change leaves the old version behind, so whoever is reading does not have to wait.
refs: 3
src: PostgreSQL 19 documentation, “Write-Ahead Logging”, “Concurrency Control”, “Database Page Layout” (retrieved 2026-12-30).
see: Write-ahead logging https://www.postgresql.org/docs/current/wal-intro.html; Row versions https://www.postgresql.org/docs/current/mvcc-intro.html

{{pic:wal|Four moments of one change. In frames 2 and 3 “committed” is already sent but the page on disk is still old: only the log can save it.}}

{{pic:mvcc|Two versions of one row. The report started early and keeps the old one; the payment does not wait; a new query sees the new one.}}

{{rows:wal,mvcc}}

:::status
**Documented**: log before data pages; reads and writes do not block each other; VACUUM reclaims old versions. **Simplified**: three rows per page, one log entry. **Comparison**: first the journal, then the general ledger at month end. It falls short in one way: after a power cut a database really does work through its journal again.
:::

=== columnar B
title: Analytical engines: columnar storage, and storage separated from compute
toc: Columnar storage and separated compute
lead: Analytics is fast because it reads fewer bytes; cloud warehouses make money because they bill compute and data separately.
refs: 5, 26
src: Snowflake SIGMOD 2016 paper; worked example from Ch 5 of the full atlas, with 1 billion rows, 50 columns and 8 bytes per value.

{{dia:row_col|In a columnar layout a query touches only the columns it needs, and similar values sit together, so they compress better.}}

:::cols c3
### Read less
A sales table of 1 billion rows and 50 columns means scanning about 400 GB in row layout. For just 3 columns, a columnar layout reads about 24 GB, and less once compressed.

|||
### Work in batches
Vectorized execution handles about a thousand values at a time, keeping the CPU cache and SIMD units busy. DuckDB, ClickHouse, Photon and Velox all work this way.

|||
### Skip
Every block of data records its minimum and maximum, and blocks that cannot match are skipped. The better sorted the data, the more can be skipped.
:::/cols

{{dia:decouple|On the left, scaling means moving data; on the right, it means starting one more cluster. Elasticity, isolation and pay-per-use all come from the same design decision.}}

## Why this was Snowflake’s breakthrough

- **No more paying for the peak.** Start a large cluster for the month-end close, then shut it down. Teradata-era customers bought hardware for the busiest day of the year.
- **No one gets in anyone’s way.** Finance reports and data science use their own compute clusters on the same data and no longer queue.
- **It made the revenue model possible.** Billing by the second makes sense only if compute can be switched on and off. The architecture is what consumption pricing rests on.
- **Compare:** a fabless company that rents foundry capacity as needed instead of building its own fab.

:::cols c2
### What happened next
BigQuery (whose predecessor Dremel had separated the two even earlier), Redshift RA3 and Databricks all arrived at the same place. The engine itself is also coming apart into open-source components: Arrow for the memory format, Velox and DataFusion for execution, Parquet and Iceberg for storage. Performance is becoming a commodity.

|||
### The gap that remains
Object storage is cheap but slow, so every engine caches on local SSDs. The first query on cold data and small reads of metadata files are still limited by the latency of object storage.
:::/cols

:::ev
Once storage and compute are separate, storage changes from “part of the database” to “a base that engines rent”. Everpure’s role changes with it: outside the cloud it has to offer object semantics like S3’s, with lower latency and higher throughput per client than S3.
:::

=== files B
title: File formats: Parquet, Arrow and the challengers of the AI era
toc: File formats: Parquet, Arrow, Lance
lead: Choosing a file format means choosing an I/O pattern. Parquet is the default container for analytical data, but the random reads that AI training needs are its weak spot.
refs: 6, 24
src: Mechanisms and history; the status of the formats was checked for Ch 6 of the full atlas (as of late 2026).

| Format | Role | Layout | Best for | Key point |
|---|---|---|---|---|
| CSV / JSON | Exchange | Text, row by row | Small data that people can read | No types or statistics; parsing burns CPU |
| Avro | Streaming records | Binary, row by row | Kafka messages, write buffers | The schema travels with the data and evolves easily |
| ORC | Analytics | Columnar | The early Hive ecosystem | Close to Parquet, smaller ecosystem |
| **Parquet** | Analytics | Columnar | Data lakes, exchange between warehouses | Created by Twitter and Cloudera in 2013; the de facto standard |
| **Arrow** | Memory | Columnar | Zero-copy handover between engines | The format of data “in motion”, not for long-term storage |
| Lance, Vortex, Nimble | AI and multimodal | Columnar, tuned for random access | Training shuffles, vectors, large objects | Beat Parquet on certain access patterns |

:::cols c2
### How a Parquet file is read
1. Read the **footer** at the end of the file for the schema and the minimum and maximum of each section.
2. **Skip** the row groups that cannot match the filter.
3. Fetch only the **column chunks** needed and decompress them page by page.

So one query becomes a few small reads plus some large range reads. With many files, the small reads become the bottleneck.

|||
### Why fetching row by row is slow
Training a large model means shuffling the samples at random. Parquet compresses by page, so fetching one row means decompressing whole pages, possibly across several columns. Formats such as Lance avoid that waste with finer indexes and encodings. To win, a challenger must not only be faster but also be supported by every engine, and that is Parquet’s real moat.
:::/cols

## The format decides what load storage sees

| Situation | What storage sees | Key metric |
|---|---|---|
| Scanning a large Parquet table | Large range reads in parallel | Throughput (GB/s) |
| Opening thousands of small files | Many metadata and footer reads | Small-object latency, LIST speed |
| Lance-style training shuffle | Small random reads, highly concurrent | IOPS and tail latency |
| Streaming writes | Small files, continuously | Number of write requests, bandwidth for compaction |

:::key
Parquet is what data looks like **at rest**; Arrow is what it looks like **in motion**. One is like a standard package, the other like a bus protocol.
:::

:::ev
The “small-files problem” is the best icebreaker: it slows queries, raises request fees and bloats metadata, and almost every lakehouse customer has met it. A storage vendor that can show measured numbers for small-object latency and compaction bandwidth has earned its place in the technical conversation.
:::

=== pic-parquet B
title: Cutting a Parquet file open
toc: Picture · Cutting a Parquet file open
lead: Read the table of contents at the end, skip the large sections that do not matter, then take just a few columns. A 400 GB question is answered by reading about 1 GB.
refs: 5, 6
src: Apache Parquet format specification (suggests row groups of 512 MB–1 GB and pages of 8 KB); data volumes are our calculation.
see: Parquet’s own diagram of the file layout https://parquet.apache.org/docs/file-format/

{{pic:parquet|Top: the real order of things in the file; orange is what this query actually reads. Bottom: how much data each of three ways reads, on one scale.}}

{{rows:parquet}}

**Why sorting is worth so much.** The step from 24 GB to 1 GB depends entirely on each row group holding only one stretch of dates. Had the data not been sorted by date when it was written, every row group would span two years and none could be skipped. That is why tuning a lakehouse often means rearranging the data, not changing the engine.

:::key
Like a ledger bound by month: check the contents, turn to July, and read only the “amount” column. Where the comparison fails: you can copy a single line from a ledger, but fetching one row of Parquet still means decompressing fifty pages.
:::

:::status
**Documented**: file layout, contents of the footer, suggested sizes. **Simplified**: only four row groups are drawn and compression is ignored (it would shrink all three numbers alike). **Inferred**: the data volumes and “about 1,024 times” are our calculation.
:::

=== tables B
title: Open table formats: how Iceberg and Delta turn files into tables
toc: Open table formats: Iceberg and Delta
lead: A folder full of Parquet is not a table. A table format adds a layer of metadata and one atomic swap, and only then do you get transactions, past versions and safe schema changes.
refs: 7
src: TechCrunch 2024-08-14 (the Tabular price is press-reported; the WSJ gave a range of $1–2B); Apache Iceberg and Delta Lake documentation.

{{dia:iceberg|Two designs for the same problem: data files are never changed; only the record of “which version is current” is replaced.}}

:::cols c2
### Three hard problems, one mechanism
- **No one may see half of a multi-file write**: new files stay invisible until the commit.
- **Readers need a stable snapshot**: they read one version, untouched by later writes.
- **Changing a field must not break old data**: metadata tracks each column by a permanent ID.

When two writers collide, the later one finds that the pointer has moved, re-reads and tries again. This is called optimistic concurrency control.

|||
### What comes with it
- **Time travel**: query an old snapshot, for audits or to reproduce model training.
- **Hidden partitioning**: users need not know how the data is split.
- **Row-level deletes**: rows vanish without rewriting the whole table. The physical deletion GDPR requires also means merging files and expiring old snapshots.

The principle is that of an array snapshot: only the changed part is new.
:::/cols

## How the format war ended

| When | What happened | Why it matters |
|---|---|---|
| 2016–2019 | Uber builds Hudi, Netflix donates Iceberg, Databricks open-sources Delta | Three approaches side by side |
| 2024-06 | Databricks buys Tabular, the company of Iceberg’s creators, for ≈$2B (press-reported) | The format fight between rivals loses its point |
| 2024–2026 | Snowflake, AWS and Google write Iceberg natively; Delta can expose Iceberg metadata through UniForm; OneLake converts metadata | Convergence, not a single winner |

:::warn
“An open format means no lock-in” is wrong. The files can move; the permissions, lineage, pipelines and team skills cannot. Lock-in has only moved up, to the catalog.
:::

:::cols c2
### The unglamorous part that costs money
Streaming writes keep producing small files and old snapshots, so someone has to **merge files, expire snapshots and remove orphan files** regularly. It resembles garbage collection in an SSD, is the bulk of the cost of operating a lakehouse’s tables, and is where the managed services differ.

|||
### What to ask a customer
“Who maintains your tables? How often do you compact? How many days do you keep snapshots?” A customer who cannot answer is usually overpaying for small files, and the queries are slower than they should be.
:::/cols

:::ev
Delta commits, and designs that commit directly on storage without a catalog, depend on “conditional writes” in object storage; in Iceberg the catalog usually swaps the pointer. AWS S3 completed its conditional writes in August and November 2024. On-premises storage that claims S3 compatibility should be able to prove that of two concurrent commits exactly one succeeds.
:::

=== pic-commit B
title: Two engines race to commit, and why old snapshots take up space
toc: Picture · Racing commits and old snapshots
lead: Whoever swaps the catalog pointer first wins. Unless both changed the same files, the loser only has to rewrite a little metadata. Snapshots share files, so deleted data is not gone until the old snapshots expire.
refs: 7, 8, 15
src: Apache Iceberg specification, “Optimistic Concurrency” and snapshot expiration; Delta Lake protocol (retrieved 2026-12-30).
see: Iceberg specification https://iceberg.apache.org/spec/; Expiring snapshots https://iceberg.apache.org/docs/latest/maintenance/

{{pic:commit|Top: a commit that fails and then succeeds. Bottom: which files each of the four snapshots points to; the orange B holds the deleted customer’s record.}}

{{rows:commit}}

**What this means for compliance.** When a customer asks for personal data to be deleted, running a delete statement is only half the job. Three things remain to be confirmed: the old file has been rewritten, the old snapshots have expired, and backups and replicas have been cleaned as well. Ask a company “how many days do you keep snapshots?” and you know how far it is from real deletion.

:::status
**Documented**: compare-and-swap, retry after failure, physical deletion only after expiry. **Simplified**: the manifest list and manifest layers are left out; an engine can also write a “delete marker” instead of rewriting the file, but the old data stays on disk just the same. **Inferred**: the file counts are our calculation.
:::

=== pic-smallfiles B
title: Why small files slow everything down
toc: Picture · Why small files slow everything down
lead: The same amount of data gets slower the finer it is cut. The time is spent not on reading data but on opening one door after another.
refs: 7, 24
src: AWS S3 list prices (retrieved 2026-12-30); the times come from our own illustrative model.
see: Compacting small files in Iceberg https://iceberg.apache.org/docs/latest/maintenance/; S3 list prices https://aws.amazon.com/s3/pricing/

{{pic:smallfiles|Top: every little square is one real file, and the total area is the same on both sides. Bottom: orange is time spent opening files, blue is time spent actually reading data.}}

{{rows:smallfiles}}

**A tip for storage teams.** The orange part is set by two numbers: the latency of a single small read, and how many requests can be handled at once. Cut each request from 30 ms to 3 ms and opening takes only about 4 seconds, even without compaction. That is time a low-latency object store saves the customer directly, and the easiest metric to demonstrate on the spot.

:::key
Like moving house: the same belongings in 200 large boxes or in 5,760 envelopes. The drive is the same; loading and unloading takes dozens of times more effort. Where the comparison fails: an engine can carry hundreds of items at once, so the gap is several times, not dozens of times.
:::

:::status
**Documented**: each file’s footer is read before its data; the price per request. **Simplified**: exactly two requests per file and no cache. **Inferred**: all seconds and fees come from our model; another latency or concurrency would change them noticeably.
:::

=== catalog B
title: The catalog: the new strategic control point
lead: Every engine has to ask the catalog before it reads or writes an open table, so whoever runs the catalog controls commits, permissions and credentials.
refs: 8, 33
src: Product status as of 2026-12-03; Apache Polaris became a top-level project in 2026.

{{dia:catalog|The catalog sits between all the engines and all the data. It is both the registry and the gatekeeper.}}

## Two different things are called “catalog”

| | Technical catalog (metadata store) | Business catalog |
|---|---|---|
| What it answers | Where is the table, which version is current, who may read it | What is this data, who owns it, can it be trusted |
| On the read/write path? | **Yes**: if it is down, nothing can be queried | No: if it is down, only the descriptions are missing |
| Examples | Unity Catalog, Horizon / Polaris, AWS Glue, Google Lakehouse (formerly BigLake) | Collibra, Alation, Atlan |
| Buyer | Data platform team | Chief data officer, governance office |
| Situation | Every platform wants it, and often gives it away | Squeezed by the platforms’ “good enough” versions |

## How the main players play it

| Catalog | Owner | Strategy |
|---|---|---|
| Unity Catalog | Databricks | The broadest governance: tables, files, models, functions, agent traffic; open-sourced a version in 2024 |
| Horizon and Polaris | Snowflake | Polaris donated to Apache to win neutral ground; the rich governance stays in Horizon |
| Glue / S3 Tables | AWS | Tied to storage, almost free, keeps the compute on AWS |
| Knowledge Catalog | Google | Formerly Dataplex; its semantic model became generally available in November 2026, aimed at agents |
| OneLake catalog and Purview | Microsoft | Bundled with Fabric and Microsoft 365 |

:::cols c2
### Why it is worth fighting for
Along the way the catalog records who uses which data and where the data came from. Those traces of use and the business definitions are exactly the context agents need most when answering questions. Whoever has the catalog holds the ticket to the next layer of business.

|||
### What is open is the interface, not the control
The Iceberg REST catalog standard lets any engine connect. But it only specifies how to ask, not where the policies are kept. Fine-grained permissions, masking rules and lineage mostly cannot be moved directly from one catalog to another.
:::/cols

:::key
Think of the catalog as a **share registrar**: shares can be traded freely, but the register decides who is a shareholder.
:::

:::ev
The safest stance is to **feed** labels into catalogs, not to build yet another one. If Data Intelligence can write sensitivity labels into Unity Catalog and Horizon, it makes partners’ platforms more useful; if it is seen as a competing catalog, it hurts channel relationships (analysis based on public information, not a company plan).
:::

=== pipelines B
title: Data pipelines: ETL, ELT, CDC and “zero-ETL”
lead: What a pipeline really does is make copies. Every pattern answers three questions: where to transform, how often, and how to spot changes.
refs: 9, 10, 30
src: Fivetran announcement 2026-06; Salesforce announcement 2025-11-18; vendor price pages (as of late 2026).

| Pattern | How it works | When to use it | Compare |
|---|---|---|---|
| ETL | Transform first, then load | Sensitive data must be cleaned before it lands; warehouse compute is expensive | Refining at the mine |
| **ELT** | Load as is, then transform with SQL | The default in the age of the cloud warehouse | Shipping raw ore to a large smelter |
| **CDC** | Read the database log and capture every change | Freshness within minutes, without slowing the production database | Watching the live bank feed instead of reprinting the statement every night |
| Reverse ETL | Send results from the warehouse back to CRM and other systems | Put analysis in the hands of front-line staff | A refinery running its own deliveries |
| Zero-ETL | The vendor copies for you inside its own platform | All the data is in one cloud | Automatic bank sweeps: the money still moves |
| Zero-copy sharing | No copy; read access is granted directly | Working across companies and platforms | Handing over the key, not moving the furniture |

:::warn
“Zero-ETL” does not mean there is no pipeline. The vendor runs it for you, usually CDC plus a format conversion. What you save is engineering effort; what you pay is lock-in. What truly removes the copy is **zero-copy sharing**.
:::

:::cols c2
### Why ELT replaced ETL
In 2012 Amazon Redshift brought the price of a warehouse below $1,000 per TB per year, when AWS put the cost of building your own at $19,000–25,000. With compute cheap and elastic, it paid to store raw data first and process it at leisure instead of designing every transformation in advance. The markets of Fivetran and dbt were born from this.

|||
### Connectors: an asset and a liability
Fivetran and Airbyte both claim more than 700 connectors (company-stated). The difficulty is not copying but upkeep: whenever a source changes its interface something needs fixing, times several hundred sources. The number is a moat because a follower would have to pay the same maintenance bill; for the same reason it is a cost center.
:::/cols

## Why independent vendors have a hard time

| Pressure | What it looks like |
|---|---|
| Platform bundling | Databricks Lakeflow Connect, Snowflake Openflow and each cloud’s own tools are already “good enough” |
| Prices are hard to compare | Fivetran bills by monthly active rows, Informatica by processing units, Airbyte by volume; customers can hardly predict the bill |
| AI lowers the barrier to entry | With AI helping to write long-tail connectors, their cost falls |
| Consolidation | Fivetran and dbt Labs completed their merger on 2026-06-01, with ARR “approaching $600M” (company-stated); Informatica belongs to Salesforce |

:::key
Two things tell you whether a pipeline is sound: does running it again give the same result (**idempotence**), and can missing data be filled in, in order, after an error (**backfill**)?
:::

:::ev
The ingestion tool decides where data **lands**. Managed SaaS pipelines write to cloud storage by default; only tools that can be self-hosted (Airbyte, Confluent Platform, Spark) may use on-premises S3 as the landing zone.
:::

=== streaming B
title: Streaming: Kafka, Flink and writing straight to object storage
toc: Streaming: Kafka, Flink, object storage
lead: Kafka turned the log inside a database into a log the whole company shares. Now its own storage layer is moving from local disks to object storage.
refs: 11, 30
src: IBM announcement 2026-03-17; Confluent FY2025 10-K; AWS list prices for cross-zone traffic; AWS 2026-11-29 (S3 Tables PutRows).

{{dia:kafka|Written once, read by many, each on their own. The producer does not need to know who is consuming. P0–P2 are partitions.}}

:::cols c2
### Why it is needed
Without an event stream, ten systems that talk to each other need dozens of point-to-point connections. With a shared log, each system only writes once or reads once. A consumer that goes down resumes where it left off; nothing is lost as long as it is within the retention period.

|||
### Do not mix up the two roles
**Kafka moves** events; **Flink computes** on them. As events arrive, it keeps joining, totaling and counting over time windows, and makes sure each event counts exactly once. One is the conveyor belt, the other the inspection station on the belt.
:::/cols

## The great architecture migration: diskless Kafka

| | Classic Kafka | Straight to object storage (diskless) |
|---|---|---|
| Where the data sits | On each broker’s local disk, three copies across zones | Written directly to S3-type storage |
| Main cost | Cross-zone traffic (AWS: $0.01/GB in each direction), which can exceed compute at high volume | Storage and request fees, much cheaper |
| Latency | Milliseconds | Hundreds of milliseconds |
| Examples | Apache Kafka, Redpanda | WarpStream, Confluent Freight, AutoMQ, Redpanda Cloud Topics; the Kafka community has accepted KIP-1150 |

**Streams are turning into tables.** Confluent Tableflow and Redpanda Iceberg Topics write topics directly as Iceberg tables, shrinking the old “Kafka → job → data lake” to a single setting. AWS goes further: since November 2026 applications can use PutRows to write rows straight into Iceberg tables on S3.

:::cols c2
### How the business turned out
IBM bought Confluent at an enterprise value of about $11B (closed 2026-03-17), about 9.4 times FY2025 revenue of $1,166.7M. Revenue grew 21% that year, with a non-GAAP operating margin of 7.4%. This is the most important price reference for a streaming asset.

|||
### Why AI needs streams
When an agent acts on out-of-date data, the error is magnified. Blocking fraud, committing inventory and talking to customers all need context that is only seconds old. That was exactly IBM’s reason: real-time data for enterprise agents.
:::/cols

:::warn
Kafka is not an ordinary message queue. In a queue, a message is gone once it is taken; Kafka’s log is kept and can be replayed again and again.
:::

:::ev
Diskless designs make object storage the primary store for streaming data, which is a new workload for S3-compatible storage. Where users run Kafka themselves, write latency and small-object performance decide directly whether it works.
:::

=== pic-kafka B
title: Which bill diskless Kafka makes disappear
toc: Picture · Which bill diskless Kafka removes
lead: At high volume the largest item on a classic Kafka bill is often not the machines but data going back and forth between availability zones. Writing straight to object storage cuts that almost to zero, at the price of a few hundred milliseconds.
refs: 11
src: AWS EC2 and S3 list prices (retrieved 2026-12-30); KIP-1150 has the status “Accepted”; the example matches Ch 11 of the full atlas.
see: How Kafka replicates https://docs.confluent.io/kafka/design/replication.html; KIP-1150 https://cwiki.apache.org/confluence/display/KAFKA/KIP-1150%3A+Diskless+Topics

{{pic:kafka_cost|Top: how the same 1 GB/s of data crosses the boundaries between availability zones. Bottom: monthly network and request fees of the two designs, on one scale.}}

{{rows:kafka_cost}}

:::key
Like three warehouses that back each other up. The old way: truck every item three times and pay a toll at every bridge. The new way: put it in one public warehouse that has three branches of its own. Where the comparison fails: the public warehouse copies internally too, but that cost is already in its price.
:::

:::status
**Documented**: the prices of cross-zone traffic and requests, leader–follower replication. **Simplified**: one partition is drawn; machines and storage are not counted. **Inferred**: both monthly totals are our arithmetic on list prices, not any customer’s real bill.
:::

=== transform B
title: Transformation, orchestration and data quality
lead: Turning raw data into facts you can trust takes three things: transformations that are clearly written down, orchestration that runs them in order, and monitoring that raises the alarm.
refs: 12, 13
src: Fivetran 2026-06; Temporal 2026-09; Snowflake 10-K FY2026; Monte Carlo 2022-05; Gartner 2020.

:::cols c3
### Transformation: dbt
Analysts write “models” in SQL, and dbt compiles them into a dependency graph with tests, versions and documentation. It turned data work into software engineering and created a new job, the analytics engineer.

|||
### Orchestration: Airflow and others
Decides when jobs run, in what order, and what happens when one fails. Airflow leads and released version 3.0 in April 2025; Dagster, built around data assets, has become part of Prefect.

|||
### Observability: Monte Carlo and others
Keeps watch on five things: freshness, volume, schema, distribution and lineage. The goal is to find out that a report is wrong before the boss does.
:::/cols

## Testing and observability are not the same thing

| | Data tests | Data observability |
|---|---|---|
| What it catches | Known unknowns: “the amount cannot be negative” | Unknown unknowns: “why are half of today’s rows missing?” |
| How | Rules written in advance | Learns past patterns and raises alerts by itself |
| Tools | dbt tests, Great Expectations, Soda | Monte Carlo, Metaplane (owned by Datadog) |
| In a wafer fab | Upper and lower specification limits | In-line metrology that spots drift early |

:::cols c2
### Lineage: turning an alert into an answer
A lineage graph answers two questions: “if I change this column, what breaks downstream?” and “where did this number come from?”. It is collected in three ways: parsing SQL logs, gathering run events (the OpenLineage standard), or natively by the platform. Only at **column level** is it really useful.

|||
### Data contracts: moving responsibility upstream
The team that produces the data commits to its fields, meaning and quality, and changes are checked automatically before release. It is like the interface specification between blocks on a chip: move one pin and the integration test fails. It solves an organizational problem, not only a technical one.
:::/cols

## This layer is being consolidated

| Event | Label |
|---|---|
| Fivetran bought Tobiko (SQLMesh) and merged with dbt Labs in an all-stock deal; combined ARR “approaching $600M” | Closed 2026-06-01; company-stated |
| Prefect bought Dagster | Announced 2026-07, since merged; terms not disclosed |
| Snowflake bought Observe (IT telemetry) for $596.2M (preliminary consideration); the press had reported ≈$1B | Closed 2026-02; 10-K |
| Temporal, “durable execution” for long-running processes, is valued at $12.55B | Company-stated, 2026-09 |
| Monte Carlo is still independent; last priced at $1.6B | Company-stated, 2022-05 |

:::note
**One figure to quote with care.** “Bad data quality costs every company $12.9M a year” comes from a 2020 Gartner survey in which vendors’ reference customers made their own estimates. The direction is right, but it is not a measurement.
:::

:::key
“Trusted data” became the main pitch of 2026 because agents lack the common sense to doubt a wrong number. Freshness, quality scores and lineage have to become signals that a machine can query.
:::

=== semantic B
title: The semantic layer and BI: who defines “revenue”?
toc: The semantic layer and BI
lead: A semantic layer is a governed business dictionary. Dashboards are becoming commodities, while AI makes the dictionary more valuable.
refs: 14, 22
src: Sequeda et al. 2023-11 (preprint by data.world authors); dbt Labs 2026-04; AtScale 2024-08; Microsoft pricing 2025-04.

:::cols c2
### Where the problem is
Ask “what was net revenue in the East last quarter?” and sales, finance and operations may give three different numbers. Were returns deducted? Does it include tax? By order date or by shipping date? None of the SQL is wrong; the definitions differ.

|||
### How a semantic layer solves it
Metrics such as “net revenue” and “active customer” are defined once, with their dimensions, join paths and access rules. Whichever BI tool or agent asks, the semantic layer generates the same correct SQL. It is the **chart of accounts** of the data world.
:::/cols

## Why AI makes it important

| Test | Model writes SQL directly | With business definitions | Who ran it |
|---|---|---|---|
| Questions on enterprise insurance data (2023) | 16.7% | 54.2% (knowledge graph) | data.world authors |
| TPC-DS, 40 questions (2024) | 20% | 92.5% | AtScale, a vendor’s own test |
| 11 questions × 20 runs (2026, Claude Sonnet 4.6) | 90.0% | 98.2% | dbt Labs, a vendor’s own test |

Models improve quickly and the accuracy of unaided SQL is rising, but the schemas in these tests are cleaner than those of real companies. **Note that all three have a vendor behind them**: look at the direction, not the absolute values.

## Where the dictionary lives is today’s battleground

| Place | Examples | Advantage | Risk |
|---|---|---|---|
| Inside the BI tool | LookML, Power BI semantic models | Mature and familiar to the business | Only that one tool can use it |
| Inside the data platform | Snowflake semantic views, Databricks metric views | Close to the data, together with permissions | Tied to the platform |
| Neutral service | dbt Semantic Layer, Cube, AtScale | Reused across tools | One more component; thin business model |
| Open standard | Open Semantic Interchange, incubating since July 2026 as Apache Ossie | Portable | Still early |

:::cols c2
### The BI market
**Power BI** became the corporate default by being bundled with Microsoft 365 and Fabric (the Pro version costs $14 per user per month). **Tableau** belongs to Salesforce, **Looker** to Google. The new generation, **Sigma** ($3B, press-reported, 2026-05) and **Omni** ($1.5B, company-stated, 2026-04), works directly on the cloud warehouse.

|||
### Will agents replace dashboards?
They will replace part of the demand for “just look up a number”, so BI sold by the seat is under pressure. But management meetings still need everyone to look at the same chart. The likelier outcome: the interface gets thinner and the definitions get thicker.
:::/cols

:::key
Palantir’s “ontology” is in essence a semantic layer that can write back: it defines not only what an “order” is but also what may be done to it. The market pays about 51 times forward revenue for that (estimate, 2026-12-02).
:::

:::ev
Data classification (“this column holds customers’ national ID numbers”) is where semantics begins; business definition (“this is an active customer”) is where it ends. 1touch’s ability lies in the first half; the second half is currently held by the platforms and application vendors.
:::

=== pic-semantic B
title: The same eight orders, three “net revenues”
toc: Picture · Three net revenues, none miscalculated
lead: All three SQL queries are correct, yet the answers differ by a factor of 1.7. What an agent needs is not better SQL but to know which method the company accepts.
refs: 14
src: The orders are invented; the figures are our calculation.
see: Snowflake documentation on semantic views https://docs.snowflake.com/en/user-guide/views-semantic/overview

{{pic:semantic|Each column is one order, each row one department’s method. Blue is the amount counted; dashed outlines are what was left out.}}

{{rows:semantic}}

**How to use this in diligence.** Ask the target’s sales, finance and product teams each for revenue in the same quarter, then ask them to explain the difference. The difference itself is not the problem. The problem is when nobody can say where it comes from.

:::key
Like accounting standards: they do not teach you to add; they say when something counts as revenue. Where the comparison fails: standards are set by an outside body, while a semantic layer has to be written by the company itself, and someone has to maintain it.
:::

:::status
**Documented**: a semantic layer defines metrics, dimensions and access rules once and reuses them everywhere. **Simplified**: only one table; real definitions also have to handle exchange rates, related parties and recognition over time. **Inferred**: the three methods in the example are ours.
:::

=== governance B
title: Governance, security and privacy: you must know what you have before you can protect it
toc: Governance, security and privacy
lead: Governance answers three questions: what is this data, who may use it, and where has it gone? Most failures happen at the first one.
refs: 15, 33
src: DLA Piper 2026-01; IBM / Ponemon 2025-07; Regulation (EU) 2026/1744; AWS Macie list prices (retrieved 2026-12-30).

{{flow:
Connect|cloud, SaaS, databases, file shares
→Sample|a full scan is too expensive
→!Detect|patterns with checksums, dictionaries, machine learning, LLMs
→Attribute|link to a specific person
→Label|write to the catalog, with a confidence score
→Monitor|new data, drifting permissions
}}
<p class="cap">How a discovery and classification engine works. It is itself a data pipeline, and scanning cost is its main constraint: Amazon Macie lists at $1.00 per GB, falling to $0.25 with monthly volume, so scanning 1 PB within a month costs about $0.4M (estimate).</p>

:::cols c2
### From roles to attributes
**RBAC** grants access by role, table by table; at scale that means thousands of roles. **ABAC** writes rules on labels: “mask every field labeled as email unless the purpose is customer service”. One rule covers tables that do not exist yet. It works only if the labels are right, so classification is the foundation.

|||
### What DSPM is
**Data security posture management** adds a map on top of classification: where the sensitive data is, who can reach it, where it is exposed. It is the stock-take before an audit. The buyer is usually the chief information security officer, not the data team.
:::/cols

| Protection | Effect | Reversible? | Typical use |
|---|---|---|---|
| Dynamic masking | Shows ****1234, depending on who asks | The underlying data is unchanged | Analytics, customer service, agents |
| Tokenization | Swaps the value for a stand-in; the mapping is locked in a vault | Yes, through the vault | Card numbers |
| Static masking | Permanently rewrites a copy | No | Development and test environments |
| Data clean room | Two parties compute together without seeing each other’s data | Not applicable | Measuring advertising |

## Regulation creates demand

| Rule or event | Key point | Figure (label) |
|---|---|---|
| GDPR | Fines of up to 4% of global revenue; access requests must be answered within a month | Fines of ≈€7.1B in total, May 2018–Jan 2026 (survey tally) |
| EU AI Act | High-risk systems must govern their training data; postponed by the 2026 amendment | Applies to stand-alone systems from 2027-12-02, to embedded ones from 2028-08-02 |
| Data breaches | Shadow AI raises the cost | $4.44M per breach on average worldwide, $10.22M in the US (survey estimate, 2025) |

:::key
AI turns governance from a cost of compliance into a condition for going live. Once a company with messy permissions connects an agent, any employee may get at things they should not see with a single question.
:::

:::ev
Data Intelligence (formerly 1touch) covers Everpure and third-party storage, clouds and SaaS, and since October 2026 has offered an MCP interface that lets agents query the labels. What sets it apart is that it can classify in the storage layer where the data sits; what remains to be proven is coverage across vendors and scanning efficiency.
:::
