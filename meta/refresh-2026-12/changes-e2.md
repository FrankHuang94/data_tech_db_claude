# December 2026 refresh — change log, editor e2

Chapters: ch28, ch29, ch30, ch31 (all `docs/04-company-deep-dives/`). All four headers now read **Last verified: 2026-12-03**. QA: Problems = OK for all four; Mermaid lint 13 blocks, 0 failures; link check 161 internal links, 0 broken; every footnote defined and used.

VERIFY markers: 112 → 86. About 34 were resolved, and 8 new, narrower markers were added (DuckLabs exact closing date, Glue discovery of Horizon/UC status, detail of the Snowflake–Azure commitment, re:Invent status labels, Prefect–Dagster closing date, Informatica net debt at signing, integration milestones after Dec 2025).

Web searches used: 19.

## ch28 — Hyperscaler data platforms

- Header: market caps moved to the 2026-12-02 close (AMZN ~$2.84T, GOOGL ~$3.59T, MSFT ~$3.54T, ORCL ~$334B, EV ~$466B). The Oracle HQ VERIFY is resolved: Austin remains HQ, and the Nashville global-HQ groundbreaking was 2026-11-10.
- New TL;DR bullet on the autumn 2026 events: Athena on DuckDB (preview, 2026-12-01), S3 Tables PutRows (2026-11-29), Azure HorizonDB GA (Ignite, 2026-11-17), Knowledge Catalog semantic models GA (2026-11-04), Oracle Iceberg CRUD (2026-10-26).
- New table, Figure 28.4a: autumn 2026 data-layer launches by cloud, with status labels.
- AWS: DuckLabs deal treated as completed (~end-Aug 2026, per the AWS News Blog 2026-08-31; exact date still VERIFY).
- AWS: added Athena-on-DuckDB detail (claims of 2x speed and up to 50% lower cost; DuckDB Scales to be open-sourced in 2027; DuckDB coming to EMR and Redshift in 2027).
- AWS: added PutRows, Hive→Iceberg migration, Iceberg v3 types, Aurora→S3 Tables replication (preview), AWS Context (free graph) and Bedrock at 300k organisations.
- AWS: Q3 2026 segment operating income resolved as $17.8B vs $11.4B (~39% margin).
- Google: Nov-2026 Agentic Data Cloud update (Knowledge Catalog semantic models GA, metadata federation, BigQuery Graph and Data Agent Kit GA, AlloyDB Express preview, Spanner Omni GA). Also two-way Unity Catalog ↔ Google catalog federation.
- Microsoft: HorizonDB GA; Fabric HorizonDB preview; Database Hub GA; Fabric IQ Copilot integrations GA; Azure Databricks native OneLake storage GA; Data 360 ↔ OneLake federation GA.
- Microsoft: SQL Server 2025 VERIFY resolved (RTM 2025-11-18; VECTOR type GA; DiskANN preview).
- Microsoft: Fabric VERIFY resolved. Fabric passed a >$2B run-rate with >31k customers and +60% (Jan 2026), and >40k paid customers (Jul 2026), all company-stated.
- Oracle: AI World 2026 items added (Deep Trust: Deep Data Security and SQL assertions; Autonomous AI Lakehouse Iceberg CRUD; semantic layer promised "within 12 months"; FedRAMP plan).
- Oracle: Snowflake is to become a first-party OCI service (planned, no date). EV/NTM 5.7x → 5.2x. Q2 FY2027 is due mid-December.
- Oracle: the Iceberg write-support VERIFY is resolved.
- Coopetition: added the Snowflake multi-year Azure commitment (company-stated; detail VERIFY) and the ClickHouse–AWS >$1.5B five-year framework.
- Fabless bridge: Snowflake non-GAAP product gross margin now 72.6% (FY27 guide cut to 73.5%), reflecting the AI-workload "foundry bill".
- Competitive matrix: Snowflake scale marker updated to Q3 FY2027 ($1.74B, +43%; product +45%); Fabric >$2B run-rate added.
- M&A table: DuckLabs status changed to completed.
- Bull, bear and Everpure sections: PutRows added; sovereign VERIFY resolved (AWS European Sovereign Cloud launched Jan 2026); open questions refreshed.
- Playbook: two new "Don't say" items (DuckDB/Athena; HorizonDB preview vs GA).

## ch29 — Operational database vendors

- Header and snapshot: MongoDB at $21.8B market cap, EV $19.47B, 6.4x EV/NTM (from 9.0x); Oracle at $334B, 5.2x.
- Snapshot: Oracle co-CEO VERIFY resolved (Magouyrk and Sicilia since 2025-09-22).
- Snapshot: new Xata → ClickHouse row.
- MongoDB Q3 FY2027: revenue $781.7M (+24%); Atlas +29% (three straight quarters) and ~77% of revenue ($605.4M per 10-Q); EA +10%.
- MongoDB Q3 FY2027 margins and cash: non-GAAP GM 74.6%; GAAP operating income $34.1M; non-GAAP $161.0M (20.6%); net income $61.0M; FCF $169.2M.
- MongoDB Q3 FY2027 customers and guidance: >71.9k customers, >70.6k on Atlas, 3,080 at ≥$100K; FY guide raised to $3,055–3,060M. Q1 FY2027 ($687.6M, +25%) added.
- Key-figures table rebuilt as a Q3 vs Q2 comparison. The Atlas-vs-total customer VERIFY is resolved.
- MongoDB–Firebolt (new): closed 2026-11-16 for ~$164M cash net of ~$85M cash acquired, per the 10-Q (~$249M gross, about a fifth of the 2022 mark; our arithmetic). Covered in the new product paragraph, the M&A table and an integration-outcomes paragraph.
- CEO: interim since exactly 2026-09-28; still interim at the 2026-12-01 results. MongoDB also joined AAIF as a Gold member.
- Valuation paragraph rewritten: 6.4x vs Snowflake 16.6x; growth gap 24% vs 45%; per-point multiples 0.27x vs 0.39x; MongoDB market cap −26% between snapshots.
- ClickHouse–Xata and Azure HorizonDB GA added to the TL;DR, the Postgres ecosystem diagram, the timeline, the deals table and the vendor matrix (now 19 vendors).
- Supabase: the $10.65B figure is dropped; the Oct 2026 extension (GIC lead) has no disclosed valuation. Company-stated usage added: >13M developers and ~70% of new databases created by agents. The Lovable/Bolt VERIFY is resolved by rewording.
- VERIFYs resolved: Oracle FY2025 ($44.0B support/cloud line of $57.4B), Redis Series G (company-stated >$2B, Tiger Global, 2021-04-07), Couchbase FY2025 revenue ($209.5M, +16%), PlanetScale last round ($50M Series C, Nov 2021, valuation undisclosed), Portworx (verified-facts #22).
- Bull and bear: MongoDB bull case rewritten; new bear point on EA lumpiness and the Firebolt bet; Oracle EV updated; open questions refreshed; three new "Don't say" items.
- Figure 29.6 caption: notes that Q1 and Q3 FY2027 are staged for the next chart refresh (see staging below).

## ch30 — Data movement and streaming companies

- New TL;DR bullet: Salesforce Q3 FY2027 attributed **$470M of revenue to Informatica**. Growth was ~9% ex-Informatica; the new Data 360, Platform & Other segment was $3.70B (+26% cc); Agentforce + Data 360 ARR was not disclosed (last figure ~$3.9B in Q2).
- Post-close paragraph rewritten with the Q3 disclosures, usage KPIs, FY guide (Informatica >3 pts), Data 360 MCP GA, OneLake federation GA and Salesforce's 2026-12-02 market data.
- Informatica VERIFYs resolved: FY2024 revenue $1.64B (+2.8%), which puts the deal multiple at ~4.9x; Walia was CEO of "Informatica, a Salesforce company" as of Dec 2025.
- Valuation bridge re-based to 2026-12-02 comps (Snowflake 16.6x on 43%, ~0.39x per point; Datadog ~0.40x; MongoDB ~0.27x; Confluent ~0.45x trailing). The "IBM overpaid" rebuttal updated to match.
- Consolidation: added Snowflake's Openflow Oracle connector, S3 Tables PutRows and Aurora→S3 Tables, Fabric HorizonDB reverse ETL, Prefect–Dagster completed, and Apple–Ascend.io licence-and-hire with the Ascend wind-down. Timeline updated.
- Streaming: KIP-1150 still unshipped as of Kafka 4.3.2 (Oct 2026); PutRows noted as broker-less ingestion. Storage bridge and open questions updated.
- Matillion: Maia launch VERIFY resolved (2025-06-03; Migration Agent Mar 2026; BigQuery GA Jul 2026). Census closing re-checked and still unconfirmed. Fivetran+dbt IPO: no public S-1 as of 2026-12-03.
- Playbook: two new "Don't say" items (Informatica disclosure; Kafka diskless).

## ch31 — Analytical engine challengers and legacy platforms

- Header and comps at the 2026-12-02 close: Palantir $443B (59x EV/TTM, ~51x EV/NTM, from 70x/53x); Teradata $3.24B; SAP $237B; IBM $239B.
- TL;DR rewritten.
  - Dremio: ≈€0.5B cash (SAP H1 report; ~0.3x its 2022 mark).
  - Firebolt: now part of MongoDB (~$164M net cash).
  - DuckLabs: completed; Athena on DuckDB in preview.
  - Vertica: sold to Rocket Software for $150M (~1.9x revenue). This resolves the Vertica VERIFY and adds a new snapshot row.
- ClickHouse: Managed Postgres GA plus the Xata acquisition (2026-11-09), Observability public beta, Security private preview, and the AWS >$1.5B five-year framework.
- DuckDB: Athena on DuckDB details; DuckDB 2.0.1 LTS. The MotherDuck bear case is sharpened, since AWS has now previewed a competing serverless DuckDB service.
- Dremio/SAP: closed 2026-07-06 (close-date VERIFY resolved). SAP also paid ~€0.4B for Prior Labs and €1,076M for Reltio, with >€100M dilution guidance. TechEd 2026 added BDC native Iceberg, a Polaris-based catalog and Dremio federation. The SAP Snowflake status VERIFY is narrowed.
- Dell–Starburst VERIFY resolved: the relationship is still active (Dell AI Data Platform "powered by Starburst", DTW 2026), and Starburst launched its Enterprise Intelligence Platform (May 2026).
- Cloudera: Taikun date resolved (2025-08-04); Verta and Octopai still VERIFY.
- Teradata Q3 2026 (VERIFY resolved): revenue $399M (−4%); ARR $1.512B (+1%); cloud ARR $700M (+11%); debt repaid; guidance.
- Palantir Q3 2026: +96%; US commercial $984M (+148%), which overtook US government (resolves the US-commercial VERIFY); FY26 guide $8.530–8.534B. The worked example is recomputed (4.0x revenue needed, 3.4 or 5.2 years).
- New table, Figure 31.6a: 2026 exit prices against last marks (Dremio, Firebolt, Vertica, DuckLabs, Xata). The M&A table gains Rocket–Vertica, ClickHouse–Xata, MongoDB–Firebolt and Cloudera–Taikun.
- New paragraph: "Why MongoDB bought Firebolt".
- Chart and positioning: the Figure 31.5 caption is corrected, because Starburst and Firebolt are already in the chart. **The chart script `scripts/charts/ch31_valuations.py` was edited** (Dremio and Firebolt labels now show the sale; source note dated 2026-12-02/03) and the chart was regenerated. The quadrant renames the points to "Firebolt in MongoDB" and "Vertica in Rocket".
- Bull, bear, open questions and the Everpure options are refreshed. Four new "Don't say" items.

## Staged files (for the integrator)

- `data/staging/e2-ma_deals.csv`:
  - CORRECTION of MongoDB–Firebolt (value $164M disclosed, net of ~$85M cash; closed 2026-11-16).
  - NEW Rocket Software–Vertica ($150M, closed 2026-05-11).
  - NEW Cloudera–Taikun (2025-08-04, undisclosed).
- `data/staging/e2-ch29_mongodb_quarterly.csv`: NEW Q1 FY2027 ($687.6M) and Q3 FY2027 ($781.7M) rows. After merging, re-run `python3 scripts/make_charts.py ch29_mongodb_atlas` and update the Figure 29.6 caption and alt text in ch29, which currently describe the chart as ending at Q2 FY2027 with Q1 missing.
- `meta/staging/e2-glossary.md`: 10 new terms (Azure HorizonDB, Fabric HorizonDB, S3 Tables PutRows, Athena powered by DuckDB, DuckDB Scales, AWS Context, SQL assertion, Spanner Omni, licence-and-hire deal, exit-to-mark ratio).
- `meta/staging/e2-open-questions.md`: remaining open items.
