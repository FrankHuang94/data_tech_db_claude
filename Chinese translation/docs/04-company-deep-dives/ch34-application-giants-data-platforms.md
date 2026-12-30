# 34. 应用软件巨头的数据平台
> **状态：** 上市：CRM、NOW、SAP、WDAY、PLTR · **总部：** San Francisco（Salesforce）、Santa Clara（ServiceNow）、Walldorf（SAP）、Pleasanton（Workday）、Aventura, Florida（Palantir，原为 Denver）· **成立：** 1999 年、2004 年、1972 年、2005 年、2003 年 · **最新估值/市值：** 市值分别为 $158.3B / $93.5B / $236.6B / $41.9B / $443.0B（stockanalysis.com，2026-12-02 收盘；Salesforce 为其盘后公布业绩之前；见概览表）· **最后核实：** 2026-12-03

> **研究说明。** 本次会话的网络检索额度在实时核实开始之前就已用尽。下文数字来自图谱数据集（`data/*.csv`，2026-10 核实）、`meta/research-briefing.md` 以及整合者经实时核实的登记表（`meta/verified-facts.md`，2026-11-01），独立审阅已将其应用于 Salesforce、SAP、Workday 和 ServiceNow 各节。2026 年 12 月的更新（检索 2026-12-03）将市场数据更新至 2026-12-02 收盘，加入了 Salesforce、ServiceNow 和 Workday 的第三季度业绩以及 SAP 披露的交易金额，并实时核对了 Workday、Palantir、Oracle 和 ServiceNow 的产品条目。2026-12-30，尚未核实的条目已逐一对照原始来源核查：SEC 文件、厂商文档、发布说明和价格页。

<a id="tldr"></a>
## 要点速览（TL;DR）

- **核心论点。** 智能体（agent）需要两样仅靠数据仓库无法提供的东西：跨系统的上下文，以及*回写*到记录系统（system of record）的权限。应用软件厂商掌握着写入路径和业务语义（"商机"、"事件单"或"成本中心"究竟意味着什么）。如今每家厂商都在构建一个数据层，好让它自己的智能体，而不是 Databricks 或 Snowflake 的智能体，成为"智能系统（system of intelligence）"。
- **防守。** 如果智能体接手了过去由人完成的工作，按席位定价就会暴露于风险之下。2026 年下半年，市场继续下调席位模式的估值。从 10 月的快照到 2026-12-02 收盘，ServiceNow 市值下跌约 34%，SAP 下跌约 14%，Salesforce 下跌约 16%（其第三季度业绩公布后盘后又下跌约 11%），Workday 下跌约 9%（我们的算术推算）。作为本体（ontology）与智能体厂商的 Palantir 则守住了市值，交易价格接近 **51 倍 EV/未来 12 个月收入**（按过去 12 个月计为 59 倍）。[^comps-crm][^comps-now][^comps-sap][^comps-wday][^comps-pltr] 掌握数据层可以让厂商围绕用量和智能体动作重新定价。
- **交易。** Salesforce 以约 $8B 收购 Informatica（2025 年 11 月完成），此前已收购 MuleSoft（$6.5B）、Tableau（$15.7B）和 Own（$1.9B）。ServiceNow 收购了 Moveworks（$2.85B，2025 年 12 月完成）、data.world（2025 年 7 月完成）和 Pyramid Analytics（2026 年 3 月完成）。Workday 收购了 Paradox 和 Sana（各约 $1B，2025 年底完成）。SAP 的半年报为其 2026 年的数据类收购给出了金额：**Reltio**（主数据，总对价 €1,076M）、**Dremio**（现金约 €0.5B）和 **Prior Labs**（表格基础模型，现金约 €0.4B），合计约 €2.0B（我们的加总）。[^ma-csv][^now-ir][^now-dw-close][^wday-paradox][^wday-sana][^sap-hy]
- **零拷贝是休战，而非合并。** 应用软件厂商与数据平台如今原地向对方开放数据表，而不是导出数据。Salesforce 与 Snowflake、Databricks、BigQuery 和 Redshift 进行双向共享，2026 年 11 月其与 Microsoft OneLake 的联邦查询也已 GA。SAP 把 Databricks 嵌入 Business Data Cloud；其与 Snowflake 的零拷贝连接器于 2026 年 5 月 GA，并在 TechEd（2026 年 10 月）上将 Databricks、Snowflake、Google、AWS 和 Microsoft 列为 BDC Connect 合作伙伴。Workday 与 Snowflake 的零拷贝连接于 2026 年 10 月 GA。各方仍都希望成为智能体运行的地方。[^zcpn][^sf-snow][^ignite26][^snow-sapzc][^sap-teched][^wday-snow-ga]
- **记分方式变了。** 在 Q3 FY2027（2026 年 8–10 月），Salesforce 收入增长 13%（GAAP），剔除 Informatica 后约为 9%（估算）。它不再披露 Q2 时报告的 Agentforce + Data 360 ARR 数字（约 $3.9B），转而推出一条"Data 360, Platform & Other"收入线（$3.70B，按固定汇率计 +26%），把 Informatica、MuleSoft 和 Tableau 捆绑在内，并改为披露用量数字（7.2B 个 Agentic Work Units）。[^crm-q3fy27] 恰在 Informatica 的贡献变得可见之际，投资者失去了观察数据云内生增长最清晰的窗口。
- **Everpure 视角。** SAP 的数据云运行在超大规模云厂商之上，而 Salesforce、Workday 和 ServiceNow 则把公有云与租用数据中心内的自有设备混合使用。[^app-infra] 本地部署的机会较窄但真实存在：SAP 如今拥有 Dremio，而后者本就是 FlashBlade 的合作伙伴，SAP 还正在让 BDC 原生支持 Iceberg；主权部署（SAP、Palantir、Oracle）需要本地基础设施；SaaS 数据的副本仍然需要数据发现和保护。[^briefing-a][^sap-teched]

<a id="snapshot-table"></a>
## 概览表

| 公司 | 财年 | 市值 / EV | 所用收入口径 | EV/收入 | 增长（口径） | 数据与智能体产品 |
|---|---|---|---|---|---|---|
| Salesforce（CRM） | 截至 1 月 31 日（FY2027 = 2026 年 2 月至 2027 年 1 月） | $158.3B / $192.7B | FY2027 指引中值 $46.33B | 4.2 倍（未来 12 个月代理值）（过去 12 个月 4.25 倍） | Q3 FY2027 +13%（GAAP；剔除 Informatica 约 9%，估算） | Data 360（原 Data Cloud）、Agentforce、Informatica、MuleSoft、Tableau |
| ServiceNow（NOW） | 日历年 | $93.5B / $94.9B | 过去 12 个月 $15.43B | 6.2 倍（过去 12 个月） | Q3 2026 +20.5%（GAAP） | Workflow Data Fabric、RaptorDB Pro、data.world、Pyramid Analytics、Moveworks、Super Intelligence Control Tower |
| SAP（SAP） | 日历年 | $236.6B / $236.7B | 过去 12 个月 $44.73B | 5.3 倍（过去 12 个月） | Q3 2026 总收入 +13%；云业务 +26%（IFRS） | Business Data Cloud、Datasphere、SAP Databricks、SAP Snowflake、Reltio、Dremio、Prior Labs、Joule |
| Workday（WDAY） | 截至 1 月 31 日（FY2027 = 2026 年 2 月至 2027 年 1 月） | $41.9B / $42.5B | FY2027 估算 $10.67B（订阅收入指引加服务收入） | 4.0 倍（未来 12 个月代理值） | Q3 FY2027 订阅收入 +12.8%（GAAP） | Prism Analytics、Workday Data Cloud、Illuminate 智能体、Paradox、Sana |
| Palantir（PLTR） | 日历年 | $443.0B / $432.6B | FY2026 指引中值 $8.53B | 50.7 倍（未来 12 个月代理值）（过去 12 个月 59.4 倍） | Q3 2026 +96%（GAAP）；过去 12 个月毛利率 84.7% | Foundry、Ontology、AIP |

*图 34.1 — 概览。市场数据来自 stockanalysis.com，为 2026-12-02 收盘数据，见 `data/public_comps.csv`。Salesforce 的收盘价早于其盘后发布的第三季度业绩；此后股价下跌约 11%，对应市值约 $141B（估算）。收入口径不同（过去 12 个月、指引，以及 Workday 基于订阅收入指引构建的估算），因此倍数仅供参考。[^comps-crm][^comps-now][^comps-sap][^comps-wday][^comps-pltr]*

<a id="origin-story-and-strategic-arc"></a>
## 起源与战略演进

<a id="why-application-vendors-want-the-data-layer"></a>
### 应用软件厂商为何想要数据层

二十年来，分工一直很稳定。CRM、IT 服务管理（ITSM）、ERP 和人力资源等应用负责记录交易。数据团队把这些记录复制到数据仓库中进行分析。洞察随后再通过手工或[反向 ETL（reverse ETL）](../glossary.md#reverse-etl)流回业务系统。智能体从四个方面打破了这种安排。

1. **智能体需要跨系统上下文。** 一个处理账单争议的客服智能体需要 CRM 工单、ERP 发票、合同 PDF 和产品使用日志。谁先把这些上下文组装起来，谁就能托管这个智能体。
2. **智能体需要回写。** 光回答问题是不够的。智能体必须发放抵扣额、关闭工单或修改采购订单，而这些写入操作必须遵守应用的业务规则和审批链。只有记录系统才能原生地执行这些规则。数据仓库可以读取订单表的副本，却无法安全地修改一张订单。
3. **语义存在于应用之中。** 在 SAP 中，"物料"、"公司代码"和单据流都有精确的含义，编码在数千张表里。一旦这些记录被拍平放进数据仓库，大部分含义就丢失了。应用软件厂商认为，它们自己的元数据才是智能体最好的[语义层（semantic layer）](../glossary.md#semantic-layer)，这一论点见[第 14 章](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md)。
4. **席位面临风险。** 如果智能体处理了 40% 的客服工单，客户需要的人工许可就会减少。按席位收费的厂商必须在席位数萎缩之前，转向按智能体动作或按用量单位定价。掌握数据层为它们提供了新的计量单位（处理的数据量、统一的记录数、智能体动作）来取代旧的计量单位。

还有一个防守动机。Databricks 和 Snowflake 都把自己定位为企业的"智能系统"，智能体在那里读取受治理的数据并通过 API 采取行动（[第 25 章](ch25-databricks.md)、[第 26 章](ch26-snowflake.md)）。如果这种模式胜出，CRM 和 ERP 就会沦为薄薄的交易后端，估值如同公用事业。应用软件厂商的回应是自己运行智能体，并把数据平台变成与之共享数据的对等方。

> **类比：芯片领域的垂直整合。** Apple 把 Mac 从 Intel 处理器转向自研的 M 系列芯片，因为底层决定了电池续航、每瓦性能和开发者体验。构建数据云的应用软件厂商下的是同样的赌注：谁控制了智能体之下的那一层，谁就控制了体验和利润。这个类比也带有警示。Apple 仍然从 TSMC 购买晶圆。Salesforce、SAP 和 Workday 仍然从 AWS、Azure 和 Google 租用计算和存储。它们整合的是设计层（语义、元数据、智能体），而不是晶圆厂。

<a id="the-arc-20182026"></a>
### 演进轨迹，2018–2026 年

这一转变分三波展开。2018 至 2019 年，厂商收购集成与 BI：MuleSoft、Datorama 和 Tableau。2022 至 2025 年，它们在此之上构建数据云：Salesforce 的客户数据平台变成了 Data Cloud（2025 年 10 月更名为 Data 360），ServiceNow 推出 Workflow Data Fabric（2024 年 10 月），SAP 先后推出 Datasphere 和 Business Data Cloud（2025 年 2 月），Workday 推出 Workday Data Cloud（2025 年 9 月）。2025 和 2026 年，它们直接收购数据管理和智能体前端：Informatica、Moveworks、data.world、Paradox、Sana、Reltio、Dremio 和 Prior Labs。

```mermaid
timeline
    title 应用软件厂商的数据与智能体收购，2018 至 2026 年
    2018 : Salesforce 以 65 亿美元收购 MuleSoft : Salesforce 收购 Datorama
    2019 : Salesforce 以 157 亿美元收购 Tableau
    2022 : Salesforce 推出 Genie 客户数据平台，后更名 Data Cloud（现为 Data 360）
    2024 : Workday 收购 HiredScore 与 Evisort : Salesforce 以 19 亿美元收购 Own : Agentforce 发布 : ServiceNow 发布 Workflow Data Fabric
    2025 : SAP 携手 Databricks 推出 Business Data Cloud : ServiceNow 收购 Moveworks 与 data.world : Salesforce 以约 80 亿美元收购 Informatica : Workday 收购 Paradox 与 Sana : Workday Data Cloud 发布 : SAP 加入 BigQuery 与 Snowflake : Data Cloud 更名为 Data 360
    2026 : ServiceNow 收购 Pyramid Analytics : SAP 收购 Reltio、Dremio 与 Prior Labs : Salesforce 披露 Data 360 ARR 达 24 亿美元，随后停止披露 : Workday 与 Snowflake 零拷贝 GA
```

*图 34.2 — 收购顺序沿技术栈向下推进，从 BI 与集成（2018–19 年）到数据目录、主数据、表格模型和智能体前端（2024–26 年）。数值来自 `data/ma_deals.csv`；2025 年 Workday Data Cloud、SAP 合作伙伴和 Data 360 条目来自 `meta/verified-facts.md`；Paradox 与 Sana 的完成情况来自 Workday 的新闻稿。[^ma-csv][^wday-dc][^sap-snow][^wday-paradox][^wday-sana][^sap-hy][^crm-q3fy27][^wday-snow-ga]*

<a id="product-and-technology"></a>
## 产品与技术

<a id="the-common-architecture"></a>
### 共同架构

本章中的每家厂商都在向同一个四层设计收敛。记录系统保存交易。由厂商运营的数据云保存经过协调的副本或元数据、一个数据目录以及业务语义。零拷贝（zero-copy）连接让外部数据平台读取这些表，也让数据云读取各平台的表，而无需批量导出。智能体位于最上层，通过数据云读取数据，并通过应用自身的 API 和规则回写。

```mermaid
flowchart TB
    subgraph SOR["记录系统"]
        CRM["CRM 与客户服务"]
        ERP["ERP 与财务"]
        HCM["人力资源与薪酬"]
        ITSM["IT 与工作流"]
    end
    subgraph DC["应用软件厂商数据云"]
        ING["数据摄取与集成<br/>MuleSoft、Informatica、连接器"]
        HARM["协调后的数据模型<br/>用户画像、数据产品"]
        CAT["数据目录与语义<br/>元数据、数据血缘、策略"]
    end
    subgraph EXT["外部数据平台"]
        SNOW["Snowflake"]
        DBX["Databricks"]
        BQ["Google BigQuery"]
    end
    subgraph AG["智能体"]
        AGT["厂商智能体<br/>Agentforce、Joule、Now Assist、Illuminate"]
        GOV["智能体治理<br/>信任层、控制塔"]
    end
    CRM --> ING
    ERP --> ING
    HCM --> ING
    ITSM --> ING
    ING --> HARM
    HARM --> CAT
    CAT <-->|"零拷贝查询与共享"| SNOW
    CAT <-->|"零拷贝查询与共享"| DBX
    CAT <-->|"零拷贝查询与共享"| BQ
    CAT --> AGT
    GOV --> AGT
    AGT -->|"通过应用 API 与规则回写"| SOR
```

*图 34.3 — 应用软件厂商的数据层。决定性的是最后一个箭头：通过应用的业务逻辑进行回写，是数据平台无法复制的。*

### Salesforce

Salesforce 的数据层起初是一个面向营销的客户数据平台。它在 Dreamforce 2022 上以"Genie"之名重新发布，随后更名为 **Data Cloud**。[^sf-dc-hist] 它把 CRM 对象和外部数据摄取到一个湖仓一体（lakehouse）式的存储中，把身份解析为统一的用户画像，并将其开放给 Agentforce、Tableau 和各个 CRM 应用。在 2025 年 10 月（约 10 月 14 日）的 Dreamforce 上，Salesforce 将其更名为 **Data 360**，归入"Agentforce 360"品牌之下。[^sf-d360]

有两项功能最为重要。第一，**Zero Copy Partner Network**（2024 年 4 月）让 Data 360（当时为 Data Cloud）可以原地查询 Snowflake、Databricks、BigQuery 和 Redshift 的表，并把自己的对象反向开放给它们。[^zcpn] 发布时只有与 Snowflake 和 BigQuery 的连接已全面可用（GA）；与 Databricks 和 Redshift 的连接仍处于试点阶段。[^sf-snow] 第二，**Informatica**（2025-11-18 完成，约 $8B 股权价值）带来了企业级数据目录、主数据管理（MDM）、数据质量以及跨非 Salesforce 系统的集成能力。[^infa] 加上 MuleSoft，Salesforce 如今拥有三大企业集成业务中的两个（[第 10 章](../02-pipelines-and-governance/ch10-ingestion-and-integration.md)）。2024 年 9 月发布、2024-10-29 起全面可用的 **Agentforce** 是智能体层。它基于 Data 360 的上下文进行推理，通过 CRM 流程和 API 采取行动，并配有一个对数据脱敏并记录提示词的"信任层"。[^af-launch]

公司披露的规模指标是 FY2025（2024 年 2 月至 2025 年 1 月）末约 **$900M、增长约 120%** 的 **"Data Cloud and AI" 年度经常性收入（ARR）**。[^sf-q4fy25] 到 **Q2 FY2027**（2026 年 5–7 月；2026-08-26 公布），Salesforce 披露 **Agentforce + Data 360 ARR 约 $3.9B（增长超过 210%）**，其中 Agentforce ARR 超过 $1.5B（增长 >240%），**Data 360 ARR 为 $2.4B（增长 >200%），其中包含 $1.1B 的 Informatica Cloud ARR**。它还披露该季度"Agentic Work Units"达 32 亿个（环比 +97%）。Q2 总收入为 $11.345B（+11%，GAAP），当时的 FY2027 收入指引为 $46.10–46.40B。[^crm-q2fy27] 有三点需要注意。所有 ARR 数字均为公司披露，并非 GAAP 收入。剔除 Informatica 后，Data 360 ARR 约为 $1.3B（我们的算术推算），因此三位数增长中有很大一部分来自收购。另外，Q2 中 Agentforce ARR 的定义被扩大，纳入了 Slackbot 和"Headless 360"，因此增长率并非同口径比较。Salesforce 还在 2025 年 9 月与 Snowflake 共同牵头发起了 Open Semantic Interchange（OSI），这表明它宁愿共享语义，也不愿为之争夺。[^osi]

**Q3 FY2027 改变了投资者能看到的东西。** 在截至 2026 年 10 月的季度（2026-12-02 公布），收入为 **$11.63B，增长 13%**（GAAP），其中 **$470M 来自 Informatica**。剔除 Informatica 后，增长约为 9%（估算，我们的算术推算）。Salesforce 没有再次披露 Agentforce + Data 360 ARR 数字，而是推出了一种 GAAP 收入拆分：

- **Apps：** $7.40B，按固定汇率计 +9%。
- **"Data 360, Platform & Other"：** $3.70B，按固定汇率计 +26%。这条收入线把 Data 360 与 Informatica、MuleSoft 和 Tableau 捆绑在一起。

用量指标改为披露规模：

- **Agentic Work Units：** 本季度 7.2B 个，Q2 重述为 4.0B 个。
- **Data 360 数据摄取：** 177 万亿条记录（+461%），其中 146 万亿条通过 Zero Copy 接入。

当前剩余履约义务（cRPO）为 $33.6B，增长 14%。Salesforce 将 FY2027 收入指引微调至 $46.25–46.40B，其中 Informatica 贡献略高于 3 个百分点，并指引 Q4 收入增长 8–10%。股价盘后下跌约 11%。[^crm-q3fy27] 由此可得出两种解读。

- **看多解读：** 零拷贝的规模表明，数据层在不被复制的情况下得到了大量使用，这正是本章所描述的架构。
- **看空解读：** 剔除 Informatica 后，核心业务仅以高个位数增长。反映数据云势头的最佳单一披露（ARR）已被一个混合了四项业务的分部所取代。

产品方面，Dreamforce 2026（2026-09-15 至 17 日）推出了 AIforce（一个把 Salesforce 带到其他 AI 界面的交互层），以及 **Agent Context Engine**（一个跨智能体共享的上下文层）。我们未能从 Salesforce 自己的页面确认其 GA 日期。开放约 200 个 Data 360 API（公司披露）的 Data 360 MCP Server 已于 8 月 GA。[^sf-df26] 在 2026 年 11 月的 Microsoft Ignite 上，Data 360 与 OneLake 的联邦查询已 GA，Data 360 指向 OneLake 的快捷方式（shortcut）则进入预览。[^ignite26]

### ServiceNow

ServiceNow 于 2024-10-23 推出 **Workflow Data Fabric**。它运行在 ServiceNow 的高性能数据库 **RaptorDB Pro** 之上（源自 Postgres，ServiceNow 宣传其在自家平台上速度更快），并增加了连接外部平台的零拷贝连接器和一个数据目录。2025 年 5 月（Knowledge 2025 大会），ServiceNow 推出了拥有 100 多家数据合作伙伴的"Workflow Data Network"。新闻稿列出了面向 Databricks、Snowflake、BigQuery、Redshift、Oracle、SQL Server、Teradata 和 Cloudera 的零拷贝连接器（公司披露），但未说明每个连接器的发布阶段。[^now-ir][^now-wdf] **data.world** 收购（2025 年 5 月宣布，条款未披露）增加了一个知识图谱（knowledge graph）目录；它是独立于 RaptorDB Pro 的另一项资产。该交易已于 2025 年 7 月完成，ServiceNow 称其对财务报表不重大；各文件均未给出具体日期。[^dataworld][^now-dw-close] 2026 年 2 月，ServiceNow 宣布收购 **Pyramid Analytics**，这是一个 AI 分析、数据科学与数据准备平台，将作为 Workflow Data Fabric 之上的分析层。该交易于 2026-03-10 完成，条款未披露。[^now-dw-close] **Moveworks**（$2.85B，在美国司法部提出第二次信息请求后于 2025-12-15 完成）增加了一个企业搜索与智能体入口，供 IT、人力资源和财务等部门的员工使用。[^moveworks] 在 Knowledge 2025 上推出、用于在一个控制台中治理 ServiceNow 和第三方智能体的 **AI Control Tower**，如今已是正式发售的产品，并更名为 **Super Intelligence Control Tower**。Q3 2026 的新闻稿称，来自 Armis 和 Veza 收购的能力为其提供支持；管理层在电话会上表示，Control Tower 的净新增 ACV 同比增长超过六倍（媒体报道的电话会记录）。[^now-act][^now-q3]

ServiceNow 的切入点是工作流。它的记录是工单、审批和变更请求，也就是智能体采取行动时必须遵循的步骤。Q2 2026 GAAP 收入为 $3.99B，增长 24%，其中部分增长可能来自收购。[^now-fin] 在 Q3 2026（7–9 月），收入为 **$4,106M，增长 20.5%**（GAAP），订阅收入为 $3,988M（+21%），cRPO 为 $13.65B（+20.5%）。ServiceNow 将其 2026 年 AI 年度合同价值（ACV）目标从年初的 $1B 上调至 **$1.7B**（公司披露），并将 FY2026 订阅收入指引定为 $15.78–15.79B（+22.5%）。[^now-q3] AI 数字并未阻止估值下调。ServiceNow 市值在 2026-10-01 至 2026-12-02 之间下跌约三分之一，是本章各厂商中跌幅最大的。我们无法把公司自身的原因与席位制软件全行业的抛售区分开来。[^comps-now]

### SAP

SAP 于 2025 年 2 月宣布推出 **Business Data Cloud（BDC）**，合作伙伴为 Databricks。[^sap-bdc] BDC 把 SAP 应用数据打包成精选的"数据产品"，并完整保留 SAP 语义。它整合了 **Datasphere**（SAP 早先的数据仓库服务）和 SAP Analytics Cloud。它还嵌入了 **SAP Databricks**，即由 SAP 销售的 Databricks 环境，两者之间通过 Delta Sharing 实现零拷贝共享。随后，SAP 加入了 Google BigQuery（2025 年 10 月），并于 2025-11-04 在 TechEd 上把 Snowflake 作为 BDC 解决方案扩展加入：**SAP Snowflake**（BDC 内由 SAP 托管的 Snowflake，计划 2026 年第一季度 GA）和 **SAP BDC Connect for Snowflake**（零拷贝共享，计划 2026 年上半年推出）。Snowflake 是继 SAP Databricks 和 BigQuery 之后的第三笔此类合作。[^sap-snow] 零拷贝部分如期上线：Snowflake 的发布说明显示，SAP BDC Zerocopy Connector 于 2026-05-04 全面可用。同一份说明涵盖两条路径：没有 Snowflake 账户的 SAP 客户可以在 SAP 自己的客户门户中开通 **SAP Snowflake**，已有 Snowflake 账户的客户则通过 BDC Connect 连接。因此，由 SAP 托管的版本自 2026 年 5 月起即可订购，比计划晚了约一个季度。[^snow-sapzc] SAP 的助手 **Joule** 如今承载着在 S/4HANA 和 SuccessFactors 内部采取行动的智能体。

在 **TechEd Berlin（2026-10-27 至 29 日）**上，SAP 推动 BDC 走向开放格式。[^sap-teched]

- **开放格式：** 原生支持 Apache Iceberg，以及基于 Apache Polaris 构建的通用目录。SAP 计划这些湖仓功能（包括 Dremio 引擎）于 2027 年第一季度 GA。
- **BDC 内的 Dremio：** 跨 SQL Server、MongoDB、Oracle 和 Postgres 的 Dremio 联邦查询，外加 Dremio 的 Reflections 加速。
- **五家零拷贝合作伙伴：** BDC Connect 现已列出 Databricks、Snowflake、Google、AWS 和 Microsoft，但五家中有两家仍只是计划。SAP 于 2025 年 11 月宣布与 Microsoft Fabric 的连接，计划 2026 年第三季度推出；该日期已过，目标现为 2027 年第一季度末（heise，媒体报道）。SAP 计划通过 Amazon Athena 与 AWS 的连接在 2027 年上半年推出。[^sap-fabric]
- **主数据与语义：** SAP Reltio 在 BDC 内全面可用，SAP 还推出了 BDC Ontology Manager，计划 2026 年 11 月进入测试版。
- **SAP Databricks：** 将加入 Lakeflow、Agent Bricks、Unity Gateway 和 Lakebase，未给出日期。

**SAP 付了多少钱。** SAP 在 2026 年进行了三笔数据与 AI 收购，其 2026 年半年报（IFRS）披露了价格。[^sap-hy]

- **Reltio**（云端主数据管理）：2026-03-27 宣布，2026-05-07 完成，总对价 **€1,076M**。其中包括 €979M 现金、€96M 替代股权奖励和 €1M 其他对价，另加重新计量的此前所持 3% 股权，价值 €56M。初步商誉为 €701M。
- **Dremio**（Iceberg 湖仓引擎与数据目录）：2026-05-04 与 Prior Labs 一同宣布，2026-07-06 完成，现金对价 **约 €0.5B**。
- **Prior Labs**（表格基础模型，可直接基于业务表格做预测）：2026-07-16 完成，现金对价 **约 €0.4B**。

SAP 预计 Dremio 和 Prior Labs 合计将使 2026 年非 IFRS 营业利润减少超过 €100M。按欧洲央行 1.1770 的汇率，三笔交易分别约合 $1.27B、$0.59B 和 $0.47B（估算；未核对 Dremio 和 Prior Labs 完成日的汇率）。与 Dremio 2022 年 1 月 E 轮 $2B 的估值（公司披露，`data/private_funding.csv`）相比，这一价格格外醒目。仅按现金对价计算，SAP 支付的约为该估值的 30%，不过待 SAP 完成购买价格分摊后，非现金部分可能会增加总额。这是本图谱中最清晰的已披露案例：一个过时的 2021–22 年数据基础设施估值，以远低于峰值的价格完成了交易。[^dremio][^sap-hy][^funding] 对 Everpure 而言，这是本章最相关的一笔交易，因为 Dremio 此前已与 FlashBlade 推出了联合的混合湖仓解决方案（[第 7 章](../01-data-systems-foundations/ch07-open-table-formats.md)）。[^briefing-a] SAP 披露 Q3 2026 IFRS 收入为 €10.27B，云收入增长 26%，当前云积压订单为 €24.14B（+28%）。[^sap-q3]

### Workday

Workday 的数据历程始于 **Platfora**（2016 年），后者演变为 **Prism Analytics**，一款把外部数据与人力资源和财务记录融合的工具。[^ma-csv] 2025 年，它围绕智能体重新定位。它宣布推出 **"Agent System of Record"**，用于登记和治理自有及第三方智能体。[^wday-agents] 它收购了 **Paradox**（面向一线招聘的对话式招聘），交易于 2025-10-01 完成；Workday 的新闻稿未给出价格，但行业媒体援引一份 SEC 文件称其为 $1.0B 现金（媒体报道）。[^wday-paradox] 它还以约 $1.1B（签约时公司披露）收购了 **Sana**（AI 搜索、智能体与学习），交易于 2025-11-04 完成。[^wday-sana] 此前它已收购 HiredScore（2024 年 2 月）和 Evisort（2024 年 9 月）。在 2025-09-16 的 Workday Rising 大会上，它宣布推出 **Workday Data Cloud**，零拷贝合作伙伴为 Databricks、Salesforce 和 Snowflake；Google BigQuery 于 2025-11-19 加入。Data Connect 通过 Apache Iceberg 进行双向数据共享，Prism Analytics 则接受入站的零拷贝查询。Snowflake 将这种连接描述为指向存放在 Workday Data Cloud 中 Parquet 文件的外部托管 Iceberg 表。[^wday-dc] 与 Snowflake 的连接最先有带日期的 GA 公告，时间为 2026-10-07。Snowflake 原地查询 Workday Data Cloud 的表，每次查询都会联系 Workday 以确保结果新鲜，首先提供精选的人力资源对象（员工、职位、薪酬），财务数据随后跟进。Workday 原计划在 2026 年上半年开放早期采用者访问，并在当年晚些时候 GA；其官网页面现已列明，零拷贝访问可在 Google BigQuery（2026-11-02 GA）、Salesforce Data 360 和 Snowflake 中使用。Databricks 落后一步：其连接器于 2026-10-08 以公开测试版推出，Workday 仍把它与 Amazon SageMaker 一起列为早期访问。[^wday-snow-ga] Q2 FY2027（2026 年 5–7 月）GAAP 收入为 $2.649B，订阅收入增长 13.9%。[^wday-q2] 在 Q3 FY2027（2026 年 8–10 月），收入为 **$2.705B**（+11.2%），订阅收入为 $2.532B（+12.8%），均为 GAAP。12 个月订阅积压订单为 $9.216B（+12.3%）。Workday 将 FY2027 订阅收入指引定为 $9.958B（+13%），Q4 订阅收入增长指引为 +10%，呈放缓态势。它提到本季度新增 AI 年度合同价值约 $150M（公司披露）。[^wday-q3]

### Palantir

Palantir 是个异类：一家应用与智能体公司，却没有自己的传统记录系统。它的 **Ontology（本体）** 把来自其他系统的数据映射为业务对象（一座"工厂"、一批"货运"、一份"理赔"），附带属性、关系和*动作*，即回写到源系统的受治理函数。**AIP**（Artificial Intelligence Platform，2023 年）让语言模型能够基于这些对象和动作运行。[^pltr-aip] 实际上，Palantir 是在其他厂商的记录之上构建了上文所述的语义层和回写层。这就是为什么市场给予它约 59 倍过去 12 个月收入（按其 FY2026 指引为 51 倍）的估值，而老牌厂商的交易倍数只有 4–6 倍。[^comps-pltr] 其 Q3 2026 收入为 $2.31B，增长 96%（GAAP）。美国商业收入（$984M，+148%）首次超过美国政府收入（$953M）；这对本章很重要，因为正是商业客户在 Palantir 与应用软件厂商的智能体之间做选择。[^pltr-q3] 2025-03-13，Palantir 与 Databricks 宣布建立战略产品合作关系。该合作通过 Unity Catalog 和 Delta Sharing 把 Palantir 的 AIP 和 Ontology 连接到 Databricks Data Intelligence Platform，并列出了公共部门和私营部门的共同用户。商业条款未披露。[^pltr-dbx] 2025-10-16，Palantir 又与 Snowflake 建立了类似的合作关系，在 Foundry 和 AIP 与 Snowflake 的 Iceberg 表之间实现双向零拷贝访问。[^pltr-snow][第 31 章](ch31-analytical-engine-challengers-legacy.md)对 Ontology 有深入介绍。

<a id="microsoft-dynamics-and-oracle-fusion-brief"></a>
### Microsoft Dynamics 与 Oracle Fusion（简述）

**Microsoft** 的路径最简单，因为它同时拥有数据平台。Dataverse 中的 Dynamics 365 和 Power Platform 数据可以链接进 **Fabric** 的 OneLake，而 OneLake 可将 Snowflake、Azure SQL 和 Cosmos DB 镜像为 Delta 表。语义层 Fabric IQ 于 2025 年 11 月进入预览。在 2026 年 11 月的 Ignite 上，它与 Microsoft Copilot 和 Fabric 应用的集成已 GA，Microsoft 新的 PostgreSQL 服务 Azure HorizonDB 也已 GA。[^fabric-mirror][^ignite][^ignite26] **Oracle** 提供 Fusion Data Intelligence（基于 Fusion ERP 和 HCM 的预置分析）。在 2026-10-27 的 AI World 上，它加入了"Deep Insight"智能体，计划在 12 个月内全面可用。它的智能体构建工具是 **AI Agent Studio for Fusion Applications**：2025 年 3 月推出，2025 年 10 月增加了市场、多厂商模型支持和 MCP，2026 年 3 月又增加了智能体式应用构建器，Oracle 称这些均不额外收费。[^oracle-fdi][^oracle-aas] 它还提供 Autonomous AI Lakehouse（2025 年 10 月 GA），该产品在 2026 年 10 月获得了对 Iceberg 表的完整创建、更新和删除能力，并计划"在 12 个月内"推出业务语义层和 AI 数据目录。它还在 Azure、Google Cloud 和 AWS 内运行数据库服务，并计划将 Snowflake 作为 OCI 第一方服务提供。[^oracle-aiw][^oracle-lh26] 两者都能把应用、数据平台和基础设施捆绑在一起，这是任何纯应用软件厂商都做不到的。

| 厂商 | 数据产品 | 数据目录 / 语义 | 零拷贝合作伙伴 | 智能体产品 | 定价模式（智能体） | 主要数据类收购 | 指标（已标注） |
|---|---|---|---|---|---|---|---|
| Salesforce | Data 360（原 Data Cloud） | Informatica 目录与 MDM；Tableau Semantics | Snowflake、Databricks、BigQuery、Redshift；OneLake（联邦查询 2026 年 11 月 GA） | Agentforce | 按对话或按动作计费（Flex Credits），另有按用户附加包 | MuleSoft、Tableau、Own、Informatica | Q3 FY2027 "Data 360, Platform & Other"收入 $3.70B，按固定汇率 +26%（GAAP 分部，含 Informatica、MuleSoft、Tableau）；最后一次披露的 Data 360 ARR 为 $2.4B，Q2 FY2027（公司披露） |
| ServiceNow | Workflow Data Fabric、RaptorDB Pro | data.world 知识图谱（2025 年 7 月完成）；CMDB | Databricks、Snowflake、BigQuery、Redshift、Oracle、SQL Server、Teradata、Cloudera（2025 年 5 月列名的连接器）；拥有 100 多家合作伙伴的 Workflow Data Network | Now Assist 智能体、Moveworks、Super Intelligence Control Tower | 自 2026 年 4 月起每个套餐都包含 AI（Foundation、Advanced、Prime 三档），在席位之上附带一个 AI 用量池[^now-proplus] | Moveworks、data.world、Pyramid Analytics | Q3 2026 收入 $4.11B，+20.5%（GAAP）；2026 年 AI ACV 目标 $1.7B（公司披露） |
| SAP | Business Data Cloud、Datasphere | SAP 数据产品；基于 Polaris 的通用目录；Reltio MDM；BDC Ontology Manager | Databricks（嵌入）；BDC Connect 连接 Snowflake（2026 年 5 月 GA）和 Google BigQuery；Microsoft Fabric（计划 2027 年第一季度）和 AWS（计划 2027 年上半年）[^sap-fabric] | Joule 智能体 | BDC 按容量单位（Capacity Units）；智能体按动作消耗 AI 单位（AI Units）[^sap-price] | Sybase（2010 年）、Reltio、Dremio、Prior Labs（2026 年） | Q3 2026 云收入 +26%（IFRS） |
| Workday | Prism Analytics、Workday Data Cloud | Workday 业务对象 | Snowflake（2026 年 10 月 GA）；BigQuery（2026 年 11 月 GA）；Salesforce Data 360（可用）；Databricks（2026 年 10 月公开测试版） | Illuminate 智能体、Agent System of Record、Sana 智能体 | 订阅加 Flex Credits（按年购买，随智能体任务消耗）[^wday-flex] | Platfora、Evisort、Paradox、Sana | Q3 FY2027 订阅收入 +12.8%（GAAP） |
| Palantir | Foundry | Ontology（对象加动作） | Databricks（合作关系，2025 年 3 月）、Snowflake（合作关系，2025 年 10 月） | AIP | 大型企业与政府合同 | 无重大收购 | Q3 2026 收入 $2.31B，+96%（GAAP） |
| Microsoft | Fabric、OneLake、Dataverse | Purview；Fabric IQ（集成于 2026 年 11 月 GA） | 将 Snowflake 等镜像进 OneLake；Data 360 联邦查询 | Copilot、Copilot Studio 智能体 | Fabric 按容量单位；智能体按 Copilot Credits（2025-09-01 起取代按消息计费）[^ms-credits] | Citus Data（数据库，2019 年） | 2025 年 Fabric 付费客户 19,000 多家（公司披露） |
| Oracle | Fusion Data Intelligence、Autonomous AI Lakehouse | 业务语义层与 AI 数据目录计划在 12 个月内推出（2026 年 10 月） | Database@Azure、@Google Cloud、@AWS；计划将 Snowflake 作为 OCI 第一方服务 | AI Agent Studio for Fusion Applications；Deep Insight 智能体（计划中） | Fusion 客户使用 Agent Studio 不额外收费（公司披露） | BlueKai、Datalogix（均已退出） | Q1 FY2027 OCI 收入 +121%（GAAP，媒体报道） |

*图 34.4 — 七家厂商，一种架构。差别在于语义从何而来（自有记录、收购来的数据目录，或架在他人记录之上的本体），以及底层基础设施归谁所有。[^comps-now][^comps-sap][^comps-wday][^comps-pltr][^fabric-cust][^comps-orcl][^crm-q3fy27][^now-q3][^sap-teched][^snow-sapzc][^wday-snow-ga][^pltr-dbx][^oracle-aas][^oracle-lh26][^ignite26]*

<a id="the-zero-copy-alliance-graph"></a>
### 零拷贝联盟关系图

在此语境下，"零拷贝"通常意味着**联邦查询加元数据共享**。一个平台获得另一个平台数据表的凭证和模式，并原地读取它们，有时会缓存结果。批量数据留在原处，因此无需每晚导出再做对账。但它并非免费：查询仍然要跨越网络，源平台仍会收取计算费用，延迟也会上升。

```mermaid
flowchart LR
    subgraph APPS["应用软件厂商"]
        SF["Salesforce Data 360"]
        NOW["ServiceNow Workflow Data Fabric"]
        SAP["SAP Business Data Cloud"]
        WD["Workday"]
        PL["Palantir Foundry"]
    end
    subgraph PLAT["数据平台"]
        SN["Snowflake"]
        DB["Databricks"]
        BQ["Google BigQuery"]
        RS["Amazon Redshift"]
        OL["Microsoft OneLake"]
    end
    SF -->|"双向，GA"| SN
    SF -->|"零拷贝"| DB
    SF -->|"零拷贝"| BQ
    SF -->|"零拷贝"| RS
    SF -->|"联邦查询 GA，2026 年 11 月"| OL
    SAP -->|"嵌入 SAP Databricks"| DB
    SAP -->|"BDC 零拷贝连接器 GA，2026 年 5 月"| SN
    SAP -->|"零拷贝，2025 年 10 月"| BQ
    SAP -.->|"BDC Connect，计划 2027 年第一季度"| OL
    NOW -->|"零拷贝连接器"| DB
    NOW -->|"零拷贝连接器"| SN
    NOW -->|"零拷贝连接器"| BQ
    WD -->|"零拷贝，2026 年 10 月测试版"| DB
    WD -->|"经由 Iceberg 零拷贝，2026 年 10 月 GA"| SN
    WD -->|"零拷贝，可用"| SF
    WD -->|"零拷贝，2026 年 11 月 GA"| BQ
    PL -->|"合作关系，2025 年 3 月"| DB
    PL -->|"经由 Iceberg 零拷贝，2025 年 10 月"| SN
    OL -->|"镜像"| SN
```

*图 34.5 — 谁与谁共享数据。实线已在图谱资料来源中得到确认，要么已 GA，要么有带日期的公告。虚线表示已宣布但尚未上线。2025 年 11 月至 2026 年 12 月间，有四条连接从"已宣布"变为 GA：SAP–Snowflake 零拷贝（2026 年 5 月）、Workday–Snowflake（2026 年 10 月）、Workday–BigQuery（2026 年 11 月）和 Salesforce–OneLake 联邦查询（2026 年 11 月）。Databricks 和 Snowflake 位于中心：每家应用软件厂商都与两者相连，而不是选边站。[^zcpn][^sf-snow][^sap-bdc][^sap-snow][^snow-sapzc][^sap-teched][^wday-dc][^wday-snow-ga][^pltr-dbx][^pltr-snow][^now-wdf][^sap-fabric][^ignite26][^fabric-mirror]*

> **类比：共享虚拟内存。** 零拷贝共享相当于数据中心版的 CPU 与 GPU 之间的共享虚拟内存（CUDA 统一内存、OpenCL SVM）。两个设备寻址同一个虚拟空间，因此程序传递的是指针，而不必设置一次 DMA 拷贝。IOMMU 按页权限检查每一次访问，在这里扮演这一角色的是数据目录的访问策略。与统一内存一样，拷贝并没有消失，而是变成了隐式的：页面按需迁移，热数据在访问方被缓存。性能取决于访问模式，带宽账单（在这里是云出口流量费（egress fees）和查询计算费）照样会到来。零拷贝消除的是对账问题，而不是物理规律。

<a id="how-it-makes-money"></a>
## 盈利模式

定价正从**席位**转向**智能体动作**和**数据用量**。每家厂商仍在销售席位，但都在增加新的计量单位。

| 厂商 | 旧单位 | 新单位（列明之处为公司披露） | 备注 |
|---|---|---|---|
| Salesforce | 按版本、按用户、按月 | Agentforce 每次对话 $2（自 2024 年）或 Flex Credits 每次动作 $0.10，以每 100,000 credits $500 的方式出售（自 2025 年），两者在 2026 年 12 月仍都在列；Data 360（原 Data Cloud）用于摄取和处理的 credits | 按动作定价把收入与智能体的工作量挂钩，而非与员工人数挂钩[^af-price] |
| ServiceNow | 按处理人员席位、分档 | 自 2026-04-09 起分为三档且都包含 AI（Foundation、Advanced、Prime），在席位之上附带一个 AI 用量池。此前由高价的 Pro Plus 和 Enterprise Plus 档位承载 Now Assist 与 AI 智能体 | 追加销售如今是从 AI 辅助升级到自主智能体；ServiceNow 拒绝披露价格（媒体报道）[^now-proplus] |
| SAP | 指名用户和全用途当量（FUE） | BDC 容量单位；高级 AI 按 AI 单位计费，标准智能体每次动作 0.02、高级智能体每次动作 0.05（2026 年 12 月目录标准）。基础版 Joule 已包含在云订阅中[^sap-price] | RISE with SAP 订阅是主要的云合同 |
| Workday | 按员工、按年（HCM） | Flex Credits，FY2026（2025 年 2 月至 2026 年 1 月）推出：按年购买 credits，随智能体完成工作而消耗[^wday-flex] | 按员工数定价受智能体的直接冲击小于客服席位 |
| Palantir | 企业与政府合同 | 部分商业交易中按用量计费的 Foundry/AIP 计算 | 没有需要捍卫的席位基础 |

*图 34.6 — 定价单位。厂商正在增加随智能体活动增长的计量单位，以免收入随人员数量减少而萎缩。*

**算例（示意，估算）。** 一个联络中心每年处理 100 万次对话，配备 100 名人工坐席。假设每个席位每用户每月 $150，即每年 $180K。如果 AI 智能体解决了 40% 的对话（400,000 次），平均每次三个动作，按每次动作 $0.10 的 Flex Credit 定价可带来 $120K。按每次对话 $2 的价格（Salesforce 仍提供这一选项）则会带来 $800K。与此同时，客户可能削减 30 个席位，节省 $54K。由此得出两点启示。智能体定价可以弥补甚至超过流失的席位收入，但选择哪种计量方式会让账单相差近七倍：同样一次对话，一种是 $2，另一种约为 $0.30。按这些目录价计算，盈亏平衡点是每次对话 20 个动作。低于这一数字，买家会选择 Flex Credits，并把价格压向底层模型和计算成本。

> **类比：金融。** 席位定价是一种与客户员工人数挂钩的年金。智能体定价则是对交易量收取的通行费。这种转换降低了对裁员的敞口，却增加了波动性，这与让 Snowflake 季度业绩更难预测的按用量收入特征如出一辙（[第 35 章](../05-business-and-economics/ch35-business-models.md)）。

<a id="financials"></a>
## 财务数据

| 公司 | 收入数字 | 口径 | 增长 | EV/收入（日期） |
|---|---|---|---|---|
| Salesforce | Q3 FY2027（2026 年 8–10 月）$11.63B，含 Informatica $470M；过去 12 个月 $45.31B；FY2027 指引 $46.25–46.40B；Q2 为 $11.345B（+11%） | GAAP；公司指引 | Q3 +13%（剔除 Informatica 约 9%，估算） | 按全年指引 4.2 倍；过去 12 个月 4.25 倍（2026-12-02，业绩发布前股价） |
| ServiceNow | Q3 2026（7–9 月）$4.106B；过去 12 个月 $15.43B；FY2026 订阅收入指引 $15.78–15.79B | GAAP；公司指引 | Q3 +20.5% | 6.2 倍过去 12 个月（2026-12-02） |
| SAP | Q3 2026（7–9 月）€10.27B；过去 12 个月 $44.73B（美元，stockanalysis） | IFRS | 云业务 +26%；总收入约 13% | 5.3 倍过去 12 个月（2026-12-02） |
| Workday | Q3 FY2027（2026 年 8–10 月）$2.705B；FY2027 订阅收入指引 $9.958B | GAAP；公司指引 | 总收入 +11.2%；订阅收入 +12.8% | 4.0 倍未来 12 个月代理值（2026-12-02） |
| Palantir | Q3 2026 $2.31B；过去 12 个月 $7.29B；FY2026 指引 $8.530–8.534B；FY2025 $4.48B | GAAP；公司指引 | Q3 +96% | 按全年指引 50.7 倍；过去 12 个月 59.4 倍（2026-12-02） |

*图 34.7 — 财务概览，来自 `data/public_comps.csv` 和 `data/company_financials.csv`。SAP FY2026 指引仅涵盖云与软件业务（按固定汇率计 €36.3–36.8B）。Workday 的未来 12 个月代理值在订阅收入指引之上加入了约 $0.71B 的服务收入估算，因为 Workday 已不再给出总收入指引。[^comps-crm][^crm-q3fy27][^now-q3][^sap-q3][^wday-q3][^pltr-q3][^pltr-fin]*

```mermaid
xychart-beta
    title "EV/收入倍数，2026 年 12 月 2 日（混合过去 12 个月与指引口径）"
    x-axis ["Workday", "Salesforce", "SAP", "ServiceNow", "Palantir"]
    y-axis "EV/收入（倍）" 0 --> 60
    bar [4.0, 4.2, 5.3, 6.2, 50.7]
```

*图 34.8 — 市场给予本体与智能体厂商的倍数，是记录系统厂商的 8–13 倍。老牌厂商的倍数区间从 2026 年 10 月的 4.4–9.8 倍压缩到 4.0–6.2 倍，主要原因是 ServiceNow 估值下调。资料来源：`data/public_comps.csv`。*

引人注目的是相对规模。四家记录系统厂商的合计市值约为 $530B，对应约 $117B 的收入（混合过去 12 个月与指引口径；Salesforce 按业绩发布前的股价计）。仅 Palantir 一家的价值就达 $443B，对应约 $8.5B 的 2026 年指引收入。[^comps-pltr] 按我们的算术，投资者对 Palantir 的估值约为这四家合计的六分之五，而其收入仅约为它们的 7%。10 月时这一比例约为三分之二：老牌厂商市值缩水，而 Palantir 守住了自己的市值。看多者将此视为价值正向语义与智能体层转移的证据，并认为老牌厂商构建数据云是理性的回应。看空者则认为这是 Palantir 特有的溢价（96% 的增长、约 85% 的 GAAP 毛利率、政府需求），老牌厂商无法靠品牌重塑来获得。

没有任何厂商按 GAAP 报告纯粹的数据云收入。Salesforce 新的"Data 360, Platform & Other"收入线（Q3 FY2027 为 $3.70B）是 GAAP 口径，但它把 Data 360 与 Informatica、MuleSoft 和 Tableau 混在一起。其最后一次披露的 Data 360 和 Agentforce ARR 数字（Q2 FY2027 分别为 $2.4B 和 >$1.5B）是公司披露的指标，有其自身的、最近被扩大的定义，而且 Data 360 包含 $1.1B 收购而来的 Informatica Cloud ARR。Salesforce 在 Q3 未更新这些数字。[^crm-q2fy27][^crm-q3fy27] ServiceNow 报告的是 AI 年度合同价值（ACV）目标而非收入：2026 年为 $1.7B，较年初的 $1B 上调（公司披露）。Workday 引用的是季度新增 AI ACV（Q3 FY2027 约 $150M，公司披露）。[^now-q3][^wday-q3]

<a id="customers-and-go-to-market"></a>
## 客户与市场进入

市场进入（GTM）的优势在于存量客户群。每一个 Salesforce、SAP 和 ServiceNow 客户都已有合同、管理员团队和系统集成商。数据云作为 CRM、ERP 或 ITSM 续约的附加项来销售，通常捆绑 credits。这比销售一个新的数据平台成本更低，而且触达的是业务线买家（客服负责人、CFO、CHRO），而不是首席数据官。

弱点恰好是其镜像。首席数据官花了十年时间整合到 Snowflake 或 Databricks 上，抗拒为每个应用再引入一个数据平台。因此厂商把零拷贝当作一种安抚来销售：保留你的湖仓，让应用的数据云与之联邦。SAP 的做法走得最远，直接在 BDC 内销售 Databricks。Accenture 和 Deloitte 等系统集成商为双方都设有业务团队，这让它们在决定企业的智能体落在何处时成为造王者。

<a id="ma-and-investments"></a>
## 并购与投资

| 日期 | 收购方 | 标的 | 价值 | 动机 | 结果 |
|---|---|---|---|---|---|
| 2016-07 | Workday | Platfora | 未披露 | 基于人力资源和财务数据的分析 | 成为 Prism Analytics[^ma-csv] |
| 2018-03 | Salesforce | MuleSoft | $6.5B（已披露） | API 主导的集成 | Integration Cloud；为 Data 360 供数[^ma-csv] |
| 2018-07 | Salesforce | Datorama | 约 $800M（媒体报道） | 营销数据集成 | Marketing Cloud Intelligence[^ma-csv] |
| 2019-06 | Salesforce | Tableau | $15.7B（已披露，全股票） | BI 与分析 | 基于 Data 360 的 Tableau Next[^ma-csv][^tableau-next] |
| 2024-09 | Salesforce | Own Company | $1.9B（已披露，现金） | SaaS 备份、恢复、归档 | Salesforce Backup 产品[^ma-csv] |
| 2025-03 | ServiceNow | Moveworks | $2.85B（已披露） | 智能体与企业搜索入口 | 2025-12-15 完成[^moveworks] |
| 2025-05 | ServiceNow | data.world | 未披露 | 知识图谱目录 | 2025 年 7 月完成（具体日期未披露）[^dataworld][^now-dw-close] |
| 2025-05 | Salesforce | Informatica | 约 $8B（已披露，每股 $25） | 数据目录、MDM、数据质量、集成 | 2025-11-18 完成[^infa] |
| 2025-08 | Workday | Paradox | $1.0B 现金（据 SEC 文件，媒体报道） | 对话式招聘智能体 | 2025-10-01 完成[^wday-paradox] |
| 2025-09 | Workday | Sana | 约 $1.1B（签约时公司披露） | AI 搜索、智能体与学习 | 2025-11-04 完成[^wday-sana] |
| 2026-02 | ServiceNow | Pyramid Analytics | 未披露 | 基于 Workflow Data Fabric 的 AI 分析与数据准备 | 2026-03-10 完成[^now-dw-close] |
| 2026-03 | SAP | Reltio | 总对价 €1,076M（约 $1.27B，估算）（已披露） | 面向 SAP 与非 SAP 数据的云端主数据管理 | 2026-05-07 完成；SAP Reltio 在 BDC 中 GA[^sap-hy][^sap-teched] |
| 2026-05 | SAP | Dremio | 现金约 €0.5B（约 $0.59B，估算）（已披露） | Iceberg 湖仓引擎与数据目录 | 2026-07-06 完成；并入 BDC[^dremio][^sap-hy] |
| 2026-05 | SAP | Prior Labs | 现金约 €0.4B（约 $0.47B，估算）（已披露） | 用于基于业务数据进行预测的表格基础模型 | 2026-07-16 完成[^sap-hy] |

*图 34.9 — 交易表。自 2018 年以来，Salesforce 在数据层资产上花费超过 $32B（我们对已披露价值的加总：MuleSoft、Tableau、Own、Informatica，外加媒体报道的 Datorama）。SAP 在 2026 年为三项数据与 AI 资产花费约 €2.0B，Workday 在 2025 年为两家智能体公司花费约 $2.1B（我们对已披露或媒体报道金额的加总）。[^ma-csv][^sap-hy][^wday-paradox][^wday-sana]*

规律很清楚。Salesforce 通过收购进入了从集成到 BI 再到数据目录和 MDM 的每一层。其整合记录好坏参半：Tableau 保住了品牌，却失去了市场势头，而 MuleSoft 成为了 Data 360 的连接组织。ServiceNow 收购的是较小的部件，并倚重其单一平台的工程文化。SAP 更偏好合作（Databricks、BigQuery，以及自 2025 年 11 月起的 Snowflake），但在 2026 年收购了三项自己能够掌控的资产：用于主数据的 Reltio、作为开放 Iceberg 引擎的 Dremio，以及提供表格预测模型的 Prior Labs。这是在 Joule 之下构建语义与数据质量层，而不是押注某一个数据平台。这些厂商的风险投资部门也在对冲：Salesforce Ventures 投资了 Snowflake、Databricks 和 Supabase，ServiceNow 和 Workday 则投资了 Sigma Computing。[^funding]

<a id="competitive-position"></a>
## 竞争地位

| 维度 | 应用软件巨头（Salesforce、SAP、ServiceNow、Workday） | Databricks / Snowflake | 超大规模云厂商（Microsoft、Google、AWS） | Palantir |
|---|---|---|---|---|
| 掌握写入路径 | 是，原生掌握 | 否；通过 API 和反向 ETL | Microsoft 是（Dynamics）；其他否 | 通过架在他人系统之上的本体动作 |
| 业务语义 | 深厚，但按应用各自孤立 | 通用；语义视图和指标视图 | Fabric IQ、Looker（通用） | 由客户构建的本体 |
| 跨系统广度 | 在自有应用之外较弱；正在通过收购补足（Informatica、Dremio） | 强；中立枢纽 | 在自有云内强 | 强；以集成为主的部署 |
| 数据规模与成本 | 一般；常常向外联邦 | 规模化下性价比最佳 | 掌握基础设施利润 | 中等 |
| 智能体分发 | 嵌入日常工作流 | 开发者与分析师工具 | Office 和 Teams 中的 Copilot | 高管与运营用户 |
| 基础设施 | 超大规模云厂商，加上在自有或托管数据中心内自行运营的设备 | 超大规模云厂商 | 自有 | 任何云、本地部署、涉密环境 |

*图 34.10 — 竞争矩阵（作者根据公开定位做出的判断）。每个阵营都掌握着其他阵营所缺的一项资产。应用软件巨头掌握写入路径，数据平台掌握规模与中立性，超大规模云厂商掌握基础设施，Palantir 则掌握跨系统的本体。*

```mermaid
quadrantChart
    title "回写控制力与跨系统数据广度（作者判断）"
    x-axis "数据广度窄" --> "数据广度宽"
    y-axis "只读洞察" --> "原生回写"
    quadrant-1 "智能体控制点"
    quadrant-2 "孤立的记录系统"
    quadrant-3 "单点工具"
    quadrant-4 "中立数据枢纽"
    Salesforce: [0.55, 0.82]
    SAP: [0.50, 0.88]
    ServiceNow: [0.45, 0.78]
    Workday: [0.30, 0.75]
    Palantir: [0.78, 0.66]
    Microsoft: [0.72, 0.62]
    Databricks: [0.88, 0.30]
    Snowflake: [0.85, 0.25]
```

*图 34.11 — 定位（作者判断，非实测数据）。应用软件厂商正通过收购广度向右移动；数据平台正通过操作型数据库和智能体 API 向上移动。Palantir 已经接近目标角落。*

<a id="why-its-winning--bull-case"></a>
## 制胜原因 / 看多逻辑

1. **回写是持久的护城河。** 修改订单或薪酬记录的智能体必须遵守存在于应用中的审批、审计轨迹和监管要求。这些逻辑很难复制到数据仓库里。
2. **分发渠道早已付费。** 嵌入在数百万用户每天打开的界面中的智能体，比一个新平台更快获得采用。
3. **收购填补了空白。** Informatica 为 Salesforce 带来跨系统的 MDM；Reltio 和 Dremio 为 SAP 带来主数据和开放的 Iceberg 引擎；data.world 和 Pyramid 为 ServiceNow 带来数据目录和分析层。每一笔都化解了"你只看得到自己的数据"这一异议。
4. **零拷贝削弱了转换的理由。** 客户不必在湖仓与应用的数据云之间二选一，这降低了销售阻力。
5. **定价可以扩张。** 如果智能体计量以更高的总额取代席位，就像算例中那样，那么即使员工人数下降，每位客户带来的收入也会上升。

<a id="risks--bear-case-and-open-questions"></a>
## 风险 / 看空逻辑与待解问题

1. **中立枢纽可能胜出。** 大多数企业拥有数十个应用。一个需要从所有应用获取数据的智能体，可能会落在中立平台上，而不是某一家应用软件厂商内部。
2. **席位流失可能快于智能体收入增长。** 发布不到一年，Salesforce 就以每次动作 $0.10 的价格提供原本每次对话 $2 的工作。如果 AI 削减席位的速度快于智能体用量的增长，收入就会萎缩。
3. **大型交易的整合风险，以及经过美化的指标。** Informatica 是 Salesforce 自 Tableau 以来最大的一笔数据类交易。Tableau 交易后的表现以及市值的下跌，削弱了市场的信心。Data 360 标题级的增长（+>200%）主要来自收购：$2.4B 中约 $1.1B 是 Informatica Cloud ARR，而且 Agentforce ARR 在 Q2 FY2027 被重新定义。随后在 Q3，Salesforce 停止报告这一 ARR 数字。新的分部把 Data 360 与三项收购来的业务捆绑在一起，仅 Informatica 一项就在本季度贡献了 $470M 收入。投资者仍然看不到同口径的数据云内生增长。[^comps-crm][^crm-q2fy27][^crm-q3fy27]
4. **按用量模式的利润率。** 运行在超大规模云厂商之上的数据云要把基础设施成本计入销货成本（COGS），这会稀释毛利率，就像无服务器（serverless）业务对 Databricks 的影响一样（[第 25 章](ch25-databricks.md)）。
5. **待解问题。** 当 Informatica 跨过 2025-11-18 完成日的周年（自 Q4 FY2027 起，即 2026 年 11 月至 2027 年 1 月）后，数据云的内生增长是多少？Salesforce 会恢复披露 ARR 吗？有多少 SAP 客户会购买由 SAP 托管的"SAP Snowflake"版本，而不是连接自己已有的 Snowflake 账户？一旦 BDC 本身原生支持 Iceberg（计划 2027 年第一季度），SAP 会如何处置 Dremio 的开源引擎及其合作伙伴渠道，包括存储合作伙伴？Workday 与 Databricks 的连接何时结束测试版，数据共享会保持双向吗？ServiceNow 的估值下调会否迫使它进行一笔更大的数据或 AI 收购？

<a id="relevance-to-everpure"></a>
## 与 Everpure 的相关性

> **存储桥接。** 应用软件厂商的数据云是运行在超大规模云厂商对象存储之上的多租户 SaaS 服务。存储决策归厂商而非客户所有。因此，只有在数据离开 SaaS 边界的地方才会出现存储层面的影响力：对外共享的 Iceberg/Delta 表、备份、主权或本地部署，以及为 AI 管道准备的本地副本。对象存储和数据保护的细节请参见姊妹篇 *Everpure Tech Atlas*。

SAP 的 BDC 运行在公有云上：AWS、Azure 和 Google Cloud。其他厂商则是混合模式。Workday 的应用托管在 AWS、Google Cloud 以及主机托管（co-location）数据中心。Salesforce 通过 Hyperforce 使用云厂商，同时在第三方设施中运行自行设计和运营的基础设施。ServiceNow 目前仍主要依靠自有设备在托管数据中心为客户服务，但预计会更多地依赖公有云。[^app-infra] Everpure 这类基础设施的机会由此而来：SAP 的主权云、ServiceNow 的自有数据中心设备和客户自托管选项、Palantir 的本地部署和涉密部署，以及 Oracle 的 Cloud@Customer 和专属区域。

其中以 SAP 的主权云最为明确。它有三种形式：部署在选定的超大规模云厂商上、部署在 SAP 自有数据中心网络中的 SAP Cloud Infrastructure 上，以及 **On-Site**，即由 SAP 在客户拥有或选定的数据中心内运营基础设施。在德国，SAP 称面向公共部门的能力"即将"在 Delos Cloud 上提供。数据产品仍在追赶。2025 年 9 月，SAP 计划于 2026 年在澳大利亚推出 BDC 的主权云能力，但我们未找到上线公告（核查于 2026-12-30）。在 2026 年 10 月的 TechEd 上，SAP 计划于 2026 年第四季度在英国、澳大利亚和加拿大把 Datasphere、AI Core 和 Joule 加入其基于 AWS 的主权云。[^sap-sov]

2026 年底的两个数据点让图景更加清晰。

- **应用软件厂商数据云所使用的数据，大部分并未被复制进去。** 在 Q3 FY2027 Data 360 摄取的 177 万亿条记录中，有 146 万亿条通过 Zero Copy 接入（公司披露）。数据留在 Snowflake、Databricks 或 BigQuery 中，通常位于超大规模云厂商的对象存储上。因此存储决策取决于湖仓，而不是 Salesforce。对存储厂商而言，这意味着施加影响的途径更多在于与湖仓的合作（[第 25 章](ch25-databricks.md)、[第 26 章](ch26-snowflake.md)），而不是 SaaS 厂商本身。[^crm-q3fy27]
- **SAP 的 BDC 正在转向开放格式。** SAP 拥有 Dremio 的联邦查询引擎，并计划在 2027 年第一季度提供原生 Iceberg 支持和基于 Polaris 的目录。原则上，任何 Iceberg 引擎都可以读取开放表，无论其位于何处，包括客户管理的 S3 兼容存储。SAP 尚未公开说明 BDC 数据产品能否驻留在客户管理的存储上，因此这正是需要提出的问题。[^sap-teched]

**基于公开信息，战略团队可能评估的选项：**

| 选项 | 含义 | 为何可能重要 | 注意事项 |
|---|---|---|---|
| 在 SAP 旗下深化与 Dremio 的关系 | 在 Dremio 并入 BDC 的过程中，保持 FlashBlade 加 Dremio 混合 Iceberg 设计的时效性（SAP 支付了约 €0.5B 现金；BDC 计划于 2027 年第一季度原生支持 Iceberg，并配有基于 Polaris 的目录） | 希望把 SAP 数据产品与本地数据放在一起的 SAP 客户可获得一种受支持的模式[^briefing-a][^sap-teched] | SAP 可能把 Dremio 引向云端的 BDC，并收窄第三方渠道；SAP 预计 Dremio 和 Prior Labs 会稀释利润，这可能限制其对非核心合作伙伴的投入 |
| 瞄准主权部署 | 定位为 SAP、Palantir 和 Oracle 主权部署的基础设施 | 主权规则有利于本地的、由客户控制的存储 | 由服务商主导的采购；周期长 |
| 在本地承接对外共享的表 | 成为零拷贝连接所读取的 Iceberg/Delta 表的 S3 兼容存放地 | 与 Databricks OpenSharing 的打法相呼应（Everpure 是首发合作伙伴）[^dbx-storage] | 应用软件厂商目前的零拷贝合作伙伴是云平台，而非存储厂商 |
| 发现并分类源自 SaaS 的副本 | 将 Data Intelligence（1touch）的连接器扩展到 Salesforce、SAP 和 Workday 数据的副本，并通过其 MCP 接口（2026 年 10 月）把标签开放给厂商的智能体 | 副本随着反向 ETL 和联邦查询而扩散；数据分类是治理缺口；Salesforce 已通过 MCP 服务器开放 Data 360，因此 MCP 是一个共享接口[^briefing-a][^sf-df26] | Informatica（Salesforce）、Reltio（SAP）和 data.world（ServiceNow）如今销售功能重叠的数据目录与 MDM 能力 |
| SaaS 数据韧性 | 就存放在 SaaS 厂商之外的 SaaS 数据备份开展合作 | Salesforce 收购 Own 显示了 SaaS 数据保护的价值[^ma-csv] | Salesforce 如今在 Salesforce 备份领域直接参与竞争 |

*图 34.12 — 选项（仅基于公开信息）。主要威胁是间接的：如果智能体及其数据都存在于 SaaS 云内部，落在客户自有基础设施上的企业数据就会减少。*

关于存储厂商沿技术栈向上移动，请参见[第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)；关于智能体为何提升了回写的价值，请参见[第 22 章](../03-ai-data-stack/ch22-agents-and-data.md)。

<a id="conversation-playbook"></a>
## 对话手册

**向厂商产品负责人提出的问题**

1. "当 Agentforce 或 Joule 智能体需要存放在 Databricks 中的数据时，它是原地查询、缓存还是复制？这部分计算由谁付费？" *好的回答：*就联邦查询与缓存给出精确的回答，并说明延迟和计费方式。
2. "智能体动作中有多大比例是回写到记录系统，而不是回答问题？" *好的回答：*一个实测的比例，并解释审批和审计如何适用。
3. "客户在续约时如何把席位许可换成智能体用量？" *好的回答：*真实的合同机制（credit 池、转换比率），而不是一句口号。

**向工程师和合作伙伴提出的问题**

1. "零拷贝是通过开放协议（Iceberg REST、Delta Sharing、OpenSharing）还是通过专有连接器开放的？" *好的回答：*协议名称，以及元数据以哪一方为准。
2. "BDC 数据产品物理上存放在哪里？能否驻留在客户管理的对象存储上？" *好的回答：*清楚说明由哪些超大规模云厂商区域托管，以及是否有主权或本地部署选项。
3. "数据目录如何协调应用语义与湖仓自身的语义层？" *好的回答：*具名的机制（OSI、指标视图、本体映射），以及对语义漂移的坦诚看法。

**好的回答听起来是什么样的。** 它们会区分读与写，说出"零拷贝"背后的协议，并正确标注指标（公司披露的 ARR 与 GAAP 收入）。

**不要这样说**

- "零拷贝意味着没有数据移动。" *查询仍会让数据跨越网络移动，缓存中也保存着副本。*
- "Salesforce 的 Data Cloud 收入是 $900M。" *$900M 是 FY2025 的"Data Cloud and AI" ARR。公司最后一次披露的数字是 Data 360 ARR $2.4B（Q2 FY2027），其中包含 $1.1B 的 Informatica；Salesforce 在 Q3 未更新该数字，且两者都不是 GAAP 收入。*
- "SAP 选择了 Databricks 而不是 Snowflake。" *SAP 嵌入了 Databricks，并加入了 BigQuery（2025 年 10 月）和 Snowflake（2025 年 11 月）；它与这三家都有合作，还把 AWS 和 Microsoft 列为 BDC Connect 合作伙伴，并且拥有 Dremio。*
- "SAP 收购 Dremio 的价格从未披露。" *SAP 的 2026 年半年报显示现金对价约为 €0.5B，约为 Dremio 2022 年私募估值的 30%。*
- "ServiceNow 对 data.world 的收购仍未完成。" *该交易已于 2025 年 7 月完成；此后 ServiceNow 又收购了 Pyramid Analytics（2026 年 3 月完成）。*
- "Palantir 是一家数据库公司。" *它销售的是架在其他系统数据之上的本体和应用。*
- "应用软件厂商将取代湖仓。" *它们与湖仓联邦；争夺的焦点是智能体在哪里运行。*

<a id="key-terms"></a>
## 关键术语

- [记录系统（System of record）](../glossary.md#system-of-record) — 其数据是某项业务事实权威版本的应用。
- [智能系统（System of intelligence）](../glossary.md#system-of-intelligence) — 跨系统整合数据、让分析和智能体能够决策并采取行动的那一层。
- [回写（Write-back）](../glossary.md#write-back) — 智能体或工具在遵守业务规则的前提下修改源应用中的数据。
- [零拷贝数据共享（Zero-copy data sharing）](../glossary.md#zero-copy-data-sharing) — 授予另一平台原地查询数据的权限，而无需批量复制。
- [Data Cloud](../glossary.md#data-cloud) — Salesforce 支撑 Agentforce 的客户数据与湖仓层，于 2025 年 10 月的 Dreamforce 上更名为 Data 360。
- [Agentforce](../glossary.md#agentforce) — Salesforce 的 AI 智能体平台，按对话或按动作计费。
- [Business Data Cloud](../glossary.md#business-data-cloud) — SAP 的数据服务，把应用数据打包为语义化的数据产品，并嵌入 Databricks。
- [Workflow Data Fabric](../glossary.md#workflow-data-fabric) — ServiceNow 的数据层，结合了 RaptorDB、零拷贝连接器和一个数据目录。
- [本体（Ontology）](../glossary.md#ontology) — Palantir 映射到源数据之上的业务对象、关系和动作模型。
- [主数据管理（Master data management）](../glossary.md#master-data-management) — 跨系统为客户、产品等实体维护一条权威记录。
- [语义层（Semantic layer）](../glossary.md#semantic-layer) — 供 BI 工具和智能体使用的、关于指标和实体的共享业务定义。
- [反向 ETL（Reverse ETL）](../glossary.md#reverse-etl) — 把建模后的数据仓库数据同步回操作型应用。
- [Flex Credits](../glossary.md#flex-credits) — Salesforce 用于 Agentforce 动作的消费货币。
- [按席位定价（Seat-based pricing）](../glossary.md#seat-based-pricing) — 按指名用户收费，当智能体取代用户时会让厂商暴露于风险之下。

<a id="sources"></a>
## 资料来源

[^comps-crm]: AI Data Atlas 数据集 `data/public_comps.csv`，Salesforce 行，截至 2026-12-02（按 $192.37 收盘价计市值 $158.32B、EV $192.70B，早于盘后发布的 Q3 FY2027 业绩；未来 12 个月代理值 = FY2027 指引中值 $46.33B，EV/未来 12 个月收入 4.2 倍；EV/过去 12 个月收入 4.25 倍；盘后价 $171.79，对应市值约 $141B，估算），来源 https://stockanalysis.com/stocks/crm/statistics/；此前快照截至 2026-10-30（市值 $188.61B，过去 12 个月 5.0 倍）；检索 2026-12-03。百分比变化为我们的算术推算。
[^comps-now]: AI Data Atlas 数据集 `data/public_comps.csv`，ServiceNow 行，截至 2026-12-02（市值 $93.45B，EV $94.91B，过去 12 个月收入 $15.43B，6.2 倍；按拆股后股数计），来源 https://stockanalysis.com/stocks/now/statistics/；此前快照截至 2026-10-01（市值 $142.4B，9.8 倍）；检索 2026-12-03。
[^comps-sap]: AI Data Atlas 数据集 `data/public_comps.csv`，SAP 行，截至 2026-12-02（市值 $236.60B，EV $236.71B，过去 12 个月收入 $44.73B，按 stockanalysis 美元口径，5.3 倍），来源 https://stockanalysis.com/stocks/sap/statistics/；此前快照截至 2026-10-30（市值 $273.8B，按换算后的欧元过去 12 个月收入计 6.3 倍）；检索 2026-12-03。
[^comps-wday]: AI Data Atlas 数据集 `data/public_comps.csv`，Workday 行，截至 2026-12-02（市值 $41.92B，EV $42.48B；未来 12 个月代理值 $10.67B = FY2027 订阅收入指引 $9.958B 加上由 8 月总收入指引推算的约 $0.71B 服务收入，估算；4.0 倍），来源 https://stockanalysis.com/stocks/wday/statistics/；此前快照截至 2026-10-16（市值 $45.99B，4.4 倍）；检索 2026-12-03。
[^comps-pltr]: AI Data Atlas 数据集 `data/public_comps.csv`，Palantir 行，截至 2026-12-02（市值 $442.96B，EV $432.63B；未来 12 个月代理值 = FY2026 指引中值 $8.532B，50.7 倍；按 $7.29B 计 EV/过去 12 个月收入 59.4 倍；过去 12 个月 GAAP 毛利率 84.7%），来源 https://stockanalysis.com/stocks/pltr/statistics/；此前快照截至 2026-10-30（市值 $442.43B，过去 12 个月 70.3 倍）；检索 2026-12-03。
[^comps-orcl]: AI Data Atlas 数据集 `data/public_comps.csv`，Oracle 行（Q1 FY2027 = 2026 年 6–8 月；OCI 收入 +121%），来源 https://stockanalysis.com/stocks/orcl/market-cap/ 和 https://storagenewsletter.com/2026/09/23/oracle-fiscal-1q27-financial-results，截至 2026-10-23；检索 2026-11-01。
[^ma-csv]: AI Data Atlas 数据集 `data/ma_deals.csv`，包括 Workday–Platfora（Workday blog，2016-07-21）、Salesforce–MuleSoft（Salesforce 新闻稿，2018-03-20）、Salesforce–Datorama（Calcalist，2018-07-16）、Salesforce–Tableau（Cooley，2019-06-10）、Salesforce–Own（2024-09-05；训练知识，未重新核实）、ServiceNow–Moveworks、ServiceNow–data.world 和 Salesforce–Informatica 各行；截至 2026-11-01。
[^infa]: Salesforce via Business Wire (FinancialContent), "Salesforce Completes Acquisition of Informatica," https://markets.financialcontent.com/clarkebroadcasting.mymotherlode/article/bizwire-2025-11-18-salesforce-completes-acquisition-of-informatica，发布 2025-11-18；Bloomberg Law, "Salesforce Reaches an $8 Billion Deal to Buy Informatica," https://news.bloomberglaw.com/tech-and-telecom-law/salesforce-agrees-to-buy-informatica-in-deal-worth-8-billion，发布 2025-05；检索 2026-11-01。
[^moveworks]: ServiceNow via Business Wire, "ServiceNow completes acquisition of Moveworks," https://www.businesswire.com/news/home/20251215128980/en/ServiceNow-completes-acquisition-of-Moveworks，发布 2025-12-15；检索 2026-11-01。
[^dataworld]: TechCrunch, "ServiceNow acquires data.world two months after acquiring Moveworks," https://techcrunch.com/2025/05/07/servicenow-acquires-data-world-two-months-after-acquiring-moveworks，发布 2025-05-07；检索 2026-11-01。条款未披露；完成情况见关于 data.world 与 Pyramid Analytics 的注释所引 ServiceNow 文件。
[^dremio]: Dremio newsroom, "SAP to Acquire Dremio to Unify SAP and Non-SAP Data to Power Agentic AI," https://www.dremio.com/newsroom/sap-to-acquire-dremio-to-unify-sap-and-non-sap-data-to-power-agentic-ai/，发布 2026-05-04；CIO.com, https://www.cio.com/article/4166881/sap-to-acquire-data-lakehouse-vendor-dremio.html，2026-05；检索 2026-11-01（经由 `meta/research-briefing.md`）。完成日期与价格：见 SAP 半年报的注释。
[^briefing-a]: AI Data Atlas, `meta/research-briefing.md`，A 节（Everpure Data Intelligence/1touch；FlashBlade–Dremio 联合解决方案，依据 https://www.dremio.com/partners/pure-storage/ 及 2024-10 的解决方案简介），编制于 2026-11-01；检索 2026-11-01。
[^zcpn]: CIO.com, "Salesforce debuts Zero Copy Partner Network to ease data integration," https://www.cio.com/article/2095136/salesforce-debuts-zero-copy-partner-network-to-ease-data-integration.html，发布 2024-04；检索 2026-11-01。发布时的合作伙伴名单（Snowflake、Databricks、BigQuery、Redshift）是 2025 年以前已确定的事实（经审阅者确认）；后续新增合作伙伴未重新核对。
[^sf-snow]: Salesforce press release, "Salesforce Unveils Zero Copy Partner Network, an Ecosystem Committed to Secure, Bidirectional Zero Copy Integration with Salesforce Data Cloud," https://www.salesforce.com/news/press-releases/2024/04/25/zero-copy-partner-network/，发布 2024-04-25；检索 2026-12-30。
[^sf-dc-hist]: Salesforce press release, "Salesforce Announces Genie – a New Data Platform Powering the World's First Real-Time CRM," https://www.salesforce.com/news/press-releases/2022/09/20/genie-news/，发布 2022-09-20；检索 2026-12-30。
[^af-launch]: Salesforce 关于 Agentforce 的新闻稿：发布公告，https://www.salesforce.com/news/press-releases/2024/09/12/agentforce-announcement/，发布 2024-09-12；全面可用公告，https://www.salesforce.com/news/press-releases/2024/10/29/agentforce-general-availability-announcement/，发布 2024-10-29；检索 2026-12-30。
[^af-price]: Salesforce, Agentforce 发布公告（每次对话 $2），https://www.salesforce.com/news/press-releases/2024/09/12/agentforce-announcement/，发布 2024-09-12；Salesforce, Flex Credits 公告（每次动作 $0.10；每 100,000 credits $500），https://www.salesforce.com/news/press-releases/2025/05/15/agentforce-flexible-pricing-news/，发布 2025-05-15；Salesforce, "Agentforce Pricing"（两种模式仍在列；同一 org 不能同时使用两者），https://www.salesforce.com/agentforce/pricing/，无日期；检索 2026-12-30。公司目录价。
[^sf-q4fy25]: Salesforce, "Salesforce Announces Fourth Quarter and Fiscal 2025 Results," https://www.salesforce.com/news/press-releases/2025/02/26/fy25-q4-earnings/，发布 2025-02-26；检索 2026-12-30。Data Cloud and AI ARR $900M，同比增长 120%，公司披露；FY2025 = 2024 年 2 月至 2025 年 1 月。
[^sf-d360]: Salesforce 产品页面及 Dreamforce 2025 报道（salesforceben.com；Tableau help）中关于 Data Cloud → Data 360 在 Agentforce 360 品牌下更名的内容，约 2025-10-14；检索 2026-11-01，经由 `meta/verified-facts.md` #11 和 `meta/research-briefing.md` 整合者备注。
[^crm-q2fy27]: Salesforce, Q2 FY2027 业绩新闻稿（investor.salesforce.com）及投资者演示材料, https://s205.q4cdn.com/626266368/files/doc_financials/2027/q2/，发布 2026-08-26；检索 2026-11-01，经由 `meta/verified-facts.md` #19。收入为 GAAP；ARR、Agentic Work Units 和指引为公司披露；FY2027 = 2026 年 2 月至 2027 年 1 月。
[^osi]: Snowflake press release, "Snowflake, Salesforce, dbt Labs, and More, Revolutionize Data Readiness for AI with Open Semantic Interchange Initiative," https://snowflake.com/en/news/press-releases/snowflake-salesforce-dbt-labs-and-more-revolutionize-data-readiness-for-ai-with-open-semantic-interchange-initiative，发布 2025-09-23；检索 2026-11-01。
[^tableau-next]: IT Brief UK, "Salesforce launches Tableau Next to automate data analysis," https://itbrief.co.uk/story/salesforce-launches-tableau-next-to-automate-data-analysis，发布 2025-04；检索 2026-11-01。
[^now-wdf]: ServiceNow, "ServiceNow introduces Workflow Data Fabric, forging a new generation of AI-fueled productivity for the enterprise," https://s205.q4cdn.com/537566246/files/doc_news/ServiceNow-introduces-Workflow-Data-Fabric-forging-a-new-generation-of-AI-fueled-productivity-for-the-enterprise-10-23-2024-traffic-2024.pdf，发布 2024-10-23（RaptorDB Pro；与 Databricks 和 Snowflake 的零拷贝合作）；ServiceNow via Business Wire, "ServiceNow Enhances Its Workflow Data Fabric With New Ecosystem to Power AI agents and Workflows With Real-Time Intelligence," https://www.nasdaq.com/press-release/servicenow-enhances-its-workflow-data-fabric-new-ecosystem-power-ai-agents-and，发布 2025-05-07（连接器列表）；检索 2026-12-30。公司披露。
[^now-ir]: ServiceNow 投资者关系发布的有关 Workflow Data Fabric（2024-10-23）、RaptorDB Pro 和 Knowledge 2025（Workflow Data Network；data.world 协议，条款未披露）的新闻稿，ServiceNow IR PDF 位于 s205.q4cdn.com/537566246/；Constellation Research, constellationr.com；Computer Weekly（"recent acquisition"）；检索 2026-11-01，经由 `meta/verified-facts.md` #18。公司披露。
[^now-act]: ServiceNow，Knowledge 2025 关于 AI Control Tower 的发布公告（2025 年 5 月），ServiceNow newsroom https://www.servicenow.com/company/media/press-room.html（未记录具体 URL）；当前名称与状态依据 Q3 2026 新闻稿及 Constellation Research, "ServiceNow Q3 mixed, but strong Control Tower demand," https://www.constellationr.com/insights/news/servicenow-q3-mixed-strong-control-tower-demand，2026-10；检索 2026-12-03。
[^now-proplus]: ServiceNow, "ServiceNow moves beyond the sidecar AI era, giving customers a complete AI-native experience across all products and packages," https://s205.q4cdn.com/537566246/files/doc_news/ServiceNow-moves-beyond-the-sidecar-AI-era-giving-customers-a-complete-AI-native-experience-across-all-products-and-packages-2026.pdf，发布 2026-04-09；TechTarget, "ServiceNow AI pricing change takes on enterprise ROI struggles," https://www.techtarget.com/it-infrastructure/news/366641692/ServiceNow-AI-pricing-change-takes-on-enterprise-ROI-struggles，发布 2026-04-10（档位名称、用量池和未披露的价格，媒体报道）；ServiceNow, Form 8-K Ex. 99.1（Q4 2024 业绩），https://www.sec.gov/Archives/edgar/data/1373715/000137371525000007/erq4fy24.htm，发布 2025-01-29（AI 智能体纳入 Pro Plus 和 Enterprise Plus，转向按用量变现）；检索 2026-12-30。
[^app-infra]: Workday, Form 10-Q（Q3 FY2027），https://www.sec.gov/Archives/edgar/data/1327811/000132781126000058/wday-20261031.htm，发布 2026-11-24；Salesforce, FY2026 年度报告（Form 10-K），https://s205.q4cdn.com/626266368/files/doc_financials/2026/ar/Salesforce-FY26-Annual-Report_Bookmarked.pdf，2026-03；ServiceNow, Form 10-K（FY2025），https://www.sec.gov/Archives/edgar/data/1373715/000137371526000007/now-20251231.htm，发布 2026-01-29；SAP, "Open data ecosystem"（BDC 运行于 AWS、Azure 和 Google Cloud），https://www.sap.com/products/data-cloud/open-data-ecosystem.html，无日期；检索 2026-12-30。
[^now-fin]: AI Data Atlas 数据集 `data/company_financials.csv`，ServiceNow Q2 2026 各行（总收入 $3.99B，+24.0%，GAAP，经由 stockanalysis），来源 https://stockanalysis.com/stocks/now/revenue/，截至 2026-10-01；检索 2026-11-01。
[^sap-bdc]: SAP News Center, "SAP Debuts Business Data Cloud with Databricks to Turbocharge Business AI," https://news.sap.com/2025/02/sap-business-data-cloud-databricks-turbocharge-business-ai/，发布 2025-02-13；检索 2026-12-30。
[^sap-price]: SAP, "SAP AI plans and pricing," https://www.sap.com/canada/products/artificial-intelligence/pricing.html（每次智能体动作的费率）和 https://www.sap.com/products/artificial-intelligence/pricing.html（基础 AI 已包含，高级 AI 按 AI 单位计费），无日期；SAP, "Breaking down the SAP BDC pricing model"（SAP 用户组），https://assets.dm.ux.sap.com/sap-user-groups/pdfs/260416_breaking_down_the_sap_bdc_pricing_model.pdf，2026-04-16（BDC 核心容量按容量单位计费）；检索 2026-12-30。公司披露；上述页面未公布每单位的货币价格。
[^sap-snow]: SAP News, "SAP and Snowflake…"（SAP Snowflake；SAP BDC Connect for Snowflake；继 SAP Databricks 和 Google BigQuery 之后的第三家合作伙伴），https://news.sap.com/2025/11/sap-snowflake-data-enterprise-ai-business-data-fabric/，发布 2025-11-04；Business Wire，2025-11-04；检索 2026-11-01，经由 `meta/verified-facts.md` #12。计划 GA 日期为公司披露。
[^sap-sov]: SAP, "SAP Sovereign Cloud," https://www.sap.com/products/security-and-sovereignty/sovereign-cloud.html，无日期；SAP News Australia, "SAP expands Australian Sovereign Cloud capabilities as part of ongoing public sector investment," https://news.sap.com/australia/2025/09/03/sap-expands-australian-sovereign-cloud-capabilities-as-part-of-ongoing-public-sector-investment/，发布 2025-09-03；SAP, "SAP TechEd Innovation News Guide 2026," https://www.sap.com/topics/events/teched/innovation-news-guide-2026，2026-10；检索 2026-12-30。公司披露的计划。
[^sap-q3]: SAP SE, Form 6-K Ex. 99.1，Q3 2026 季度报告, https://www.sec.gov/Archives/edgar/data/0001000184/000110465926118617/tm2628113d1_ex99-1.htm，发布 2026-10-21；经由 `data/public_comps.csv`；检索 2026-11-01。IFRS；财年 = 日历年。
[^wday-agents]: Workday, "The Next Generation of Workforce Management is Here–Workday Unveils New Agent System of Record," https://investor.workday.com/files/doc_news/The-Next-Generation-of-Workforce-Management-is-HereWorkday-Unveils-New-Agent-System-of-Record-02-11-2025-2025.pdf，发布 2025-02-11；检索 2026-12-30。Paradox 与 Sana 的出处见后两条注释。
[^wday-flex]: Workday, Form 10-K（FY2026），https://www.sec.gov/Archives/edgar/data/1327811/000132781126000014/wday-20260131.htm，发布 2026-03-06；Workday, "Flex Credits," https://www.workday.com/en-us/ai-agents/ai-flex-credits.html，无日期；检索 2026-12-30。公司披露；页面未给出每个 credit 的价格。
[^wday-dc]: Workday newsroom, "Workday Introduces Workday Data Cloud…," https://newsroom.workday.com/，发布 2025-09-16，以及 BigQuery 加入的公告，Workday newsroom，发布 2025-11-19；Snowflake 关于基于 Workday Data Cloud 的外部托管 Iceberg 表的博客，发布 2025-10-28；检索 2026-11-01，经由 `meta/verified-facts.md` #17。公司披露。
[^wday-q2]: Workday, "Workday Announces Fiscal 2027 Second Quarter Financial Results," https://investor.workday.com/news-and-events/press-releases/news-details/2026/Workday-Announces-Fiscal-2027-Second-Quarter-Financial-Results/default.aspx，发布 2026-08-27；检索 2026-11-01。GAAP；FY2027 = 2026 年 2 月至 2027 年 1 月。
[^pltr-aip]: Palantir 文档, "AI Platform (AIP): Overview," https://www.palantir.com/docs/foundry/aip/overview/，无日期；Palantir, Form 10-K（FY2023，AIP 于 2023 年首次部署），https://www.sec.gov/Archives/edgar/data/1321655/000132165524000022/pltr-20231231.htm，发布 2024-02-20；Palantir, Form 10-K（FY2025，主要办公地为 Florida 州 Aventura，原为 Denver），https://www.sec.gov/Archives/edgar/data/1321655/000132165526000011/pltr-20251231.htm，发布 2026-02-17；检索 2026-12-30。
[^pltr-fin]: AI Data Atlas 数据集 `data/company_financials.csv`，Palantir FY2025 总收入 $4.48B 及过去 12 个月 $6.16B（GAAP，经由 stockanalysis），https://stockanalysis.com/stocks/pltr/revenue/，截至 2026-10-30；检索 2026-11-01。
[^ms-credits]: Microsoft Learn, "Copilot Studio licensing," https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing，以及 "Microsoft Fabric concepts and licenses," https://learn.microsoft.com/en-us/fabric/enterprise/licenses，无日期；检索 2026-12-30。
[^fabric-mirror]: Microsoft Learn, "Mirroring in Microsoft Fabric," https://learn.microsoft.com/en-us/fabric/mirroring/overview，无日期；第 9 章引用；检索 2026-11-01。
[^ignite]: Microsoft Azure blog, "Azure at Microsoft Ignite 2025: all the intelligent cloud news explained," https://azure.microsoft.com/en-us/blog/azure-at-microsoft-ignite-2025-all-the-intelligent-cloud-news-explained/，发布 2025-11；检索 2026-11-01。
[^fabric-cust]: Theobald Software, "SAP Meets Microsoft Fabric: Key Takeaways from FabCon 2025," https://theobald-software.com/en/blog/fabcon-2025，发布 2025-04；检索 2026-11-01。经由二手回顾转述的公司披露数字。
[^oracle-aiw]: Oracle press release, "Oracle Database@Google Cloud adds new Oracle AI Database services…," https://www.oracle.com/news/announcement/ai-world-oracle-database-at-google-cloud-adds-new-oracle-ai-database-services-2025-10-14/，发布 2025-10-14；检索 2026-11-01（经由 `meta/research-briefing.md`）。
[^dbx-storage]: Databricks blog, "Announcing the Databricks Storage Ecosystem: Governing the Enterprise Data Estate Wherever It Lives," https://www.databricks.com/blog/announcing-databricks-storage-ecosystem-governing-enterprise-data-estate-wherever-it-lives，发布 2026-06-10；检索 2026-11-01（第 25 章引用）。
[^funding]: AI Data Atlas 数据集 `data/private_funding.csv`（Snowflake 2020 年 G 轮、Databricks 2021 年 G 轮、Supabase 2026 年 F 轮和 Sigma Computing 2026 年 E 轮各行，列明 Salesforce Ventures、ServiceNow 和 Workday 的风险投资部门），截至 2026-11-01；检索 2026-11-01。
[^wday-paradox]: Workday, "Workday Completes Acquisition of Paradox," https://investor.workday.com/news-and-events/press-releases/news-details/2025/Workday-Completes-Acquisition-of-Paradox-10-01-2025/default.aspx，发布 2025-10-01（新闻稿未披露条款）；Staffing Industry Analysts, "Workday completes acquisition of conversational AI firm Paradox," https://www.staffingindustry.com/editorial/it-staffing-report/workday-completes-acquisition-of-conversational-ai-firm-paradox，2025-10（援引 2025 年 8 月的一份 SEC 文件：$1.0B 现金；媒体报道）；检索 2026-12-03。
[^wday-sana]: Workday, "Workday Completes Acquisition of Sana," https://investor.workday.com/news-and-events/press-releases/news-details/2025/Workday-Completes-Acquisition-of-Sana-11-04-2025/default.aspx，发布 2025-11-04；检索 2026-12-03。依据 Workday 关于签署协议的公告，收购全部流通股约 $1.1B（签约时公司披露；完成时未重述最终价格）。
[^wday-q3]: Workday, "Workday Announces Fiscal 2027 Third Quarter Financial Results," https://investor.workday.com/news-and-events/press-releases/news-details/2026/Workday-Announces-Fiscal-2027-Third-Quarter-Financial-Results/default.aspx，发布 2026-11-24；经由 `data/public_comps.csv` 和 `data/company_financials.csv`；检索 2026-12-03。收入与订阅收入为 GAAP；12 个月订阅积压订单和 AI ACV 为公司披露；指引为公司披露；FY2027 = 2026 年 2 月至 2027 年 1 月。
[^wday-snow-ga]: Snowflake release notes, "Oct 7, 2026: Zero-copy integration for Workday Data Cloud (General availability)," https://docs.snowflake.com/release-notes/2026/other/2026-10-07-workday-data-cloud-zerocopy-ga，发布 2026-10-07；Snowflake blog, "Workday Data Cloud and Snowflake zero-copy integration," https://www.snowflake.com/en/blog/workday-data-cloud-snowflake-zero-copy-integration/，2026-10；Workday 2025-09-16 的新闻稿（2026 年上半年开放早期采用者；2026 年晚些时候 GA，公司披露的计划）；检索 2026-12-03；Workday, "Workday Data Cloud," https://www.workday.com/en-us/why-workday/our-technology/data-cloud.html，无日期；Databricks blog, "Announcing Workday Data Connect federation in Unity Catalog," https://www.databricks.com/blog/announcing-workday-data-connect-federation-unity-catalog，发布 2026-10-08；Google Cloud, BigQuery 发布说明 2026-11-02 条目（Workday Data Lake 作为远程目录提供方，GA），https://docs.cloud.google.com/bigquery/docs/release-notes；检索 2026-12-30。
[^crm-q3fy27]: Salesforce, "Salesforce Delivers Record Third Quarter Fiscal 2027 Results," https://investor.salesforce.com/news/news-details/2026/Salesforce-Delivers-Record-Third-Quarter-Fiscal-2027-Results/default.aspx，发布 2026-12-02；经由 `data/company_financials.csv` 和 `meta/refresh-2026-12/r1-public-findings.md`；FourWeekMBA, https://fourweekmba.com/ai-salesforce-skips-agentforce-arr-work-units-hit-7-2b-in-q3/，约 2026-12-02（未披露 ARR 一事，媒体报道）；检索 2026-12-03。收入、分部收入、RPO/cRPO 为 GAAP；Informatica 贡献、Agentic Work Units 和摄取记录数为公司披露；指引为公司披露；剔除 Informatica 后约 9% 的增长为我们的估算；盘后股价变动来自 stockanalysis 市场数据。Q3 FY2027 = 2026 年 8–10 月。
[^sf-df26]: Salesforce news, "Salesforce Unveils AIforce," https://www.salesforce.com/news/stories/aiforce-announcement/，2026-09（Dreamforce 2026-09-15 至 17 日）；Salesforce blog, "Turning data into trusted, shared context with the Agent Context Engine," https://www.salesforce.com/blog/agent-context-engine-trusted-shared-context/，2026；Salesforce press release, "Salesforce Turns Enterprise Applications into Enterprise Capabilities," https://www.salesforce.com/ap/news/press-releases/2026/08/25/salesforce-turns-enterprise-applications-into-enterprise-capabilities/，发布 2026-08-25（Data 360 MCP Server GA，约 200 个 API，公司披露）；检索 2026-12-03，经由 `meta/refresh-2026-12/r4-product-findings.md`。
[^now-q3]: ServiceNow, "ServiceNow Reports Third Quarter 2026 Financial Results"（Business Wire via Finviz），https://finviz.com/news/410638/servicenow-reports-third-quarter-2026-financial-results，发布 2026-10-28；公司 8-K, https://www.sec.gov/Archives/edgar/data/0001373715/000137371526000092/erq3fy26.htm；TradingKey 电话会记录摘要, https://www.tradingkey.com/news/transcripts/262249602-tradingkey（Control Tower 净新增 ACV 超过 6 倍，媒体报道）；检索 2026-12-03。收入、订阅收入和 cRPO 为 GAAP；AI ACV 目标和订阅收入指引为公司披露。
[^now-dw-close]: ServiceNow, Form 10-Q（Q2 2025），https://www.sec.gov/Archives/edgar/data/1373715/000137371525000276/now-20250630.htm，发布 2025-07-24，以及 Form 10-K（FY2025），https://www.sec.gov/Archives/edgar/data/1373715/000137371526000007/now-20251231.htm，发布 2026-01-29（均称 data.world 收购已于 2025 年 7 月完成，不重大；未给出具体日期）；检索 2026-12-30；ServiceNow, "Pyramid Analytics"（2026-02-12 宣布；2026-03-10 完成；条款未披露），https://www.servicenow.com/workflow/news/pyramid-analytics-expanding-data-driven-ai.html；经由 `data/ma_deals.csv`；检索 2026-12-03。
[^sap-hy]: SAP SE, Form 6-K Ex. 99.2（Half-Year Report 2026, IFRS），https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm，发布 2026-07-23；经由 `data/ma_deals.csv`（新增和更正的行）；检索 2026-12-03。Reltio 总对价 €1,076M（已披露）；Dremio 现金约 €0.5B、Prior Labs 现金约 €0.4B（已披露，近似值；购买价格分摊尚未完成）；2026 年非 IFRS 营业利润合计稀释超过 €100M（公司指引）。按 2026-05-07 欧洲央行参考汇率 1.1770（OJ C/2026/2470, https://eur-lex.europa.eu/eli/C/2026/2470/oj/eng/pdf）换算的美元金额为估算。
[^sap-teched]: SAP News, "Advancing SAP Lakehouse and New Data Fabric Innovations in SAP Business Data Cloud," https://news.sap.com/2026/10/sap-lakehouse-new-data-fabric-innovations-sap-bdc-autonomous-enterprise/，发布 2026-10-29；检索 2026-12-30；SAP, "SAP TechEd Innovation News Guide 2026," https://www.sap.com/topics/events/teched/innovation-news-guide-2026，2026-10（湖仓功能计划 2027 年第一季度 GA；Ontology Manager 计划 2026 年 11 月进入测试版）；检索 2026-12-30。公司披露。
[^sap-fabric]: SAP News, "SAP and Microsoft… SAP Business Data Cloud Connect for Microsoft Fabric," https://news.sap.com/2025/11/sap-bdc-connect-for-microsoft-fabric-business-insights-ai-innovation/，发布 2025-11-18（当时计划 2026 年第三季度 GA）；heise online, "SAP bleibt Vertragspartner: Databricks-Funktionen wandern in Business Data Cloud," https://www.heise.de/news/SAP-bleibt-Vertragspartner-Databricks-Funktionen-wandern-in-Business-Data-Cloud-11540369.html，发布 2026-11-27（2027 年第一季度末，媒体报道）；SAP, "SAP Sapphire Innovation News Guide 2026," https://www.sap.com/topics/events/sapphire/innovation-news-guide-2026，2026-05（Amazon Athena 连接计划 2027 年上半年推出）；检索 2026-12-30。未找到这两条连接的 GA 公告（核查于 2026-12-30）。
[^snow-sapzc]: Snowflake release notes, "May 4, 2026: SAP BDC Zerocopy Connector (General availability)," https://docs.snowflake.com/en/release-notes/2026/other/2026-05-04-Snowflake-SAP-zerocopy-integration，发布 2026-05-04（同时涵盖 SAP Snowflake 与 SAP BDC Connect for Snowflake）；检索 2026-12-30。
[^pltr-q3]: Palantir, Form 8-K Ex. 99.1（Q3 2026 业绩），https://www.sec.gov/Archives/edgar/data/0001321655/000132165526000045/a2026q3ex991pressrelease.htm，发布 2026-11-02；检索 2026-12-03。GAAP 收入 $2,313.4M（+96%）；美国商业收入 $984M（+148%）；美国政府收入 $953M；FY2026 指引 $8.530–8.534B（公司指引）。
[^pltr-dbx]: Databricks press release, "Palantir and Databricks Announce Strategic Product Partnership to Deliver Secure and Efficient AI to Customers," https://www.databricks.com/company/newsroom/press-releases/palantir-and-databricks-announce-strategic-product-partnership，发布 2025-03-13（另见 PR Newswire, https://www.prnewswire.com/in/news-releases/palantir-and-databricks-announce-strategic-product-partnership-to-deliver-secure-and-efficient-ai-to-customers-302400756.html）；检索 2026-12-03。商业条款未披露。
[^pltr-snow]: TechTarget, "Snowflake, Palantir team to simplify AI, insight generation," https://www.techtarget.com/searchdatamanagement/news/366632860/Snowflake-Palantir-team-to-simplify-AI-insight-generation，发布 2025-10-16；Palantir 文档，"Snowflake" 连接器（虚拟表和 Iceberg 同步均已 GA），https://www.palantir.com/docs/foundry/available-connectors/snowflake/，无日期；检索 2026-12-30。
[^oracle-fdi]: Oracle press release, "Oracle Expands Fusion Data Intelligence with New Deep Insight Agents, Operational Analytics and AI Capabilities," https://www.oracle.com/news/announcement/ai-world-oracle-expands-fusion-data-intelligence-with-new-deep-insight-agents-operational-analytics-and-ai-capabilities-2026-10-27/，发布 2026-10-27；检索 2026-12-03。"在未来 12 个月内" GA（公司披露的计划）。
[^oracle-aas]: Oracle press releases, "Oracle Introduces AI Agent Studio," https://www.oracle.com/ca-en/news/announcement/oracle-introduces-ai-agent-studio-2025-03-20/，发布 2025-03-20；"Oracle Expands AI Agent Studio for Fusion Applications with New Marketplace, LLMs and Vast Partner Network," https://www.oracle.com/news/announcement/ai-world-oracle-expands-ai-agent-studio-for-fusion-applications-with-new-marketplace-llms-and-vast-partner-network-2025-10-15/，发布 2025-10-15；"Oracle Expands AI Agent Studio for Fusion Applications with Agentic Applications Builder," https://www.oracle.com/sg/news/announcement/oracle-expands-ai-agent-studio-for-fusion-applications-with-agentic-applications-builder-2026-03-24/，发布 2026-03-24（不额外收费，公司披露）；检索 2026-12-03。
[^oracle-lh26]: Oracle press releases, "Oracle Advances Autonomous AI Lakehouse with Business Semantic Layer and Expanded Support for Iceberg Data," https://www.oracle.com/news/announcement/ai-world-oracle-advances-autonomous-ai-lakehouse-with-business-semantic-layer-and-expanded-support-for-iceberg-data-2026-10-26/，发布 2026-10-26，以及 "Oracle Expands Native AI and Data Services on OCI with Snowflake," https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/，发布 2026-10-27；检索 2026-12-03，经由 `meta/refresh-2026-12/r4-product-findings.md`。计划中的项目，公司披露。
[^ignite26]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/，发布 2026-11-17；检索 2026-12-03，经由 `meta/refresh-2026-12/r4-product-findings.md`。Data 360–OneLake 联邦查询 GA；Data 360 指向 OneLake 的快捷方式进入预览；Fabric IQ 集成 GA；Azure HorizonDB GA（公司披露）。
