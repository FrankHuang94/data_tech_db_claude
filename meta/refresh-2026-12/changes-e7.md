# December 2026 refresh: change log for editor e7

Scope: Part 0 (0.1, 0.2, new 0.3, `docs/index.md`, market-map SVG) and Part 7 (Ch 46–50). All changed chapters now read "Last verified: 2026-12-03". QA after every chapter: `qa_report.py` OK, `lint_mermaid.sh` 0 failures, `check_links.py` 0 broken (whole repo: 4,707 links, 0 broken).

## ch00-3-whats-new.md (NEW, 0.3 What's New: December 2026 Refresh)
- New chapter, 2,111 prose words, 7 visuals: a Mermaid timeline of Nov 2026 events, a before/after numbers table (Nov 1 vs Dec 3, 15 rows with labels), a deal-status flowchart, the regenerated comps scatter, private-marks and top-deals charts, and a corrections table.
- Sections: TL;DR, Why this matters, Market and results, Private markets, M&A and deal status, Products and platforms, Everpure, Corrections to the November edition, What did not change, Key terms, Sources (56 footnotes).
- Every item links to the chapter that covers it. Two new VERIFY markers: Eon Series E terms; AWS–DuckLabs exact closing date.

## ch00-1-how-to-use.md
- TL;DR and Limitations: the first edition was as of 2026-11-01, and the refresh moves changed chapters to 2026-12-03; added a pointer to 0.3.
- Label-table examples moved to Snowflake Q3 FY2027 ($1,681.7M product revenue; 16.6% non-GAAP vs −12.9% GAAP operating margin; 16.6x EV/NTM).
- Multiple worked example: 16.9x → 16.6x (2026-12-02, pre-results close). Added the Databricks talks (~$225–232B, press-reported, ≈32–33x run-rate, estimate).
- Dataset counts: 110 → 117 rounds; 146 → 174 deals (171 from 2010 to November 2026; counts exclude one duplicate Vertica row; re-check after the final merge).
- Learning-path flowchart, path table and Parts mindmap gain a "returning reader → 0.3" route.
- The research-method limitation now notes that the refresh fetched primary pages (SEC exhibits).

## ch00-2-market-map.md
- TL;DR: Snowflake market cap $107.88B → $105.30B; Databricks talks; DuckLabs now owned by AWS; Firebolt → MongoDB and Xata → ClickHouse; Mercor $20B added to the private winners; Dremio ~€0.5B.
- Layer table refreshed to the 2026-12-02 close: Amazon, Microsoft, Alphabet, Everpure $37.19B, NetApp $32.75B, Oracle, MongoDB $21.81B, Snowflake 16.6x, Teradata $3.24B, Palantir, SAP, Salesforce, ServiceNow and Workday.
- Layer table rows added or changed: Zscaler → CrowdStrike (pending); Varonis holder vote on 2026-12-22; Supabase $10.65B dropped (Oct extension disclosed no valuation); Cyera now company-stated; Arize → Dynatrace; Chroma → Replit; Mercor; Dagster → Prefect completed; Azure HorizonDB and Athena added.
- Layer-by-layer text: NetApp–PEAK:AIO, CrowdStrike–Zscaler, Xata, HorizonDB GA, Athena on DuckDB, Firebolt, Teradata −4%, Chroma Cloud shutdown, Arize, Mercor, and late-2026 ontology launches (Snowflake, Databricks, Google).
- Numbers-that-matter table refreshed:
  - Snowflake Q3 FY2027 (45%, NRR 129%, 906 customers above $1M, guide $6,232M, 16.6x).
  - MongoDB Q3 ($781.7M, +24%).
  - Salesforce segment $3.70B.
  - Largest deals now include CrowdStrike–Zscaler and PANW–Applied Compute.
  - Everpure Q3 (+51%, guide $5.20–5.21B, $37.19B, ~7.0x).
- Figure 0.2.1 alt text and caption reflect the new SVG labels; the value-migration diagram adds Xata.

## docs/assets/diagrams/ch00-market-map.svg
- Title and desc now "as of 2026-12-03". New chips: Zscaler → CrowdStrike (pending), Xata → ClickHouse, Firebolt → MongoDB, Chroma → Replit, Arize → Dynatrace.
- DuckLabs → AWS and Dagster → Prefect drop "(agreed)" and "(pending)". Legend: "pending = not yet closed". The file is still well-formed XML and was checked visually by headless render.

## docs/index.md
- Part 0 is now three chapters, with a link to 0.3 and a "returning reader" path. The as-of statement covers both editions. Market data is the 2026-12-02 close, and the research-method note mentions the refresh.

## ch46-talking-with-data-people.md
- Snowflake NRR 126% → 129% (Q3 FY2027). New: Databricks talks as an example of fast-moving marks; Everpure's Q3 release calls the company a storage and data management platform.
- Founder section and lock-in question: Chroma Cloud's 60-day shutdown and MongoDB–Firebolt (below the 2022 valuation, press-reported) added as precedents.
- "How to describe Everpure": native MCP access in Data Intelligence (2026-09-30) and "Modern Data Software" growth vector (Analyst Meeting, 2026-09-23).

## ch47-diligence-checklist.md
- Feature-absorption paragraph: SAP–Dremio ~€0.5B, AWS–DuckLabs completed plus Athena on DuckDB, Snowflake–Natoma closed at $128.3M (was ~$110M "agreed"). New point-tool exit precedents: Chroma/Replit, Apple–Ascend.io, MongoDB–Firebolt.
- KPI table and unit-economics text moved to Snowflake Q3 FY2027: NRR 129%; product GM 69.2% GAAP / 72.6% non-GAAP (FY guide 73.5%); Rule of 40 ~66 (keeps ~58 on Q2); RPO $9.57B, ~55% current.
- Legal: EU Digital Omnibus Council mandate (2026-10-21) noted; GDPR applies as written. Integration fit: NetApp–PEAK:AIO added as a metadata precedent.
- VERIFY resolved: the [^scale] date is 2020-09-11 (Dale Chang, Scale VP; fetched).

## ch48-question-bank.md
- Q107 NRR 126% → 129% (Q3 FY2027). Q112 and the "Snowflake is profitable" row now use Q3 margins (16.6% / −12.9%).
- Q118: Databricks talks are press-reported and are not a price. Q55: CrowdStrike–Zscaler and Proofpoint–Varonis cited as security consolidation. Q65: Chroma Cloud shutdown. Q147: OSI → Apache Ossie.
- The question count stays at 154, so the tags, generated matrix and chart are unchanged.

## ch49-explain-in-30-seconds.md
- Entry 33: Varonis holder vote on 2026-12-22. Entry 39: Chroma → Replit. Entry 46: MCP 2026-07-28 stateless revision.
- Entry 54: NRR 129%. Entry 55: RPO $9.57B (+21%, ~55% current). Entry 57: Rule of 40 Snowflake ~66, Palantir 158 (Q3). Entry 58: 16.6x / ~51x, 2026-12-02; dropped the stale ~70x TTM.
- Entry 62: Databricks talks added. Entry 63: Snowflake Q3 $1.68B, +45%, guide $6,232M. Entry 67: DuckLabs completed, Athena on DuckDB. Entry 70: Palantir 96%, ~51x. Entry 71: Everpure Q3 +51%.
- "Numbers worth carrying" table refreshed.

## ch50-self-test-cheat-sheets.md
- TL;DR: Snowflake $1.68B (+45%) and EV $106.66B; Everpure ~7.0x (from ~8.5x).
- New Figure 50.2a "refresh map" lists every card whose answer changed. New Figure 50.15a compares Everpure Q2 and Q3 FY2027. The card count stays at 253.
- Cards updated, by topic:
  - Lakehouse and pipelines: Q52 (Dremio price), Q75 (Dagster completed).
  - AI data: Q107 (Chroma), Q118 (Mercor $20B), Q126 (Nscale S-1 value; Arize, Fiddler), Q131 (Xata).
  - Databricks and Snowflake: Q142 (Databricks talks), Q148 and Q150–Q152 (Snowflake Q3), Q155 (CFO Floering), Q156 (16.6x).
  - Other companies: Q162 and Q163 (MongoDB Q3, interim CEO, Firebolt), Q165 and Q168 (Xata), Q169 (DuckLabs completed, Athena), Q170 (Dremio ~€0.5B), Q171 (Teradata −4%, Palantir ~51x), Q175 (Chroma), Q177 (Cyera company-stated, Oasis), Q178 (vote 2026-12-22), Q180 (Salesforce segment), Q183 (data.world closed; Pyramid).
  - Valuation and margins: Q187, Q189–Q192, Q194 (regression 0.12x, R² 0.30, n = 23), Q195, Q199 (0.39x), Q200 ($115–220B range), Q204.
  - M&A and Everpure: Q214 (171 deals, 52%/39%, median $800M, 82 in 2025–26; recompute after the final merge), Q218 (CrowdStrike–Zscaler now largest), Q219 (~$1.87B / ~$2.36B), Q224, Q233, Q236, Q241, Q242 (Q3, guide, FY2028 outlook), Q245, Q249 (PureKVA), Q253 (subscription share ~35%).
- Figure 50.10 rows and Figure 50.11 chart refreshed (Snowflake 16.6x, Datadog 14.1x, Rubrik 12.1x, Everpure 7.0x, MongoDB 6.4x, Oracle 5.2x, NetApp 3.5x, Teradata 1.7x). Figure 50.12 timeline adds MongoDB–Firebolt and CrowdStrike–Zscaler. Figure 50.13 adds SAP–Dremio and CrowdStrike–Zscaler.
- Market-map poster note: DuckLabs now owned by AWS; Firebolt in MongoDB; Chroma into Replit.
- Deal poster still has 25 deals: Streamlit swapped for CrowdStrike–Zscaler. Dremio value, DuckLabs completion and Varonis vote updated, and a fourth lesson added (security platforms set the top of the price range).
- Databricks vs. Snowflake one-pager refreshed to Q3 FY2027 and 2026-12-02 market data, plus:
  - Databricks talks.
  - Agent layer: Genie Ontology GA; Snowflake Business Ontology preview; Natoma closed.
  - Snowflake channel: OCI first-party plan.
  - M&A sums ~$1.87B / ~$2.36B.
- VERIFY resolved (Q240 and one-pager): Snowflake's S3-compatible vendor list still names "PureStorage" (fetched 2026-12-03).

## Cross-chapter late update
- MongoDB–Firebolt now carries its value from the CSV (e4 correction, confirmed by search of MongoDB's 10-Q): about $164M in cash, net of about $85M of cash acquired, disclosed, closed 2026-11-16. Changed in 0.2, 0.3, Ch 46, Ch 47 and Ch 50, where it had read "terms undisclosed" or "reportedly below the 2022 valuation".

## Staged outputs
- `data/staging/e7-private_funding.csv`: Cyera 2026-06-10 basis changed from press-reported to company-stated (already merged). `data/staging/e7-ma_deals-duplicate.csv` flags a duplicate Rocket Software–Vertica row (2026-02-02) for deletion; dataset counts in 0.1, 0.3 and Ch 50 exclude it. `data/staging/e7-ch36_rule_of_40.csv`: Snowflake Q3 FY2027 row (43 + 23 = 66).
- `meta/staging/e7-glossary.md` (6 terms), `meta/staging/e7-open-questions.md` (2 new, 2 resolved, 1 resolvable, 1 note), `meta/staging/e7-decisions.md` (7 decisions).
