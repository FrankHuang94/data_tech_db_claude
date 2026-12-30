# PROGRESS

> Memory file for the autonomous build. After any context compaction: re-read `CLAUDE.md` and this file, then continue with the next unfinished item.

## ✅ Source check of all [VERIFY] claims (2026-12-30)

**Status: complete.** All 344 markers in the chapters were checked against sources that were opened, not read from search snippets.

| Verdict | Claims |
|---|---|
| Confirmed | 110 |
| Corrected | 78 |
| Missing detail filled in | 121 |
| Press-reported only, labelled so | 13 |
| Not disclosed, stated so | 16 |
| Removed | 2 |
| Still open | 4 |

- **Evidence:** `meta/verify-2026-12/results.csv` (finding, source URL, short quote, publisher, date per claim). Every quote was matched by script against the page. Rules: `meta/verify-2026-12/brief.md`.
- **Limits:** sites that refuse automated readers (Gartner, snowflake.com, Business Wire and others) were respected; the fact was taken from an open source or left open.
- **Newer facts carried through both languages:** Databricks $236B / >$8B run-rate (2026-12-16), Proofpoint–Varonis closed (2026-12-28), Oracle Q2 FY2027 (2026-12-14). Market prices still date from 2026-12-02.
- **Chinese PDFs:** both rebuilt. `scripts/zh_build_pdf.py` now draws diagrams four at a time, reuses unchanged ones with `--keep`, and finds chapter pages with `pdftotext`: about 2 minutes instead of more than 40.
- **Deal file:** four closed deals added (178 rows); medians recomputed.
- **Not covered:** 89 rows in `data/*.csv` still carry a marker (list in `meta/open-questions.md`).

## 📗 English executive overview (2026-12-30)

`AI-Data-Atlas-executive-overview.pdf`: the Chinese overview in English, 68 A4 pages with the same page ids, page numbers, 15 pictures, 12 charts and 10 diagrams.

- **Source:** `executive-overview/*.md` (same nine files and `=== id` blocks as the Chinese source); pictures in `executive-overview/pictures/`, redrawn on every build.
- **One drawing code, two languages:** `scripts/exec_overview_en.py` maps every Chinese label in the pictures, charts and diagrams to English; a label without an entry stops the build. Shapes and computed numbers are identical in both editions.
- **Build:** `python3 scripts/build_exec_overview.py --fonts <@fontsource folder>` (Source Serif 4, Source Sans 3). It fails if page ids or order differ from the Chinese edition or if any page overflows.
- **Checks:** every number compared with the Chinese edition page by page; tables, lists, boxes, figures and links counted per page; all pages viewed; three independent bilingual reads against the Chinese text.
- **Errors in the original found on the way, fixed in both editions:** Snowflake's two-quarter RPO dip was called seasonal, but in each of the two prior years it fell for one quarter only (SEC XBRL data); its remaining contract term is now compared year on year (2.5 to 2.4 years, 48% to 55% due within 12 months); SBC is 25% of Q3 FY2027 revenue, not 26%; the tests for trends T4, T5 and T8 now match Ch 44; the C3.ai effect on the comps regression; the 2025-26 vector database rounds; several statements that hold only under a condition (three copies, no overlapping files, vector plus neighbor IDs over 4 KB). The chapters of the full atlas already had these right.

## 📘 Chinese executive overview (2026-12-29)

`Chinese translation/AI-Data-Atlas-zh-executive-overview.pdf`: 68 A4 pages (55 text pages plus 13 illustrated 图解 pages added 2026-12-30), one topic per page, written for fast learning (not an excerpt of the 1,021-page book). Text facts are the atlas's own, as of 2026-12-03; the 图解 pages were drawn from primary sources opened on 2026-12-30.

- **Source:** `Chinese translation/executive-overview/*.md` (one `=== id` block per printed page).
- **Charts and diagrams:** `scripts/zh_exec_overview_charts.py` (drawn from `data/*.csv`) and `scripts/zh_exec_overview_diagrams.py`, both with Chinese labels.
- **Illustrated pages:** 15 drawings from `scripts/zh_exec_overview_pictures.py` (needs `shapely`; run it first if a drawing changes). Positions and numbers come from small models in that file. Findings: `meta/reviews/exec-overview-pictures.md`.
- **Rebuild:** `python3 scripts/zh_build_exec_overview.py --fonts <node_modules/@fontsource>` (needs `@fontsource/noto-serif-sc` and `noto-sans-sc`). The build fails if any page overflows.
- **After a data refresh:** charts follow the CSVs, but figures in the page text must be edited by hand.

## 🔄 December 2026 refresh (2026-12-03)

**Status: complete.** The atlas moved from facts as of 2026-11-01 to **facts as of 2026-12-03**.

| Item | 2026-11-01 edition | 2026-12-03 refresh |
|---|---|---|
| Chapters | 52 | **53** (new [0.3 What's New](docs/00-start-here/ch00-3-whats-new.md)) |
| Prose words | 208,622 | **233,130** |
| Visuals | 484 | **502** (196 Mermaid, 0 render failures) |
| Open `[VERIFY]` markers | 447 | **344** (≈100 resolved by live search) |
| M&A deals / funding rounds / comps / financial rows | 146 / 110 / 26 / 192 | **174 / 117 / 26 / 310** |
| Glossary terms | 712 | **747** |
| Internal links (English / Chinese) | 0 broken | **0 broken** (4,756 / 4,757) |

**How it was done:** four research sweeps (public results & market data, private markets, M&A and deal status, products/events/Everpure) → `meta/refresh-2026-12/*-findings.md` and staged CSV rows → merged into `data/` → seven chapter editors updated every affected chapter (Last verified 2026-12-03) and resolved `[VERIFY]` items → deal statistics reconciled to the final 174-row dataset → the integrator live-verified the biggest new facts (`meta/verified-facts.md` #23–26: CrowdStrike–Zscaler ≈$43.9B; MongoDB–Firebolt; Everpure Q3 FY2027 +51% and FY2027 guide $5.20–5.21B; Snowflake Q3 FY2027 product revenue +45%, NRR 129%) → the Chinese edition was patched from the English diffs (new 0.3 translated in full; glossary +35 terms) and its print PDF rebuilt. Change logs: `meta/refresh-2026-12/changes-e1…e7.md`.

**Still open after the refresh** (logged in `meta/open-questions.md`): Databricks Q3 run-rate and any new closed round (talks at ~$225–232B are press-reported only); MongoDB permanent CEO; exact closing dates for AWS–DuckLabs, Fivetran–Census, Prefect–Dagster; Proofpoint–Varonis shareholder vote (2026-12-22); Rubrik and GitLab Q3 (not yet reported at refresh time); market caps for SNOW/CRM/C3.ai are pre-earnings closes (2026-12-02).

## ✅ Completion summary (2026-11-01)

**Status: Definition of Done met**, except the live GitHub Pages deployment, which needs a one-time setting from the repo owner (see below).

| Definition-of-Done item | Target | Result |
|---|---|---|
| Prose words (50 chapters + Part 0) | ≥100,000 | **208,622** (`scripts/wordcount.py`) |
| Part 4 words; Databricks / Snowflake | ≥28,000; ≥4,000 each | **46,683**; Ch 25 ≈5.2k, Ch 26 ≈6.2k |
| Visuals; per chapter | ≥150; ≥3 each | **484** (193 Mermaid, 35 charts/SVG, 256 comparison tables); every chapter ≥3 and ≥2 diagrams/charts |
| Mermaid renders | all | **193 blocks, 0 failures** (`scripts/lint_mermaid.sh`) |
| Charts regenerate from `data/` | all | **29 charts, 0 failures** (`scripts/make_charts.py`) |
| Templates incl. Conversation Playbook | every chapter | **52/52 pass** `scripts/qa_report.py` (0 problems) |
| `ma_deals.csv` / `public_comps.csv` / `private_funding.csv` | ≥80 / ≥20 / ≥40 | **146 / 26 / 110** (+192 financial rows, market-size files) |
| Glossary / question bank / flashcards | ≥350 / ≥150 / ≥200 | **712 / 154 / 253** |
| Independent reviewer pass | all Parts | **Done for Parts 0–7** (8 reviewers, ~370 fixes; logs in `meta/reviews/`) |
| Internal links | 0 broken | **4,581 links, 0 broken** (`scripts/check_links.py`) |
| MkDocs site | builds | **`mkdocs build`: 0 warnings**; CI build job passes |

**Remaining `[VERIFY]` markers: 447** (Part 4: 240 · Part 3: 61 · Part 6: 41 · Part 2: 39 · Part 5: 36 · Part 1: 27 · Part 7: 3 · Part 0: 0), all logged in `meta/open-questions.md`. They concentrate in the Part 4 chapters drafted after the subagent web-search pool ran out (Ch 29, 34, 26, 28, 30, 32, 31). Most flag exact publication dates, list prices, URLs and pre-2025 background facts recalled rather than re-fetched. The highest-impact current facts were re-verified live by the integrator and collected in `meta/verified-facts.md` (22 items: Q3 2026 hyperscaler results, Snowflake/MongoDB/Everpure/Salesforce/Confluent results, MongoDB CEO change, renames, SAP–Snowflake, Workday Data Cloud, AWS–DuckLabs, Proofpoint–Varonis, Snowflake S3-compatible vendors). **Recommended next pass:** with network access, open the primary filings and clear Part 4's markers first.

**Deployment.** The workflow `.github/workflows/deploy.yml` builds successfully on every push. The deploy step returns HTTP 404 because GitHub Pages is not yet enabled for the repository. **Owner action:** Settings → Pages → Build and deployment → Source: **GitHub Actions**, then re-run the latest workflow (or push any commit). The repo already reads well on github.com (Mermaid renders natively; SVG and PNG assets are relative links).

**Key decisions** (full list in `meta/decisions.md`):
1. Repo root = atlas root; assets in `docs/assets/` so they work both on github.com and in MkDocs; canonical glossary in `docs/glossary.md` (root copy generated).
2. **Research was WebSearch-only:** WebFetch and direct HTTP were blocked by the environment's network policy, and the subagents' shared search pool ran out mid-build (from Part 4 onward). Footnotes cite primary URLs surfaced by search; anything unconfirmed is `[VERIFY]`.
3. Everpure is referred to as "Everpure (formerly Pure Storage; NYSE: P, formerly PSTG)". The ticker changed 2026-04-17, which corrects the brief's PSTG.
4. Single source of truth: `data/*.csv` plus `meta/verified-facts.md`. Drafters staged rows; the integrator merged them (`scripts/merge_staging.py`).
5. Chapters run over their word budgets (208k vs the 120k target) because drafters met scope with mechanism and worked examples. Budgets were treated as floors.

**Notable findings that changed mid-2025 conventional wisdom** (all sourced in the chapters): Pure Storage → Everpure and its 1touch acquisition ($125M, closed 2026-05-07); Databricks at $190B with a >$7B run-rate (company-stated); IBM–Confluent closed; Salesforce–Informatica closed; Fivetran–dbt merged; AWS agreed to buy DuckLabs; SAP bought Dremio; Proofpoint–Varonis pending; Snowflake CoWork/CoCo renames; Google Cloud +103% in Q3 2026; MongoDB's CEO turnover.

## Current status

- **Phase:** COMPLETE — all phases (0–3) done; awaiting owner action to enable GitHub Pages.
- **Next step:** (optional) clear `[VERIFY]` markers with network access, starting with Part 4; enable Pages.
- **Integration routine:** `scripts/integrate.sh <chapter.md> "docs(chNN): …"` (QA + Mermaid lint + merge staging + charts + PROGRESS + commit), then `git push -u origin claude/loving-brahmagupta-stqbpn`. Briefing corrections go to the bottom of `meta/research-briefing.md`.

## Phase checklist

- [x] Phase 0.1 skeleton, CLAUDE.md, style guide, templates, outline, scripts, mkdocs.yml, Pages workflow; mmdc + Python deps installed
- [x] Phase 0.2 research sweep (comps/financials, funding 79 rounds, M&A 119 deals, briefing, market sizes) — WebSearch-only (see decision 9)
- [x] Phase 0.3 outline finalized
- [x] Phase 0.4 quality-bar chapters Ch 7 and Ch 25 (QA OK)
- [x] Phase 1 batches (Part 1 → 2 → 3 → 4 → 5 → 6 → 7 → 0)
- [x] Phase 2 independent reviews (all Parts)
- [x] Phase 3 synthesis: glossary, flashcards, cheat sheets, README, final QA, deploy

## Chapter tracker

Words = prose words (`scripts/wordcount.py`). Visuals = Mermaid + images + comparison tables (`scripts/qa_report.py`).

**Totals:** 53/53 chapters drafted · 235,585 prose words · 502 visuals · 4 [VERIFY] markers.

| Ch | File | Status | Words | Budget | Visuals | VERIFY | Reviewed |
|---|---|---|---|---|---|---|---|
| 0.1 | ch00-1-how-to-use.md | reviewed | 1,922 | 1200 | 5 | 0 | yes |
| 0.2 | ch00-2-market-map.md | reviewed | 2,291 | 1800 | 4 | 0 | yes |
| 0.3 | ch00-3-whats-new.md | QA pass | 2,232 | 1200 | 7 | 0 | no |
| 1 | ch01-data-stack-map.md | reviewed | 3,486 | 2200 | 10 | 0 | yes |
| 2 | ch02-data-models.md | reviewed | 3,310 | 1900 | 7 | 0 | yes |
| 3 | ch03-database-internals.md | reviewed | 4,482 | 2300 | 10 | 0 | yes |
| 4 | ch04-distributed-databases.md | reviewed | 4,455 | 2000 | 10 | 0 | yes |
| 5 | ch05-analytical-engines.md | reviewed | 3,536 | 2200 | 8 | 0 | yes |
| 6 | ch06-file-formats.md | reviewed | 3,029 | 1800 | 7 | 1 | yes |
| 7 | ch07-open-table-formats.md | reviewed | 3,663 | 2000 | 9 | 0 | yes |
| 8 | ch08-catalogs-and-metastores.md | reviewed | 2,903 | 1600 | 6 | 0 | yes |
| 9 | ch09-pipeline-patterns.md | reviewed | 3,647 | 2000 | 10 | 0 | yes |
| 10 | ch10-ingestion-and-integration.md | reviewed | 2,849 | 1900 | 8 | 0 | yes |
| 11 | ch11-streaming-and-event-platforms.md | reviewed | 3,806 | 2200 | 10 | 0 | yes |
| 12 | ch12-transformation-and-orchestration.md | reviewed | 3,492 | 1900 | 7 | 0 | yes |
| 13 | ch13-data-quality-observability-lineage.md | reviewed | 3,563 | 1800 | 8 | 0 | yes |
| 14 | ch14-semantic-layers-and-bi.md | reviewed | 3,219 | 2000 | 7 | 0 | yes |
| 15 | ch15-governance-security-privacy.md | reviewed | 4,802 | 2200 | 8 | 0 | yes |
| 16 | ch16-ai-data-lifecycle.md | reviewed | 3,837 | 2200 | 6 | 0 | yes |
| 17 | ch17-unstructured-data-processing.md | reviewed | 3,243 | 2100 | 10 | 0 | yes |
| 18 | ch18-embeddings-and-vector-search.md | reviewed | 4,612 | 2600 | 11 | 0 | yes |
| 19 | ch19-retrieval-architectures.md | reviewed | 3,910 | 2200 | 11 | 1 | yes |
| 20 | ch20-training-data-supply-chain.md | reviewed | 3,892 | 2200 | 8 | 0 | yes |
| 21 | ch21-ml-platforms-feature-stores-llmops.md | reviewed | 3,606 | 2100 | 9 | 0 | yes |
| 22 | ch22-agents-and-data.md | reviewed | 4,666 | 2400 | 10 | 0 | yes |
| 23 | ch23-real-time-analytics-htap.md | reviewed | 3,685 | 2000 | 9 | 0 | yes |
| 24 | ch24-data-meets-compute-and-storage.md | reviewed | 3,869 | 2200 | 11 | 0 | yes |
| 25 | ch25-databricks.md | reviewed | 6,264 | 4500 | 13 | 0 | yes |
| 26 | ch26-snowflake.md | reviewed | 7,747 | 4500 | 16 | 0 | yes |
| 27 | ch27-databricks-vs-snowflake.md | reviewed | 4,642 | 2500 | 11 | 0 | yes |
| 28 | ch28-hyperscaler-data-platforms.md | reviewed | 7,004 | 3500 | 11 | 0 | yes |
| 29 | ch29-operational-database-vendors.md | reviewed | 5,531 | 3000 | 11 | 0 | yes |
| 30 | ch30-data-movement-streaming-companies.md | reviewed | 5,246 | 3000 | 10 | 0 | yes |
| 31 | ch31-analytical-engine-challengers-legacy.md | reviewed | 5,921 | 3000 | 9 | 0 | yes |
| 32 | ch32-ai-native-data-companies.md | reviewed | 6,546 | 3500 | 12 | 0 | yes |
| 33 | ch33-governance-catalog-security-companies.md | reviewed | 5,007 | 2500 | 10 | 0 | yes |
| 34 | ch34-application-giants-data-platforms.md | reviewed | 5,891 | 2000 | 12 | 0 | yes |
| 35 | ch35-business-models.md | reviewed | 4,367 | 2500 | 9 | 0 | yes |
| 36 | ch36-unit-economics-kpis.md | reviewed | 4,793 | 2500 | 12 | 0 | yes |
| 37 | ch37-public-comps-valuation.md | reviewed | 5,034 | 2500 | 17 | 0 | yes |
| 38 | ch38-open-source-strategy.md | reviewed | 3,526 | 2000 | 8 | 0 | yes |
| 39 | ch39-ma-history.md | reviewed | 5,848 | 3500 | 11 | 0 | yes |
| 40 | ch40-gtm-partnerships.md | reviewed | 3,457 | 2000 | 10 | 0 | yes |
| 41 | ch41-market-sizing.md | reviewed | 1,843 | 1000 | 7 | 2 | yes |
| 42 | ch42-history-of-databases.md | reviewed | 4,806 | 3000 | 7 | 0 | yes |
| 43 | ch43-modern-data-stack.md | reviewed | 2,493 | 2000 | 6 | 0 | yes |
| 44 | ch44-future-trends.md | reviewed | 5,085 | 3000 | 9 | 0 | yes |
| 45 | ch45-storage-moving-up-the-stack.md | reviewed | 3,513 | 2000 | 9 | 0 | yes |
| 46 | ch46-talking-with-data-people.md | reviewed | 4,036 | 2200 | 7 | 0 | yes |
| 47 | ch47-diligence-checklist.md | reviewed | 3,839 | 2000 | 6 | 0 | yes |
| 48 | ch48-question-bank.md | reviewed | 8,400 | 2000 | 15 | 0 | yes |
| 49 | ch49-explain-in-30-seconds.md | reviewed | 4,750 | 1500 | 7 | 0 | yes |
| 50 | ch50-self-test-cheat-sheets.md | reviewed | 13,989 | 1300 | 21 | 0 | yes |
