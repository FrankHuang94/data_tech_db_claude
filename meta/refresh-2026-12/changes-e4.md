# Changes by editor e4 (December 2026 refresh)

Chapters: ch35 Business models, ch36 Unit economics and KPIs, ch37 Public comps and valuation. All three now carry "Last verified: 2026-12-03". VERIFY markers: 16 → 3 (14 resolved, 1 new: Eon $7B).

## ch37-public-comps-valuation.md (rebuilt around the refreshed `data/public_comps.csv`, close 2026-12-02)
- Comps table rebuilt for all 24 companies: new EV, NTM basis, EV/NTM, growth, gross margin, and a uniform TTM FCF margin with a recomputed Rule of 40 column. Basis codes G/G*/F/T explained. Pre-release closes are flagged for SNOW, CRM and AI.
- New table, "What moved between the October and December snapshots": Datadog 21.5x→14.1x, ServiceNow 9.8x→6.2x, Nutanix 6.0x→3.7x, NetApp 5.1x→3.5x, MongoDB 9.0x→6.4x, Rubrik 16.0x→12.1x, Everpure 8.5x→7.0x. The median of the 24 comps fell 6.7x→5.6x, with 18 of 24 lower.
- Regression re-stated from the regenerated chart: EV/NTM ≈ 4.2 + 0.12×growth, R² 0.30, n = 23. Excluding C3.ai it is 2.6 + 0.19×growth, R² 0.43 (October: 0.33/pt). New residuals: SNOW +7.2, DDOG +5.7, MSFT +3.9, RBRK +3.3, NTAP −4.9, Everpure −3.3.
- Everpure: ~7.0x EV/NTM (EV $36.31B, FY2027 guide $5.20–5.21B). Market cap fell ~15% to $37.2B. The gap to the line is ~3.3 turns ≈ $17B (~$12B at 42% full-year growth). Alternative bases: ~6.0x on the annualized Q4 guide, ~5.1x on the FY2028 outlook.
- Everpure lens rewritten on Q3 FY2027: revenue +51%, product +77%, non-GAAP GM 69.2% vs 74.1%, FCF +$264.8M, ARR $2.2B. Added the FY2028 preliminary outlook ($7.0–7.3B; $1.7–1.9B non-GAAP operating income) and the four growth vectors (new vectors ~20% of revenue by FY2030). The second hyperscaler win is now secured.
- Palantir: 50.7x guide / 59.4x TTM / ~41x on the annualized Q4 guide at 96% growth; Rule of 40 is 158 (company-defined).
- Group-median chart caption updated (3.7–11.0x; storage now lowest). Growth-adjusted table refreshed: software 0.3–0.55 turns per point, infrastructure 0.10–0.17.
- Domo → Huckleberry.ai (HUCK): asset sale closed 2026-09-22, the shell is excluded from the regression, and the chart-script docstring and note were fixed.
- Private marks:
  - Databricks: $190B closed mark kept; added the ~$225B (WSJ) and ~$232B (Bloomberg, TPG) talks, ~32–34x.
  - New entries: Mercor $20B, Modal $15.75B (≤16x of >$1B run-rate), LangChain $3B.
  - Cyera: $12B now company-stated.
  - Supabase: $10.65B dropped (October round had no disclosed valuation).
  - Private-marks chart caption updated (Mercor, Modal, Eon).
- New "reverse test": MongoDB–Firebolt at ~$164M net of cash (10-Q) against a $1.4B 2022 mark.
- Precedents:
  - Added CrowdStrike–Zscaler (~$43.9B EV, ~11.2x FY2027 guide / 13.1x FY2026, all-stock, pending), Palo Alto–Applied Compute ($4.5B, ~45x run-rate), Dynatrace–Arize ($915M), SAP–Dremio (~€0.5B) and MongoDB–Firebolt.
  - Progress–Domo is now closed. Varonis updated: DEFM14A filed, vote 2026-12-22, HSR filed 2026-10-19, ~8.1x SaaS ARR.
  - New explainer on reading the Zscaler price (all-stock; ~1.8x the regression line).
  - ~$48.9B committed by security buyers in six weeks.
- Splunk multiple re-based to the FY2024 guide ($3.94B; growth 14%) and Couchbase to 10-K revenue ($209.5M, +16%). Four VERIFYs resolved.
- Worked example re-run: public range 8–10x ($10–13B), down from 10–12x ($13–16B).
- History: added Dealroom/multiples.vc business-software median (2.9x Sep 2025 → 2.2x Sep 2026) and two timeline entries.
- Who's who: new security-platform acquirer row.
- Don't-say list: added the $232B talks and Zscaler-as-benchmark items; updated the Palantir item.
- New EV/gross-profit table (Figure 37.12); figure numbering now runs 37.1–37.17.

## ch36-unit-economics-kpis.md
- Q2 FY2027 Snowflake worked example kept and tied to the release tables:
  - Q1 S&M is now $589.0M, derived from the six-month figure (VERIFY resolved).
  - SBC is $423.6M, GAAP from the cash-flow statement (no longer press-reported; sec-api source removed).
  - The ~$76M of "other" add-backs is split out: amortization $42.2M, payroll tax $23.6M, acquisitions $1.4M, ~$9M SBC-measure gap (VERIFY resolved).
- New "Q3 FY2027 update" table (Figure 36.6): product +45%, total +43%, S&M +17% (37.0% of revenue), magic number ~1.23 on equal 92-day quarters, CAC payback ~14 months, SBC 25.3%, GAAP −12.9% vs non-GAAP 16.6% (gap ~29.5 pts), adjusted FCF 10.5%, Rule of 40 ~54/~66, NRR 129%, RPO $9.57B (+21%; ~55% current), 906 $1M+ customers, 841 G2000, FY guide $6,232M.
- NRR and RPO narrative updated: NRR turned up to 129% about three quarters after growth inflected, and RPO recovered. Both chart alt texts and captions now match the regenerated charts, which include Q3. cRPO coverage is ~84% of the FY guide and ~76% of the annualized Q4 guide.
- Three-company comparison moved to Q3 FY2027 (Figure 36.7):
  - MongoDB: $781.7M (+24%), gap ~16 pts, FCF 21.6%, net ARR expansion 121% (10-Q), 3,080 ≥$100K customers, Atlas 77%, EA ~+10%.
  - Everpure: $1,459.8M (+51%), gap ~13 pts, FCF $264.8M, ARR $2.2B, RPO $4.2B.
- Everpure segment margins now come from primary releases (subscription vs product non-GAAP GM: 77.4/67.4 → 75.5/72.9 → 72.6/67.3). Two VERIFYs resolved.
- Palantir Rule of 40 corrected to the company definition (growth + adjusted operating margin): 155 in Q2, 158 in Q3. Who's who updated (Datadog Q3, Workday backlog $9.216B, NetApp Q2 Public Cloud).
- Filing-date VERIFYs resolved from EDGAR: Snowflake 10-Q 2026-09-04, 10-K 2026-03-20; MongoDB 10-K 2026-03-11; ServiceNow Q3 8-K 2026-10-28.
- Figure 36.4 (Rule of 40 chart) is kept as a Q2-quarter snapshot because `data/ch36_rule_of_40.csv` is unchanged; Q3 scores are given in the text.
- Figures renumbered 36.1–36.11.

## ch35-business-models.md
- Snowflake updated:
  - Q3 FY2027 product growth of 45%, used in the Jevons bridge.
  - FY2027 guide raised three times, to $6,232M.
  - Non-GAAP product gross margin 72.6% in Q3; guide cut from 74% to 73.5%.
  - NRR 129%; product share 96.9%.
- Marketplace: Snowflake has passed >$3B a year of AWS Marketplace transactions (>$8.6B lifetime) and plans a first-party service on OCI billed against Oracle Universal Credits. The take-or-pay bridge now covers Snowflake's own multi-billion Azure spend commitment.
- Sales-compensation VERIFY resolved: Snowflake's 2022 blog describes its hybrid bookings/consumption plan; no public Databricks description was found.
- Salesforce stopped disclosing Agentforce + Data 360 ARR in Q3 FY2027 (last ~$3.9B) and now leads with usage: 7.2B Agentic Work Units and 177T Data 360 records. New paragraph and timeline item.
- MongoDB: Atlas 77% of Q3 revenue, EA ~+10%, total +24% (10-Q); comps line 6.4x.
- Everpure: subscription ARR $2.2B and RPO $4.2B (Q3). Added the Modern Data Software growth vector and Data Intelligence MCP integration as inputs to the "unit up the stack" options.
- Numbers-that-matter refreshed (EV/NTM 16.6x / 6.4x / 3.8x / 7.0x at the 2026-12-02 close); new AWS Marketplace and AWU rows. 10-K filing dates confirmed (Snowflake 2026-03-20, Everpure 2026-03-25).

## Data and staging
- `data/staging/e4-public_comps.csv`: MDB nrr_pct 122 → 121 (10-Q, 2026-10-31). Already merged by the integrator run.
- `data/staging/e4-ma_deals.csv`: MongoDB–Firebolt value now disclosed, ~$164M cash net of ~$85M cash acquired (10-Q). Already merged.
- `meta/staging/e4-glossary.md`: Exchange ratio; Agentic Work Unit.
- `meta/staging/e4-open-questions.md`: Eon $7B; Databricks talks; ch36 Rule-of-40 CSV snapshot.
- `meta/staging/e4-decisions.md`: three entries.
- `scripts/charts/ch37_multiples_by_group.py`: docstring and source note on Domo corrected; chart regenerated.
- Note for the integrator: `data/staging/e7-ch36_rule_of_40.csv` (SNOW Q3 row, score 66) is not handled by `merge_staging.py`. If it is merged, update the ch36 Figure 36.4 alt text and caption (Snowflake 58 → 66).
