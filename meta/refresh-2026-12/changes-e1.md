# Changes by editor e1 (December 2026 refresh)

Chapters: ch25 Databricks, ch26 Snowflake, ch27 Databricks vs. Snowflake. All three now carry "Last verified: 2026-12-03".

## ch25-databricks.md
- Header, TL;DR, snapshot and funding table: $190B (closed 2026-08-13) kept as the latest mark; added press-reported talks at ~$225B (WSJ, 2026-11-20) and ~$232B with TPG in talks to lead $2–3B (Bloomberg, 2026-12-02), ~32–33x the August run-rate.
- Run-rate: noted that no fiscal Q3 (Aug–Oct 2026) figure had been published by 2026-12-03; added Ghodsi's "70% to 80% a year" growth remark (press-reported).
- Valuation bridge recomputed on new Snowflake comps (16.6x EV/NTM, 2026-12-02; ~15.4x Q3 run-rate): growth-adjusted Databricks ~0.34x (August mark) or ~0.40–0.41x (talks) against Snowflake ~0.39x (was ~0.48x).
- Palantir references updated (50.7x EV/NTM, ~$7.3B TTM revenue, +96% Q3 2026).
- Product: Genie and Genie Ontology GA plus the always-on Genie preview (2026-11-11); new "November 2026 updates" list: Lakebase GA on Google Cloud, two-way Unity Catalog–Google catalog federation, Azure Databricks native OneLake storage GA, Delta Sharing across regulatory domains, Genie One Windows app, SAP Databricks expansion.
- GTM: ~$3B EMEA investment over three years, EMEA headcount >2,000 (+~50%), training 500,000 people, Canada +125% (company-stated).
- IPO: Ghodsi says Databricks will go public but not in current AI volatility; annual tender offers; no public S-1 found.
- Snowflake comparisons switched to Q3 FY2027 (+43%/+45%, 72.6% non-GAAP PGM, 129% NRR, 906 $1M customers).
- Everpure OpenSharing connector: both sides describe it as a private preview, and no GA was found as of 2026-12-03 (marker narrowed); no new Everpure–Databricks announcement.
- New "Don't say" entry on the $232B talks figure; key terms add Ontology and Post-money valuation.

## ch26-snowflake.md
- Q3 FY2027 (Aug–Oct 2026, reported 2026-12-02) through the TL;DR, snapshot, financials, bull/bear and the "Don't say" list: product revenue $1,681.7M (+45%), total revenue $1,735.4M (+43%), NRR 129%, 906 $1M+ customers, 841 Forbes G2000 customers, RPO $9.57B (+21%; ~55% current), non-GAAP PGM 72.6%, GAAP op margin −12.9%, non-GAAP 16.6%, adjusted FCF $181.8M.
- Guidance: FY2027 product revenue raised a third time to $6,232M (+39%); Q4 guide $1,719–1,724M; PGM guide cut to 73.5%; op-margin guide raised to 15.0%; Q3 beat its guide by ~6%.
- Market data: $105.3B market cap, $106.7B EV and 16.6x EV/NTM (close 2026-12-02, pre-release); EV/FCF ~72x; IPO-return arithmetic recomputed.
- CFO: Brad Floering became CFO on 2026-12-01, succeeding Brian Robins (CFO from 2025-09-22 after Mike Scarpelli). Sourced to 8-Ks.
- New: Oracle first-party OCI service (announced 2026-10-27), multi-billion-dollar ~5-year Azure spend commitment, Expedition 2026 replacing BUILD, Business Ontology/Horizon Context (private preview), Cortex AI Gateway, CoWork >8,500 and CoCo >9,100 accounts, OSI now Apache Ossie.
- Capital: $3.75B 0% convertible notes (Sept 2026; capped calls; 2027-note repurchase); FY2026 buybacks ~$0.87B; no buybacks in Q3; repurchase authorisations ($2.0B + $2.5B, extended to March 2027).
- SBC: Q3 FY2027 ~$447M, ~26% of revenue (derived from the reconciliation); margin-bridge chart extended to Q3.
- M&A: Natoma closed 2026-06-03 at $128.3M; added TensorStax (Feb 2026) and Datometry technology (Nov 2025).
- SAP: BDC Zerocopy Connector GA 2026-05-04; Snowflake listed as a BDC Connect partner at TechEd 2026.
- Headcount 9,060 at 2026-01-31; 10-K says "a substantial majority" of the business runs on AWS; list prices ($2/$3/$4 per credit) and credit ladder confirmed.
- Charts: `ch26_snowflake_growth_vs_nrr` and `ch26_snowflake_margin_bridge` now run to Q3 FY2027 (script edited); NRR and RPO captions and alt text rewritten for the Q3 data points.

## ch27-databricks-vs-snowflake.md
- Header, TL;DR and snapshot updated to Snowflake Q3 FY2027 and the 2026-12-02 comps; Databricks talks added (not closed).
- Valuation-gap table recomputed:
  - Snowflake: 16.6x EV/NTM, ~15.4x EV/run-rate, growth 43%, ~0.39x per point of growth.
  - Databricks: ~0.34x (August mark) or ~0.40–0.41x (talks).
  - Implied Databricks range: ~$108B–$216B, just below the ~$225–232B talk prices.
- Run-rate-vs-GAAP section: added Q3 annualisation (~$6.73B product, ~$6.94B total); Snowflake growth path 30→34→37→45%; growth gap narrowing (Ghodsi's 70–80%).
- Ontology convergence: Genie Ontology GA (2026-11-11) vs Snowflake Business Ontology preview (2026-11-03); catalog federation (Unity Catalog–Google; Snowpark Connect over Horizon, Glue and Unity Catalog).
- Channel: Snowflake OCI first-party service and Azure commitment; Azure Databricks native OneLake storage GA.
- M&A: Natoma $128.3M (closed); Snowflake filed-figure spend ~$1.87B (~$2.36B with press figures); TensorStax and Datometry rows added.
- Pricing verified: Snowflake $2/$3/$4 per credit, XS = 1 credit/hour (Gen1); Databricks Serverless SQL 2X-Small 4 DBU/h and Small 12 DBU/h. Seven [VERIFY] markers removed.
- Chart caption and alt text for `ch27_growth_compare` updated to five Snowflake quarterly points ($4.63B–$6.73B annualised).

## Data and staging
- `data/staging/e1-company_financials.csv`: new Snowflake Q3 FY2027 `sbc_expense` row ($447.2M, derived). Merge it, then rerun `python3 scripts/make_charts.py ch26_snowflake` so the margin bridge shows Q3 SBC (~25.8%) instead of "n/a".
- `meta/staging/e1-glossary.md` (5 terms), `e1-open-questions.md` (6 items), `e1-decisions.md` (2 rows).
