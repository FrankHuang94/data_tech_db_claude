# r4-product findings: product, platform, standards and policy news (2026-10-15 → 2026-12-03)

Researcher: `r4-product`. Retrieved 2026-12-03. Live web search (~45 queries and fetches). snowflake.com, businesswire.com and the Fabric community blog returned HTTP 403 to fetch, so Snowflake and Fabric details come from search snippets of the primary pages plus secondary recaps. Those items are flagged. Labels: **company-stated**, **GAAP**, **non-GAAP**, **press-reported**, **estimate**, **[VERIFY]**.

Staged CSV: `data/staging/r4-product-ma_deals.csv` (SAP–Reltio new; SAP–Prior Labs new; SAP–Dremio CORRECTION with disclosed value).

---

## 1. Everpure (formerly Pure Storage; NYSE: P)

- **Q3 FY2027 results** (quarter ended 2026-11-01; FY2027 ≈ Feb 2026–Jan 2027; released 2026-11-18):
  - Total revenue $1,459.8M, +51% YoY (GAAP). Product revenue $948M (+77%). Subscription services revenue $512M (+19%).
  - Subscription ARR $2.2B, +20% (company-stated KPI). RPO $4.2B, +44% (GAAP).
  - Gross margin 68.0% (GAAP) / 69.2% (non-GAAP).
  - Operating income $150M, 10.3% margin (GAAP) / $345M, 23.6% margin (non-GAAP).
  - Net income $100M, $0.29 diluted EPS (GAAP) / $300M, $0.86 (non-GAAP).
  - Operating cash flow $443M. Free cash flow $265M (non-GAAP), against −$238M in Q2.
  - Cash and investments $1.1B. Buybacks about $67M (0.5M shares).
  - Source: Everpure 8-K Ex. 99.1, "Everpure Announces Third Quarter Fiscal 2027 Financial Results", https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm, published 2026-11-18.
- **Guidance raised for the third straight quarter** (company guidance, 2026-11-18):
  - Q4 FY2027: revenue $1.50–1.52B (+42–43%); non-GAAP operating income $350–360M.
  - FY2027: revenue $5.20–5.21B (+42%), up from $5.03–5.07B; non-GAAP operating income $1.08–1.09B (+71–72%), up from $940–960M.
  - Source: same 8-K exhibit, 2026-11-18.
- **Financial Analyst Meeting, 2026-09-23 (Santa Clara). The atlas missed this.**
  - Preliminary FY2028 outlook (FY2028 ≈ Feb 2027–Jan 2028): revenue **$7.0–7.3B (+39–45%)** and non-GAAP operating income **$1.7–1.9B (+80–100%)**. The company calls this an initial outlook, not formal guidance; formal FY2028 guidance comes after planning. An implied ~23–27% non-GAAP operating margin is our arithmetic (estimate).
  - Four growth vectors:
    - Core & Core AI: FlashArray, FlashBlade, Evergreen//One.
    - **Modern Data Software**: Data Intelligence, Data Stream, Portworx, Resilience, Cloud.
    - Scale AI: FlashBlade//EXA for neoclouds and AI natives.
    - Hyperscale Solutions: DirectFlash for hyperscalers.
  - The three new vectors are targeted at **~20% of revenue by FY2030** (company-stated).
  - Capital priorities include M&A, plus buybacks to offset SBC.
  - The Q3 call reiterated the FY2028 outlook, and management denied pulling revenue forward from FY2028.
  - Sources: Everpure press release, "Everpure's Expanding Business Model Fuels New Long-Term Outlook", https://www.everpuredata.com/company/newsroom/press-releases/expanding-business-model-fuels-new-long-term-outlook.html, published 2026-09-23; Motley Fool, "Everpure (P) Q3 2027 Earnings Call Transcript", https://www.fool.com/earnings/call-transcripts/2026/11/19/everpure-p-q3-2027-earnings-call-transcript/, published 2026-11-19 (press-reported transcript).
- **Data-management product release, 2026-09-30, under the "Data Primacy" framing.** Everpure said all items would be available in **October 2026** (company-stated).
  - Everpure **Data Intelligence** (the ex-1touch product) gains **native MCP integration**. AI agents and security tools can query live data catalogs in natural language and see each dataset's sensitivity classification.
  - "Privacy-first file intelligence" shows who can access each file share and how stale it is, without reading file contents.
  - Turnkey deployment via Pure1.
  - **PureKVA on FlashBlade** stages KV/context into GPU memory for "up to 20x faster time-to-first-token" (vendor claim).
  - DeepReduce data reduction, plus an open-weight-model reference architecture.
  - The Q3 release repeats the MCP integration and PureKVA as Q3 highlights.
  - Sources: Everpure press release, "Everpure Announces New Data Management Capabilities for Production AI at Scale", https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-new-data-management-capabilities-for-production-ai.html (also PR Newswire https://www.prnewswire.com/news-releases/everpure-announces-new-data-management-capabilities-for-production-ai-at-scale-302893569.html), published 2026-09-30.
- **Second top-five hyperscaler DirectFlash design win "secured"** in Q3 (company-stated). Q2 described it as expected. On the call, the CFO said shipments start around mid-calendar 2027 with minimal FY2027 contribution (press-reported transcript). The customer is not named, so do not name Meta for this win. Sources: Q3 8-K (2026-11-18); Motley Fool transcript (2026-11-19).
- **Other Q3 release highlights** (all company-stated; source: Q3 8-K, 2026-11-18):
  - FlashBlade//EXA ranked first on every checkpointing and KV-cache metric in the MLPerf Storage v3.0 closed division.
  - Joined the **S&P 500 in September 2026**.
  - Leader in the 2026 Gartner MQs for Enterprise Storage Platforms and for Infrastructure Platform Consumption Services, and in the 2026 IDC MarketScape for Container Data & Infrastructure Management Software.
  - Everpure's own "Global Data Sovereignty Report 2026" survey says 90% see sovereignty as a business concern but 64% lack a formal strategy. This is a company-commissioned survey.
- **1touch cash:** the 9-month cash-flow statement shows $125.3M net cash paid for the acquisition. That is consistent with the $125.0M consideration already in the atlas (GAAP). Source: Q3 8-K, 2026-11-18.
- **Portworx:** new AI, VM and Kubernetes data capabilities were announced at KubeCon on 2026-11-10 (company newsroom; details not pulled) [VERIFY: specifics].
- **No new public Everpure partnership announcements with Databricks, Snowflake or NVIDIA** were found for Oct–Nov 2026. The Databricks Storage Ecosystem / OpenSharing connector status is still the June 2026 private preview [VERIFY: GA].

## 2. AWS — re:Invent 2026 (Las Vegas, 2026-11-30 → 12-04; still in progress at retrieval)

- **Amazon Athena powered by DuckDB: public preview, 2026-12-01.** This is the first AWS analytics service rebuilt on DuckDB and the first product from the DuckLabs deal.
  - AWS claims up to 2x faster than Athena engine v3 and up to 50% lower cost on queries scanning ≥100 GB (company claims).
  - Live in 5 regions.
  - A new distributed add-on, **"DuckDB Scales"**, splits large queries across many nodes. AWS plans to open-source it in 2027.
  - DuckDB is also coming to **EMR and Redshift** through 2027.
  - GA is targeted for 2027 (some reports say H1 2027). AWS advises keeping production on engine v3 until then.
  - Sources: Amazon, "2026 AWS re:Invent News Briefing", https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates, published 2026-11-30 (live-updated); GeekWire, "Amazon's DuckDB bet takes shape as AWS rebuilds Athena…", https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/, published 2026-12-01 [VERIFY: exact day]; TechRepublic, https://www.techrepublic.com/article/news-amazon-athena-duckdb-query-costs/, published 2026-12 (press-reported).
- **AWS–DuckLabs closing:** still not confirmed by a primary source. One secondary source says it closed on 2026-08-31 [VERIFY]. Keep "announced" in `ma_deals.csv`.
- **S3 Tables, three launches:**
  - **PutRows API** (2026-11-29): applications stream rows directly into S3 Iceberg tables with no ingestion infrastructure. Rows are queryable in about 1 minute. AWS claims up to 80% lower cost than self-managed streaming ingestion (company claim). Source: AWS What's New, "Amazon S3 Tables now support writing rows directly into Apache Iceberg tables at up to 80% lower cost", https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/, published 2026-11-29.
  - **Managed Hive→Iceberg migration** (Glue-registered Parquet Hive tables, same account and region). Source: AWS What's New, https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-managed-migration-hive-to-iceberg/, published 2026-11-04.
  - **All Iceberg V3 data types** (variant, nanosecond timestamps, geometry/geography). V2→V3 upgrade is in place and one-way. Source: AWS What's New, https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-s3-tables-iceberg-v3-data-types/, published 2026-09-30.
- **Other S3 items** (Amazon re:Invent briefing, 2026-11-30; statuses mostly inferred from URL slugs) [VERIFY status for each]:
  - S3 System Tables.
  - S3 Tables metrics in Storage Lens.
  - S3 Files can now be mounted by agents outside the VPC.
  - S3 Metadata drops the price dimension for live inventory tables.
  - Reports say **S3 Intelligent-Tiering becomes the default storage class** [VERIFY before using; this is a material storage-economics change].
  - No new S3 Vectors launch was found.
- **Databases** (same briefing, 2026-11-30): **Aurora PostgreSQL → S3 Tables continuous replication (preview)**, an Iceberg zero-ETL path; **Aurora database branching (preview)**; Aurora cluster group for MySQL (preview); Redshift Serverless express configuration.
- **AWS Context (GA):** a context graph mapping how a company's data connects. Graph creation and storage are free across Aurora, RDS, DynamoDB, Athena, Redshift and S3 Tables. The **Glue Data Catalog gains semantic context/search and discovery of Snowflake Horizon and Databricks Unity Catalog** [VERIFY status]. Glue 6.1 and a SageMaker AI Catalog were also listed. Source: Amazon re:Invent briefing, 2026-11-30.
- **Bedrock and agents** (company-stated; Amazon re:Invent briefing, 2026-11-30):
  - More than 300,000 organizations run inference on Bedrock.
  - AgentCore has "tens of thousands" of customers, and Q3 2026 agent deployments were 2x the prior three quarters combined.
  - Bedrock Gateway (gated preview) adds per-user/group/role spend limits.
  - **Claude on-premises via AWS AI Factories** runs Bedrock inference in customers' own data centers [VERIFY: GA/preview]. This is relevant to on-prem AI data and storage.
- **ClickHouse–AWS expanded collaboration (2026-11-23).** This is a five-year framework for ClickHouse to invest **>$1.5B** in software, services and solutions on AWS. It is a framework, not disclosed committed spend.
  - AWS go-to-market funding rises to up to 4x the December 2024 agreement.
  - MCP integrations with Bedrock, AgentCore and Amazon Quick.
  - ClickHouse says its AWS customer count has quadrupled and AWS Marketplace run-rate is up >10x since December 2024 (company-stated).
  - This is a commercial agreement, not M&A or funding, so it is not staged.
  - Source: ClickHouse blog, "ClickHouse expands AWS strategic collaboration…", https://clickhouse.com/blog/clickhouse-expands-aws-strategic-collaboration-scale-unified-enterprise-ai-data-stack, published 2026-11-23.

## 3. Microsoft — Ignite 2026 (San Francisco and online, 2026-11-17 → 20)

- **Azure HorizonDB is now GA** (the atlas still says preview). Its AI model management, AI Functions and AI Pipelines, mirroring to Fabric, and DMS migration to HorizonDB are in preview. Oracle-to-PostgreSQL migration in Azure DMS is in preview. Cobalt 200 compute for PostgreSQL is GA. Source: Microsoft, "Microsoft Ignite 2026 Book of News", https://news.microsoft.com/events/ignite/2026/book-of-news/, published 2026-11-17.
- **Fabric HorizonDB (preview)** is a new serverless PostgreSQL inside Fabric. It provisions in seconds, auto-pauses, mirrors to OneLake (auto-converted to Delta), and supports translytical queries and reverse ETL from the Fabric Data Warehouse. Also announced:
  - **Database Hub in Fabric GA**.
  - **Rayfin / Fabric apps GA**, with >100,000 Rayfin apps built since preview (company-stated).
  - **Fabric IQ** integrations in Microsoft Copilot and Fabric apps GA, and Power BI semantic models in Copilot GA.
  - Fabric IQ ontologies for GitHub Copilot, plus ChatGPT/Claude connectors, in preview.
  - Source: Book of News, 2026-11-17.
- **Azure Databricks native storage in OneLake GA.** Unity Catalog managed tables can be stored natively in OneLake under one copy and shared governance. Reading OneLake from Azure Databricks was already GA; the storage piece was beta in mid-2026. A **OneLake on-demand billing** option was announced 2026-11-30 [VERIFY details]. Sources: Microsoft Fabric blog, "OneLake: The unified foundation for data, context, governance, and AI", https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/onelake-the-unified-foundation-for-data-context-governance-and-ai/5423035, published 2026-11-17; Fabric blog, "On-Demand Billing for OneLake", https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/on-demand-billing-for-onelake-pay-only-for-what-you-use/5428932, published 2026-11-30. Both are search snippets; fetch was blocked.
- **Salesforce Data 360 ↔ OneLake Data Federation GA** (zero-copy query of OneLake from Data 360). A Data 360 shortcut into OneLake is in preview. Salesforce in Copilot is in preview. Source: Book of News, 2026-11-17.
- **Purview** (all preview): faster automatic classification and labeling; Copilot DLP that blocks sensitive files even when unlabeled; AI-agent data security for Windows endpoint agents. Source: Book of News, 2026-11-17.
- **Foundry and agents:**
  - Foundry IQ knowledge graphs and Microsoft-Retriever-1 in preview.
  - **Work IQ context GA across Copilot, GitHub Copilot, Foundry and agents via MCP**.
  - Agent 365 cost management in preview.
  - Foundry catalog has >11,000 models (company-stated).
  - Source: Book of News, 2026-11-17.

## 4. Snowflake

- **"Expedition 2026" replaced BUILD.** It was a virtual global event (Americas 2026-11-03 → 05; other regions 11-04 → 06) and included a pre-recorded Satya Nadella talk. Source: Snowflake press release, "Snowflake to Showcase Enterprise-Wide Agentic Transformation at EXPEDITION 2026…", https://www.snowflake.com/en/news/press-releases/snowflake-agentic-transformation-expedition-2026-speaker-satya-nadella/, published 2026-10-05.
- **Business Ontology** is the newest capability in **"Horizon Context"**, which Snowflake describes as the home for governed business context inside Horizon Catalog.
  - The ontology governs official meanings, semantic views compute them, and "Cortex Sense" infers undefined ones. Only approved definitions are served to CoCo and CoWork agents.
  - Status: **private preview**, with public preview "soon".
  - **Cortex AI Gateway** (inference, observability, cost budgets and quotas) is reported GA [VERIFY].
  - Sources: Snowflake/Business Wire press release, "Snowflake Helps Enterprises Deploy AI Agents with Trusted Business Context and Built-In Controls", https://www.snowflake.com/en/news/press-releases/expedition-2026-business-ontology-ai-gateway/ (Business Wire https://www.businesswire.com/news/home/20261103628258/en/), published 2026-11-03; Snowflake blog, "Business Ontology: Governed Context for AI", https://www.snowflake.com/en/blog/business-ontology-context/, published 2026-11-03.
- **CoWork and CoCo adoption** (company-stated): CoWork is used by **>5,800 accounts** and CoCo by **>9,100**.
  - New items: Skills and Plugin Sharing, Profiles, CoCo Cloud Agents, and CoCo mode in Snowsight.
  - CoCo for Excel and Google Sheets is in preview (2026-11-03).
  - Source: Snowflake press release, "Snowflake CoCo and CoWork Power the Agentic Enterprise…", https://www.snowflake.com/en/news/press-releases/expedition-2026-coco-cowork/, published 2026-11-03.
- **Data engineering, Iceberg and real-time** (Snowflake blog "Fuel Every Agent and App with Data That Keeps Pace", https://www.snowflake.com/en/blog/autonomous-data-engineering-ai-agents-apps/, published 2026-11-03, plus secondary recaps):
  - Snowpark Connect reads and writes Iceberg tables managed by Horizon, AWS Glue and Unity Catalog.
  - Iceberg Time Travel and tags are GA per the blog, but the docs label them preview [VERIFY].
  - Iceberg v3 in Snowpark Connect is in private preview.
  - Recaps list **Open Data Sharing via Apache Polaris (read-only live Iceberg for external clients)** as GA, plus Snowpipe Streaming and Interactive Analytics GA (sub-second) [VERIFY all three].
- **Snowflake on OCI, announced 2026-10-27 at Oracle AI World.** Snowflake will become a native, first-party OCI service.
  - Oracle handles pricing, discounts and billing, and Universal Credits apply.
  - It is planned, with no launch date or pricing yet.
  - Snowflake also announced an **Openflow Connector for Oracle** (built on XStream) in private preview.
  - Strategic read: Snowflake is now first-party or marketplace-native on all four hyperscalers' commercial rails, while also selling against Oracle's own Autonomous AI Lakehouse.
  - Source: Oracle press release, "Oracle Expands Native AI and Data Services on OCI with Snowflake", https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/, published 2026-10-27; mirrored at https://www.snowflake.com/en/news/press-releases/oracle-expands-native-ai-and-data-services-on-oci-with-snowflake/.
- **Leadership:** database researcher **Jeff Naughton joined as Technical Fellow** on 2026-11-09. No C-suite changes were found in the window. Source: Snowflake press release, "Jeff Naughton Joins Snowflake", https://www.snowflake.com/en/news/press-releases/jeff-naughton-joins-snowflake/, published 2026-11-09.
- **M&A:** no new Snowflake deal in Oct–Nov 2026. Natoma closing is still unconfirmed [VERIFY].

## 5. Databricks

- **Second-generation, "always-on" Genie (2026-11-11).**
  - **Genie and Genie Ontology are GA.** This resolves the atlas's [VERIFY: Preview vs GA] for Genie Ontology.
  - Genie Search (one governed search across structured and unstructured data, including Drive, Jira and Confluence), Ontology Manager and the always-on mode are in preview or beta, with no dates.
  - Secondary coverage says **Unity Gateway** sets which tools an agent can call, which actions need approval and the spend cap.
  - Source: Databricks press release, "Databricks Launches New Always-on Genie: Autonomous AI for Complex Enterprise Work", https://www.databricks.com/company/newsroom/press-releases/databricks-launches-new-always-genie-autonomous-ai-complex, published 2026-11-11.
- **~$3B investment across Europe and the Middle East over three years** (company-stated). Databricks plans to train ~500,000 people across EMEA by 2030 and grow EMEA headcount ~50%. A separate >$500M Netherlands pledge came on 2026-11-10. Canada business grew >125% (company-stated), and Databricks plans to train 50,000 people in Canada. Sources: BigDATAwire reprint, "Databricks Plans $3B Investment in Europe and the Middle East", https://www.hpcwire.com/bigdatawire/this-just-in/databricks-plans-3b-investment-in-europe-and-the-middle-east/, published 2026-11-12 (London dateline; some outlets say 11-11); Databricks press release, "Databricks Grows Canadian Business More Than 125%…", https://www.databricks.com/company/newsroom/press-releases/databricks-grows-canadian-business-more-125-commits-training-data-ai, 2026-11 [VERIFY: day].
- **Lakebase Postgres GA on Google Cloud.** Source: Databricks blog, "Lakebase Postgres is now generally available on Google Cloud", https://www.databricks.com/blog/lakebase-postgres-now-generally-available-google-cloud, ~2026-11-02 [VERIFY: date].
- **Two-way Unity Catalog ↔ Google Cloud Lakehouse catalog federation** (2026-11-17):
  - Mount Google-managed Iceberg tables in Unity Catalog (GA).
  - BigQuery and other engines read UC-managed tables without copies.
  - Source: Databricks blog, "Advancing Catalog Interoperability with Unity Catalog and Google Cloud's Borderless Lakehouse", https://www.databricks.com/blog/advancing-catalog-interoperability-unity-catalog-and-google-clouds-borderless-lakehouse, published 2026-11-17.
- **Release notes:** Delta Sharing between Databricks accounts across regulatory domains is GA (2026-11-19). The Genie One Windows desktop app is GA (2026-11-26). Source: Azure Databricks release notes, November 2026, https://learn.microsoft.com/en-us/azure/databricks/release-notes/product/2026/november.
- **SAP Databricks expansion (2026-10-29):** Lakeflow, Agent Bricks, Unity Gateway and Lakebase are to be added to SAP Databricks inside SAP BDC, with no dates. See §9.
- **No Databricks acquisition in Oct–Nov 2026.** Row Zero (2026-09-24) is the latest and is already in the CSV.
- **Valuation:** secondary sites cite a WSJ report of early talks for a new round at about $225B. This is unconfirmed [VERIFY; route to funding researcher]. Not staged.

## 6. Google Cloud (Agentic Data Cloud update, 2026-11-04)

- **Knowledge Catalog:**
  - **Semantic-model support GA** for BigQuery, Looker LookML, Databricks, Snowflake, dbt and SAP.
  - On by default in Gemini (preview).
  - Knowledge Studio (preview), with conversational exploration, a context graph and approval/rollback.
  - Metadata federation with Oracle AI Database@Google Cloud, Snowflake, Databricks UC, Atlan and Collibra.
  - Internal benchmark claims: ~4x more accurate agents and up to 75% fewer tokens (company claim).
  - Source: Google Cloud blog, "What's new across Google's Agentic Data Cloud", https://cloud.google.com/blog/products/databases/whats-new-across-googles-agentic-data-cloud, published 2026-11-04.
- **BigQuery and lakehouse:**
  - **BigQuery Graph GA**. TimesFM 3.0 and **TabFM** (tabular foundation model) in preview.
  - **Data Agent Kit GA** for VS Code, Claude Code and Antigravity, with native MCP tooling.
  - Borderless Lakehouse cross-cloud interconnect and caching for AWS/Azure GA.
  - Iceberg catalog federation with UC, Horizon and Glue. Zero-copy with SAP, Workday and Salesforce.
  - "Iceberg data under management more than tripled" YoY (company-stated).
  - Source: same blog, 2026-11-04.
- **Databases:**
  - AlloyDB direct Iceberg access, joinable with live Postgres data (claimed up to 7x faster aggregations than the Aurora equivalent; vendor claim).
  - **AlloyDB Express** (preview).
  - **"PostgreSQL for agents" in AlloyDB** (preview; >3M QPS claim).
  - **Spanner Omni GA** for hybrid, edge and multicloud deployment.
  - Source: same blog, 2026-11-04.
- Gemini Enterprise Agent Platform: no new item surfaced in the window.

## 7. Oracle — AI World 2026 (Las Vegas, opened 2026-10-26)

- **Deep Trust AI Architecture.** Trust is enforced inside the database: **Deep Data Security** applies end-user access rules on every SQL request, and **SQL Assertions** enforce declarative business rules such as spend limits, so agents cannot bypass them. Source: Oracle press release, "Oracle Announces Deep Trust AI Architecture…", https://www.oracle.com/news/announcement/ai-world-oracle-announces-deep-trust-ai-architecture-to-help-enterprises-innovate-with-confidence-2026-10-26/, published 2026-10-26.
- **Autonomous AI Lakehouse:**
  - Full SQL create/update/delete on Iceberg tables.
  - Business Simulation Engine (Essbase in the lakehouse).
  - A **Business Semantic Layer and AI Data Catalog "within 12 months"** (not GA).
  - Source: Oracle press release, "Oracle Advances Autonomous AI Lakehouse with Business Semantic Layer and Expanded Support for Iceberg Data", https://www.oracle.com/news/announcement/ai-world-oracle-advances-autonomous-ai-lakehouse-with-business-semantic-layer-and-expanded-support-for-iceberg-data-2026-10-26/, published 2026-10-26.
- **Multicloud:** Oracle plans to seek **FedRAMP** authorization for its AI Database services on AWS, Azure and Google Cloud. This is a plan, not a certification. Source: Oracle press release, https://www.oracle.com/news/announcement/ai-world-oracle-plans-to-expand-multicloud-ai-database-services-to-us-government-and-public-sector-workloads-2026-10-27/, published 2026-10-27. Snowflake on OCI is covered in §4.

## 8. MongoDB, Salesforce, ServiceNow, Workday

- **MongoDB:** no permanent CEO yet. Dev Ittycheria has been interim CEO since **2026-09-28** (exact date of the Desai departure). No material product launch was found in the window. **MongoDB joined the Agentic AI Foundation as a Gold member** (2026-10-22). Sources: MongoDB press release, "MongoDB Announces CEO Transition", https://www.mongodb.com/company/newsroom/press-releases/mongodb-announces-ceo-transition, published 2026-09-28; Linux Foundation, "Agentic AI Foundation Surpasses 300 Members in Less Than One Year", https://www.linuxfoundation.org/press/agentic-ai-foundation-surpasses-300-members-in-less-than-one-year, published 2026-10-22.
- **Salesforce Dreamforce 2026 was 2026-09-15 → 17.** It was in September, not October as the scope assumed.
  - **AIforce** is a new interface layer that extends Salesforce to any AI surface. Data 360 is positioned as the layer for harmonized and federated data, metadata and memory.
  - **Agent Context Engine** is a shared context layer across agents. Its GA target of December 2026 comes from a secondary recap [VERIFY].
  - Sources: Salesforce news, "Salesforce Unveils AIforce…", https://www.salesforce.com/news/stories/aiforce-announcement/, published 2026-09 [VERIFY: day]; Salesforce blog, "Turning data into trusted, shared context with the Agent Context Engine", https://www.salesforce.com/blog/agent-context-engine-trusted-shared-context/, 2026.
- The **Data 360 MCP Server is GA**. It exposes ~200 Data 360 APIs (company-stated). Source: Salesforce press release, "Salesforce Turns Enterprise Applications into Enterprise Capabilities", https://www.salesforce.com/ap/news/press-releases/2026/08/25/salesforce-turns-enterprise-applications-into-enterprise-capabilities/, published 2026-08-25.
- Zero Copy Data Sharing v2 with Snowflake exposes Data 360 objects as Iceberg tables (GA). Expanded Zero Copy with Horizon Catalog is in public preview. Source: Salesforce blog, "Data 360 × Snowflake…", https://www.salesforce.com/blog/data360-snowflake/, 2026.
- Data 360 ↔ Fabric federation is GA (§3).
- **ServiceNow and Workday:** no new data-layer announcements were found for Oct–Nov 2026 (gap; see below). One related item: Cloudera launched a Workflow Data Fabric Zero Copy connector for ServiceNow on 2026-05-05 (Cloudera press release, https://www.cloudera.com/about/news-and-blogs/press-releases/2026-05-05-cloudera-launches-workflow-data-fabric-zero-copy-connector-for-servicenow.html).

## 9. SAP — TechEd Berlin (2026-10-27 → 29) and deal values from SAP's filings

- **TechEd data news** (SAP News, "Advancing SAP Lakehouse and New Data Fabric Innovations in SAP Business Data Cloud…", https://news.sap.com/2026/10/sap-lakehouse-new-data-fabric-innovations-sap-bdc-autonomous-enterprise/, published 2026-10-29):
  - BDC **now supports native Apache Iceberg and a universal catalog built on Apache Polaris**.
  - Dremio query federation (SQL Server, MongoDB, Oracle, Postgres) and Reflections.
  - **BDC Connect zero-copy partners: Databricks, Snowflake, Google, AWS and Microsoft**. A heise report says Fabric is planned for end of Q1 2027 [VERIFY].
  - The Databricks expansion (§5).
  - Application Data Foundation.
  - **SAP Reltio GA in BDC**.
  - **BDC Ontology Manager** introduced.
- **Deal values now disclosed in SAP's Half-Year Report 2026** (IFRS; source: SAP 6-K Ex. 99.2, https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm, published 2026-07-23):
  - **Reltio**: announced 2026-03-27, closed 2026-05-07. Total consideration **€1,076M** (cash €979M + €96M replacement awards + €1M), plus a remeasured 3% prior stake of €56M. Goodwill €701M (preliminary).
  - **Dremio**: closed 2026-07-06. **Cash consideration ≈ €0.5B**, which replaces the atlas's "undisclosed".
  - **Prior Labs** (tabular foundation models): closed 2026-07-16. **Cash ≈ €0.4B**.
  - SAP guides >€100M combined dilution to 2026 non-IFRS operating profit from Dremio and Prior Labs.
  - USD conversions in the staging CSV (Reltio ≈ $1,266M; Dremio ≈ $590M; Prior Labs ≈ $470M) use the **ECB rate 1.1770 on 2026-05-07** (OJ C/2026/2470, https://eur-lex.europa.eu/eli/C/2026/2470/oj/eng/pdf). Treat them as estimates. Dremio and Prior Labs FX at their closing dates is [VERIFY].

## 10. Open source and standards

- **MCP specification 2026-07-28 (this resolves the atlas VERIFY)** makes the protocol core stateless:
  - Removes protocol-level sessions and the `Mcp-Session-Id` header (SEP-2567).
  - Removes the `initialize` handshake; version and capabilities ride in each request's `_meta` (SEP-2575). Adds `server/discover`.
  - Multi Round-Trip Requests replace held-open streams (SEP-2322).
  - `Mcp-Method`/`Mcp-Name` headers are required (SEP-2243), and list results carry cache hints (SEP-2549).
  - Tasks move to an official extension, and ping and logging/setLevel are removed.
  - Authorization hardening, including RFC 9207 issuer validation.
  - Clients negotiate down to 2025-11-25 against older servers.
  - **No newer revision was published by 2026-12-03.**
  - Sources: MCP, "Key Changes" (2026-07-28 changelog), https://modelcontextprotocol.io/specification/2026-07-28/changelog; MCP blog, "The 2026-07-28 Specification", https://blog.modelcontextprotocol.io/posts/2026-07-28/, both published 2026-07-28.
- **Agentic AI Foundation:** 305 member organizations as of 2026-10-22. New Gold members include Ant Group, MongoDB, Nutanix, RBC, Vercel and Vultr (company-stated). Source: Linux Foundation press release, 2026-10-22 (URL in §8).
- **Open Semantic Interchange → "Apache Ossie (incubating)"**, accepted into the Apache Incubator on **2026-07-10**. The spec, community and mission are unchanged. Kyvos joined on 2026-08-12. The atlas still describes OSI as a Snowflake-led initiative without this ASF move. Source: Apache Ossie, "Updates", https://ossie.apache.org/updates/, entries dated 2026-07-10 and 2026-08-12.
- **Apache Kafka 4.3.0 (2026-05-22).** It has 25 KIPs, including tiered-storage follower bootstrap (KIP-1023), share-group configs (KIP-1240) and cordoned log dirs (KIP-1066). **No diskless topics** (KIP-1150/1163 not shipped). 4.3.1 followed on 2026-06-25 and **4.3.2 on 2026-10-23**. The atlas's latest Kafka reference is 4.2. Sources: Apache Kafka blog, "Apache Kafka 4.3.0 Release Announcement", https://kafka.apache.org/blog/2026/05/22/apache-kafka-4.3.0-release-announcement/, published 2026-05-22; "Apache Kafka 4.3.2 Release Announcement", https://kafka.apache.org/blog/2026/10/23/apache-kafka-4.3.2-release-announcement/, published 2026-10-23.
- **DuckDB / DuckLake:** DuckDB 2.0.0 LTS and DuckLake 1.1 (2026-10-21) are already in the atlas. **DuckDB 2.0.1 LTS is listed for 2026-11-20**, and 1.5.x support is extended to March 2027. Source: DuckDB release calendar, https://duckdb.org/release_calendar, retrieved 2026-12-03.
- **Iceberg / Polaris:** nothing newer than the atlas found. v4 is still unratified as a whole. The atlas already carries Iceberg 1.11.0 (2026-05-19) and Polaris TLP and 1.8.0.

## 11. Regulation

- **EU Digital Omnibus, data/GDPR half (2025/0360(COD)).** The **Council adopted its negotiating mandate on 2026-10-21** (text added 2026-10-22).
  - It keeps the current definition of personal data but adds a pseudonymisation/identifiability provision.
  - It extends the breach-notification deadline.
  - It replaces the proposed single EU incident-reporting entry point with national entry points.
  - It also modernizes cookie rules.
  - **Parliament has no position yet, so trilogues have not started.** GDPR and the Data Act apply unchanged.
  - The AI Omnibus (Reg. (EU) 2026/1744) is a separate instrument that is already law, and the atlas dates stay correct.
  - Source: Council of the EU press release, "Digital rulebook: Council agrees position to simplify data protection, privacy and cyber reporting rules", https://www.consilium.europa.eu/en/press/press-releases/2026/10/21/digital-rulebook-council-agrees-position-to-simplify-data-protection-privacy-and-cyber-reporting-rules/, published 2026-10-21.
- **EU Data Act:** no change. The 2027-01-12 zero-switching-charge date stands (already in the atlas).
- **US state privacy, new comprehensive laws:**
  - **Louisiana** (SB 386 / Act 502) and **Oklahoma** (SB 546), effective **2027-01-01**.
  - **Alabama**, effective **2027-05-01**.
  - **Vermont**, effective **2028-01-01**.
  - Colorado's amended AI Act takes effect 2027-01-01, and Connecticut data-broker registration starts 2027-01-01 (secondary).
  - Total-state counts in trackers range from about 20 to 24 depending on definition, so the atlas [VERIFY: IAPP count] remains open.
  - Source: Venable, "2026 Mid-Year State Privacy Law Update", https://www.venable.com/insights/publications/2026/07/2026-mid-year-state-privacy-law-update, published 2026-07.

---

## Chapters affected

| Fact | Chapter files |
|---|---|
| Everpure Q3 FY2027 results, raised FY2027 guide, FY2028 outlook, four growth vectors, S&P 500 | `docs/06-history-and-future/ch45-storage-moving-up-the-stack.md`, `docs/05-business-and-economics/ch37-public-comps-valuation.md`, `ch36-unit-economics-kpis.md`, `ch35-business-models.md`, `docs/00-start-here/ch00-2-market-map.md`, `docs/04-company-deep-dives/ch32-ai-native-data-companies.md` (VAST vs Everpure comparison), `docs/07-conversation-toolkit/ch50-self-test-cheat-sheets.md`, `ch48-question-bank.md` |
| Everpure Data Intelligence MCP, file intelligence, PureKVA (Oct 2026 availability), MLPerf, second hyperscaler win | `ch45`, `docs/06-history-and-future/ch44-future-trends.md`, `docs/03-ai-data-stack/ch19-retrieval-architectures.md` (KVA), `docs/03-ai-data-stack/ch24-data-meets-compute-and-storage.md`, `docs/02-pipelines-and-governance/ch15-governance-security-privacy.md` (classification for agents), `docs/03-ai-data-stack/ch22-agents-and-data.md` (MCP adopters) |
| Athena on DuckDB, DuckDB Scales, DuckDB in EMR/Redshift; DuckLabs close still unverified | `docs/04-company-deep-dives/ch31-analytical-engine-challengers-legacy.md`, `ch28-hyperscaler-data-platforms.md`, `docs/03-ai-data-stack/ch23-real-time-analytics-htap.md`, `docs/01-data-systems-foundations/ch05-analytical-engines.md`, `ch00-2`, `ch50` |
| S3 Tables PutRows, Hive→Iceberg migration, V3 types; Aurora→S3 Tables; S3 Files/System Tables | `docs/01-data-systems-foundations/ch07-open-table-formats.md`, `ch28`, `docs/02-pipelines-and-governance/ch09-pipeline-patterns.md` (zero-ETL/streaming ingestion), `ch24`, `ch45` (S3 features FlashBlade must track), `ch44` (object-storage signposts) |
| AWS Context; Glue discovery of Horizon/UC; Bedrock/AgentCore scale; Claude on-prem via AI Factories | `ch22`, `docs/01-data-systems-foundations/ch08-catalogs-and-metastores.md`, `ch28`, `ch44` (sovereignty/on-prem trend), `ch45` |
| ClickHouse–AWS $1.5B+ framework | `ch31`, `docs/05-business-and-economics/ch40-gtm-partnerships.md` |
| Azure HorizonDB GA; Fabric HorizonDB; Database Hub; Fabric IQ GA pieces; Rayfin | `ch28`, `docs/04-company-deep-dives/ch29-operational-database-vendors.md`, `ch22`, `ch44`, `docs/02-pipelines-and-governance/ch14-semantic-layers-and-bi.md` |
| Azure Databricks native storage in OneLake GA; Data 360 ↔ OneLake federation GA | `docs/04-company-deep-dives/ch25-databricks.md`, `ch27-databricks-vs-snowflake.md`, `ch28`, `docs/04-company-deep-dives/ch34-application-giants-data-platforms.md` |
| Purview previews (Copilot DLP, agent data security) | `ch15`, `docs/04-company-deep-dives/ch33-governance-catalog-security-companies.md` |
| Snowflake Expedition: Business Ontology/Horizon Context, Cortex AI Gateway, CoWork/CoCo account counts, Polaris open sharing | `docs/04-company-deep-dives/ch26-snowflake.md`, `ch27`, `ch14`, `ch22`, `ch08`, `ch50` |
| Snowflake on OCI; Openflow Oracle connector | `ch26`, `ch28` (Oracle section), `ch40`, `docs/02-pipelines-and-governance/ch10-ingestion-and-integration.md` |
| Databricks always-on Genie; Genie Ontology GA; Unity Gateway; EMEA $3B; Lakebase GA on GCP; UC–Google federation | `ch25`, `ch27`, `ch22`, `ch29` (Lakebase), `ch08`, `ch44` (VERIFY fix line 161) |
| Google Knowledge Catalog semantic-model GA; BigQuery Graph; Data Agent Kit; AlloyDB Express / PG for agents; Spanner Omni | `ch28`, `ch14`, `ch08`, `ch29`, `ch22` |
| Oracle Deep Trust; Autonomous AI Lakehouse semantic layer; FedRAMP plan | `ch28`, `ch29`, `ch15`, `ch14` |
| MongoDB interim CEO date (2026-09-28); AAIF Gold | `ch29`, `ch44` |
| Dreamforce 2026 (Sept): AIforce, Agent Context Engine, Data 360 MCP Server GA | `ch34`, `ch22`, `docs/04-company-deep-dives/ch30-data-movement-streaming-companies.md` (Informatica/Data 360 context) |
| SAP TechEd: BDC Iceberg + Polaris catalog, Reltio GA, Ontology Manager, Databricks expansion; Reltio/Dremio/Prior Labs values | `ch34`, `docs/05-business-and-economics/ch39-ma-history.md`, `ch31`, `ch45`, `ch44`, `ch50`, `docs/07-conversation-toolkit/ch47-diligence-checklist.md` |
| MCP 2026-07-28 spec contents | `ch22` (line 123 VERIFY), `ch44`, `ch49-explain-in-30-seconds.md` if MCP is defined there, `docs/glossary.md` (MCP entry) |
| OSI → Apache Ossie | `ch14`, `ch44`, `docs/05-business-and-economics/ch38-open-source-strategy.md`, `ch43-modern-data-stack.md`, `docs/glossary.md`, `ch50` |
| Kafka 4.3.x | `docs/02-pipelines-and-governance/ch11-streaming-and-event-platforms.md` (timeline line 264) |
| Digital Omnibus Council mandate; US state laws 2027–28 | `ch15` (lines 270, 272), `ch47`, `ch49`, `ch50` |

## Superseded figures

| Atlas statement (stale) | New value | Where (grep) |
|---|---|---|
| Everpure FY2027 revenue guide **$5.03–5.07B** | **$5.20–5.21B (+42%)** (company guidance, 2026-11-18) | `ch45:209`, `ch37:336` (NTM basis for EV/NTM, so the multiple needs a recompute), `ch50:1946`, `ch32:166`, `ch00-2:124` |
| Everpure FY2027 non-GAAP op-income guide $940–960M (only in verified-facts and any chapter that copied it) | **$1.08–1.09B** | `meta/verified-facts.md` item 20; grep found no chapter hits for "940" |
| Everpure Subscription ARR **$2.1B (+20%)**, Q2 FY2027 | **$2.2B (+20%)**, Q3 FY2027 (company-stated) | `ch45:10, 190, 211`, `ch36:234, 275` |
| Everpure RPO **$4.1B**, Q2 FY2027 | **$4.2B (+44%)**, Q3 FY2027 (GAAP) | `ch45:192`, `ch36:174, 234, 275`, `ch35:231` |
| Everpure latest quarter = Q2 FY2027 (38% growth; product $687M +54%; FCF −$238M) | Q3 FY2027: **+51%**; product **$948M (+77%)**; subscription services $512M (+19%); FCF **+$265M** (non-GAAP) | `ch37:240` and the Everpure lines in `ch37` (7, 16, 57, 263, 277), `ch36:16, 182`, `ch41:248`, `ch50:1569, 2584, 2586`, `ch45:329` |
| "Second top-five hyperscaler design win is expected…" | **Secured** in Q3 FY2027; shipments ~mid-2027; minimal FY2027 revenue | `ch37:240` |
| Everpure KVA "[VERIFY: GA date]" | PureKVA on FlashBlade announced 2026-09-30, available October 2026 (company-stated); "up to 20x faster TTFT" (vendor claim) | `ch19:390`, `ch44:442`, `ch45:42, 306` |
| No FY2028 outlook in atlas | **FY2028 preliminary: $7.0–7.3B revenue; $1.7–1.9B non-GAAP op income** (2026-09-23) | add to `ch45` KPI table, `ch37` |
| Azure HorizonDB "(preview)" | **GA** (Ignite, 2026-11-17); AI features and Fabric mirroring still preview | `ch28:40, 59, 117, 148`, `ch29:98, 429`, `ch22:224, 269, 300`, `ch44:82, 379` |
| Genie Ontology "[VERIFY: Preview vs GA]" | **GA** (Databricks, 2026-11-11) | `ch44:161` |
| MCP "[VERIFY: contents and status of the 2026-07-28 revision]" | Published 2026-07-28; stateless core (see §10); no later revision as of 2026-12-03 | `ch22:123` |
| SAP–Dremio "undisclosed" | **≈ €0.5B cash consideration** (SAP H1 2026 report; ≈ $590M estimate) | `ch39:66, 206, 225` (the "Dremio never disclosed a price" line), `ch45:167, 294`, `ch50:472, 1356, 2217`, `ch47:294`, `ch44:391`; `data/ma_deals.csv` (correction staged) |
| OSI described as a Snowflake-led initiative/spec | **Apache Ossie (incubating)** since 2026-07-10 | `ch44:161, 415–416`, `ch14`, `ch38`, `ch43:130`, `docs/glossary.md` (OSI entry) |
| Latest Kafka = 4.2 (Feb 2026) | **4.3.0** (2026-05-22); 4.3.2 (2026-10-23); still no diskless topics | `ch11:264` (timeline; add 4.3), text at `ch11:91` stays correct |
| GDPR Omnibus "still in negotiation in late 2026" | More precisely: Council mandate 2026-10-21; Parliament position pending; no trilogue | `ch15:272` |
| US state privacy "~20 states" [VERIFY] | Still unresolved; add the Louisiana/Oklahoma (2027-01-01), Alabama (2027-05-01) and Vermont (2028-01-01) effective dates | `ch15:270` |
| MongoDB "September 2026" CEO change | Exact date **2026-09-28**; still interim as of 2026-12-03 | `meta/verified-facts.md` item 9; `ch29` |

## Gaps and open items

- **re:Invent is still running** (it ends 2026-12-04). The Swami/Garman data keynotes may add S3 Vectors and Redshift items after this retrieval. Several AWS statuses are inferred from URL slugs [VERIFY]. That includes the **S3 Intelligent-Tiering-as-default** claim, which matters for storage economics.
- Snowflake and Fabric primary pages could not be fetched (403). The GA/preview labels for Cortex AI Gateway, Polaris open data sharing, Iceberg time travel/tags and Interactive Analytics need a check against the docs.
- No Oct–Nov 2026 data-layer news was found for **ServiceNow or Workday**. No Everpure partnership news was found with Databricks, Snowflake or NVIDIA. Databricks OpenSharing/Storage Ecosystem GA is still unknown.
- **Other researchers should cover:** the reported WSJ figure of ~$225B for a Databricks round (unconfirmed); Snowflake Q3 FY2027 and Salesforce/MongoDB Q3 FY2027 results, which appear to have been released around 2026-12-02/03; Everpure's market cap and EV/NTM recompute on the new guide.
