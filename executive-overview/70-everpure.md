=== ev1 G
title: Four places where storage meets data
lead: The lakehouse base, vectors and KV cache, metadata intelligence, cyber resilience. These are four different markets, each with its own buyers and rivals.
refs: 45, 24, 18, 15
src: Public information only. Everpure press releases and analyst day, Jun–Nov 2026; the mapping to layers is our judgment.

{{dia:everpure_stack|Where Everpure’s public moves sit in a data stack of seven layers. The engine and agent layers are still held by partners.}}

| Meeting point | What is happening | Who buys | Main rivals | Everpure’s public moves |
|---|---|---|---|---|
| **Lakehouse base** | Iceberg / Delta tables sit directly on object storage | Data platform team | The cloud providers’ S3, VAST, NetApp, Dell, MinIO | FlashBlade; launch partner of the Databricks Storage Ecosystem (connector in private preview; MinIO, also a launch partner, is already generally available) |
| **Vectors and KV cache** | Retrieval and inference context move from memory to flash | AI infrastructure team | VAST, WEKA, DDN | PureKVA (2026-10); Data Stream (2026-06) |
| **Metadata intelligence** | First find out what data there is and how sensitive it is | Data governance and security teams | BigID, Cyera, Varonis, Purview | Data Intelligence (formerly 1touch), MCP interface (2026-10) |
| **Cyber resilience** | Snapshots and recovery, plus “which data should come back first” | Chief information security officer | Rubrik, Cohesity, Veeam | The Resilience product line |

:::cols c2
### Why now
Three forces have arrived together. Separating storage from compute turned storage into the common base of every engine. AI retrieval and inference need large amounts of low-latency random reads. And agents have made “what is this data, and who may see it?” a condition for going live. All three are happening very close to storage.

|||
### A storage vendor’s natural strengths and weaknesses
**Strengths**: it sees every byte that changes; it is already in the customer’s data center; it holds permissions and snapshots.

**Weaknesses**: it does not know buyers like data teams well; software has to prove its value separately; moving too close to the engine layer causes conflict with partners.
:::/cols

## The buyers have changed, so the conversation has to change

| The conversation so far | The conversation needed now |
|---|---|
| With: storage administrators, heads of infrastructure | Also with: the head of data platforms, the chief data officer, the chief information security officer |
| About: capacity, latency, energy use, total cost of ownership | Also about: the cost of table maintenance, how permissions propagate, retrieval latency, evidence of compliance |
| Proof: performance tests, availability | Also proof of: engine certification, correct concurrent commits, classification accuracy |

:::key
For a data platform team, the ideal storage is storage they **never have to think about**. The challenge of moving up is to become irreplaceable without disturbing them.
:::

:::note
This part arranges public information into “options a strategy team might evaluate”. It does not represent any non-public plans of Everpure and does not speculate about them.
:::

=== ev2 G
title: Everpure’s public record: growth, framework and milestones
toc: Everpure: results and four growth vectors
lead: Hardware demand is booming; the software story has yet to be proven. The company has set out four growth vectors and a first look at FY2028, but has not disclosed the attach rate of its data software.
refs: 45, 36, 37
src: Everpure Q3 FY2027 press release 2026-11-18; analyst day press release and slides 2026-09-23; 10-Q 2026-06; `data/public_comps.csv` 2026-12-02.

{{chart:everpure_rev|What quarterly revenue consists of (GAAP). In a year product revenue grew 77% and subscription services 19%.}}

:::cols c2
### Results in brief
- Q3 FY2027 revenue $1,459.8M, +51%; operating margin 23.6% non-GAAP, 10.3% GAAP.
- FY2027 guidance raised to $5.20–5.21B, the third time this fiscal year.
- Subscription ARR $2.2B, +20%; RPO $4.2B, +44%.
- Gross margin (non-GAAP) 69.2%, down from 74.1% a year ago, mainly because the margin of each business fell: product 72.9%→67.3%, subscription services 75.5%→72.6%. The larger share of hardware explains only about 0.3 points (our calculation).

|||
### A first look ahead (not formal guidance)
- FY2028 revenue of $7.0–7.3B, non-GAAP operating profit of $1.7–1.9B.
- Three new vectors at about 20% of revenue by FY2030.
- Total addressable market of $108B (2026) → $207B (2030, company estimate).
:::/cols

## Four growth vectors (as defined by the company)

| Vector | What it contains | Is it “moving up”? | Public evidence |
|---|---|---|---|
| Core & Core AI | FlashArray, FlashBlade, Evergreen//One | No, this is the main business | Product revenue +77% |
| **Modern Data Software** | Data Intelligence, Data Stream, Portworx, Resilience, Cloud | **Yes** | Features released one by one; no segment revenue disclosed |
| Scale AI | FlashBlade//EXA for neoclouds | No, new buyers | MLPerf Storage results; PureKVA |
| Hyperscale Solutions | DirectFlash technology for the cloud giants | No, new buyers | Design win at a second top-five cloud provider, shipments expected around mid-2027 (press-reported) |

## What investors will use to keep score

| Metric | Today | What to look for |
|---|---|---|
| Subscription services as a share of revenue | ≈35% (estimate), ≈42% last quarter | Falls when product jumps; look at the trend over several quarters |
| Attach rate of data software | **Not disclosed** | A first disclosure would itself be an important signal |
| Share of data software used on third-party storage | **Not disclosed** | Tells a “neutral product” from an “array feature” |
| OpenSharing connector | Private preview | When it becomes generally available, and whether there is co-selling |
| Valuation multiple | ≈7.0x; NetApp ≈3.5x, Rubrik ≈12.1x | Whether it moves toward the software companies |

:::warn
Do not credit the current fast growth to data software. The evidence disclosed so far points to product revenue, which means hardware demand; the company has not yet reported what data software contributes.
:::

:::note
**The timeline in brief.** 2026-02-23: renamed, 1touch deal announced. 04-17: ticker changed from PSTG to **P**. 05-07: 1touch closed ($125.0M). June: Data Intelligence and Data Stream launched; launch partner in Databricks’ storage ecosystem. 09-23: analyst day. October: MCP interface and PureKVA available. 11-18: Q3 results.
:::

=== ev3 G
title: Option matrix: where to partner, build, buy or compete
toc: Option matrix for moving up
lead: The closer to metadata, the better building and small acquisitions fit; the closer to engines and catalogs, the better partnering fits. An analytical framework based on public information, not a company plan.
refs: 45, 39, 40, 47
src: Our analysis, public information only; peers’ moves from announcements by NetApp, Dell, VAST and Veeam, 2025-10 to 2026-12; precedents in `data/ma_deals.csv`.

| Layer | Suggested stance | What could be evaluated | Key risk |
|---|---|---|---|
| Object storage base | **Build + certify** | Iceberg-aware table maintenance; published benchmarks for conditional writes and metadata | It costs partners little to switch storage |
| Catalogs, table formats | **Partner** | Getting the connector to general availability; syncing labels both ways with Unity and Horizon | Being seen as a competing catalog hurts the channel |
| Vector and KV layer | **Build + partner** | Joint validation with NVIDIA and with engines such as Milvus and LanceDB | NVIDIA sets the interfaces |
| Metadata intelligence | **Extend, small acquisitions** | Better coverage and accuracy; teams that have connectors or models | How deeply third-party storage is covered |
| Governance and DSPM | **Mainly partner** | Supplying labels to DSPM and backup partners | Large targets already cost $1.7B–6.3B; the buyer is the security department |
| Semantics, agent access | **Supply metadata, not semantics** | Improving the MCP interface; supporting open semantic standards | Business meaning belongs to the platforms and application vendors |
| Query engines | **Acquisition not advised** | Reference architectures; staying neutral among several engines | Poor precedents, and a head-on conflict with partners |

## Which route did the peers take?

| Company | Route | Conflict with data platforms |
|---|---|---|
| VAST Data | Builds its own database, functions and retrieval engine | High |
| NetApp | AI Data Engine, plus the purchases of DataPelago and PEAK:AIO | Medium |
| Dell | Embeds Starburst and Elastic | Medium |
| Hammerspace | Manages the metadata on other vendors’ storage | Low |
| Veeam, Rubrik | Bought data security software | Low |
| **Everpure** | A small metadata acquisition, partners for the layers above | Low to medium |

:::cols c2
### Reasons for “moving up”
1. Differentiation: hardware specifications get matched; insight into data is harder to copy.
2. Customers need it: without knowing what data they have, they cannot bring in AI safely.
3. Valuation: a larger share of software **may** bring a re-rating.
4. Timing: there are fewer targets left, and all the peers are moving.

|||
### Reasons against, or for caution
1. Lessons of history: EMC’s and Hitachi’s purchases of data companies achieved little.
2. Opportunity cost: total revenue is growing 51%.
3. Sales mismatch: storage sales teams may not be able to sell to data and security teams.
4. The platforms’ free versions: Purview and Unity are both adding classification.
:::/cols

## Five questions for any target in the data layer

1. Does it make partners’ platforms **more useful**, or compete with them?
2. Without our arrays, **is it still worth something**? Software that works well only on one’s own storage has a low ceiling.
3. How likely is it that a platform **gives away** the same feature within 12 months?
4. Does its **pricing unit** fit into the existing contracts?
5. Will the key people **stay**? Code can be bought; a community and good judgment cannot.

:::key
The soundest position is that of a **neutral supplier of metadata**: tell every catalog and every agent “what data this is and how sensitive it is”, and do not fight over “who controls the data”.
:::

:::note
**Signals that could overturn this judgment:** the two big platforms launch on-premises versions of their own; policies become fully portable between catalogs; or the demand for sovereignty goes almost entirely to the cloud providers. If any one of them happens, reassess the stance for every layer.
:::
