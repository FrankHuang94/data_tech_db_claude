# December 2026 refresh — change log, editor e5

Chapters: ch38–ch41 (Part 5), ch42–ch45 (Part 6). All set to **Last verified: 2026-12-03**. QA: all eight files "OK" in `scripts/qa_report.py`, 0 Mermaid failures and 0 broken links. VERIFY markers went from 61 to 47 (14 resolved, none added).

## ch39 — M&A history (priority)
- Dataset statistics recomputed with pandas on the merged CSV: 168 deals (2007 to Nov 2026). 52% have a value and 40% a disclosed one; median $883M valued / $1.08B disclosed; 76 deals in 2025–26, 45% with a value.
- New "autumn 2026 burst" section: 12 deals announced 2026-10-15 to 12-03, ~$55B of known value. Covers CrowdStrike–Zscaler (~$43.9B EV, all-stock, pending), CrowdStrike–Fiddler ($400.0M) and –Dreadnode ($77.2M, closed), PANW–Applied Compute ($4.5B), MongoDB–Firebolt, ClickHouse–Xata, Replit–Chroma (Chroma Cloud shut), Apple–Ascend.io, Cribl–Tero and Elastic–HoneyHive.
- New box: "A pattern forming: security platforms buy the AI-agent stack". Applied Compute is priced at ~45x its stated run-rate (estimate). CrowdStrike and PANW committed ~$48.9B in six weeks.
- Status updates: AWS–DuckLabs closed (AWS News Blog 2026-08-31), resolving the VERIFY; Prefect–Dagster completed; ServiceNow–data.world closed Q3 2025; Snowflake–Natoma closed at $128.3M (10-Q); Nscale–Anyscale $1.65B now disclosed in the S-1 and tied to Nscale's IPO; Proofpoint–Varonis vote set for 2026-12-22.
- SAP deal values added from SAP's half-year report: Dremio ~€0.5B, Reltio €1,076M, Prior Labs ~€0.4B.
- Athena rebuilt on DuckDB (preview 2026-12-01) added as evidence for pattern 6.
- Master table renamed "33 deals that mattered most". It adds MongoDB–Firebolt, PANW–Applied Compute and CrowdStrike–Zscaler and updates the Dremio, DuckLabs, Varonis and Informatica rows.
- Pattern table, acquirer-archetype diagram (security platforms → AI teams), Who's who (new observability-buyer bullet), Numbers table and "Don't say" updated.
- Largest deal in the file is now CrowdStrike–Zscaler (pending); the largest closed deal is still IBM–Red Hat.
- Everpure lens: Q3 FY2027 release ("storage and data management platform"; $125.3M nine-month acquisition cash) and the analyst-day capital priorities (strategic M&A), framed as public info only.
- Charts regenerated (`make_charts.py ch39` and `core_ma`). Chart scripts were updated to map the new CSV categories (AI security, ML platform, AI/LLM observability, analytics/BI, orchestration and others), show integer year ticks, use a 2007–2026 title and a 2026-12-03 source note. All four captions and alt texts were rewritten to match.

## ch40 — GTM and partnerships
- New subsection and table (Figure 40.3), "Reciprocal commitments". It covers Snowflake–AWS ($6B over 5 years; >$3B annual and >$8.6B lifetime Marketplace TCV), Snowflake–Azure (multi-billion, ~5 years, Dec 2026), Snowflake on OCI (first-party, planned), ClickHouse–AWS (>$1.5B five-year framework) and Azure Databricks native OneLake storage GA.
- TL;DR, timeline, Numbers table and "Don't say" updated with the Snowflake Q3 FY2027 partnership disclosures.
- Everpure: no new Databricks, Snowflake or NVIDIA partnership found for Oct–Nov 2026; the OpenSharing connector is still in private preview (search 2026-12-03).
- Added the second top-five hyperscaler design win (supplier relationship) and MLPerf Storage v3.0 results as partnership currency, plus a fifth storage-bridge option.
- Figures renumbered 40.1–40.10.

## ch43 — Modern data stack
- Consolidation additions: Prefect–Dagster completed; Apple–Ascend.io licence-and-hire with wind-down; MongoDB–Firebolt (below its 2022 $1.4B mark, press-reported); Collibra–trail ML; Cribl–Tero. Added as new Act 4 item 4 and in the TL;DR.
- Survivor table: Dagster now "Acquired" and a new Ascend.io row (23 names, 7 independent). Timeline updated.
- Open Semantic Interchange is now Apache Ossie (incubating, 2026-07-10).
- The Prefect closing VERIFY is resolved (date not published).

## ch44 — Future trends
- New TL;DR bullet: "What changed in the December 2026 update". Likelihood labels were rechecked and none changed.
- T7 keeps Medium–High with a stated reason.
- T1: Snowflake managed MCP has been GA since 2025-11-04, while Databricks managed MCP is in public preview and its Genie One MCP server went GA. This resolves the VERIFY. AgentCore and Salesforce AWU usage data added.
- T2: Azure HorizonDB GA, Fabric HorizonDB preview, MongoDB–Firebolt, ClickHouse–Xata and Athena on DuckDB.
- T3: Unity Catalog ↔ Google two-way federation; SAP BDC universal catalog built on Polaris.
- T7: Genie Ontology GA 2026-11-11 (resolves the VERIFY), Snowflake Business Ontology (private preview), Google semantic models GA and Apache Ossie. Palantir now 50.7x EV/NTM; Cyera $12B is now company-stated.
- T8: CrowdStrike–Zscaler; Databricks talks at ~$225B (WSJ) and ~$232B with TPG (Bloomberg), both press-reported (the $190B closed mark is kept); Ghodsi's IPO comments; Snowflake Q3 FY2027 +45% and NRR 129%; Snowflake 16.6x. Scenario-table valuation ranges were raised and the probabilities left unchanged.
- T9: Snowflake's product gross-margin guide cut to 73.5% because of AI workloads; Salesforce stopped disclosing Agentforce ARR.
- T10: S3 Tables PutRows; Kafka 4.3 without diskless topics as counter-evidence; PureKVA available Oct 2026 (resolves the KVA VERIFY).
- SAP–Dremio closing date resolved (2026-07-06). The timeline and Numbers table were updated.

## ch45 — Storage moving up the stack
- Everpure Q3 FY2027: revenue $1,459.8M (+51%); product $947.8M (+77%); subscription services $512.0M (+19%); subscription ARR $2.2B; RPO $4.2B; GM 68.0% GAAP / 69.2% non-GAAP; non-GAAP operating margin 23.6%; FCF $264.8M; FY2027 guide $5.20–5.21B and $1.08–1.09B. Market cap $37.19B, EV/NTM ~7.0x, against NetApp 3.5x and Rubrik 12.1x (2026-12-02).
- New subsection and table (Figure 45.2) on the four growth vectors, mapped to the stack layers. It also gives the FY2028 preliminary outlook ($7.0–7.3B; $1.7–1.9B; 24–26% non-GAAP margin per the deck), ~20% new-vector revenue by FY2030 and the ARR/RPO 3-year targets.
- $22B Modern Data Software TAM confirmed on the analyst-day deck (resolves the VERIFY). It is a calendar-2030 figure (worldwide ex-China, product revenue basis), and 2026 was $9B.
- PureKVA on FlashBlade (available Oct 2026, up to 20x TTFT vendor claim), the Data Intelligence native MCP and file intelligence (2026-09-30 release), MLPerf Storage v3.0, and the second hyperscaler design win secured.
- S3 Tables 2026 launches (PutRows, V3 types, Hive migration) and Athena on DuckDB raise the on-prem S3 bar. The OpenSharing connector still has no GA (the status VERIFY is resolved as "no GA found").
- Peers and precedents: NetApp–PEAK:AIO (completed), NetApp Novus, SAP–Dremio ~€0.5B, Proofpoint–Varonis vote 2026-12-22 and CrowdStrike–Zscaler.
- KPI table, Numbers table, playbook (new PM question) and "Don't say" (FY2028 outlook ≠ guidance) updated. Figures renumbered 45.1–45.9.

## ch38 — Open-source strategy (light)
- Multiples refreshed to 2026-12-02: open-source-origin 3.8–6.9x against proprietary 14.1–16.6x. The xychart (Figure 38.7) was redrawn. On the refreshed regression, growth explains ~2 of the ~10-turn Snowflake–MongoDB spread.
- Gross margins moved to the latest quarters: MongoDB 74.6% non-GAAP, Snowflake 72.6% (AI-workload dilution).
- Added Apache Ossie (ASF table and timeline), AAIF at 305 members with MongoDB as a Gold member, AWS–DuckLabs closed with Athena on DuckDB, and Replit–Chroma (hosted service shut, OSS kept).

## ch41 — Market sizing (light)
- Everpure TAM confirmed on the deck: $108B → $207B and segments, on a calendar-year basis (not fiscal); the deck VERIFY is resolved. The text, table, storage bridge and footnote were corrected.
- The chart note was changed to calendar years and the chart regenerated. CSV corrections are staged in `data/staging/e5-ch41_market_sizes_additions.csv` (the merge script does not handle this file, so it needs a manual merge).

## ch42 — History of databases (light)
- Era 9 gains Replit–Chroma (the first vector-DB cohort exit) and MongoDB–Firebolt and ClickHouse–Xata (OLTP/OLAP merging through M&A).
- Market data refreshed to 2026-12-02: Oracle $334.19B, Teradata $3.24B / $2.90B (Q3 −4%) and Snowflake $105.30B. The Databricks row notes the ~$232B talks.

## Staged files
- `meta/staging/e5-glossary.md`: 6 terms (agent observability, agentic work unit, design win, reciprocal cloud commitment, termination fee, time to first token).
- `data/staging/e5-ch41_market_sizes_additions.csv`: 5 CORRECTION rows (Everpure TAM rows, calendar basis, deck source).
- `scripts/charts/core_ma.py`, `ch39_deals_by_category.py` and `ch41_market_sizes.py`: category maps, ticks and source notes updated; charts regenerated.
