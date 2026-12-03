# December 2026 refresh — research brief

The AI Data Atlas (repo `/home/user/data_tech_db_claude`) was built with facts as of **2026-11-01**. Today is **2026-12-03**. This refresh brings it up to date. Read `CLAUDE.md` (standing rules: accuracy, sourcing, labels GAAP/non-GAAP/company-stated run-rate/press-reported/estimate, explicit fiscal years, never invent numbers) and skim `meta/verified-facts.md` (what was verified on 2026-11-01).

## Research method
- Use **WebSearch** (and the `web-fetch` agent type is NOT available to you; WebFetch may be unavailable). Cite the **primary URL** surfaced by search (press release, SEC filing, IR page, official blog) with its publication date. Cross-check key financial figures across ≥2 results when possible. If something is only press-reported, label it so. If unconfirmed, write `[VERIFY: …]`.
- Search budget is limited and shared: plan ~25–35 targeted searches; stop when your scope is covered.
- Window: news dated **2026-11-01 → 2026-12-03** (plus anything from October 2026 the atlas missed).

## Outputs (write only these; do not edit chapters, main CSVs, or git)
1. `meta/refresh-2026-12/<your-id>-findings.md` — bullets grouped by company/topic. Each bullet: the fact in your own words, the label, the date, and `Source: <publisher>, <title>, <URL>, published YYYY-MM-DD`. End with a section "Chapters affected" mapping each fact to chapter files (see `meta/outline.md`) and a section "Superseded figures" listing any atlas number that is now stale (old value → new value, where it appears; use `grep -rn` over `docs/` to find occurrences).
2. Staging CSV rows (same header as the main file; only new or corrected rows; put `CORRECTION` in notes/outcome when correcting):
   `data/staging/<your-id>-public_comps.csv`, `-company_financials.csv`, `-private_funding.csv`, `-ma_deals.csv` as relevant.
Reply to the integrator in ≤150 words: the 5–8 most important changes and any gaps.
