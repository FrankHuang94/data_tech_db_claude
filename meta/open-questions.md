# Open questions ([VERIFY] register)

On 2026-12-30 all 344 `[VERIFY]` markers in the chapters were checked against opened sources. Four remain. The evidence for every claim is in [`verify-2026-12/results.csv`](verify-2026-12/results.csv); the earlier register is kept in [`verify-2026-12/open-questions-before.md`](verify-2026-12/open-questions-before.md).

## Open in the chapters

| Id | File | What is missing |
|---|---|---|
| ch06-01 | `docs/01-data-systems-foundations/ch06-file-formats.md` | Meta's own posts confirm Nimble is open source (May 2024) and still under active development (October 2026), but they state neither the licence nor any stable release. The project repository, where both would be shown, refused access, so those two points stay open (the Iceberg pull request cited next to it, also on GitHub, could not be re-opened either). The unsupported 'third-party trackers' claim is removed. |
| ch19-04 | `docs/03-ai-data-stack/ch19-retrieval-architectures.md` | Not confirmed. snowflake.com refuses access (HTTP 403) and no open copy of the post was found. Search listings date the cited post 25 July 2024 and point to a companion engineering post of 8 August 2024 as the one holding the NDCG figures, so the footnote may cite the wrong post. |
| ch41-01 | `docs/05-business-and-economics/ch41-market-sizing.md` | Gartner's site refuses automated readers. A search engine quoted the abstract with the same $175.17B and +13.9%, but the page itself was not opened, and no open source repeats the figure. |
| ch41-02 | `docs/05-business-and-economics/ch41-market-sizing.md` | Same as above for the $34.8B integration figure. |

## Open in the data files

Rows in `data/*.csv` carry their own markers. They were outside the 344 and most were not checked, except where a chapter claim covered the same fact.

| File | Rows with a marker |
|---|---|
| `data/ch41_market_sizes_additions.csv` | 7 |
| `data/company_financials.csv` | 2 |
| `data/ma_deals.csv` | 24 |
| `data/market_sizes.csv` | 11 |
| `data/private_funding.csv` | 39 |
| `data/public_comps.csv` | 6 |

## Known to be moving

- MongoDB's permanent CEO: not announced.
- Databricks: whether the $236B valuation is pre- or post-money; S-1 timing.
- Everpure's Databricks OpenSharing connector: private preview; no general-availability notice found.
- Pending deals: CrowdStrike–Zscaler, Palo Alto Networks–Applied Compute, Nscale–Anyscale.
- Market prices in `data/public_comps.csv` are the 2026-12-02 close and were not refreshed.
