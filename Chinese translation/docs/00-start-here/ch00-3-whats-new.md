# 0.3 新增内容：2026 年 12 月更新
> **深度：** L1 · **阅读时间：** 约 10 分钟 · **最后核实：** 2026-12-03 · **前置阅读：** [0.1 如何使用本图谱](ch00-1-how-to-use.md)、[0.2 一页纸市场地图](ch00-2-market-map.md)

<a id="tldr"></a>
## 要点速览（TL;DR）

- **本版将图谱的时点从 2026-11-01 推进至 2026-12-03。** 市场数据现为 2026-12-02 收盘数据，`data/ma_deals.csv` 收录 174 笔交易（此前为 146 笔），`data/private_funding.csv` 收录 117 轮融资（此前为 110 轮）。有改动的章节均标注"最后核实：2026-12-03"。[^ma-csv][^funding-csv][^comps-dec]
- **业绩强劲，估值倍数却下滑。** Snowflake 在 Q3 FY2027 的产品收入增长 45%，Everpure 的收入增长 51%，但在 10 月快照至 2026-12-02 期间，多数数据与基础设施软件公司的估值倍数出现压缩。Snowflake 为 16.6x EV/未来 12 个月收入（EV/NTM revenue），Datadog 为 14.1x，Everpure 约为 7.0x（估算，2026-12-02）。[^sf-q3][^ep-q3][^comps-dec]
- **安全平台成为最大的买家。** CrowdStrike 同意以约 $43.9B 的企业价值（enterprise value，已披露；待完成）收购 Zscaler，这是目前数据集中规模最大的交易。Palo Alto Networks 同意以 $4.5B 收购 Applied Compute。[^crwd-zs][^panw-ac]
- **运营型数据库与分析型数据库持续融合。** MongoDB 收购了分析引擎 Firebolt，ClickHouse 收购了 Postgres 公司 Xata。Chroma 同意加入 Replit，而 Replit 将关闭 Chroma Cloud：这是 2022–23 年向量数据库（vector database）一代公司中的首个退出案例。[^mdb-fb][^ch-xata][^chroma]
- **Databricks 最近一次完成交割的估值仍为 $190B。** WSJ（2026-11-20）和 Bloomberg（2026-12-02）分别报道了约 $225B 和 $232B 估值的融资谈判。两者均为媒体报道，且尚无任何一轮融资完成交割。[^db-wsj][^db-bbg]
- **后续说明，2026-12-16（本版截稿之后）。** Databricks 宣布以 **$236B 估值**融资 $4B，由 TPG 领投，并披露财年 Q3（2026 年 8–10 月）收入年化运行率超过 **$8B**，增速超过 70%。以上均为公司披露，新闻稿未说明 $236B 是投前还是投后估值。其他章节已采用这些数字；本章保留截至 2026-12-03 的已知情况。[^db-dec26]

<a id="why-this-matters"></a>
## 为何重要

这个行业每个月都在重新定价。大约五周之内，Snowflake、MongoDB、Salesforce 和 Everpure 各自公布了一个季度的业绩。交易文件新增 28 笔交易，另有七条既有记录在状态、金额或交易流程上得到更正。AWS 和 Microsoft 举办了各自最重要的年度大会，Snowflake 也举办了自己的大会。若读者仍引用 11 月版的内容，那么在 Snowflake 的业绩指引、Everpure 的估值倍数以及 DuckDB 归谁所有这几个问题上，现在都会出错。

本页是变更日志，写给已经读过本图谱的读者。每一条先给出带标签的新事实，再链接到现在涵盖该内容的章节。有两条经验反复出现。其一，强劲的经营业绩并未阻止估值倍数压缩，因此一个估值倍数既要注明计算口径，也要注明日期。其二，11 月版中许多"待完成"的交易此后已经完成交割。引用某笔交易之前，请先核对其状态。

对 Everpure（原 Pure Storage；NYSE: P）而言，本次更新带来了一个创纪录的季度：收入 $1.46B，增长 51%，非 GAAP 营业利润率创纪录地达到 23.6%（公司披露）。本次更新还补上了一项此前遗漏的内容：2026 年 9 月的 Financial Analyst Meeting（金融分析师会议）给出了初步的 FY2028 展望。[^ep-q3][^ep-fam] 即便如此，按 2026-12-02 收盘价计算，其市值比 11 月版所用的 2026-10-01 快照低约 15%，与软件同行之间的估值倍数差距也进一步扩大（[第 37 章](../05-business-and-economics/ch37-public-comps-valuation.md)、[第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)）。

<a id="market-and-results"></a>
## 市场与业绩

```mermaid
timeline
    title 2026 年 11 月的数据行业
    11 月 1–7 日 : Palantir Q3 收入增长 96% : Snowflake 在 Expedition 大会发布 Business Ontology : CrowdStrike 将收购 Fiddler 和 Dreadnode : Datadog 指引 Q4 增速放缓
    11 月 8–14 日 : ClickHouse 收购 Xata 并推出 Managed Postgres : Mercor 以 200 亿美元估值融资 : Databricks 推出始终在线的 Genie : LangChain 以 30 亿美元估值融资
    11 月 15–22 日 : Microsoft Ignite 宣布 Azure HorizonDB 正式可用 : MongoDB 收购 Firebolt : Everpure Q3 收入增长 51% : Palo Alto 将收购 Applied Compute : WSJ 报道 Databricks 估值谈判接近 2250 亿美元 : Chroma Cloud 停止接受写入
    11 月 23–30 日 : CrowdStrike 同意收购 Zscaler : S3 Tables 新增 PutRows : AWS reInvent 开幕
    12 月 1–3 日 : MongoDB、Snowflake 和 Salesforce 公布 Q3 业绩 : Athena on DuckDB 进入预览 : Bloomberg 报道 Databricks 估值谈判接近 2320 亿美元
```

*图 0.3.1 — 五周的变化。交易和产品新闻集中在三场厂商活动（Expedition、Ignite、re:Invent）和两个财报周前后。资料来源：以下各节的脚注。*

下表将发生变动的数字并排列出。每一行都保留了标签，因为业绩指引上调、市场估值倍数和私募估值的变动原因各不相同。

| 指标 | 11 月版（截至 2026-11-01） | 12 月版（截至 2026-12-03） | 标签 | 章节 |
|---|---|---|---|---|
| Snowflake 产品收入增速，最近一个季度 | +37%（Q2 FY2027） | +45%（Q3 FY2027） | GAAP | [26](../04-company-deep-dives/ch26-snowflake.md) |
| Snowflake FY2027 产品收入指引 | $6.07B（+36%） | $6,232M（+39%） | 公司指引 | [26](../04-company-deep-dives/ch26-snowflake.md) |
| Snowflake NRR / 消费超过 $1M 的客户数 | 126% / 828 | 129% / 906 | 公司披露的 KPI | [36](../05-business-and-economics/ch36-unit-economics-kpis.md) |
| Snowflake EV/未来 12 个月收入 | 16.9x（2026-10-30） | 16.6x（2026-12-02，业绩发布前收盘） | 估算 | [37](../05-business-and-economics/ch37-public-comps-valuation.md) |
| MongoDB 收入增速 / FY2027 指引 | +30% / $2.99–3.03B | +24% / $3,055–3,060M | GAAP / 公司指引 | [29](../04-company-deep-dives/ch29-operational-database-vendors.md) |
| Datadog / MongoDB / Palantir EV/未来 12 个月收入 | 21.5x / 9.0x / 53.1x | 14.1x / 6.4x / 50.7x | 估算 | [37](../05-business-and-economics/ch37-public-comps-valuation.md) |
| 可比公司回归（EV/未来 12 个月收入对增速） | 4.1 + 0.19 × g，R² 0.38，n = 24 | 4.2 + 0.12 × g，R² 0.30，n = 23 | 估算 | [37](../05-business-and-economics/ch37-public-comps-valuation.md) |
| Everpure 收入增速，最近一个季度 | +38%（Q2 FY2027） | +51%（Q3 FY2027） | GAAP | [45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) |
| Everpure FY2027 收入指引 | $5.03–5.07B | $5.20–5.21B | 公司指引 | [45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) |
| Everpure 市值 / EV/未来 12 个月收入 | $43.79B / ~8.5x（2026-10-01） | $37.19B / ~7.0x（2026-12-02） | 市场数据 / 估算 | [37](../05-business-and-economics/ch37-public-comps-valuation.md) |
| Everpure 订阅 ARR / RPO | $2.1B / $4.1B | $2.2B / $4.2B | 公司披露 / GAAP | [36](../05-business-and-economics/ch36-unit-economics-kpis.md) |
| Databricks 最近一次完成交割的估值 | $190B | $190B；据报道谈判估值约 $225–232B | 公司披露 / 媒体报道 | [25](../04-company-deep-dives/ch25-databricks.md) |
| Mercor / LangChain 最近一轮定价融资 | $10B / $1.25B | $20B / $3B | 公司披露 | [20](../03-ai-data-stack/ch20-training-data-supply-chain.md)、[21](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md) |
| `data/ma_deals.csv` 中最大的交易 | IBM–Red Hat，$34B（2018） | CrowdStrike–Zscaler，~$43.9B EV（待完成） | 已披露 | [39](../05-business-and-economics/ch39-ma-history.md) |
| 数据集规模：交易 / 融资轮次 | 146 / 110 | 174 / 117 | 数据集计数 | [0.1](ch00-1-how-to-use.md) |

*图 0.3.2 — 前后对比。经营数据大多改善，市场估值倍数却下降；私募估值则上升。资料来源：本章脚注，以及 `data/*.csv` 中的 11 月版数值。[^comps-dec][^sf-q3][^ep-q3][^mdb-q3]*

**Snowflake** 在 Q3 FY2027（2026 年 8–10 月；GAAP）的产品收入增长 45% 至 $1,681.7M，增速已连续第四个季度加快。净收入留存率（NRR）从 126% 升至 129%，过去 12 个月产品收入超过 $1M 的客户数增至 906 家（公司披露的 KPI）。FY2027 产品收入指引上调至 $6,232M（+39%），这是年内第三次上调。非 GAAP 产品毛利率（gross margin）指引下调至 73.5%，原因是 AI 工作负载的服务成本更高。Brad Floering 于 2026-12-01 出任 CFO。[^sf-q3][^sf-cfo] 参见[第 26 章](../04-company-deep-dives/ch26-snowflake.md)和[第 27 章](../04-company-deep-dives/ch27-databricks-vs-snowflake.md)。

**MongoDB** 则走势相反。收入增长 24% 至 $781.7M（GAAP，Q3 FY2027），低于 Q2 的 30%。Atlas 增长 29%，约占收入的 77%（估算）。FY2027 指引上调至 $3,055–3,060M（公司指引）。Dev Ittycheria 仍为临时 CEO。[^mdb-q3] 参见[第 29 章](../04-company-deep-dives/ch29-operational-database-vendors.md)。

**Salesforce** 在 Q3 FY2027 的收入增长 13% 至 $11.63B（GAAP），其中包括来自 Informatica 的 $470M。它没有更新在 Q2 给出的 Agentforce 与 Data 360 合计年度经常性收入（ARR）（约 $3.9B，公司披露），因此这仍是最近一次披露的数字。取而代之的是，它报告了一个新的分部"Data 360, Platform & Other"，收入为 $3.70B，按固定汇率计算增长 26%。[^crm-q3] 参见[第 34 章](../04-company-deep-dives/ch34-application-giants-data-platforms.md)。

其他公司方面，Palantir 增长 96%（GAAP，Q3 2026），并将 FY2026 指引上调至 $8.53B。[^pltr-q3] Datadog 增长 35%，但指引 Q4 增速约为 25%，其估值倍数从 21.5x 降至 14.1x。[^ddog-q3][^comps-dec] NetApp 受全闪存需求推动增长 35%，但非 GAAP 毛利率降至 66.5%。[^ntap-q2] C3.ai 撤回了 FY2027 指引[^c3]（[第 31 章](../04-company-deep-dives/ch31-analytical-engine-challengers-legacy.md)、[第 37 章](../05-business-and-economics/ch37-public-comps-valuation.md)、[第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)）。

可比公司回归线变得更平坦。EV/未来 12 个月收入对增速的拟合现约为 4.2 + 0.12 × 增速，在 23 家公司中 R² 为 0.30。11 月时为 4.1 + 0.19 × 增速，在 24 家公司中 R² 为 0.38（估算；两次均剔除 Palantir）。[^comps-dec] 增速对估值差异的解释力比以前更弱（[第 37 章](../05-business-and-economics/ch37-public-comps-valuation.md)）。

![截至 2026-12-02 约 25 家上市数据与基础设施软件公司的 EV/未来 12 个月收入与最近一季收入增速散点图：Palantir 约 51x，为离群值；Snowflake 为 16.6x、增速 43%，位于拟合线上方；Everpure 为 7.0x、增速 51%，远低于拟合线](../../../docs/assets/charts/comps_ev_ntm_vs_growth.png)

*图 0.3.3 — 本次更新后的可比公司散点图。除 Palantir 外，Everpure 是样本中增长最快的公司，但其估值却位于拟合线下方，残差约为 −3.3x（估算）。资料来源：`data/public_comps.csv`，2026-12-02 收盘。*

<a id="private-markets"></a>
## 私募市场

私募估值的变动大于公开市场。**Mercor** 于 2026-11-10 以 $20B 估值融资 $750M，是其 2025 年 10 月估值的两倍。该估值为公司披露，Mercor 未说明这是投前还是投后估值。[^mercor] 参见[第 20 章](../03-ai-data-stack/ch20-training-data-supply-chain.md)和[第 32 章](../04-company-deep-dives/ch32-ai-native-data-companies.md)。**LangChain** 以 $3B 估值融资 $300M，由 CapitalG 领投（公司披露，2026-11-13）。[^langchain] **Modal Labs** 于 10 月以 $15.75B 估值融资 $750M，并称其年化运行率（run-rate）超过 $1B（估值为媒体报道；年化运行率为公司披露）。[^modal] 两者均在[第 21 章](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md)中介绍。

**Databricks** 尚未完成新一轮融资。WSJ 于 2026-11-20 报道了约 $225B 估值的早期谈判。Bloomberg 随后报道，Databricks 正洽谈以约 $232B 估值融资 $2–3B，TPG 正在商谈领投（2026-12-02）。两者均为媒体报道。[^db-wsj][^db-bbg] 以 8 月份超过 $7B 的年化运行率（公司披露的年化运行率）计算，$232B 约为 33x，而已完成交割的 $190B 一轮约为 27x（估算）。截至 2026-12-03，尚未披露 Q3 年化运行率（[第 25 章](../04-company-deep-dives/ch25-databricks.md)）。*后续说明：* 该轮融资与 Q3 数字均于 2026-12-16 公布，估值为 $236B，年化运行率超过 $8B（约 29.5x，本书计算）。[^db-dec26]

**Cyera** 于 9 月完成一笔 $400M 的扩展融资，"估值超过 $12B"，11 月版遗漏了这一轮。该数字为公司披露。[^cyera-gs] **Eon** 是一家云备份公司，目前将备份数据作为 AI 数据源进行销售，以 $7B 估值融资 $250M，由 Georgian 领投，一年前的估值为 $4B。两项数字均见于 Eon 自己的公告（公司披露）。[^eon] 参见[第 33 章](../04-company-deep-dives/ch33-governance-catalog-security-companies.md)。

![不含 Databricks 的数据与 AI 数据公司最新私募估值水平条形图，位居前列的是 VAST Data（$30B）、Scale AI（$29B）、Mercor（$20B）、Modal Labs（$15.8B）和 ClickHouse（$15B）](../../../docs/assets/charts/private_marks_latest.png)

*图 0.3.4 — 本次更新后的最新私募估值。Mercor、Modal 和 LangChain 为新增或上调。Eon 的条形为公司披露的 2026 年 12 月数字。若干 2021–22 年的估值（Fivetran、Collibra、Cockroach Labs、dbt Labs、Starburst）此后从未重新定价。资料来源：`data/private_funding.csv`。*

<a id="ma-and-deal-status"></a>
## 并购与交易状态

**安全领域买家跃居交易规模榜首。** CrowdStrike 同意以全股票交易（all-stock）收购 Zscaler，企业价值约 $43.9B。Zscaler 股东每股可获得 1.135 股 CrowdStrike 股票，溢价约 34%。交易预计在 CrowdStrike FY2028 下半年（2027 年 8 月–2028 年 1 月）完成。[^crwd-zs] CrowdStrike 还同意收购 Fiddler AI（$400.0M，已披露），并完成了对 Dreadnode 的收购（$77.2M）。[^crwd-fd] Palo Alto Networks 同意以 $4.5B 股票收购后训练与推理平台 Applied Compute。[^panw-ac] 智能体（agent）可观测性（observability）与模型适配如今正被作为安全功能收购（[第 33 章](../04-company-deep-dives/ch33-governance-catalog-security-companies.md)、[第 21 章](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md)、[第 39 章](../05-business-and-economics/ch39-ma-history.md)）。

**数据库收购跨越了 OLTP 与 OLAP 的分界线。** MongoDB 于 2026-11-16 以约 $164M 现金收购 Firebolt，该金额已扣除约 $85M 的被收购方现金（在其 10-Q 中披露）。这仅为 Firebolt 2022 年 $1.4B 估值（媒体报道）的一小部分。[^mdb-fb] ClickHouse 收购了 Xata，并于同日宣布自家的 Managed Postgres 正式可用（GA）。[^ch-xata] Chroma 同意加入 Replit（条款未披露）。Chroma Cloud 已于 2026-11-22 停止接受写入，并将于 2026-12-22 停止提供读取服务，而开源数据库仍采用 Apache 2.0 许可。[^chroma] 参见[第 29 章](../04-company-deep-dives/ch29-operational-database-vendors.md)、[第 31 章](../04-company-deep-dives/ch31-analytical-engine-challengers-legacy.md)、[第 23 章](../03-ai-data-stack/ch23-real-time-analytics-htap.md)和[第 18 章](../03-ai-data-stack/ch18-embeddings-and-vector-search.md)。

**数据管道、数据质量与数据治理。** Cribl 收购了 Tero（[第 13 章](../02-pipelines-and-governance/ch13-data-quality-observability-lineage.md)），Collibra 为 AI 治理收购了 trail ML（[第 33 章](../04-company-deep-dives/ch33-governance-catalog-security-companies.md)）。[^cribl][^collibra] Apple 与 Ascend.io 达成了一项授权加招聘（license-and-hire）交易（媒体报道），Ascend.io 正在逐步关停其数据管道（pipeline）服务（[第 12 章](../02-pipelines-and-governance/ch12-transformation-and-orchestration.md)）。[^apple-ascend] Elastic 同意收购 HoneyHive（[第 21 章](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md)）。[^elastic] NetApp 完成了对 PEAK:AIO 的收购，在其存储阵列旁增加了 AI 元数据服务（[第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)）。[^ntap-peak]

```mermaid
flowchart LR
    subgraph N["11 月版中待完成或已宣布"]
        A1["AWS 与 DuckLabs"]
        A2["Prefect 与 Dagster"]
        A3["Snowflake 与 Natoma"]
        A4["Progress 与 Domo 资产"]
        A5["ServiceNow 与 data.world"]
        A6["Proofpoint 与 Varonis"]
        A7["Nscale 与 Anyscale"]
    end
    subgraph C["截至 2026-12-03 已完成"]
        C1["DuckLabs 已并入 AWS"]
        C2["Dagster 已并入 Prefect"]
        C3["Natoma 已完成交割，128.3M 美元"]
        C4["Domo 现更名为 Huckleberry.ai"]
        C5["data.world 已于 2025 年第三季度完成"]
    end
    subgraph P["仍待完成"]
        P1["Varonis 股东于 2026-12-22 投票"]
        P2["Anyscale 随 Nscale IPO 完成交割"]
        P3["新交易，CrowdStrike 与 Zscaler"]
        P4["新交易，Palo Alto 与 Applied Compute"]
    end
    A1 --> C1
    A2 --> C2
    A3 --> C3
    A4 --> C4
    A5 --> C5
    A6 --> P1
    A7 --> P2
```

*图 0.3.5 — 交易状态的前后对比。11 月版中五个"待完成"或"未找到交割信息"的标签已变为"已完成"。两笔交易仍待完成，另有两笔大型新交易加入其中。图中未显示 Dynatrace–Arize，因为 11 月版完全遗漏了这笔交易（见更正表）。资料来源：`data/ma_deals.csv` 截至 2026-12-03 的数据行。*

状态变化如下：

- 据 DuckLabs 官网，AWS–DuckLabs 交易已于 2026 年 9 月完成交割。2026-08-31 时 AWS 仍称其为已签署的协议。双方均未公布具体日期（2026-12-30 核查）。[^ducklabs]
- Prefect–Dagster 已完成；日期未公布。[^dagster]
- Snowflake–Natoma 于 2026-06-03 完成交割，初步收购对价为 $128.3M（已披露，10-Q）。[^natoma]
- Dynatrace–Arize 于 2026-10-01 完成交割，金额 $915M（已披露）。[^dt-arize]
- Progress 于 2026-09-22 完成以 $400M 收购 Domo 平台业务，Domo 现更名为 Huckleberry.ai（Nasdaq: HUCK）。[^prog-domo]
- Varonis 股东将于 2026-12-22 就 Proofpoint 交易进行投票。*后续说明（2026-12-30）：股东已于 2026-12-22 批准该交易，Proofpoint 于 2026-12-28 完成收购。*[^varonis-proxy]
- Nscale 的 S-1/A 披露 Anyscale 的价格为 $1.65B 的 Nscale 股权，交割与 Nscale 的 IPO 挂钩。[^nscale]

SAP 的半年报对 Dremio（现金约 €0.5B，按我们的换算约合 $590M，估算）、Reltio（€1,076M）和 Prior Labs（约 €0.4B）给出了价值。[^sap-h1] 参见[第 39 章](../05-business-and-economics/ch39-ma-history.md)和[第 34 章](../04-company-deep-dives/ch34-application-giants-data-platforms.md)。

![2007 至 2026 年最大数据基础设施交易的气泡图（对数刻度）：CrowdStrike–Zscaler 约 $44B，现为最大交易，高于 IBM–Red Hat 和 Cisco–Splunk；Proofpoint–Varonis 和 Palo Alto–Applied Compute 位列 2026 年交易之中](../../../docs/assets/charts/ma_top_deals_timeline.png)

*图 0.3.6 — CrowdStrike–Zscaler 现居交易图榜首。这是一笔带有数据保护成分的安全交易，而非纯粹的数据层交易，因此应按照本图谱解读 Cisco–Splunk 的方式来解读它：一笔处于数据类别边缘的交易（[第 39 章](../05-business-and-economics/ch39-ma-history.md)）。资料来源：`data/ma_deals.csv`（已披露或媒体报道的金额）。*

<a id="products-and-platforms"></a>
## 产品与平台

- **AWS re:Invent** 推出了 Amazon Athena on DuckDB 公开预览版，这是 DuckLabs 交易后的首款产品。AWS 计划在 2027 年内将 DuckDB 引入 EMR 和 Redshift（[第 28 章](../04-company-deep-dives/ch28-hyperscaler-data-platforms.md)、[第 31 章](../04-company-deep-dives/ch31-analytical-engine-challengers-legacy.md)）。[^aws-reinvent] S3 Tables 新增了 PutRows API，可将数据行直接流式写入 Iceberg 表（[第 7 章](../01-data-systems-foundations/ch07-open-table-formats.md)、[第 24 章](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)）。[^s3-putrows]
- **Microsoft Ignite** 宣布 Azure HorizonDB 正式可用（GA），并预览了可镜像至 OneLake 的无服务器 Fabric HorizonDB。Azure Databricks 现在可以将 Unity Catalog 托管表原生存储在 OneLake 中（[第 28 章](../04-company-deep-dives/ch28-hyperscaler-data-platforms.md)、[第 29 章](../04-company-deep-dives/ch29-operational-database-vendors.md)）。[^ignite]
- **Snowflake** 以"Expedition 2026"取代了 BUILD 大会，并推出处于私有预览阶段的 Business Ontology，作为其智能体所用业务含义的受治理来源（[第 26 章](../04-company-deep-dives/ch26-snowflake.md)、[第 14 章](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md)）。[^sf-expedition] Oracle 将以 OCI 第一方服务的形式提供 Snowflake；尚未公布上线日期或定价（[第 40 章](../05-business-and-economics/ch40-gtm-partnerships.md)）。[^sf-oci]
- **Databricks** 推出了"始终在线"（always-on）的 Genie，并宣布 Genie 和 Genie Ontology 正式可用（[第 25 章](../04-company-deep-dives/ch25-databricks.md)）。[^db-genie] **Google** 宣布其 Knowledge Catalog 对语义模型的支持正式可用（[第 8 章](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)）。[^gcp]
- **标准。** 2026-07-28 版 MCP 规范使协议核心变为无状态（[第 22 章](../03-ai-data-stack/ch22-agents-and-data.md)）。[^mcp] Open Semantic Interchange 更名为 Apache Ossie，现已进入 Apache 孵化器（[第 14 章](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md)）。[^ossie] Kafka 已发布至 4.3.2 版，仍不支持无盘主题（diskless topics）（[第 11 章](../02-pipelines-and-governance/ch11-streaming-and-event-platforms.md)）。[^kafka]

其中的规律在于语义。从 10 月下旬到 11 月中旬，Snowflake、Databricks、Google、Microsoft、Oracle 和 SAP 都各自发布、预览或宣布了面向智能体的本体（ontology）或语义目录。[^ignite][^oracle-aiw][^sap-teched] 这支持了本图谱的观点：争夺的焦点在于含义，而非存储或计算（[第 44 章](../06-history-and-future/ch44-future-trends.md)）。

## Everpure

Everpure 的 Q3 FY2027（截至 2026-11-01 的季度）季度收入和非 GAAP 营业利润率（23.6%，公司披露）均创下纪录。收入为 $1,459.8M，增长 51%（GAAP）。产品收入增长 77% 至 $947.8M，订阅服务收入增长 19% 至 $512.0M。订阅 ARR（Subscription ARR）达到 $2.2B（+20%，公司披露），剩余履约义务（RPO）为 $4.2B（+44%）。[^ep-q3] FY2027 收入指引第三次上调，至 $5.20–5.21B，非 GAAP 营业利润指引上调至 $1.08–1.09B（公司指引）。第二家前五大超大规模云厂商的设计订单（design win）已"拿下"，预计于 2027 年年中前后开始出货。[^ep-q3][^ep-call]

这种收入结构的代价是利润率。非 GAAP 毛利率从一年前的 74.1% 降至 69.2%；按 2026-12-02 收盘价计算，市值为 $37.19B，而 11 月版中为 $43.79B。EV/未来 12 个月收入从约 8.5x 降至约 7.0x（估算）。[^ep-q3][^comps-dec] 请结合上面的可比公司图来解读这一点。大部分增长来自产品收入，而市场似乎在按硬件倍数为其定价，尚未因数据软件业务而对该股进行重新估值。

11 月版遗漏了两项内容。在 2026-09-23 的 Financial Analyst Meeting 上，Everpure 给出了初步的 FY2028 展望（FY2028 ≈ 2027 年 2 月–2028 年 1 月）：收入 $7.0–7.3B，非 GAAP 营业利润 $1.7–1.9B。公司还提出了四个增长方向，其中之一是"Modern Data Software"，并设定目标：到 FY2030，三个新方向约贡献收入的 20%（公司披露）。[^ep-fam] 2026-09-30，公司为 Data Intelligence 增加了原生 MCP 访问，使智能体能够查询其数据目录，并发布了基于 FlashBlade、用于 KV 缓存暂存的 PureKVA（厂商宣称）。[^ep-dm] [第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)载有详细内容。各项可选方案仍按照"战略团队基于公开信息可能评估的选项"来表述。

<a id="corrections-to-the-november-edition"></a>
## 对 11 月版的更正

| 11 月版的说法 | 更正为 | 依据 | 章节 |
|---|---|---|---|
| Progress–Domo 资产出售待完成，预计于 2026-11-30 前完成 | 已于 2026-09-22 完成；Domo 更名为 Huckleberry.ai（HUCK） | 公司公告[^prog-domo] | [37](../05-business-and-economics/ch37-public-comps-valuation.md)、[14](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md) |
| Arize 独立运营（C 轮） | 被 Dynatrace 以 $915M 收购，2026-10-01 完成交割 | 已披露[^dt-arize] | [21](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md) |
| Supabase 估值 $10.65B（2026 年 10 月，单一来源） | 2026 年 10 月完成 $150M 扩展融资，估值未披露；$10.5B（2026 年 6 月）仍为最近一次定价估值 | 金额为公司披露；估值为媒体报道[^supabase] | [29](../04-company-deep-dives/ch29-operational-database-vendors.md) |
| Cyera $12B 为媒体报道；最近一轮为 2026 年 6 月 | $12B 为公司披露；2026 年 9 月完成 $400M 扩展融资 | 公司披露[^cyera-gs] | [33](../04-company-deep-dives/ch33-governance-catalog-security-companies.md) |
| Snowflake–Natoma 约 $110M，交割未确认 | 初步对价 $128.3M；2026-06-03 完成交割 | 已披露（10-Q）[^natoma] | [26](../04-company-deep-dives/ch26-snowflake.md) |
| SAP–Dremio 价格未披露 | 现金对价约 €0.5B | 已披露（IFRS）[^sap-h1] | [39](../05-business-and-economics/ch39-ma-history.md) |
| 未找到 ServiceNow–data.world 交割日期 | 据 ServiceNow 披露，已于 Q3 2025 完成（未给出具体日期） | 公司披露[^ma-csv] | [34](../04-company-deep-dives/ch34-application-giants-data-platforms.md) |
| 无 Everpure FY2028 展望 | 收入 $7.0–7.3B；非 GAAP 营业利润 $1.7–1.9B（初步） | 公司展望[^ep-fam] | [45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) |

*图 0.3.7 — 更正。大部分是 11 月版梳理时遗漏的状态变化，原因是这些变化发生在其检索时间窗口之前，或是被悄然宣布。其余则是来源薄弱的数据，现已由正式文件中的数据取代。*

<a id="what-did-not-change"></a>
## 未发生变化的内容

若干锚点保持不变。Databricks 最近一次完成交割的估值仍为 $190B，最近一次公布的年化运行率仍超过 $7B（公司披露，2026 年 8 月）。在新一轮融资完成交割或公布新数据之前，这两个数字都不应被覆盖。[^db-aug]（两者均已于 2026-12-16 被更新，见本章开头的后续说明。） MongoDB 仍由临时 CEO 掌舵。[^mdb-q3] Proofpoint–Varonis 和 Nscale–Anyscale 仍待完成（后续说明：Varonis 交易已于 2026-12-28 完成）。[^varonis-proxy][^nscale] Gartner 的 DBMS 市场规模数据没有变化，欧盟《数据法》（EU Data Act）的各项日期也没有变化。关于欧盟《数字综合法案》（Digital Omnibus），欧盟理事会已通过其立场，但欧洲议会尚未通过，因此 GDPR 仍按现行文本适用（[第 15 章](../02-pipelines-and-governance/ch15-governance-security-privacy.md)）。[^omnibus]

核心论点同样没有改变，而本月的证据支持这一论点。价值正在向目录、语义上下文和智能体访问迁移。单点工具不断被吸收：Chroma Cloud 即将关闭，Ascend.io 正在逐步关停，Firebolt 的售价仅为其最近一次估值的一小部分。存储厂商不断收购紧邻数据字节的元数据层，正如 NetApp 收购 PEAK:AIO 那样。[市场地图](ch00-2-market-map.md)已根据上述所有权变化重新标注。

<a id="key-terms"></a>
## 关键术语

- [企业价值](../glossary.md#enterprise-value) — 股权价值加债务减现金；CrowdStrike–Zscaler 标题金额的计算口径。
- [EV/未来 12 个月收入](../glossary.md#ev-to-ntm-revenue) — 本图谱通篇使用的可比公司估值倍数，始终注明日期。
- [净收入留存率](../glossary.md#net-revenue-retention) — 衡量客户群组消费变化的比率，Snowflake 报告为 129%。
- [剩余履约义务](../glossary.md#remaining-performance-obligations) — 已签约但尚未确认的收入。
- [收入年化运行率](../glossary.md#revenue-run-rate) — 将近期收入年化后得到的数字；Databricks 唯一披露的规模指标。
- [投后估值](../glossary.md#post-money-valuation) — Databricks 此轮谈判将重置的私募价格。
- [全股票合并](../glossary.md#all-stock-merger) — 以买方股票支付的交易，如 CrowdStrike–Zscaler。
- [授权加招聘](../glossary.md#license-and-hire) — 获得一家公司技术的授权并招募其团队，但不收购该公司（Apple–Ascend.io）。
- [功能吸收](../glossary.md#feature-absorption) — 某个产品类别变成平台的一项功能（Chroma Cloud）。
- [本体](../glossary.md#ontology) — 关于业务对象及其含义的受治理模型，现已被大多数平台推出。
- [Model Context Protocol](../glossary.md#model-context-protocol) — 智能体与数据之间的连接标准，其 2026-07-28 修订版移除了协议会话。
- [订阅 ARR](../glossary.md#subscription-arr) — Everpure 的经常性收入 KPI（Q3 FY2027 为 $2.2B）。

<a id="sources"></a>
## 资料来源

[^ma-csv]: AI Data Atlas 数据集 `data/ma_deals.csv`（174 笔交易，为最终行数：171 笔日期在 2010 年至 2026-11-23 之间，另加三笔 2007 年的 BI 交易；在 2026-12-03 合并时发现的一条重复 Rocket Software–Vertica 记录已删除；每行都载有各自的来源 URL、金额口径和状态），于 2026-12-03 由本次更新的暂存文件合并而成；检索 2026-12-03。ServiceNow–data.world 一行引用 ServiceNow 新闻中心，https://www.servicenow.com/de/company/media/press-room/workflow-data-fabric-ai-agents.html（于 Q3 2025 完成；未注明具体日期）。后续说明（2026-12-30）：又补充了四笔已完成交易（ClickHouse–LibreChat、CoreWeave–Bufstream、ClickHouse–RunReveal 和 EDB–Altinity），文件现收录 178 笔交易。
[^funding-csv]: AI Data Atlas 数据集 `data/private_funding.csv`（117 轮融资；估值口径见各行），合并于 2026-12-03；检索 2026-12-03。
[^comps-dec]: AI Data Atlas 数据集 `data/public_comps.csv`，截至 2026-12-02 的数据行（stockanalysis.com 统计页面，例如 https://stockanalysis.com/stocks/snow/statistics/ 和 https://stockanalysis.com/stocks/p/statistics/），11 月版数值取自同一文件中截至 2026-10-01 至 2026-10-30 的数据（检索 2026-11-01）；检索 2026-12-03。EV/未来 12 个月收入倍数及回归（剔除 Palantir、Confluent 和 Domo）为估算；未来 12 个月收入大多以财年指引作为替代。Snowflake、Salesforce 和 C3.ai 的股价早于其 2026-12-02 盘后发布的业绩。
[^sf-q3]: Snowflake Inc., Form 8-K Exhibit 99.1, "Snowflake Reports Financial Results for the Third Quarter of Fiscal 2027," https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000046/fy2027q3earnings.htm，发布 2026-12-02（转载：https://finance.yahoo.com/markets/stocks/articles/snowflake-reports-financial-results-third-210500698.html）；检索 2026-12-03。收入为 GAAP；NRR 和客户数为公司披露；指引为公司披露。FY2027 = 2026 年 2 月–2027 年 1 月。
[^sf-cfo]: Snowflake Inc., Form 8-K（CFO 变更），https://www.sec.gov/Archives/edgar/data/0001640147/000162828026076732/snow-20261127.htm，提交于 2026-11-27；检索 2026-12-03。
[^mdb-q3]: MongoDB, Inc., "MongoDB, Inc. Announces Third Quarter Fiscal 2027 Financial Results," https://investors.mongodb.com/news-releases/news-release-details/mongodb-inc-announces-third-quarter-fiscal-2027-financial，发布 2026-12-01；检索 2026-12-03。GAAP；Atlas 占比为我们的计算（$605.4M ÷ $781.7M，估算）。FY2027 = 2026 年 2 月–2027 年 1 月。
[^crm-q3]: Salesforce, "Salesforce Delivers Record Third Quarter Fiscal 2027 Results," https://investor.salesforce.com/news/news-details/2026/Salesforce-Delivers-Record-Third-Quarter-Fiscal-2027-Results/default.aspx，发布 2026-12-02；检索 2026-12-03。GAAP；分部增速按固定汇率计算；约 $3.9B 的 Q2 ARR 来自 Q2 FY2027 业绩公告（2026-08-26）。
[^pltr-q3]: Palantir Technologies Inc., Form 8-K Exhibit 99.1（Q3 2026），https://www.sec.gov/Archives/edgar/data/0001321655/000132165526000045/a2026q3ex991pressrelease.htm，发布 2026-11-02；检索 2026-12-03。GAAP 收入 $2,313.4M；FY2026 指引 $8.530–8.534B（公司指引）。
[^ddog-q3]: Datadog, Inc., Form 8-K Exhibit 99.1（Q3 2026），https://www.sec.gov/Archives/edgar/data/0001561550/000162828026069792/ex-991x20260930x8k.htm，发布 2026-11-04；检索 2026-12-03。GAAP 收入 $1,197.1M；Q4 指引 $1.19–1.20B。
[^ntap-q2]: NetApp, Inc., Form 8-K Exhibit 99.1（Q2 FY2027，截至 2026-10-30 的季度），https://www.sec.gov/Archives/edgar/data/0001002047/000119312526483686/ntap-ex99_1.htm，发布 2026-12-01；检索 2026-12-03。GAAP 收入 $2,300M；非 GAAP 毛利率 66.5%。
[^ep-q3]: Everpure, Inc., Form 8-K Exhibit 99.1, "Everpure Announces Third Quarter Fiscal 2027 Financial Results," https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm，发布 2026-11-18；检索 2026-12-03。GAAP 与非 GAAP 数据按所标注口径；订阅 ARR 为公司披露；FY2027 ≈ 2026 年 2 月–2027 年 1 月。
[^ep-call]: The Motley Fool, "Everpure (P) Q3 2027 Earnings Call Transcript," https://www.fool.com/earnings/call-transcripts/2026/11/19/everpure-p-q3-2027-earnings-call-transcript/，发布 2026-11-19；检索 2026-12-03。媒体报道的电话会议记录（出货时间）。
[^ep-fam]: Everpure 新闻稿，"Everpure's Expanding Business Model Fuels New Long-Term Outlook," https://www.everpuredata.com/company/newsroom/press-releases/expanding-business-model-fuels-new-long-term-outlook.html，发布 2026-09-23；检索 2026-12-03。初步展望，并非正式指引。
[^ep-dm]: Everpure 新闻稿，"Everpure Announces New Data Management Capabilities for Production AI at Scale," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-new-data-management-capabilities-for-production-ai.html，发布 2026-09-30；检索 2026-12-03。厂商宣称。
[^db-wsj]: The Next Web, "Databricks in early talks to raise at a $225bn valuation, WSJ reports," https://thenextweb.com/news/databricks-valuation-225bn-funding-talks-ghodsi-ipo，发布 2026-11-21（转述 2026-11-20 的 WSJ 报道）；检索 2026-12-03。媒体报道的谈判。
[^db-bbg]: Bloomberg, "Databricks in Talks for $232 Billion Value With New Funding," https://www.bloomberg.com/news/articles/2026-12-02/databricks-in-talks-for-232-billion-value-with-new-funding，发布 2026-12-02（付费内容；详情参见 Sulat，https://news.sulat.com/2026/12/03/databricks-funding-round/，发布 2026-12-03）；检索 2026-12-03。媒体报道的谈判；未确认为投前还是投后估值。
[^db-dec26]: Databricks, "Databricks Surpasses $8 Billion Revenue Run-Rate, Growing >70% Year-Over-Year," https://www.databricks.com/company/newsroom/press-releases/databricks-surpasses-8-billion-revenue-run-rate-growing-70-year，发布 2026-12-16；检索 2026-12-30。公司披露，未经审计；以 $236B 估值融资 $4B，由 TPG 领投。新闻稿未说明 $236B 是投前还是投后估值。据此得出的倍数为本书计算。
[^db-aug]: Databricks, "Databricks Grows >80% YoY, Surpasses $7B Revenue Run-Rate…," https://www.databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales，发布 2026-08-13；检索 2026-12-03。公司披露的年化运行率与估值。
[^mercor]: Reuters via Investing.com, "AI training startup Mercor valued at $20 billion in latest funding round," https://www.investing.com/news/stock-market-news/ai-training-startup-mercor-valued-at-20-billion-in-latest-funding-round-5016179，发布 2026-11-10；检索 2026-12-03。估值为公司披露。
[^langchain]: LangChain blog, "Series C," https://www.langchain.com/blog/series-c，发布 2026-11-13；检索 2026-12-03。公司披露。
[^modal]: The Next Web, "Modal raises $750M at $15.75bn valuation as run rate tops $1bn," https://thenextweb.com/news/modal-750m-series-d-15-75bn-valuation，发布 2026-10-14；检索 2026-12-03。估值为媒体报道；年化运行率为公司披露。
[^cyera-gs]: Goldman Sachs Asset Management，关于其对 Cyera 投资 $400M 的新闻稿，https://am.gs.com/en-au/advisors/news/press-release/2026/cyera-goldman-sachs-400m-investment-agentic-enterprise，发布 2026-09-22；检索 2026-12-03。公司披露（原文为"over $12 billion"）。
[^eon]: Eon (Ofir Ehrlich), "Eon Raises $250M to Expand the Autonomous Data Foundation for the AI Era," https://www.eon.io/blog/eon-raises-250m-to-expand-the-autonomous-data-foundation-for-the-ai-era，页面更新于 2026-12-11；检索 2026-12-30。公司披露。该文未说明 $7B 是否为投后估值；2026-12-02 的媒体报道称该轮为 E 轮、估值为投后。
[^supabase]: SiliconANGLE, "Database startup Supabase raises $150M, acquires Turso," https://siliconangle.com/2026/10/02/database-startup-supabase-raises-150m-acquires-turso/，发布 2026-10-02；Verdict，https://www.verdict.co.uk/supabase-150m-funding-turso-acquisition/，发布 2026-10-05；检索 2026-12-03。
[^crwd-zs]: CrowdStrike Holdings 与 Zscaler 联合公告，Form 8-K Exhibit 99.1，https://www.sec.gov/Archives/edgar/data/0001535527/000110465926130785/tm2630454d1_ex99-1.htm，发布 2026-11-23；Zscaler Form 8-K exhibit，https://www.sec.gov/Archives/edgar/data/0001713683/000119312526471211/d115803dex991.htm，发布 2026-11-23；检索 2026-12-03。已披露；CrowdStrike FY2028 = 2027 年 2 月–2028 年 1 月。
[^panw-ac]: Palo Alto Networks, Form 8-K Exhibit 99.2, https://www.sec.gov/Archives/edgar/data/0001327567/000132756726000030/ex992pressrelease_november.htm，发布 2026-11-18；检索 2026-12-03。已披露，全股票支付，以后续调整为准。
[^crwd-fd]: CrowdStrike, "CrowdStrike to Acquire Fiddler to Deliver Agent Observability," https://www.crowdstrike.com/en-us/press-releases/crowdstrike-to-acquire-fiddler-to-deliver-agent-observability/，发布 2026-11-03；CrowdStrike Form 10-Q for the quarter ended 2026-10-31，https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000038/crwd-20261031.htm；检索 2026-12-03。已披露。
[^mdb-fb]: MongoDB blog, "MongoDB acquires Firebolt," https://mongodb.com/company/blog/news/mongodb-acquires-firebolt，发布 2026-11-17；MongoDB Form 10-Q for the quarter ended 2026-10-31，https://www.sec.gov/Archives/edgar/data/0001441816/000162828026076464/mdb-20261031.htm（提交于 2026-12-01；期后事项附注：2026-11-16 完成交割，约 $164M 现金，已扣除约 $85M 被收购方现金，已披露）；Calcalist，https://www.calcalistech.com/ctechnews/article/anq8b3yg3，发布 2026-11-17；检索 2026-12-03。2022 年 $1.4B 估值为媒体报道。
[^ch-xata]: ITPro, "ClickHouse expands enterprise platform with Xata acquisition," https://www.itpro.com/business/acquisition/clickhouse-expands-enterprise-platform-with-xata-acquisition，发布约 2026-11-09；Runtime Wire，https://runtimewire.com/article/clickhouse-acquires-xata-and-ships-managed-postgres-as-it-builds-beyond，发布约 2026-11-09；检索 2026-12-03。条款未披露。
[^chroma]: Dealroom, "Replit buys Chroma to give its agents memory, shuts cloud in 60 days," https://dealroom.co/news/167742-replit-buys-chroma-to-give-its-agents-memory-shuts-cloud-in-60-days/，发布 2026-10-28；检索 2026-12-03。条款未披露；约于 2026-10-23 宣布。
[^cribl]: Channel Insider, "Cribl acquires Tero," https://www.channelinsider.com/channel-business/mergers-and-acquisitions/cribl-tero-acquisition-observability/，发布约 2026-11-10；检索 2026-12-03。条款未披露。
[^collibra]: Collibra 新闻稿，"Collibra Acquires trail ML to Automate AI Governance from Policy to Production," https://www.collibra.com/company/newsroom/press-releases/collibra-acquires-trail-ml-to-automate-ai-governance-from-policy-to-production，发布 2026-10-05；检索 2026-12-03。
[^apple-ascend]: MacRumors, "Apple Acquires Ascend.io," https://macrumors.com/2026/10/30/apple-acquires-ascend-io/，发布 2026-10-30；检索 2026-12-03。媒体依据一份欧盟委员会通知所作的报道；未披露价格。
[^elastic]: Elastic N.V. 公告（Business Wire，经由 Finviz），"Elastic Reports Second Quarter Fiscal 2027 Financial Results," https://finviz.com/news/425525/elastic-reports-second-quarter-fiscal-2027-financial-results，发布 2026-11-19；检索 2026-12-03。HoneyHive 交易条款未披露。
[^ntap-peak]: HPCwire/BigDATAwire, "NetApp Completes Acquisition of PEAK:AIO," https://www.hpcwire.com/bigdatawire/this-just-in/netapp-completes-acquisition-of-peakaio/，发布 2026-11-02；检索 2026-12-03。条款未披露。
[^ducklabs]: AWS News Blog, "AWS Weekly Roundup: Welcome DuckLabs to the team…," https://aws.amazon.com/blogs/aws/aws-weekly-roundup-welcome-ducklabs-to-the-team-agentic-resource-discovery-ard-and-more-august-31-2026/，发布 2026-08-31；以及 DuckLabs 主页，https://ducklabs.com，日期不详；检索 2026-12-30。
[^dagster]: Dagster Labs 首页横幅，"Dagster is now part of Prefect," https://dagster.io/，检索 2026-12-03。
[^natoma]: Snowflake Inc., Form 10-Q for the quarter ended 2026-07-31, https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000037/snow-20260731.htm，提交于 2026-09；Snowflake 投资者关系公告，https://investors.snowflake.com/news/news-details/2026/Snowflake-Announces-Intent-to-Acquire-Natoma-Providing-Secure-Connectivity-For-The-Agentic-Enterprise/default.aspx，发布 2026-05-27；检索 2026-12-03。已披露的初步收购对价。
[^dt-arize]: Dynatrace 新闻稿，"Dynatrace completes acquisition of Arize," https://dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize，发布 2026-10-01；检索 2026-12-03。已披露，以后续调整为准。
[^prog-domo]: GlobeNewswire via FinancialContent, "Progress Software Completes Acquisition of Domo's AI and Data Platform Business," https://www.financialcontent.com/article/gnwcq-2026-9-22-progress-software-completes-acquisition-of-domos-ai-and-data-platform-business，发布 2026-09-22；Nasdaq Trader 通知，https://www.nasdaqtrader.com/TraderNews.aspx?id=ECA2026-672，发布 2026-09-23；检索 2026-12-03。
[^varonis-proxy]: Varonis Systems, Inc.，最终委托书（DEFM14A），https://www.sec.gov/Archives/edgar/data/1361113/000121390026120640/ea0310652-03.htm，发布 2026-11-16；检索 2026-12-03。2026-12-28 完成：Proofpoint 新闻稿，https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-completes-acquisition-varonis，发布 2026-12-28；股东于 2026-12-22 批准：Varonis Form 8-K，https://www.sec.gov/Archives/edgar/data/1361113/000121390026131948/ea0316198-8k_varonis.htm；检索 2026-12-30。
[^nscale]: Nscale, Form S-1/A, https://www.sec.gov/Archives/edgar/data/0002110365/000119312526458722/ck0002110365-20261112.htm，提交于 2026-11-12；检索 2026-12-03。已披露的对价，以 Nscale 股权支付。
[^sap-h1]: SAP SE, Half-Year Report 2026 (Form 6-K Exhibit 99.2), https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm，发布 2026-07-23；检索 2026-12-03。IFRS；Dremio 的美元金额采用 ECB 汇率 1.1770（2026-05-07）换算，为估算。
[^aws-reinvent]: Amazon, "2026 AWS re:Invent News Briefing," https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates，发布 2026-11-30（实时更新）；GeekWire，"Amazon's DuckDB bet takes shape as AWS rebuilds Athena…," https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/，发布 2026-12-01；检索 2026-12-03。状态为公司披露（公开预览）。
[^s3-putrows]: AWS What's New, "Amazon S3 Tables now support writing rows directly into Apache Iceberg tables at up to 80% lower cost," https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/，发布 2026-11-29；检索 2026-12-03。成本数字为厂商宣称。
[^ignite]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/，发布 2026-11-17；检索 2026-12-03。
[^sf-expedition]: Snowflake 新闻稿，"Snowflake Helps Enterprises Deploy AI Agents with Trusted Business Context and Built-In Controls," https://www.snowflake.com/en/news/press-releases/expedition-2026-business-ontology-ai-gateway/，发布 2026-11-03；检索 2026-12-03（通过搜索摘要获取；直接抓取被拦截）。
[^sf-oci]: Oracle 新闻稿，"Oracle Expands Native AI and Data Services on OCI with Snowflake," https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/，发布 2026-10-27；检索 2026-12-03。
[^db-genie]: Databricks 新闻稿，"Databricks Launches New Always-on Genie: Autonomous AI for Complex Enterprise Work," https://www.databricks.com/company/newsroom/press-releases/databricks-launches-new-always-genie-autonomous-ai-complex，发布 2026-11-11；检索 2026-12-03。
[^gcp]: Google Cloud blog, "What's new across Google's Agentic Data Cloud," https://cloud.google.com/blog/products/databases/whats-new-across-googles-agentic-data-cloud，发布 2026-11-04；检索 2026-12-03。
[^mcp]: Model Context Protocol, "Key Changes"（2026-07-28 规范变更日志），https://modelcontextprotocol.io/specification/2026-07-28/changelog，发布 2026-07-28；检索 2026-12-03。
[^ossie]: Apache Ossie (incubating), "Updates," https://ossie.apache.org/updates/，条目日期为 2026-07-10；检索 2026-12-03。
[^kafka]: Apache Kafka, "Apache Kafka 4.3.2 Release Announcement," https://kafka.apache.org/blog/2026/10/23/apache-kafka-4.3.2-release-announcement/，发布 2026-10-23；检索 2026-12-03。
[^omnibus]: Council of the EU, "Digital rulebook: Council agrees position to simplify data protection, privacy and cyber reporting rules," https://www.consilium.europa.eu/en/press/press-releases/2026/10/21/digital-rulebook-council-agrees-position-to-simplify-data-protection-privacy-and-cyber-reporting-rules/，发布 2026-10-21；检索 2026-12-03。
[^c3]: C3.ai, Inc., Form 8-K Exhibit 99.1（Q2 FY2027 业绩），https://www.sec.gov/Archives/edgar/data/0001577526/000157752626000186/ex991-fy27xq2earnings.htm，发布 2026-12-02；检索 2026-12-03。FY2027 指引已撤回；C3.ai 财年截至 4 月 30 日。
[^oracle-aiw]: Oracle 新闻稿，"Oracle Advances Autonomous AI Lakehouse with Business Semantic Layer and Expanded Support for Iceberg Data," https://www.oracle.com/news/announcement/ai-world-oracle-advances-autonomous-ai-lakehouse-with-business-semantic-layer-and-expanded-support-for-iceberg-data-2026-10-26/，发布 2026-10-26；检索 2026-12-03。语义层宣布将"在 12 个月内"交付。
[^sap-teched]: SAP News, "Advancing SAP Lakehouse and New Data Fabric Innovations in SAP Business Data Cloud…," https://news.sap.com/2026/10/sap-lakehouse-new-data-fabric-innovations-sap-bdc-autonomous-enterprise/，发布 2026-10-29；检索 2026-12-03。推出 BDC Ontology Manager；原生支持 Iceberg，并提供基于 Polaris 的目录。
