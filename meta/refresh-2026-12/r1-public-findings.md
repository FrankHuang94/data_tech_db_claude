# r1-public findings: quarterly results (2026-10-25 → 2026-12-03) and public-comps market snapshot

Agent `r1-public`, researched 2026-12-03. Market-data snapshot: **close 2026-12-02** (stockanalysis.com statistics pages, which draw on S&P Global data; retrieved 2026-12-03). Labels: GAAP / non-GAAP / company-stated KPI / company guidance / press-reported / estimate (our arithmetic). Staging outputs:

- `data/staging/r1-public-public_comps.csv`: 25 replacement rows, one for every ticker except Confluent, which was acquired and is unchanged. `as_of` = 2026-12-02.
- `data/staging/r1-public-company_financials.csv`: 120 rows. Five of them carry `CORRECTION (update)` so they replace the stale FY2027 guidance rows (three Snowflake, one MongoDB, one Everpure).
- `data/staging/r1-public-ma_deals.csv`: 3 new rows (Dynatrace–Arize, Progress–Domo, Elastic–HoneyHive).

Method decisions (for `meta/decisions.md`):

1. **NTM basis kept as in the 2026-11-01 dataset** (FY-guide proxy for most rows) so the change in multiples reflects price and guidance, not method. Calendar-year and January-year-end companies now have only one quarter left in their FY guide, so the proxy is close to TTM. The notes give an alternative "next-quarter guide × 4" multiple for the fast growers (SNOW, MDB, DDOG, PLTR, P).
2. **FCF margin column = stockanalysis TTM FCF ÷ TTM revenue for every row** (uniform basis). Company-defined figures (adjusted FCF, quarterly FCF) are in the notes. One exception: Teradata, where the TTM figure is distorted (see below).
3. **Salesforce NTM** moved from TTM to the FY2027 guide midpoint, to match the other January-FY companies.
4. **Domo row**: the ticker is kept as `DOMO` so the merge key matches. NTM, EV/NTM and growth are left blank, so the row drops out of the scatter and the regression automatically.

---

## 1. Results released in the window

### Snowflake: Q3 FY2027 (Aug–Oct 2026; FY2027 = Feb 2026–Jan 2027), released 2026-12-02
- Product revenue was **$1,681.7M, +45% YoY** (GAAP), the fourth straight quarter of acceleration (Q2 +37%). Total revenue was **$1,735.4M, +43%** (GAAP). Source: Snowflake release via Yahoo Finance/Business Wire, "Snowflake Reports Financial Results for the Third Quarter of Fiscal 2027", https://finance.yahoo.com/markets/stocks/articles/snowflake-reports-financial-results-third-210500698.html, published 2026-12-02; full-text reprint at StockTitan, https://www.stocktitan.net/news/SNOW/snowflake-reports-financial-results-for-the-third-quarter-of-fiscal-ddl6hqg15r56.html, published 2026-12-02.
- **NRR 129%**, up from 126% in Q2 (company-stated KPI). Same source.
- **RPO $9.57B, +21% YoY** (GAAP). About 55% is expected to be recognised in the next 12 months (company-stated). Same source.
- **906 customers with >$1M trailing-12-month product revenue** (+32%; 78 added in the quarter) and **841 Forbes Global 2000 customers** (company-stated KPIs). Same source.
- Operating profit: GAAP loss of $(224.5)M (−12.9% margin). Non-GAAP operating income was $288.2M, a **16.6% margin** (the reconciliation table rounds it to 17%). Same source.
- Product gross margin: **72.6% non-GAAP** (76% a year earlier) and 69.2% GAAP. Same source.
- Cash flow: FCF $165.8M. Non-GAAP adjusted FCF was $181.8M (10.5% margin). There were no buybacks in Q3; $300M was spent over the nine months. Same source.
- **Guidance (company):**
  - Q4 FY2027 product revenue $1,719–1,724M (+40–41%), with a non-GAAP operating margin of 15.5%.
  - **FY2027 product revenue raised to $6,232M (+39%)** from $6,070M. This is the third raise; the initial guide in Feb 2026 was $5,660M.
  - FY2027 non-GAAP product gross margin **lowered to 73.5%** from 74%, because AI workloads carry lower contribution margins.
  - FY2027 non-GAAP operating margin **raised to 15.0%** from 14.5%. The adjusted FCF margin guide is unchanged at 23%.
  - Same source.
- Partnerships named in the release:
  - A multi-billion-dollar, ~5-year Azure spend commitment with Microsoft.
  - Oracle will offer Snowflake as a first-party OCI service.
  - Detail [VERIFY against the release text]. Source: StockTitan reprint (above).
- AI adoption: **Snowflake CoWork** is used by more than 8,500 accounts, with more than 2,700 added in the quarter (company-stated). Same source.
- **CFO change.** Brian Robins gave notice that he would step down as CFO, and **Brad Floering was appointed CFO effective 2026-12-01** (8-K). Source: SEC, Snowflake Form 8-K, https://www.sec.gov/Archives/edgar/data/0001640147/000162828026076732/snow-20261127.htm, filed 2026-11-27/12-01.
- Market reaction: the stock closed at $298.75 on 2026-12-02 and traded at $320.60 after hours (+7.3%) (market data; stockanalysis.com, retrieved 2026-12-03).

### MongoDB: Q3 FY2027 (Aug–Oct 2026; FY2027 = Feb 2026–Jan 2027), released 2026-12-01
- Revenue was **$781.7M, +24% YoY** (GAAP), slowing from +30% in Q2. Subscription revenue was $757.7M and services $24.0M. Source: MongoDB, "MongoDB, Inc. Announces Third Quarter Fiscal 2027 Financial Results", https://investors.mongodb.com/news-releases/news-release-details/mongodb-inc-announces-third-quarter-fiscal-2027-financial (PR Newswire reprint on TradingView), published 2026-12-01.
- **Atlas revenue grew 29%**, the sixth straight quarter at 29% (company-stated). Atlas-related revenue of about $605.4M is **~77% of total** (estimate; our arithmetic). Atlas was ~73% in Q2, when Enterprise Advanced had a seasonally strong quarter. EA and other revenue grew 10%. Same source; the dollar split should be checked against the 10-Q [VERIFY].
- Profitability:
  - Non-GAAP gross margin 74.6%.
  - GAAP operating income $34.1M, against a loss of $(18.4)M a year earlier.
  - Non-GAAP operating income $161.0M (20.6% margin).
  - GAAP net income $61.0M.
  - FCF $169.2M (non-GAAP).
  - Same source.
- Customers: more than 71,900 in total, more than 70,600 on Atlas, and **3,080 with ≥$100K ARR** (company-stated). Same source.
- Buybacks were $125.0M in the quarter, with about $1.27B left on the $2.0B authorisation. Same source.
- **Guidance (company):**
  - Q4 FY2027 revenue $814–819M.
  - **FY2027 revenue raised to $3,055–3,060M** (from $2,990–3,030M).
  - FY2027 non-GAAP operating income $641.7–645.7M.
  - Press summaries say the Atlas growth outlook was lifted to ~28% (press-reported; BigGo Finance, https://finance.biggo.com/news/US_MDB_2026-12-01, published 2026-12-01).
- **CEO search.** The release still names Dev Ittycheria as *Interim* President and CEO, and no permanent CEO had been announced by 2026-12-03. Searches found no news of an appointment. The atlas wording "search under way" remains correct.

### Salesforce: Q3 FY2027 (Aug–Oct 2026; FY2027 = Feb 2026–Jan 2027), released 2026-12-02
- Revenue was **$11.63B, +13% YoY** (+13% in constant currency, GAAP). It includes **$470M from Informatica**. Excluding Informatica, growth is ~9% (estimate; our arithmetic against $10.26B a year earlier). Subscription and support revenue was $11.10B (+14%), including $454M from Informatica. Source: Salesforce, "Salesforce Delivers Record Third Quarter Fiscal 2027 Results", https://investor.salesforce.com/news/news-details/2026/Salesforce-Delivers-Record-Third-Quarter-Fiscal-2027-Results/default.aspx, published 2026-12-02.
- New segment disclosure:
  - Apps: $7.40B, +9% cc.
  - **Data 360, Platform & Other: $3.70B, +26% cc.** This segment includes Informatica, MuleSoft and Tableau.
  - Same source.
- **Agentforce + Data 360 ARR was not disclosed in Q3.** In Q2 it was ~$3.9B. FourWeekMBA found no "ARR" in the release text (press-reported; https://fourweekmba.com/ai-salesforce-skips-agentforce-arr-work-units-hit-7-2b-in-q3/, published ~2026-12-02).
- New usage KPIs (company-stated):
  - Agentic Work Units: **7.2B in Q3** (15.2B cumulative). Q2 was recast to 4.0B.
  - Data 360 ingested 177T records (+461%), of which 146T came via Zero Copy.
  - Same source.
- Margins: GAAP operating margin 22.8%; non-GAAP 36.4%. Same source.
- Cash flow: operating cash flow $1.63B (−29% YoY); FCF $1.47B (−33%). Same source.
- Backlog: RPO $65.3B (+10%); **cRPO $33.6B (+14%; +15% cc)**. Same source.
- Capital return: the **$25B accelerated share repurchase** completed (133M shares, about 14% of shares outstanding). Same source.
- **Guidance (company):**
  - Q4 revenue $12.14–12.29B (+8–10%); cRPO ~+9%.
  - **FY2027 revenue $46.25–46.40B** (+11–12%; Informatica slightly more than 3 points). The previous range was $46.10–46.40B.
  - FY2027 non-GAAP operating margin 34.3% (maintained); GAAP 20.0%.
  - Operating cash flow and FCF growth ~4–5%.
  - Same source.
- Market reaction: the stock closed at $192.37 on 2026-12-02 and traded at $171.79 after hours (−10.7%), on slowing Q4 and cRPO guidance (market data, stockanalysis; BigGo reports nearly −14% after hours, press-reported).

### Everpure (formerly Pure Storage; NYSE: P): Q3 FY2027 (quarter ended 2026-11-01), released 2026-11-18
- Total revenue was **$1,459.8M, +51% YoY** (GAAP), up from +38% in Q2. Source: Everpure 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm, published 2026-11-18.
  - **Product revenue was $947.8M, +77%.**
  - Subscription services revenue was $512.0M, +19%.
- **Subscription ARR was $2.2B (+20%)** (company-stated KPI). **RPO was $4.2B (+44%)**. Same source.
- Gross margin:
  - GAAP 68.0%; **non-GAAP 69.2%**, down from 74.1% a year earlier.
  - Non-GAAP product gross margin 67.3%; non-GAAP subscription gross margin 72.6%.
  - Same source.
- Operating profit: GAAP $150.1M (10.3% margin). **Non-GAAP $345.0M, a 23.6% margin**, which is a record. Same source.
- Cash: operating cash flow $442.7M; **FCF $264.8M** (non-GAAP), which recovers the Q2 FCF of −$238M. Cash and securities were ~$1.14B. Buybacks were $67.1M. Same source.
- **Guidance (company):**
  - Q4 revenue $1.50–1.52B (+42–43%); Q4 non-GAAP operating income $350–360M.
  - **FY2027 revenue raised to $5.20–5.21B (+42%)** from $5.03–5.07B. This is the third raise.
  - **FY2027 non-GAAP operating income $1.08–1.09B** (previously $940–960M).
  - The preliminary FY2028 outlook was "reiterated", with no numbers in the release.
  - Same source.
- Hyperscalers: a **design win at a second top-five hyperscaler**, with shipments expected around mid-next-year. Same source (release); timing is press-reported (Benzinga/Quartr summaries, https://quartr.com/events/everpure-inc-p-q3-2027_3girLQgB, 2026-11-18).
- **Data-management commentary.**
  - The release describes Everpure as a "storage and data management platform" and has an "Advancing Data Primacy" section that cites Everpure Data Intelligence and PureKVA.
  - 1touch appears only in the forward-looking-statements language. Nine-month acquisition cash was $125.3M, consistent with the 1touch deal. Goodwill rose from $365.1M to $462.3M.
  - No separate 1touch revenue is disclosed.
  - Same source.
- Market data: the stock closed at $111.62 on 2026-12-02, giving a **market cap of $37.19B** (stockanalysis). That is down ~15% from the $43.79B used in the atlas (2026-10-01 snapshot).

### Palantir: Q3 2026 (Jul–Sep 2026; FY = calendar year), released 2026-11-02
- Revenue was **$2,313.4M, +96%** (GAAP). Source: Palantir 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001321655/000132165526000045/a2026q3ex991pressrelease.htm, published 2026-11-02.
  - **US commercial was $984M (+148%)**, above US government ($953M, +96%) for the first time.
- Margins and cash: GAAP operating margin 47%; adjusted operating margin 62% (non-GAAP); adjusted FCF $1.216B (53%, non-GAAP). The company-defined Rule of 40 score is 158. Same source.
- **FY2026 guidance raised to $8.530–8.534B** (from $8.150–8.158B). The US commercial guide is at least $3.559B (≥+143%). Adjusted FCF guide is $4.8–5.0B. Q4 revenue guide is $2.649–2.653B. Same source.

### Datadog: Q3 2026 (Jul–Sep 2026), released 2026-11-04
- Revenue was **$1,197.1M, +35%** (GAAP). Gross margin was 80% GAAP and 81% non-GAAP. Operating margin was 6% GAAP and 28% non-GAAP. FCF was $250.6M (21%). Customers with ≥$100K ARR numbered about 4,860 (+20%). Source: Datadog 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001561550/000162828026069792/ex-991x20260930x8k.htm, published 2026-11-04.
- Guidance: **FY2026 revenue raised to $4.515–4.525B**. **Q4 revenue guide is $1.19–1.20B, which implies ~25% growth.** Same source.
- The shares fell as much as 14.6% intraday on 2026-11-04 on the Q4 implied slowdown (press-reported). Source: Motley Fool, "Why Datadog Stock Took a Dive Today", https://www.fool.com/investing/2026/11/04/why-datadog-stock-took-a-dive-today/, published 2026-11-04.
- Market cap was **$67.9B** on 2026-12-02, against $99.5B in the atlas snapshot of 2026-10-02.

### NetApp: Q2 FY2027 (Aug–Oct 2026; quarter ended 2026-10-30), released 2026-12-01
- Revenue was a **record $2,300M, +35%** (GAAP). Source: NetApp 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001002047/000119312526483686/ntap-ex99_1.htm, published 2026-12-01.
  - Product revenue was $1,311M, against $788M a year earlier.
  - **All-flash revenue was $1.48B (+45%).**
  - Public Cloud revenue was $204M (+19%).
- Gross margin was **66.5% non-GAAP**, down from ~72%. Non-GAAP operating margin was 31.0%. FCF was $347M. Same source.
- Guidance: **FY2027 revenue raised to $8.925–9.175B** (from $7.975–8.225B). The FY2027 non-GAAP gross margin guide is 66.7–67.7%. Q3 revenue guide is $2.25–2.40B. Same source.
- NetApp also launched **NetApp Novus**, aimed at GPU-heavy AI infrastructure providers. Same source.
- The shares fell 6.8% on 2026-12-02 (stockanalysis).

### Workday: Q3 FY2027 (Aug–Oct 2026), released 2026-11-24
- Revenue was $2.705B (+11.2%). Subscription revenue was $2.532B (+12.8%). Source: Workday, "Workday Announces Fiscal 2027 Third Quarter Financial Results", https://investor.workday.com/news-and-events/press-releases/news-details/2026/Workday-Announces-Fiscal-2027-Third-Quarter-Financial-Results/default.aspx, published 2026-11-24.
- Backlog: the **12-month subscription backlog was $9.216B (+12.3%)**; total subscription backlog was $27.548B (+6.1%). Same source.
- Profitability and cash: non-GAAP operating margin 31.4%. FCF $691M. Buybacks $750M. Same source.
- Guidance: **FY2027 subscription revenue $9.958B (+13%)**; non-GAAP operating margin 31.5%. **Q4 subscription revenue is guided to $2.600B (+10%)**, a deceleration. No total-revenue guide was given. Same source.
- AI: about $150M of AI new ACV in the quarter (company-stated). Same source.

### Nutanix: Q1 FY2027 (Aug–Oct 2026; FY ends Jul 31), released 2026-11-24
- Revenue was $772.4M (+15%). ARR was $2.63B (+15%). FCF was $209.3M (27%). Gross margin was a record 87.5%. New logos were the lowest since FY2022. All of this is press-reported summary of the company release. Source: Blocks & Files, https://www.blocksandfiles.com/hci/2026/11/26/nutanix-announces-good-q3-results-as-ceo-announces-he-plans-to-depart/5312069, published 2026-11-26.
- Guidance: FY2027 revenue of $3.18–3.23B was reaffirmed. The non-GAAP operating margin guide was raised to 24.5–25.5% and the FCF guide to $875–975M. Q2 revenue guide is $820–830M. Same source.
- **CEO Rajiv Ramaswami will step down** once a successor starts (at the latest 2027-04-30, then he becomes an adviser). The search for a successor is under way (press-reported; same source; Quiver Quant).
- Market cap was $12.8B on 2026-12-02, against $20.0B on 2026-10-13.

### Elastic: Q2 FY2027 (Aug–Oct 2026; FY ends Apr 30), released 2026-11-19
- Revenue was $496M (+17%). Sales-led subscription revenue was $415M (+19%). cRPO was $1.157B (+19%). Net expansion rate was ~111%. More than 1,830 customers have ACV above $100K. Non-GAAP operating margin was 22.2%. Source: Elastic release (Business Wire reprint on Finviz), https://finviz.com/news/425525/elastic-reports-second-quarter-fiscal-2027-financial-results, published 2026-11-19.
- Guidance: **FY2027 revenue $2.000–2.008B**; non-GAAP operating margin ~19.5%; adjusted FCF margin ~21.5%. Same source.
- Capital and M&A: a new **$500M buyback**, and an **agreement to acquire HoneyHive** (agent observability; terms undisclosed). Same source.

### Dynatrace: Q2 FY2027 (Jul–Sep 2026; FY ends Mar 31), released 2026-11-03
- ARR was **$2,207M (+16%)**. Revenue was ~$580M (+17%). Non-GAAP operating margin was 32%. Source: Dynatrace release (Finviz reprint), https://finviz.com/news/414002/dynatrace-reports-second-quarter-fiscal-year-2027-financial-results, published 2026-11-03.
- Guidance: FY2027 ARR $2,393–2,413M, of which ~200bp comes from Arize. FY2027 revenue $2,330–2,340M. Non-GAAP operating margin 28–28.25%, including ~175bp of Arize dilution. Same source.
- Capital return: an extra $1B of buyback authorisation. Same source.
- NRR fell to 109% (press-reported). Source: Finviz analysis, https://finviz.com/news/414433/dynatrace-beats-on-revenue-and-margin-but-stalled-net-new-arr-and-arize-dilution-cloud-the-outlook, 2026-11-03.
- **The Arize acquisition closed 2026-10-01** at **$915M**, subject to adjustments. About $815M of that is cash; the rest is replacement equity. The deal was announced 2026-08-13. Sources: Dynatrace press releases, https://www.dynatrace.com/news/press-release/dynatrace-intends-to-acquire-arize/ (2026-08-13) and https://dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize (2026-10-01).

### Teradata: Q3 2026 (Jul–Sep 2026), released 2026-11-05
- Revenue was $399M (−4%). Recurring revenue was $359M (−2%). Source: Teradata 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0000816761/000162828026071034/tdc09302026exhibit991.htm, published 2026-11-05.
- ARR:
  - **Total ARR was $1.512B (+1%; +2% cc).**
  - **Public-cloud ARR was $700M (+11%)**, 46% of the total.
  - Same source.
- Margins: non-GAAP gross margin 60.7%; non-GAAP operating margin 21.8%. Same source.
- Balance sheet: long-term debt is fully repaid (it was $431M at 2025 year-end). Same source.
- Guidance: FY2026 ARR growth of 2–4% was reaffirmed. Q4 revenue is guided to −4% to −6%. Same source.
- The product Tera is positioned as an "agentic coworker". Same source.
- Year-to-date GAAP-basis FCF is $580M, against company adjusted FCF of $254M. The excluded items are not identified here [VERIFY].

### Varonis: Q3 2026 (Jul–Sep 2026), released 2026-11-03; Proofpoint deal status
- Revenue was $189.5M (+17%; our arithmetic against $161.6M). **SaaS ARR was $774.6M (+42%; +24% excluding conversions)**. There was no call and no guidance because of the pending deal. Source: Varonis release (Finviz reprint), https://finviz.com/news/414720/varonis-announces-third-quarter-2026-financial-results, published 2026-11-03.
- **Proofpoint deal: pending.**
  - A stockholder special meeting is set for **2026-12-22** (record date 2026-11-16). The deal is expected to close in 1H 2027 at $49.75 per share cash.
  - Source for the meeting details: Quartr proxy summary, https://quartr.com/events/varonis-systems-inc-vrns-proxy-filing_33ccOpXU, ~2026-11 (press-reported summary of the DEFM14A) [VERIFY against the SEC proxy].
  - VRNS closed at $49.19 on 2026-12-02, a spread of ~1.1%.

### C3.ai: Q2 FY2027 (Aug–Oct 2026; FY ends Apr 30), released 2026-12-02
- Revenue was **$53.2M, −29% YoY** (against $75.1M). Subscription revenue was 95% of the total. Gross margin was 27% GAAP and 45% non-GAAP. Non-GAAP operating loss was $(32.7)M. FCF was $(24.0)M. Cash was $636.9M. Source: C3.ai 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001577526/000157752626000186/ex991-fy27xq2earnings.htm, published 2026-12-02.
- **FY2027 guidance was withdrawn.**
  - **C3 Code** becomes the sole product: consumption pricing, from $1,000 a month.
  - The Q3 revenue guide is $47–57M.
  - The release quotes **Thomas M. Siebel as "Chairman and Chief Executive Officer"**. This needs a check against the atlas's account of C3.ai leadership.
  - Same source.
- The shares traded at $8.96 after hours, −18% from the $10.97 close (stockanalysis).

### Commvault: Q2 FY2027 (Jul–Sep 2026; FY ends Mar 31), released 2026-10-27
- Revenue was $312.4M (+13%; press-reported). This settles the atlas "[VERIFY]" on ~$312M. Subscription revenue was $269M (+21%). SaaS revenue was $106M (+33%). Subscription ARR was $1,104M (+20%). Sources: Commvault release (Finviz), https://finviz.com/news/408629/commvault-announces-second-quarter-fiscal-2027-financial-results, 2026-10-27; Blocks & Files, https://www.blocksandfiles.com/data-protection/2026/10/28/commvault-revenue-plateau-set-to-end/5305998, 2026-10-28.
- The FY2027 total-revenue outlook is ~$1.305B ±$5M (press-reported). The formal guide is subscription revenue of $1,127–1,133M and subscription ARR of $1,205–1,215M.
- Commvault no longer discloses total ARR (Futurum, press-reported).

### Not reported in the window, or already in the atlas
- **Rubrik Q3 FY2027 and GitLab Q3 FY2027:** no release was found as of 2026-12-03. Market data has been refreshed only.
- **ServiceNow, SAP and IBM Q3 2026:** reported before 2026-10-25 and already in the atlas. IBM gave no new Confluent disclosure in the window.
- **Microsoft, Alphabet and Amazon:** reported 2026-10-28/29 and already in `meta/verified-facts.md` (#2–#4).
- **Oracle Q2 FY2027:** due mid-December, outside the window.

### Other corporate events found
- **Domo / Progress: CORRECTION.** Progress **completed** its $400M purchase of Domo's AI and data platform business on **2026-09-22**. The atlas still says it is pending, with close expected by 2026-11-30.
  - Domo, Inc. became **Huckleberry.ai, Inc.**, with the Nasdaq ticker changing **DOMO → HUCK** effective 2026-09-24.
  - The shell company has ~$221M cash and more than $900M of NOLs. Josh James remains CEO.
  - Sources: GlobeNewswire via FinancialContent, https://www.financialcontent.com/article/gnwcq-2026-9-22-progress-software-completes-acquisition-of-domos-ai-and-data-platform-business, 2026-09-22; Business Wire (Domo), https://secure.businesswire.com/news/home/20260922057952/en/Domo-Completes-Sale-to-Progress-Software-Huckleberry-Begins-the-Next-Chapter, 2026-09-22; Nasdaq Trader notice, https://www.nasdaqtrader.com/TraderNews.aspx?id=ECA2026-672, 2026-09-23.

---

## 2. Market snapshot (close 2026-12-02; stockanalysis.com; EV/NTM on the dataset's NTM basis)

| Ticker | Mkt cap $B (prior) | EV $B | NTM $B | EV/NTM (prior) | Growth % (latest Q) |
|---|---|---|---|---|---|
| SNOW | 105.3 (107.9) | 106.7 | 6.43 | **16.6x** (16.9x) | 43 |
| MDB | 21.8 (29.5) | 19.5 | 3.06 | 6.4x (9.0x) | 24 |
| DDOG | 67.9 (99.5) | 64.0 | 4.52 | 14.1x (21.5x) | 35 |
| PLTR | 443.0 (442.4) | 432.6 | 8.53 | 50.7x (53.1x) | 96 |
| CRM | 158.3 (188.6)* | 192.7 | 46.33 | 4.2x (5.0x) | 13 |
| NOW | 93.5 (142.4) | 94.9 | 15.43 (TTM) | 6.2x (9.8x) | 20.5 |
| P (Everpure) | 37.2 (43.8) | 36.3 | 5.21 | **7.0x** (8.5x) | 51 |
| NTAP | 32.8 (42.2) | 31.9 | 9.05 | 3.5x (5.1x) | 35 |
| NTNX | 12.8 (20.0) | 11.9 | 3.21 | 3.7x (6.0x) | 15 |
| WDAY | 41.9 (46.0) | 42.5 | 10.67 | 4.0x (4.4x) | 11.2 |
| ORCL | 334.2 (382.5) | 466.3 | 90 | 5.2x (5.7x) | 30 |
| RBRK | 21.2 (27.7) | 20.5 | 1.69 | 12.1x (16.0x) | 38 |
| AI (C3.ai) | 1.76 (stale) | 1.13 | 0.21 (TTM) | 5.4x | −29 |

\*CRM, SNOW and AI close prices are from **before** their 2026-12-02 after-hours releases. Indicative post-release market caps (estimate): SNOW ~$113B, CRM ~$141B, AI ~$1.44B. The full set of rows is in the staging CSV.

- **Regression refresh** (estimate; our arithmetic on the staged rows, excluding PLTR, Confluent and Domo; n = 23): EV/NTM ≈ **4.2 + 0.12 × growth%, R² = 0.30**. The previous fit was 4.1 + 0.19 × growth, R² 0.38, n = 24.
  - C3.ai, with −29% growth and 5.4x, flattens the line.
  - Everpure's residual is about −3.3x (previously −2.8x).
  - Snowflake (+7.2x) and Datadog (+5.7x) remain the largest positive residuals.

---

## Chapters affected

| Fact | Chapter files |
|---|---|
| Snowflake Q3 FY2027 (45%/43% growth, NRR 129%, RPO $9.57B, 906 $1M+ customers, FY guide $6,232M, PGM 73.5%, op margin 15.0%) | `docs/04-company-deep-dives/ch26-snowflake.md`, `ch27-databricks-vs-snowflake.md`, `ch25-databricks.md` (comparisons), `docs/05-business-and-economics/ch35-business-models.md`, `ch36-unit-economics-kpis.md`, `ch37-public-comps-valuation.md`, `docs/00-start-here/ch00-2-market-map.md`, `docs/07-conversation-toolkit/ch47`–`ch50` |
| Snowflake CFO change (Robins → Floering, 2026-12-01) | `ch26-snowflake.md` (snapshot table, line 19) |
| Snowflake–Microsoft Azure commitment; Snowflake as first-party OCI service | `ch26-snowflake.md`, `ch28-hyperscaler-data-platforms.md`, `ch40-gtm-partnerships.md` |
| MongoDB Q3 FY2027 (24% growth, Atlas 29% and ~77% of revenue, FY guide $3,055–3,060M, interim CEO still in place) | `docs/04-company-deep-dives/ch29-operational-database-vendors.md`, `ch36`, `ch37`, `ch50` |
| Salesforce Q3 FY2027 (13%, Informatica $470M, Data 360/Platform segment $3.70B +26% cc, ARR not disclosed, AWUs 7.2B, FY guide $46.25–46.40B) | `docs/04-company-deep-dives/ch34-application-giants-data-platforms.md`, `ch30-data-movement-streaming-companies.md` (Informatica), `ch37`, `ch27`/`ch25` (Agentforce/Data 360 ARR references), `ch50` |
| Everpure Q3 FY2027 (51%, product +77%, subscription ARR $2.2B, RPO $4.2B, FY guide $5.20–5.21B, mkt cap $37.2B, ~7.0x) | `docs/06-history-and-future/ch45-storage-moving-up-the-stack.md`, `docs/00-start-here/ch00-2-market-map.md`, `ch32-ai-native-data-companies.md`, `ch33-governance-catalog-security-companies.md`, `ch36`, `ch37`, `ch50` |
| Palantir Q3 2026 and FY guide $8.53B; 50.7x | `ch31-analytical-engine-challengers-legacy.md`, `ch37`, `ch49` |
| Datadog Q3 2026, Q4 slowdown, multiple 21.5x → 14.1x | `ch37`, `ch38-open-source-strategy.md` (line 10), `ch50` |
| NetApp Q2 FY2027 (35%, all-flash $1.48B, FY guide $8.925–9.175B, gross-margin compression, Novus) | `ch24-data-meets-compute-and-storage.md`, `ch37`, `ch45` |
| Nutanix Q1 FY2027 and CEO transition | `ch37`, `ch45` |
| Workday Q3 FY2027 (12-month backlog $9.216B) | `ch34`, `ch36` (lines 232, 347) |
| Teradata Q3 2026 (ARR $1.512B, cloud ARR $700M) | `ch31-analytical-engine-challengers-legacy.md`, `ch37` |
| Varonis Q3 2026 (SaaS ARR $774.6M) and 2026-12-22 vote | `ch33` (lines 22, 110, 134), `ch15-governance-security-privacy.md`, `ch39-ma-history.md` |
| Dynatrace–Arize closed ($915M) | `docs/03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md` (lines 10, 158), `ch16-ai-data-lifecycle.md` (line 195), `ch39-ma-history.md`, `ch37` (DT notes) |
| Elastic Q2 FY2027 and HoneyHive | `ch21`, `ch37` |
| Progress–Domo closed; Domo → Huckleberry.ai (HUCK) | `ch37` (lines 6, 22, 51, 59, 65), `ch14-semantic-layers-and-bi.md`, `ch39`, `scripts/charts/ch37_multiples_by_group.py` (docstring/footnote says "asset sale pending") |
| C3.ai guidance withdrawn; C3 Code; Siebel named CEO in the release | `ch31`, `ch32`, `ch37` |
| Comps regression (4.2 + 0.12×g, R² 0.30) | `ch37` (lines 6, 59, 65), `ch44-future-trends.md`, `ch49`, `ch50` |

## Superseded figures (old → new; where it appears)

**Snowflake**
- FY2027 product revenue guide: **$6.07B (+36%) → $6,232M (+39%)**. Appears in ch00-2:113; ch26:7, 23, 223; ch27:23, 275; ch35:111, 308; ch36:94, 308; ch49:290, 435; ch50:1216, 2238. The "raised twice" wording becomes "raised three times".
- Q3 FY2027 guide $1,588–1,593M → actual $1,681.7M; new Q4 guide is $1,719–1,724M (ch26:23).
- NRR: **126% → 129%**. Appears in ch00-2:112; ch25:305; ch26:157, 227, 229, 332; ch35:308; ch36:65, 72, 76, 82, 173, 227, 250, 265, 295; ch37:84, 113; ch46:16; ch47:308; ch48:596; ch49:353, 435.
- Customers above $1M: **828 → 906**. Appears in ch25:197; ch26:7, 25, 258, 324; ch27:25, 203; ch36:132, 175, 271; ch50:1223, 2240.
- RPO: **~$9.0B (54% next 12 months) → $9.57B (+21%; ~55%)**. Appears in ch26, ch36:308 (coverage arithmetic becomes ~$5.26B ÷ $6.23B ≈ 84%, estimate), ch47, ch49.
- Non-GAAP product gross-margin guide 74% → 73.5%; non-GAAP operating-margin guide 14.5% → 15.0% (ch26, ch35:308).
- CFO: Brian Robins → **Brad Floering** from 2026-12-01 (ch26:19).
- EV/NTM: **16.9x → 16.6x**, on a pre-release price. Appears in ch00-1:50, 146, 193; ch00-2:30, 114; ch25:8, 220, 416; ch26:2, 34, 254, 437; ch27:9, 188, 278, 389; ch29:210, 410; ch30:196, 378; ch31:195; ch35:233, 342; ch37:7, 26, 84, 185, 260, 293; ch44:171, 297, 427; ch49:278, 355, 443; ch50:1258, 1569, 1597, 2244, 2457. EV $106.31B → $106.66B; market cap $107.88B → $105.30B, in the same files plus ch42.

**MongoDB**
- FY2027 revenue guide: **$2.99–3.03B → $3.055–3.060B** (ch29:17, 197, 306).
- Latest quarter: Q2 $771.8M (+30%) → **Q3 $781.7M (+24%)** (ch29:17 and others).
- EV/NTM: 9.0x → 6.4x; market cap $29.5B → $21.8B (ch29, ch37).

**Salesforce**
- FY2027 guide: **$46.10–46.40B → $46.25–46.40B** (ch34:108, 209).
- Latest quarter: Q2 $11.345B (+11%) → **Q3 $11.63B (+13%)** (ch34:108, 209).
- "$43.94B TTM" → $45.31B TTM (ch34:209).
- **Agentforce + Data 360 ARR ~$3.9B (Q2)**: now the *last disclosed* figure, because Q3 did not report it. Appears in ch25, ch27, ch30, ch34, ch37, ch50.
- EV/NTM: 5.0x (TTM) → 4.2x (FY guide); 4.25x on TTM.

**Everpure**
- FY2027 revenue guide: **$5.03–5.07B → $5.20–5.21B** (ch00-2:124; ch32:166; ch37:336; ch45:209; ch50:1946).
- Market cap: **$43.79B / ~$43.8B → $37.19B** (2026-12-02). Appears in ch00-2:26, 124; ch32:166, 203; ch33:10, 142, 276, 373; ch45:10, 207, 331; ch50:1904, 1939, 2567.
- EV/NTM: **~8.5x → ~7.0x** (ch00-2:124; ch32:166; ch45:197, 208, 331; ch50:1939, 2567; ch37). Do not change the 8.5x figures that refer to the Varonis deal multiple.
- Subscription ARR: **$2.1B → $2.2B** (ch36:173, 234, 275, 345; ch37:245; ch50:1946). RPO $4.1B → $4.2B.
- Latest quarter: Q2 revenue +38% → **Q3 +51%**; product +54% → +77%.
- FY2027 non-GAAP operating-income guide: $940–960M → $1.08–1.09B.

**Palantir**
- FY2026 guide: $8.150–8.158B → **$8.530–8.534B** (ch37:27, 69, 81, 332).
- EV/NTM: 53.1x → **50.7x** (ch37:27, 81, 332; ch49:443).
- Growth: 93% (Q2) → 96% (Q3).

**Datadog**
- EV/NTM: **21.5x → 14.1x** (ch37:7, 31, 82, 261; ch38:10; ch50:1569, 1632).
- FY2026 guide: $4.45–4.47B → $4.515–4.525B.
- Growth: 36% (Q2 basis) → 35% (Q3).

**Other comps and metrics**
- Workday 12-month subscription backlog: **$9.034B (+14.2%) → $9.216B (+12.3%)** (ch36:232, 347).
- Varonis SaaS ARR: **$726.0M (+52%) → $774.6M (+42%)** (ch33:22, 110, 134; the deal-multiple arithmetic on SaaS ARR changes to ~8.1x on $6.3B, estimate).
- NetApp FY2027 guide: $7.975–8.225B → $8.925–9.175B. Market cap $42.2B → $32.8B.
- Nutanix ARR: $2.549B → $2.63B. Market cap $20.0B → $12.8B.
- Dynatrace ARR: $2.136B → $2.207B. FY2027 ARR guide → $2,393–2,413M (includes Arize).
- Teradata growth: TTM +1% → Q3 −4%. Public-cloud ARR is now $700M [the previous row had it as VERIFY].
- Commvault Q2 FY2027 revenue: "~$312M [VERIFY]" → **$312.4M** (press-reported, Blocks & Files 2026-10-28).
- C3.ai FY2027 guide $210–240M → **withdrawn** (2026-12-02). The stale 2026-06-05 market data is replaced.

**Deal status and regression**
- Domo: "asset sale to Progress pending" (ch37:51 and the ch37 chart script note) → **closed 2026-09-22; now Huckleberry.ai (HUCK)**.
- Arize: "independent ($70M Series C)" (ch21:158; ch21:10 list of independents) → **acquired by Dynatrace, $915M, closed 2026-10-01**.
- Comps regression: "4.1 + 0.19 × growth, R² 0.38, n = 24" (ch37:59) → 4.2 + 0.12 × growth, R² 0.30, n = 23 (Domo excluded). The ch37 text "Domo is included" also changes.
