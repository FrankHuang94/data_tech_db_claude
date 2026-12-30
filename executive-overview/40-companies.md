=== dbx1 D
title: Databricks (1): from managed Spark to an AI data platform
toc: Databricks (1): products, size and revenue
lead: One copy of the data in open formats, many engines, one governance layer. With that proposition it has put data engineering, warehousing, AI and operational databases into one platform.
refs: 25, 27
src: Databricks press releases 2026-02-09, 2026-08-13, 2026-12-16 and for earlier rounds; CNBC; `data/ch25_databricks_runrate.csv`.

:::cols c21
### The company in one minute
- Founded in 2013 by the seven creators of Spark at UC Berkeley; based in San Francisco; **private**; CEO Ali Ghodsi.
- Fiscal year ends January 31. More than 20,000 customers (company-stated).
- Data stays in the customer’s own cloud storage buckets, in Delta or Iceberg format.
- It sells **DBUs**, a kind of “kilowatt-hour of processing”, priced differently for each workload.

|||
{{stack:
Agents and apps|Agent Bricks, Genie
!Unity Catalog|permissions, lineage, models
Engines|Spark, Photon, Lakebase
Open tables|Delta, Iceberg
}}
:::/cols

{{chart:runrate|The two lines are measured differently, so compare only the trend. Databricks’ figures are self-reported floors and, in classic mode, leave out the virtual machine fees customers pay the cloud provider. Snowflake’s are GAAP product revenue, infrastructure included. The points for 2024-07 and 2025-01 were the company’s forecasts at the time.}}

## What the revenue consists of (company-stated run-rates)

| Business | Size | When | What it means |
|---|---|---|---|
| Total | >$8B, up >70% year on year | Aug–Oct 2026 | >$7B and >80% a quarter earlier; growth has eased |
| Data warehousing | >$1.5B | 2026-07 | A direct attack on Snowflake’s home ground |
| AI products | >$1.4B | 2026-01 | Began with the 2023 purchase of MosaicML, but the figure covers all AI products |
| Lakebase (Postgres) | >$100M | 2026-07 | Reached little more than a year after buying Neon in 2025 |

Net revenue retention is above 140%, and more than 1,000 customers spend at an annualized rate above $1M (company-stated, 2026-08). The last full-year revenue to be reported was about $2.6B (fiscal year ended January 2025, press-reported).

{{chart:dbx_valuation|Valuation by round (company-stated): from $62B to $236B in 24 months. The latest round was announced on 2026-12-16, with TPG leading $4B; whether it is pre-money or post-money was not said.}}

:::warn
Do not say “Databricks has $8B in revenue”. The correct wording is “it disclosed a revenue run-rate above $8B, unaudited”. It has never published GAAP statements, and there is no public S-1.
:::

=== dbx2 D
title: Databricks (2): acquisitions, bull and bear, and where it meets storage
toc: Databricks (2): deals, bull and bear case
lead: It used acquisitions to add the platform’s pillars: AI, open formats, Postgres. The valuation holds only if fast growth and software-grade gross margins both last.
refs: 25, 39
src: `data/ma_deals.csv`; PitchBook analysis (republished by Morningstar) via Ch 25 of the full atlas; Databricks and Everpure blogs 2026-06.

## Three key acquisitions, three control points

| When | Target | Price (label) | What it bought | Result |
|---|---|---|---|---|
| 2023-06 | MosaicML | $1.3B (disclosed, with retention awards) | A platform and team for training large models | Folded into the AI line; that line’s run-rate is >$1.4B, not all of it from MosaicML |
| 2024-06 | Tabular | ≈$2B (press-reported) | The founding team of Iceberg | The format war cooled and the contest moved to catalogs |
| 2025-05 | Neon | ≈$1B (press-reported) | Serverless Postgres | Became Lakebase |

It also took in Arcion (CDC), assets of Tecton (feature serving), Mooncake and Electric (Postgres ecosystem; the latter announced, no completion notice found), Panther (security) and Row Zero (spreadsheets). With 16 deals it is the most active buyer in our data.

:::cols c2
### The bull case
1. **Still growing fast at scale**: >70% on a run-rate above $8B, though below the previous quarter’s >80%.
2. **It holds the control point for AI**: Unity Catalog already covers models, functions and agent traffic.
3. **Open formats lower buyers’ resistance**: “the data stays in your own bucket”.
4. **The more products, the higher the retention**: each new one is another meter on the same contract.
5. **A highly valued stock is acquisition currency**, without quarterly scrutiny.

|||
### The bear case
1. **The numbers are unaudited** and the definition of run-rate is not public. PitchBook once put its operating value at about $68.7B.
2. **Gross margin will be diluted**: with serverless, the cloud cost lands on its own books. Snowflake’s 72.6% is the real-world reference.
3. **Openness cuts both ways**: customers can change engines more easily, too.
4. **Microsoft is both channel and rival**: Azure Databricks exists alongside Fabric.
5. **Stock-based compensation is an open question**: “positive free cash flow” does not deduct it.
:::/cols

## How to think about the valuation

$236B is about 29.5 times run-rate (August’s $190B was about 27 times). Divided by growth, that is about 0.42x per point of growth, slightly above Snowflake’s 0.39x or so. In other words, **the market pays both about the same “price per point of growth”; the disagreement is about how long growth lasts and where margins end up** (estimate; not directly comparable).

| IPO scenario (our estimate; ranges overlap) | Probability | Key points |
|---|---|---|
| Bull | ≈25% | Lists in 2027–28 at $236B or more, with audited growth still ≥50% |
| Base | ≈50% | Lists in 2027–28 at about $150–230B, gross margin below 80% |
| Bear | ≈25% | Delayed beyond 2028, or lists well below $190B as the multiple moves toward Snowflake’s |

:::note
**What to watch next:** the Q4 run-rate; the preference terms of the $236B round; when the S-1 becomes public; the share of serverless and its gross margin.
:::

:::ev
Databricks cannot be deployed on premises, but in June 2026 it launched the **Storage Ecosystem**, which lets a workspace govern and query tables in on-premises object storage in place, through the OpenSharing protocol. Everpure is a launch partner; its connector has been in private preview since 2026-06-09, and as of 2026-12-03 no announcement of general availability was found. MinIO, also a launch partner, is already generally available and was named ISV storage partner of the year for 2026.
:::

=== snow1 D
title: Snowflake (1): the listed benchmark that is accelerating again
toc: Snowflake (1): architecture, revenue, growth
lead: It made separated storage and compute the standard design of the cloud warehouse. Now data sharing, Postgres and AI run on the same meter, and growth has sped up four quarters in a row.
refs: 26, 36
src: Snowflake 8-K 2026-12-02, 10-K FY2026; `data/company_financials.csv`; market data at the 2026-12-02 close (before the results).

:::cols c21
### The company in one minute
- Founded in 2012 by two former Oracle engineers and a co-founder of Vectorwise; listed in September 2020 (NYSE: SNOW).
- CEO Sridhar Ramaswamy (since February 2024; joined with the Neeva acquisition). CFO Brad Floering (since 2026-12-01, the second change in 15 months).
- Fully managed: customers see no servers, only the **credits** on their bill.
- Fiscal year ends January 31.

|||
{{stack:
Cloud services|optimizer, metadata, permissions
Virtual warehouses|compute clusters billed by the second
!Storage|its own micro-partitions, or Iceberg tables
}}
:::/cols

{{kpi4:
$1,681.7M|Product revenue, +45%|GAAP; Q3 FY2027
129%|Net revenue retention, 126% a quarter earlier|company-stated
906|Customers with product revenue above $1M in the past 12 months, +32%|company-stated
$6,232M|FY2027 product revenue guidance, +39%|company guidance, raised for the third time
}}

{{chart:snow_growth|Left: growth fell from three digits to 29% and is back at 45%. Right: NRR has turned up from its low. Orange marks the quarters of FY2027 (FY2027 = Feb 2026–Jan 2027).}}

## How it makes money: one meter for everything

1. Customers commit to an amount up front and buy credits at about $2, $3 or $4 each, depending on edition (list price, US East).
2. A running cluster uses credits: 1 an hour for the smallest size, doubling with every size up.
3. **Revenue is recognized only on consumption.** A big contract is not yet revenue, and when customers optimize their queries, revenue slows.

This explains the lesson of 2022–2023: customers all saved at once and NRR slid from 178% to 131%. The company’s own performance upgrades also cost it about $97M of revenue in FY2023 (the assumption in its guidance).

:::cols c2
### Remaining performance obligations (RPO)
$9.57B, up 21% year on year, with about 55% expected to be recognized within 12 months (GAAP). For two quarters customers **consumed** faster than they **renewed**, and RPO fell from $9.77B to about $9.0B; it recovered in Q3 as renewals caught up. The part due within 12 months rose all along. One dip after January is normal, two in a row are not; the January balance held a record contract (picture on [[p:pic-rpo]]). Year on year RPO still grows more slowly than revenue, so watch the Q4 renewal season.

|||
### A change of strategy
It used to hold customers through proprietary storage; now it actively supports Iceberg and has donated its Polaris catalog to Apache. The bet: give up some storage revenue in exchange for more compute and AI workloads. The current acceleration supports that judgment.
:::/cols

:::key
Read Snowflake’s results in this order: product revenue growth → NRR → next-quarter guidance → RPO → product gross margin → stock-based compensation as a share of revenue.
:::

=== pic-rpo D
title: Why a falling contract backlog is not always bad news
toc: Picture · RPO as a water tank
lead: RPO is a water level, not a flow. The total fell for two quarters, yet the part to be recognized within the next 12 months kept rising.
refs: 26, 36
src: Snowflake 10-K (2026-03-20) and 10-Qs (2025-12-05, 2026-05-29, 2026-09-04, 2026-12-04), and SEC XBRL data for earlier quarter ends, retrieved 2026-12-30; bookings are derived by us.
see: The latest 10-Q https://www.sec.gov/Archives/edgar/data/1640147/000164014726000051/snow-20261031.htm

{{pic:rpo_tank|The water level at four quarter ends. Arrow widths are proportional to the amounts; dark purple is the part expected to become revenue within 12 months.}}

{{rows:rpo_tank}}

## Three things to read from the picture

1. **Inflow has seasons.** Big contracts are mostly renewed in the fiscal fourth quarter, so the level usually dips in the quarter after. In each of the past two years it fell once and then recovered; this year it fell twice, from a January balance that held the largest contract in company history. Compare with the same quarter a year earlier.
2. **More of the backlog is due soon.** Against a year earlier, the weighted average remaining term slipped from 2.5 to 2.4 years and the share due within 12 months rose from 48% to 55%. Customers spend faster, and need to renew sooner.
3. **Signed contracts alone are not enough.** About $5.3B falls due within 12 months, while revenue at the latest quarter’s pace is about $6.9B a year. New bookings and early renewals must fill the gap, which is why the fourth quarter matters so much.

:::status
**Documented**: RPO, the 12-month share, the weighted average term and revenue (GAAP), all from filings. **Inferred**: bookings (new and renewed contracts) = closing balance − opening balance + revenue. The company does not disclose them directly; because the balances are rounded, the error is about ±$0.1B.
:::

=== snow2 D
title: Snowflake (2): quality of earnings, acquisitions, bull and bear
toc: Snowflake (2): earnings quality, bull and bear
lead: The debate is not about growth but about the quality of the profit: a non-GAAP margin of 16.6%, a GAAP loss of 12.9%, and almost nothing but stock-based compensation in between.
refs: 26, 36, 39
src: Snowflake 8-K 2026-12-02 (reconciliation tables), 10-K FY2026; `data/ma_deals.csv`; multiples at the 2026-12-02 close.

{{chart:snow_bridge|Operating margin in Q3 FY2027, from GAAP to non-GAAP (percent of revenue, calculated from the company’s reconciliation table).}}

:::cols c2
### Stock-based compensation (SBC) is a real cost
In FY2026 it was $1,599.5M, or 34% of revenue, more than that year’s adjusted free cash flow of about $1.19B. The good news is that the share is falling: 41% in FY2025, about 25% in the latest quarter (10-Q).

|||
### AI is pushing gross margin down
Product gross margin (non-GAAP) fell from about 76% a year ago to 72.6%, and full-year guidance was cut to 73.5%. AI inference means paying for GPUs and third-party models. Revenue is speeding up while each dollar of it earns less gross profit.
:::/cols

:::cols c2
### The bull case
1. Growth back up to 45% at about $6B a year; guidance raised three times.
2. Agents need governed data, and it already manages the most important part for its customers.
3. Embracing Iceberg removes the biggest objection in competitive bids.
4. Operating leverage is visible: non-GAAP margin up from 10.5% to 16.6%.
5. Audited numbers, at a growth-adjusted valuation close to Databricks’.

|||
### The bear case
1. Once data is in Iceberg, any engine can bid for the work.
2. AI revenue carries lower gross margin; the bigger its share, the thinner the blend.
3. Still a GAAP loss, and buybacks mainly offset dilution.
4. Efficiency upgrades will again turn into a revenue headwind.
5. It buys compute from AWS and Azure and competes with them.
6. Two changes of CFO in 15 months.
:::/cols

## Acquisitions: buying capabilities, and buying them cheaply

| When | Target | Price | What for |
|---|---|---|---|
| 2022-03 | Streamlit | $800M (disclosed) | Data applications in Python |
| 2023-05 | Neeva | $185.4M (10-Q) | AI search team; brought in the current CEO |
| 2025-06 | Crunchy Data | $164.5M (10-Q; press had reported ≈$250M) | Snowflake Postgres |
| Closed 2026-02 | Observe | $596.2M preliminary consideration (10-K; press had reported ≈$1B) | Observability |
| Closed 2026-06 | Natoma | $128.3M (10-Q) | Gateway for agents and MCP |

**A reminder for dealmakers:** twice, the price reported in the press was well above the one in the filings. When pricing from precedents, prefer the figures in the 10-Q and 10-K.

:::cols c2
### Commitments in both directions are becoming normal
Snowflake has committed to spend $6B on AWS over five years and a “multi-billion dollar” sum on Azure over about five; in return the cloud providers’ sales teams help sell it. Oracle also announced that it will offer Snowflake as a first-party service on OCI (announced 2026-10, no launch date). All company-stated.

|||
### What to watch next
The share of AI usage and its gross margin; RPO in the Q4 renewal season; whether product gross margin stops falling; whether stock-based compensation can drop to about 20% of revenue; the new CFO’s style of guidance.
:::/cols

:::ev
Snowflake computes only in public clouds, but it can read data on S3-compatible storage: both external tables and Iceberg external volumes are supported, the latter **generally available** since 2024-11-18. “PureStorage” is on a list of 15 vendors that say they have tested some of their products, but FlashBlade is not named; Snowflake does no testing itself, and customers must ask its support team to enable the endpoint. Unlike Databricks, no comparable storage partner program was found.
:::

=== h2h D
title: Head to head: Databricks against Snowflake
toc: Databricks and Snowflake head to head
lead: Different starting points, the same destination. Only three real differences are left: where data sits by default, whose catalog reaches further, and whose numbers are audited.
refs: 27
src: Disclosures by both companies, Aug–Dec 2026; market data 2026-12-02; third-party compilation of list prices 2026; workload verdicts are our judgment.

| | Databricks | Snowflake |
|---|---|---|
| First customers | Data engineers, data scientists | Analysts, finance |
| Status | Private, no GAAP statements | Listed, files quarterly |
| Latest size | Run-rate >$8B (company-stated, Aug–Oct) | Quarterly product revenue $1.68B, ≈$6.7B annualized (GAAP, Aug–Oct) |
| Growth | >70% (company-stated) | Product revenue +45%, total revenue +43% (GAAP) |
| Net revenue retention | >140% (definition not public) | 129% |
| Value | $236B in a private round (2026-12-16) | Market cap $105.30B, enterprise value $106.66B |
| Multiple | ≈29.5x run-rate | 16.6x revenue for the next 12 months |
| Default home of the data | The **customer’s own** object storage | Storage **managed by Snowflake**; Iceberg also supported |
| Catalog | Unity Catalog, down to files, models and agents | Horizon, plus Polaris, donated to Apache |
| Pricing unit | DBU, priced by workload | Credit, priced by edition |
| Cloud infrastructure cost | Extra in classic mode, paid by the customer; included in serverless | Always included |
| Operational database | Lakebase (Neon) | Snowflake Postgres (Crunchy Data) |
| On-premises storage | Storage Ecosystem, a formal program | S3-compatible support, no formal program |

:::note
**Are the prices really so different?** At list price, the smallest SQL warehouse of each costs about $3 an hour (Snowflake $3.00, Databricks about $2.80). The real difference comes from how long it runs, how quickly it shuts itself off, and what discount was negotiated.
:::

## Who wins which workload (our judgment)

| Workload | Ahead today | What would change it |
|---|---|---|
| Large-scale data engineering | **Databricks** | Snowflake’s Openflow and dynamic tables mature |
| Machine learning and training | **Databricks** | Customers leave fine-tuning to the model companies |
| BI and SQL warehousing | **Snowflake** | Databricks SQL keeps winning migrations |
| Data sharing and marketplace | **Snowflake** | OpenSharing becomes the cross-platform standard |
| Operational Postgres | Databricks, slightly | Snowflake keeps its installed base through mirroring |
| Governance and catalog | Databricks, slightly | The cloud providers’ catalogs, or Polaris interoperability |
| Agents for business users | **Neck and neck** | Whoever owns the semantic layer that agents trust |

:::cols c2
### How to explain the valuation gap
The multiples look far apart, 29.5 against 16.6. Divided by growth they are about 0.42 and 0.39, close together. So the gap comes mainly from growth, not from the market liking one of them more. That assumes you believe the numbers Databricks reports about itself.

|||
### Customers often use both
A common setup in large companies: Databricks for processing and AI, Snowflake for reports and sharing, with Iceberg linking the two. In many accounts “who will win” is therefore a question of share, not of survival.
:::/cols

:::ev
For a storage vendor, staying neutral on formats and serving both is an obvious option to evaluate: the goal is one on-premises Iceberg or Delta table that both sides can read. Today the two are at different stages. On the Databricks side, the Everpure connector is still in private preview. On the Snowflake side, reading Iceberg tables on S3-compatible storage is generally available, but its Horizon catalog interface does not yet support such storage.
:::

=== hyperscalers D
title: The hyperscalers: the largest database companies of all
toc: The hyperscalers
lead: Each of the four cloud providers has a full data stack. They give away catalogs and syncing almost for free, to keep data and compute on their own meters.
refs: 28
src: Amazon 8-K 2026-10-29; Alphabet 8-K 2026-10-28; Microsoft 10-Q 2026-10-28; Oracle 10-Q 2026-09-11; vendors’ conference announcements, Oct–Dec 2026.

{{chart:cloud|Cloud revenue and growth in the latest quarter. AWS and Google Cloud are GAAP segment revenue; Azure and OCI are GAAP product-line revenue from the 10-Q. Fiscal years and scope differ: Google Cloud includes Workspace and TPU sales; OCI is infrastructure only.}}

| | AWS | Google Cloud | Microsoft | Oracle |
|---|---|---|---|---|
| Core asset | S3, the industry’s de facto base | BigQuery and Spanner | The reach of Power BI and Microsoft 365 | Installed base of business-critical databases |
| Warehouse / lakehouse | Redshift, Athena, S3 Tables | BigQuery, Lakehouse (formerly BigLake) | Fabric, OneLake | Autonomous AI Lakehouse |
| Operational databases | Aurora, DynamoDB, DSQL | AlloyDB, Spanner | Azure SQL, Cosmos DB, HorizonDB | AI Database 26ai, Exadata |
| Catalog | Glue, SageMaker Catalog | Knowledge Catalog | OneLake catalog, Purview | OCI Data Catalog |
| Agent platform | Bedrock, AgentCore | Gemini Enterprise | Foundry, Copilot, Fabric IQ | Agents inside the database |
| Toward the two platforms | Host and rival; owns DuckLabs | Host and rival; federates with Unity | Azure Databricks is first-party | Its database is in all three clouds; plans to resell Snowflake |

:::cols c3
### How they make money
Catalogs and zero-ETL copies are cheap or even free because they draw workloads in. The real money is in the compute, storage and networking behind them.

|||
### How they compete
**Bundling**: everything in one contract. **First-party position**: the default in the console. **Committed spend**: purchases draw down what the customer has already promised to spend.

|||
### How they cooperate
Databricks and Snowflake are among their large customers and are sold in their marketplaces. The same account manager may sell the house product and the rival’s.
:::/cols

## New moves in the autumn of 2026

- **AWS**: preview of Athena on DuckDB; applications can use PutRows to write rows straight into Iceberg tables on S3.
- **Microsoft**: Azure HorizonDB (scale-out Postgres) generally available; Azure Databricks can use OneLake storage natively.
- **Google**: the semantic model of Knowledge Catalog generally available; it understands definitions held in Databricks, Snowflake and dbt.
- **Oracle**: its lakehouse supports full reads and writes on Iceberg; it announced that it will offer Snowflake as a first-party service.

:::warn
Do not take fast cloud growth for growth in data products. None of the four reports database or analytics revenue separately (Microsoft has only said on calls that Fabric’s run-rate is above $2B), and the 2026 acceleration comes mainly from AI compute. Oracle’s $638B of RPO (2026-11-30) is also mostly AI infrastructure contracts, and it comes with free cash flow of −$28.7B over the past 12 months (non-GAAP).
:::

:::ev
The cloud providers compete directly at the object storage layer and are a channel at the same time: Everpure Cloud runs natively on Azure. Data sovereignty and on-premises AI are counter-forces in Everpure’s favor, but the cloud providers are going after that demand too, with sovereign regions and on-premises versions.
:::

=== oltp D
title: Operational databases: an annuity, an open-source standard and new landlords
toc: Operational database vendors
lead: Oracle collects an “annuity” from its installed base; MongoDB is the only listed independent of any size; almost all the rest are built on Postgres or have been bought.
refs: 29, 38
src: MongoDB 8-K and 10-Q 2026-12-01; Oracle 2026-09; `data/ma_deals.csv`; multiples 2026-12-02 (estimate).

:::cols c3
### Oracle
Market cap $334B; FY2027 revenue guidance of at least $90B (company guidance). Database revenue is mainly support fees on decades of installed systems, like an annuity. The new strategic move is putting its databases inside AWS, Azure and Google data centers.

|||
### MongoDB
Quarterly revenue $781.7M, +24% (GAAP, Q3 FY2027); its cloud service Atlas grew 29% and is about 77% of revenue. Valued at about 6.4 times forward revenue. CEO CJ Desai left on 2026-09-28 to join Meta; his predecessor Dev Ittycheria is back as interim.

|||
### The Postgres camp
Not a company but a standard. The license is permissive and every cloud can host it; its extension mechanism absorbs new types such as vectors, geography and time series. Supabase is valued at $10.5B (press-reported, 2026-06).
:::/cols

## The Postgres land grab: one move after another in 18 months

| When | Move | Amount (label) |
|---|---|---|
| 2025-05 | Databricks → Neon | ≈$1B (press-reported) |
| 2025-06 | Snowflake → Crunchy Data | $164.5M (10-Q) |
| 2026-06 | Supabase funding round | $10.5B post-money (press-reported) |
| 2026-11 | ClickHouse → Xata | Not disclosed |
| 2026-11 | Azure HorizonDB generally available | Built in-house |

**Why Postgres?** New applications use it by default, and so do AI coding tools. Whoever has Postgres has the first place where new data is created, and from there it flows naturally into the owner’s analytics platform.

:::cols c2
### MongoDB strikes in the other direction
On 2026-11-16 it completed the purchase of the analytics engine Firebolt for about $164M in cash (net of cash acquired, 10-Q), far below its 2022 valuation of about $1.4B. The same month EDB bought Altinity, a ClickHouse service provider. In both cases a transactional vendor bought analytics, which shows that the merging of transactions and analytics (HTAP) runs both ways.

|||
### Independents without their own cloud have mostly been sold
DataStax belongs to IBM, Couchbase to the private equity firm Haveli (≈$1.5B), SingleStore to Vector Capital. The lesson is clear: an open-source database that cannot make its managed cloud the main business will neither reach scale nor hold its ground.
:::/cols

## A license is a pricing tool, not a moral question

MongoDB (2018), Cockroach Labs (2019, 2024) and Redis (2024) each tightened their license to stop cloud providers from simply reselling them. AWS and Google promptly backed **Valkey**, a fork of Redis, and in 2025 Redis added an open-source license again. Rule of thumb: **the more a cloud provider earns from a project, the faster the fork arrives.**

:::key
When you assess an operational database company, look first at its cloud service as a share of revenue, and at how fast that grows. Atlas went from 66% in FY2024 to about 77%; that curve is almost the whole valuation story.
:::

:::ev
Operational databases are FlashArray’s traditional home ground. Cloud hosting and Postgres with “separated storage” will erode part of the demand for block storage. The openings are database services on Kubernetes (Portworx), clones in seconds, and new architectures with object storage as the back end.
:::

=== movement D
title: Data movement: the layer that was bought out in 18 months
toc: Data movement and streaming companies
lead: Informatica, Confluent, Fivetran and dbt have all changed hands or merged. What the buyers wanted was not pipelines but trusted context for agents.
refs: 30, 10, 11
src: Deal announcements and completion notices (2025-05 to 2026-06); Confluent 10-K FY2025; Salesforce 8-K 2026-12-02; multiples are our calculation.

| Deal | Price | Revenue base and multiple (estimate) | Closed | The buyer’s reason |
|---|---|---|---|---|
| Salesforce → Informatica | ≈$8B equity value | FY2024 revenue $1.64B, ≈4.9x | 2025-11-18 | Catalog, master data and integration to support Agentforce |
| IBM → Confluent | ≈$11B enterprise value | FY2025 revenue $1,166.7M, ≈9.4x | 2026-03-17 | Real-time data for watsonx and agents |
| Fivetran + dbt Labs | All stock, no public price | Combined ARR “approaching $600M” (company-stated) | 2026-06-01 | A neutral layer from ingestion to definitions |

:::cols c2
### Why they all sold at once
1. Platforms bundled connectors that were “good enough”.
2. Pricing by connection and by volume came under pressure.
3. Customers were tired of assembling ten tools.
4. The high valuations of 2021 needed an exit.
5. Agents need integrated, governed context, which a point tool cannot give.

|||
### What the difference in multiples says
Confluent grew 21% and got 9.4 times; Informatica grew less than 3% and got about 5. **Within the same layer, each extra point of growth was worth about 0.25 times revenue** (a two-point estimate on different bases of value, for intuition only). MuleSoft got about 22 times in 2018, but that was another era.
:::/cols

## After the deal: Informatica’s first report card

In Q3 FY2027 (Aug–Oct 2026) Salesforce disclosed that Informatica contributed $470M of revenue, or about 4.6 points of the company’s 13% growth; without it, growth was about 9% (our calculation). In the same quarter Salesforce stopped disclosing ARR for Agentforce plus Data 360. It now reports a broader GAAP revenue line (“Data 360, Platform and Other”, $3.70B, +26% in constant currency, including Informatica, MuleSoft and Tableau) and usage metrics. **Organic growth has therefore become harder to judge from outside.**

## Those still independent

| Company | Last price (label) | What stands out |
|---|---|---|
| Airbyte | $1.5B (company-stated, 2021-12) | Open source, 700+ connectors, can be self-hosted |
| Redpanda | $1B (company-stated, 2025-04) | High-performance implementation compatible with Kafka |
| Matillion | $1.5B (press-reported, 2021-09) | Visual ELT, turning to agents |
| Astronomer | $775M (press-reported, 2025-05) | Managed Airflow |

Two of these four valuations date from 2021. Such companies can be seen as potential targets, but the sellers’ expectations have often stayed in that year as well.

:::warn
Calling the “approaching $600M” of Fivetran and dbt revenue is wrong. It is a company-stated combined ARR, not GAAP revenue, and the two have never published audited combined accounts.
:::

:::ev
Long-term retention of streaming data is moving to object storage, and data movement tools decide where tables land. Options worth evaluating include certification with diskless Kafka engines, and a “landing zone” reference design built with self-hostable ingestion tools. IBM is both a potential partner and a storage rival.
:::

=== challengers D
title: Real-time analytics, challengers and legacy platforms
toc: Real-time analytics and challengers
lead: Agents bring many small, urgent queries, which makes real-time engines important. But ClickHouse is the only independent that broke through at scale; most of the others were sold cheaply.
refs: 31, 23
src: Company disclosures; SAP half-year report 2026-07; MongoDB 10-Q; MotherDuck / PVLDB 2024; `data/public_comps.csv` 2026-12-02; `data/private_funding.csv`.

| | Cloud data warehouse | Real-time analytics engine | In-process engine |
|---|---|---|---|
| Examples | Snowflake, BigQuery, Databricks SQL | ClickHouse, Druid, Pinot | DuckDB |
| Typical latency | Seconds to minutes | Under a second | Under a second, if the data fits on one machine |
| Why it is fast | Scales out elastically | Sorts, pre-aggregates and indexes at write time | No network; reads files directly |
| Typical use | Financial reports, historical analysis | Customer dashboards, monitoring, ad bidding | Notebooks, embedded applications, agent sandboxes |

**Why it matters now:** to answer one question an agent may fire eight queries in a row. At 5 seconds each that is 40 seconds; at 0.2 seconds each it is under 2. And most queries are in fact small: an analysis of data published by Amazon Redshift shows that only about 0.03% of queries scan more than 10 TB.

| Company | What it is | Status and price (label) | The one thing to remember |
|---|---|---|---|
| **ClickHouse** | Open-source real-time analytics engine | $15B (press-reported, 2026-01); ARR >$250M (company-stated) | Observability and AI telemetry drive growth; has itself bought Xata |
| **DuckDB** | In-process analytics engine | DuckLabs belongs to AWS (price not disclosed) | A foundation holds the open-source project; still MIT-licensed |
| **Starburst** | Commercial Trino, federated queries | $3.35B (press-reported, 2022-02) | The largest independent Trino vendor; embedded by Dell |
| **Dremio** | Iceberg lakehouse engine | Owned by SAP, ≈€0.5B in cash (SAP half-year report) | About 0.3 times its $2B valuation of 2022 |
| **Firebolt** | High-concurrency cloud warehouse | Owned by MongoDB, ≈$164M (10-Q) | About 0.18 times its $1.4B valuation of 2022 (on an equity value of ≈$249M) |
| **Teradata** | Traditional enterprise warehouse | Market cap $3.24B, ≈1.7x revenue | Revenue −4%; a value stock |
| **Cloudera** | Survivor of the Hadoop era | Private equity; taken private in 2021 for $5.3B | Focuses on hybrid and regulated data |
| **Palantir** | Operational platform built around an “ontology” | Market cap $443B, ≈51x forward revenue | Revenue +96%; a decision system, not a warehouse |

:::cols c2
### How ClickHouse broke through
- **Its speed advantage is an order of magnitude**, not twenty percent.
- It chose workloads the platforms are bad at: huge telemetry, millisecond answers.
- Open source wins the customers, the cloud service earns the money; more than 4,000 customers.
- It signed a five-year framework agreement with AWS and will spend more than $1.5B (company-stated, 2026-11): commitment in exchange for a channel.

|||
### Why the others did not
A “faster SQL warehouse” is not enough to carry an independent company. Once Snowflake and Databricks are 80% as good, customers do not want to look after one more system. The end of Dremio and Firebolt shows: **on the platforms’ home ground, a performance lead is quickly erased.**
:::/cols

:::key
**The same “enterprise data platform”, multiples about 30 times apart.** Teradata trades at about 1.7 times, Palantir at about 51. The difference is growth (−4% against +96%), and also position: one sells replaceable compute, the other sells decisions embedded in business processes.
:::

:::ev
On-premises lakehouse engines are natural companions for on-premises S3 storage. Everpure has published FlashBlade reference designs with Dremio and Starburst. Now that Dremio belongs to SAP, someone else sits across the table, and Starburst has been embedded by Dell in its own AI data platform. Who owns a partner is itself a risk factor.
:::

=== ainative D
title: AI-native data companies: five businesses, five fates
toc: AI-native data companies
lead: Money flows to infrastructure at the very bottom and to human expertise at the very top. The “feature” companies in between are being absorbed by the platforms.
refs: 32, 17, 18, 20
src: `data/private_funding.csv`, `data/ma_deals.csv`; company press releases and press reports, 2025-06 to 2026-12.

| Category | Examples | Latest price (label) | Business model | Outlook (our judgment) |
|---|---|---|---|---|
| Vector databases | Pinecone, Weaviate, Qdrant, Zilliz | Pinecone $750M (press-reported, 2023) | Open core plus managed cloud | Under pressure: the feature is built in everywhere |
| Document parsing, ETL for AI | Unstructured, Reducto, LlamaIndex | Reducto $75M Series B (2025-10) | Billed by the page | Early; being absorbed by platforms |
| Training data | Scale AI, Mercor, Surge, Snorkel | Mercor $20B; Snorkel $3.5B (company-stated, 2026) | Services; labor cost passed through | Fast growth, very concentrated customers |
| AI data infrastructure | VAST Data, Hammerspace, WEKA, DDN | VAST $30B (company-stated, 2026-04) | Software licenses and subscriptions | Well funded, extending upward |
| Enterprise AI search | Glean | $7.2B (press-reported, 2025-06) | By the seat | Growing, but squeezed by office suites |

:::cols c2
### A feature or a company?
To judge an AI data startup, ask first whether its core ability could become a switch in someone else’s product. Vector search is already a Postgres extension and an S3 option; parsing PDFs is becoming something large models simply do. **What keeps its value is data, distribution or permissions, not a single algorithm.**

|||
### The worry about training data
Revenue is concentrated in a handful of frontier labs. When one large customer takes a stake, the others leave (Scale AI); when a lab builds its own team, the orders vanish. Growth is very fast, but this is closer to a professional services firm than to a software company. In valuation, look at gross margin and customer concentration.
:::/cols

## VAST Data: the boldest example of a storage company moving up

| Layer | VAST’s product | What it means |
|---|---|---|
| Storage | Disaggregated all-flash architecture | The original business |
| Database | VAST DataBase | Tables live directly in the storage |
| Compute | DataEngine | Functions and event triggers |
| Retrieval | InsightEngine (with NVIDIA) | Files are embedded as they are written |

In April 2026 it raised $1B at a $30B valuation, about half of it a sale of existing shares; at that time it had committed ARR above $500M (all company-stated, unaudited), or about 60 times. It is taking the **build the full stack** route, at the price of possibly competing with Databricks, Snowflake and engine companies of every kind.

:::note
**The shape of the money.** The large rounds of 2025–26 were at the two ends: infrastructure at the bottom (VAST; Modal, $15.75B, press-reported) and expert data at the top (Mercor). For the same period our data has only two rounds by pure vector databases: LanceDB, $30M, and Qdrant, $50M.
:::

:::key
“AI-native” is not a moat. Ask three things first. Will a platform give this away for free? How much of revenue comes from the three largest customers? When the underlying model gets one generation better, is it worth more or less?
:::

:::ev
VAST is Everpure’s most direct reference point. Both are moving toward the data layer by different routes: VAST builds its own database and engine; Everpure bought metadata capability (1touch), relies mainly on partners for the engine layer, and has launched Data Stream and PureKVA.
:::

=== govcos D
title: Governance and data security: the buyers are changing, the prices are rising
toc: Governance, catalog, data security companies
lead: Independent business catalogs are squeezed by the platforms’ free versions. Data security, by contrast, is in demand: security, backup, application and storage companies are all buying.
refs: 33, 15
src: Varonis 8-K 2026-10-15 and proxy statement 2026-11-16; Zscaler 8-K 2026-11-23; Everpure 10-Q; Cyera press releases 2026; multiples are estimates.

:::cols c2
### Business catalogs: a hard place to be
Collibra $5.25B (2021), Alation $1.7B (2022), Atlan $750M (2024): all of these prices are stale. Unity Catalog, Horizon, Purview and Knowledge Catalog come with the platform in a “good enough” version. data.world belongs to ServiceNow, Informatica to Salesforce.

|||
### Data security (DSPM): prices are rising
Cyera went from $3B (company-stated, 2024-11) to $12B (company-stated, 2026-06) in 19 months; an extra round in September was roughly flat. It bought Oasis Security for $1B (company-stated). AI agents magnify the risk of “who can see what”, and the budget comes from security, not from the data department.
:::/cols

## Comparable deals: anchors for pricing data-intelligence assets

| Deal | Amount (label) | Multiple (estimate) | Status |
|---|---|---|---|
| Proofpoint → Varonis | ≈$6.3B transaction value; ≈$5.71B equity value | ≈8.5x / 7.7x 2026 revenue guidance | Closed 2026-12-28 |
| Veeam → Securiti | $1.725B (disclosed) | No public revenue | Closed 2025-12 |
| Cyera → Oasis | $1B (company-stated) | No public revenue | Closed 2026-09-03 |
| Palo Alto → Dig Security | $255.4M (GAAP; headline ≈$400M) | No public revenue | Closed 2023-12-05 |
| **Everpure → 1touch** | **$125.0M in cash (GAAP)** | Revenue not disclosed | Closed 2026-05-07 |
| CrowdStrike → Zscaler | ≈$43.9B, all stock (disclosed) | ≈11x forward revenue | Pending |

## Four kinds of buyers, four motives

| Buyer | What it wants | Examples |
|---|---|---|
| Security platforms | Data context for threat and identity products | Proofpoint, Palo Alto, CrowdStrike |
| Backup vendors | Telling customers “what is in your copies” | Veeam, Rubrik |
| Application vendors | Governed data for their own agents | Salesforce, ServiceNow, SAP |
| Storage vendors | Discovering and classifying data where it lands | Everpure |

:::cols c2
### Why 1touch was so much cheaper
Everpure bought the core ability to discover and classify data, not a sales force that calls on chief information security officers. The price was about one fourteenth of Securiti’s. The benefit is a small integration risk; the cost is having to sell it through its own channel, and storage sales teams are not used to calling on security departments.

|||
### The security platforms are merging too
Once CrowdStrike and Zscaler are one, the richest buyers will be fewer and stronger. For latecomers that means fewer and more expensive good targets; for small vendors the window for being bought is still open.
:::/cols

:::warn
Do not lump DSPM and business catalogs together. The buyer of the first is the head of security, who asks “where is the risk?”. The buyer of the second is the head of data, who asks “which data can I trust?”. The technology starts at the same point; the selling is completely different.
:::

:::ev
The 1touch deal was announced on 2026-02-23. The product was relaunched in June 2026 as **Data Intelligence** and gained an MCP interface in October 2026. Two questions need continuing proof: how deeply it covers third-party storage, and whether customers will pay for it separately. The company has not disclosed an attach rate.
:::

=== appgiants D
title: Application giants: why they all want a data layer of their own
toc: The application giants’ data platforms
lead: When agents start doing people’s work, charging by the seat becomes dangerous. Application vendors use a data layer to defend business meaning and write access, then switch to charging by usage.
refs: 34
src: Salesforce 8-K 2026-12-02 and 2026-08-26; SAP 6-K 2026-07-23; ServiceNow 8-K 2026-10; `data/public_comps.csv` 2026-12-02.

| Company | Data layer | Agents | Market cap, multiple | Latest growth |
|---|---|---|---|---|
| Salesforce | Data 360, Informatica, MuleSoft | Agentforce | $158.3B, 4.2x | +13% (GAAP, Q3 FY2027) |
| SAP | Business Data Cloud, Dremio, Reltio | Joule | $236.6B, 5.3x | Cloud revenue +26% (IFRS, Q3 2026) |
| ServiceNow | Workflow Data Fabric, data.world | Now Assist, Moveworks | $93.5B, 6.2x | +20.5% (GAAP, Q3 2026) |
| Workday | Workday Data Cloud | Illuminate, Sana | $41.9B, 4.0x | Subscriptions +12.8% (GAAP, Q3 FY2027) |
| Palantir | Ontology, Foundry | AIP | $443.0B, 50.7x | +96% (GAAP, Q3 2026) |

<p class="cap">Multiples are EV/revenue estimates: current-year guidance for Salesforce, Workday and Palantir, the past 12 months for SAP and ServiceNow.</p>

:::cols c2
### What they have and the data platforms do not
**Write access and business meaning.** Snowflake knows which columns the “sales opportunities” table has. Salesforce knows whether the price of this opportunity may still be changed, and who has to be told afterwards. For an agent to get something done, the last step must be a write back into these systems.

|||
### What they lack
**Data across systems.** What sits in CRM or ERP alone cannot answer questions that involve the supply chain, website behavior and finance. That is why they have been catching up furiously since 2025: integration, master data, catalogs, lakehouse engines.
:::/cols

## What they bought

| Buyer | Target | Amount (label) |
|---|---|---|
| Salesforce | Informatica, MuleSoft, Tableau, Own | ≈$8B, $6.5B, $15.7B, $1.9B (disclosed) |
| ServiceNow | Moveworks; data.world; Pyramid Analytics | $2.85B (disclosed); others not disclosed |
| SAP | Reltio, Dremio, Prior Labs | €1,076M, ≈€0.5B, ≈€0.4B (SAP half-year report) |
| Workday | Paradox, Sana | ≈$1B each |

:::cols c2
### Zero-copy: a truce
Application vendors and data platforms now let each other read their tables in place instead of exporting them. Salesforce is connected in both directions with Snowflake, Databricks, BigQuery and Redshift; SAP embeds Databricks and connects to Snowflake. Neither side wants to make life hard for the customer, but both want the agents to run on their side.

|||
### The way of charging is changing
Agentforce is moving from seats to charging per conversation and per action. Revenue shifts from “how many employees” to “how much work agents did”. In the second half of 2026 the market first marked down the seat model: from October to December 2, ServiceNow’s market cap fell about 34% and Salesforce’s about 16% (our calculation).
:::/cols

:::warn
Salesforce’s Data 360 ARR ($2.4B, company-stated, Q2 FY2027) includes $1.1B of Informatica’s cloud ARR, and the definition of Agentforce was widened in the same quarter. Say so when you quote it; otherwise you overstate organic growth.
:::

:::ev
Almost all of these data clouds run in public clouds, so the on-premises opening is narrow but real. SAP now owns Dremio, which was a FlashBlade partner. Sovereign deployments need on-premises infrastructure. And copies of SaaS data still have to be discovered, classified and protected.
:::
