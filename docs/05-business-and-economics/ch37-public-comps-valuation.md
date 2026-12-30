# 37. Public Comps and Valuation
> **Depth:** L2 · **Reading time:** ~22 min · **Last verified:** 2026-12-03 · **Prerequisites:** [Ch 36 — Unit economics and KPIs](ch36-unit-economics-kpis.md)

## TL;DR

- **Growth is still the main thing priced, but it now explains less than a third of the spread.** We fit a straight line of [EV/NTM revenue](../glossary.md#ntm-revenue-multiple) against latest-quarter revenue growth across 23 listed data and infrastructure comps. Palantir, the acquired Confluent and Domo's cash shell are excluded. The slope is about **0.12x per point of growth** and the **R² is 0.30** (our regression on `data/public_comps.csv`, market data at the 2026-12-02 close). A month earlier the fit was 0.19x per point with an R² of 0.38. The line flattened because high-growth software de-rated while hardware-heavy growers did not re-rate. Durability, [net revenue retention](../glossary.md#net-revenue-retention), margin structure and the AI narrative account for most of the rest.
- **A month of uneven de-rating.** The median multiple of the 24 comps fell from **6.7x to 5.6x** between the October and December 2026 snapshots, and 18 of the 24 fell.
  - Datadog dropped from 21.5x to **14.1x** after guiding to ~25% fourth-quarter growth.
  - ServiceNow dropped from 9.8x to **6.2x** EV/TTM with no new results.
  - MongoDB dropped from 9.0x to **6.4x** as growth slowed to 24%.
  - Snowflake held at **16.6x** on a close taken before its Q3 release, which accelerated product growth to 45%.
  - Everpure fell from 8.5x to **~7.0x** even after raising FY2027 guidance for the third time.[^comps][^sf][^ddog][^ep-q3]
- **Palantir is still a different regime.** On the table's basis it trades at **50.7x EV/NTM revenue** (EV ÷ FY2026 guide midpoint, 2026-12-02) with **96%** latest-quarter growth. That is **59.4x** on trailing revenue and about **41x** on an annualized Q4 guide. The line predicts about 16x at 96% growth. A 62% adjusted operating margin gives a company-defined [Rule of 40](../glossary.md#rule-of-40) score of 158.[^pltr]
- **Private marks still run hotter than public multiples and are not like-for-like.** Databricks' latest mark is $236B on a >$8B run-rate (company-stated, announced 2026-12-16), about **29.5x run-rate**, against ~27x at its $190B round in August.[^db-dec26][^db] Elsewhere:
  - Mercor doubled to $20B.
  - Modal Labs was marked at $15.75B, about 16x its >$1B run-rate.
  - ClickHouse, Supabase and VAST Data sit at roughly 60x revenue or ARR.

  Preferred-stock terms, run-rate denominators and strategic money all inflate these against a public EV/NTM.[^db][^db-talks][^mercor][^modal][^ch][^supa][^vast]
- **Control transactions clear at roughly 5–9x revenue, with one new exception.** Informatica went at ~5x NTM (equity value) and Splunk at ~7x its current-year revenue guide. Varonis is ~8.5x its calendar-2026 guide on the $6.3B transaction value; that deal closed on 2026-12-28. Confluent went at ~9.4x FY2025 revenue on ~$11B EV. **CrowdStrike–Zscaler** (~$43.9B EV, all-stock, announced 2026-11-23) is ~11x Zscaler's forward revenue guide, the first scaled precedent in this table above 10x. It is paid in CrowdStrike's own premium-multiple stock.[^infa][^splk][^vrns][^cflt][^crwd-zs]

## Why this matters (business + Everpure lens)

Valuation is the shared language of corporate development. You use it to judge a target's price, to weigh build versus buy, and to tell a board what a strategy is worth. In the data stack, three sets of numbers rarely line up:

- the public multiple on a growth leader;
- the post-money mark on a hot private company;
- the multiple a strategic buyer actually pays for control.

An executive who can't reconcile them will overpay for a private asset because "Snowflake trades at 17x", or dismiss a bargain because "Databricks is at 29.5x". The last month added a fourth trap: treating a multiple as stable. Datadog lost a third of its multiple in a month on a single quarter's guidance.

For Everpure the question is also inward-looking. The company trades at **~7.0x EV/NTM revenue** (EV $36.31B, market data as of 2026-12-02). NTM here is the midpoint of the FY2027 revenue guidance, raised on 2026-11-18 to $5.20–5.21B.[^ep-stock][^ep-q3]

- **Versus storage peers:** roughly double NetApp (3.5x) and Nutanix (3.7x).
- **Versus the regression:** about 3.3 turns below the 10.3x that the line predicts for 51% growth. That gap is roughly **$17B of enterprise value** (our arithmetic: 3.32 × $5.205B).
- **Price, not fundamentals:** the market capitalization fell ~15%, from $43.8B on 2026-10-01 to $37.2B, in the same weeks that the company raised guidance and posted its fastest growth in years.
- **Basis caveat:** with one quarter left in the fiscal year, the FY-guide proxy understates true NTM. On the annualized Q4 guide (~$6.04B) the multiple is ~6.0x. On the midpoint of the preliminary FY2028 outlook ($7.15B) it is ~5.1x (both estimates).[^ep-fam]

The gap is a fair measure of what the market would pay for a mix, margin and durability profile it does not yet see. The [Everpure lens](#everpure-lens-what-a-re-rating-would-require) section below frames what investors would need to see, using public information only.

## How it works

### The comps table

The table groups 24 listed companies into seven peer sets. Confluent is excluded because IBM acquired it. Domo is excluded because, after selling its operating business, it became Huckleberry.ai, a cash shell. Every number comes from `data/public_comps.csv` at the **2026-12-02 close** (Stock Analysis, drawing on S&P Global data), unless a footnote says otherwise.

Read the **basis** codes before comparing rows.

**NTM revenue basis:**
- **G** = current fiscal-year guidance midpoint, used as an NTM proxy.
- **G\*** = an estimate derived from guidance. Snowflake's product-revenue guide is grossed up to total revenue. Workday's subscription guide has implied services added. IBM's growth guide is applied to FY2025 revenue.
- **F** = a guidance floor.
- **T** = trailing twelve months. This flatters the multiple of a fast grower.

**Growth basis:** **Q** = the latest reported quarter's GAAP year-on-year rate.

**FCF margin basis:** new in this edition, the column uses one basis for every row, trailing-twelve-month FCF ÷ trailing-twelve-month revenue. Company-defined adjusted figures appear in the text.

| Group | Company (ticker) | EV ($B) | NTM rev ($B, basis) | EV/NTM | Growth % (basis) | Gross margin % (basis) | FCF margin % (TTM) | Rule of 40 |
|---|---|---|---|---|---|---|---|---|
| Cloud data & analytics | Snowflake (SNOW) | 106.66 | 6.43 (G\*) | 16.6x | 43 (Q3 FY27) | 72.6 (non-GAAP product) | 20.9 | 64 |
| Cloud data & analytics | Palantir (PLTR) | 432.63 | 8.53 (G) | 50.7x (59.4x on TTM $7.29B) | 96 (Q3) | 84.7 (GAAP, TTM) | 55.6 | 152 |
| Cloud data & analytics | Teradata (TDC) | 2.90 | 1.67 (T) | 1.7x | −4 (Q3) | 60.7 (non-GAAP) | 21.3 (Q3 quarter)† | 17 |
| Cloud data & analytics | C3.ai (AI) | 1.13 | 0.21 (T; guide withdrawn) | 5.4x | −29 (Q2 FY27) | 27 (GAAP) | −63.1 | −92 |
| Operational database | MongoDB (MDB) | 19.47 | 3.06 (G) | 6.4x | 24 (Q3 FY27) | 74.6 (non-GAAP) | 23.4 | 47 |
| Observability & search | Datadog (DDOG) | 63.95 | 4.52 (G) | 14.1x | 35 (Q3) | 81 (non-GAAP) | 28.7 | 64 |
| Observability & search | Dynatrace (DT) | 13.59 | 2.34 (G) | 5.8x | 17 (Q2 FY27) | 81.3 (GAAP, TTM) | 26.5 | 44 |
| Observability & search | Elastic (ESTC) | 7.68 | 2.00 (G) | 3.8x | 17 (Q2 FY27) | 76.0 (GAAP) | 19.6 | 37 |
| App platforms with data layers | ServiceNow (NOW) | 94.91 | 15.43 (T) | 6.2x | 20.5 (Q3) | 73.1 (GAAP, TTM) | 30.8 | 51 |
| App platforms with data layers | GitLab (GTLB) | 7.75 | 1.13 (G) | 6.9x | 21 (Q2 FY27) | 86.5 (non-GAAP) | 22.5 | 44 |
| App platforms with data layers | SAP (SAP) | 236.71 | 44.73 (T) | 5.3x | 13 (Q3, IFRS) | 73.6 (IFRS, TTM) | 23.3 | 36 |
| App platforms with data layers | Salesforce (CRM) | 192.70 | 46.33 (G) | 4.2x | 13 (Q3 FY27, incl. Informatica) | 77.3 (GAAP, TTM) | 31.9 | 45 |
| App platforms with data layers | Workday (WDAY) | 42.48 | 10.67 (G\*) | 4.0x | 11.2 (Q3 FY27) | 75.9 (GAAP, TTM) | 28.6 | 40 |
| App platforms with data layers | IBM (IBM) | 294.88 | 70.6 (G\*) | 4.2x | 5 (Q3, incl. Confluent) | 58.0 (GAAP, TTM) | 21.0 | 26 |
| Hyperscalers | Microsoft (MSFT) | 3,610 | 346.45 (T) | 10.4x | 19 (Q1 FY27) | 67.7 (GAAP, TTM) | 17.3 | 36 |
| Hyperscalers | Alphabet (GOOGL) | 3,470 | 471.1 (T) | 7.4x | 25 (Q3) | 60.9 (GAAP, TTM) | 4.2 | 29 |
| Hyperscalers | Oracle (ORCL) | 466.25 | 90 (F) | 5.2x | 30 (Q1 FY27) | 64.0 (GAAP, TTM) | −40.0 | −10 |
| Hyperscalers | Amazon (AMZN) | 3,030 | 797.46 (T) | 3.8x | 12 (Q3) | 51.4 (GAAP, TTM) | −5.9 | 6 |
| Storage & infrastructure | **Everpure (P)** | 36.31 | 5.21 (G) | **7.0x** | 51 (Q3 FY27) | 68.0 (GAAP) | 7.2 | 58 |
| Storage & infrastructure | Nutanix (NTNX) | 11.88 | 3.21 (G) | 3.7x | 15 (Q1 FY27) | 87.5 (press-reported; basis not stated) | 29.6 | 45 |
| Storage & infrastructure | NetApp (NTAP) | 31.88 | 9.05 (G) | 3.5x | 35 (Q2 FY27) | 66.5 (non-GAAP) | 24.0 | 59 |
| Data security & protection | Rubrik (RBRK) | 20.51 | 1.69 (G) | 12.1x | 38 (Q2 FY27) | 81.0 (non-GAAP)[^rbrk] | 19.6 | 58 |
| Data security & protection | Varonis (VRNS) | 5.26 | 0.74 (G) | 7.1x | 17 (Q3) | 76.3 (GAAP, TTM) | 16.5 | 34 |
| Data security & protection | Commvault (CVLT) | 6.66 | 1.31 (G, press-reported) | 5.1x | 13 (Q2 FY27) | 81.3 (GAAP, TTM) | 20.4 | 33 |

*Figure 37.1 — The comps table, grouped, at the 2026-12-02 close. EV/NTM is mostly EV divided by current-fiscal-year guidance, an estimate that understates true NTM for fast growers, especially now that most fiscal years have one quarter left.*

*Basis notes:*
- *"T" rows (ServiceNow, SAP, Microsoft, Alphabet, Amazon, Teradata, C3.ai) are really EV/TTM.*
- *Salesforce moved from TTM (5.0x in the last edition) to its FY2027 guide (4.2x; 4.25x on TTM).*
- *Three closes predate same-day releases. On after-hours prices (estimates), Snowflake's market cap would be about $113B (+7.3%), Salesforce's about $141B (−10.7%) and C3.ai's about $1.44B (−18%).*

*Row notes:*
- *Rule of 40 = latest-quarter growth + TTM FCF margin, our arithmetic. Everpure's TTM FCF margin is depressed by a −$238M second quarter.*
- *† Teradata's TTM FCF is distorted, so its Q3 margin is used.*
- *Varonis traded on the Proofpoint deal spread (~1.1%) at this close. The deal was completed on 2026-12-28, and the shares no longer trade.*
- *Rubrik and GitLab had not reported Q3 FY2027 by 2026-12-03.*
- *Domo (now Huckleberry.ai) and Confluent (IBM) are excluded.*

*Sources: `data/public_comps.csv` and company releases.[^comps][^sf][^mdb][^ddog][^pltr][^ep-q3][^domo]*

A note on the Rule of 40 column. It adds revenue growth to free-cash-flow margin, so a company growing 35% with a 25% FCF margin scores 60. [Ch 36](ch36-unit-economics-kpis.md) covers the metric. Here it serves as a quality screen. Seven companies score above 50:

- **Above the growth regression line below:** Palantir, Snowflake, Datadog and Rubrik.
- **Below it:** NetApp (59), Everpure (58) and, marginally, ServiceNow (51).

The two storage names are the largest negative residuals in the whole dataset despite top-quartile Rule of 40 scores. That is the clearest clue that the market is discounting the *source* of their growth and cash flow, not their level.

### What moved between the October and December snapshots

| Company | EV/NTM, last edition (as of) | EV/NTM, 2026-12-02 | Change | What happened |
|---|---|---|---|---|
| Nutanix | 6.0x (2026-10-13) | 3.7x | −38% | Q1 FY2027 revenue +15% with a record gross margin, but the fewest new logos since FY2022 and a CEO transition |
| ServiceNow | 9.8x EV/TTM (2026-10-01) | 6.2x EV/TTM | −37% | No new results in the window. Market cap fell from $142.4B to $93.5B as seat-based application software kept de-rating |
| Datadog | 21.5x (2026-10-02) | 14.1x | −34% | Q3 revenue +35%, but the Q4 guide implies ~25%. Shares fell as much as 14.6% intraday on 2026-11-04 (press-reported) |
| NetApp | 5.1x (2026-10-01) | 3.5x | −31% | Record Q2 FY2027 (+35%) and FY guide raised by ~$1B, but non-GAAP gross margin fell to 66.5% from ~72% |
| MongoDB | 9.0x (2026-10-20) | 6.4x | −29% | Q3 growth slowed to 24% from 30%; Atlas held at +29%; interim CEO still in place |
| Rubrik | 16.0x (2026-10-26) | 12.1x | −24% | No new results; market cap −24% |
| Everpure | 8.5x (2026-10-01) | 7.0x | −18% | Q3 FY2027 +51% and a third guide raise, but non-GAAP gross margin of 69.2% against 74.1% a year earlier. EV fell ~16%; the higher NTM denominator explains the rest |
| Palantir | 53.1x (2026-10-30) | 50.7x | −5% | FY2026 guide raised to $8.53B; EV roughly flat |
| Snowflake | 16.9x (2026-10-30) | 16.6x | −2% | Close taken before the Q3 release (product +45%, NRR 129%); +7.3% after hours |
| **Median of 24 comps** | **6.7x** | **5.6x** | **−16%** | 18 lower, 3 flat, 3 higher (C3.ai, Alphabet, Amazon) |

*Figure 37.2 — The de-rating was broad but not uniform. Consumption-software names that guided to slower growth (Datadog, MongoDB) and seat-based platforms (ServiceNow) lost the most. Snowflake, the one consumption name that accelerated, held its multiple. The infrastructure names that grew fastest (NetApp, Everpure) fell despite raised guidance; the common factor in their releases is lower gross margin, not slower growth. Sources: `data/public_comps.csv` (prior snapshots as published in the 2026-11-01 edition of this chapter; current at the 2026-12-02 close); company releases.[^comps][^ddog][^mdb][^ep-q3]*

### EV/NTM against growth: the regression

![Scatter plot of EV/NTM revenue against latest-quarter revenue growth for 24 public data and infrastructure companies at the 2026-12-02 close. Palantir sits far above the cluster at 51x and 96% growth. Snowflake, Datadog and Rubrik sit above a shallow dashed regression line. Everpure at 51% growth and NetApp at 35% sit well below it, and C3.ai sits on the far left at −29% growth](../assets/charts/comps_ev_ntm_vs_growth.png)

*Figure 37.3 — Growth buys multiple, but less reliably than a month ago. Palantir and the acquired Confluent are excluded, and Domo, now a cash shell, has no multiple. The fitted line is EV/NTM ≈ 4.2 + 0.12 × growth %, with R² = 0.30 (n = 23). Everpure (P) sits about 3.3 turns below the line, against 2.8 turns in the last edition. Source: `data/public_comps.csv`, chart SV-14.*

The fitted line says a company with zero growth trades at about **4.2x** revenue and each extra point of growth adds about **0.12x** (n = 23, ordinary least squares, our calculation). At 30% growth the line implies **7.8x**, against 9.8x on the 2026-11-01 data. Two cautions matter more than the coefficients.

**First, one high-leverage point holds the line down.** C3.ai has a revenue *decline* of 29%, and it withdrew its FY2027 guidance on 2026-12-02. It still trades at 5.4x on the pre-release close, because the market values its ~$637M of cash and its optionality.

- Drop it and the fit becomes EV/NTM ≈ 2.6 + 0.19 × growth, with **R² = 0.43** (n = 22). At 30% growth that line implies **8.2x**.
- The same exercise in October gave 0.33x per point. Even after cleaning the data, the market is paying about 40% less per point of growth than it was a month ago.
- A defensible reading is "roughly 1–2 turns of multiple per 10 points of growth" today, down from 2–3 turns.

**Second, the residuals carry information.**

- *Positive residuals.* Leaving aside C3.ai (+4.6x, the leverage point above), the biggest are Snowflake (+7.2x), Datadog (+5.7x), Microsoft (+3.9x, on a TTM denominator) and Rubrik (+3.3x). These businesses have high gross margins, consumption or subscription revenue with visible expansion, and a credible AI-workload story. Datadog's residual fell from +10.6x to +5.7x in a month, and that drop alone accounts for much of the flatter slope.
- *Negative residuals.* The biggest are NetApp (−4.9x), Everpure (−3.3x), Oracle (−2.6x), Elastic (−2.5x) and Nutanix (−2.3x). Three of the five sell hardware or hardware-linked infrastructure, and Oracle is funding an AI datacenter build with debt. Each pairs current growth with something investors expect to fade or to absorb capital: hardware mix, capex, or component-price tailwinds.

> **Bridge: fitting a process curve.** Treat the regression like a yield-versus-defect-density model fitted across fabs. Defect density (D0) predicts yield, but two lines at the same D0 can yield differently because their die size and design sensitivity differ, and the residual measures that difference. Here growth plays the part of D0, and margin structure, NRR and revenue durability play the part of die size and critical area. An R² of 0.30 means growth is a first-order variable, not the model. A point far off the curve (Palantir) is not noise to average away. It is a different process node and should be modelled separately. When the whole curve shifts in a month, as here, the process itself has changed. The equivalent in a fab is a new recipe, not a bad lot.

**Why Palantir is an outlier.** Four things compound.

1. *Growth is accelerating.* Q3 2026 revenue rose 96%. US commercial revenue rose 148% and, for the first time, exceeded US government revenue.
2. *Profitability is extreme for that growth:* a 62% adjusted operating margin and a 53% adjusted FCF margin in the quarter (non-GAAP).
3. *Sentiment.* The AI-platform narrative and heavy retail ownership add a premium that no fundamental variable captures.
4. *The basis matters.* On the FY2026 revenue guide of $8.530–8.534B the multiple is **50.7x** (our arithmetic: $432.63B ÷ $8.532B). That is about 3.2x the ~16x the line predicts at 96% growth. On trailing revenue ($7.29B) it is **59.4x EV/TTM**. On the Q4 guide annualized ($2.649–2.653B × 4 ≈ $10.6B) it is about **41x**.[^pltr]

Growth-adjusted on the guide basis, Palantir now costs ~0.53x per point. That is above Datadog (0.40x) and Snowflake (0.39x), because those two de-rated and Palantir did not. On the annualized Q4 guide it costs ~0.43x per point, close to both. With one quarter left in Palantir's fiscal year, the FY-guide proxy is nearly a trailing number, and that understates the denominator most for the fastest grower. Whether the premium proves durable is the bull/bear debate, and the regression cannot settle it. For the two names that anchor the data-platform group, [Ch 26](../04-company-deep-dives/ch26-snowflake.md) covers Snowflake's consumption model and [Ch 27](../04-company-deep-dives/ch27-databricks-vs-snowflake.md) compares its public multiple with Databricks' private one.

### Group medians and growth-adjusted multiples

![Horizontal bar chart of median EV/NTM revenue by peer group at the 2026-12-02 close, with dots for each company: cloud data and analytics platforms 11.0x, data security and protection 7.1x, operational database 6.4x, hyperscalers 6.3x, observability and search 5.8x, application platforms 4.8x, and storage and infrastructure lowest at 3.7x, with Everpure highlighted at 7.0x](../assets/charts/ch37_multiples_by_group.png)

*Figure 37.4 — Group medians run from 3.7x to 11.0x (5.7–10.6x in the last edition). Storage now has the lowest median, because NetApp and Nutanix each lost more than 30% of their multiple. Dispersion within groups is still wide: within most groups the leader trades at two to three times the median. Everpure tops the storage group at nearly twice its median. It sits at or above the median of every other group except cloud data & analytics, which is lifted by Snowflake and Palantir. Source: `data/public_comps.csv`; script `scripts/charts/ch37_multiples_by_group.py`.*

Dividing the multiple by growth gives a crude **[growth-adjusted multiple](../glossary.md#growth-adjusted-multiple)**: the turns of revenue paid per point of growth. It is the revenue-multiple cousin of a PEG ratio. It breaks down for low or negative growers, but it is useful for ranking the 15–50% growth names that matter here.

| Company | EV/NTM (or stated basis) | Growth % (basis) | Turns per point of growth | Read-across |
|---|---|---|---|---|
| Microsoft | 10.4x (EV/TTM) | 19 (Q) | 0.55 | Azure growth inside a 19% total; TTM denominator |
| Palantir | 50.7x (G; 59.4x EV/TTM; ~41x annualized Q4 guide) | 96 (Q) | 0.53 (~0.43 on the Q4 run-rate) | Now dearer per point than Datadog and Snowflake, because they de-rated |
| Datadog | 14.1x | 35 (Q) | 0.40 | Platform breadth; down from 0.60 as the Q4 guide implied ~25% growth[^ddog] |
| Snowflake | 16.6x | 43 (Q) | 0.39 | Consumption re-acceleration, NRR up to 129%; down from 0.48 because growth rose faster than the multiple |
| Databricks (private) | ~29.5x run-rate on the $236B December mark; ~27x on $190B in August (private-round equity ÷ company-stated run-rate; not EV/NTM) | >70 (company-stated, Q3 FY2027); >80 in Q2 | ~0.42 (~0.34 in August) | Slightly dearer per point than Snowflake, before structure adjustments |
| Rubrik | 12.1x | 38 (Q, Q2 FY27) | 0.32 | Cloud ARR ~89% of subscription ARR |
| ServiceNow | 6.2x (EV/TTM) | 20.5 (Q) | 0.30 | Durable franchise, but seat exposure now discounted |
| MongoDB | 6.4x | 24 (Q) | 0.27 | Atlas +29% and 77% of revenue; net ARR expansion 121% (not comparable with Snowflake's NRR)[^mdb] |
| Oracle | 5.2x | 30 (Q) | 0.17 | Net debt ~$132B; negative FCF |
| Everpure | 7.0x | 51 (Q) | 0.14 | Product-led growth (+77%), partly price- and hyperscale-driven |
| NetApp | 3.5x | 35 (Q) | 0.10 | All-flash +45%; gross margin down ~5.5 points |

*Figure 37.5 — Growth-adjusted multiples at the 2026-12-02 close. Software platforms with high NRR now cost 0.3–0.55 turns per point of growth (0.4–0.6 in October). Infrastructure with hardware or capex intensity costs 0.10–0.17 (0.17–0.22 in October). Databricks' figures use the company-stated run-rate and growth; the talks are press-reported and unclosed. Sources: `data/public_comps.csv`; company releases.[^comps][^db][^db-talks]*

### Why the market pays what it pays

```mermaid
flowchart LR
  G["Revenue growth<br/>(level and acceleration)"] --> M["EV / NTM revenue multiple"]
  D["Durability<br/>(NRR, RPO, cohort expansion)"] --> M
  GM["Gross margin structure<br/>(software vs hardware or COGS-heavy)"] --> M
  F["FCF margin and capex intensity"] --> M
  V["Revenue visibility<br/>(subscription vs consumption vs project)"] --> M
  P["Platform vs point tool<br/>(attach, multi-product)"] --> M
  N["AI narrative premium<br/>(workload exposure, sentiment)"] --> M
  R["Rates and risk appetite<br/>(discount rate, index flows)"] --> M
  M --> X["Observed multiple"]
  S["Structure and liquidity<br/>(preferred terms, control, float)"] --> X
```

*Figure 37.6 — Valuation drivers. Fundamentals set the multiple. Structure and liquidity then separate the observed number (public quote, private mark, deal price) from the fundamental one. The regression captures only the first arrow.*

**Growth** matters because a revenue multiple is a compressed DCF. At a fixed terminal margin, a business growing 35% for five more years has about 4.5x today's revenue by year five (1.35⁵ ≈ 4.5), while one growing 15% has about 2x.

**Durability** decides how many of those years investors believe in. That is why net revenue retention, which is cohort analysis by another name, is the most watched KPI after growth itself. Two companies report it on different definitions ([Ch 36](ch36-unit-economics-kpis.md)):

- Snowflake's NRR, on a trailing two-year cohort of product revenue, rose to **129%** in Q3 FY2027 (Aug–Oct 2026) from 126%.
- MongoDB's net ARR expansion rate, an ARR snapshot, was **121%** at 2026-10-31 (10-Q), down from 122% at 2026-07-31.

Both say the installed base alone grows each business by roughly a fifth to a quarter a year. Because the definitions differ, the gap between them means little. The *direction* does carry information. Snowflake's measure turned up as growth accelerated to 45%, while MongoDB's edged down as total growth slowed to 24%. The market priced exactly that divergence: 16.6x against 6.4x.[^sf][^mdb]

**Margin structure** sets the terminal FCF per dollar of revenue. A dollar of 80%-gross-margin software revenue can become 25–35 cents of FCF at maturity. A dollar of 68% revenue that includes hardware usually cannot, so investors pay fewer turns.

**Visibility** works the same way. Subscription revenue with a large remaining-performance-obligation backlog is a bond-like stream. Consumption revenue (Snowflake, Datadog, MongoDB Atlas) grows faster in good times but can swing quarter to quarter, and the market punishes guidance that hints at a swing. Datadog's shares fell about 19% on 2026-08-06 because the guide embedded reduced usage from its largest customer. They fell again, by as much as 14.6% intraday, on 2026-11-04, when the Q4 guide implied growth slowing from 35% to ~25% (press-reported).[^comps][^ddog]

**Platform breadth** lowers churn and raises attach, which is why Datadog still carries a large positive residual after its de-rating. ServiceNow, at −0.5x, now sits on the line: platform breadth no longer protects seat-priced software from the AI-agent discount.

**The AI premium** is real but selective. It has gone to companies whose revenue visibly rises with AI workloads, not to software as a category.

### Private marks versus public multiples

| Company | Latest mark | Date | Basis | Revenue reference (basis) | Implied multiple |
|---|---|---|---|---|---|
| Databricks | $236B ($4B round led by TPG), up from $190B post-money on 2026-08-13. The press had reported talks at ~$225B (WSJ, 2026-11-20) and ~$232B pre-money (Bloomberg, 2026-12-02)[^db-talks] | 2026-12-16 | company-stated; pre- or post-money not stated | >$8B run-rate, >70% growth (company-stated, Q3 FY2027)[^db-dec26] | ~29.5x run-rate; ~24x NTM (estimate, see [Ch 25](../04-company-deep-dives/ch25-databricks.md)). August: ~27x and ~22x |
| VAST Data | $30B | 2026-04-22 | company-stated | >$500M committed ARR exiting FY2026 (company-stated) | ≤~60x committed ARR |
| Mercor | $20B ($750M Series D) | 2026-11-10 | company-stated, via Reuters | No revenue disclosed with the round | n/d; doubles the $10B Series C of October 2025 |
| Modal Labs | $15.75B post-money ($750M Series D) | 2026-10-14 | press-reported valuation; company-stated run-rate | >$1B annualized run-rate, up from ~$300M in May 2026 | ≤~16x run-rate |
| ClickHouse | $15B | 2026-01-16 | press-reported | ~$250M annualized revenue, May 2026 (press-reported; four months after the round, so the multiple at pricing was higher) | ~60x |
| Temporal | $12.55B | 2026-09-14 | company-stated | >$250M annualized revenue (reported) | ~50x |
| Cyera | $12B ("over $12B" at the $400M Series G extension, 2026-09-22) | 2026-06-10 | company-stated | "~80x ARR" (press-reported, June 2026) | ~80x ARR |
| Supabase | $10.5B. The October 2026 $150M extension, led by GIC, disclosed no valuation | 2026-06-04 | press-reported | ~$170M ARR, May 2026 (Sacra estimate) | ~62x |
| Snorkel AI | $3.5B | 2026-09-22 | company-stated | ~$375M run-rate (company-stated) | ~9x |
| LangChain | $3B ($300M Series C) | 2026-11-13 | company-stated | No ARR disclosed; >7,000 organizations use LangSmith (company-stated) | n/d; ~2.4x the October 2025 mark |
| Fivetran + dbt Labs | no post-merger mark | closed 2026-06-01 | — | ARR "approaching $600M" (company-stated) | Last marks $5.6B (2021) + $4.2B (2022) ≈ 16x ARR (stale, illustrative) |
| Pinecone | $0.75B | 2023-04-27 | press-reported | n/d | n/d; no later priced round found |

*Figure 37.7 — Private marks and implied multiples. Multiples are our arithmetic on the cited numerator and denominator. Each mixes a post-money equity value with a run-rate or ARR denominator, so none is directly comparable with a public EV/NTM. The Supabase "$10.65B" figure carried in the last edition came from a single source and is withdrawn. Modal is AI compute rather than a data store; it is included as the AI-infrastructure reference point and is priced far below the data-store marks per dollar of run-rate. Source: `data/private_funding.csv`.[^db][^db-talks][^vast][^mercor][^modal][^ch][^temporal][^cyera][^supa][^snorkel][^langchain][^fivetran]*

![Horizontal bar chart of the latest private valuation marks for data and AI-data companies excluding Databricks. VAST Data leads at $30B, then Scale AI at $29B, Mercor at $20B, Modal Labs at $15.8B, ClickHouse at $15B, Temporal at $12.6B, Cyera at $12B and Supabase at $10.5B. Glean at $7.2B and Eon at $7B follow, with 2021–2022 marks such as Fivetran, Collibra, Cockroach Labs and dbt Labs further down and LangChain at $3B near the bottom](../assets/charts/private_marks_latest.png)

*Figure 37.8 — The private league table mixes late-2026 marks with stale 2021–2022 marks that have never been re-priced (Fivetran, Collibra, Cockroach Labs, dbt Labs). A stale mark is an option on a future round, not a price. Three of the top four marks are now AI-labor or AI-compute companies (Scale AI, Mercor, Modal), not data stores. The Eon mark ($7B, 2026-12-01) is company-stated. Source: `data/private_funding.csv`.*

![Line chart of Databricks valuation by round, flat around $38–43B from 2021 to 2023, then rising to $62B in late 2024, $134B in December 2025, $190B in August 2026 and $236B in December 2026](../assets/charts/databricks_valuation_timeline.png)

*Figure 37.9 — Databricks' mark rose 3.8x in 24 months, from $62B in December 2024 to $236B in December 2026. Over the same period its run-rate rose from about $3B (the company's projection for the quarter to January 2025, given with the $62B round) to more than $8B (company-stated). The run-rate multiple moved from ~21x to ~29.5x, so roughly three-quarters of the re-rating came from revenue and a quarter from multiple (our log decomposition). The December release does not say whether $236B is pre- or post-money. Source: `data/private_funding.csv`; see [Ch 25](../04-company-deep-dives/ch25-databricks.md).*

Why do private marks sit two to four times above public multiples for similar growth? Five reasons, roughly in order of importance.

1. **Run-rate versus NTM.** A run-rate annualizes the latest month or quarter, while NTM averages the next four quarters. For a company growing 60–200%, the gap is large. ClickHouse's "~60x" is about half that on a forward basis if growth holds.
2. **Preferred-stock structure.** The post-money price is set by a new class of preferred with a [liquidation preference](../glossary.md#liquidation-preference), so it overstates the value of every share. Cooley's Q1 2026 data show **98.2%** of venture deals used a 1x preference and **96.4%** were non-participating.[^cooley] That is the benign structure, but it still matters at the margin.
3. **Primary versus secondary.** More than half of VAST's $1B Series F went to selling employees and early holders. Mercor's Series D also funded an employee tender of undisclosed size (press-reported). Secondary prices can sit above or below primary, and tender-heavy rounds are partly liquidity events.[^vast][^mercor]
4. **Strategic investors.** NVIDIA (VAST, Mercor), hyperscalers and corporate venture arms such as Salesforce Ventures and MongoDB Ventures (LangChain) pay for ecosystem position as well as financial return. Their price is not a pure financial mark.
5. **Illiquidity and scarcity.** Late-stage crossover funds pay up for scarce exposure to category leaders they cannot buy in public markets. The usual illiquidity discount is overwhelmed by that scarcity.

**The reverse test: when a stale mark meets a buyer.** MongoDB's acquisition of Firebolt, a real-time analytics engine last priced at $1.4B in its 2022 Series C (press-reported), is the cleanest recent data point. MongoDB's 10-Q discloses total consideration of about **$164M in cash, net of about $85M of cash acquired**, for a deal that closed on 2026-11-16.[^firebolt] Even adding back the acquired cash, the buyer paid well under a fifth of the last private mark. The 2022 preferred holders' liquidation preferences decide who received what, which is exactly the put option described in the bridge below. A mark that has not been re-priced for four years is a claim on a future negotiation, not a price.

> **Bridge: fair-value hierarchy.** A Snowflake share is a **Level 1** input under ASC 820: a quoted price in an active market. A Databricks preferred share held by a mutual fund is **Level 3**: valued from unobservable inputs, typically by back-solving the latest round through an option-pricing model. The headline "$236B" is the Level 3 input with the least adjustment applied. The "$232B" that the press carried two weeks earlier was not even a Level 3 input: it was a reported negotiating position. Comparing either with a Level 1 EV/NTM is like comparing a mark-to-model book with a mark-to-market one. You can do it, but you have to name the model.

> **Bridge: liquidation preferences as options.** A 1x non-participating preferred share pays the greater of its money back or its as-converted common value. That equals common stock plus a put struck at the issue price. In a $236B round the put is far out of the money if the company exits at $300B and deep in the money at $100B. The [OPM backsolve](../glossary.md#opm-backsolve) prices that put explicitly, which is why 409A common valuations sit well below the headline round price. Firebolt shows the put being exercised: at an exit far below the last round, preferred holders recover first and common holders absorb the gap.

### Precedent transactions

| Announced | Acquirer → target | Deal value (basis) | Multiple | Multiple basis | Target growth at deal |
|---|---|---|---|---|---|
| 2023-07-31 | Francisco Partners / TPG → New Relic | $6.5B (disclosed) | ~6.7x | Annualized run-rate revenue $970.4M (press-reported); our arithmetic | ~12% |
| 2023-09-21 | Cisco → Splunk | $28B equity value (disclosed) | ~7.1x / ~5.7x | FY2024 (Feb 2023–Jan 2024) revenue guide midpoint $3.94B (company guidance, Aug 2023); forward revenue on analyst estimates | 14% (Q2 FY2024, quarter to 2023-07-31) |
| 2025-05-27 | Salesforce → Informatica | ~$8B equity value, net of existing stake (disclosed) | ~5x | NTM revenue (Breakingviews / LSEG); ~4.9x FY2024 revenue of $1.64B (equity value basis; ~5.2x on EV after adding $567M of net debt at 2025-03-31, our arithmetic) | ~3% |
| 2025-06-20 | Haveli → Couchbase | $1.5B (disclosed) | ~7.2x | FY2025 (Feb 2024–Jan 2025) revenue $209.5M (GAAP, 10-K); equity value; our arithmetic | 16% (FY2025) |
| 2025-10-21 | Veeam → Securiti AI | $1.725B (disclosed; completed 2025-12-11) | n/d | Revenue not disclosed | n/d |
| 2025-12-08 | IBM → Confluent | ~$11B EV (disclosed) | ~9.4x | FY2025 (calendar) GAAP revenue $1,166.7M; nearly complete at announcement, reported 2026-02 | 21% |
| 2026-02-23 | Everpure → 1touch | $125M cash (disclosed) | n/d | Capability deal; revenue not disclosed | n/d |
| 2026-05-04 | SAP → Dremio | ~€0.5B cash (disclosed in SAP's half-year report; ≈$590M, estimate) | n/d | Capability deal; closed 2026-07-06; revenue not disclosed | n/d |
| 2026-07-22 | Progress → Domo platform assets | $400M (disclosed; closed 2026-09-22) | ~1.3x | FY2026 (Feb 2025–Jan 2026) revenue ~$318M; asset deal; the seller is now Huckleberry.ai (HUCK), a cash-and-NOL shell | ~1% |
| 2026-08-13 | Dynatrace → Arize AI | $915M (disclosed; ~$815M cash; closed 2026-10-01) | n/d | Revenue not disclosed; adds ~200bp to Dynatrace's FY2027 ARR growth (company-stated) | n/d |
| 2026-10-15 | Proofpoint (Thoma Bravo) → Varonis | ~$6.3B transaction value (equity value ~$5.71B); closed 2026-12-28 | ~8.5x (~7.7x on equity value; ~8.1x SaaS ARR) | FY2026 (calendar 2026) revenue guide midpoint $737M; SaaS ARR $774.6M at Q3 2026; our arithmetic | 17–18% (Q2–Q3 2026) |
| 2026-11-17 | MongoDB → Firebolt | ~$164M cash, net of ~$85M cash acquired (disclosed in 10-Q; closed 2026-11-16) | n/d | Capability deal; last private mark $1.4B (2022, press-reported) | n/d |
| 2026-11-18 | Palo Alto Networks → Applied Compute | $4.5B all-stock (disclosed; pending) | ~45x | $100M annualized run-rate (company-stated, 2026-11-02); our estimate | n/d |
| 2026-11-23 | CrowdStrike → Zscaler | ~$43.9B EV (disclosed; all-stock; pending) | ~11.2x / ~13.1x | Zscaler FY2027 (Aug 2026–Jul 2027) revenue guide midpoint $3.92B / FY2026 revenue $3.35B (GAAP); our arithmetic | 25% (FY2026); 17–18% guided for FY2027 |

*Figure 37.10 — Precedent transactions. Control deals for scaled data assets cluster at 5–9.5x revenue on mixed bases. CrowdStrike–Zscaler, at ~11x forward revenue, is the first scaled deal in the table above 10x, and it is paid in stock. Capability deals (Dremio, Arize, 1touch, Firebolt) carry no revenue multiple. Applied Compute's ~45x run-rate is a price for AI talent and technology, not a revenue multiple anyone would apply to a scaled asset. Sources: `data/ma_deals.csv`, `data/public_comps.csv`, deal releases and filings.[^newr][^splk][^infa][^base][^cflt][^sap][^domo][^arize][^vrns][^firebolt][^panw][^crwd-zs][^comps]*

The pattern is consistent. Buyers pay a control premium over the *target's* undisturbed price, not over the sector leader's multiple. They also pay for growth they can underwrite. Confluent at 21% growth fetched ~9.4x, and Informatica at ~3% fetched ~5x. Both points sat close to the public regression line at the time.

Capability deals have no meaningful revenue multiple and should be valued as build-versus-buy decisions on time and talent:

- Tabular ~$2B
- Neon ~$1B
- Dynatrace–Arize $915M
- Dremio ~€0.5B
- MongoDB–Firebolt ~$164M net of cash
- Everpure–1touch $125M

[Ch 39](ch39-ma-history.md) covers the deal history.

**Reading CrowdStrike–Zscaler correctly.** The headline (~$43.9B EV, ~11x forward revenue, ~34% premium) looks like a break in the band. Two points put it in context.

1. **It is an [all-stock merger](../glossary.md#all-stock-merger).** Zscaler holders receive 1.135 CrowdStrike shares each and end up with ~15.9% of the combined company. The price is struck in CrowdStrike's own currency, so if that currency carries a premium multiple, part of the premium is paid in premium-priced paper and shared back with the sellers.
2. **It is a control premium on top of a sector premium.** The forward multiple is set against a ~17% guided grower with a ~23% FCF margin (FY2026), a Rule-of-40 score of about 40. Our current regression line puts a 17% grower at ~6.3x, so the deal price is roughly 1.8x the line. No cash buyer in the table has paid that.

The deal also extends a pattern Ch 33 and Ch 39 track. In about six weeks, security platforms committed ~$48.9B to data, AI and security assets: Zscaler, Applied Compute, Fiddler and Dreadnode (our sum of disclosed values).[^crwd-zs][^panw] For a data-asset seller, security buyers with high-multiple stock are now part of the bidder set, and they can clear above the cash-deal band without the price looking expensive *to them*.

## Design choices and trade-offs

| Method | When it works | Where it misleads | Use it for |
|---|---|---|---|
| EV/NTM revenue | Unprofitable or reinvesting growth companies; cross-sectional comps | Ignores margin structure; NTM proxies differ (guide vs TTM; late in the fiscal year the guide is nearly trailing) | First-pass screen and regression |
| EV/NTM gross profit | Comparing software with hardware-mix or COGS-heavy models | Gross margin definitions vary (GAAP vs non-GAAP, product vs total) | Normalizing Everpure, NetApp and Oracle against software |
| Growth-adjusted multiple | 15–60% growers in the same business model | Breaks at low or negative growth; ignores durability | Relative value within a group |
| Rule-of-40-adjusted multiple | Mature growth companies with real FCF | FCF is lumpy (inventory builds, prepayments) | Quality screen |
| EV/FCF or DCF | Profitable, predictable businesses | Terminal value dominates; small input changes swing it | Intrinsic anchor; board materials |
| Precedent transactions | Pricing a control deal | Different rate regimes, synergy cases and currencies (cash vs stock) | Bid ranges and fairness context |
| Private-round marks | Signal of investor appetite | Preferred terms, run-rate denominators, stale marks, unclosed "talks" | Never as a standalone price |

*Figure 37.11 — Valuation methods and their failure modes. Use at least two. The steelman for plain EV/revenue is that it is the only metric defined for most of the universe. The steelman against it is that it treats a 68%-margin dollar the same as an 85%-margin dollar.*

Converting Figure 37.1 to EV/gross profit narrows Everpure's discount to Snowflake slightly but does not close it (our arithmetic, mixing GAAP and non-GAAP margins as labelled):

| Company | EV/NTM revenue | Gross margin used | EV/gross profit | Turns of gross profit per point of growth |
|---|---|---|---|---|
| Snowflake | 16.6x | 72.6% (non-GAAP product) | ~22.9x | 0.53 (43% growth) |
| Everpure | 7.0x | 68.0% (GAAP) | ~10.3x | 0.20 (51% growth) |
| MongoDB | 6.4x | 74.6% (non-GAAP) | ~8.6x | 0.36 (24% growth) |

*Figure 37.12 — EV/gross profit for the three companies the chapter compares most often (our arithmetic on Figure 37.1). Adjusting for margin narrows Everpure's discount to Snowflake only slightly (2.4x to 2.2x) and lifts it further above MongoDB, yet per point of growth it remains the cheapest of the three: the discount is not a margin artefact.*

On a gross-profit basis Everpure now trades *above* MongoDB, but it grows more than twice as fast, so per point of growth it is still the cheapest of the three. The residual discount is about durability and mix, not margin alone.

## Who's who

| Role in valuation debates | Names | Why they matter |
|---|---|---|
| Public growth anchors | Snowflake, Datadog, MongoDB, Rubrik | Set the "software with 25–45% growth" reference multiple, which fell from the high teens to the low-to-mid teens in November 2026 |
| Outlier / narrative anchor | Palantir | Shows the ceiling when the AI narrative and profitability align |
| Infra and storage anchors | Everpure, NetApp, Nutanix | Hardware mix caps multiples despite AI-driven growth; the storage median is now the lowest group median |
| Mega-platform acquirers | IBM, Salesforce, SAP, Cisco, Microsoft, Alphabet, Oracle | Set strategic bid capacity; buy at 5–10x |
| Security-platform acquirers | CrowdStrike (Zscaler, Fiddler, Dreadnode), Palo Alto Networks (Applied Compute), Proofpoint / Thoma Bravo (Varonis) | Use premium-multiple stock or PE balance sheets to buy data and AI security; can clear above the cash-deal band |
| Private-equity buyers | Thoma Bravo (Proofpoint), Haveli, Francisco/TPG, Clearlake | Buy durable, slower growth at 5–8x |
| Private anchors | Databricks, VAST Data, Mercor, Modal, ClickHouse, Supabase, Cyera | Set expectations for "AI-native" data and AI-infrastructure assets |
| Multiple trackers | Clouded Judgement (Altimeter data), BVP Nasdaq Emerging Cloud Index, Meritech, Dealroom / multiples.vc | Index-level context for re-rating claims; check each tracker's universe before comparing |

*Figure 37.13 — Who sets the reference prices. For any target in this space, the bid range comes from the PE, strategic and security-platform rows, not from the private-anchor row.*

## History and trajectory

```mermaid
timeline
    title Software multiples, peak to compression to selective re-rating
    2020 : Snowflake IPO in September sets the data-platform growth benchmark
    2021 : High-growth cloud median near 37x NTM revenue in February
         : Cloud software median 16.5x NTM revenue in July
    2022 : Median compresses to about 5x by October as rates rise
    2023 : Take-privates and strategic deals at 6 to 7x revenue such as New Relic and Splunk
    2025 : Median about 5.6x in March, Informatica at about 5x and Confluent at about 9.4x
    2026 : Median 4.1x in January then an AI-disruption selloff in February
         : Databricks marked at 236B dollars while AI-exposed infra names re-rate
         : November de-rating takes Datadog from 21.5x to 14.1x
         : CrowdStrike agrees an all-stock deal for Zscaler at about 11x forward revenue
```

*Figure 37.14 — The arc. The 2025–26 "AI re-rating" is not a sector-wide multiple expansion. The median software multiple kept falling while capital concentrated in AI-exposed winners, and in November 2026 even some of those winners gave back part of their premium.*

The cloud-software median EV/NTM revenue multiple tracked by Clouded Judgement (Altimeter data) went through four reference points:

- **16.5x** in July 2021, with the high-growth cohort's median at **37.4x** in February 2021.[^cj21]
- About **5.0x** by October 2022, as rising rates compressed it.[^cj22]
- About **5.6x** in March 2025.
- **4.1x** at the end of January 2026, below the 2022 trough.[^cj25][^cj26]

A broader universe tells the same story at a lower level. Dealroom and multiples.vc track 1,303 listed business-software companies, small caps included. Their median EV/NTM revenue was **2.9x** in September 2025, **2.1x** in March 2026 and **2.2x** in September 2026, below the October 2023 trough of 2.3x.[^dealroom] BVP's Emerging Cloud Index site showed an average revenue multiple of **8.4x** on 2026-12-30. That is a simple mean of enterprise value to annualized revenue across 64 companies, and a few very high multiples pull it up: from the site's own company table we compute a median of **5.0x**, and on forward revenue a mean of 6.9x and a median of 4.3x (our arithmetic).[^bvp] Medians from different trackers are not interchangeable: universe, weighting and NTM source all differ.

Early 2026 added a new driver: the fear that AI agents would erode seat-based software. Coverage tied a sharp sell-off in early February to new agentic products from AI labs, with nearly $1 trillion of software and services market value reported lost (press-reported).[^saas] Over the same period, AI-exposed data and infrastructure names re-rated:

- NetApp's and Rubrik's market caps rose about 82% year on year.
- Snowflake re-accelerated.
- Private marks for Databricks, ClickHouse and VAST tripled.[^comps][^db][^ch][^vast]

November 2026 complicated that story. The median of our 24 comps fell 16% in a month. The biggest losers included three of the AI-exposed winners: Datadog, Rubrik and NetApp.

The lesson for 2026 is still **bifurcation**, but along a finer line. The market pays for *accelerating* exposure to AI data workloads, as with Snowflake at 45% product growth and NRR rising. It marks down AI exposure that comes with decelerating guidance (Datadog, MongoDB) or with falling gross margin (NetApp, Everpure). It keeps discounting seat-based applications, which is why application platforms (median 4.8x) trade below the operational-database and analytics groups despite similar or better margins.

### Worked example: pricing a $1B data-security business

Take an illustrative target with $1.0B of trailing revenue, 30% growth and an 80% gross margin. That implies NTM revenue of about $1.3B. What multiple would it command in public markets at the 2026-12-02 close?

| Method | Implied EV/NTM | Implied EV (on $1.3B NTM) | Comment |
|---|---|---|---|
| Full regression (n = 23): 4.22 + 0.120 × 30 | 7.8x | ~$10.2B | Held down by the C3.ai leverage point; 9.8x a month earlier |
| Regression ex-C3.ai (n = 22): 2.58 + 0.186 × 30 | 8.2x | ~$10.6B | Better fit (R² 0.43); 10.9x a month earlier |
| Data-security interpolation: Varonis 7.1x at 17% → Rubrik 12.1x at 38% | 10.2x | ~$13.3B | Peer-specific; Rubrik's cloud mix lifts the slope |
| Growth-adjusted at 0.32–0.39 turns per point (Rubrik–Snowflake) | 9.6–11.7x | ~$12.5–15.2B | Requires software-leader durability |
| Control precedent: Varonis 8.5x (transaction value ÷ CY2026 guide) at 18%; Confluent 9.4x (EV ÷ FY2025 revenue) at 21%; Zscaler ~11.2x (EV ÷ FY2027 guide) at ~17% guided | ~9–11x | ~$12–14B | What buyers have actually paid; mixed bases and currencies |

*Figure 37.15 — Worked example (illustrative; our arithmetic on `data/public_comps.csv`). A reasonable public range is now 8–10x NTM, about $10–13B of EV, against 10–12x ($13–16B) on the 2026-11-01 data. The same business lost roughly $3B of public value in a month with no change in its own numbers. The top end requires 120%+ NRR and a positive FCF margin.*

The 80% gross margin is in line with Rubrik (81.0% non-GAAP) and above Varonis (76.3% GAAP, TTM), so it supports the peer-group method. The swing factor is free cash flow. At a 15–20% FCF margin the Rule of 40 score is 45–50, and the upper half of the range is defensible. Burning cash would push it toward the regression line.

Two further points follow from the de-rating:

- **Control precedent now sits at or above the public range,** not below it. A seller with patience therefore has more reason to wait for a strategic or security-platform bidder than to accept a public-market reference.
- **A private round for the same business could still be priced well above both,** as Cyera's ~80x ARR mark shows. No strategic buyer in Figure 37.10 has paid that for a scaled asset.

### Everpure lens: what a re-rating would require

Everpure's 51% growth (GAAP total revenue, Q3 FY2027, quarter ended 2026-11-01) is real, but its composition explains the discount.

- **Revenue mix.** Product revenue grew **77%** to $947.8M, about 65% of the quarter. Subscription services grew **19%** to $512.0M.[^ep-q3]
- **What drove product demand.** In Q2, management attributed part of it to historic industry price increases and to hyperscale commitments.
- **Hyperscale timing.** A second top-five hyperscaler design win was secured in Q3. Shipments are expected around mid-calendar 2027, with minimal FY2027 contribution (company-stated; timing per the press-reported call transcript).
- **Gross margin.** Non-GAAP gross margin fell to **69.2%** from 74.1% a year earlier. Both segments' own margins fell (product 72.9% to 67.3%, subscription services 75.5% to 72.6%); the shift toward product explains only about 0.3 points (our arithmetic; segment figures sourced in [Ch 36](ch36-unit-economics-kpis.md)).
- **Cash flow.** Free cash flow recovered to **+$264.8M** (18.1% of revenue) after **−$238M** in Q2, and FY2026 FCF was $616M (16.8% of $3.66B revenue).[^ep-q2][^ep-10k]
- **Outlook.** Management raised FY2027 revenue guidance to $5.20–5.21B (+42%). At its 2026-09-23 Financial Analyst Meeting it gave a preliminary FY2028 outlook of $7.0–7.3B revenue and $1.7–1.9B non-GAAP operating income, which the company says is not formal guidance.[^ep-fam]

Investors read that profile as AI-cycle hardware growth with lumpy working capital. They price it at twice storage peers but well below software.

| What investors would need to see | Today (public data) | Software-multiple reference |
|---|---|---|
| Durability of growth after price and hyperscale tailwinds | FY2027 guide ~42% (5.205 ÷ 3.66); FY2028 preliminary outlook +39–45% (company-stated, not guidance) | Snowflake at 43% with NRR rising to 129%; Rubrik at 38% |
| Recurring and software mix | Subscription services ~35% of Q3 revenue; subscription ARR $2.2B, +20%. The three new growth vectors (Modern Data Software, Scale AI, Hyperscale Solutions) are targeted at ~20% of revenue by FY2030 (company-stated) | Rubrik: cloud ARR ~89% of subscription ARR |
| Gross margin | 68.0% GAAP / 69.2% non-GAAP (Q3 FY2027), down from 74.1% non-GAAP a year earlier | 75–85% (Snowflake, Datadog, Rubrik, GitLab) |
| Disclosed software KPIs | No standalone ARR for Modern Data Software or Data Intelligence (1touch); no NRR disclosed | NRR, cloud ARR, RPO disclosed every quarter |
| FCF conversion | FY2026 16.8%; Q3 FY2027 18.1%; TTM 7.2% after the negative Q2 | 15–25% FCF margin alongside growth |

*Figure 37.16 — Options a strategy team might evaluate, based on public information. The table lists the observable milestones that would move Everpure from "best-in-class storage" (7.0x) toward the software line (~10.3x at Q3 growth). That move is worth roughly $17B of EV at constant NTM revenue (our arithmetic). On the full-year growth rate (42%), the line gives ~9.2x and the gap is ~2.2 turns, about $12B.*

The arithmetic is unforgiving on one point. Data-management software acquired at small scale, such as 1touch at $125M, cannot move a $36B EV through its own revenue. It moves the multiple only if it changes how investors classify the *whole* revenue base. That means attach rates, subscription mix and disclosed KPIs that let analysts model Everpure's recurring revenue the way they model Rubrik's or MongoDB's.

The FY2030 target for the new growth vectors is the first public frame for that reclassification. A separately disclosed Modern Data Software ARR with a retention rate would be the KPI that tests it.

Storage peers show the counterweight. NetApp's 35% growth now earns only 3.5x, because investors expect all-flash demand and pricing to normalize and gross margin to stay compressed.

## Numbers that matter

| Metric | Value | Basis | Source / date |
|---|---|---|---|
| Regression slope, EV/NTM on growth (ex-Palantir) | 0.12x per point; intercept 4.2x; R² 0.30 (n = 23) | Our calculation | `data/public_comps.csv`, close 2026-12-02 |
| Same, ex-Palantir and C3.ai | 0.19x per point; intercept 2.6x; R² 0.43 (n = 22) | Our calculation | same |
| Median EV/NTM of the 24 comps | 6.7x (October 2026 snapshots) → 5.6x (2026-12-02) | Our calculation | same; prior values from the 2026-11-01 edition |
| Snowflake EV/NTM | 16.6x at 43% growth | NTM = FY2027 product guide ($6,232M) grossed up to total revenue (estimate); pre-release close | 2026-12-02[^sf] |
| Datadog EV/NTM | 14.1x at 35% growth (21.5x on 2026-10-02) | FY2026 guide proxy | 2026-12-02[^ddog] |
| Palantir EV/revenue | 50.7x FY2026 guide (NTM proxy); 59.4x TTM; ~41x annualized Q4 guide | Market data; our arithmetic | 2026-12-02[^pltr] |
| Everpure EV/NTM | ~7.0x (EV $36.31B; NTM $5.205B) at 51% growth | FY2027 guide midpoint | 2026-12-02[^ep-stock] |
| Everpure gap to regression line | ~3.3x ≈ $17B EV (~2.2x ≈ $12B on 42% full-year growth) | Our arithmetic | — |
| Databricks private mark | $236B on >$8B run-rate ≈ 29.5x; August round $190B on >$7B ≈ 27x | Company-stated; multiples are our arithmetic | 2026-12-16; 2026-08-13[^db-dec26][^db] |
| Mercor / Modal marks | $20B / $15.75B (≤~16x >$1B run-rate) | Company-stated via Reuters / press-reported | 2026-11-10 / 2026-10-14[^mercor][^modal] |
| ClickHouse / Supabase / VAST marks | $15B / $10.5B / $30B ≈ 60x revenue or ARR | Press-reported or company-stated; our arithmetic | 2026[^ch][^supa][^vast] |
| CrowdStrike → Zscaler | ~$43.9B EV ≈ 11.2x FY2027 guide midpoint; ≈ 13.1x FY2026 revenue | Disclosed value; our multiples | Announced 2026-11-23; pending[^crwd-zs] |
| Confluent → IBM | ~$11B EV ≈ 9.4x FY2025 GAAP revenue ($1,166.7M) | Disclosed value; our multiple | Announced 2025-12-08; closed 2026-03-17[^cflt] |
| Varonis → Proofpoint | ~$6.3B transaction value ≈ 8.5x CY2026 guide midpoint; ~$5.71B equity value ≈ 7.7x | Disclosed values; our multiples | Announced 2026-10-15; closed 2026-12-28[^vrns] |
| MongoDB → Firebolt | ~$164M cash net of ~$85M cash acquired, against a $1.4B 2022 private mark | Disclosed (10-Q); mark press-reported | Closed 2026-11-16[^firebolt] |
| Informatica → Salesforce | ~$8B ≈ 5x NTM | Disclosed value; LSEG multiple | 2025-05-27[^infa] |
| Cloud-software median EV/NTM | 16.5x (Jul 2021) → 5.0x (Oct 2022) → 4.1x (Jan 2026) | Clouded Judgement (Altimeter data) | [^cj21][^cj22][^cj26] |
| Listed business-software median EV/NTM (1,303 companies) | 2.9x (Sep 2025) → 2.2x (Sep 2026) | Dealroom / multiples.vc | Updated 2026-10-29[^dealroom] |
| Venture terms: 1x preference / non-participating | 98.2% / 96.4% of deals | Cooley Q1 2026 | 2026-04-29[^cooley] |

*Figure 37.17 — Numbers that matter. Every multiple carries its as-of date and basis. When a deck drops the basis, ask for it.*

## Storage bridge

Storage vendors face a structural multiple ceiling. Their gross margin includes NAND, controllers and chassis, and their growth is exposed to component-price cycles that investors discount. NetApp at 35% growth trades at 3.5x and Everpure at 51% at 7.0x. Rubrik, which sells data-protection software that runs on others' hardware, trades at 12.1x even after a 24% de-rating.

November 2026 sharpened the point. Both storage vendors posted their fastest growth in years and raised guidance, and both multiples fell. In both releases gross margin moved the wrong way as the mix shifted toward product. The companion *Everpure Tech Atlas* covers the hardware economics. The valuation point here is that moving up the stack changes the multiple only when it changes the revenue mix that investors model.

## Conversation playbook

**Three questions for product managers (pricing and revenue quality)**

1. "What share of next year's revenue is already contracted, as RPO or committed spend, versus consumption you expect to land?" *A good answer* gives a range and explains how committed contracts convert to consumption, and why that visibility should earn a multiple.
2. "How does net revenue retention differ between customers who adopt two or more products and single-product customers?" *A good answer* quantifies the platform effect, because multi-product attach is what moves a company from point-tool to platform multiple.
3. "Which part of this year's growth is price, and which is volume?" *A good answer* separates list-price changes and component pass-through from unit or usage growth. Investors capitalize the second, not the first.

**Three questions for engineers (cost-to-serve and margin)**

1. "What drives gross margin on the managed service: cloud compute, storage, egress, or support?" *Good:* a cost stack with the levers named (utilization, tiering, reserved capacity).
2. "If AI agents run most queries, does cost per customer rise faster than revenue per customer?" *Good:* a clear view of whether agentic workloads are priced on the same consumption units that drive cost.
3. "How much of the product would run unchanged on customer-owned infrastructure?" *Good:* an honest answer about whether margin depends on the vendor's own fleet, which affects how investors classify the revenue.

**What good answers sound like.** They name the basis ("EV/NTM on guidance, as of…"), separate run-rate from recognized revenue, and say what would make the multiple wrong. For example: "16.6x is fair if consumption growth holds above 35% through FY2028 and NRR keeps rising; Datadog shows what one soft guide does to that multiple."

**Don't say this**

- "Databricks is at 29.5x, so Snowflake is cheap at 17x." The bases differ: a private preferred price on a run-rate versus public EV on NTM guidance.
- "Databricks is worth $190B." That was the August 2026 round. The latest mark is $236B, announced 2026-12-16 (company-stated); it is a preferred-share price, not a market value.
- "Software multiples re-rated on AI." The median fell to 4.1x in January 2026, and our 24 comps lost another 16% in November. A narrow set of AI-exposed names re-rated, and some of them gave part of it back.
- "We'll get a software multiple once we own a software company." Multiples follow the revenue mix investors can model, not the org chart.
- "Palantir proves the market pays 60x for 90%+ growth." 59.4x is EV/TTM. On guidance it is ~51x, and on the annualized Q4 guide ~41x, roughly 0.4–0.5 turns per point. The outlier is the growth level and the duration the price assumes. Build a model on the line, not the outlier.
- "Zscaler went for 11x, so data-security assets are worth 11x." It was an all-stock deal between two premium-multiple companies. Cash buyers have paid 5–9x.
- "The private round sets the price." It sets the price of one class of preferred stock with downside protection, and Firebolt shows how far below the round an exit can land.

## Going deeper

> **Going deeper (L3).** Fit the regression in logs (ln EV/NTM on growth and FCF margin) to cut heteroskedasticity and the influence of outliers. Add a gross-margin term to test whether margin explains the infrastructure residuals. On the 2026-12-02 data, NetApp and Everpure, the two largest negative residuals, are also the two companies whose gross margins fell most year on year, which is a testable hypothesis. Re-run the fit on an annualized next-quarter guide (the notes column of `data/public_comps.csv` gives it for the fast growers) to see how much of Palantir's and Everpure's position is a basis artefact. For private marks, reproduce an OPM backsolve. Model each share class's payoff as a call spread on exit equity value, solve for the equity value that prices the latest preferred, then read off common. Damodaran's annual industry multiples datasets and Meritech's public comps pages make useful cross-checks against `data/public_comps.csv`.

## Key terms

- [NTM revenue multiple](../glossary.md#ntm-revenue-multiple) — enterprise value divided by next-twelve-months revenue, usually from guidance or consensus.
- [Enterprise value](../glossary.md#enterprise-value) — equity value plus debt minus cash, the value of the operating business.
- [Rule of 40](../glossary.md#rule-of-40) — revenue growth % plus FCF (or operating) margin %; a balance test of growth and profitability.
- [Growth-adjusted multiple](../glossary.md#growth-adjusted-multiple) — EV/NTM revenue divided by growth rate; turns paid per point of growth.
- [Net revenue retention](../glossary.md#net-revenue-retention) — revenue from a prior-year customer cohort today divided by that cohort's revenue a year ago.
- [Revenue run-rate](../glossary.md#revenue-run-rate) — the latest month or quarter annualized; not recognized revenue.
- [Post-money valuation](../glossary.md#post-money-valuation) — the round price per share times fully diluted shares after the round.
- [Liquidation preference](../glossary.md#liquidation-preference) — preferred holders' right to get their money back before common in a sale.
- [OPM backsolve](../glossary.md#opm-backsolve) — an option-pricing method that infers the value of each share class from the latest round price.
- [Fair value hierarchy](../glossary.md#fair-value-hierarchy) — ASC 820's Level 1/2/3 ranking of valuation inputs by observability.
- [Precedent transaction](../glossary.md#precedent-transaction) — a completed or announced M&A deal used to benchmark a control price.
- [Control premium](../glossary.md#control-premium) — the amount a buyer pays above the undisturbed share price to gain control.
- [All-stock merger](../glossary.md#all-stock-merger) — a combination paid entirely in the acquirer's shares, so the price depends on the acquirer's own valuation.
- Exchange ratio — the number of acquirer shares each target share receives in a stock deal (1.135 in CrowdStrike–Zscaler).
- [Take-private](../glossary.md#take-private) — an acquisition, usually by private equity, that delists a public company.
- [Deal spread](../glossary.md#deal-spread) — the gap between a target's trading price and the agreed deal price.
- [Multiple compression](../glossary.md#multiple-compression) — a fall in valuation multiples independent of fundamentals.
- [Secondary sale](../glossary.md#secondary-sale) — existing holders selling shares, with no new money reaching the company.

## Sources

[^comps]: AI Data Atlas dataset `data/public_comps.csv`. Market capitalization and EV from Stock Analysis statistics pages (e.g., https://stockanalysis.com/stocks/ddog/statistics/), close 2026-12-02, which draw on S&P Global data; growth, margins and guidance from each company's latest earnings release as cited in the row; FCF margin = TTM FCF ÷ TTM revenue for every row except Teradata; retrieved 2026-12-03. Prior-snapshot multiples (2026-10-01 to 2026-10-30) as published in the 2026-11-01 edition of this chapter. Datadog's 2026-08-06 share fall: Datadog Q2 2026 release, https://www.sec.gov/Archives/edgar/data/0001561550/000162828026053829/ex-991x20260630x8k.htm, published 2026-08-06; retrieved 2026-11-01.
[^sf]: Snowflake Inc., Form 8-K Ex. 99.1, "Snowflake Reports Financial Results for the Third Quarter of Fiscal 2027," https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000046/fy2027q3earnings.htm, published 2026-12-02 (product revenue $1,681.7M, +45%; total revenue $1,735.4M, +43%; NRR 129%; FY2027 product revenue guide $6,232M); Stock Analysis, SNOW statistics, https://stockanalysis.com/stocks/snow/statistics/, close 2026-12-02; retrieved 2026-12-03. FY2027 = Feb 2026–Jan 2027.
[^mdb]: MongoDB, Inc., "MongoDB, Inc. Announces Third Quarter Fiscal 2027 Financial Results," https://investors.mongodb.com/news-releases/news-release-details/mongodb-inc-announces-third-quarter-fiscal-2027-financial, published 2026-12-01 (revenue $781.7M, +24%; Atlas +29%); MongoDB, Inc., Form 10-Q for the quarter ended 2026-10-31, https://www.sec.gov/Archives/edgar/data/1441816/000162828026076464/mdb-20261031.htm, filed 2026-12-01 (net ARR expansion rate 121%; Atlas 77% of quarterly revenue); Form 10-Q for the quarter ended 2026-07-31, https://www.sec.gov/Archives/edgar/data/1441816/000162828026059830/mdb-20260731.htm, filed 2026-09-01 (net ARR expansion rate 122%); retrieved 2026-12-03.
[^ddog]: Datadog, Inc., Form 8-K Ex. 99.1, Q3 2026 results, https://www.sec.gov/Archives/edgar/data/0001561550/000162828026069792/ex-991x20260930x8k.htm, published 2026-11-04 (revenue $1,197.1M, +35%; Q4 guide $1.19–1.20B); The Motley Fool, "Why Datadog Stock Took a Dive Today," https://www.fool.com/investing/2026/11/04/why-datadog-stock-took-a-dive-today/, published 2026-11-04 (intraday fall of up to 14.6%, press-reported); Zacks, "Datadog Q2 Earnings and Revenues Surpass Estimates," https://www.zacks.com/stock/news/2971162/datadog-q2-earnings-and-revenues-surpass-estimates-rise-yy, published 2026-08 (trailing NRR low-120s, press-reported); retrieved 2026-12-03.
[^pltr]: Palantir Technologies Inc., Form 8-K Ex. 99.1, Q3 2026 results, https://www.sec.gov/Archives/edgar/data/0001321655/000132165526000045/a2026q3ex991pressrelease.htm, published 2026-11-02 (revenue $2,313.4M, +96%; US commercial $984M, +148%; adjusted operating margin 62%; adjusted FCF $1.216B; Rule of 40 score 158, company-defined as growth plus adjusted operating margin; FY2026 guide $8.530–8.534B; Q4 guide $2.649–2.653B); Stock Analysis, PLTR statistics, https://stockanalysis.com/stocks/pltr/statistics/, close 2026-12-02; retrieved 2026-12-03. EV/NTM 50.7x, EV/TTM 59.4x and ~41x on the annualized Q4 guide are our arithmetic.
[^rbrk]: Rubrik, Inc., "Rubrik Reports Second Quarter Fiscal Year 2027 Financial Results," https://www.rubrik.com/company/newsroom/press-releases/26/rubrik-reports-second-quarter-fiscal-year-2027-financial-results, published 2026-08 (non-GAAP gross margin 81.0%); StorageNewsletter, https://www.storagenewsletter.com/2026/08/28/rubrik-fiscal-2q27-financial-results/, published 2026-08-28; retrieved 2026-11-01. No Q3 FY2027 release found by 2026-12-03.
[^ep-q3]: Everpure, Inc., Form 8-K Ex. 99.1, "Everpure Announces Third Quarter Fiscal 2027 Financial Results," https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm, published 2026-11-18 (revenue $1,459.8M, +51%; product $947.8M, +77%; subscription services $512.0M, +19%; GAAP gross margin 68.0%, non-GAAP 69.2%; FCF $264.8M; subscription ARR $2.2B; RPO $4.2B; FY2027 guide $5.20–5.21B; second top-five hyperscaler design win); retrieved 2026-12-03. FY2027 = Feb 2026–early Feb 2027.
[^ep-fam]: Everpure, "Everpure's Expanding Business Model Fuels New Long-Term Outlook," https://www.everpuredata.com/company/newsroom/press-releases/expanding-business-model-fuels-new-long-term-outlook.html, published 2026-09-23 (preliminary FY2028 outlook: revenue $7.0–7.3B, non-GAAP operating income $1.7–1.9B; four growth vectors; new vectors ~20% of revenue by FY2030; company-stated, not formal guidance); The Motley Fool, "Everpure (P) Q3 2027 Earnings Call Transcript," https://www.fool.com/earnings/call-transcripts/2026/11/19/everpure-p-q3-2027-earnings-call-transcript/, published 2026-11-19 (outlook reiterated; hyperscaler shipment timing; press-reported transcript); retrieved 2026-12-03. FY2028 ≈ Feb 2027–Jan 2028.
[^ep-q2]: Everpure, Inc., "Everpure Announces Second Quarter Fiscal 2027 Financial Results," https://investor.everpuredata.com/news-and-events/press-releases/press-release-details/2026/Everpure-Announces-Second-Quarter-Fiscal-2027-Financial-Results/default.aspx, published 2026-08-26; Pulse 2.0, "Everpure: Revenue Jumps 38% As Product Sales Rise 54%…," https://pulse2.com/everpure-revenue-jumps-38-as-product-sales-rise-54-but-free-cash-flow-swings-to-negative-238-million/, published 2026-08; Nasdaq, "Everpure Q2 Earnings Call Highlights," https://www.nasdaq.com/articles/everpure-q2-earnings-call-highlights, published 2026-08 (price increases); retrieved 2026-11-01.
[^ep-10k]: Everpure, Inc., Form 10-K for fiscal year ended 2026-02-01, https://www.sec.gov/Archives/edgar/data/1474432/000147443226000027/pstg-20260201.htm, filed 2026-03-25 (total revenue $3,662.8M, GAAP), and Form 8-K Ex. 99.1, Q4 FY2026 results, https://www.sec.gov/Archives/edgar/data/1474432/000147443226000015/pstg-ex991q4fy2026.htm (FCF $616M, non-GAAP), published 2026-02-25; retrieved 2026-11-01. FCF margin 16.8% is our arithmetic.
[^ep-stock]: Stock Analysis, Everpure (NYSE: P, formerly PSTG) statistics, https://stockanalysis.com/stocks/p/statistics/, close 2026-12-02 ($111.62 per share; market cap $37.19B; EV $36.31B); retrieved 2026-12-03. NTM = FY2027 revenue guidance midpoint of $5.20–5.21B (company guidance, 2026-11-18). Alternative bases (estimates): Q4 FY2027 guide $1.50–1.52B × 4 ≈ $6.04B → ~6.0x; FY2028 outlook midpoint $7.15B → ~5.1x.
[^db-dec26]: Databricks, "Databricks Surpasses $8 Billion Revenue Run-Rate, Growing >70% Year-Over-Year," https://www.databricks.com/company/newsroom/press-releases/databricks-surpasses-8-billion-revenue-run-rate-growing-70-year, published 2026-12-16; retrieved 2026-12-30. Company-stated and unaudited; $4B at a $236B valuation, led by TPG. The release does not say whether $236B is pre- or post-money. Multiples on it are our arithmetic. Bloomberg had reported ~$232B pre-money; adding $4B gives $236B, which points to a post-money figure (our inference). ~24x NTM assumes run-rate growth of 50% from $8B to $12B, midpoint $10B.
[^db]: Databricks, "Databricks Grows >80% YoY, Surpasses $7B Revenue Run-Rate…," https://www.databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales, published 2026-08-13; retrieved 2026-11-01. Company-stated, unaudited.
[^db-talks]: Bloomberg, "Databricks in Talks for $232 Billion Value With New Funding," https://www.bloomberg.com/news/articles/2026-12-02/databricks-in-talks-for-232-billion-value-with-new-funding, published 2026-12-02 (paywalled; details via Sulat, https://news.sulat.com/2026/12/03/databricks-funding-round/, published 2026-12-03: $2–3B raise, TPG in discussions to lead, ~$232B pre-money); The Next Web, "Databricks in early talks to raise at a $225bn valuation, WSJ reports," https://thenextweb.com/news/databricks-valuation-225bn-funding-talks-ghodsi-ipo, published 2026-11-21 (growth "70% to 80%" per CEO); retrieved 2026-12-03. Press-reported; no round closed by 2026-12-03. Implied multiples are our arithmetic on the >$7B run-rate.
[^mercor]: Reuters via Investing.com, "AI training startup Mercor valued at $20 billion in latest funding round," https://www.investing.com/news/stock-market-news/ai-training-startup-mercor-valued-at-20-billion-in-latest-funding-round-5016179, published 2026-11-10; retrieved 2026-12-03. Valuation per the company's statement; pre- vs post-money and tender size not disclosed.
[^modal]: The Next Web, "Modal raises $750M at $15.75bn valuation as run rate tops $1bn," https://thenextweb.com/news/modal-750m-series-d-15-75bn-valuation, published 2026-10-14; TechCrunch, "Source: Inference provider Modal Labs closing in on $750M round at $15.75B valuation," https://techcrunch.com/2026/09/28/source-inference-provider-modal-labs-closing-in-on-750m-round-at-15-75b-valuation/, published 2026-09-28; retrieved 2026-12-03. Run-rate company-stated (CEO, via press); valuation press-reported.
[^langchain]: LangChain, "Series C," https://www.langchain.com/blog/series-c, published 2026-11-13; The Next Web, https://thenextweb.com/news/langchain-300m-series-c-3bn-valuation-capitalg-langsmith, published 2026-11-16; retrieved 2026-12-03. Company-stated.
[^ch]: AP via Standard-Journal, ClickHouse $400M Series D at $15B, https://www.standard-journal.com/ap/business/article_fc7656bf-059e-533c-9dae-7646b95fb9eb.html, published 2026-01-16; TechCrunch, "ClickHouse triples annualized revenue to $250M…," https://techcrunch.com/2026/05/27/clickhouse-triples-anualized-revenue-to-250m-charting-a-path-toward-an-ipo/, published 2026-05-27; retrieved 2026-11-01. Press-reported. No later priced round found by 2026-12-03.
[^temporal]: The Next Web, "Temporal raises $550M Series E at $12.55B valuation," https://thenextweb.com/news/temporal-550m-series-e-12-55bn-valuation-lightspeed, published 2026-09-14; retrieved 2026-11-01.
[^cyera]: Cyera, "Cyera raises $600 million at $12 billion valuation…," https://www.cyera.com/press-releases/cyera-raises-600-million-at-12-billion-valuation-to-continue-building-the-trust-layer-for-the-ai-era, published 2026-06; Goldman Sachs Asset Management, press release on a $400M investment in Cyera ("valued at over $12 billion"), https://am.gs.com/en-au/advisors/news/press-release/2026/cyera-goldman-sachs-400m-investment-agentic-enterprise, published 2026-09-22; SecurityWeek, "Cyera Raises $600 Million at $12 Billion Valuation," https://www.securityweek.com/cyera-raises-600-million-at-12-billion-valuation/amp/, published 2026-06-10 (~80x ARR, press-reported); retrieved 2026-12-03.
[^supa]: Orrick, "Supabase Raises $500 Million at $10.5 Billion Valuation…," https://www.orrick.com/en/News/2026/06/Supabase-Raises-500-Million-at-10-5-Billion-Valuation-to-Accelerate-Lead-in-Agentic-Infrastructure, published 2026-06; SiliconANGLE, "Database startup Supabase raises $150M, acquires Turso," https://siliconangle.com/2026/10/02/database-startup-supabase-raises-150m-acquires-turso/, published 2026-10-02; Verdict, https://www.verdict.co.uk/supabase-150m-funding-turso-acquisition/, published 2026-10-05 (GIC lead; no valuation disclosed); Sacra, Supabase profile (ARR estimate ~$170M, May 2026), https://sacra.com/c/supabase/, accessed 2026-11-01; retrieved 2026-12-03.
[^vast]: VAST Data, "VAST Series F Financing at $30 Billion Valuation," https://www.vastdata.com/press-releases/vast-series-f-financing-at-30-billion-valuation, published 2026-04-22 (>$500M committed ARR exiting FY2026; >$4B cumulative bookings; company-stated); Quartz, https://qz.com/nvidia-vast-data-series-f-billion-valuation-042226, published 2026-04-22; retrieved 2026-11-01.
[^snorkel]: Snorkel AI, "Snorkel AI raises $350M to scale the data factory for frontier AI," https://snorkel.ai/press/snorkel-ai-raises-350m-to-scale-the-data-factory-for-frontier-ai/, published 2026-09-22; retrieved 2026-11-01.
[^fivetran]: Fivetran, "Fivetran and dbt Labs complete merger…," https://www.fivetran.com/press/fivetran-dbt-labs-complete-merger-to-create-the-data-infrastructure-for-trusted-ai-agents, published 2026-06-01; Sacra, Fivetran and dbt profiles (2021 and 2022 marks), https://sacra.com/c/fivetran/ and https://sacra.com/c/dbt/; retrieved 2026-11-01.
[^cooley]: Cooley LLP, "Q1 2026 Venture Financing Report," https://cooley.com/news/insight/2026/2026-04-29-q1-2026-venture-financing-report, published 2026-04-29; retrieved 2026-11-01. Percentages as summarized by JD Supra, https://www.jdsupra.com/legalnews/q1-2026-venture-financing-report-39-9b-4833136/.
[^firebolt]: MongoDB, Inc., Form 10-Q for the quarter ended 2026-10-31, Note 12 (Subsequent Events), https://www.sec.gov/Archives/edgar/data/1441816/000162828026076464/mdb-20261031.htm, filed 2026-12-01 (Firebolt acquired 2026-11-16 for total cash consideration of ~$164M net of ~$85M cash acquired, subject to adjustments); MongoDB, "MongoDB acquires Firebolt," https://mongodb.com/company/blog/news/mongodb-acquires-firebolt, published 2026-11-17; Calcalist, https://www.calcalistech.com/ctechnews/article/anq8b3yg3, published 2026-11-17 ($1.4B 2022 valuation, press-reported); retrieved 2026-12-03.
[^newr]: CNBC, "Francisco Partners, TPG to take New Relic private in $6.5 billion deal," https://www.cnbc.com/2023/07/31/francisco-partners-tpg-to-take-new-relic-private-in-6-billion-deal.html, published 2023-07-31; TechCrunch (annualized run-rate revenue $970.4M, 12% growth), https://techcrunch.com/?p=2576463, published 2023-07-31; retrieved 2026-11-01.
[^splk]: Splunk Inc., "Splunk Announces Fiscal Second Quarter 2024 Financial Results," Business Wire, https://www.businesswire.com/news/home/20230822966437/en, published 2023-08-22 (total revenue $911M vs $798.8M, ~14%; FY2024 revenue guide raised to $3.925–3.95B; total ARR $3.858B); Tomasz Tunguz, "Splunk Cisco Acquisition," https://tomtunguz.com/splunk-cisco-acquisition/, published 2023-09 (~5.7x forward revenue); Bloomberg via Yahoo, "Cisco to Buy Splunk for $28 Billion…," https://uk.news.yahoo.com/cisco-buy-splunk-28-billion-155459767.html, published 2023-09-21; retrieved 2026-12-03. The ~7.1x figure is our arithmetic on the guide midpoint.
[^infa]: Reuters Breakingviews via LSEG, "Salesforce's return to M&A fits its sedate remodel," https://lipperalpha.refinitiv.com/2025/05/breakingviews-salesforces-return-to-ma-fits-its-sedate-remodel, published 2025-05-27 (~5x NTM revenue, LSEG data); Briefing.com, https://briefing.com/story-stocks/archive/2025/5/27/salesforce-climbs-higher-as-informatica-acquisition-sets-clear-path-for-more-scalable-ai-(crm), published 2025-05-27 (FY2024 revenue $1.64B); retrieved 2026-11-01.
[^base]: Couchbase, Inc., Form 10-K for fiscal year ended 2025-01-31, https://www.sec.gov/Archives/edgar/data/1845022/000184502225000026/base-20250131.htm, filed 2025-03-25 (total revenue $209,466K vs $180,037K, +16%); Couchbase, "Haveli Investments Completes Acquisition of Couchbase," https://www.couchbase.com/press-releases/haveli-investments-completes-acquisition-of-couchbase/, published 2025-09-24; The Register, "Private equity types to snap up NoSQL biz Couchbase," https://www.theregister.com/2025/06/23/private_equity_snaps_up_nosql/, published 2025-06-23; retrieved 2026-12-03.
[^cflt]: IBM, Form 10-Q for quarter ended 2026-03-31, https://www.sec.gov/Archives/edgar/data/0000051143/000005114326000038/ibm-20260331.htm; Confluent, Form 10-K FY2025, https://www.sec.gov/Archives/edgar/data/1699838/000169983826000006/cflt-20251231.htm, published 2026-02; retrieved 2026-11-01.
[^sap]: SAP SE, Form 6-K Ex. 99.2, Half-Year Report 2026, https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm, published 2026-07-23 (Dremio cash consideration ~€0.5B; closed 2026-07-06); retrieved 2026-12-03. USD conversion is an estimate (`data/ma_deals.csv`).
[^domo]: Domo, Inc., "Domo Completes Sale to Progress Software; Huckleberry Begins the Next Chapter," Business Wire, https://secure.businesswire.com/news/home/20260922057952/en/Domo-Completes-Sale-to-Progress-Software-Huckleberry-Begins-the-Next-Chapter, published 2026-09-22; Nasdaq Trader notice (DOMO → HUCK effective 2026-09-24), https://www.nasdaqtrader.com/TraderNews.aspx?id=ECA2026-672, published 2026-09-23; Progress Software via GlobeNewswire, https://www.financialcontent.com/article/gnwcq-2026-9-22-progress-software-completes-acquisition-of-domos-ai-and-data-platform-business, published 2026-09-22; retrieved 2026-12-03.
[^arize]: Dynatrace, "Dynatrace intends to acquire Arize," https://www.dynatrace.com/news/press-release/dynatrace-intends-to-acquire-arize/, published 2026-08-13; "Dynatrace completes acquisition of Arize," https://dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize, published 2026-10-01; Dynatrace Q2 FY2027 release via Finviz, https://finviz.com/news/414002/dynatrace-reports-second-quarter-fiscal-year-2027-financial-results, published 2026-11-03 (~200bp ARR contribution); retrieved 2026-12-03.
[^vrns]: Varonis Systems / Proofpoint, Form 8-K Ex. 99.1 (merger announcement), https://www.sec.gov/Archives/edgar/data/0001361113/000121390026109901/ea030861001ex99-1.htm, published 2026-10-15; Varonis, definitive proxy statement (DEFM14A), https://www.sec.gov/Archives/edgar/data/1361113/000121390026120640/ea0310652-03.htm, filed 2026-11-16 (virtual special meeting 2026-12-22; HSR notifications filed 2026-10-19); Varonis Q3 2026 release via Finviz, https://finviz.com/news/414720/varonis-announces-third-quarter-2026-financial-results, published 2026-11-03 (SaaS ARR $774.6M); retrieved 2026-12-03. The $6.3B headline is the transaction value; equity value is ~$5.71B. Multiples are our arithmetic. Closed 2026-12-28: Proofpoint press release, https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-completes-acquisition-varonis, published 2026-12-28; stockholder approval on 2026-12-22: Varonis Form 8-K, https://www.sec.gov/Archives/edgar/data/1361113/000121390026131948/ea0316198-8k_varonis.htm; retrieved 2026-12-30.
[^panw]: Palo Alto Networks, Form 8-K Ex. 99.2, https://www.sec.gov/Archives/edgar/data/0001327567/000132756726000030/ex992pressrelease_november.htm, published 2026-11-18 ($4.5B all-stock); CSO Online, "Palo Alto Networks bets $4.5B on enterprise AI with Applied Compute acquisition," https://csoonline.com/article/4250669/palo-alto-networks-bets-4-5b-on-enterprise-ai-with-applied-compute-acquisition.html, published 2026-11-18 ($100M run-rate, company-stated via press); retrieved 2026-12-03. PANW FY ends Jul 31.
[^crwd-zs]: Zscaler, Inc., Form 8-K Ex. 99.1 (joint announcement with CrowdStrike), https://www.sec.gov/Archives/edgar/data/0001713683/000119312526471211/d115803dex991.htm, published 2026-11-23 (1.135 CrowdStrike shares per Zscaler share; ≈$43.9B; ~84.1% / ~15.9% pro forma ownership); CrowdStrike, Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001535527/000110465926130785/tm2630454d1_ex99-1.htm, published 2026-11-23; Zscaler, "Zscaler Announces Strong Fourth Quarter and Fiscal 2026 Financial Results," via Finviz, https://finviz.com/news/388859/zscaler-announces-strong-fourth-quarter-and-fiscal-2026-financial-results, published 2026-09-03 (FY2026 revenue $3,352.5M, +25%; FCF $779.1M, 23%; FY2027 revenue guide $3.908–3.938B); retrieved 2026-12-03. Zscaler FY ends Jul 31; CrowdStrike FY ends Jan 31. Multiples and the ~$48.9B six-week sum are our arithmetic.
[^dealroom]: Dealroom, "SaaSpocalypse" chart and analysis (1,303 listed business-software companies; median EV/NTM revenue; data with multiples.vc), https://dealroom.co/charts/saaspocalypse, published 2026-09-11, updated 2026-10-29; retrieved 2026-12-03.
[^cj21]: Jamin Ball, "Clouded Judgement 7.9.21," https://cloudedjudgement.substack.com/p/clouded-judgement-7921, published 2021-07-09; and "Clouded Judgement 2.5.21," https://cloudedjudgement.substack.com/p/clouded-judgement-2521, published 2021-02-05; retrieved 2026-11-01. Analyst-reported (Altimeter data).
[^cj22]: Jamin Ball, "Clouded Judgement 10.21.22," https://cloudedjudgement.substack.com/p/clouded-judgement-102122, published 2022-10-21; retrieved 2026-11-01.
[^cj25]: Jamin Ball, "Clouded Judgement 3.7.25," https://cloudedjudgement.substack.com/p/clouded-judgement-3725, published 2025-03-07; retrieved 2026-11-01.
[^cj26]: Jamin Ball, "Clouded Judgement 1.30.26," https://cloudedjudgement.substack.com/p/clouded-judgement-13026-software, published 2026-01-30; retrieved 2026-11-01.
[^bvp]: Bessemer Venture Partners, "The BVP Nasdaq Emerging Cloud Index," https://cloudindex.bvp.com/ (average revenue multiple) and https://cloudindex.bvp.com/companies (EV/Annualized Revenue and EV/Forward Revenue for each company), live pages without a date stamp; retrieved 2026-12-30. Medians and the forward mean are our arithmetic from the company table.
[^saas]: Axios, "The AI disruption in software is here," https://www.axios.com/2026/02/03/ai-software-anthropic-stock-market, published 2026-02-03; Bloomberg, "What's Behind the 'SaaSpocalypse' Plunge in Software Stocks," https://www.bloomberg.com/news/articles/2026-02-04/what-s-behind-the-saaspocalypse-plunge-in-software-stocks, published 2026-02-04; retrieved 2026-11-01. Market-value loss figure press-reported.
