# 30. Data Movement and Streaming Companies
> **Status:** mixed: acquired / private · **HQ:** various (US, UK) · **Founded:** 1993–2020 · **Latest valuation/market cap:** IBM–Confluent ~$11B EV (announced deal value, closed 2026-03-17); Salesforce–Informatica ~$8B equity value (closed 2025-11-18); Fivetran + dbt Labs not priced (all-stock merger, closed 2026-06-01) · **Last verified:** 2026-12-03

## TL;DR

- **The layer was sold off in 18 months.** Between May 2025 and June 2026 the three best-known independent data-movement businesses changed hands or merged. Salesforce bought Informatica (~$8B equity value), IBM bought Confluent (~$11B enterprise value) and Fivetran merged with dbt Labs in an all-stock deal. The surviving independents (Airbyte, Redpanda, Matillion, Estuary) are much smaller.[^infa-close][^ibm-close][^ft-dbt-close]
- **Confluent is the reference precedent.** IBM paid about **9.4x** Confluent's FY2025 GAAP revenue of $1,166.7M, which grew 21%. Confluent Cloud made up $624M of that (+27%), or 53%. Non-GAAP operating margin was only 7.4%, and the GAAP operating loss was $380.1M. Growth had slowed from 64% in FY2021. Read the price as a fair growth-adjusted multiple for a category leader whose growth was fading, not a scarcity premium.[^comps-cflt][^cflt-fin]
- **Informatica is now visible inside Salesforce.** Salesforce's Q3 FY2027 release (Aug–Oct 2026) attributed **$470M of revenue to Informatica**, about 4.6 points of the company's 13% growth; growth excluding Informatica was about 9% (our arithmetic against $10.26B a year earlier). The new "Data 360, Platform & Other" segment, which holds Informatica, MuleSoft and Tableau, grew 26% in constant currency to $3.70B. Salesforce stopped disclosing Agentforce + Data 360 ARR that quarter; the last figure was ~$3.9B in Q2.[^crm-q3fy27][^crm-q2fy27]
- **The buyers wanted context for AI agents, not pipes.** Salesforce wants governed, matched master data under Data 360 (renamed from Data Cloud in October 2025) and Agentforce. IBM wants a real-time event layer under watsonx, beside Red Hat and HashiCorp. Fivetran + dbt Labs wants to be the neutral ingestion-to-semantics layer between customers and Snowflake, Databricks and the hyperscalers.
- **Why consolidation hit this layer.** Platforms now bundle good-enough connectors. Pricing is under pressure from per-connection meters and diskless Kafka designs. Agents need integrated, governed context. Buyers are tired of stitching ten tools together. And 2021-vintage private marks needed an exit.
- **Everpure angle (public information only).** Streaming retention is moving onto object storage, and data movement decides where lakehouse tables land. Both trends make S3-compatible on-prem storage a possible landing zone. The practical options are certifications with diskless-Kafka engines, landing-zone designs with self-hostable ingestion, and watching IBM, which is both a partner prospect and a storage rival.

## Snapshot table

| Company | Founded / HQ | Leader (latest public) | Owner / status (2026-12-03) | Scale marker (labelled) | Last price (basis, date) |
|---|---|---|---|---|---|
| Confluent | 2014 / Mountain View, CA | Jay Kreps (co-founder, CEO at close) | IBM subsidiary since 2026-03-17 | $1,166.7M FY2025 revenue, +21% (GAAP); >6,500 customers (company-stated) | ~$11B EV, $31/share cash (announced deal value, 2025-12-08)[^ibm-close][^comps-cflt] |
| Informatica | 1993 / Redwood City, CA | Amit Walia (CEO of "Informatica, a Salesforce company", Dec 2025)[^walia] | Salesforce subsidiary since 2025-11-18 | $1.64B FY2024 revenue, +2.8% (GAAP); $470M revenue contribution in Salesforce's Q3 FY2027 (company-stated) | ~$8B equity value, $25/share cash (2025-05-27)[^infa-close][^infa-fy24][^crm-q3fy27] |
| Fivetran + dbt Labs | 2012 (Fivetran, Oakland) and 2016 (dbt Labs, Philadelphia) | George Fraser (CEO), Tristan Handy (president) | Private; merger closed 2026-06-01 | ARR "approaching $600M" combined (company-stated) | Not priced (all-stock). Last rounds $5.6B (Fivetran, 2021) and $4.2B (dbt Labs, 2022), company-stated[^ft-dbt-close][^funding] |
| Airbyte | 2020 / San Francisco | Michel Tricot (co-founder, CEO) | Private | 700+ connectors (company-stated); revenue not disclosed | $1.5B post-money, $150M Series B (company-stated, 2021-12-17)[^ab-seriesb] |
| Redpanda | 2019 / San Francisco | Alex Gallego (founder, CEO) | Private | Revenue not disclosed | $1B post-money, $100M Series D led by GV (company-stated, 2025-04)[^rp-fund] |
| Matillion | 2011 / Manchester, UK and San Francisco | Girish Pancha (CEO since 2026-08-04; founder Matthew Scullion stays on the board)[^matillion-ceo] | Private | Revenue not disclosed; Maia agentic data team launched 2025-06-03 | $1.5B, $150M Series E led by General Atlantic (company-stated round; valuation press-reported, 2021-09)[^matillion-e] |
| Estuary | 2019 / New York | David Yaffe (co-founder, CEO) | Private | 200+ systems connected (company-stated) | $17M Series A, M13-led (company-stated, 2025-10-21)[^estuary] |

*Figure 30.1 — Snapshot (status as of 2026-12-03). Of the three companies that reached ~$1B or more of revenue or ARR, two now sit inside larger groups and the third merged to get there. The independents left are venture-scale, and most of their last priced rounds date from 2021.*

## Origin story and strategic arc

Two lineages run through this chapter. The **ETL lineage** (Informatica, then Talend, Matillion, Fivetran, Airbyte) grew up moving data in batches from applications into warehouses. The mechanics are in [Ch 10](../02-pipelines-and-governance/ch10-ingestion-and-integration.md). The **log lineage** (Kafka, Confluent, Redpanda) grew up moving events continuously between systems. Its mechanics are in [Ch 11](../02-pipelines-and-governance/ch11-streaming-and-event-platforms.md). Both reached the same end point in 2025–26: acquired, merged or under pressure from platforms that bundle the same function.

```mermaid
timeline
    title Data movement and streaming, 2014 to 2026
    2014 : Confluent founded by the Kafka creators : Vista takes TIBCO private
    2015 : Permira and CPPIB take Informatica private
    2016 : Thoma Bravo takes Qlik private : Fishtown Analytics starts dbt
    2018 : Salesforce buys MuleSoft : Talend buys Stitch
    2019 : Qlik buys Attunity : Redpanda founded as Vectorized
    2020 : Airbyte founded
    2021 : Confluent IPO : Informatica re-IPO : Fivetran buys HVR : Dell sells Boomi
    2022 : dbt Labs Series D at 4.2 billion dollars
    2023 : Confluent buys Immerok for Flink : Qlik closes Talend : Databricks buys Arcion
    2024 : Confluent buys WarpStream : IBM closes StreamSets and webMethods : Boomi buys Rivery : Snowflake buys Datavolo
    2025 : Redpanda Series D : Fivetran buys Census and Tobiko : Salesforce closes Informatica : IBM agrees to buy Confluent
    2026 : IBM closes Confluent : Fivetran and dbt Labs close merger : Prefect completes Dagster deal : Boomi buys Elementary : Apple licenses Ascend.io technology and hires team
```

*Figure 30.2 — Consolidation timeline. Private equity bought the first generation (2014–2016), the 2021 IPO window gave Confluent and Informatica public currencies, and strategic buyers took both out within five years. Sources: `data/ma_deals.csv`, `data/private_funding.csv` and the footnotes below.*

### Confluent

Jay Kreps, Neha Narkhede and Jun Rao built Kafka at LinkedIn and left to found Confluent in 2014.[^cflt-10k] The plan was a classic open-core one. Apache Kafka stayed free under the Apache license, and Confluent sold an enterprise distribution (Confluent Platform) with connectors, a schema registry, security and support. A managed service, Confluent Cloud, followed. The company listed on Nasdaq in June 2021, at the top of the post-COVID software market, selling 23 million shares at $36 for $828M gross. The $31 a share IBM paid in 2026 was below that IPO price.[^cflt-ipo]

The strategic arc after the IPO had three moves. **First, shift the revenue mix to cloud.** Confluent Cloud passed half of revenue in FY2024 ($492M, 51%) and reached 53% in FY2025.[^cflt-fin] **Second, add processing.** It bought Immerok, a team of Apache Flink committers, for $54.9M in cash in January 2023, and Flink became the company's stream-processing engine.[^ma-csv] **Third, answer the cost attack.** WarpStream showed in 2023 that a Kafka-compatible engine writing straight to S3 could undercut classic Kafka on cross-zone network fees. Confluent bought it in September 2024 for $135.1M of preliminary consideration, launched its own direct-to-object-storage Freight clusters, and shipped Tableflow, which writes topics out as Iceberg tables (GA March 2025).[^ma-csv][^tableflow][^freight] Each move is explained technically in [Ch 11](../02-pipelines-and-governance/ch11-streaming-and-event-platforms.md). The business point is that each one widened the product and lowered its cost floor, but none of them restored 30%+ growth.

### Informatica

Gaurav Dhillon and Diaz Nesamoney founded Informatica in 1993. It became the default enterprise ETL server (PowerCenter) and went public in 1999.[^infa-hist] By 2015 growth had stalled and activists were involved, and Permira and the Canada Pension Plan Investment Board took it private for $5.3B.[^infa-pe] The private-equity plan was to rebuild the company as a subscription and cloud business. That rebuild became the Intelligent Data Management Cloud (IDMC). IDMC is one consumption-priced platform covering integration, data quality, master data management (MDM), catalog and governance, sold in pooled Informatica Processing Units (IPUs).[^infa-ipu] Informatica returned to the public market in October 2021.[^infa-fin] Its cloud business grew quickly, but the maintenance base was migrating or shrinking underneath it, so total growth stayed in single digits. Its multiple never recovered to cloud-software levels.

Salesforce first tried to buy Informatica in March–April 2024, under an exclusivity agreement premised on at least $35.75 a share, and ended the talks on 19 April 2024 (company-disclosed).[^infa-2024] Thirteen months later it agreed to pay $25 a share in cash, about 30% less, about $8B of equity value net of Salesforce's existing stake, and the deal closed on 18 November 2025.[^infa-close] In its last full year as a public company (FY2024) Informatica's revenue grew 2.8% to $1.64B (GAAP), and Q4 2024 revenue fell 3.8% as self-managed licence revenue shrank and cloud renewal rates weakened.[^infa-fy24]

### Fivetran and dbt Labs

George Fraser and Taylor Brown founded Fivetran in 2012 and built it into the leading managed ELT service, priced on [monthly active rows](../glossary.md#monthly-active-rows) (MAR).[^ft-300m] In September 2021 it raised $565M at a $5.6B valuation and bought HVR, an enterprise [change data capture](../glossary.md#change-data-capture) vendor, for $700M.[^hvr][^funding] It passed $300M ARR in September 2024 (company-stated).[^ft-300m]

dbt began in 2016 inside Fishtown Analytics, Tristan Handy's consultancy. It made SQL transformation code version-controlled and testable, and created the "analytics engineer" job title (see [Ch 12](../02-pipelines-and-governance/ch12-transformation-and-orchestration.md)). The company renamed itself dbt Labs in 2021 and raised a $222M Series D at $4.2B in February 2022.[^funding] It monetized through dbt Cloud, a hosted development environment, scheduler and semantic layer, while dbt Core stayed open source. It passed $100M ARR with more than 5,000 dbt Cloud customers in February 2025 (company-stated).[^dbt-100m]

Fivetran then assembled a full stack by acquisition. It bought **Census** for reverse ETL (May 2025, now sold as Fivetran Activations; price and closing day not disclosed), **Tobiko Data** for SQLMesh, dbt's most credible challenger (September 2025), and then agreed an all-stock merger with **dbt Labs** (announced 13 October 2025, closed 1 June 2026). In May 2026 it also took over stewardship of the Great Expectations open-source project.[^census][^tobiko][^ft-dbt-close][^ma-csv] Fraser is CEO and Handy is president.

### Airbyte and Redpanda

**Airbyte** was founded in 2020 by Michel Tricot and John Lafleur as the open-source answer to Fivetran. It is free to self-host, has a community-built long tail of connectors, and offers a paid cloud. It raised a $150M Series B at $1.5B in December 2021, at the peak of the modern-data-stack cycle.[^ab-seriesb] **Redpanda** was founded in 2019 (as Vectorized) by Alex Gallego. It rewrote the Kafka broker in C++ with a thread-per-core design and no JVM or ZooKeeper, kept Kafka API compatibility, and sold performance, simplicity and a bring-your-own-cloud deployment model. It raised $100M at a $1B valuation, led by GV, in April 2025.[^rp-fund]

## Product and technology

This section maps products to business positions. The mechanisms (logs, partitions, MAR metering, CDC) are explained in Chapters [10](../02-pipelines-and-governance/ch10-ingestion-and-integration.md) and [11](../02-pipelines-and-governance/ch11-streaming-and-event-platforms.md).

```mermaid
flowchart LR
    subgraph SRC["Sources"]
        APP["SaaS apps<br/>Salesforce, Workday, NetSuite"]
        DB["Operational databases<br/>Postgres, Oracle, mainframe"]
        EV["Events and logs<br/>apps, devices, clickstream"]
    end
    subgraph MOVE["Movement layer"]
        ELT["Batch ELT and CDC<br/>Fivetran, Airbyte, Matillion, Informatica"]
        STR["Event streaming<br/>Confluent, Redpanda, MSK"]
        IPAAS["App-to-app iPaaS<br/>MuleSoft, Boomi, webMethods"]
    end
    subgraph SHAPE["Shaping and semantics"]
        TR["Transformation<br/>dbt, SQLMesh"]
        GOV["Quality, MDM, catalog<br/>Informatica IDMC"]
        PROC["Stream processing<br/>Flink"]
    end
    subgraph DEST["Destinations"]
        LH["Warehouse or lakehouse<br/>Snowflake, Databricks, Iceberg on S3"]
        AGT["Apps and AI agents<br/>Agentforce, watsonx"]
    end
    APP --> ELT
    DB --> ELT
    DB --> STR
    EV --> STR
    APP --> IPAAS
    ELT --> LH
    STR -->|"Tableflow, Iceberg Topics"| LH
    STR --> PROC
    PROC --> AGT
    LH --> TR
    TR -->|"reverse ETL, Census"| AGT
    GOV -.->|"governs"| LH
    IPAAS --> AGT
```

*Figure 30.3 — The movement layer and its neighbours. Every buyer in this chapter bought one box and some of the arrows next to it: IBM the streaming box plus processing, Salesforce governance plus integration, Fivetran ingestion plus transformation plus reverse ETL.*

### Confluent

Confluent's portfolio has four layers. (1) **Kafka itself**, as Confluent Platform (self-managed, term licence) or Confluent Cloud (managed, running on its Kora engine). (2) **Freight clusters and WarpStream**, the object-storage tiers for latency-tolerant, high-volume data. WarpStream runs in a bring-your-own-cloud model, with the data plane in the customer's account. (3) **Flink** for stream processing, plus the "Streaming Agents" and "Real-Time Context Engine" features launched in late 2025 to feed AI agents.[^confluent-intel] (4) **Tableflow** and connectors that land topics as Iceberg or Delta tables. A broad portfolio is the bull point. The bear point is that layers 2 and 4 cannibalize revenue from layer 1: the cheaper tier and the table hand-off both reduce what a customer pays per gigabyte.

### Redpanda

Redpanda is a single binary that speaks the Kafka protocol. Its pitch is lower tail latency and fewer machines for the same throughput (vendor claims). Business-wise, the more important product decision was **BYOC**. Redpanda runs the control plane, and the data plane and data stay in the customer's cloud account, which helps with security reviews and lets customers burn down cloud commitments. Iceberg Topics (GA April 2025) and the object-storage "Cloud Topics" tier mirror Confluent's Tableflow and Freight.[^rp-iceberg][^rp-streamfest] Redpanda bought Benthos in May 2024 (terms undisclosed) to add a connector and stream-processing framework (Redpanda Connect).[^rp-benthos]

### Fivetran + dbt Labs

The merged product spans four steps: connectors, including HVR-based database CDC and a Connector SDK for custom sources; transformation through dbt (the v2 engine, formerly called Fusion, its open subset dbt OSS, and the dbt platform, formerly dbt Cloud) and SQLMesh; a semantic layer (MetricFlow, open-sourced in October 2025); and activation through Census reverse ETL.[^ft-sdk][^metricflow][^census] The pitch is **neutrality**: one governed pipeline from source to metric definition that works on Snowflake, Databricks, BigQuery and Fabric alike. That is the one thing those platforms cannot credibly offer each other's customers.

### Informatica

IDMC is the broadest suite here. It covers integration (batch, CDC, API and application integration), data quality, MDM, a data catalog and governance, all under the CLAIRE AI layer. MDM is the strategic gem. Matching "Acme Corp", "ACME Corporation" and "Acme Inc." into one golden customer record is hard, sticky work that ingestion tools do not do. That capability is what Salesforce needs to give Agentforce a single trustworthy customer view.

### Airbyte, Matillion and the iPaaS vendors (brief)

- **Airbyte** sells three things: open source under the Elastic License (ELv2), a cloud service priced in credits or capacity ("Data Workers"), and self-managed enterprise licences. Its AI strategy has two halves. One is cheaper connectors, through an AI-assisted Connector Builder that drafts a connector from API documentation (2024). The other is positioning connectors as data access for agents, via PyAirbyte, the **Airbyte MCP server** (full release announced in November 2026, free on every plan) and, on Airbyte Cloud, a **context layer** that lets agents search and read synced data. The context layer launched in May 2026 as "Airbyte Agents," built on an index called the Context Store.[^ab-ai][^ab-agents][^ab-license][^ab-pricing]
- **Matillion** offers visual ELT that pushes work down into Snowflake, Databricks and Redshift, priced in credits. It launched **Maia**, a team of AI agents for pipeline building, on 2025-06-03, added a Migration Agent for converting legacy ETL pipelines in March 2026, and made Maia Foundation GA on Google BigQuery in July 2026 (company-stated).[^matillion][^maia]
- **Qlik Talend** is the Thoma Bravo-owned roll-up of Qlik, Attunity (CDC replication) and Talend with Stitch. It is strong in enterprise CDC.[^qlik-talend]
- **Boomi** is an iPaaS that Dell sold to Francisco Partners and TPG for about $4B in 2021 (announced deal value). It added ELT and CDC through Rivery (~$100M, press-reported, December 2024) and observability through Elementary (October 2026).[^boomi-dell][^rivery][^elementary]
- **MuleSoft** is Salesforce's API-led application integration business, bought for $6.5B in 2018. It now sits beside Informatica inside Salesforce.[^mulesoft]

## How it makes money

| Vendor | Primary pricing unit | Revenue recognition dynamic | Margin driver |
|---|---|---|---|
| Confluent Cloud | Consumption: cluster capacity per hour (eCKUs or CKUs), networking per GB, storage per GB-hour, Flink compute per minute (CFUs)[^cflt-pricing] | Recognized as consumed; volatile with customer optimization | Cloud infrastructure in COGS; cross-zone network fees |
| Confluent Platform | Subscription, usually one to three years, counted in nodes; list price not published[^cflt-platform] | Term-licence portion recognized up front, so revenue is lumpy; the larger support portion is spread over the term[^cflt-10k] | High (software licence) |
| Redpanda | BYOC, dedicated and serverless cloud tiers; enterprise licence for self-managed | Consumption or subscription | BYOC keeps infrastructure off Redpanda's COGS |
| Fivetran | MAR per connection, with a $5 base charge for small connections since January 2026 | Consumption against annual commitments | Long-tail connections pay the highest per-row rates |
| dbt platform | Developer seats ($100 per user a month on Starter; Enterprise quoted) plus usage: successful models built (15,000 a month included on Starter) and metrics queried. dbt State and dbt Wizard are metered add-ons[^dbt-pricing] | Subscription with a usage overlay | Software margins; warehouse compute is paid by the customer |
| Informatica IDMC | Pre-paid, pooled IPUs | Subscription commitment drawn down by consumption | Migration of the PowerCenter base sets the growth rate |
| Airbyte | Credits (Standard) or capacity (Pro, Enterprise Flex); OSS free | Consumption or capacity | Community maintains much of the long tail |

*Figure 30.4 — Pricing units. Every vendor meters something different: rows, capacity units, IPUs, seats. That makes bills hard to compare and gives procurement a reason to consolidate vendors. Sources: Ch 10 pricing table and vendor pricing pages.[^ft-pricing][^ft-2026][^infa-ipu][^ab-pricing]*

**The consumption shift cost Confluent reported growth.** When a customer moves from Confluent Platform to Confluent Cloud, revenue recognition changes shape. A three-year term licence recognizes a large licence component up front. Cloud consumption recognizes revenue month by month as the customer uses it. For a few years, migrations depress reported growth even if the customer's lifetime value rises. Consumption also passes the customer's cost-optimization cycles straight into revenue. The 2023 cloud "optimization" wave and, later, customers moving latency-tolerant workloads to cheaper tiers both hit Confluent this way.

**The Fivetran meter taxes the long tail.** [Ch 10](../02-pipelines-and-governance/ch10-ingestion-and-integration.md) works through MAR pricing in detail. The business implication is that Fivetran's highest-margin rows come from small SaaS connections, the same long tail that platform-bundled connectors and AI-generated connectors attack. Per-connection tiering (March 2025) and the base charge (January 2026) raised effective prices for exactly those connections.[^ft-2025][^ft-2026] That helps revenue now and hands competitors an argument.

> **Bridge: semiconductors (IP blocks).** A connector catalog is a library of **IP blocks**. Each block (a USB PHY, a DDR controller, a Salesforce connector) is unglamorous, must be revalidated whenever the standard or API changes, and is worth more inside a qualified portfolio than alone. EDA vendors spent two decades buying IP-block and point-tool companies until customers bought a validated flow rather than parts. The Fivetran–dbt merger and Boomi's tuck-ins follow the same logic. The bundle earns its premium by carrying the requalification burden, and a startup with one better block finds it hard to get designed in.

## Financials

### Confluent (GAAP, fiscal year = calendar year)

![Bar chart of Confluent GAAP revenue from $150M in FY2019 to $1,167M (rounded from $1,166.7M) in FY2025, with Confluent Cloud at 51% of revenue in FY2024 and 53% in FY2025, and a growth line falling from 64% in FY2021 to 21% in FY2025](../assets/charts/ch30_confluent.png)

*Figure 30.5 — Confluent's revenue grew about 7.8x in six years, but growth fell every year after FY2021. Cloud passed half of revenue in FY2024 ($492M, 51%). All totals are as reported in Confluent's 10-K filings. Source: `data/ch30_confluent_financials.csv`.[^cflt-fin]*

Revenue went from $149.8M (FY2019) to $1,166.7M (FY2025). Growth was 58% in FY2020 and 64% in FY2021, and then slowed to 51%, 33%, 24% and 21%.[^cflt-fin] FY2025 revenue split into subscription $1,119.7M and services $47.0M; Q4 alone was $314.8M (+21%), with Cloud at $169M (+23%), so cloud growth was itself slowing into the sale.[^cflt-10k] Confluent Cloud grew 27% for the year, faster than the total, so everything else (mainly self-managed Platform, plus services) grew about 15% on our arithmetic: ($1,166.7M − $624M) ÷ ($963.6M − $492M) − 1 ≈ 15%. The company reported GAAP operating losses throughout its public life (FY2025: −$380.1M), driven largely by stock-based compensation. On a non-GAAP basis it was only modestly profitable: operating margin 2.9% in FY2024 and 7.4% in FY2025.[^cflt-10k] A buyer was therefore paying for growth and strategic fit, not for current earnings.

### Deal multiples

| Deal (announced) | Price | Revenue basis | Multiple | Label |
|---|---|---|---|---|
| IBM–Confluent (2025-12) | ~$11.0B EV (IBM recorded $11.6B purchase price) | FY2025 revenue $1,166.7M (GAAP), +21% | **~9.4x** EV/trailing revenue (~9.9x on recorded price) | Estimate from disclosed figures[^comps-cflt][^ibm-10q] |
| Salesforce–Informatica (2025-05) | ~$8B equity value | FY2024 revenue $1.64B (GAAP), +2.8% | **~4.9x** equity value/trailing revenue; **~5.2x** on an EV of ~$8.6B, after adding $567M of net debt (2025-03-31, company-stated) | Estimate[^infa-close][^infa-fy24][^infa-q1fy25] |
| Permira/CPPIB–Informatica (2015-04) | $5.3B | FY2014 revenue ~$1.05B (GAAP) | **~5x** | Estimate[^infa-pe][^infa-hist] |
| Salesforce–MuleSoft (2018-03) | $6.5B | FY2017 revenue ~$297M (GAAP) | **~22x** | Estimate[^mulesoft] |
| IBM–HashiCorp (2024-04; context) | ~$6.4B | FY2024 (to Jan 2024) revenue ~$583M (GAAP) | **~11x** | Estimate[^hashicorp] |
| Fivetran–HVR (2021-09) | $700M | Not disclosed | n/a | Disclosed price[^hvr] |
| Confluent–WarpStream (2024-09) | $135.1M preliminary (+ up to $76.2M holdbacks) | Not disclosed | n/a | GAAP disclosure (10-Q)[^ma-csv] |
| IBM–StreamSets and webMethods (2023-12) | €2.13B (~$2.3B) | Not disclosed | n/a | Disclosed price[^ibm-ss] |
| Boomi–Rivery (2024-12) | ~$100M | Not disclosed | n/a | Press-reported[^rivery] |
| Fivetran–dbt Labs (2025-10) | All-stock, no price | ~$600M combined ARR (company-stated) | n/a | Company-stated[^ft-dbt-close] |

*Figure 30.6 — Deal multiples. The growth assets (MuleSoft 2018, Confluent) fetched about 9–22x revenue. The mature suite (Informatica) cleared at about 5x twice, ten years apart.*

```mermaid
xychart-beta
    title "Precedent revenue multiples, estimates (x trailing revenue)"
    x-axis ["Informatica 2015", "Informatica 2025", "Confluent 2025", "HashiCorp 2024", "MuleSoft 2018"]
    y-axis "Price / trailing revenue" 0 --> 25
    bar [5.0, 5.0, 9.4, 11.0, 22.0]
```

*Figure 30.7 — Informatica's multiple did not move in ten years, despite a cloud rebuild. Confluent's sits between the mature suite and the high-growth integration precedent. All bars are estimates from the table above; the Informatica 2025 bar uses FY2024 revenue of $1.64B (~4.9x, shown rounded to 5.0).[^infa-fy24]*

> **Bridge: valuation.** Divide the multiple by growth. Confluent cleared at ~9.4x for 21% growth, about **0.45x per point of growth**. At the 2026-12-02 close, Snowflake traded at 16.6x EV/NTM revenue on 43% growth (about 0.39x per point), Datadog at 14.1x on 35% (~0.40x) and MongoDB at 6.4x on 24% (~0.27x).[^comps-sf] The bases do not match: Confluent's multiple is EV/*trailing* revenue at a December 2025 deal date, while the others are EV/*NTM* a year later. On an NTM basis Confluent's multiple would be lower, roughly 8x if growth held near 18–20% (our estimate), or about 0.4x per point. On that crude basis IBM paid roughly the market rate per point of growth that the fastest public data companies command today, and well above MongoDB's. The premium was over Confluent's depressed pre-announcement share price, not over fundamentals. Strip out the cloud-mix and margin differences and the takeaway holds: in 2025–26, buyers paid for growth and margins, not for category leadership.

### Fivetran + dbt Labs, Airbyte and Redpanda (private)

The merged company discloses only ARR "approaching $600M" (company-stated, June 2026), across more than 10,000 customers at announcement.[^ft-dbt-close][^merger-ann] Subtracting dbt Labs' last stated figure (>$100M ARR, February 2025) implies Fivetran plus Census and Tobiko contributed roughly $450–500M. That is our estimate, and it assumes dbt grew 20–40% in the interim. Airbyte and Redpanda do not disclose revenue.

## Customers and go-to-market

- **Confluent** sold to platform-engineering teams through a direct field force, with cloud-marketplace co-sell and a library of more than 120 pre-built connectors in its last 10-K (its website said 150+ by December 2026; company-stated).[^cflt-10k][^cflt-connect] It cited more than 6,500 customers and about 40% of the Fortune 500 at the time of the IBM close (company-stated, press-reported).[^ibm-close] Under IBM the go-to-market changes: IBM Consulting, the IBM Z mainframe base (where much transactional data originates) and Red Hat OpenShift become new channels.
- **Informatica** sells to chief data officers in the Global 2000 through enterprise agreements and systems integrators. Under Salesforce the open question is neutrality. Informatica's customers also integrate SAP, Oracle, Workday and Snowflake, and some will worry about roadmap priority.
- **Fivetran + dbt Labs** runs product-led acquisition (Fivetran's free tier and dbt Core's open-source community) into enterprise sales, with heavy co-selling through the Snowflake and Databricks marketplaces.
- **Airbyte** relies on an open-source funnel. **Redpanda** sells BYOC to latency-sensitive and regulated buyers through cloud marketplaces.

## M&A and investments

```mermaid
flowchart LR
    subgraph IBMG["IBM"]
        IBM["IBM watsonx, Red Hat, HashiCorp"]
    end
    subgraph SFG["Salesforce"]
        SF["Data 360 and Agentforce"]
    end
    subgraph FTG["Fivetran plus dbt Labs"]
        FT["Fivetran"]
    end
    subgraph PLAT["Data platforms"]
        SNOW["Snowflake Openflow"]
        DBX["Databricks Lakeflow Connect"]
    end
    subgraph PE["PE-backed integrators"]
        QLIK["Qlik Talend Cloud"]
        BOOMI["Boomi"]
    end
    CFLT["Confluent"] --> IBM
    WS["WarpStream"] --> CFLT
    IMM["Immerok Flink team"] --> CFLT
    SSW["StreamSets and webMethods"] --> IBM
    INFA["Informatica"] --> SF
    MULE["MuleSoft"] --> SF
    DBT["dbt Labs"] --> FT
    HVR["HVR"] --> FT
    CEN["Census"] --> FT
    TOB["Tobiko SQLMesh"] --> FT
    DV["Datavolo"] --> SNOW
    ARC["Arcion"] --> DBX
    ATT["Attunity"] --> QLIK
    TAL["Talend with Stitch"] --> QLIK
    RIV["Rivery"] --> BOOMI
    ELM["Elementary"] --> BOOMI
```

*Figure 30.8 — Where each acquired asset landed. Streaming went to an infrastructure conglomerate, governance and MDM went to an application vendor, CDC tooling went to the data platforms, and the modern-data-stack tools merged with each other. Source: `data/ma_deals.csv`.*

### IBM–Confluent: why IBM bought it

IBM's software strategy since 2019 reads as a stack of acquisitions. **Red Hat** ($34B, 2019) supplies the hybrid-cloud runtime (RHEL, OpenShift). **HashiCorp** (~$6.4B, closed February 2025) supplies infrastructure automation (Terraform, Vault). **StreamSets and webMethods** (€2.13B, closed July 2024) supply ingestion and application integration. **DataStax** (closed May 2025) supplies vector and NoSQL data. **watsonx** sits on top as the AI and data platform.[^ma-csv][^hashicorp][^ibm-ss] What was missing was the real-time event layer that every one of those products touches. Confluent fills it, and it brings the commercial stewardship of the de facto protocol for moving events.

The integration logic follows. OpenShift becomes a natural deployment target for Confluent Platform in hybrid estates. Terraform already provisions Confluent Cloud resources. Mainframe CDC from IBM Z can feed Kafka topics. And watsonx agents get a subscription feed of business events instead of nightly batches. IBM also gains a consumption-priced cloud business, which it lacks at scale. Early evidence: IBM reported its **Data** software line up **19%** in Q3 2026, a figure that includes Confluent (inorganic).[^comps-ibm]

> **Bridge: infrastructure (protocol standard-bearers).** IBM buying Confluent resembles an infrastructure conglomerate buying the **commercial standard-bearer of a protocol**, as when Broadcom bought Brocade, the Fibre Channel switching leader. The protocol (Kafka, Fibre Channel) is open or standardized and no one can own it outright. What can be bought is the company that writes most of the code, runs the conformance ecosystem and supports the largest installed base. The buyer gets account control and roadmap influence, not exclusivity. Rivals (Redpanda, MSK, AutoMQ) still speak the same protocol, just as other switch makers spoke Fibre Channel.

### Salesforce–Informatica: why Salesforce bought it

Salesforce's agent strategy needs clean, unified, governed data. Agentforce answers are only as good as the customer records under them. Data Cloud (renamed Data 360 at Dreamforce in October 2025) already offered zero-copy access to Snowflake and Databricks, and MuleSoft already offered APIs. What Salesforce lacked was the **industrial-grade data-management toolkit**: MDM to resolve entities, data quality to fix records, a catalog and lineage to show where data came from, and bulk integration from non-Salesforce systems.[^infa-close] Informatica is the most complete supplier of exactly that toolkit to the Global 2000.

> **Bridge: semiconductors (supply security).** Salesforce buying Informatica resembles a **system vendor buying a key component supplier** to secure supply, as when NVIDIA bought Mellanox. NVIDIA's GPUs were the product, but performance at datacenter scale depended on an interconnect it did not control. Agentforce is the product, but agent quality depends on the data-management "interconnect" that Informatica supplied to Salesforce's customers and to its rivals. Owning it secures the input and lets Salesforce co-design the two. As with Mellanox, the risk is that customers of the rivals (SAP, Oracle, ServiceNow) start sourcing elsewhere.

**What happened post-close.** Salesforce does not report an Informatica segment, but it now quantifies the deal's contribution. In Q2 FY2027 (May–Jul 2026) it reported Data 360 ARR of $2.4B (+>200% YoY), **including $1.1B of Informatica Cloud ARR**, within combined Agentforce + Data 360 ARR of about $3.9B (all company-stated).[^crm-q2fy27] Strip out Informatica and organic Data 360 ARR is roughly $1.3B (our arithmetic), so most of the headline triple-digit growth is the acquisition. Salesforce also broadened its Agentforce ARR definition in Q2 to include Slackbot and "Headless 360", which makes period comparisons harder. In **Q3 FY2027 (Aug–Oct 2026)** the disclosure changed again. Salesforce stated that **$470M of the quarter's $11.63B revenue came from Informatica** ($454M of it subscription and support), introduced a "Data 360, Platform & Other" segment ($3.70B, +26% in constant currency) that holds Informatica, MuleSoft and Tableau, and **did not report Agentforce + Data 360 ARR**, emphasising usage measures instead (7.2B agentic work units in the quarter; 177 trillion records ingested into Data 360, of which 146 trillion via zero copy, all company-stated).[^crm-q3fy27] Annualised, $470M is about $1.9B, against Informatica's $1.64B of FY2024 revenue (our arithmetic; seasonality and acquisition accounting make the comparison rough).[^infa-fy24] Salesforce guides FY2027 revenue to $46.25–46.40B, with Informatica adding slightly more than 3 points of growth (company guidance).[^crm-q3fy27] Amit Walia was still leading "Informatica, a Salesforce company" in December 2025, and on the product side Salesforce made a Data 360 MCP server GA (August 2026) and zero-copy federation between Data 360 and Microsoft OneLake GA (November 2026).[^walia][^ignite26] Informatica, now branded "Informatica from Salesforce," has kept building for rival platforms: Microsoft Fabric Open Mirroring support went GA in March 2026, and in May 2026 it announced new Snowflake and Databricks integrations, alongside a connector that feeds Salesforce's own Data 360. IDMC is still sold in pre-paid IPUs (rate card updated 2026-08-04), and we found no announced cut to third-party connectors (checked 2026-12-30).[^infa-2026] On the market side, Salesforce's enterprise value ($192.7B) exceeded its market capitalization ($158.3B) at the 2026-12-02 close, reflecting net debt after the cash deal and a $25B accelerated buyback; the shares then fell about 11% after hours on slower Q4 and cRPO guidance (market data).[^comps-crm] That decline reflects broader worries about AI's effect on application seats as much as the deal.

### Fivetran: merger rationale and the IPO question

Fivetran's rationale is scope instead of price cuts. Ingestion alone is being bundled away by the platforms. Ingestion plus transformation plus semantics plus activation is a "data control plane" the platforms cannot bundle neutrally across each other. The all-stock structure avoided a fresh valuation at a time when both companies' 2021–22 marks ($5.6B and $4.2B) were probably above what a priced round would show.[^funding] IPO speculation followed the announcement, but as of 2026-12-30 we found no S-1 on EDGAR, no timetable and no press report of a confidential filing. Claims that one was filed or is "expected" appear only on aggregator sites, and a confidential draft would stay invisible until it is made public.[^merger-ann] The open risks are licence anxiety in the dbt community (dbt v2, the former Fusion engine, went GA on 2026-09-16 under a free-to-use proprietary licence, while its open subset, dbt OSS, is Apache 2.0) and a roll-up's integration burden (see [Ch 12](../02-pipelines-and-governance/ch12-transformation-and-orchestration.md)).[^core-v2]

## Why consolidation hit this layer

Five forces arrived together, and each one alone would have pressured a standalone movement vendor.

1. **Platforms bundled the head of the distribution.** Databricks turned Arcion into Lakeflow Connect, Snowflake turned Datavolo into Openflow, and the hyperscalers shipped zero-ETL integrations and managed Kafka.[^lakeflow][^openflow] The bundling continued in autumn 2026. Snowflake previewed an Openflow connector for Oracle databases built on Oracle's XStream change feed (October 2026). AWS let applications write rows straight into S3 Iceberg tables with **S3 Tables PutRows** and previewed continuous replication from Aurora PostgreSQL into S3 Tables (re:Invent 2026). Microsoft added reverse ETL from the Fabric warehouse into its new Fabric HorizonDB Postgres.[^openflow-oracle][^putrows][^ignite26] The highest-volume sources (Salesforce, Postgres, SQL Server) now come "free" on a meter the customer already pays. Independents keep the long tail and the multi-platform buyer, a smaller and slower market.
2. **Pricing pressure came from both ends.** In batch ingestion, per-connection MAR tiering raised effective prices and invited churn to bundled or open-source options.[^ft-2025] In streaming, object-storage designs cut the network bill for latency-tolerant workloads by orders of magnitude (see the worked example in [Ch 11](../02-pipelines-and-governance/ch11-streaming-and-event-platforms.md)). That puts a ceiling on revenue per gigabyte.
3. **AI agents need integrated context, not separate tools.** An agent answering a customer question needs fresh events, resolved entities and agreed metric definitions at once. Buyers with an agent platform to feed (Salesforce, IBM) decided to own those inputs. Fivetran + dbt Labs merged to offer them as one neutral package.
4. **Buyers are tired of stitching tools together.** The 2020–21 "modern data stack" asked customers to assemble ingestion, transformation, orchestration, quality, catalog and reverse ETL from separate vendors. Procurement and platform teams now consolidate vendors, which rewards suites and punishes point tools.
5. **The 2021 vintage needed an exit.** Confluent and Informatica listed in 2021, and Fivetran, dbt Labs, Airbyte and Matillion all priced rounds in 2021–22. As growth slowed, public multiples compressed and private marks went stale. A strategic sale (Confluent, Informatica) or a stock-for-stock merger (Fivetran–dbt Labs) settled the question without a down round. Private equity did the same job a decade earlier for TIBCO, Informatica and Qlik.[^infa-pe][^ma-csv] In late 2026 the pattern reached the next layer of tools. Prefect completed its purchase of Dagster Labs (the Dagster site now says "Dagster is now part of Prefect"; no closing date published), and Apple took a licence-and-hire deal with Ascend.io, an agentic pipeline-automation startup that is now winding down its service, so its customers must migrate.[^prefect-dagster][^apple-ascend] For pipeline buyers, a point-tool exit increasingly means a migration project rather than a new owner's roadmap.

## Competitive position

| Dimension | Confluent (IBM) | Redpanda | Fivetran + dbt Labs | Informatica (Salesforce) | Airbyte | Matillion | Qlik Talend | Boomi | MuleSoft |
|---|---|---|---|---|---|---|---|---|---|
| Owner / status | IBM (closed 2026-03-17) | Private, VC | Private, VC (merged 2026-06-01) | Salesforce (closed 2025-11-18) | Private, VC | Private, VC | Thoma Bravo | Francisco Partners, TPG | Salesforce (2018) |
| Core function | Event streaming plus Flink | Kafka-API streaming | ELT, transformation, reverse ETL | Data management suite, MDM | Open-source ELT | Visual ELT | CDC plus ETL | iPaaS plus ELT | API integration |
| Last valuation or deal value (basis, date) | ~$11B EV (announced, 2025-12) | $1B post (company-stated, 2025-04) | $5.6B and $4.2B pre-merger marks (2021, 2022) | ~$8B equity (2025-05) | $1.5B post (2021-12) | $1.5B (press-reported, 2021) | Talend price undisclosed (2023) | ~$4B (announced, 2021) | $6.5B (2018) |
| Revenue / ARR (labelled) | $1,166.7M FY2025 (GAAP) | n/d | ~$600M ARR (company-stated) | $1.64B FY2024 (GAAP); $470M in Salesforce Q3 FY2027 (company-stated) | n/d | n/d | n/d | n/d | Inside Salesforce's Data 360, Platform & Other segment ($3.70B in Q3 FY2027) |
| Pricing unit | eCKU consumption; Platform subscription | BYOC, cloud tiers, licence | MAR per connection; seats plus usage | IPUs | Credits or capacity; OSS free | Credits | Subscription or capacity | Subscription tiers | Subscription or capacity |
| Deployment | Cloud, self-managed, BYOC (WarpStream) | BYOC, cloud, self-managed | SaaS, hybrid agent | SaaS, hybrid | Cloud, self-managed, OSS | SaaS, hybrid agents | SaaS, on-prem | SaaS, runtime agents | SaaS, on-prem |
| Iceberg / lakehouse path | Tableflow | Iceberg Topics | Data-lake destinations, Unity and Polaris registration | IDMC to lakehouses | Iceberg and S3 destinations | Push-down to platforms | Qlik Open Lakehouse (Iceberg; GA September 2025)[^qlik-olh] | Rivery ELT | Indirect |
| Neutrality risk | IBM priorities | Low | Low (core pitch) | Salesforce priorities | Low | Low | Low | Low | Salesforce priorities |

*Figure 30.9 — Vendor matrix (nine companies × eight dimensions). The two largest assets now carry an owner's agenda, and that is the independents' best sales argument. Sources: snapshot table footnotes, `data/ma_deals.csv`, `data/private_funding.csv`.[^ma-csv][^funding]*

**Platforms are the real competitor.** Databricks Lakeflow Connect (built on Arcion) and Snowflake Openflow (built on Datavolo/NiFi) put ingestion on the platform's own meter, while AWS, Google and Microsoft bundle zero-ETL, Datastream and Fabric copy jobs.[^lakeflow][^openflow] In streaming, Amazon MSK, Google's managed Kafka and Azure Event Hubs win by default inside their clouds. Diskless designs such as AutoMQ and StreamNative Ursa compete on price (Bufstream left the open market when CoreWeave bought it in May 2026),[^bufstream-cw] and Apache Kafka's own accepted KIP-1150 will bring object-storage topics to free Kafka. It had not shipped by Kafka 4.3.2 (October 2026); the 4.3 line (May 2026) added tiered-storage and share-group improvements instead.[^kip1150][^kafka43] At the simple end of the market, hyperscaler storage now takes rows directly: S3 Tables PutRows lets an application stream records into an Iceberg table without any broker at all.[^putrows] Redpanda's distinct edge is latency plus BYOC. Airbyte's is open source plus the long tail.

## Why it's winning / bull case

1. **Agents raise the value of fresh, governed context.** Event streams (Confluent), matched master data (Informatica) and semantic definitions (dbt) are precisely the inputs agents need, which is why strategic buyers paid strategic prices.
2. **Distribution transforms the acquired assets.** IBM Consulting, the IBM Z base and the Salesforce customer base are channels neither Confluent nor Informatica could build alone.
3. **Neutrality is scarcer after consolidation.** With Informatica inside Salesforce and Confluent inside IBM, Fivetran + dbt Labs, Redpanda and Airbyte can sell "no platform agenda" to multi-platform enterprises.
4. **The protocol moat holds.** Kafka's API is the industry's common interface, and Confluent still employs much of its core contributor base, which keeps influence over the roadmap.

## Risks / bear case and open questions

1. **Bundling compresses the standalone business.** Each platform connector or zero-ETL integration removes a high-volume source from independent meters, leaving the long tail, where AI-generated connectors attack next.
2. **Cheaper architectures shrink revenue per GB.** Freight, WarpStream, Tableflow and KIP-1150 move streaming toward object-storage economics. That is good for customers and hard on revenue per gigabyte for every streaming vendor, including Confluent under IBM.
3. **Conglomerate gravity.** IBM's and Salesforce's histories include acquired products that slowed after integration. Engineers leaving after retention cliffs, and customers worrying about neutrality, are the usual failure modes. The public record is thin so far. Informatica gave California notice of 35 permanent layoffs in Redwood City (January 2026, effective 28 February), the state's notices show none for Confluent through late December 2026, and we found no credible press count of departures at either company.[^ca-warn]
4. **Roll-up execution at Fivetran + dbt Labs.** The company must merge two cultures, two pricing models and an open-source community wary of relicensing, while still growing into 2021-vintage valuations.
5. **Stale private marks.** Airbyte ($1.5B) and Matillion ($1.5B) last priced in 2021. A flat or down exit is a real possibility, which keeps private equity and the platforms as likely buyers.
6. **Open questions.** What Confluent revenue does IBM disclose by FY2026 year-end (IBM gave no new Confluent detail between its Q3 report and 2026-12-03)? Does Salesforce resume ARR disclosure, and does it keep Informatica connectors and pricing neutral toward SAP and Snowflake? Does Fivetran + dbt Labs file for an IPO, and at what multiple of ~$600M ARR? Does storage-native ingestion such as PutRows take the simple end of the streaming market?

## Relevance to Everpure

> **Storage bridge.** Diskless Kafka and Iceberg-from-topics turn streaming retention into an object-storage workload: large sequential PUTs, replay bursts and weeks of history. Ingestion tools that write open formats to any S3-compatible endpoint can land lakehouse tables on-prem. AWS's S3 Tables PutRows (November 2026) goes one step further and makes row ingestion a storage API, a feature on-prem object platforms will be compared against. See the companion *Everpure Tech Atlas* for object-store performance detail and [Ch 11](../02-pipelines-and-governance/ch11-streaming-and-event-platforms.md) for the cost arithmetic.

**Compete or partner?** None of these companies sells storage, so the relationship is mostly partner-or-ignore. The exception is IBM, which owns Confluent and also sells storage (IBM Storage Scale and FlashSystem), so it is both a channel prospect and a rival. Everpure's own moves (1touch, now Data Intelligence; Data Stream on FlashBlade) sit next to this layer rather than in it. Data Intelligence classifies data in place, and Data Stream prepares data for AI pipelines.[^everpure-ds][^1touch]

**Options a strategy team might evaluate, based on public information:**

| Option | What it would mean | Why it could matter | Watch-outs |
|---|---|---|---|
| Certify FlashBlade as a backend for object-native streaming | Validated designs with WarpStream BYOC, Redpanda (tiered storage and Cloud Topics) or AutoMQ on S3-compatible on-prem storage. All three document such stores, MinIO for example, but none names FlashBlade[^s3-stream] | Streaming retention moves bytes from broker disks to object storage, and on-prem regulated streaming needs a home | Latency profile, request rates and metadata-service behaviour must be tested; IBM may steer Confluent toward its own storage |
| Landing-zone reference designs for data movement | Airbyte self-managed or dlt writing Iceberg to FlashBlade; both document a custom endpoint for S3-compatible stores. Fivetran does not fit today: its data-lake service writes only to Amazon S3, ADLS and Google Cloud Storage, and in hybrid deployment S3-compatible storage is a source, not a destination. Snowflake Openflow can point its S3 processor at another endpoint, but its BYOC mode runs in AWS[^s3-dest] | Movement tools decide where tables land; self-hostable ones keep that decision open | Managed SaaS tools default to cloud destinations; demand may be niche |
| Data Stream as a streaming consumer | Feed Data Stream's vectorization from Kafka or CDC topics so AI indexes stay fresh | Aligns Everpure with the "real-time context for agents" story every buyer here told | Needs connector work; overlaps with Confluent's own agent features |
| Watch partner neutrality shifts | Track whether Informatica (Salesforce) and Confluent (IBM) stay storage-neutral | Changes in certification programmes could open or close doors | Public information only; no signal yet |

*Figure 30.10 — Options matrix (public information only). The highest-leverage lever is the object-storage shift in streaming, because it changes where the bytes physically live.*

## Conversation playbook

**Three questions for product leaders or executives at these companies**

1. *To Confluent/IBM:* "What share of new Confluent workloads land on Freight or WarpStream rather than standard clusters, and what happens to revenue per GB?" **Good answer:** a mix trend plus a story about volume growth outrunning the per-GB decline, with honest numbers for cannibalization.
2. *To Fivetran + dbt Labs:* "What share of the ~$600M ARR comes from customers buying both ingestion and dbt, and how has net retention moved since the merger?" **Good answer:** a cross-sell attach rate and a cohort view, not just logo counts.
3. *To Informatica/Salesforce:* "Which non-Salesforce destinations and sources get first-class roadmap priority in IDMC through 2027?" **Good answer:** named commitments (SAP, Snowflake, Databricks) and contractual neutrality, not "we remain open".

**Three questions for partner architects or engineers**

1. "Which S3-compatible on-prem stores are certified for WarpStream, Tableflow or Redpanda Cloud Topics, and what request rate and latency did you test at?"
2. "When Fivetran or Airbyte writes Iceberg to a customer bucket, which catalogs can it register to, and does it support non-AWS endpoints?"
3. "How does Confluent's Real-Time Context Engine or Streaming Agents expose topics to agents: MCP, REST or Flink SQL?"

**What good answers sound like.** They separate list price from effective price and protocol from product. They give configuration-specific latency and cost numbers. And they admit where platforms now win.

**Don't say this**

- "IBM overpaid for Confluent." On a crude growth-adjusted basis (~0.45x per point of growth, trailing basis; ~0.4x on an NTM estimate) the price was in line with the fastest public data comps (Snowflake ~0.39x, Datadog ~0.40x per point at 2026-12-02).
- "Fivetran acquired dbt Labs." It was an all-stock merger with joint leadership.
- "Informatica is legacy on-prem ETL." Most new business had moved to IDMC cloud consumption before the sale.
- "Salesforce hides Informatica's numbers." Salesforce attributed $470M of Q3 FY2027 revenue to Informatica; what it stopped disclosing that quarter was Agentforce + Data 360 ARR.
- "Kafka already has diskless topics." KIP-1150 is accepted but had not shipped in Apache Kafka as of 4.3.2 (October 2026); the diskless options today are vendor products.
- "Kafka belongs to IBM now." Apache Kafka is an Apache Software Foundation project; IBM owns Confluent.
- "Airbyte's connectors are free, so it costs nothing." The software is free; operating it is not ([Ch 10](../02-pipelines-and-governance/ch10-ingestion-and-integration.md)).

## Key terms

- [Monthly active rows](../glossary.md#monthly-active-rows) — Fivetran's billing unit: distinct rows changed per month per connection.
- [Change data capture](../glossary.md#change-data-capture) — reading a database's log to stream inserts, updates and deletes.
- [Reverse ETL](../glossary.md#reverse-etl) — syncing modeled warehouse data back into operational apps.
- [iPaaS](../glossary.md#ipaas) — integration platform as a service for application-to-application integration.
- [Informatica Processing Unit](../glossary.md#informatica-processing-unit) — Informatica's pre-paid, pooled consumption unit for IDMC services.
- [Bring your own cloud](../glossary.md#bring-your-own-cloud) — the vendor's data plane runs in the customer's cloud account.
- [Diskless Kafka](../glossary.md#diskless-kafka) — Kafka-compatible designs whose primary store is object storage.
- [Master data management](../glossary.md#master-data-management) — resolving duplicate records into one trusted "golden record" per entity.
- [Tableflow](../glossary.md#tableflow) — Confluent feature that materializes Kafka topics as Iceberg or Delta tables.
- [Take-private](../glossary.md#take-private) — a buyout that delists a public company, typically by private equity.
- [All-stock merger](../glossary.md#all-stock-merger) — a combination paid in shares, with no cash price set.
- [Precedent transaction](../glossary.md#precedent-transaction) — a past deal used as a valuation benchmark via its multiples.
- [Open core](../glossary.md#open-core) — a model that gives away an open-source core and sells proprietary features or hosting.

## Sources

[^ibm-close]: IBM, "IBM Completes Acquisition of Confluent," via Stock Titan, https://www.stocktitan.net/news/IBM/ibm-completes-acquisition-of-confluent-making-real-time-data-the-lbuwdbharsqe.html, published 2026-03-17; ChannelWeb UK, "IBM completes $11bn Confluent acquisition," https://www.channelweb.co.uk/news-network/2026/ibm-completes-11bn-confluent-acquisition, published 2026-03; retrieved 2026-11-01. Customer counts company-stated, press-reported.
[^ibm-10q]: IBM, Form 10-Q for the quarter ended 2026-03-31 (Confluent purchase price $11,602M), SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0000051143/000005114326000038/ibm-20260331.htm, published 2026-04; retrieved 2026-11-01.
[^comps-cflt]: AI Data Atlas dataset `data/public_comps.csv`, Confluent row (EV ~$11.0B; FY2025 revenue $1,167M, +21%; Confluent Cloud $624M, +27%; 9.4x EV/trailing revenue), as of 2026-03-17; sources: IBM 10-Q (above) and Confluent Form 10-K FY2025, https://www.sec.gov/Archives/edgar/data/1699838/000169983826000006/cflt-20251231.htm, published 2026; retrieved 2026-11-01. FY2025 figures confirmed against the 10-K and the Business Wire Q4/FY2025 release (meta/verified-facts.md #1).
[^cflt-fin]: AI Data Atlas dataset `data/ch30_confluent_financials.csv` (Confluent GAAP revenue FY2019–FY2025 and Confluent Cloud revenue FY2024–FY2025; fiscal year = calendar year), checked line by line against Confluent's Form 10-Ks: FY2021 (covers FY2019–FY2021), https://www.sec.gov/Archives/edgar/data/1699838/000095017022002008/cflt-20211231.htm, filed 2022-02-24; FY2023 (FY2021–FY2023), https://www.sec.gov/Archives/edgar/data/1699838/000095017024018036/cflt-20231231.htm, filed 2024-02-21; FY2025, https://www.sec.gov/Archives/edgar/data/1699838/000169983826000006/cflt-20251231.htm, filed 2026-02-11. FY2024 Cloud revenue ($492M, +41%) from the Q4 2024 release, Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/1699838/000095017025017884/cflt-ex99_1.htm, published 2025-02-11; retrieved 2026-12-30.
[^cflt-10k]: Confluent, Inc., Form 10-K for fiscal year ended 2025-12-31 (company history, founders, GAAP operating results: revenue $1,166.7M, subscription $1,119.7M, services $47.0M, GAAP operating loss $380.1M), SEC EDGAR, https://www.sec.gov/Archives/edgar/data/1699838/000169983826000006/cflt-20251231.htm, published 2026-02; Confluent via Business Wire, "Confluent Announces Fourth Quarter and Fiscal Year 2025 Financial Results" (Q4 $314.8M; Cloud $624M FY, $169M Q4; non-GAAP operating margin 7.4% vs 2.9%), https://www.businesswire.com/news/home/20260210008002/en/Confluent-Announces-Fourth-Quarter-and-Fiscal-Year-2025-Financial-Results, published 2026-02-10/11; retrieved 2026-11-01. GAAP unless labelled non-GAAP.
[^cflt-ipo]: Confluent, Inc., prospectus under Rule 424(b)(4) dated 2021-06-23 (23,000,000 Class A shares at $36.00; $828.0M gross, about $781.1M net), https://www.sec.gov/Archives/edgar/data/1699838/000119312521199382/d63025d424b4.htm, filed 2021-06-25; IBM price of $31.00 a share: Confluent release, Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/1699838/000110465925119081/tm2532777d2_ex99-1.htm, published 2025-12-08; retrieved 2026-12-30.
[^cflt-pricing]: Confluent, "Confluent Pricing," https://www.confluent.io/confluent-cloud/pricing/, living document; retrieved 2026-12-30.
[^cflt-platform]: Confluent Docs, "Manage Confluent Platform licenses," https://docs.confluent.io/platform/current/installation/license.html, last updated 2026-10-29; retrieved 2026-12-30. Contract terms of one to three years per the FY2025 10-K.
[^cflt-connect]: Confluent, "Confluent Connectors," https://www.confluent.io/product/confluent-connectors/, living document; retrieved 2026-12-30. Company-stated.
[^comps-sf]: AI Data Atlas dataset `data/public_comps.csv`, rows for Snowflake (16.6x EV/NTM; Q3 FY2027 GAAP revenue +43%), Datadog (14.1x; Q3 2026 +35%) and MongoDB (6.4x; Q3 FY2027 +24%), stockanalysis.com statistics pages, close 2026-12-02 (Snowflake's price is before its Q3 FY2027 release that evening); retrieved 2026-12-03. NTM revenue is a FY-guidance proxy; growth is latest-quarter GAAP revenue. Earlier snapshot: Snowflake 16.9x on 35% growth (2026-10-30).
[^comps-ibm]: AI Data Atlas dataset `data/public_comps.csv`, IBM row (Q3 2026, Jul–Sep 2026: Data +19%, includes Confluent, inorganic), source IBM Q3 2026 earnings exhibit, https://www.sec.gov/Archives/edgar/data/0000051143/000005114326000093/ibm-20261021xex991.htm, published 2026-10-21; retrieved 2026-11-01. GAAP segment growth.
[^crm-q2fy27]: Salesforce, Q2 FY2027 results release and investor deck (quarter ended 2026-07-31; Agentforce + Data 360 ARR ~$3.9B; Data 360 ARR $2.4B incl. $1.1B Informatica Cloud ARR; Agentforce ARR definition broadened), investor.salesforce.com and https://s205.q4cdn.com/626266368/files/doc_financials/2027/q2/, published 2026-08-26; retrieved 2026-11-01 via meta/verified-facts.md #19. Company-stated ARR, not GAAP revenue.
[^comps-crm]: AI Data Atlas dataset `data/public_comps.csv`, Salesforce row (market cap $158.32B, EV $192.70B, close 2026-12-02, before the Q3 FY2027 release; after-hours price $171.79, −10.7%), stockanalysis.com, https://stockanalysis.com/stocks/crm/statistics/; retrieved 2026-12-03. Market data. Earlier snapshot: $188.61B market cap, EV $219.58B (2026-10-30).
[^infa-close]: Salesforce via Business Wire (FinancialContent), "Salesforce Completes Acquisition of Informatica," https://markets.financialcontent.com/clarkebroadcasting.mymotherlode/article/bizwire-2025-11-18-salesforce-completes-acquisition-of-informatica, published 2025-11-18; Bloomberg Law, "Salesforce Agrees to Buy Informatica in Deal Worth $8 Billion," https://news.bloomberglaw.com/tech-and-telecom-law/salesforce-agrees-to-buy-informatica-in-deal-worth-8-billion, published 2025-05-27; retrieved 2026-11-01.
[^ca-warn]: California Employment Development Department, WARN reports for 2025-07-01 to 2026-06-30, https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn-report-for-7-1-25-to-6-30-26.pdf, and for 2026-07-01 to 2026-12-28, https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn_report1.xlsx; retrieved 2026-12-30. Covers California sites above the legal notice threshold only.
[^infa-fin]: Informatica Inc., IPO prospectus (NYSE: INFA, October 2021), SEC EDGAR full-text search, https://www.sec.gov/edgar/search/#/q=%22Informatica%20Inc.%22, published 2021-10; retrieved 2026-11-01. IPO date settled background; FY2024 revenue now sourced separately (see infa-fy24).
[^infa-hist]: Informatica Corporation, historical Form 10-K filings (founding 1993; 1999 IPO; FY2014 revenue ~$1.05B, GAAP), SEC EDGAR full-text search, https://www.sec.gov/edgar/search/#/q=%22Informatica%20Corporation%22, n.d.; retrieved 2026-11-01. Recalled; confirmed by the reviewer as settled pre-2025 fact; filing not re-opened.
[^infa-pe]: Permira, "Informatica announces agreement to be acquired by the Permira funds and Canada Pension Plan Investment Board," https://www.permira.com/news-and-insights/news/informatica-announces-agreement-to-be-acquired-by-the-permira-funds-and-canada-pension-plan-investment-board/, published 2015-04-07; retrieved 2026-11-01.
[^infa-2024]: Informatica Inc., definitive information statement (Schedule 14C), "Background of the Merger," https://www.sec.gov/Archives/edgar/data/1868778/000119312525158774/d74603ddefm14c.htm, filed 2025-07-14 (exclusivity agreement 2024-03-10; Wall Street Journal report 2024-04-12; Salesforce ended discussions 2024-04-19); Reuters via Yahoo News, "Salesforce abandons pursuit of Informatica, source says," https://ca.news.yahoo.com/salesforces-talks-buy-informatica-fizzle-233236142.html, published 2024-04-22; retrieved 2026-12-30. The 30% is our arithmetic.
[^infa-ipu]: Informatica blog, "Announcing Consumption Pricing for Informatica Intelligent Data Management Cloud," https://www.informatica.com/blogs/announcing-consumption-pricing-for-informatica-intelligent-data-management-cloud.html, n.d.; retrieved 2026-11-01.
[^ft-dbt-close]: Fivetran, "Fivetran & dbt Labs Complete Merger to Create the Data Infrastructure for Trusted AI Agents," https://www.fivetran.com/press/fivetran-dbt-labs-complete-merger-to-create-the-data-infrastructure-for-trusted-ai-agents, published 2026-06-01; announcement: Business Wire, https://www.businesswire.com/news/home/20251013172495/en, published 2025-10-13; retrieved 2026-11-01. Combined ARR company-stated.
[^merger-ann]: dbt Labs blog, "dbt Labs and Fivetran merge announcement," https://www.getdbt.com/blog/dbt-labs-and-fivetran-merge-announcement, published 2025-10-13; Reuters via TradingView, "a16z-backed data firms Fivetran, dbt Labs to merge in all-stock deal," https://de.tradingview.com/news/reuters.com%2C2025%3Anewsml_L6N3VU00K%3A0-a16z-backed-data-firms-fivetran-dbt-labs-to-merge-in-all-stock-deal, published 2025-10-13; retrieved 2026-11-01. >10,000 customers company-stated.
[^ft-300m]: Fivetran, "Fivetran Surpasses $300M ARR, Driven by Growing AI and Data Movement Demand," https://www.fivetran.com/press/fivetran-surpasses-300m-arr-driven-by-growing-ai-and-data-movement-demand, published 2024-09-27; retrieved 2026-11-01. Company-stated.
[^hvr]: Fivetran, "Fivetran to Acquire HVR; Announces $565 Million in Series D Funding," https://www.fivetran.com/press/fivetran-to-acquire-hvr-announces-565-million-in-series-d-funding, published 2021-09-20; retrieved 2026-11-01.
[^dbt-100m]: dbt Labs blog, "dbt Labs surpasses $100M ARR," https://getdbt.com/blog/dbt-labs-100m-arr-milestone, published 2025-02-05; retrieved 2026-11-01. Company-stated.
[^census]: Business Wire, "Fivetran Signs Agreement to Acquire Census," https://www.businesswire.com/news/home/20250501266140/en, published 2025-05-01; Fivetran blog, "What is reverse ETL?," https://www.fivetran.com/blog/what-is-reverse-etl (Census acquired in May 2025, now Fivetran Activations); retrieved 2026-12-30. No closing-day announcement or price found.
[^tobiko]: Fivetran, "Fivetran Acquires Tobiko Data…," https://www.fivetran.com/press/fivetran-acquires-tobiko-data-to-power-the-next-generation-of-advanced-ai-ready-data-transformation, published 2025-09-03; retrieved 2026-11-01.
[^ft-sdk]: Fivetran blog, "Fivetran Connector SDK: Unlocking every data source," https://www.fivetran.com/blog/fivetran-connector-sdk-unlocking-every-data-source, published 2025-06-02; retrieved 2026-11-01.
[^metricflow]: dbt Labs, "dbt Labs Affirms Commitment to Open Semantic Interchange by Open Sourcing MetricFlow," https://www.getdbt.com/blog/dbt-labs-affirms-commitment-to-open-semantic-interchange-by-open-sourcing-metricflow, published 2025-10-14; retrieved 2026-11-01.
[^dbt-pricing]: dbt Labs, "dbt Pricing," https://www.getdbt.com/pricing, and "How does dbt pricing work?," https://docs.getdbt.com/docs/cloud/billing/how-pricing-works (updated 2026-12-07), living documents; retrieved 2026-12-30. List prices, company-stated.
[^core-v2]: dbt Labs, "Licenses FAQ," https://www.getdbt.com/licenses-faq (change history of 2026-06-01 and 2026-09-15); Fivetran, "Fivetran + dbt Labs Announces New Capabilities to Make Enterprise Data Agent-Ready at dbt Summit 2026," https://www.fivetran.com/press/fivetran-dbt-labs-announces-new-capabilities-to-make-enterprise-data-agent-ready-at-dbt-summit-2026, published 2026-09-16; retrieved 2026-12-30.
[^ft-pricing]: Fivetran, "Pricing," https://www.fivetran.com/pricing, living document; retrieved 2026-11-01. List prices.
[^ft-2025]: Fivetran Docs, "Usage-Based Pricing Updates 2025," https://fivetran.com/docs/usage-based-pricing/2025-pricing-faq, published 2025; retrieved 2026-11-01.
[^ft-2026]: Fivetran Docs, "Usage-Based Pricing Updates 2026," https://fivetran.com/docs/core-concepts/usage-based-pricing/pricing-updates/2026-pricing-updates, published 2025-12/2026; retrieved 2026-11-01.
[^funding]: AI Data Atlas dataset `data/private_funding.csv` (Fivetran Series D 2021-09-20, $565M at $5.6B; dbt Labs Series D 2022-02-24, $222M at $4.2B; both company-stated, via Sacra https://sacra.com/c/fivetran/ and https://sacra.com/c/dbt/), as of 2026-11-01; retrieved 2026-11-01.
[^ab-seriesb]: Airbyte via Business Wire, "Airbyte Closes $150 Million Series B Funding Round Led by Altimeter Capital and Coatue Management," https://www.businesswire.com/news/home/20211217005648/en/, published 2021-12-17; retrieved 2026-11-01. Company-stated valuation.
[^ab-ai]: Airbyte via Business Wire, Airbyte 1.0 launch with AI Assistant for Connector Builder, https://www.businesswire.com/news/home/20240924140740/en, published 2024-09-24; retrieved 2026-11-01.
[^ab-agents]: Airbyte Docs, "Nov 2026: The Airbyte MCP is live, plus semantic search and nine certified connectors," https://docs.airbyte.com/community/newsletter-archive/nov-2026-the-airbyte-mcp-is-live-plus-semantic-search-and-nine-certified-connectors, published 2026-11; Airbyte via Business Wire (FinancialContent), "Airbyte Agents Launched to Fix the Data Problem Breaking AI Agents," https://www.financialcontent.com/article/bizwire-2026-5-5-airbyte-agents-launched-to-fix-the-data-problem-breaking-ai-agents, published 2026-05-05; retrieved 2026-12-30. Company-stated.
[^ab-license]: Airbyte Docs, "Licenses," https://docs.airbyte.com/community/licenses/, living document; retrieved 2026-11-01.
[^ab-pricing]: Airbyte, "Pricing," https://www.airbyte.com/pricing, living document; retrieved 2026-11-01.
[^s3-dest]: Fivetran Docs, "Managed Data Lake Service," https://fivetran.com/docs/destinations/managed-data-lake-service, and "Hybrid Deployment," https://fivetran.com/docs/deployment-models/hybrid-deployment; Airbyte Docs, "S3 Data Lake," https://docs.airbyte.com/integrations/destinations/s3-data-lake; dltHub Docs, "Filesystem" destination, https://dlthub.com/docs/dlt-ecosystem/destinations/filesystem; Snowflake Docs, PutS3Object, https://docs.snowflake.com/en/user-guide/data-integration/openflow/processors/puts3object, and "About Openflow," https://docs.snowflake.com/en/user-guide/data-integration/openflow/about; living documents; retrieved 2026-12-30.
[^rp-fund]: Redpanda, "Redpanda Raises $100M Series D," https://www.redpanda.com/press/redpanda-raises-100m-launches-enterprise-agentic-ai-platform, published 2025-04; Bloomberg Law, "GV, Lightspeed Funding Lifts Redpanda to Unicorn Valuation," https://news.bloomberglaw.com/ip-law/gv-lightspeed-funding-deal-lifts-redpanda-to-unicorn-valuation, published 2025-04; retrieved 2026-11-01.
[^rp-iceberg]: Redpanda, "Redpanda 25.1: Iceberg Topics now generally available," https://redpanda.com/blog/redpanda-25-1-iceberg-topics-ga, published 2025-04-07; retrieved 2026-11-01.
[^rp-streamfest]: Redpanda, "Streamfest day 2: Smarter streaming in the cloud and the future of Kafka," https://www.redpanda.com/blog/redpanda-streamfest-2025-day-2, published 2025; retrieved 2026-11-01.
[^rp-benthos]: Redpanda acquisition of Benthos (launched as Redpanda Connect), announced May 2024, terms undisclosed; reviewer-confirmed as settled pre-2025 fact; primary announcement URL not retrieved in this session.
[^matillion-e]: TechCrunch, "Matillion raises $150M at a $1.5B valuation for its low-code approach to integrating disparate data sources," https://techcrunch.com/2021/09/15/matillion-raises-150m-at-a-1-5b-valuation-for-its-low-code-approach-to-integrating-disparate-data-sources/, published 2021-09-15; retrieved 2026-12-30. Series E led by General Atlantic; valuation press-reported.
[^matillion-ceo]: Matillion, "Matillion Names Data Integration Pioneer Girish Pancha as CEO to Lead the AI Data Automation Revolution," https://www.matillion.com/news/matillion-unveils-new-ceo, published 2026-08-04; retrieved 2026-12-30.
[^matillion]: Matillion, "Pricing," https://matillion.com/pricing, living document; retrieved 2026-11-01.
[^estuary]: Estuary, "About Estuary," https://estuary.dev/about/ (founded 2019; $17M Series A led by M13; 200+ connectors), living document; Series A release datelined New York, via Venture Capital Access Online, https://www.vcaonline.com/news/2025102107/estuary-raises-17m-series-a-to-power-ai-for-enterprises-with-right-time-data-movement/, published 2025-10-21; SiliconANGLE (also $17M), https://siliconangle.com/2025/10/21/estuary-raises-14m-try-solve-one-hardest-problems-data-movement/, published 2025-10-21; retrieved 2026-12-30.
[^qlik-talend]: Qlik, "Qlik Acquires Talend," https://www.qlik.com/us/news/company/press-room/press-releases/qlik-acquires-talend, published 2023-05-16; retrieved 2026-11-01. Terms undisclosed.
[^qlik-olh]: Qlik, "Qlik Open Lakehouse Now Generally Available, Giving Enterprises Rapid, AI-Ready Data on Apache Iceberg," https://www.qlik.com/us/news/company/press-room/press-releases/qlik-open-lakehouse-now-generally-available, published 2025-09-16; retrieved 2026-12-30.
[^boomi-dell]: Dell Technologies sale of Boomi to Francisco Partners and TPG (announced 2021-05, $4B announced value; closed 2021-10); reviewer-confirmed as settled pre-2025 fact; Dell press release URL not retrieved in this session.
[^rivery]: Boomi via Business Wire, "Boomi Boosts Data Management Capabilities with Acquisition of Modern Data Integration Provider Rivery," https://www.businesswire.com/news/home/20241212909154/en, published 2024-12-12; Calcalist (~$100M, press-reported), https://www.calcalistech.com/ctechnews/article/h1eodtavjl, 2024-12; retrieved 2026-11-01.
[^elementary]: iTWire/Business Wire, "Boomi acquires Elementary Data…," https://itwire.com/it-industry-news/deals/boomi-acquires-elementary-data-to-bring-trusted-governed-data-to-the-ai-era, published 2026-10-19; retrieved 2026-11-01.
[^mulesoft]: Salesforce, "Salesforce Signs Definitive Agreement to Acquire MuleSoft," https://investor.salesforce.com/news/news-details/2018/Salesforce-Signs-Definitive-Agreement-to-Acquire-MuleSoft/default.aspx, published 2018-03-20; retrieved 2026-11-01. MuleSoft FY2017 revenue (~$297M, GAAP) recalled from its 10-K; reviewer-confirmed as settled pre-2025 fact; filing not re-opened.
[^hashicorp]: IBM–HashiCorp acquisition (announced 2024-04, ~$6.4B; closed 2025-02) and HashiCorp FY2024 revenue (~$583M, GAAP, fiscal year ended 2024-01-31), SEC EDGAR full-text search, https://www.sec.gov/edgar/search/#/q=%22HashiCorp%22, n.d.; retrieved 2026-11-01. Recalled; reviewer-confirmed as settled pre-2025 fact; filings not re-opened.
[^ibm-ss]: IBM Newsroom, "IBM Completes Acquisition of StreamSets and webMethods," https://newsroom.ibm.com/2024-07-01-IBM-Completes-Acquisition-of-StreamSets-and-webMethods,-Bolstering-its-Automation,-Data-and-AI-Portfolios, published 2024-07-01; retrieved 2026-11-01.
[^ma-csv]: AI Data Atlas dataset `data/ma_deals.csv` (rows: IBM–Red Hat; Confluent–Immerok, $54.9M cash per 10-Q; Confluent–WarpStream, $135.1M per 10-Q Q3 2024 https://www.sec.gov/Archives/edgar/data/1699838/000095017024119042/cflt-20240930.htm; IBM–DataStax, closed 2025-05-28; Fivetran–GX Core stewardship, 2026-05-13), as of 2026-11-01; retrieved 2026-11-01.
[^tableflow]: Confluent, "Confluent Announces the General Availability of Tableflow," Business Wire, https://www.businesswire.com/news/home/20250318342911/en/confluent-announces-the-general-availability-of-tableflow, published 2025-03-18; retrieved 2026-11-01.
[^freight]: Confluent, "Freight Clusters Are Generally Available," https://www.confluent.io/blog/freight-clusters-are-generally-available/, published 2025; retrieved 2026-11-01. Company claims.
[^confluent-intel]: Confluent, "Introducing Real-Time Context Engine," https://www.confluent.io/blog/introducing-real-time-context-engine-ai/, published 2025-10; retrieved 2026-11-01.
[^kip1150]: Aiven, "KIP-1150 accepted and the road ahead," https://aiven.io/blog/kip-1150-accepted-and-the-road-ahead, published 2026-03-12; retrieved 2026-11-01.
[^bufstream-cw]: Buf, "CoreWeave Acquires Bufstream," https://buf.build/blog/coreweave-acquires-bufstream, published 2026-05-08; retrieved 2026-12-30. Terms undisclosed; the former Bufstream documentation now redirects to this post.
[^s3-stream]: WarpStream Docs, object-store guide (MinIO, Ceph, R2 and others), https://docs.warpstream.com/warpstream/byoc/deploy/different-object-stores; Redpanda Docs, "Cloud Topics" (S3, ADLS, GCS, MinIO), https://docs.redpanda.com/current/develop/manage-topics/cloud-topics/, and object-storage properties for tiered storage, https://docs.redpanda.com/current/reference/properties/object-storage-properties/; AutoMQ Docs, deployment overview, https://www.automq.com/docs/automq/deployment/overview; living documents; retrieved 2026-12-30. None of these pages names FlashBlade.
[^lakeflow]: Databricks Docs, "Managed connectors in Lakeflow Connect," https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/, living document; retrieved 2026-11-01.
[^openflow]: Snowflake, "Snowflake Agrees to Acquire Open Data Integration Platform, Datavolo," https://www.snowflake.com/news/snowflake-agrees-to-acquire-open-data-integration-platform-datavolo/, published 2024-11-20; retrieved 2026-11-01.
[^everpure-ds]: Everpure, "Everpure Announces Data Stream," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-data-stream.html, published 2026-06-17; retrieved 2026-11-01.
[^1touch]: Computer Weekly, "Everpure aims to bridge AI data gap with Universal Data Intelligence," https://www.computerweekly.com/news/366644438/Everpure-aims-to-bridge-AI-data-gap-with-Universal-Data-Intelligence, published 2026-06; retrieved 2026-11-01.
[^crm-q3fy27]: Salesforce, "Salesforce Delivers Record Third Quarter Fiscal 2027 Results," https://investor.salesforce.com/news/news-details/2026/Salesforce-Delivers-Record-Third-Quarter-Fiscal-2027-Results/default.aspx, published 2026-12-02; retrieved 2026-12-03 (via refresh note r1-public). Q3 FY2027 = Aug–Oct 2026: revenue $11.63B (+13%, GAAP) including $470M from Informatica ($454M subscription and support); Data 360, Platform & Other segment $3.70B (+26% cc); usage KPIs company-stated; FY2027 guide $46.25–46.40B (company guidance). Agentforce + Data 360 ARR not disclosed in Q3 (press-reported observation, FourWeekMBA, https://fourweekmba.com/ai-salesforce-skips-agentforce-arr-work-units-hit-7-2b-in-q3/, ~2026-12-02).
[^infa-fy24]: Informatica Inc., "Informatica Reports Fourth Quarter and Full-Year 2024 Financial Results," Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001868778/000186877825000004/infa-2024q4x8k_ex991.htm, published 2025-02-13; retrieved 2026-12-03. GAAP; FY = calendar year; FY2024 total revenue $1.64B (+2.8%); Q4 2024 $428.3M (−3.8%).
[^infa-q1fy25]: Informatica Inc., "Informatica Reports First Quarter 2025 Financial Results," Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/1868778/000186877825000011/infa-2025q1x8k_ex991.htm, published 2025-05-07; retrieved 2026-12-30. Net debt reconciliation at 2025-03-31: term loan $1,819M less cash and short-term investments $1,252M = $567M. EV and multiple are our arithmetic; the ~$8B is net of the stake Salesforce already held.
[^walia]: Fortune, commentary by Amit Walia, CEO of Informatica, a Salesforce company, on the $8B merger, https://fortune.com/2025/12/06/informatica-ceo-amit-walia-why-8-billion-merger-with-salesforce/, published 2025-12-06; retrieved 2026-12-03. Role as of December 2025; later changes not checked.
[^infa-2026]: Salesforce, "Informatica Expands Microsoft Collaboration with Open Mirroring Support for Microsoft Fabric…," https://www.salesforce.com/news/press-releases/2026/03/18/informatica-microsoft-fabric-integration-pod-expansion/, published 2026-03-18; Informatica, "Informatica Brings Headless Data Management and Iceberg Governance to Snowflake," https://www.informatica.com/about-us/news/news-releases/2026/05/20260520-informatica-brings-headless-data-management-and-iceberg-governance-to-snowflake.html, published 2026-05-20 (with a parallel Databricks release the same day); Informatica blog on the Spring 2026 IDMC release (Data 360 Connector), https://www.informatica.com/blogs/activate-enterprise-data-with-trusted-context-new-capabilities-in-idmcs-spring-2026-release.html; Salesforce, "Informatica Processing Units - IPU Rate Card," https://www.salesforce.com/en-us/wp-content/uploads/sites/4/documents/ipu-rate-card.pdf, updated 2026-08-04; retrieved 2026-12-30. Company-stated.
[^maia]: Matillion, "Matillion unveils agentic data team, Maia," https://www.matillion.com/news/matillion-unveils-agentic-data-team-maia, published 2025-06-03; PR Newswire, "Matillion Launches Maia's Migration Agent," https://tools.prnewswire.com/en-us/live/20823/release/20260326EN20484, published 2026-03-26; PR Newswire, "Matillion Launches Maia Foundation on Google BigQuery," https://tools.prnewswire.com/en-us/live/20813/release/20260709EN00643, published 2026-07-09; retrieved 2026-12-03. Company-stated.
[^ignite26]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/, published 2026-11-17; Salesforce press release, "Salesforce Turns Enterprise Applications into Enterprise Capabilities" (Data 360 MCP Server GA), https://www.salesforce.com/ap/news/press-releases/2026/08/25/salesforce-turns-enterprise-applications-into-enterprise-capabilities/, published 2026-08-25; retrieved 2026-12-03. Company-stated GA/preview labels (Fabric HorizonDB preview; Data 360–OneLake federation GA).
[^openflow-oracle]: Oracle, "Oracle Expands Native AI and Data Services on OCI with Snowflake," https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/, published 2026-10-27 (Openflow Connector for Oracle, built on XStream, private preview); retrieved 2026-12-03 via refresh note r4-product.
[^putrows]: AWS What's New, "Amazon S3 Tables now support writing rows directly into Apache Iceberg tables at up to 80% lower cost," https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/, published 2026-11-29; Amazon, "2026 AWS re:Invent News Briefing" (Aurora PostgreSQL to S3 Tables replication, preview), https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates, published 2026-11-30; retrieved 2026-12-03. Cost figure is a company claim.
[^kafka43]: Apache Kafka, "Apache Kafka 4.3.0 Release Announcement," https://kafka.apache.org/blog/2026/05/22/apache-kafka-4.3.0-release-announcement/, published 2026-05-22; "Apache Kafka 4.3.2 Release Announcement," https://kafka.apache.org/blog/2026/10/23/apache-kafka-4.3.2-release-announcement/, published 2026-10-23; retrieved 2026-12-03.
[^prefect-dagster]: Dagster Labs, homepage banner "Dagster is now part of Prefect," https://dagster.io/, checked 2026-12-03; customer FAQ, https://dagster.io/dagster-customer-faq; via `data/ma_deals.csv` (announced 2026-07-13); retrieved 2026-12-03. Closing date not disclosed (checked 2026-12-30): the July 2026 FAQ expected it "in the coming weeks," and by 2026-11-23 the Dagster site ran under Prefect Technologies' services agreement, https://dagster.io/terms.
[^apple-ascend]: MacRumors, "Apple Acquires Ascend.io," https://macrumors.com/2026/10/30/apple-acquires-ascend-io/, published 2026-10-30 (based on a European Commission notice; licence-and-hire structure, no price disclosed; Ascend.io winding down); retrieved 2026-12-03. Press-reported; Apple has not commented.
