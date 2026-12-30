=== personas H
title: What to talk about with whom
toc: Talking with five kinds of people
lead: Everyone is protecting the number they answer for. Find out first what that number is, then ask your questions in their units.
refs: 46, 48
src: The questions and sample answers were written for this overview and are not statements by any company.

| The other person | What they are measured on | Always ask | Detail that builds trust |
|---|---|---|---|
| **Product manager, data platform** | Adoption, consumption | “What on your roadmap would our integration speed up, and what would it clash with?” | Use the current product names and pricing units |
| **Engineer** | Correctness, tail latency, on-call load | “If the data grows tenfold, what breaks first?” | Ask about conditional writes, small files and metadata latency |
| **Partner manager** | The sales pipeline a partnership brings | “What would make your front-line sales want to bring us along?” | Know the difference between “sourced” and “influenced” pipeline |
| **Founder** | ARR, retention, the next round | “If a platform gives away your core feature, what do you still sell?” | Keep ARR and run-rate strictly apart; understand licenses |
| **Cloud provider’s partner team** | Cloud consumption, committed spend | “Does buying through the marketplace count against the customer’s commitment?” | Know that the fee is about 1.5–3% |

## Strong answers and evasive ones

| You ask | Strong answer | Evasive answer | Follow up with |
|---|---|---|---|
| How is the run-rate calculated? | “The latest quarter’s revenue times four. It includes usage, so it moves.” | “It’s more or less ARR.” | Quarter times four or month times twelve? Any passed-through costs in it? |
| Which catalog decides? | “Unity is the system of record; others can only read, with table-level permissions.” | “We are completely open.” | Which policies travel with the table? |
| What is your p99? | “38 ms at 2 TB and 400 queries per second; above a thousand it gets worse.” | “Sub-second.” | At what concurrency, with which filters? |
| What does “certified” mean? | “We passed their public tests on version X and tested again in July.” | “We are a top-tier partner.” | Certified by whom, on what date, against what? |

:::cols c2
### The rhythm of a partnership meeting
1. **Discovery**: which number does the other side most want to move this year?
2. **Technical fit**: which customer scenario works only with both of us?
3. **Market fit**: who opens the conversation, and who gets the credit?
4. **Economic terms**: fees, joint investment, responsibility for support.
5. **Next step**: one shared customer, one owner, one date.

|||
### Two typical ways to fail
**Skipping technical fit**: customer logos are exchanged at once, and in the end the product does not run.

**Skipping the economic terms**: the result is an integration nobody has a reason to sell.

The test: after 90 days, look at **whether there are joint opportunities**, not at whether there was a press release.
:::/cols

## Five good opening questions for someone who knows storage

1. “How large are the files in your tables on average? How often do you compact them, and who pays for that compute?”
2. “When two engines commit at the same moment, what makes sure that only one succeeds?”
3. “Are your vector indexes in memory, on flash or in object storage? How long does a cold query take?”
4. “When the permissions of a source file change, how long until search results reflect it?”
5. “How much of your data will never go to a public cloud, because of regulation or cost?”

:::key
Use storage expertise as a scalpel, not as a lecture. One precise question beats a five-minute introduction to flash. Use only public positioning with outsiders, and never hint at non-public plans.
:::

=== dontsay H
title: Don’t say this
toc: Don’t say this: twelve common mistakes
lead: Use one term wrongly and a technical audience knows you learned it from press releases. Each of these can be put right in one sentence.
refs: 46, 49
src: The source of each figure is on its topic page; marketplace fees are the published rates for 2026.

| Don’t say | Say instead |
|---|---|
| “Iceberg is a database” | Iceberg is an open **table format**: metadata that provides transactions on top of Parquet files. Engines query it, a catalog commits it |
| “A lakehouse is just a data lake” | A data lake only has files; a lakehouse adds a table format, a catalog and transactional guarantees |
| “Open formats mean no lock-in” | Lock-in has moved to the catalog, the policies and the team’s skills |
| “Zero-ETL means there is no pipeline” | The vendor runs the pipeline for you, usually CDC, and the cost is still there |
| “A vector database is RAG” | RAG is a process: retrieve, rerank, generate. It often runs right on an existing database |
| “Kafka is a message queue” | Kafka is a log that can be replayed; messages that have been read are still there |
| “Databricks has $8B in revenue” | Its revenue **run-rate** is above $8B, company-stated and unaudited |
| “Databricks has a market cap of $236B” | $236B is the **valuation of a private round** in December 2026, set by preferred stock; it is not a market cap |
| “Snowflake is profitable” | Its operating margin is 16.6% non-GAAP and −12.9% GAAP (Q3 FY2027) |
| “Fivetran and dbt have $600M in revenue” | Their combined **ARR** is “approaching $600M”, company-stated |
| “Cloud marketplaces take 20%” | About 1.5–3% on private offers, in tiers by contract size |
| “Databricks can be installed on premises” | It is a cloud service, but it can read on-premises data, for example through OpenSharing |

## The eight pairs people confuse most

:::cols c2
**Run-rate and ARR.** The first scales recent revenue up to a year; the second is recurring revenue under contract.

**RPO and revenue.** The first is the contract balance signed but not yet recognized; the second has been earned.

**Transaction value and equity value.** The first may include debt and other items; the second is the money paid to shareholders. For Varonis: $6.3B against $5.71B.

**Technical catalog and business catalog.** The first is on the read/write path; the second helps people find data.

|||
**OLTP and OLAP.** The first keeps the books; the second examines them.

**Vector index and vector database.** The first is a data structure; the second is a complete product.

**Data lineage and data observability.** The first draws the route map; the second raises the alarm.

**DSPM and data governance.** The first is bought by the security department to find risk; the second by the data department to set rules.
:::/cols

## Three safe lines when you are not sure

1. “That is a company-stated figure. I would like to check the definition before I draw a conclusion.”
2. “The press has reported it that way, but I have not seen it in a filing yet.”
3. “This is how I understand the mechanism. Where is the bottleneck you actually run into?”

:::warn
**What damages credibility most is not ignorance but giving a number the wrong label.** One wrong number, said with confidence, takes several accurate statements to make up for.
:::

:::key
Whenever you repeat a number, say all four things: **value, label, period, source.** For example: “Snowflake’s product revenue was $1.68B, GAAP, August to October 2026, from the 8-K of December 2.”
:::

=== diligence H
title: Diligence checklist for data infrastructure
toc: Diligence: red flags and scoring
lead: Most failures come down to four kinds: revenue that does not reconcile, a license outside your control, a feature that is about to be free, and pricing that conflicts with the buyer’s.
refs: 47
src: Weights and thresholds are our judgment (Ch 47 of the full atlas); reference figures come from company disclosures and filings.

## Twelve red flags

| Red flag | Why it is deadly | How to verify |
|---|---|---|
| The definition of ARR was changed, or run-rate is passed off as ARR | The multiple is applied to an inflated base | Reconcile with GAAP revenue, quarter by quarter |
| Only NRR is reported, not gross retention | A few large customers hide the churn | Recalculate from the monthly revenue file by customer |
| The top customers are a large share | One renewal can break the model | Look at the renewal calendar for the first year after closing |
| Revenue rises, gross profit does not | It is really reselling cloud compute | Break costs down by type of deployment |
| Large spending commitments to a cloud provider | The liability passes to the buyer | Read the commitment and compare it with the usage forecast |
| The company alone can change the license | Triggers a fork and drives the community away | License history, contributor agreements |
| A cloud provider already runs the same service | The price has a ceiling | Compare the records of deals won and lost |
| The core feature is on a platform’s roadmap | The moat lasts only a few quarters | Check platform release notes item by item |
| Only the vendor has run the benchmark | Change the workload and it no longer holds | Reproduce it with your own hardware and data |
| Copyleft code inside proprietary components | May be forced to publish the source code | Code scan by an independent third party |
| All the key engineers’ stock has vested | Knowledge walks out after closing | Vesting schedule and retention plan |
| The valuation is based on press reports | Often higher than the real price | Use the figures in the 10-Q and 10-K instead |

## Weighted scorecard

| Dimension | Weight | What a 5 looks like | Veto? |
|---|---|---|---|
| Unit economics | 20% | ARR reconciles with GAAP, gross retention is strong, gross profit rises | **Yes**: ARR cannot be reconciled |
| Architecture and technology | 15% | Reproducible at the largest scale; native support for open formats | No |
| Risk of absorption by a platform | 15% | Several times better on workloads the platforms neglect | No |
| Integration fit | 15% | Makes partners’ platforms work better on our storage | No |
| Open source and licensing | 10% | Clear boundaries; the core is held by a foundation | **Yes**: changing the license would trigger a fork |
| Customers and channel | 10% | Spread-out customers, no dependence on one partner | No |
| Team | 10% | Knowledge is spread out; the founders are committed | No |
| Legal and privacy | 5% | Clean code, complete agreements | **Yes**: copyleft code or privacy violations |

:::cols c2
### Six documents to get in the first week
1. Revenue by customer and by month (36 months)
2. Cost of revenue and cloud bills by type of deployment
3. Every past definition of ARR and NRR
4. Commitment agreements with cloud providers
5. List of open-source components and license history
6. Vesting schedule of the top 20 engineers

|||
### Extra questions for a storage buyer
- Will relations with Databricks and Snowflake get better or worse?
- Does the product work just as well on third-party storage?
- How will usage pricing live alongside pricing per TB or reserved commitments?
- Who will sell it? Do today’s salespeople know that buyer?
:::/cols

:::key
The score is for comparing targets; the veto is for protecting yourself. However high the total, stop when a veto is triggered.
:::

=== terms H
title: Clear in 30 seconds: 50 core terms
toc: 50 core terms
lead: The first sentence is the definition, the second an analogy or why it matters. You can stop after the first and watch how the other person reacts.
refs: 49
src: The complete glossary has 747 terms; see docs/glossary.md.

:::terms
**OLTP / OLAP**&ensp;Keeping the books and examining them. One changes a few rows at a time, the other scans hundreds of millions.

**WAL, write-ahead log**&ensp;Write the log before changing the data, so the database can recover from a power cut. First the journal, then the general ledger.

**MVCC**&ensp;Keeps several versions, so reads and writes do not block each other.

**Query optimizer**&ensp;Compiles SQL into the cheapest execution plan.

**Columnar storage**&ensp;Keeps each column together, so only the needed columns are read.

**Vectorized execution**&ensp;Computes a batch of values at a time and keeps the CPU fully busy.

**Separation of storage and compute**&ensp;Data stays in cheap storage; compute is switched on as needed.

**Parquet**&ensp;An open columnar file format, the standard container for analytical data.

**Arrow**&ensp;A common columnar layout in memory, like a bus protocol.

**Lakehouse**&ensp;Files on object storage plus a warehouse’s transactions and governance.

**Iceberg / Delta**&ensp;Two metadata formats that turn a folder into a table.

**Time travel**&ensp;Querying past versions, on the same principle as snapshots.

**Compaction**&ensp;Merging small files into large ones, like garbage collection in an SSD.

**Catalog**&ensp;The registry and gatekeeper of tables, the control point of the lakehouse.

**Unity / Horizon / Polaris**&ensp;The catalogs of Databricks and Snowflake, and the open one donated to Apache.

**ELT**&ensp;Load first, transform later; the default order of the cloud era.

**CDC**&ensp;Reads the database log and captures changes in real time.

**Kafka**&ensp;An event log shared by the whole company that can be replayed.

**Flink**&ensp;An engine that computes continuously on streams of events.

**dbt**&ensp;Data transformations written in SQL, with tests and versions.

**Orchestration**&ensp;Decides when jobs run and in what order, like the MES in a fab.

**Data lineage**&ensp;The map of where data came from and where it went.

**Semantic layer**&ensp;The one source of business definitions, like a chart of accounts.

**RBAC / ABAC**&ensp;Granting access by role, and by attribute (tag).

**DSPM**&ensp;A continuous inventory of where sensitive data is and who can touch it.

**Tokenization**&ensp;Swaps a sensitive value for a stand-in and locks the original in a vault.

**Embedding**&ensp;Turns content into coordinates; similar meaning, nearby position.

**HNSW / DiskANN**&ensp;Vector indexes: one entirely in memory, one mainly on flash.

**RAG**&ensp;Look up material first, then answer: an open-book exam.

**Reranking**&ensp;A second, careful reading of the first results, for better accuracy.

**Context engineering**&ensp;Decides what the model sees this time, like cache management.

**MCP**&ensp;The standard socket through which agents plug into tools and data.

**Prompt injection**&ensp;Malicious instructions hidden in data.

**HTAP**&ensp;Transactions and analytics in one system.

**DBU / Credit**&ensp;The billing units of Databricks and Snowflake, like kilowatt-hours.

**NRR**&ensp;What existing customers spent this year divided by last year, like same-store sales.

**RPO**&ensp;Revenue under contract but not yet recognized; the order backlog.

**Rule of 40**&ensp;Growth plus cash flow margin should be 40 or more.

**EV/NTM**&ensp;Enterprise value divided by revenue for the next 12 months.

**SSPL / BSL**&ensp;Source-available licenses that restrict resale by cloud providers; not open source.

**KV cache**&ensp;The intermediate state of inference; it can be moved to flash to save recomputing.

**Ontology (Palantir)**&ensp;A semantic layer that can carry out actions.

**Data lake**&ensp;A pile of files in object storage: cheap, but without transactions.

**Sharding and replication**&ensp;Cut the data up for capacity; keep several copies for availability.

**Data contract**&ensp;The producer commits to fields and quality; every change is checked before release.

**Feature store**&ensp;Training and production use one definition of each feature, which avoids skew.

**Data gravity**&ensp;The bigger the data, the harder to move, so compute has to come to it.

**Committed spend**&ensp;What a customer has promised a cloud provider; marketplace purchases count against it.

**Post-money valuation**&ensp;The price of the equity after the latest round; not a market cap.

**Sovereign data**&ensp;Data that law or policy keeps in a certain country or in one’s own facilities.
:::

=== quiz H
title: Self-test: 24 questions
toc: Self-test: 24 questions with answers
lead: Cover the blue answers first. With 20 or more right, you can go into most industry meetings with confidence.
refs: 48, 50
src: Ch 50 of the full atlas has 253 flashcards and Ch 48 has 154 meeting questions. The labels of the figures in the answers are on the topic pages.

:::qa
**1. Why do analytical queries use columnar storage?** <em>They read only the columns they need, and similar values compress well.</em>

**2. Three benefits of separating storage from compute?** <em>Elasticity, no interference, paying for what you use.</em>

**3. Which three problems does a table format solve?** <em>Atomic commits, consistent snapshots, safe schema changes.</em>

**4. What gets replaced in an Iceberg commit?** <em>The pointer in the catalog to the latest metadata file.</em>

**5. Why is the catalog called a control point?** <em>Before reading or writing, every engine has to get pointers, permissions and credentials from it.</em>

**6. How do zero-ETL and zero-copy differ?** <em>The first still makes a copy, only the vendor does it for you; the second makes none.</em>

**7. What does diskless Kafka trade for its low cost?** <em>Higher latency: from milliseconds to hundreds of milliseconds.</em>

**8. Who usually buys DSPM?** <em>The chief information security officer.</em>

**9. Why does AI make the semantic layer important?** <em>A model does not know how the company defines “revenue” and can only guess.</em>

**10. Why does DiskANN save money?** <em>The graph and full vectors are on flash; memory holds only compressed versions.</em>

**11. Why have long contexts not replaced RAG?** <em>They cost more, and the model misses things in the middle; permissions and freshness need retrieval too.</em>

**12. What does MCP not solve?** <em>Business meaning, and the decision whether to allow access.</em>

**13. What is the label on Databricks’ $8B?** <em>A company-stated run-rate, unaudited.</em>

**14. Snowflake’s product revenue growth and NRR in the latest quarter?** <em>+45% (GAAP); 129% (company-stated).</em>

**15. How far apart are Snowflake’s GAAP and non-GAAP margins, and mainly why?** <em>About 29.5 points; stock-based compensation.</em>

**16. The three most fundamental differences between Databricks and Snowflake?** <em>Where data sits by default, how far the catalog reaches, whether the numbers are audited.</em>

**17. What did IBM pay for Confluent, and what multiple was that?** <em>About $11B enterprise value, about 9.4 times FY2025 revenue.</em>

**18. The largest deal in our data?** <em>CrowdStrike–Zscaler, about $43.9B, pending.</em>

**19. What did 1touch cost, as a fraction of Securiti?** <em>$125.0M, about one fourteenth.</em>

**20. How much of the difference in valuations does growth explain?** <em>About 30% (23 companies; about 43% without one outlier).</em>

**21. Why does serverless push gross margin down?** <em>The vendor now carries the cost of the cloud infrastructure.</em>

**22. Why is it risky for a storage company to buy a query engine?** <em>The sales model does not fit, and it conflicts with platform partners.</em>

**23. Which of Everpure’s public vectors counts as “moving up”?** <em>Modern Data Software.</em>

**24. Which two data software metrics has the company not yet disclosed?** <em>The attach rate, and the share of use on third-party storage.</em>
:::

## One level deeper: three open questions

1. If policies could move freely between catalogs, what would be left of the moats of Databricks and Snowflake?
2. Suppose Everpure could choose only one: “widen the coverage of Data Intelligence” or “go deeper into Iceberg table maintenance”. Which three metrics would you use to decide?
3. If Databricks goes public below $236B, which private companies are hit first, and where will a window open for buyers?

:::note
There is no standard answer. A good one gives a mechanism, a number (with its label) and a condition that would change your mind. For arguments to compare, see Ch 8, 44, 45 and 47 of the full atlas.
:::

=== plan H
title: A seven-day plan, and what to keep tracking
toc: Seven-day plan and tracking list
lead: An hour a day for seven days covers the backbone of the full atlas. After that, half a day each quarter to update ten numbers is enough.
refs: 0.1, 0.3, 48, 50
src: Event dates come from company announcements; those marked “about” are inferred from past years, so go by what the company announces.

| Day | In this overview | Then in the full atlas | What you can do at the end of the day |
|---|---|---|---|
| 1 | A The big picture | 0.2, 1 | Draw the nine-layer map and tell the journey of one order |
| 2 | First half of B: databases to file formats | 3, 5, 6 | Explain why columnar is fast and why storage and compute were separated |
| 3 | Second half of B: table formats to governance | 7, 8, 15 | Say clearly how lock-in moved from files to catalogs |
| 4 | C The AI data stack | 18, 19, 22 | Draw the governed path by which an agent reaches data |
| 5 | First half of D: the two platforms and the cloud providers | 25, 26, 27, 28 | Compare Databricks and Snowflake using the right labels |
| 6 | Second half of D, and E | 36, 37, 39 | Read a set of results and classify a deal |
| 7 | F, G, H | 44, 45, 46, 47 | State a view of your own and finish the 24-question self-test |

## Events worth following over time

| Event | When | Why it matters |
|---|---|---|
| Proofpoint integrates Varonis | Acquisition closed 2026-12-28 | Price reference for data security assets; watch how the two products are packaged and priced |
| Databricks’ Q4 run-rate | About February 2027 (going by last year’s rhythm) | Whether growth keeps slowing from >70% |
| Databricks’ S-1 | No date given by the company | The first look at audited margins |
| Fiscal Q4 results of Snowflake, Everpure and MongoDB | About Feb–Mar 2027 | The annual renewal season; formal guidance for FY2028 |
| MongoDB’s permanent CEO | Undecided | Determines how transactions and analytics will be combined |
| OpenSharing connector generally available | Not announced | Real progress in the work between storage and Databricks |
| Approval of CrowdStrike–Zscaler | Second half of CrowdStrike’s FY2028 | Regulators’ attitude to large security mergers |

## Ten numbers to update every quarter

:::cols c2
1. Snowflake’s product revenue growth and NRR
2. Snowflake’s product gross margin (dilution by AI)
3. Databricks’ run-rate and latest round valuation
4. Growth of MongoDB Atlas
5. Growth of AWS, Azure, Google Cloud and OCI

|||
6. Median multiple of the comparables, and the regression slope
7. Everpure’s product and subscription services revenue
8. Everpure’s subscription ARR and any attach-rate disclosure
9. The multiples of NetApp and Rubrik
10. Purchases of data companies announced in the quarter
:::/cols

## How reliable is this overview?

- The text condenses the AI Data Atlas in its edition of 2026-12-03; a small amount of arithmetic is ours and is marked.
- The picture pages also draw directly on official specifications, papers, price lists and Snowflake’s filings (retrieved 2026-12-30). Each page says what is documented, what is simplified and what is inferred.
- The first edition was researched mainly from search summaries. By 2026-12-30 all 344 claims marked “to be verified” in the full atlas had been checked one by one against original sources (filings, official documentation, announcements); 78 were corrected and 4 are still open. The record is in `meta/verify-2026-12/`.
- Before using a key number for an investment committee or outside the company, check it against the original filing. Every chapter of the full atlas ends with its sources and their links.

:::note
**Where the files are.** Full atlas: `docs/` (53 chapters). Chinese edition: `Chinese translation/`, including a PDF of 1,021 pages; its version of this overview has the same pages in the same order. Data: `data/*.csv`. This overview is generated by `scripts/build_exec_overview.py`, so the charts can be redrawn when the data is updated.
:::
