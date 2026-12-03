# December 2026 refresh: change log for editor e6 (Parts 1–3, ch01–ch24)

As-of moved from 2026-11-01 to 2026-12-03. "Last verified" was set to 2026-12-03 in 22 chapters. ch03 and ch06 had no stale facts in scope and were left unchanged. All 24 chapters pass `qa_report.py` (Problems = OK), `lint_mermaid.sh` (106 blocks, 0 failures) and `check_links.py` (0 broken). Every footnote reference is defined and none is unused or duplicated.

## Part 1: Data systems foundations

### ch01 — Data stack map
- Orchestration row: Dagster is now part of Prefect.
- Convergence section: added MongoDB–Firebolt and ClickHouse–Xata (Nov 2026) as two-way convergence deals.
- Timeline 2026: added "MongoDB buys Firebolt".

### ch02 — Data models
- Resolved VERIFY: Timescale renamed itself Tiger Data in June 2025; the TimescaleDB extension keeps its name.
- Document databases: MongoDB bought the Firebolt analytics engine (Nov 2026; added to the timeline too).
- Everpure lens: Data Intelligence gained native MCP access (Sep 2026 release, available Oct 2026).

### ch04 — Distributed databases
- Spanner Omni (hybrid, edge, multicloud) went GA in Nov 2026. The table row, the Figure 4.8 caption ("hyperscaler-only" corrected) and the positioning text were updated.
- Azure HorizonDB moved from preview to GA (Ignite, Nov 2026).
- Timeline: new 2026 row.

### ch05 — Analytical engines
- AWS–DuckLabs is now described as completed (the AWS blog welcomed the team on 2026-08-31).
- Athena powered by DuckDB entered public preview on 2026-12-01. DuckDB is coming to EMR and Redshift through 2027.
- Firebolt is marked as acquired by MongoDB.
- Resolved VERIFY (Vertica owner): OpenText sold Vertica to Rocket Software for $150M (closed 2026-05-11, about 1.9x revenue, estimate).
- Numbers table: added rows for the Athena-on-DuckDB claims and Rocket–Vertica.
- Timeline: updated.

### ch07 — Open table formats
- AWS row now covers the S3 Tables V3 data types (Sep), managed Hive→Iceberg migration (Nov) and the PutRows streaming API (Nov).
- DuckDB row: the acquisition is complete, and Athena on DuckDB is in preview.
- Dremio row: closed 2026-07-06 for about €0.5B in cash (SAP H1 report).
- Google row: Iceberg federation with Unity Catalog, Horizon and Glue. Google says its Iceberg data under management more than tripled (company-stated).
- Phase 3: SAP BDC adopted native Iceberg and a Polaris-based catalog (TechEd, Oct 2026).
- Numbers table: added a PutRows row.
- Timeline: updated. The positioning column now reads "Dec 2026".

### ch08 — Catalogs and metastores
- New paragraph "Late-2026 update". It covers two-way Unity Catalog ↔ Google federation, Knowledge Catalog semantic models (GA), Glue discovery of Horizon and Unity Catalog, Snowflake Business Ontology (private preview), Databricks Genie Ontology (GA), AWS Context (GA), SAP's universal catalog on Polaris and Collibra–trail ML.
- Timeline: updated.
- New VERIFY: status of the Glue discovery feature.

## Part 2: Pipelines and governance

### ch09 — Pipeline patterns
- Zero-ETL: added S3 Tables PutRows and the Aurora PostgreSQL → S3 Tables integration (preview).
- Fabric: added Fabric HorizonDB (preview, "born mirrored").
- Salesforce: Data 360 ingested 177T records in Q3 FY2027, 146T of them via Zero Copy, and its OneLake federation is GA.
- Who's who table: Census still has no closing announcement.
- Numbers table and timeline: updated.

### ch10 — Ingestion and integration
- Apple's licence-and-hire of Ascend.io, which is winding down. It is used as a diligence lesson.
- Snowflake on OCI and the Openflow Oracle connector (private preview).
- Census status re-checked: still no closing announcement.
- Owner/status column now "Dec 2026". Timeline: updated.

### ch11 — Streaming and event platforms
- Kafka 4.3.0 (May 2026) and 4.3.2 (Oct 2026). Diskless topics still have not shipped.
- Resolved VERIFY: Redpanda Cloud Topics went GA in 26.1 (2026-03-31), with about 1–2 s latency.
- S3 Tables PutRows takes the broker out of the path for simple append feeds.
- Timeline: updated.

### ch12 — Transformation and orchestration
- Prefect–Dagster is now completed. This resolves the closing-date VERIFY; no date was published.
- Ascend.io wind-down after the Apple deal.
- Census status re-checked.
- Timeline and history text: updated.

### ch13 — Data quality, observability, lineage
- Consolidation now includes Cribl–Tero, Dynatrace–Arize ($915M, closed), CrowdStrike–Fiddler ($400M, pending) and Elastic–HoneyHive.
- Timeline: updated.

### ch14 — Semantic layers and BI
- OSI is now Apache Ossie (incubating, 2026-07-10), and Kyvos joined. History, trajectory, key term and timeline were updated.
- New ontology wave: Genie Ontology (GA), Snowflake Business Ontology (private preview), Fabric IQ and Power BI models in Copilot (GA), Knowledge Catalog semantic models (GA), Oracle Business Semantic Layer (within 12 months).
- BI consolidation: ServiceNow–Pyramid Analytics (closed 2026-03-10), and Progress–Domo ($400M, closed 2026-09-22). The remaining Domo company is now Huckleberry.ai (HUCK).
- Genie row: updated.

### ch15 — Governance, security, privacy
- TL;DR, positioning and numbers table now cover CrowdStrike–Zscaler (about $43.9B, pending) and CrowdStrike–Dreadnode/Fiddler.
- Cyera's $12B is relabelled company-stated. Added its $400M extension at "over $12B" (Sep 2026) and the Oasis Security deal (~$1B).
- Varonis process: definitive proxy filed 2026-11-16, shareholder vote 2026-12-22, HSR filed 2026-10-19, foreign clearances listed, termination fees $211.7M / $423.3M. SaaS ARR is $774.6M, so the deal is about 8.1x SaaS ARR (estimate).
- Purview Copilot DLP and agent data-security previews. Oracle Deep Trust (Deep Data Security, SQL Assertions).
- GDPR Omnibus: the Council adopted its mandate on 2026-10-21 (keeps the personal-data definition). Parliament has no position yet and trilogues have not started.
- New US state privacy laws: Louisiana and Oklahoma (2027-01-01), Alabama (2027-05-01), Vermont (2028-01-01). The IAPP-count VERIFY is kept.
- Natoma: closed 2026-06-03 for $128.3M.
- Collibra–trail ML.
- Resolved VERIFY: Veeam–Securiti was announced 2025-10-21.
- New VERIFY: Cyera–Oasis closing date.

## Part 3: AI data stack

### ch16 — AI data lifecycle
- New paragraph on how stages 4 and 8 were priced: Mercor $20B, LangChain $3B, Dynatrace–Arize $915M, PANW–Applied Compute $4.5B (about 45x stated run-rate, estimate).
- Tools table: Arize is now owned by Dynatrace, and Applied Compute is listed.
- Timeline: updated.

### ch17 — Unstructured data processing
- Everpure "privacy-first" file intelligence and Data Intelligence MCP.
- Databricks Genie Search (preview).
- Timeline: updated.

### ch18 — Embeddings and vector search
- Replit is absorbing Chroma. Chroma Cloud writes stopped 2026-11-22 and reads stop 2026-12-22; the OSS stays Apache 2.0.
- Updated the TL;DR, the Everpure lens, the index table, the vendor table, the Figure 18.8 caption, the bear case and "our view" (application platforms are a new buyer type), and the timeline.
- Figure 18.9 alt text and caption updated: the regenerated chart now includes Chroma's $18M seed.

### ch19 — Retrieval architectures
- Resolved VERIFY: PureKVA on FlashBlade is available from October 2026 (company-stated; claims up to 20x faster TTFT).
- Foundry IQ knowledge graphs and Microsoft-Retriever-1 (preview), Genie Search (preview), Replit–Chroma.
- Timeline: updated.

### ch20 — Training-data supply chain
- Mercor closed a $750M Series D at $20B (2026-11-10). Updated the TL;DR, vendor table, numbers table, history and the Figure 20.7 alt text and caption.
- Chart: `scripts/charts/ch20_data_vendor_valuations.py` now drops talks that a later priced round has superseded. The chart was regenerated with title "as of Dec 2026".
- Resolved VERIFY: Francis deSouza became Scale AI CEO effective 2026-08-10 (Axios, Scale blog).
- Scale ~$20B talks: VERIFY kept, with the source weakness noted.
- PANW–Applied Compute added to the consolidation trajectory.

### ch21 — ML platforms, feature stores, LLMOps
- Arize: independent → Dynatrace ($915M, closed 2026-10-01). Removed from the "independent survivors" list.
- LangChain $300M Series C at $3B; more than 7,000 organizations use LangSmith (company-stated).
- Nscale–Anyscale: $1.65B in Nscale equity, now disclosed in the S-1. It is still pending and will close with Nscale's IPO.
- New deals: CrowdStrike–Fiddler ($400M) and Dreadnode ($77.2M), Elastic–HoneyHive, Datadog–Adaptive ML, PANW–Applied Compute ($4.5B; ~1.4x its round two weeks earlier).
- Modal: $750M Series D at $15.75B, >$1B run-rate.
- Tool table, player table, timeline, history, finance bridge and numbers table: all updated. Status columns now read "Dec 2026".

### ch22 — Agents and data
- Resolved VERIFY: the MCP 2026-07-28 revision makes the core stateless. It drops sessions and the initialize handshake, adds `server/discover`, multi-round-trip requests, required headers and cache hints. No later revision exists as of 2026-12-03.
- Resolved VERIFY: the Natoma footnote now cites the Snowflake IR release (2026-05-27) and the 10-Q ($128.3M, closed 2026-06-03).
- MCP second wave: Data 360 MCP Server (GA), Work IQ via MCP (GA), Google Data Agent Kit (GA), ClickHouse–AWS MCP, Everpure Data Intelligence MCP. The Agentic AI Foundation has 305 members.
- Postgres-for-agents table:
  - Azure HorizonDB is now GA.
  - Xata was acquired by ClickHouse; ClickHouse Managed Postgres is GA.
  - Lakebase is GA on GCP.
  - AlloyDB "PostgreSQL for agents" and Express are in preview.
  - Supabase's October raise has an undisclosed valuation.
- Agent context: Genie Ontology, Snowflake Business Ontology, AWS Context, AgentCore scale.
- Timeline and numbers table: updated.

### ch23 — Real-time analytics and HTAP
- DuckLabs acquisition is complete. Athena on DuckDB is in preview (claims labelled), and DuckDB is coming to EMR and Redshift. The [VERIFY] on the closing status was removed.
- Firebolt was acquired by MongoDB (below its $1.4B 2022 valuation, press-reported). It is cited as the first operational-buys-analytics deal.
- ClickHouse: bought Xata, made Managed Postgres GA, and signed a five-year AWS framework (>$1.5B).
- Fabric HorizonDB (translytical, preview).
- Engine table, who's-who section, timeline, history, misconceptions and numbers table: updated.

### ch24 — Data meets compute and storage
- Everpure FY2028 growth vectors: "Modern Data Software" etc., targeted at ~20% of revenue by FY2030 (company-stated).
- S3 Tables 2026 additions (V3 types, Hive migration, PutRows).
- PureKVA on FlashBlade.
- NetApp completed PEAK:AIO, a metadata/pNFS play.
- Azure Databricks native storage in OneLake is GA.
- NetApp Q2 FY2027: all-flash revenue $1.48B (+45%), non-GAAP gross margin 66.5%.
- OpenSharing connector is still in private preview.
- Who's who, timeline and numbers table: updated.

## Staged for the integrator
- `data/staging/e6-ma_deals.csv`: NEW row for Rocket Software–Vertica ($150M cash, disclosed; announced 2026-02-02, closed 2026-05-11). It was missing from the deal file.
- `data/staging/e6-ch20_valuation_talks.csv`: CORRECTION to remove the Mercor "talks" row, because the talks closed as a Series D.
- `meta/staging/e6-glossary.md`: 5 terms (Apache Ossie, PutRows, Business ontology, Stateless MCP, Translytical).
- `meta/staging/e6-open-questions.md` and `meta/staging/e6-decisions.md`.

## For other chapter owners
- **ch31:** still says Vertica is owned by OpenText (lines ~102, 164, 213). It should say Rocket Software (closed 2026-05-11, $150M).
- **ch39:** could add Rocket–Vertica.
