# 45. Implications for a Storage Company Moving Up the Stack
> **Depth:** L2 · **Reading time:** ~15 min · **Last verified:** 2026-12-03 · **Prerequisites:** [Ch 24 — Where the data stack meets compute and storage](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md), [Ch 44 — Future trends](ch44-future-trends.md)

## TL;DR

- **Storage now meets data in four places:** the [lakehouse](../glossary.md#lakehouse) substrate (open tables on [object storage](../glossary.md#object-storage)), the vector and [KV cache](../glossary.md#kv-cache) tiers that AI retrieval and inference push onto flash, metadata intelligence (discovery, classification and semantic context), and cyber-resilience. Each is a separate market with different buyers, partners and rivals.
- **Everpure's public moves cover the bottom three layers of a seven-layer stack and part of the vector/KV layer.** These are the Enterprise Data Cloud and intelligent control plane (2025–26), 1touch ($125.0M cash, closed 2026-05-07), now **Data Intelligence** (with a native [Model Context Protocol](../glossary.md#model-context-protocol) interface from October 2026), **Data Stream** on NVIDIA (June 2026), **PureKVA** on FlashBlade (available October 2026, company-stated) and launch-partner status in the Databricks Storage Ecosystem (2026-06-10). Engines, catalogs and agent platforms remain partner territory.
- **Every storage peer is moving up, by different routes.** VAST builds its own database and engines. NetApp built an AI Data Engine and bought DataPelago and PEAK:AIO. Dell embeds Starburst and Elastic. Hammerspace sells metadata across other vendors' storage. Veeam paid $1.725B for Securiti. The routes differ mainly in how much [channel conflict](../glossary.md#channel-conflict) each accepts with Databricks, Snowflake and the hyperscalers.
- **Options by layer (public information only):** *partner* at the engine and catalog layers, *build or extend* where the array already sees the data (metadata, vector/KV tiers), *acquire* small capabilities next to Data Intelligence, and *compete* only where a partner would not be harmed. Precedents from EMC–Greenplum (2010) to NetApp–DataPelago (2026) show that buying a whole engine is the riskiest route.
- **Everpure has now put its own frame on the move.** At its September 2026 analyst meeting it named four growth vectors, one of them "Modern Data Software" (Data Intelligence, Data Stream, Portworx, Resilience, Cloud), said the three new vectors should reach about 20% of revenue by FY2030, and gave a preliminary FY2028 outlook of $7.0–7.3B revenue (company-stated, not formal guidance). Q3 FY2027 revenue then grew 51% to about $1.46B (GAAP), and FY2027 guidance rose to $5.20–5.21B.[^ep-fam][^ep-q3]
- **Investors will judge the move on software mix, not slogans.** Subscription ARR was $2.2B (+20%) at Q3 FY2027, but subscription services fell to about 35% of quarterly revenue (estimate) because product revenue grew 77%. The market cap was $37.19B and EV/NTM revenue about 7.0x (2026-12-02). That multiple sits between NetApp's ~3.5x and Rubrik's ~12.1x, the gap the up-stack story is trying to close.[^ep-comps][^comps-peers]

## Why this matters (business + Everpure lens)

A storage company that stays a storage company sells capacity and performance. That is a good business, but the market prices it like hardware: NetApp traded at about 3.5x EV/NTM revenue on 2026-12-02, even after a quarter of 35% revenue growth. Rubrik, a data-security company built on backup copies, traded at about 12.1x.[^comps-peers] The gap between those two multiples is the economic prize behind every "moving up the stack" announcement in this chapter. It is also why investors discount such announcements until they show up in reported software revenue.

Everpure (formerly Pure Storage; NYSE: P, formerly PSTG) presented its new name as a signal of this move. On 2026-02-23 it renamed itself and announced the intent to acquire 1touch, a company whose software discovers, classifies and adds semantic context to data. It said its aim was to move customers from controlling their data to understanding it.[^ep-wwt] The ticker changed to P on 2026-04-17.[^ep-ticker] At its September 23, 2026 Financial Analyst Meeting the company organised its strategy into four growth vectors: Core and Core AI (FlashArray, FlashBlade, Evergreen//One), Modern Data Software, Scale AI (FlashBlade//EXA for neoclouds and AI-native firms) and Hyperscale Solutions (DirectFlash for hyperscalers). Its press release targets about 20% of revenue from the three new vectors by FY2030 and lists strategic M&A among its capital priorities (company-stated).[^ep-fam] The analyst-day deck sizes the "Modern Data Software" addressable market at $9B in 2026 rising to $22B in 2030, against $79B for Core and Core AI and $97B for Hyperscale Solutions, inside a total of $207B (Everpure estimates; calendar years, worldwide excluding China, product revenue basis). The press release itself gives no TAM figures.[^ep-deck]

This chapter does not re-teach storage. It maps where storage meets the data and AI layers described in Parts 1–3. It lists what Everpure has publicly announced at each layer and compares the peers. It then sets out options a strategy team might evaluate, based on public information. None of it describes non-public Everpure plans.

## How it works

### The seven-layer map

Read the stack from the bytes upward. Layers 1–2 are classic storage: media, arrays and object stores, then data services such as snapshots, replication and cyber-recovery. Layer 3 is metadata intelligence: knowing what the data is, whether it is sensitive and how it relates to other data. Layers 4–5 are the data platform: open table formats and catalogs ([Ch 7](../01-data-systems-foundations/ch07-open-table-formats.md), [Ch 8](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)) and the engines that query them. Layer 6 is AI retrieval: embeddings, vector indexes and the KV cache that inference servers spill out of GPU memory. Layer 7 is the applications and agents that consume all of it.

![Layered stack map with seven bands from media, arrays and object storage at the bottom to AI apps and agents at the top. Everpure's announced products are highlighted in vermillion in layers 1, 2, 3 and 6, and layers 4, 5 and 7 are dashed as adjacent partner layers](../assets/diagrams/ch45-storage-data-ai-stack.svg)

*Figure 45.1 — Everpure's public announcements sit in the storage layers, in metadata intelligence and in part of the vector/KV layer. Table formats, engines and agent platforms are reached through partners and connectors, and that boundary is where the strategic choices lie. Sources: footnotes in this chapter.*

The layers are not equally valuable. Gross margins and multiples rise as you climb, but so does the number of well-funded incumbents. Layers 4–5 are where Databricks (a >$8B revenue run-rate, company-stated, December 2026) and Snowflake fight[^db-7b] ([Ch 27](../04-company-deep-dives/ch27-databricks-vs-snowflake.md)). Layer 3 is where DSPM and catalog vendors are consolidating at high prices ([Ch 33](../04-company-deep-dives/ch33-governance-catalog-security-companies.md)). Layer 6 is still being defined.

### Opportunity 1: the lakehouse substrate

Every lakehouse is a stack of software on an object store ([Ch 24](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)). The hyperscalers have spent five years pulling database features down into that store. AWS added conditional writes in 2024, managed [Apache Iceberg](../glossary.md#apache-iceberg) tables inside the bucket (S3 Tables, December 2024) and native vector indexes (S3 Vectors, GA December 2025).[^s3tables][^s3-vectors] The bar kept rising through late 2026. S3 Tables gained all Iceberg V3 data types (September), a managed Hive-to-Iceberg migration (November) and, on the eve of re:Invent, a PutRows API that lets applications stream rows straight into Iceberg tables, queryable in about a minute (AWS claims up to 80% lower cost than self-managed streaming ingestion).[^s3t-2026] Athena, rebuilt on DuckDB after the DuckLabs deal, entered public preview on December 1, 2026.[^athena-duckdb] Any on-prem S3-compatible platform is now judged against that bar.

Everpure's public position here is partnership. There are FlashBlade reference architectures with Dremio (now owned by SAP) and Starburst for Iceberg lakehouses.[^dremio-pure][^starburst-ep][^sap-dremio] Everpure was also a launch partner when Databricks announced its Storage Ecosystem on 2026-06-10, alongside MinIO and Qumulo.[^storage-eco] Under that programme an OpenSharing connector, in private preview since June 9, 2026, lets Databricks govern and query Delta and Iceberg tables held on Everpure object storage without copying them. No general-availability announcement had been found by 2026-12-03, and Databricks' own announcement lists only MinIO as GA.[^everpure-os][^storage-eco] On the Snowflake side the public record is thinner: Pure Storage appears in Snowflake's documentation among S3-compatible vendors that report having tested their products (Snowflake says it does not certify them), and the two announced an on-prem external-tables solution in May 2022. No current Snowflake certification of FlashBlade was found ([Ch 40](../05-business-and-economics/ch40-gtm-partnerships.md)).[^sf-s3compat][^pure-sf] The value to a storage vendor is location. Regulated or sovereign data stays on-prem, and every engine reads one copy.

### Opportunity 2: the vector and KV tier on flash

Two AI workloads have moved from DRAM to flash. The first is billion-scale [approximate nearest neighbor](../glossary.md#approximate-nearest-neighbor) search. The [DiskANN](../glossary.md#diskann) paper served a billion vectors from one 64 GB-RAM workstation plus an SSD, at under 3 ms mean latency (authors' benchmark).[^diskann] Milvus 2.6 added [tiered storage](../glossary.md#tiered-storage) across RAM, SSD and object storage, and coverage of the release named Pure Storage among its storage partners.[^milvus26] Data Stream, announced on 2026-06-17, puts Everpure on the producing side of the same workload. It selects data, vectorises it on FlashBlade with NVIDIA GPUs and applies stream-level access controls, using the NVIDIA AI Data Platform reference design.[^ep-ds][^aidp]

The second workload is inference context. A 70B-class model with grouped-query attention holds about 0.33 MB of KV state per token, so a one-million-token context needs roughly 330 GB (estimate).[^kv-math] That is more than one GPU holds. NVIDIA's Dynamo tiers KV blocks from GPU memory down to networked storage, and NVIDIA's CMX context-memory platform formalises a flash tier for it. Trade coverage names Dell, IBM, VAST and WEKA as CMX supporters.[^dynamo-kv][^nvidia-cmx] Everpure's KVA integrates with Dynamo and keeps reusable prompt prefixes on FlashBlade over NFS and S3 (vendor claims).[^ep-kva] Everpure announced **PureKVA on FlashBlade** on September 30, 2026, said it would be available in October 2026, and claims up to 20x faster time to first token (vendor claim). Its Q3 FY2027 release adds that FlashBlade//EXA ranked first on every checkpointing and KV-cache metric in the MLPerf Storage v3.0 closed division (company-stated).[^ep-dm][^ep-q3] This is the most storage-native of the up-stack opportunities. It is also the one where NVIDIA sets the interface, so differentiation has to come from latency, density and operations rather than from a proprietary API.

### Opportunity 3: metadata and data intelligence

The 1touch logic runs in three steps. **Discovery** finds data wherever it lives. **Classification** labels what it is, including sensitive data. **Semantic context** records what the data means and how it relates to other data. The output is metadata, and metadata is what catalogs, policy engines and agents consume. Everpure relaunched 1touch as **Data Intelligence** in June 2026. Trade coverage says it works across Everpure arrays, third-party storage, public clouds and SaaS without copying data, with connectors that include Databricks, Snowflake, Oracle and SQL Server.[^ep-cw][^ep-tz] A release on September 30, 2026, with availability in October, added native [Model Context Protocol](../glossary.md#model-context-protocol) integration, so AI agents and security tools can query live data catalogs in natural language and see each dataset's sensitivity classification. It also added "privacy-first" file intelligence, which shows who can access each file share and how stale it is without reading file contents, and turnkey deployment through Pure1 (all company-stated).[^ep-dm][^ep-oct] The Q3 FY2027 release repeats the MCP integration as a quarter highlight but discloses no Data Intelligence revenue.[^ep-q3]

The structural argument is that a storage system sees copies no catalog registered: snapshots, clones and scratch volumes ([Ch 15](../02-pipelines-and-governance/ch15-governance-security-privacy.md)). The counter-argument is that classification only matters where policy is enforced. Enforcement sits in Unity Catalog, Horizon, Purview and identity systems, which all ship their own classifiers. So the likely winning design is "classify near the bytes, publish tags to where enforcement happens", not a competing console.

### Opportunity 4: the cyber-resilience adjacency

Backup vendors reached the same layer from the other side. A backup holds an indexed, versioned copy of everything, so classifying it is cheap. Rubrik bought Laminar (DSPM) in August 2023 for $104.9M, $90.8M of it in cash (GAAP purchase consideration). Veeam announced its Securiti deal in October 2025 and closed it in December 2025 for $1.725B, and Securiti's founder became Veeam's President of Security and AI.[^dspm-tuckins][^securiti] Everpure's intelligent control plane includes cyber-anomaly detection and compliance reporting.[^ep-cp] The result is coopetition. Backup vendors are partners on Everpure arrays and rivals in data intelligence. Both sides will want their tags to be the system of record.

### Everpure's own frame: four growth vectors

Since September 2026 the public record contains Everpure's own map of where growth should come from. It is worth reading against the seven-layer stack, because the four vectors are not all moves up the stack. Two of them are moves *across* to new storage buyers.

| Growth vector (company-stated) | Products named by Everpure | Layers in Figure 45.1 | Latest public evidence (Q3 FY2027 unless noted) | Signpost to watch |
|---|---|---|---|---|
| Core and Core AI | FlashArray, FlashBlade, Evergreen//One, CPU- and GPU-attached | 1–2 | Product revenue $947.8M, +77% (GAAP); subscription ARR $2.2B, +20% | Product gross margin staying inside the company's 65–70% long-term range (67.3% non-GAAP in Q3; 66.2% in Q2) |
| Modern Data Software | Data Intelligence, Data Stream, Portworx, Resilience, Cloud | 2, 3 and 6 | Data Intelligence MCP integration and file intelligence available Oct 2026; no segment revenue disclosed | First revenue, ARR or attach figure for the vector |
| Scale AI | FlashBlade//EXA for neoclouds and AI-native providers | 1 and 6 | MLPerf Storage v3.0 results; PureKVA on FlashBlade | Named neocloud wins and KV-tier deployments |
| Hyperscale Solutions | DirectFlash technology for hyperscalers | 1 | Second top-five hyperscaler design win secured; shipments expected around mid-2027 (press-reported call timing) | Revenue recognition from the second win; a third design win |

*Figure 45.2 — Everpure's four growth vectors mapped to the stack. Only "Modern Data Software" is a move up the stack in this chapter's sense; Scale AI and Hyperscale Solutions sell storage to new buyers. Company-stated vector definitions; layer mapping is the author's.[^ep-fam][^ep-q3][^ep-q2][^ep-dm]*

The numbers attached to the frame are large. The preliminary FY2028 outlook (FY2028 ≈ Feb 2027–Jan 2028) is $7.0–7.3B of revenue (+39–45%) and $1.7–1.9B of non-GAAP operating income, and the deck shows a non-GAAP operating margin of 24–26% for that year (company-stated). The same slide targets subscription ARR growth above 20% and RPO growth above 25% a year over three years. Everpure calls it an initial outlook, not formal guidance, and reiterated it on the Q3 call.[^ep-fam][^ep-q3] The target that matters most for this chapter is the smallest: the three new vectors at about 20% of revenue by FY2030. Everpure has not disclosed what share they hold today, so outsiders cannot yet track progress toward it. Much of the near-term growth also comes from Core and Hyperscale, which are storage businesses in any classification. A strategy team reading only public information would therefore treat the 20% target as the up-stack scorecard and watch for the first disclosure that lets it be measured.

> **Bridge: memory makers and Arm moving up the stack.** SK hynix and Samsung turned commodity DRAM into HBM, a co-designed product sold into NVIDIA's roadmap, and that move raised margins because the platform owner needed it. Their processing-in-memory parts (Samsung HBM-PIM, SK hynix AiM) went further up, putting compute next to the DRAM banks. Adoption has been slow, because the host vendor owns the programming model and software had to be rewritten ([compute-in-memory](../glossary.md#compute-in-memory)). Arm shows the other risk. It went from licensing IP to selling pre-integrated Neoverse compute subsystems (2023), and in March 2026 it announced its own data-center processor, the Arm AGI CPU, with Meta as lead partner. Moving up can make you a competitor of your own licensees.[^tk-bridge] The lesson for storage is direct. Data Stream and KVA resemble HBM, because they plug into NVIDIA's reference designs. A storage-native database would resemble PIM or Arm's own chips: possibly valuable, but it needs partners to change their behaviour or accept a new rival.

## Design choices and trade-offs

The strategy question is not "move up or not" but *which posture at which layer*. The matrix below sets out options a strategy team might evaluate, based on public information. It does not describe Everpure plans.

| Layer | Partner | Build / extend | Acquire | Compete | Key considerations |
|---|---|---|---|---|---|
| Object storage substrate | Certify with Databricks, Snowflake, Starburst, SAP-Dremio | Iceberg-aware services: REST catalog endpoint, table maintenance (as S3 Tables does) | Rarely needed; capability is engineering, not IP | Against VAST, NetApp, Dell, MinIO and hyperscaler S3 on price and performance | Low switching cost between storage partners; publish conditional-write and metadata benchmarks |
| Table and catalog integration | OpenSharing connector to GA; Unity, Polaris, Horizon integrations | Two-way tag sync from Data Intelligence | Small catalog team only if integration stalls | Avoid: catalogs are the platforms' control point | Channel risk is high if seen as a rival catalog |
| Vector / KV tier | NVIDIA Dynamo and CMX; Milvus, LanceDB-style engines | PureKVA (available Oct 2026), Data Stream, flash-native index serving | Tuck-in in retrieval or parsing at 1touch scale | With VAST, WEKA, DDN on KV-cache tiers | NVIDIA sets the interface; differentiation is latency, density and operations |
| Classification / metadata intelligence | Feed tags to Collibra, Atlan, Cyera, BigID | Extend Data Intelligence coverage and accuracy | Connector or model teams | With Hammerspace on cross-vendor metadata | Scan cost on production arrays; third-party-storage reach is the differentiator |
| Governance / DSPM | Partner with DSPM leaders and backup vendors | Posture views on storage-resident data only | Large DSPM deals price at $1.7B–$6.3B (disclosed deal values); security platforms now bid for AI-governance assets too | Avoid a CISO-led head-to-head | Different buyer (security) and sales motion |
| Semantic layer / agent access | Open Semantic Interchange (Apache Ossie, incubating since Jul 2026), catalog semantics | MCP interface over metadata (shipped Oct 2026) | Unlikely to need | Avoid: platforms own semantics | Agents need permissions and context, not another BI layer |
| Data movement | Fivetran-dbt, Confluent (IBM), Hammerspace | Fusion workload mobility; Data Stream pipelines | Selective, if replication-to-pipeline gaps appear | Limited | Crowded; value is in policy-aware placement, not generic ETL |

*Figure 45.3 — Options matrix (public information only). Posture changes by layer: partner where platforms own the control point, build where the array already sees the data, and acquire only small capabilities next to Data Intelligence.*

**Channel conflict is the binding constraint.** Databricks' Storage Ecosystem names ten storage vendors, three at launch and seven to follow.[^storage-eco] A storage vendor that launches its own query engine or vector database gives a platform partner a reason to favour the other nine. VAST accepts that risk because it wants to *be* the AI data platform. Dell manages it by embedding partners (Starburst, Elastic) rather than building engines.[^dell-aidp] Everpure's public posture so far, preparing and understanding data while partnering at the engine layer, keeps conflict low. The cost is that more of the value above layer 3 goes to partners.

**Required capabilities differ by layer.** Layers 1–2 need hardware and systems engineering. Layer 3 needs connector breadth, classifier accuracy and cloud/SaaS delivery. Layer 6 needs GPU-ecosystem engineering. Selling into layers 3 and above also brings new buyers (data, security and AI-platform teams), consumption pricing and partner co-sell. The 1touch deal bought a product and connectors, not a security sales force.[^ep-10q]

```mermaid
flowchart LR
    EP["Everpure<br/>arrays, Data Intelligence,<br/>Data Stream, KVA"]
    subgraph ACQ["Acquired"]
        ONE["1touch, 2026"]
        PX["Portworx, 2020"]
    end
    subgraph PLAT["Data platforms"]
        DBX["Databricks"]
        SF["Snowflake"]
        SB["Starburst"]
        SAP["SAP with Dremio"]
    end
    subgraph HYP["Hyperscalers"]
        AWS["AWS S3 Tables and S3 Vectors"]
        AZ["Azure and Google"]
    end
    subgraph SEC["DSPM and data security"]
        CY["Cyera, BigID"]
        VP["Varonis, to Proofpoint"]
        VS["Veeam with Securiti"]
    end
    subgraph VEC["Vector engines"]
        MIL["Milvus and Zilliz"]
        LDB["Object-native engines"]
    end
    subgraph NV["NVIDIA"]
        AIDP["AI Data Platform design"]
        DYN["Dynamo and CMX KV tier"]
    end
    subgraph PEERS["Storage peers moving up"]
        VAST["VAST Data"]
        NTAP["NetApp"]
        DELL["Dell"]
    end
    ONE -->|"now Data Intelligence"| EP
    PX -->|"container data services"| EP
    EP -->|"Storage Ecosystem launch partner"| DBX
    EP -->|"connector target"| SF
    EP -->|"reference architecture"| SB
    EP -->|"partner, now SAP-owned"| SAP
    EP -.->|"coexist and compete"| AWS
    EP -.->|"hybrid cloud"| AZ
    EP -.->|"overlap on classification"| CY
    EP -.->|"overlap on file data"| VP
    EP -.->|"partner and rival"| VS
    EP -->|"tiered-storage partner"| MIL
    EP -.->|"option to certify"| LDB
    EP ==>|"deepest partnership"| AIDP
    EP ==>|"KVA integration"| DYN
    EP -.->|"compete"| VAST
    EP -.->|"compete"| NTAP
    EP -.->|"compete"| DELL
```

*Figure 45.4 — Partner, compete and acquire map. Thick lines are the deepest public partnerships (NVIDIA), solid lines are announced partnerships or acquisitions, and dotted lines are overlaps or options. Public information only.*

## Who's who

The comparison below is neutral and limited to public announcements.

| Vendor | Starting point | Moves up the stack (public) | Route | Overlap with Everpure | Source |
|---|---|---|---|---|---|
| VAST Data | Software-defined all-flash | VAST DataBase (tables), DataEngine (functions), InsightEngine (embedding with NVIDIA), "AI operating system" | Build; raised $1B at $30B (Apr 2026, company-stated) | High: storage, vector, KV tier | [^tk-vast][^vast-ie][^vast-f] |
| NetApp | Unified storage (ONTAP) | AFX disaggregated system and AI Data Engine (Oct 2025); DataPelago GPU data processing (Jul 2026); PEAK:AIO metadata and parallel-file software (completed Nov 2026); NetApp Novus for GPU-heavy AI providers (Dec 2026) | Build plus acquire | High: storage, AI data prep, AI-cloud buyers | [^netapp-aide][^datapelago][^netapp-peak][^netapp-q2] |
| Dell | Servers and storage | AI Data Platform with Starburst analytics engine and Elastic search engine, MCP server (Oct 2025 announcement) | Partner and embed | High: storage; partner overlap on Starburst | [^dell-aidp] |
| DDN | HPC parallel file system | Infinia: S3 object data, file data and KV cache on one key-value engine; POSIX client in limited availability since v2.4 (Jul 2026) | Build | Medium: AI storage, KV tier | [^tk-weka-ddn] |
| Hammerspace | Software over others' storage | Global namespace and metadata-driven data placement; now also catalog and query functions it calls "Data Intelligence" | Build; >$500M valuation (Apr 2025, company-stated) | Medium: cross-vendor metadata | [^hammerspace-b][^tk-hammerspace] |
| WEKA | Parallel file system | NeuralMesh platform; named CMX supporter for KV offload | Build | Medium: KV tier | [^tk-weka-ddn][^nvidia-cmx] |
| Cohesity | Backup | Veritas data-protection combination (closed Dec 2024); Gaia AI search over backups (GA Mar 2024, MCP access Jun 2026); DSPM supplied by Cyera (Mar 2026) | Acquire for scale, partner for DSPM | Medium: data intelligence on copies | [^cohesity][^tk-backup-ai] |
| Rubrik | Backup and cyber-recovery | Laminar DSPM (2023); Annapurna, which since June 2026 catalogs unstructured data in place across NAS, S3 and object stores and publishes the catalog to a lakehouse (qualified partners only so far) | Acquire plus build | Medium-high: classification, file cataloging | [^dspm-tuckins][^tk-backup-ai] |
| Veeam | Backup | Securiti ($1.725B, closed Dec 2025): DSPM, privacy, AI governance | Acquire | Medium-high: classification, governance | [^securiti] |
| Everpure (reference) | Flash arrays, subscriptions | EDC, control plane, Data Intelligence (1touch, MCP from Oct 2026), Data Stream, PureKVA | Build plus acquire, partner up-stack | — | [^ep-edc][^ep-cp][^ep-10q][^ep-ds][^ep-kva][^ep-dm] |

*Figure 45.5 — Comparables. Three routes emerge: build a platform (VAST), embed partners (Dell), or buy data-security software (Veeam, Rubrik). NetApp and Everpure mix building with small acquisitions. Product facts in the VAST, DDN, Hammerspace, WEKA, Cohesity and Rubrik rows were checked against the vendors' own pages on 2026-12-30.*

The peers also differ in neutrality. Hammerspace and Everpure's Data Intelligence both claim value across storage the customer already owns, including competitors' arrays. Rubrik joined them in June 2026: Annapurna now catalogs files where they sit, not only in backups, which makes it the closest backup-vendor overlap with Data Intelligence (our reading).[^tk-backup-ai] VAST's engines mainly run on VAST. Veeam's Securiti works on primary and SaaS data as well as backups, so it competes with storage-side classification for the same tags.[^securiti]

## History and trajectory

Storage vendors have tried this before, and the record is mixed. EMC bought Greenplum in 2010 to move into analytic databases. Greenplum was spun into Pivotal in 2013 and open-sourced in 2015. Hitachi Data Systems bought Pentaho in 2015 and later folded it into Hitachi Vantara. HPE bought MapR's assets in 2019 after the Hadoop distributor nearly shut down.[^ma-csv] Those deals bought whole engines and asked storage sales teams to sell them. The 2023–2026 deals are smaller and closer to the array: classification, data protection and in-place processing.

| Date | Acquirer → target | Value (basis) | What it teaches |
|---|---|---|---|
| 2010-07 | EMC → Greenplum | Undisclosed | Whole-engine buys struggled inside a storage sales motion; later spun out |
| 2015-02 | Hitachi Data Systems → Pentaho | Undisclosed | An OEM'd tool brought in-house; brand kept, absorbed into Vantara |
| 2020-09 | Pure Storage → Portworx | ~$370M cash (company-announced) | Data services for Kubernetes; still an Everpure franchise |
| 2023-08 | Rubrik → Laminar | $104.9M (GAAP) | First backup-to-DSPM move |
| 2024-06 | Databricks → Tabular | ~$2B (press-reported) | Table-format control is worth billions to platforms |
| 2025-12 | Veeam → Securiti | $1.725B (disclosed) | Data protection buys a full data-intelligence platform |
| 2026-05 | Everpure → 1touch | $125.0M cash (GAAP) | Small, adjacent, quickly productised (six weeks to relaunch) |
| 2026-05 | SAP → Dremio | ~€0.5B cash (disclosed in SAP's half-year report; ≈$590M, estimate) | A storage partner's engine partner can be bought by an application vendor |
| 2026-07 | NetApp → DataPelago | Undisclosed | In-storage GPU data processing |
| 2026-09 | NetApp → PEAK:AIO | Undisclosed (completed Nov 2026) | Metadata separated from data so it scales for GPU clusters |
| 2026-10 | Proofpoint → Varonis | ~$6.3B transaction value; ~$5.71B equity value (disclosed; closed 2026-12-28) | DSPM consolidation prices at scale |
| 2026-11 | CrowdStrike → Zscaler | ~$43.9B EV, all-stock (disclosed, pending) | Security platforms are consolidating and are the deepest-pocketed bidders for data-security assets |

*Figure 45.6 — Precedent deals from `data/ma_deals.csv`. Recent storage-adjacent deals are smaller and sit next to the array, while engine and catalog control has gone to platforms, and data security to security platforms, at multi-billion prices.[^ma-csv][^securiti][^varonis-8k][^varonis-proxy][^ep-10q][^datapelago][^netapp-peak][^sap-h1][^crwd-zs]*

```mermaid
timeline
    title Everpure public moves up the stack
    2020 : Portworx acquired for Kubernetes data services
    2024 : Dremio joint brief for hybrid Iceberg lakehouses
    2025 : FlashBlade EXA launched at NVIDIA GTC : Enterprise Data Cloud at Accelerate : Named a Milvus tiered storage partner
    2026 : Renamed Everpure and 1touch deal announced : Ticker changes to P : 1touch closes : Databricks Storage Ecosystem launch partner : Data Intelligence and Data Stream launched : Analyst meeting sets four growth vectors : Data Intelligence adds MCP and PureKVA ships on FlashBlade
```

*Figure 45.7 — Everpure's announced moves cluster in 2025–2026, after a decade in which the array and the Evergreen subscription model were the product. Sources: footnotes in this chapter.[^ma-csv][^dremio-pure][^ep-edc][^milvus26][^ep-wwt][^ep-ticker][^ep-10q][^storage-eco][^ep-ds][^ep-fam][^ep-dm]*

The trajectory has three strands. Hyperscalers keep pulling table and vector semantics into object storage, which raises the bar for on-prem stores. NVIDIA keeps standardising the AI data path (AI Data Platform, Dynamo, CMX), which rewards storage vendors that plug in rather than invent. Security and backup vendors keep buying classification, so metadata intelligence is becoming crowded quickly. [Ch 44](ch44-future-trends.md) places these strands in the wider future-trends picture.

## KPIs and signposts investors would watch

| KPI or signpost | Latest public value | Basis | Why it matters |
|---|---|---|---|
| Subscription ARR | $2.2B, +20% (Q3 FY2027); $2.1B (Q2 FY2027); $1.924B, +16% (FY2026 year-end) | Company-stated KPI | Recurring base that software attach must grow |
| Subscription services share of revenue | ~35% of Q3 FY2027 ($512.0M of $1,459.8M); ~42% in Q2 FY2027; ~40% in Q4 FY2026 | Estimate from GAAP figures | Falls when product revenue surges; watch the trend, not one quarter |
| RPO | $4.2B, +44% (Q3 FY2027); $3.7B, +40% (FY2026) | GAAP | Contracted backlog, incl. subscriptions |
| Gross margin | 68.0% GAAP / 69.2% non-GAAP (Q3 FY2027), against 74.1% non-GAAP a year earlier | GAAP / non-GAAP | Software mix should lift it over time; hyperscale and AI product mix pulls it down |
| New growth vectors' share of revenue | Target ~20% by FY2030; current share not disclosed | Company-stated target | The up-stack scorecard Everpure set for itself |
| Data Intelligence and Data Stream attach rate | Not disclosed | — | The clearest proof of up-stack demand; watch for a first disclosure |
| Third-party-storage share of Data Intelligence | Not disclosed | — | Tests whether it is a neutral product or an array feature |
| Partner milestones | OpenSharing connector in private preview since Jun 2026; no GA announcement found by 2026-12-03 | Vendor-stated | GA, co-sell and Snowflake certification are the next signposts |
| Valuation gap | EV/NTM ~7.0x vs NetApp ~3.5x, Rubrik ~12.1x (2026-12-02); Everpure was ~8.5x on 2026-10-01 | Estimate, guidance-based NTM | Re-rating would show investors accept the software story |

*Figure 45.8 — KPIs and signposts. Today's disclosures show the subscription base, not the attach of the new data software. The first explicit attach, software-ARR or Modern Data Software revenue figure would be the key signpost.[^ep-q3][^ep-q2][^ep-q4][^ep-fam][^comps-peers][^everpure-os]*

Read the mix numbers with care. Q2 FY2027 revenue grew 38% (GAAP), and product revenue ($687M) grew faster than subscription services.[^ep-q2] Q3 FY2027 accelerated again: revenue grew 51% to $1,459.8M, product revenue grew 77% to $947.8M and subscription services grew 19% to $512.0M (all GAAP). Non-GAAP operating margin reached a record 23.6%, and free cash flow was $264.8M (non-GAAP) after a negative Q2.[^ep-q3] A falling subscription share in a strong product quarter is not evidence against the software strategy. It does mean that headline ARR alone cannot show whether Data Intelligence is selling. [Attach rate](../glossary.md#attach-rate), [net revenue retention](../glossary.md#net-revenue-retention) on data software and the share of deals sold to data or security buyers would show it. None of these is disclosed today.

## Numbers that matter

| Metric | Value | Basis | Source / date |
|---|---|---|---|
| Everpure market cap / EV | $37.19B / $36.31B (was $43.79B / $43.01B on 2026-10-01) | Market data | `public_comps.csv`, 2026-12-02[^ep-comps] |
| Everpure EV/NTM revenue | ~7.0x (was ~8.5x) | Estimate; NTM = FY2027 guide midpoint | `public_comps.csv`, 2026-12-02[^ep-comps] |
| FY2027 revenue guidance | $5.20–5.21B, +42% (raised from $5.03–5.07B) | Company guidance (FY2027 ≈ Feb 2026–Jan 2027) | Q3 FY2027 release, 2026-11-18[^ep-q3] |
| FY2027 non-GAAP operating income guidance | $1.08–1.09B (raised from $940–960M) | Company guidance | Q3 FY2027 release, 2026-11-18[^ep-q3] |
| FY2028 preliminary outlook | $7.0–7.3B revenue; $1.7–1.9B non-GAAP operating income | Company-stated initial outlook, not formal guidance (FY2028 ≈ Feb 2027–Jan 2028) | Analyst meeting release, 2026-09-23[^ep-fam] |
| FY2026 revenue | >$3.6B, +16% | GAAP (FY2026 ≈ Feb 2025–Feb 1 2026) | Q4 FY2026 release, 2026-02[^ep-q4] |
| Subscription ARR | $2.2B, +20% | Company-stated KPI, Q3 FY2027 | Q3 FY2027 release[^ep-q3] |
| Q3 FY2027 revenue / product / subscription services | $1,459.8M (+51%) / $947.8M (+77%) / $512.0M (+19%) | GAAP | Q3 FY2027 release[^ep-q3] |
| Q2 FY2027 revenue / product / subscription services | ~$1.19B / $687M / $499M | GAAP | Q2 FY2027 release[^ep-q2] |
| FY2026 free cash flow | $616M | Non-GAAP | Q4 FY2026 release[^ep-q4] |
| 1touch consideration | $125.0M cash; ~0.3% of market cap | GAAP (10-Q); ratio is an estimate | 10-Q, 2026-06[^ep-10q] |
| Modern Data Software TAM | $9B (2026) → $22B (2030E), 26%+ CAGR; total TAM $108B → $207B | Company estimate; calendar years, worldwide ex-China, product revenue basis | Analyst-day deck, 2026-09-23[^ep-deck] |
| Veeam–Securiti | $1.725B (~14x the 1touch price) | Disclosed; ratio is an estimate | Business Wire, 2025-12-11[^securiti] |
| Proofpoint–Varonis | ~$6.3B transaction value (~$5.71B equity value) | Disclosed, closed 2026-12-28 | 8-K, 2026-10-15; proxy, 2026-11-16[^varonis-8k][^varonis-proxy] |
| VAST Data valuation | $30B post-money | Company-stated, ~half secondary | Apr 2026[^vast-f] |
| KV cache, 1M tokens on 70B-class model | ~330 GB | Estimate | Author's arithmetic[^kv-math] |

*Figure 45.9 — The 1touch deal is small next to peers' data-intelligence deals. That is consistent with a build-and-partner posture rather than an attempt to buy a platform.*

## Storage bridge

> **Storage bridge.** The up-stack options above all depend on storage properties that this atlas does not re-teach: S3 conditional-write correctness and metadata latency for lakehouse commits, small-random-read tail latency for flash-resident ANN indexes, sustained throughput for KV-cache reloads, and snapshot and metadata access for classification at low production impact. The companion *Everpure Tech Atlas* covers FlashBlade, FlashArray and protocol detail. The point here is that every layer-3-to-6 product inherits its credibility from layer-1 benchmarks published with partners.

## Conversation playbook

**Questions for a PM**

1. "Which Data Intelligence deployments cover non-Everpure storage, and what share of customers start there rather than on an Everpure array?"
2. "When a customer runs Unity Catalog or Horizon, where do our classifications end up, and who enforces them?"
3. "For KVA and Data Stream, which NVIDIA reference-design certifications do customers ask for first, and how do we compare with the CMX partners?"
4. "Which metric would show progress toward the three new vectors reaching about 20% of revenue by FY2030, and when could it be disclosed?"

**Questions for an engineer**

1. "What is the production-performance cost of a full classification scan versus incremental scans, and how is sampling tuned?"
2. "For KV-cache reloads, what is p99 time-to-first-token with prefixes on FlashBlade versus recompute, at what concurrency?"
3. "Does the OpenSharing connector serve Iceberg and Delta reads with the same consistency guarantees as cloud object storage under concurrent commits?"

**What good answers sound like.** They separate integrations (connectors to a product) from partnerships (joint engineering and co-sell). They quote benchmarks with the partner's name on them. They describe classification as a feed into enforcement points, not a rival console. On economics, they distinguish subscription ARR, which includes Evergreen hardware subscriptions, from software that sells without an Everpure array.

**Don't say this**

- "Everpure is becoming a data platform like Databricks." Its public moves stop below the engine layer and partner with Databricks.
- "Data Intelligence replaces a DSPM tool." It overlaps on discovery and classification, but DSPM vendors sell posture and remediation to security teams.
- "Subscription ARR proves the software strategy." ARR includes storage-as-a-service; data-software attach is not disclosed.
- "Storage companies always fail when they buy software." EMC–Greenplum struggled, but Portworx and 1touch are smaller, adjacent and productised.
- "KV-cache offload is Everpure's own standard." NVIDIA defines the interfaces (Dynamo, CMX); storage vendors compete inside them.
- "Everpure guided to $7B for FY2028." It gave a preliminary $7.0–7.3B outlook and said formal FY2028 guidance comes later.
- "Most of the growth is software." Q3 FY2027 growth came mainly from product revenue (+77%); the up-stack vectors have no disclosed revenue yet.

## Going deeper

- [Ch 24](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md) for what a lakehouse demands of object storage, and [Ch 18](../03-ai-data-stack/ch18-embeddings-and-vector-search.md) for DiskANN and flash-resident vector indexes.
- [Ch 15](../02-pipelines-and-governance/ch15-governance-security-privacy.md) for how discovery and classification pipelines work, and [Ch 33](../04-company-deep-dives/ch33-governance-catalog-security-companies.md) for the DSPM and catalog vendors.
- [Ch 32](../04-company-deep-dives/ch32-ai-native-data-companies.md) for VAST, Hammerspace and the AI-native data companies; [Ch 39](../05-business-and-economics/ch39-ma-history.md) for the full M&A history; [Ch 40](../05-business-and-economics/ch40-gtm-partnerships.md) for how storage–platform partnerships are sold.
- NVIDIA's Dynamo KV-cache manager documentation for the tiering interfaces storage must meet.[^dynamo-kv]

## Key terms

- [Moving up the stack](../glossary.md#moving-up-the-stack) — expanding from a lower layer (such as storage) into higher-value software layers above it.
- [Data intelligence](../glossary.md#data-intelligence) — software that discovers, classifies and adds semantic context to data so other tools and agents can use it.
- [Data discovery](../glossary.md#data-discovery) — finding and inventorying data across systems.
- [Data classification](../glossary.md#data-classification) — labelling data by type and sensitivity.
- [Data security posture management](../glossary.md#data-security-posture-management) — tools that combine classification with access and exposure to rank data risk.
- [Cyber resilience](../glossary.md#cyber-resilience) — the ability to detect, withstand and recover from attacks such as ransomware, mainly through protected copies.
- [Lakehouse](../glossary.md#lakehouse) — warehouse-grade management over open table formats on object storage.
- [Apache Iceberg](../glossary.md#apache-iceberg) — the leading open table format for lakehouse data.
- [OpenSharing](../glossary.md#opensharing) — open protocol for sharing tables in place, used by the Databricks Storage Ecosystem.
- [Approximate nearest neighbor](../glossary.md#approximate-nearest-neighbor) — vector search that trades a little recall for large speedups.
- [DiskANN](../glossary.md#diskann) — graph-based ANN index designed to serve billion-scale vectors from SSD.
- [Tiered storage](../glossary.md#tiered-storage) — placing data across memory, flash and object tiers by access frequency.
- [KV cache](../glossary.md#kv-cache) — stored attention keys and values that let a model avoid recomputing earlier tokens.
- [KV-cache offload](../glossary.md#kv-cache-offload) — moving KV-cache blocks from GPU memory to CPU memory, local flash or networked storage for reuse.
- [Model Context Protocol](../glossary.md#model-context-protocol) — open protocol for connecting AI agents to tools and data sources.
- [Compute-in-memory](../glossary.md#compute-in-memory) — placing processing next to memory to avoid moving data.
- [Channel conflict](../glossary.md#channel-conflict) — friction when a vendor's product competes with the partners that resell or integrate it.
- [Coopetition](../glossary.md#coopetition) — companies that partner and compete at the same time.
- [Attach rate](../glossary.md#attach-rate) — the share of customers or deals that also buy an add-on product.
- [Subscription ARR](../glossary.md#subscription-arr) — Everpure's company-defined annualised recurring revenue from subscription offerings.
- [Software mix](../glossary.md#software-mix) — the share of revenue from software and subscriptions rather than hardware.
- [Net revenue retention](../glossary.md#net-revenue-retention) — revenue from an existing customer cohort now versus a year earlier.

## Sources

[^db-7b]: Databricks, "Databricks Surpasses $8 Billion Revenue Run-Rate, Growing >70% Year-Over-Year," https://www.databricks.com/company/newsroom/press-releases/databricks-surpasses-8-billion-revenue-run-rate-growing-70-year, published 2026-12-16; retrieved 2026-12-30. Company-stated and unaudited; $4B at a $236B valuation, led by TPG. The release does not say whether $236B is pre- or post-money. Multiples on it are our arithmetic. Previous release: https://www.databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales, published 2026-08-13 (>$7B, >80% growth; $190B post-money).
[^comps-peers]: AI Data Atlas dataset `data/public_comps.csv`, rows for NetApp (EV/NTM 3.5x on the FY2027 guide midpoint) and Rubrik (12.1x on the FY2027 guide midpoint), both as of 2026-12-02, citing https://stockanalysis.com/stocks/ntap/statistics/ and https://stockanalysis.com/stocks/rbrk/statistics/; retrieved 2026-12-03. NTM revenue is a guidance proxy (estimate). The November 2026 edition used NetApp 5.1x (2026-10-01) and Rubrik 16.0x (2026-10-26).
[^ep-wwt]: World Wide Technology (reposting Pure Storage press release), "Pure Storage rebrands to Everpure and announces intent to acquire 1touch," https://www.wwt.com/news/pure-storage-rebrands-to-everpure-and-announces-intent-to-acquire-1touch, published 2026-02-23; retrieved 2026-11-01.
[^ep-ticker]: Everpure press release, "Everpure to change ticker symbol," https://www.purestorage.com/company/newsroom/press-releases/everpure-to-change-ticker-symbol.html, published 2026-04-07 (effective 2026-04-17); Nasdaq, 2026-04-07; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^ep-fam]: Everpure press release, "Everpure's Expanding Business Model Fuels New Long-Term Outlook," https://www.everpuredata.com/company/newsroom/press-releases/expanding-business-model-fuels-new-long-term-outlook.html (reprinted at https://finviz.com/news/394973/everpures-expanding-business-model-fuels-new-long-term-outlook), published 2026-09-23; Motley Fool, "Everpure (P) Q3 2027 Earnings Call Transcript," https://www.fool.com/earnings/call-transcripts/2026/11/19/everpure-p-q3-2027-earnings-call-transcript/, published 2026-11-19; retrieved 2026-12-03. Four growth vectors, ~20% revenue target for the three new vectors by FY2030, FY2028 preliminary outlook ($7.0–7.3B revenue, +39–45%; $1.7–1.9B non-GAAP operating income) and capital priorities including strategic M&A are company-stated; the outlook is not formal guidance.
[^ep-deck]: Everpure, Financial Analyst Day slide deck, https://s21.q4cdn.com/687136699/files/content_files/Financial-Analyst-Meeting-Slide-Deck.pdf (meeting held 2026-09-23); retrieved and read 2026-12-03. TAM slide: $108B (2026) → $207B (2030E), 18%+ CAGR; Modern Data Software $9B → $22B (26%+ CAGR); Core & Core AI $51B → $79B; Hyperscale Solutions $44B → $97B; Scale AI $5B → $9B. Deck note: worldwide excluding China, CY2026 and CY2030, product revenue basis, Everpure estimates. Long-term model slide: FY28E revenue growth 39–45% and non-GAAP operating margin 24–26%; new revenue ~20% of total by FY30; ARR 3-year CAGR >20%; RPO 3-year CAGR >25% (company-stated targets). Earlier secondary coverage: NAND Research, https://nand-research.com/everpure-investor-day-pures-four-vector-push-beyond-enterprise-storage/, 2026-09.
[^s3tables]: AWS News Blog, "New Amazon S3 Tables: Storage optimized for analytics workloads," https://aws.amazon.com/blogs/aws/new-amazon-s3-tables-storage-optimized-for-analytics-workloads/, published 2024-12-03; retrieved 2026-11-01.
[^s3-vectors]: AWS News Blog, "Top announcements of AWS re:Invent 2025," https://aws.amazon.com/blogs/aws/top-announcements-of-aws-reinvent-2025, published 2025-12; Blocks & Files, "AWS piles on S3 upgrades from vector search to 50 TB objects," https://www.blocksandfiles.com/ai-ml/2025/12/03/aws-piles-on-s3-upgrades-from-vector-search-to-50-tb-objects/1704690, published 2025-12-03; retrieved 2026-11-01.
[^dremio-pure]: Dremio partner page, https://www.dremio.com/partners/pure-storage/, n.d.; Pure Storage/Dremio solution brief, https://dremio.com/wp-content/uploads/2024/10/Dremio-Pure-Storage-Solutions-Brief-1.pdf, published 2024-10; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^starburst-ep]: Everpure partner page, "Starburst," https://www.everpuredata.com/la/partners/technology-alliance-partners/starburst.html, n.d.; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^sap-dremio]: Dremio newsroom, "SAP to Acquire Dremio…," https://www.dremio.com/newsroom/sap-to-acquire-dremio-to-unify-sap-and-non-sap-data-to-power-agentic-ai/, published 2026-05-04; CIO.com, https://www.cio.com/article/4166881/sap-to-acquire-data-lakehouse-vendor-dremio.html, 2026-05; retrieved 2026-11-01. Terms undisclosed; closed about July 2026 per `meta/research-briefing.md`.
[^storage-eco]: Databricks blog, "Announcing the Databricks Storage Ecosystem: Governing the Enterprise Data Estate Wherever It Lives," https://www.databricks.com/blog/announcing-databricks-storage-ecosystem-governing-enterprise-data-estate-wherever-it-lives, published 2026-06-10; StorageNewsletter, https://www.storagenewsletter.com/2026/06/24/announcing-the-databricks-storage-ecosystem-governing-the-enterprise-data-estate-wherever-it-lives/, 2026-06-24; retrieved 2026-11-01.
[^everpure-os]: Everpure blog, "Everpure OpenSharing Connector," https://blog.everpuredata.com/products/everpure-opensharing-connector/, published 2026-06; retrieved 2026-11-01 (as cited in Ch 25). Vendor-stated; private preview from 2026-06-09 No GA announcement found in a search on 2026-12-03; Databricks' Storage Ecosystem announcement lists MinIO, not Everpure, as GA.
[^sf-s3compat]: Snowflake documentation, "Work with Amazon S3-compatible storage," https://docs.snowflake.com/en/user-guide/data-load-s3-compatible-storage, living document; retrieved 2026-11-01 (as cited in Ch 40). Vendor list is self-reported testing, not Snowflake certification.
[^pure-sf]: Blocks & Files, "Pure gets FlashBlade up close and cloud-adjacent co-lo personal with Snowflake," https://blocksandfiles.com/2022/05/11/pure-gets-flashblade-up-close-and-cloud-adjacent-co-lo-personal-with-snowflake/, published 2022-05-11; Snowflake blog, "Now in Private Preview: Using On-Premises Data in Place with Snowflake," https://www.snowflake.com/en/blog/external-tables-on-prem/, 2022-06; retrieved 2026-11-01 (as cited in Ch 40).
[^diskann]: S. Jayaram Subramanya, Devvrit, R. Kadekodi, R. Krishnaswamy, H. V. Simhadri, "DiskANN: Fast Accurate Billion-point Nearest Neighbor Search on a Single Node," NeurIPS 2019, https://papers.nips.cc/paper/2019/hash/09853c7fb1d3f8ee67a61b6bf4a7f8e6-Abstract.html, published 2019-12; retrieved 2026-11-01. Authors' benchmark.
[^milvus26]: Zilliz, "Milvus 2.6: Built for Scale, Designed to Reduce Costs," https://zilliz.com/news/milvus-2-6-built-for-scale-designed-to-reduce-costs, published 2025-06-12; BigDATAwire, "Zilliz Releases Milvus 2.6 with Tiered Storage and Int8 Compression to Cut Vector Search Costs," https://www.bigdatawire.com/this-just-in/zilliz-releases-milvus-2-6-with-tiered-storage-and-int8-compression-to-cut-vector-search-costs, published 2025-06; retrieved 2026-11-01. Storage-partner list (Cohesity, Pure Storage, MinIO, NetApp) per this coverage.
[^ep-ds]: Everpure via PR Newswire, "Everpure Unveils Data-Primacy Architecture for the AI Era," https://www.prnewswire.com/news-releases/everpure-unveils-data-primacy-architecture-for-the-ai-era-302803097.html, published 2026-06-17; Everpure newsroom, "Everpure Announces Data Stream," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-data-stream.html, published 2026-06-17; SiliconANGLE, https://siliconangle.com/2026/06/17/everpure-accelerates-ai-workloads-data-stream-unveils-data-primacy-architectural-vision/, 2026-06-17; retrieved 2026-11-01.
[^aidp]: StorageNewsletter, "NVIDIA GTC 2025: Pure Storage Integrates NVIDIA AI Data Platform into FlashBlade," https://www.storagenewsletter.com/2025/03/19/nvidia-gtc-2025-pure-storage-integrates-nvidia-ai-data-platform-into-flashblade/, published 2025-03-19; retrieved 2026-11-01.
[^kv-math]: Author's estimate (not vendor data): KV bytes per token = 2 (K and V) × 80 layers × 8 KV heads × 128 head dimension × 2 bytes (FP16) ≈ 327,680 bytes ≈ 0.33 MB, using published Llama-3-70B-style dimensions with grouped-query attention; × 1,000,000 tokens ≈ 328 GB. Consistent with the Ch 19 estimate. Computed 2026-11-01.
[^dynamo-kv]: NVIDIA, "Dynamo Distributed KV Cache Manager," https://docs.nvidia.com/dynamo/latest/architecture/kv_cache_manager.html, living document; retrieved 2026-11-01.
[^nvidia-cmx]: NVIDIA, "CMX context memory storage platform," https://www.nvidia.com/en-us/data-center/ai-storage/cmx/, living document; Blocks & Files, "Nvidia standardizes GPU cluster KV cache offload to NVMe SSDs," https://blocksandfiles.com/2026/01/06/nvidia-standardizes-gpu-cluster-kv-cache-offload-to-nvme-ssds/, published 2026-01-06; retrieved 2026-11-01. Partner list per trade coverage.
[^ep-kva]: Everpure blog, "Pure KVA integrates NVIDIA Dynamo for scalable, low-latency LLM inference," https://blog.everpuredata.com/news-events/pure-kva-integrates-nvidia-dynamo-for-scalable-low-latency-llm-inference/, and "Everpure KVA Meets FlashBlade//EXA," https://blog.everpuredata.com/purely-technical/everpure-kva-meets-flashblade-exa-enterprise-kv-caching-at-neocloud-scale/, published 2025–2026; retrieved 2026-11-01 (as cited in Ch 19). Vendor claims. Availability of PureKVA on FlashBlade in October 2026 is company-stated in Everpure's data-management release of 2026-09-30 (cited in this chapter's sources).
[^ep-cw]: Computer Weekly, "Everpure aims to bridge AI data gap with Universal Data Intelligence," https://www.computerweekly.com/news/366644438/Everpure-aims-to-bridge-AI-data-gap-with-Universal-Data-Intelligence, published 2026-06; retrieved 2026-11-01.
[^ep-tz]: Techzine, "Stop vectorizing garbage: inside Everpure's smart AI data pipeline," https://www.techzine.eu/blogs/infrastructure/144105/stop-vectorizing-garbage-inside-everpures-smart-ai-data-pipeline/, published 2026-06; retrieved 2026-11-01. Connector list is an integration list, not announced partnerships.
[^ep-oct]: HPCwire/AIwire, "Everpure enhances Data Intelligence to bolster customer AI projects," https://www.hpcwire.com/aiwire/2026/10/07/verpure-enhances-data-intelligence-to-bolster-customer-ai-projects/, published 2026-10-07; retrieved 2026-11-01 (trade press).
[^dspm-tuckins]: Rubrik, Form 10-K for fiscal 2025 (ended 2025-01-31), https://www.sec.gov/Archives/edgar/data/1943896/000194389625000012/rbrk-20250131.htm, filed 2025-03-20 (Laminar: acquired August 2023 for purchase consideration of $104.9M, of which $90.8M cash and the rest stock; a further $23.8M held back is expensed as service pay; GAAP); TechCrunch, https://techcrunch.com/2023/08/08/rubrik-laminar-cloud-security/, published 2023-08-08 (announcement); retrieved 2026-12-30.
[^securiti]: Veeam via Business Wire, "Veeam Completes Acquisition of Securiti AI to Create the Industry's First Trusted Data Platform for Accelerating Safe AI at Scale," https://www.businesswire.com/news/home/20251211040418/en/Veeam-Completes-Acquisition-of-Securiti-AI-to-Create-the-Industrys-First-Trusted-Data-Platform-for-Accelerating-Safe-AI-at-Scale, published 2025-12-11; retrieved 2026-11-01. $1.725B disclosed; announcement 2025-10-21 per `data/staging/ch39-ma_deals.csv`.
[^ep-cp]: Blocks & Files, "Everpure extends data and control planes for agentic AI," https://www.blocksandfiles.com/data-management/2026/06/17/everpure-extends-data-and-control-planes-for-agentic-ai/5257407, published 2026-06-17; TechTarget, "7 highlights from Pure Accelerate 2026," https://www.techtarget.com/it-infrastructure/opinion/7-highlights-from-Pure-Accelerate-2026, published 2026-06; retrieved 2026-11-01.
[^tk-bridge]: Samsung, "Samsung Develops Industry's First High Bandwidth Memory with AI Processing Power," https://news.samsung.com/global/samsung-develops-industrys-first-high-bandwidth-memory-with-ai-processing-power, published 2021-02-17; SK hynix, "SK hynix Develops PIM, Next-Generation AI Accelerator" (GDDR6-AiM), https://news.skhynix.com/sk-hynix-develops-pim-next-generation-ai-accelerator/, published 2022-02-16; Arm, "Driving the Custom Silicon Revolution with Arm Neoverse Compute Subsystems," https://newsroom.arm.com/news/arm-neoverse-subsystems, published 2023-08-28; Arm, "Arm expands compute platform to silicon products in historic company first," https://newsroom.arm.com/news/arm-agi-cpu-launch, published 2026-03-24; retrieved 2026-12-30. The views on slow adoption and on licensee conflict are the author's.
[^dell-aidp]: ITPro, "Dell Technologies just announced a major data platform overhaul – here's what customers can expect," https://itpro.com/infrastructure/dell-technologies-touts-major-data-platform-overhaul-with-nvidia-elastic-and-starburst-collaborations, published 2025-10; SiliconANGLE, https://siliconangle.com/2025/10/22/dell-unveils-ai-platform-unlock-enterprise-data-ai-era-dellaidataplatform/, published 2025-10-22; Blocks & Files, https://www.blocksandfiles.com/ai-ml/2025/10/22/dell-expands-ai-data-platform-with-search-analytics/1607930, published 2025-10-22; retrieved 2026-11-01. MCP server for the Data Analytics Engine planned for Feb 2026 and Data Search Engine for 1H 2026 (vendor-stated at announcement).
[^ep-10q]: Everpure, Inc., Form 10-Q for the quarter ended 2026-05-03, SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0001474432/000147443226000061/pstg-20260503.htm, published 2026-06; Cleary Gottlieb, "Everpure Completes Acquisition of 1touch," https://www.clearygottlieb.com/news-and-insights/news-listing/everpure-completes-acquisition-of-1touch, published 2026-05-11; retrieved 2026-11-01. $125.0M stated cash consideration, subject to adjustments and escrow; closed 2026-05-07.
[^tk-vast]: VAST Data press releases: "VAST Data Unveils the VAST Data Platform," https://www.vastdata.com/press-releases/vast-unveils-vast-data-platform, published 2023-08-01 (DataBase available at launch; DataEngine promised for 2024); "VAST Data Unveils the Operating System for the Thinking Machine," https://www.vastdata.com/press-releases/vast-data-unveils-ai-os-for-thinking-machines, published 2025-05-21; VAST DataEngine product page, https://www.vastdata.com/platform/dataengine, live page; retrieved 2026-12-30.
[^vast-ie]: VAST Data, "VAST Data Unveils VAST InsightEngine with NVIDIA," press release, https://www.vastdata.com/press-releases/vast-data-unveils-vast-insightengine-with-nvidia, published 2024-10-01; retrieved 2026-11-01.
[^vast-f]: AI Data Atlas dataset `data/private_funding.csv`, VAST Data Series F row ($1B at $30B post-money, company-stated, about half secondary), citing Quartz, https://qz.com/nvidia-vast-data-series-f-billion-valuation-042226, published 2026-04-22; retrieved 2026-11-01.
[^netapp-aide]: Blocks & Files, "NetApp disaggregates ONTAP storage and provides an AI Data Engine," https://blocksandfiles.com/2025/10/14/netapp-disaggregates-ontap-storage-and-provides-an-ai-data-engine/, published 2025-10-14; TechTarget, https://www.techtarget.com/searchstorage/news/366632757/NetApp-adds-AI-Data-Engine-expands-Nvidia-partnership, 2025-10; retrieved 2026-11-01.
[^datapelago]: NetApp press release, "NetApp Acquires DataPelago, Making Data AI-Ready at the Infrastructure Layer," https://www.netapp.com/en/newsroom/press-releases/news-rel-20260716-210092/, published 2026-07-16; retrieved 2026-11-01. Terms undisclosed.
[^tk-weka-ddn]: WEKA, "WEKA Introduces NeuralMesh," https://www.weka.io/company/weka-newsroom/press-releases/weka-introduces-neuralmesh/, published 2025-06-18; DDN Infinia product page, https://www.ddn.com/products/infinia/, live page; DDN, "DDN Unveils Infinia 2.4 at RAISE," https://www.ddn.com/press-releases/ddn-unveils-infinia-2-4-at-raise-establishing-the-foundation-layer-for-production-ai-inference-economics-and-sovereign-ai-factories/, published 2026-07-07; retrieved 2026-12-30. Vendor claims.
[^hammerspace-b]: NAND Research, "Research note: Hammerspace $100M Series B to accelerate AI infrastructure growth," https://nand-research.com/research-note-hammerspace-100m-series-b-to-accelerate-ai-infrastructure-growth/, published 2025-04; retrieved 2026-11-01. Valuation "over $500M", company-stated.
[^tk-hammerspace]: Hammerspace product page (global namespace across existing NAS, object and cloud storage; automated placement; pNFS, NFS, SMB and S3 access; Data Intelligence), https://hammerspace.com/software/, live page; Futurum Group, "Hammerspace Unveils Hyperscale NAS Addressing the AI/HPC Workloads," https://futurumgroup.com/insights/hammerspace-unveils-hyperscale-nas-addressing-the-ai-hpc-workloads/, published 2024-02-22 (pNFS with Flex Files and a standard Linux client over existing NAS); retrieved 2026-12-30.
[^cohesity]: Cohesity press release on completing the Veritas data-protection combination, https://www.cohesity.com/press/, published 2024-12-10; retrieved 2026-11-01 (per `data/ma_deals.csv`; combined-company valuation >$7B is not a deal price).
[^tk-backup-ai]: Rubrik, "Rubrik Unlocks AI on Unstructured Data" (Annapurna), https://www.rubrik.com/company/newsroom/press-releases/26/rubrik-unlocks-unstructured-data, published 2026-06-09; SiliconANGLE (Annapurna's first launch, on Amazon Bedrock), https://siliconangle.com/2024/12/03/rubrik-expands-cybersecurity-ai-solutions-new-aws-amazon-bedrock-capabilities/, published 2024-12-03; Cohesity, "Cohesity Gaia is available now," https://www.cohesity.com/blogs/cohesity-gaia-is-available-now/, published 2024-03-15; Cohesity Maestro release (Gaia support for MCP), https://www.cohesity.com/newsroom/press/cohesity-maestro-data-protection-recovery-and-security-intelligence/, published 2026-06-16; Cohesity–Cyera DSPM release, https://www.cohesity.com/newsroom/press/cohesity-expands-data-security-portfolio-with-cyera-dspm/, published 2026-03-10; retrieved 2026-12-30. Vendor claims.
[^ep-edc]: Blocks & Files, "Pure Storage Enterprise Data Cloud," https://blocksandfiles.com/2025/06/18/pure-storage-enterprise-data-cloud/, published 2025-06-18; IT Brief UK, "Pure Storage unveils Enterprise Data Cloud…," https://itbrief.co.uk/story/pure-storage-unveils-enterprise-data-cloud-flash-upgrades, 2025-06; retrieved 2026-11-01.
[^ma-csv]: AI Data Atlas dataset `data/ma_deals.csv`, rows for EMC–Greenplum (2010-07-06), Hitachi Data Systems–Pentaho (2015-02-10), HPE–MapR (2019-08-05), Pure Storage–Portworx (announced 2020-09-16; ~$370M cash per Pure Storage's announcement; settled pre-2025 public record, reviewer-resolved 2026-11-01), Rubrik–Laminar, Databricks–Tabular (~$2B press-reported, TechCrunch 2024-08) and SAP–Dremio; per-row sources listed in the CSV (e.g., EMC press release https://corporate.delltechnologies.com/en-us/newsroom/announcements/2010/07/20100706-01.htm); retrieved 2026-11-01.
[^varonis-8k]: Varonis Systems, Inc., Form 8-K Exhibit 99.1, SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0001361113/000121390026109901/ea030861001ex99-1.htm, published 2026-10-15; retrieved 2026-11-01. $49.75/share cash; at signing, close was expected in 1H 2027.
[^ep-q2]: Everpure, "Everpure Announces Second Quarter Fiscal 2027 Financial Results," https://investor.everpuredata.com/news-and-events/press-releases/press-release-details/2026/Everpure-Announces-Second-Quarter-Fiscal-2027-Financial-Results/default.aspx, published 2026-08-26; retrieved 2026-11-01 (values per `data/company_financials.csv`). Q2 FY2027 = May–Aug 2 2026. Product gross margin 66.2%, at the low end of the company's 65–70% long-term range (per `meta/verified-facts.md` item 20). Subscription-services share (~42%) is our estimate: $499M ÷ ~$1.19B.
[^ep-q4]: Everpure, Q4 FY2026 earnings press release (8-K Ex. 99.1), https://www.sec.gov/Archives/edgar/data/1474432/000147443226000015/pstg-ex991q4fy2026.htm, published 2026-02-25; retrieved 2026-11-01. FY2026 revenue >$3.6B (+16%), subscription ARR $1.924B, RPO $3.7B, FCF $616M (non-GAAP); Q4 subscription services $440M of ~$1.1B revenue (~40%, our estimate).
[^ep-comps]: AI Data Atlas dataset `data/public_comps.csv`, Everpure row: market cap $37.19B, EV $36.31B, NTM revenue $5.205B (FY2027 guide midpoint), EV/NTM ~7.0x, as of 2026-12-02, from https://stockanalysis.com/stocks/p/statistics/; retrieved 2026-12-03. Previous edition: $43.79B, $43.01B, ~8.5x as of 2026-10-01. 1touch ratio: $125.0M ÷ $37.19B ≈ 0.3% (estimate).
[^ep-q3]: Everpure, Form 8-K Ex. 99.1, "Everpure Announces Third Quarter Fiscal 2027 Financial Results," https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm, published 2026-11-18; retrieved 2026-12-03 (per `meta/verified-facts.md` item 25 and `meta/refresh-2026-12/r1-public-findings.md`). Q3 FY2027 = quarter ended 2026-11-01. Revenue $1,459.8M (+51%), product $947.8M (+77%), subscription services $512.0M (+19%), GAAP; subscription ARR $2.2B (company-stated KPI); RPO $4.2B (+44%); gross margin 68.0% GAAP / 69.2% non-GAAP (non-GAAP product 67.3%); non-GAAP operating income $345.0M (23.6%); FCF $264.8M (non-GAAP); FY2027 guidance $5.20–5.21B revenue and $1.08–1.09B non-GAAP operating income; second top-five hyperscaler design win secured; MLPerf Storage v3.0 ranking company-stated. Mid-2027 shipment timing is from the call (press-reported transcript). Subscription share ≈ $512.0M ÷ $1,459.8M ≈ 35% (estimate).
[^ep-dm]: Everpure press release, "Everpure Announces New Data Management Capabilities for Production AI at Scale," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-new-data-management-capabilities-for-production-ai.html (also PR Newswire, https://www.prnewswire.com/news-releases/everpure-announces-new-data-management-capabilities-for-production-ai-at-scale-302893569.html), published 2026-09-30; retrieved 2026-12-03 (via `meta/refresh-2026-12/r4-product-findings.md`). Availability in October 2026 and the "up to 20x" TTFT figure are company-stated vendor claims.
[^s3t-2026]: AWS What's New, "Amazon S3 Tables now support writing rows directly into Apache Iceberg tables at up to 80% lower cost," https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/, published 2026-11-29; AWS What's New, managed Hive-to-Iceberg migration, https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-managed-migration-hive-to-iceberg/, published 2026-11-04; AWS What's New, Iceberg V3 data types, https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-s3-tables-iceberg-v3-data-types/, published 2026-09-30; retrieved 2026-12-03. Cost claim is AWS's.
[^athena-duckdb]: Amazon, "2026 AWS re:Invent News Briefing," https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates, published 2026-11-30 (live-updated); GeekWire, https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/, published 2026-12-01; retrieved 2026-12-03. Public preview.
[^netapp-peak]: NetApp press release, https://www.netapp.com/newsroom/press-releases/news-rel-20260925-520072/, published 2026-09-25; HPCwire/BigDATAwire, "NetApp Completes Acquisition of PEAK:AIO," https://www.hpcwire.com/bigdatawire/this-just-in/netapp-completes-acquisition-of-peakaio/, published 2026-11-02; retrieved 2026-12-03. Terms undisclosed.
[^netapp-q2]: NetApp, Form 8-K Ex. 99.1 (Q2 FY2027 results, quarter ended 2026-10-30), https://www.sec.gov/Archives/edgar/data/0001002047/000119312526483686/ntap-ex99_1.htm, published 2026-12-01; retrieved 2026-12-03. Revenue $2.30B (+35%, GAAP); NetApp Novus launched for GPU-heavy AI infrastructure providers (company-stated).
[^varonis-proxy]: Varonis Systems, definitive proxy statement (DEFM14A), https://www.sec.gov/Archives/edgar/data/1361113/000121390026120640/ea0310652-03.htm, published 2026-11-16; retrieved 2026-12-03. Special meeting 2026-12-22. Closed 2026-12-28: Proofpoint press release, https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-completes-acquisition-varonis, published 2026-12-28; stockholder approval on 2026-12-22: Varonis Form 8-K, https://www.sec.gov/Archives/edgar/data/1361113/000121390026131948/ea0316198-8k_varonis.htm; retrieved 2026-12-30.
[^sap-h1]: SAP SE, Half-Year Report 2026, Form 6-K Ex. 99.2, https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm, published 2026-07-23; retrieved 2026-12-03. Dremio cash consideration ≈ €0.5B (IFRS, preliminary); USD ≈ $590M at the ECB rate of 1.1770 (2026-05-07) is an estimate.
[^crwd-zs]: CrowdStrike and Zscaler joint press release, Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001535527/000110465926130785/tm2630454d1_ex99-1.htm, published 2026-11-23; retrieved 2026-12-03 (per `meta/verified-facts.md` item 23). All-stock; ~$43.9B enterprise value at CrowdStrike's 2026-11-20 close; pending.
