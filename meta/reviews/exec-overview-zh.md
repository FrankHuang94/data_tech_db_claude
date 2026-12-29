# Review log: Chinese executive overview (2026-12-29)

An independent reviewer that had not seen the drafting read all pages against `meta/verified-facts.md`, `data/*.csv` and the chapters (no web search). It returned 25 findings; all 25 were applied. The most material:

1. Everpure's gross-margin decline (74.1% to 69.2%, non-GAAP) was attributed to product mix. Segment margins show mix explains about 0.3 points; both segments' own margins fell. Ch 37 carried the same claim and was corrected in English and Chinese. The 1,006-page Chinese PDF (built 2026-12-03) still has the old sentence until its next rebuild.
2. Reading the same on-prem Iceberg/Delta table from both Databricks and Snowflake was stated as available; now marked as private preview / to be verified.
3. Iceberg commits were described as relying on object-store conditional writes; that is Delta's mechanism, while Iceberg normally commits through the catalog.
4. All of Databricks' >$1.4B AI run-rate was attributed to MosaicML; it covers all AI products.
5. The comps regression now discloses that one point (C3.ai) drives the slope and R².
6. "Buying metadata succeeds more often" was softened: the precedent sample is too small and too recent.
