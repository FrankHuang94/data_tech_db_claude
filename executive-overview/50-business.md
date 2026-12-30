=== models-biz E
title: Four business models: how they charge decides how they swing
toc: Business models and pricing units
lead: Data companies look more and more like utilities: they bill by the meter. The swing is striking when customers grow, and just as striking when they save.
refs: 35, 38
src: Snowflake 10-K FY2026 and 8-K 2026-12-02; Databricks 2024-12; GitLab 2026-09; list prices as of late 2026.

| Model | How it charges | Character of the revenue | Typical gross margin | Examples |
|---|---|---|---|---|
| **Consumption** | By the compute or data actually used | Moves with usage; retention can be very high | 65–80% | Snowflake, BigQuery, Fivetran |
| **Subscription** | By seat, node or data source | Smooth; the risk sits in renewals | 80–90% | Collibra, BI tools |
| **Open core** | Free engine, paid enterprise features | Jumps when large contracts renew | 85–90% | GitLab, self-managed Elastic |
| **Managed cloud service** | Runs it for the customer, software and infrastructure in one price | Moves with usage | 60–75% | MongoDB Atlas, Confluent Cloud |

In reality most large contracts are hybrids: the customer commits to an amount first and then draws it down by usage.

:::cols c2
### A commitment is not revenue
When a customer prepays $10M, Snowflake cannot recognize the revenue at once; it has to wait until the credits are consumed. So although pure pay-as-you-go is only about 1% (FY2026), almost all revenue still moves with usage. **The contract sets cash and RPO; the meter sets revenue.**

|||
### An efficiency upgrade cuts both ways
Make the engine twice as fast and the customer’s bill may be cut in half. The vendor bets that the savings will be spent on more workloads. In the long run that usually holds; in the short run it slows growth. Snowflake once took about $97M out of its FY2023 guidance for this.
:::/cols

## The gross margin puzzle: who pays the cloud bill?

| Deployment | Who pays AWS | Vendor’s revenue | Vendor’s gross margin |
|---|---|---|---|
| Self-managed software | Customer | Lowest | Highest |
| Classic mode (customer brings the cloud) | Customer | Software fee only | High; Databricks once disclosed >80% (non-GAAP, 2024) |
| Serverless / fully managed | **Vendor** | Highest | Lower; Snowflake’s product gross margin is 72.6% (non-GAAP) |

When the same workload moves from classic mode to serverless, the vendor’s revenue rises and its gross profit in dollars usually rises too, but its **gross margin falls**. Before comparing two companies, check whether revenue includes the cloud infrastructure.

## Pricing units at a glance

| Unit | Who uses it | What it measures | List price example |
|---|---|---|---|
| Credit | Snowflake | How long a compute cluster runs | ≈$2 / $3 / $4, by edition (US East) |
| DBU | Databricks | Normalized processing capacity used | ≈$0.15 (jobs) to $0.70 (serverless SQL), third-party compilation |
| TiB scanned / slot-hour | BigQuery | How much was read / reserved compute | $6.25 / $0.04–0.10 |
| MAR | Fivetran | Rows that changed during the month | First tier $500 per million rows |
| Per conversation, per action | Salesforce Agentforce | How much work the agent did | $2 per conversation or $0.10 per action; both list prices are in use |

:::key
Consumption pricing is like a **royalty**: when the customer’s output rises, you automatically collect more; when the customer cuts output, there is nothing you can do.
:::

:::ev
Evergreen//One is already close to consumption: a reserved commitment as the base, anything above it billed on demand. Moving toward the data layer raises a new question, **what to charge by**: per TB, per volume scanned, per governed asset or per agent query. Each choice brings a different volatility and a different gross margin.
:::

=== kpis E
title: How to read a data company’s results
toc: Key metrics and how to read results
lead: Most of these metrics are defined by the companies themselves. Read the definition first, then the number, and only then compare.
refs: 36, 47
src: Snowflake 8-K 2026-12-02; MongoDB 8-K and 10-Q 2026-12-01; Everpure press release 2026-11-18; ratios are our calculation.

| Metric | In one sentence | Formula | Trap |
|---|---|---|---|
| Run-rate | The latest stretch of revenue scaled up to a year | Quarter × 4 or month × 12 | May be the best month; may include one-off revenue |
| ARR | Recurring revenue under contract | Annualized contract value | For consumption companies it is really a projection of usage |
| NRR | What existing customers spend this year against last year | Same customers, this year ÷ last year | Lags; hides churn; each company uses its own window |
| RPO | Signed but not yet recognized as revenue | Contract balance | Not a revenue forecast; high in the fiscal fourth quarter |
| Product gross margin | Gross profit of the core business | (revenue − cost) ÷ revenue | Is the cloud bill in there or not? |
| Magic number | New revenue per dollar of sales and marketing | Quarterly revenue increase × 4 ÷ last quarter’s S&M expense | Noisy in a single quarter; about 0.7 or more is healthy |
| SBC share | Pay given in stock, relative to revenue | Stock-based compensation ÷ revenue | Non-GAAP leaves it out |
| Rule of 40 | The balance of growth and cash | Growth % + free cash flow margin % | Another definition of profit can move the score by 40 points |

## The same quarter, three companies side by side (Aug–Oct 2026)

| | Snowflake | MongoDB | Everpure |
|---|---|---|---|
| Revenue and growth (GAAP) | $1,735.4M, +43% | $781.7M, +24% | $1,459.8M, +51% |
| Gross margin (non-GAAP) | 72.6% (product) | 74.6% | 69.2% |
| GAAP operating margin | −12.9% | 4.4% | 10.3% |
| Non-GAAP operating margin | 16.6% | 20.6% | 23.6% |
| Gap between the two | ≈29.5 points | ≈16 | ≈13 |
| Recurring metric (company-stated, not comparable) | NRR 129% | Net ARR expansion rate 121% | NRR not disclosed; subscription ARR +20% |
| RPO | $9.57B, +21% | Not a main metric | $4.2B, +44% |
| Rule of 40 (our calculation) | ≈54 (quarter) / 66 (full-year guidance) | ≈46 (quarter) | ≈64 (full-year guidance) |

:::cols c2
### Worked example: Snowflake’s sales efficiency
Total revenue in Q3 was $188.6M higher than in Q2; times 4, that is $754M. Sales and marketing expense in Q2 was $611.6M. 754 ÷ 612 ≈ **1.23**, which is very strong. At a GAAP product gross margin of 69.2%, the cost of acquiring customers is earned back in about 14 months. The number of days affects any single quarter, so look at several in a row.

|||
### Why NRR plays the lead
New customers of a consumption company spend little in their first year; growth comes mainly from existing ones using more. An NRR of 129% means revenue would grow about 29% even without a single new customer. Its slide from 178% to 126% was therefore the slide in growth itself.
:::/cols

:::warn
**The Rule of 40 has no standard answer.** The very same Snowflake scores 66 with full-year free cash flow guidance and only about 30 with GAAP operating margin. When any company quotes its score, ask first: which margin, and which period?
:::

:::key
Three questions settle most of it. Does growth come from new customers or existing ones? How much profit is left after stock-based compensation? Who carries the cloud bill?
:::

=== comps E
title: Public comparables: what the market is paying for
toc: Public comparables and multiples
lead: Every extra point of growth goes with a multiple about 0.12x higher, but growth explains only some 30% of the differences. The rest may come from retention, margin structure and AI exposure (our judgment).
refs: 37
src: `data/public_comps.csv`, close of 2026-12-02; next-12-month revenue is mostly derived from current-year guidance and understates true forward revenue; the regression is our calculation.

{{chart:comps|EV / next 12 months’ revenue against revenue growth in the latest quarter. Orange: SNOW Snowflake, P Everpure, MDB MongoDB, RBRK Rubrik, NTAP NetApp. Not every point is labeled where they crowd together. Teradata, ServiceNow, SAP and others use the past 12 months’ revenue; Snowflake’s and Salesforce’s share prices are from before their results.}}

:::cols c2
### How to read this chart
**A premium above the line**: Datadog 14.1x, Snowflake 16.6x and Rubrik 12.1x, thanks to durability, retention and AI exposure. **A discount below it**: Everpure grows 51% but is at only about 7.0x; NetApp grows 35% and is at about 3.5x. The market prices them as hardware, not as software.

|||
### The repricing of about two months
From October to December 2 the median multiple of 24 companies fell from 6.7x to 5.6x, and 18 went down: Datadog from 21.5x to 14.1x, MongoDB from 9.0x to 6.4x, Everpure from 8.5x to about 7.0x although it raised guidance. The regression slope fell from 0.19 to 0.12. The outlier C3.ai flattens the line at both dates; without it the slope fell from 0.33 to 0.19 (R² now 0.43).
:::/cols

| Company | Market cap | Multiple | Growth | Company | Market cap | Multiple | Growth |
|---|---|---|---|---|---|---|---|
| Palantir | $443B | 50.7x | +96% | Salesforce | $158B | 4.2x | +13% |
| Snowflake | $105B | 16.6x | +43% | IBM | $239B | 4.2x | +5% |
| Datadog | $68B | 14.1x | +35% | Workday | $42B | 4.0x | +11% |
| Rubrik | $21B | 12.1x | +38% | Elastic | $8.5B | 3.8x | +17% |
| **Everpure** | **$37B** | **≈7.0x** | **+51%** | Nutanix | $13B | 3.7x | +15% |
| MongoDB | $22B | 6.4x | +24% | NetApp | $33B | 3.5x | +35% |
| Oracle | $334B | 5.2x | +30% | Teradata | $3.2B | 1.7x | −4% |

## Why software is worth more than hardware

1. **Durability**: subscription or usage revenue renews itself; hardware revenue has to be won again.
2. **Gross margin**: software keeps 75–85 cents of each extra dollar it sells; hardware usually keeps far less.
3. **Expansion**: NRR above 120% means customers upgrade by themselves; hardware has no such mechanism.

:::ev
This is the capital-market logic of “moving up”: if software and subscriptions become a larger share, investors **may** pay a higher multiple. But with product revenue up 77% in Q3 FY2027, the share of subscription services actually fell to about 35% (estimate). Good business in the short run and a good story in the long run do not always point the same way.
:::

=== private E
title: Private company valuations: look at both numerator and denominator
toc: Private company valuations
lead: A private valuation is the price of the last round of preferred stock, not a market cap. A few winners have soared; many more companies are still at their price tags of 2021.
refs: 37, 20, 32
src: `data/private_funding.csv`, as of 2026-12-16; Databricks press releases 2026-08-13 and 2026-12-16; WSJ 2026-11-20, Bloomberg 2026-12-02.

{{chart:private_marks|The 12 highest valuations apart from Databricks ($236B). Blue: priced since 2025. Gray: older price tags, of very little use as a reference.}}

## Three adjustments you have to make

| Adjustment | Why | Example |
|---|---|---|
| Equity value → enterprise value | A post-money valuation includes the cash on hand and does not deduct liquidation preferences | Databricks’ $236B and Snowflake’s enterprise value of $106.66B are not the same kind of thing |
| Run-rate → forward revenue | A fast-growing company’s future revenue is far above its current run-rate | Databricks: 29.5x on run-rate, about 24x on the next 12 months (our estimate) |
| Company-stated → audited | Self-defined metrics may include passed-through costs or one-off revenue | ARR quoted before an IPO is often redefined in the S-1 |

:::cols c2
### A valuation bridge between Databricks and Snowflake
- Snowflake priced at Databricks’ 29.5x: about $205B.
- Databricks priced at Snowflake’s run-rate multiple of about 15.4x: about $123B.
- Databricks priced at Snowflake’s multiple per point of growth: about $216B.

Conclusion: **the reasonable range is as wide as $123B–$216B, depending on whether you believe in multiples or in growth.** The $236B announced in December is about 9% above the top.

|||
### What high multiples look like
ClickHouse and VAST Data are at about 60 times ARR; Modal is at about 16 times its run-rate of more than $1B; Palo Alto’s pending purchase of Applied Compute is at about 45 times run-rate. All are estimates, mostly on company-stated denominators. The higher the multiple, the more it depends on several more years of fast growth.
:::/cols

## Do the price tags of 2021 still count?

Mostly not. Dremio was sold to SAP at about 0.3 times its 2022 valuation, Firebolt to MongoDB at about 0.18 times (equity value ≈$249M; $164M net of cash acquired). Still carrying old price tags are Fivetran ($5.6B, 2021, since merged with dbt), Collibra ($5.25B, 2021), Cockroach Labs ($5.0B, 2021) and Starburst ($3.35B, 2022).

**For buyers:** an old price tag is a psychological anchor, not a value. Recalculate with today’s comparable multiples and deduct the liquidation preferences; only then do you know what founders and employees would really receive, and therefore who would be willing to sell. **For investors:** when you see a high valuation, ask first who led the round and whether commercial terms came with it. Meta, NVIDIA and the cloud providers invest for more than a financial return.

:::key
When you quote any private valuation, add four things: **the date, pre- or post-money, who said it, and whether it closed.** For example, $225B (WSJ) and $232B (Bloomberg, pre-money) for Databricks were only press-reported talks. The $236B the company announced on 2026-12-16 is a price, but the press release does not say whether it is pre-money or post-money.
:::

=== ma1 E
title: M&A (1): for sixteen years, buyers have been buying “control”
toc: M&A (1): eras and patterns
lead: The layer they fight over changes with each era; the logic does not. Buyers pay for whichever layer looks hardest to get around at the time.
refs: 39, 43
src: `data/ma_deals.csv`, 178 selected deals (2007 to 2026-11), not a complete census; coverage is not fully consistent from year to year.

{{chart:ma_years|Deals in our data by year of announcement. 2025–26 has 86, almost half of the total, and only 44% of those have a public amount.}}

## Five eras

| Period | What was at stake | Typical deals | How it ended |
|---|---|---|---|
| 2010–14 | Analytics appliances | SAP–Sybase $5.8B; EMC–Greenplum; HP–Autonomy ≈$10.3B | $8.8B written off on Autonomy; most appliances replaced by the cloud |
| 2015–19 | BI and buyouts | Salesforce–Tableau $15.7B; Google–Looker $2.6B; Informatica taken private for $5.3B | BI became an accessory of the big platforms |
| 2020–22 | Cloud-era tuck-ins | Snowflake–Streamlit $800M; Pure–Portworx ≈$370M | Small and precise; most were integrated smoothly |
| 2023–24 | AI talent and formats | Databricks–MosaicML $1.3B and –Tabular ≈$2B (press-reported); Cisco–Splunk ≈$28B | The control point moved from files to catalogs |
| 2025–26 | Context for agents | Salesforce–Informatica; IBM–Confluent; CrowdStrike–Zscaler | Platform, application and security vendors all moved in |

## Eight patterns that keep coming back

:::cols c2
1. **Control of formats and catalogs**: Tabular, Dremio
2. **The Postgres land grab**: Neon, Crunchy Data, Xata
3. **Buying AI talent**: MosaicML, Neeva, Scale AI
4. **Consolidating the modern data stack**: Fivetran and dbt

|||
5. **Private equity: take private, exit later**: Informatica, Cloudera
6. **Buying context for agents**: Informatica, Confluent
7. **Storage and backup buying data intelligence**: Securiti, 1touch
8. **Security platforms buying the AI stack** (new): Fiddler, Applied Compute
:::/cols

## Which deals created value

| What worked: buying a control point and plugging it into your own distribution | What did not: buying revenue in a declining architecture |
|---|---|
| MosaicML was the start of Databricks’ AI product line (whole line >$1.4B run-rate, company-stated) | HP–Autonomy: $8.8B written off |
| MuleSoft became the foundation of Salesforce’s data strategy | Cloudera and Hortonworks merged and three years later were taken private at a similar price |

:::cols c2
### Price references
Control deals for data assets of scale cluster at 5–9.5 times revenue. Zscaler, at about 11 times, is the exception, paid in the buyer’s highly valued stock. The median of the amounts companies disclosed is $915M, but that is on the high side, because small deals usually do not publish a price.

|||
### Deal structures are changing as well
Meta bought 49% of Scale AI in non-voting shares and took its CEO along; Apple used a “license-and-hire” for Ascend.io. Structures like these avoid a merger control review, but they weaken the company that is left behind.
:::/cols

:::key
When you hear of a deal, classify it first: does it buy **a control point, a capability, revenue or people**?
:::

=== ma2 E
title: M&A (2): the deals to remember, and their lessons
toc: M&A (2): landmark deals and lessons
lead: Thirteen deals are enough to tell where the industry has been heading. Remember the amounts, and remember their labels along with them.
refs: 39, 47
src: `data/ma_deals.csv`; Zscaler 8-K, Varonis 8-K, Snowflake and Everpure 10-Qs, IBM and Salesforce announcements; press reports by TechCrunch, the WSJ and others.

{{chart:ma_top|Landmark deals of 2023–2026 (dates are the announcements). Proofpoint–Varonis is shown at transaction value. Everpure–1touch is in orange, so the order of magnitude is plain to see.}}

## Storage companies buying data companies: the record so far

| When | Deal | What was bought | Result and lesson |
|---|---|---|---|
| 2010 | EMC → Greenplum | A complete analytics engine | First split off into Pivotal, then on to VMware and Broadcom. Storage sales teams could not sell a warehouse |
| 2015 | Hitachi → Pentaho | BI and integration tools | Folded into Vantara; did not change the company’s position |
| 2020 | Pure Storage → Portworx | Data services for Kubernetes | Kept its brand; still a pillar of the business |
| 2023 | Rubrik → Laminar | Data security posture | The point where backup vendors started toward DSPM |
| 2025 | Veeam → Securiti, $1.725B | A complete data security and privacy platform | The big bet of a data protection vendor; outcome still open |
| 2026 | NetApp → DataPelago, PEAK:AIO | GPU data processing, metadata for AI storage | Moves compute next to the storage |
| 2026 | Everpure → 1touch, $125.0M | Discovery, classification and semantic context | Relaunched as Data Intelligence about six weeks later |

The pattern: the precedents for buying a whole engine are mostly poor (Greenplum, Pentaho). **Buying data services or metadata follows a smoother logic**, but apart from Portworx it is too early to say. An engine needs an entirely new sales force, conflicts with data-platform partners and has to be billed by usage. Metadata capability fits into existing contracts and makes partners’ platforms more useful.

:::cols c2
### Four practical lessons
1. **Go by the filings.** Crunchy Data: about $250M in the press, $164.5M in the 10-Q. Observe: about $1B in the press, $596.2M in the 10-K.
2. **Keep transaction value and equity value apart.** Varonis: $6.3B against $5.71B, a difference of about 0.8 times revenue.
3. **Announced does not mean closed.** List the two separately.
4. **Retention terms are part of the price.** MosaicML’s $1.3B includes retention awards.

|||
### Under way and worth tracking
- **Proofpoint–Varonis**: approved by shareholders on 2026-12-22 and closed on 2026-12-28, ahead of the original plan of the first half of 2027.
- **CrowdStrike–Zscaler**: all stock, expected to close in the second half of CrowdStrike’s FY2028.
- **Palo Alto–Applied Compute**: $4.5B, all stock, expected Feb–Apr 2027.
- **Nscale–Anyscale**: $1.65B in equity, tied to Nscale’s IPO.

This page is as of December 3, with Varonis updated to December 28. Please check any other later developments separately.
:::/cols

:::ev
The price of 1touch was about 0.3% of Everpure’s market cap. It is more like a low-cost entry ticket: it tests whether storage customers want to manage “what the data is” in the same console, and keeps open the choice to add more, to partner or to stop.
:::

=== gtm E
title: Open source, channels and market size
lead: Open source wins the customers, cloud marketplaces close the deals, and most of the market-size figures cannot be added up.
refs: 38, 40, 41
src: Marketplace fees of AWS, Microsoft and Google (2026); Snowflake 2026-05, 2026-12-02; Gartner 2025-05, 2025-12; IDC 2026-04; Everpure analyst day 2026-09-23.

:::cols c2
### Open source is a distribution strategy
A free core brings developers in on their own, and a managed service turns them into customers. The risk is that a cloud provider can host the same code.

| Choice | What you gain | What you pay |
|---|---|---|
| Permissive license | The widest adoption | Cloud providers can resell it directly |
| Restrictive license | The sole right to host it | The community forks |
| Donate to a foundation | It becomes a standard | Sole control is gone |

|||
### The pattern behind forks
| License changed by | The fork that followed |
|---|---|
| Elastic, 2021 | OpenSearch |
| HashiCorp, 2023 | OpenTofu |
| Redis, 2024 | Valkey |

Elastic and Redis have both since added an open-source license again. Iceberg could become a neutral standard partly because a foundation holds it and its contributors come from several companies. **The license has almost no influence on valuation; growth and retention do.**
:::/cols

## Cloud marketplaces: the most important channel for closing deals

Large companies have multi-year committed-spend contracts with AWS, Azure or Google. Buying Databricks or Snowflake through the marketplace counts against that commitment, so in effect they **pay from a budget approved long ago**.

| Question | Answer |
|---|---|
| What does the cloud provider take? | About 1.5–3% on private offers, not the 20% of legend |
| What does the vendor get? | The provider’s salespeople earn quota credit for it and are glad to help sell |
| How big is it? | Snowflake sells more than $3B a year through AWS Marketplace (company-stated, 2026-12) |
| What does it cost? | A commitment in return: Snowflake will spend $6B on AWS in five years (company-stated, 2026-05) |
| What role do integrators play? | The way into migrations and AI projects; Accenture has a dedicated business group for each of the two platforms |

## Five rungs of cooperation between storage vendors and data platforms

{{flow:
Compatibility test|the S3 interface passes
→Validated design|it runs and is documented
→Reference architecture|published together
→!Co-selling|both sides earn credit
→Marketplace or OEM|customers buy it directly
}}
<p class="cap">Most cooperation between storage and platforms stops at the first two rungs. Only the step from the third to the fourth really brings a sales pipeline.</p>

## Market size

{{chart:market|The markets overlap and must not be added up. The same AI spending may appear in several of these figures.}}

The most reliable anchor is Gartner’s database market: $119.7B in 2024, up 13.4%, with 64% of it in the cloud, and a forecast of $161B for 2026. Discount the addressable markets that companies claim for themselves: Snowflake’s figure of about $225B (company estimate, Investor Day 2026) is larger than the entire database market.

:::ev
Everpure estimates that its “modern data software” market will grow from $9B in 2026 to $22B in 2030, against $79B for core enterprise storage (2030, company estimate). The data layer is a faster but much smaller pool; its value lies more in **differentiation and the valuation multiple** than in the revenue itself.
:::
