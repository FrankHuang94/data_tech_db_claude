# 45. 对一家向上层延伸的存储公司意味着什么
> **深度：** L2 · **阅读时间：** 约 15 分钟 · **最后核实：** 2026-12-03 · **前置阅读：** [第 24 章 — 数据栈与计算和存储的交汇点](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)，[第 44 章 — 未来趋势](ch44-future-trends.md)

<a id="tldr"></a>
## 要点速览（TL;DR）

- **存储如今在四个地方与数据交汇：**[湖仓一体](../glossary.md#lakehouse)（lakehouse）底座（[对象存储](../glossary.md#object-storage)（object storage）上的开放表）、被 AI 检索和推理推到闪存上的向量层和 [KV 缓存](../glossary.md#kv-cache)（KV cache）层、元数据智能（数据发现、数据分类和语义上下文），以及网络弹性。每一个都是独立的市场，买家、合作伙伴和竞争对手各不相同。
- **Everpure 已公开的举措覆盖了七层技术栈中最底下的三层，以及向量/KV 层的一部分。** 它们包括 Enterprise Data Cloud 和智能控制平面（2025–26）、1touch（$125.0M 现金，2026-05-07 完成）即如今的 **Data Intelligence**（自 2026 年 10 月起具备原生[模型上下文协议](../glossary.md#model-context-protocol)（Model Context Protocol）接口）、基于 NVIDIA 的 **Data Stream**（June 2026）、FlashBlade 上的 **PureKVA**（2026 年 10 月起提供，公司披露），以及 Databricks Storage Ecosystem 的首发合作伙伴身份（2026-06-10）。引擎、目录和智能体平台仍是合作伙伴的领地。
- **每一家存储同行都在向上延伸，路径各不相同。** VAST 自建数据库和引擎。NetApp 打造了 AI Data Engine 并收购了 DataPelago 和 PEAK:AIO。Dell 内嵌 Starburst 和 Elastic。Hammerspace 在其他厂商的存储之上销售元数据能力。Veeam 以 $1.725B 收购了 Securiti。这些路径的主要区别在于，各自愿意与 Databricks、Snowflake 和超大规模云厂商承受多大的[渠道冲突](../glossary.md#channel-conflict)（channel conflict）。
- **按层级划分的选项（仅基于公开信息）：** 在引擎层和目录层*合作*；在阵列已经能看到数据的地方（元数据、向量/KV 层）*自建或扩展*；在 Data Intelligence 周边*收购*小型能力；只在不会伤害合作伙伴的地方*竞争*。从 EMC–Greenplum（2010）到 NetApp–DataPelago（2026）的先例表明，收购整个引擎是风险最大的路径。
- **Everpure 现已为这一举措给出了自己的框架。** 在 2026 年 9 月的分析师会议上，公司提出了四个增长向量，其中之一是"现代数据软件"（Modern Data Software，包括 Data Intelligence、Data Stream、Portworx、Resilience、Cloud），表示三个新向量到 FY2030 应占收入约 20%，并给出了 FY2028 收入 $7.0–7.3B 的初步展望（公司披露，并非正式指引）。随后 Q3 FY2027 收入增长 51% 至约 $1.46B（GAAP），FY2027 指引上调至 $5.20–5.21B。[^ep-fam][^ep-q3]
- **投资者将根据软件收入占比而非口号来评判这一举措。** 截至 Q3 FY2027，订阅 ARR 为 $2.2B（+20%），但由于产品收入增长 77%，订阅服务占季度收入的比例降至约 35%（估算）。市值为 $37.19B，EV/未来 12 个月收入约 7.0x（2026-12-02）。这一倍数介于 NetApp 的约 3.5x 和 Rubrik 的约 12.1x 之间，而向上延伸的故事正是试图弥合这一差距。[^ep-comps][^comps-peers]

<a id="why-this-matters-business--everpure-lens"></a>
## 为何重要（商业 + Everpure 视角）

一家始终只做存储的公司卖的是容量和性能。这是一门好生意，但市场按硬件为其定价：2026-12-02，即便在收入增长 35% 的一个季度之后，NetApp 的企业价值（EV）/未来 12 个月收入也仅约为 3.5x。而以备份副本为基础的数据安全公司 Rubrik 约为 12.1x。[^comps-peers] 这两个倍数之间的差距，正是本章每一则"向上层延伸"公告背后的经济奖赏。这也是为什么在这些公告体现为已报告的软件收入之前，投资者会对其打折扣。

Everpure（原 Pure Storage；NYSE: P，原代码 PSTG）把新名称定位为这一转型的信号。2026-02-23，公司更名，并宣布有意收购 1touch，这家公司的软件可以发现数据、对数据分类并为其添加语义上下文。公司表示，其目标是让客户从控制数据走向理解数据。[^ep-wwt] 股票代码于 2026-04-17 改为 P。[^ep-ticker] 在 2026 年 9 月 23 日的金融分析师会议上，公司把战略组织为四个增长向量：核心与核心 AI（Core and Core AI，即 FlashArray、FlashBlade、Evergreen//One）、现代数据软件（Modern Data Software）、规模化 AI（Scale AI，即面向新兴云（neocloud）厂商和 AI 原生公司的 FlashBlade//EXA）以及超大规模解决方案（Hyperscale Solutions，即面向超大规模云厂商的 DirectFlash）。其新闻稿的目标是到 FY2030 三个新向量贡献约 20% 的收入，并把战略并购列为资本配置优先事项之一（公司披露）。[^ep-fam] 分析师日演示材料把"现代数据软件"的总可服务市场（TAM）测算为 2026 年 $9B、2030 年升至 $22B，而核心与核心 AI 为 $79B、超大规模解决方案为 $97B，合计 $207B（Everpure 估算；按日历年、全球不含中国、产品收入口径）。新闻稿本身未给出 TAM 数字。[^ep-deck]

本章不重复讲解存储。它描绘存储与第 1–3 部分所述数据层和 AI 层的交汇之处，列出 Everpure 在每一层已公开宣布的内容，并与同行进行比较。随后，它列出战略团队可能评估的选项（基于公开信息）。其中没有任何内容描述 Everpure 的非公开计划。

<a id="how-it-works"></a>
## 工作原理

<a id="the-seven-layer-map"></a>
### 七层地图

从字节开始向上阅读这个技术栈。第 1–2 层是传统存储：介质、阵列和对象存储，然后是快照（snapshot）、复制（replication）和网络恢复等数据服务。第 3 层是元数据智能：知道数据是什么、是否敏感，以及它与其他数据有何关联。第 4–5 层是数据平台：开放表格式和目录（[第 7 章](../01-data-systems-foundations/ch07-open-table-formats.md)、[第 8 章](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)），以及查询它们的引擎。第 6 层是 AI 检索：嵌入（向量）、向量索引，以及推理服务器从 GPU 显存中溢出的 KV 缓存。第 7 层是消费上述一切的应用和智能体。

![分层技术栈地图，共七个层带，从底部的介质、阵列和对象存储，到顶部的 AI 应用和智能体。Everpure 已宣布的产品以朱红色高亮显示在第 1、2、3 和 6 层，第 4、5 和 7 层以虚线表示为相邻的合作伙伴层](../../../docs/assets/diagrams/ch45-storage-data-ai-stack.svg)

*图 45.1 — Everpure 的公开宣布集中在存储层、元数据智能层以及向量/KV 层的一部分。表格式、引擎和智能体平台通过合作伙伴和连接器触达，而这条边界正是战略选择所在之处。来源：本章脚注。*

各层的价值并不相等。越往上，毛利率（gross margin）和估值倍数越高，但资金雄厚的在位者也越多。第 4–5 层是 Databricks（收入年化运行率 >$8B，公司披露，2026 年 12 月）和 Snowflake 交锋的地方[^db-7b]（[第 27 章](../04-company-deep-dives/ch27-databricks-vs-snowflake.md)）。第 3 层是 DSPM 和目录供应商以高价整合的地方（[第 33 章](../04-company-deep-dives/ch33-governance-catalog-security-companies.md)）。第 6 层仍在定义之中。

<a id="opportunity-1-the-lakehouse-substrate"></a>
### 机会 1：湖仓底座

每一个湖仓都是构建在对象存储之上的一套软件栈（[第 24 章](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)）。超大规模云厂商花了五年时间，把数据库功能下沉到这一存储层。AWS 在 2024 年加入了条件写入，在存储桶内提供托管的 [Apache Iceberg](../glossary.md#apache-iceberg) 表（S3 Tables，December 2024），以及原生向量索引（S3 Vectors，December 2025 正式可用）。[^s3tables][^s3-vectors] 2026 年末这一标杆继续抬高。S3 Tables 先后支持了全部 Iceberg V3 数据类型（9 月）、托管的 Hive 到 Iceberg 迁移（11 月），并在 re:Invent 前夕推出 PutRows API，让应用可以把数据行直接流式写入 Iceberg 表，约一分钟后即可查询（AWS 称成本比自管流式摄取低最多 80%）。[^s3t-2026] 在 DuckLabs 交易后基于 DuckDB 重建的 Athena，于 2026 年 12 月 1 日进入公开预览。[^athena-duckdb] 任何本地 S3 兼容平台如今都要以此为标杆接受评判。

Everpure 在这里的公开定位是合作。FlashBlade 有与 Dremio（现归 SAP 所有）和 Starburst 合作的 Iceberg 湖仓参考架构。[^dremio-pure][^starburst-ep][^sap-dremio] 当 Databricks 于 2026-06-10 宣布其 Storage Ecosystem 时，Everpure 与 MinIO 和 Qumulo 一同成为首发合作伙伴。[^storage-eco] 在该计划下，一个自 2026 年 6 月 9 日起处于私有预览阶段的 OpenSharing 连接器，让 Databricks 能够治理和查询存放在 Everpure 对象存储上的 Delta 和 Iceberg 表，而无需复制数据。截至 2026-12-03 未发现正式可用（GA）公告，Databricks 自己的公告中仅将 MinIO 列为 GA。[^everpure-os][^storage-eco] 在 Snowflake 一侧，公开记录较少：Pure Storage 出现在 Snowflake 文档中自称已测试其产品的 S3 兼容厂商名单里（Snowflake 表示不对其进行认证），双方于 2022 年 5 月宣布了一项本地外部表解决方案。目前未发现 Snowflake 对 FlashBlade 的现行认证（[第 40 章](../05-business-and-economics/ch40-gtm-partnerships.md)）。[^sf-s3compat][^pure-sf] 对存储供应商而言，价值在于位置。受监管或涉及主权的数据留在本地，每个引擎都读取同一份副本。

<a id="opportunity-2-the-vector-and-kv-tier-on-flash"></a>
### 机会 2：闪存上的向量层与 KV 层

两类 AI 工作负载已经从 DRAM 迁移到闪存。第一类是十亿规模的[近似最近邻](../glossary.md#approximate-nearest-neighbor)（ANN）检索。[DiskANN](../glossary.md#diskann) 论文用一台 64 GB 内存的工作站加一块 SSD 提供了十亿向量的检索服务，平均延迟低于 3 ms（作者的基准测试）。[^diskann] Milvus 2.6 加入了跨 RAM、SSD 和对象存储的[分层存储](../glossary.md#tiered-storage)（tiered storage），对该版本的报道将 Pure Storage 列为其存储合作伙伴之一。[^milvus26] 2026-06-17 发布的 Data Stream，让 Everpure 站到了同一工作负载的生产一侧。它利用 NVIDIA AI Data Platform 参考设计，筛选数据，在 FlashBlade 上借助 NVIDIA GPU 将其向量化，并施加流级别的访问控制。[^ep-ds][^aidp]

第二类工作负载是推理上下文。一个采用分组查询注意力的 70B 级模型，每个 token 约占用 0.33 MB 的 KV 状态，因此一百万 token 的上下文大约需要 330 GB（估算）。[^kv-math] 这超出了单块 GPU 的容量。NVIDIA 的 Dynamo 将 KV 块从 GPU 显存逐级下放到网络存储，而 NVIDIA 的 CMX 上下文内存平台则为此正式确立了一个闪存层。行业报道称 Dell、IBM、VAST 和 WEKA 是 CMX 的支持者。[^dynamo-kv][^nvidia-cmx] Everpure 的 KVA 与 Dynamo 集成，通过 NFS 和 S3 把可复用的提示词前缀保存在 FlashBlade 上（厂商声明）。[^ep-kva] Everpure 于 2026 年 9 月 30 日发布 **FlashBlade 上的 PureKVA**，表示将于 2026 年 10 月提供，并声称首 token 时间最多可加快 20 倍（厂商声明）。其 Q3 FY2027 新闻稿补充称，FlashBlade//EXA 在 MLPerf Storage v3.0 封闭组的所有检查点和 KV 缓存指标上均排名第一（公司披露）。[^ep-dm][^ep-q3] 这是所有向上延伸机会中最具存储原生属性的一个。但它也是由 NVIDIA 设定接口的一个，因此差异化必须来自延迟、密度和运维，而不是来自专有 API。

<a id="opportunity-3-metadata-and-data-intelligence"></a>
### 机会 3：元数据与数据智能

1touch 的逻辑分三步。**数据发现**（discovery）找到数据，无论它存放在哪里。**数据分类**（classification）标注数据是什么，包括敏感数据。**语义上下文**记录数据意味着什么，以及它与其他数据有何关联。输出是元数据，而元数据正是目录、策略引擎和智能体所消费的东西。Everpure 于 2026 年 6 月将 1touch 重新发布为 **Data Intelligence**。行业报道称，它可以跨 Everpure 阵列、第三方存储、公有云和 SaaS 工作而无需复制数据，其连接器包括 Databricks、Snowflake、Oracle 和 SQL Server。[^ep-cw][^ep-tz] 2026 年 9 月 30 日发布、10 月起提供的一次更新增加了原生[模型上下文协议](../glossary.md#model-context-protocol)（MCP）集成，使 AI 智能体和安全工具可以用自然语言查询实时数据目录，并看到每个数据集的敏感度分类。它还增加了"隐私优先"的文件智能功能，无需读取文件内容即可显示谁能访问每个文件共享以及其陈旧程度，并支持通过 Pure1 一键部署（均为公司披露）。[^ep-dm][^ep-oct] Q3 FY2027 新闻稿把 MCP 集成列为季度亮点，但未披露 Data Intelligence 的收入。[^ep-q3]

结构性论点是：存储系统能看到没有在任何目录中登记的副本，包括快照、克隆和临时卷（[第 15 章](../02-pipelines-and-governance/ch15-governance-security-privacy.md)）。反方论点是：分类只有在策略得到执行的地方才有意义。执行环节位于 Unity Catalog、Horizon、Purview 和身份系统中，而它们都自带分类器。因此，更可能胜出的设计是"在靠近字节处分类，把标签发布到执行发生的地方"，而不是一个与之竞争的控制台。

<a id="opportunity-4-the-cyber-resilience-adjacency"></a>
### 机会 4：与网络弹性相邻的领域

备份供应商从另一侧抵达了同一层。备份保存着所有数据的一份已建索引、带版本的副本，因此对其分类成本很低。Rubrik 于 2023 年 8 月以 $104.9M 收购了 Laminar（DSPM），其中现金 $90.8M（GAAP 收购对价）。Veeam 于 2025 年 10 月宣布收购 Securiti，并于 2025 年 12 月以 $1.725B 完成交易，Securiti 的创始人出任 Veeam 安全与 AI 总裁。[^dspm-tuckins][^securiti] Everpure 的智能控制平面包括网络异常检测和合规报告。[^ep-cp] 结果是竞合关系（coopetition）。备份供应商在 Everpure 阵列上是合作伙伴，在数据智能领域则是竞争对手。双方都希望自己的标签成为记录系统。

<a id="everpures-own-frame-four-growth-vectors"></a>
### Everpure 自己的框架：四个增长向量

自 2026 年 9 月以来，公开记录中有了 Everpure 自己关于增长来源的地图。值得把它与七层技术栈对照阅读，因为这四个向量并不都是向上层延伸。其中两个是*横向*拓展到新的存储买家。

| 增长向量（公司披露） | Everpure 列出的产品 | 对应图 45.1 中的层级 | 最新公开证据（除注明外均为 Q3 FY2027） | 值得关注的路标 |
|---|---|---|---|---|
| 核心与核心 AI（Core and Core AI） | FlashArray、FlashBlade、Evergreen//One，CPU 与 GPU 挂载 | 1–2 | 产品收入 $947.8M，+77%（GAAP）；订阅 ARR $2.2B，+20% | 产品毛利率保持在公司 65–70% 的长期区间内（Q3 非 GAAP 为 67.3%；Q2 为 66.2%） |
| 现代数据软件（Modern Data Software） | Data Intelligence、Data Stream、Portworx、Resilience、Cloud | 2、3 和 6 | Data Intelligence 的 MCP 集成和文件智能于 2026 年 10 月提供；未披露分部收入 | 该向量首次披露收入、ARR 或附加率数据 |
| 规模化 AI（Scale AI） | 面向新兴云和 AI 原生服务商的 FlashBlade//EXA | 1 和 6 | MLPerf Storage v3.0 成绩；FlashBlade 上的 PureKVA | 具名的新兴云客户和 KV 层部署 |
| 超大规模解决方案（Hyperscale Solutions） | 面向超大规模云厂商的 DirectFlash 技术 | 1 | 已拿下第二家前五大超大规模云厂商的设计订单；预计约 2027 年年中出货（电话会议给出的时间，媒体报道） | 第二个设计订单的收入确认；第三个设计订单 |

*图 45.2 — Everpure 的四个增长向量与技术栈的对应关系。按本章的定义，只有"现代数据软件"属于向上层延伸；规模化 AI 和超大规模解决方案是向新买家销售存储。向量定义为公司披露；层级对应为作者判断。[^ep-fam][^ep-q3][^ep-q2][^ep-dm]*

与该框架相伴的数字很大。FY2028（FY2028 ≈ 2027 年 2 月–2028 年 1 月）的初步展望为收入 $7.0–7.3B（+39–45%）、非 GAAP 营业利润 $1.7–1.9B，演示材料显示该年度非 GAAP 营业利润率为 24–26%（公司披露）。同一页还设定了未来三年订阅 ARR 年增速超过 20%、RPO 年增速超过 25% 的目标。Everpure 称其为初步展望而非正式指引，并在 Q3 电话会议上重申了这一展望。[^ep-fam][^ep-q3] 对本章最重要的目标恰恰是最小的那个：到 FY2030 三个新向量约占收入的 20%。Everpure 尚未披露它们目前的占比，因此外部人士还无法追踪其进展。近期的大部分增长还来自核心业务和超大规模业务，而无论如何归类，它们都是存储业务。因此，仅依据公开信息的战略团队会把这 20% 的目标视为向上延伸的计分卡，并关注第一个使之可以衡量的披露。

> **类比：存储器厂商和 Arm 的向上延伸。** SK hynix 和 Samsung 把商品化的 DRAM 变成了 HBM，这是一种协同设计、纳入 NVIDIA 路线图销售的产品，而这一举措之所以提升了利润率，是因为平台所有者需要它。它们的存内处理产品（Samsung HBM-PIM、SK hynix AiM）则更进一步向上，把计算放在 DRAM 存储体旁边。采用进展缓慢，因为编程模型归主机厂商所有，软件必须重写（[存内计算](../glossary.md#compute-in-memory)）。Arm 则展示了另一种风险：它从授权 IP 转向销售预集成的 Neoverse 计算子系统（2023 年），并于 2026 年 3 月发布了自己的数据中心处理器 Arm AGI CPU，Meta 为主要合作伙伴。向上延伸可能让你成为自己被授权方的竞争对手。[^tk-bridge] 对存储的启示是直接的。Data Stream 和 KVA 类似于 HBM，因为它们接入 NVIDIA 的参考设计。一个存储原生的数据库则类似于 PIM 或 Arm 自己的芯片：可能有价值，但需要合作伙伴改变行为或接受一个新的竞争对手。

<a id="design-choices-and-trade-offs"></a>
## 设计选择与权衡

战略问题不是"要不要向上延伸"，而是*在哪一层采取何种姿态*。下面的矩阵列出了战略团队可能评估的选项（基于公开信息）。它并不描述 Everpure 的计划。

| 层级 | 合作 | 自建 / 扩展 | 收购 | 竞争 | 关键考量 |
|---|---|---|---|---|---|
| 对象存储底座 | 获得 Databricks、Snowflake、Starburst、SAP-Dremio 的认证 | 感知 Iceberg 的服务：REST 目录端点、表维护（如 S3 Tables 所做） | 很少需要；所需能力是工程能力而非 IP | 在价格和性能上与 VAST、NetApp、Dell、MinIO 和超大规模云厂商 S3 竞争 | 存储合作伙伴之间的转换成本低；发布条件写入和元数据基准测试 |
| 表与目录集成 | 推动 OpenSharing 连接器正式可用；与 Unity、Polaris、Horizon 集成 | 从 Data Intelligence 进行双向标签同步 | 仅在集成停滞时收购小型目录团队 | 避免：目录是平台的控制点 | 如果被视为竞争性目录，渠道风险很高 |
| 向量 / KV 层 | NVIDIA Dynamo 和 CMX；Milvus、LanceDB 类引擎 | PureKVA（2026 年 10 月起提供）、Data Stream、闪存原生的索引服务 | 在检索或解析领域进行 1touch 规模的补强收购 | 在 KV 缓存层与 VAST、WEKA、DDN 竞争 | NVIDIA 设定接口；差异化在于延迟、密度和运维 |
| 分类 / 元数据智能 | 向 Collibra、Atlan、Cyera、BigID 输送标签 | 扩展 Data Intelligence 的覆盖范围和准确性 | 连接器或模型团队 | 在跨厂商元数据上与 Hammerspace 竞争 | 生产阵列上的扫描成本；对第三方存储的覆盖能力是差异化所在 |
| 数据治理 / DSPM | 与 DSPM 领导者和备份供应商合作 | 仅针对存储内数据提供态势视图 | 大型 DSPM 交易定价在 $1.7B–$6.3B（已披露交易金额）；安全平台如今也在竞购 AI 治理资产 | 避免由 CISO 主导的正面竞争 | 买家不同（安全团队），销售模式也不同 |
| 语义层 / 智能体访问 | Open Semantic Interchange（Apache Ossie，自 2026 年 7 月起孵化）、目录语义 | 基于元数据的 MCP 接口（Oct 2026 已推出） | 不太可能需要 | 避免：语义归平台所有 | 智能体需要的是权限和上下文，而不是又一个 BI 层 |
| 数据移动 | Fivetran-dbt、Confluent（IBM）、Hammerspace | Fusion 工作负载迁移；Data Stream 数据管道 | 有选择地进行，如果出现从复制到数据管道的能力缺口 | 有限 | 竞争拥挤；价值在于感知策略的数据放置，而非通用 ETL |

*图 45.3 — 选项矩阵（仅基于公开信息）。姿态因层级而异：在平台拥有控制点的地方合作，在阵列已经能看到数据的地方自建，只在 Data Intelligence 周边收购小型能力。*

**渠道冲突是硬约束。** Databricks 的 Storage Ecosystem 列出了十家存储供应商，三家首发，七家随后跟进。[^storage-eco] 一家推出自有查询引擎或向量数据库的存储供应商，等于给了平台合作伙伴一个偏向其余九家的理由。VAST 接受这种风险，因为它想*成为* AI 数据平台本身。Dell 的做法是内嵌合作伙伴（Starburst、Elastic），而不是自建引擎。[^dell-aidp] Everpure 迄今的公开姿态是准备和理解数据、在引擎层开展合作，这使冲突保持在低水平。代价是第 3 层以上更多的价值流向了合作伙伴。

**各层所需的能力不同。** 第 1–2 层需要硬件和系统工程能力。第 3 层需要连接器广度、分类器准确性以及云/SaaS 交付能力。第 6 层需要 GPU 生态工程能力。向第 3 层及以上销售还会带来新的买家（数据、安全和 AI 平台团队）、按用量计费以及与合作伙伴的联合销售（co-sell）。1touch 交易买到的是一款产品和一批连接器，而不是一支安全销售团队。[^ep-10q]

```mermaid
flowchart LR
    EP["Everpure<br/>阵列、Data Intelligence、<br/>Data Stream、KVA"]
    subgraph ACQ["已收购"]
        ONE["1touch，2026"]
        PX["Portworx，2020"]
    end
    subgraph PLAT["数据平台"]
        DBX["Databricks"]
        SF["Snowflake"]
        SB["Starburst"]
        SAP["SAP 与 Dremio"]
    end
    subgraph HYP["超大规模云厂商"]
        AWS["AWS S3 Tables 与 S3 Vectors"]
        AZ["Azure 与 Google"]
    end
    subgraph SEC["DSPM 与数据安全"]
        CY["Cyera、BigID"]
        VP["Varonis，将归 Proofpoint"]
        VS["Veeam 与 Securiti"]
    end
    subgraph VEC["向量引擎"]
        MIL["Milvus 与 Zilliz"]
        LDB["对象原生引擎"]
    end
    subgraph NV["NVIDIA"]
        AIDP["AI Data Platform 设计"]
        DYN["Dynamo 与 CMX KV 层"]
    end
    subgraph PEERS["向上延伸的存储同行"]
        VAST["VAST Data"]
        NTAP["NetApp"]
        DELL["Dell"]
    end
    ONE -->|"现为 Data Intelligence"| EP
    PX -->|"容器数据服务"| EP
    EP -->|"Storage Ecosystem 首发合作伙伴"| DBX
    EP -->|"连接器目标"| SF
    EP -->|"参考架构"| SB
    EP -->|"合作伙伴，现归 SAP 所有"| SAP
    EP -.->|"共存与竞争"| AWS
    EP -.->|"混合云"| AZ
    EP -.->|"在分类上重叠"| CY
    EP -.->|"在文件数据上重叠"| VP
    EP -.->|"既是伙伴也是对手"| VS
    EP -->|"分层存储合作伙伴"| MIL
    EP -.->|"可选认证"| LDB
    EP ==>|"最深入的合作"| AIDP
    EP ==>|"KVA 集成"| DYN
    EP -.->|"竞争"| VAST
    EP -.->|"竞争"| NTAP
    EP -.->|"竞争"| DELL
```

*图 45.4 — 合作、竞争与收购地图。粗线表示最深入的公开合作关系（NVIDIA），实线表示已宣布的合作或收购，虚线表示重叠领域或可选项。仅基于公开信息。*

<a id="whos-who"></a>
## 主要参与者

下面的比较保持中立，仅限于公开宣布的内容。

| 供应商 | 起点 | 向上延伸的举措（公开） | 路径 | 与 Everpure 的重叠 | 来源 |
|---|---|---|---|---|---|
| VAST Data | 软件定义全闪存 | VAST DataBase（表）、DataEngine（函数）、InsightEngine（与 NVIDIA 合作的嵌入）、"AI 操作系统" | 自建；以 $30B 估值融资 $1B（Apr 2026，公司披露） | 高：存储、向量、KV 层 | [^tk-vast][^vast-ie][^vast-f] |
| NetApp | 统一存储（ONTAP） | AFX 解耦式系统和 AI Data Engine（Oct 2025）；DataPelago GPU 数据处理（Jul 2026）；PEAK:AIO 元数据与并行文件软件（2026 年 11 月完成）；面向 GPU 密集型 AI 基础设施服务商的 NetApp Novus（Dec 2026） | 自建加收购 | 高：存储、AI 数据准备、AI 云买家 | [^netapp-aide][^datapelago][^netapp-peak][^netapp-q2] |
| Dell | 服务器和存储 | AI Data Platform，含 Starburst 分析引擎和 Elastic 搜索引擎、MCP 服务器（Oct 2025 宣布） | 合作并内嵌 | 高：存储；在 Starburst 上存在合作伙伴重叠 | [^dell-aidp] |
| DDN | HPC 并行文件系统 | Infinia：在同一键值引擎上提供 S3 对象数据、文件数据和 KV 缓存；POSIX 客户端自 v2.4（Jul 2026）起有限可用 | 自建 | 中：AI 存储、KV 层 | [^tk-weka-ddn] |
| Hammerspace | 运行在他人存储之上的软件 | 全局命名空间和元数据驱动的数据放置；如今还提供其称为"Data Intelligence"的编目与查询功能 | 自建；估值 >$500M（Apr 2025，公司披露） | 中：跨厂商元数据 | [^hammerspace-b][^tk-hammerspace] |
| WEKA | 并行文件系统 | NeuralMesh 平台；被列为 KV 卸载的 CMX 支持者 | 自建 | 中：KV 层 | [^tk-weka-ddn][^nvidia-cmx] |
| Cohesity | 备份 | 与 Veritas 数据保护业务合并（Dec 2024 完成）；基于备份的 Gaia AI 搜索（Mar 2024 正式发布，Jun 2026 支持 MCP）；由 Cyera 提供的 DSPM（Mar 2026） | 通过收购扩大规模，DSPM 靠合作 | 中：基于副本的数据智能 | [^cohesity][^tk-backup-ai] |
| Rubrik | 备份与网络恢复 | Laminar DSPM（2023）；Annapurna 自 2026 年 6 月起可就地为 NAS、S3 和对象存储中的非结构化数据编目，并将目录发布到湖仓（目前仅限合格合作伙伴） | 收购加自建 | 中高：数据分类、文件编目 | [^dspm-tuckins][^tk-backup-ai] |
| Veeam | 备份 | Securiti（$1.725B，Dec 2025 完成）：DSPM、隐私、AI 治理 | 收购 | 中高：数据分类、数据治理 | [^securiti] |
| Everpure（参照） | 闪存阵列、订阅 | EDC、控制平面、Data Intelligence（1touch，2026 年 10 月起支持 MCP）、Data Stream、PureKVA | 自建加收购，在上层合作 | — | [^ep-edc][^ep-cp][^ep-10q][^ep-ds][^ep-kva][^ep-dm] |

*图 45.5 — 可比公司。出现了三条路径：自建平台（VAST）、内嵌合作伙伴（Dell），或收购数据安全软件（Veeam、Rubrik）。NetApp 和 Everpure 则把自建与小型收购结合起来。VAST、DDN、Hammerspace、WEKA、Cohesity 和 Rubrik 各行的产品事实已于 2026-12-30 对照供应商自己的页面核对。*

各同行在中立性上也有差别。Hammerspace 和 Everpure 的 Data Intelligence 都声称能在客户已有的存储（包括竞争对手的阵列）上创造价值。Rubrik 于 2026 年 6 月加入这一行列：Annapurna 如今可就地为文件编目，而不仅限于备份，这使它成为备份厂商中与 Data Intelligence 重叠最直接的产品（我们的解读）。[^tk-backup-ai]VAST 的引擎主要运行在 VAST 上。Veeam 的 Securiti 既能处理备份，也能处理主存储和 SaaS 数据，因此它与存储侧的分类争夺同样的标签。[^securiti]

<a id="history-and-trajectory"></a>
## 历史与发展轨迹

存储供应商以前就尝试过这条路，结果好坏参半。EMC 于 2010 年收购 Greenplum，以进军分析型数据库。Greenplum 于 2013 年被并入 Pivotal，并于 2015 年开源。Hitachi Data Systems 于 2015 年收购 Pentaho，后来将其并入 Hitachi Vantara。在这家 Hadoop 发行商濒临关闭后，HPE 于 2019 年收购了 MapR 的资产。[^ma-csv] 那些交易买下的是整个引擎，并要求存储销售团队去销售它们。2023–2026 年的交易规模更小，也更贴近阵列：数据分类、数据保护和就地处理。

| 日期 | 收购方 → 标的 | 金额（口径） | 启示 |
|---|---|---|---|
| 2010-07 | EMC → Greenplum | 未披露 | 整体引擎收购在存储销售模式下举步维艰；后被分拆 |
| 2015-02 | Hitachi Data Systems → Pentaho | 未披露 | 把 OEM 工具收归旗下；保留品牌，并入 Vantara |
| 2020-09 | Pure Storage → Portworx | 约 $370M 现金（公司宣布） | 面向 Kubernetes 的数据服务；至今仍是 Everpure 的一项业务 |
| 2023-08 | Rubrik → Laminar | $104.9M（GAAP） | 首个从备份走向 DSPM 的举措 |
| 2024-06 | Databricks → Tabular | 约 $2B（媒体报道） | 表格式的控制权对平台而言价值数十亿 |
| 2025-12 | Veeam → Securiti | $1.725B（已披露） | 数据保护厂商买下一个完整的数据智能平台 |
| 2026-05 | Everpure → 1touch | $125.0M 现金（GAAP） | 小型、相邻、迅速产品化（六周即重新发布） |
| 2026-05 | SAP → Dremio | 约 €0.5B 现金（SAP 半年报披露；≈$590M，估算） | 存储合作伙伴的引擎合作伙伴可能被应用厂商买走 |
| 2026-07 | NetApp → DataPelago | 未披露 | 存储内 GPU 数据处理 |
| 2026-09 | NetApp → PEAK:AIO | 未披露（2026 年 11 月完成） | 将元数据与数据分离，使其能够为 GPU 集群扩展 |
| 2026-10 | Proofpoint → Varonis | 交易价值约 $6.3B；股权价值约 $5.71B（已披露；2026-12-28 完成） | DSPM 整合按规模定价 |
| 2026-11 | CrowdStrike → Zscaler | 约 $43.9B EV，全股票（已披露，待完成） | 安全平台正在整合，并且是数据安全资产最财力雄厚的竞购方 |

*图 45.6 — 来自 `data/ma_deals.csv` 的先例交易。近期与存储相邻的交易规模更小，紧贴阵列；而引擎和目录的控制权以数十亿美元的价格流向了平台，数据安全则流向了安全平台。[^ma-csv][^securiti][^varonis-8k][^varonis-proxy][^ep-10q][^datapelago][^netapp-peak][^sap-h1][^crwd-zs]*

```mermaid
timeline
    title Everpure 公开的向上延伸举措
    2020 : 为 Kubernetes 数据服务收购 Portworx
    2024 : 与 Dremio 联合发布混合 Iceberg 湖仓方案简介
    2025 : 在 NVIDIA GTC 发布 FlashBlade EXA : 在 Accelerate 大会发布 Enterprise Data Cloud : 被列为 Milvus 分层存储合作伙伴
    2026 : 更名为 Everpure 并宣布 1touch 交易 : 股票代码改为 P : 1touch 交易完成 : 成为 Databricks Storage Ecosystem 首发合作伙伴 : 发布 Data Intelligence 和 Data Stream : 分析师会议确立四个增长向量 : Data Intelligence 增加 MCP 且 PureKVA 在 FlashBlade 上推出
```

*图 45.7 — Everpure 已宣布的举措集中在 2025–2026 年，此前十年，产品一直是阵列和 Evergreen 订阅模式。来源：本章脚注。[^ma-csv][^dremio-pure][^ep-edc][^milvus26][^ep-wwt][^ep-ticker][^ep-10q][^storage-eco][^ep-ds][^ep-fam][^ep-dm]*

发展轨迹有三条主线。超大规模云厂商不断把表语义和向量语义拉进对象存储，这抬高了本地存储的门槛。NVIDIA 不断标准化 AI 数据路径（AI Data Platform、Dynamo、CMX），这奖励那些选择接入而非另起炉灶的存储供应商。安全和备份供应商不断收购数据分类能力，因此元数据智能领域正在迅速变得拥挤。[第 44 章](ch44-future-trends.md)把这些主线放进了更广阔的未来趋势图景中。

<a id="kpis-and-signposts-investors-would-watch"></a>
## 投资者会关注的 KPI 与路标

| KPI 或路标 | 最新公开数值 | 口径 | 为何重要 |
|---|---|---|---|
| 订阅 ARR | $2.2B，+20%（Q3 FY2027）；$2.1B（Q2 FY2027）；$1.924B，+16%（FY2026 年末） | 公司披露的 KPI | 软件附加销售必须推动增长的经常性收入基础 |
| 订阅服务占收入比例 | 约占 Q3 FY2027 的 35%（$1,459.8M 中的 $512.0M）；Q2 FY2027 约 42%；Q4 FY2026 约 40% | 基于 GAAP 数据的估算 | 产品收入激增时会下降；要看趋势，而不是单个季度 |
| 剩余履约义务（RPO） | $4.2B，+44%（Q3 FY2027）；$3.7B，+40%（FY2026） | GAAP | 已签约的未交付合同，含订阅 |
| 毛利率 | GAAP 68.0% / 非 GAAP 69.2%（Q3 FY2027），上年同期非 GAAP 为 74.1% | GAAP / 非 GAAP | 软件占比提升应会逐步推高毛利率；超大规模和 AI 产品组合则会拉低毛利率 |
| 新增长向量占收入比例 | 目标到 FY2030 约 20%；当前占比未披露 | 公司披露的目标 | Everpure 为自己设定的向上延伸计分卡 |
| Data Intelligence 和 Data Stream 附加率 | 未披露 | — | 最能证明上层需求的指标；关注首次披露 |
| Data Intelligence 中第三方存储的占比 | 未披露 | — | 检验它是中立产品还是阵列附属功能 |
| 合作伙伴里程碑 | OpenSharing 连接器自 Jun 2026 起处于私有预览阶段；截至 2026-12-03 未发现 GA 公告 | 厂商声明 | 正式可用、联合销售和 Snowflake 认证是下一批路标 |
| 估值差距 | EV/未来 12 个月收入约 7.0x，对比 NetApp 约 3.5x、Rubrik 约 12.1x（2026-12-02）；Everpure 在 2026-10-01 约为 8.5x | 估算，基于指引的未来 12 个月收入 | 估值重估将表明投资者接受了软件故事 |

*图 45.8 — KPI 与路标。目前的披露显示的是订阅基础，而不是新数据软件的附加销售情况。第一个明确的附加率、软件 ARR 或现代数据软件收入数据将是关键路标。[^ep-q3][^ep-q2][^ep-q4][^ep-fam][^comps-peers][^everpure-os]*

解读收入结构数字时要谨慎。Q2 FY2027 收入增长 38%（GAAP），产品收入（$687M）增速快于订阅服务。[^ep-q2] Q3 FY2027 再次加速：收入增长 51% 至 $1,459.8M，产品收入增长 77% 至 $947.8M，订阅服务增长 19% 至 $512.0M（均为 GAAP）。非 GAAP 营业利润率达到创纪录的 23.6%，自由现金流在 Q2 为负之后达到 $264.8M（非 GAAP）。[^ep-q3] 在产品强劲的季度里订阅占比下降，并不能作为反对软件战略的证据。但这确实意味着，仅凭总体 ARR 无法判断 Data Intelligence 是否卖得好。能说明问题的是[附加率](../glossary.md#attach-rate)（attach rate）、数据软件的[净收入留存率](../glossary.md#net-revenue-retention)（NRR），以及卖给数据或安全买家的交易占比。这些目前都没有披露。

<a id="numbers-that-matter"></a>
## 关键数字

| 指标 | 数值 | 口径 | 来源 / 日期 |
|---|---|---|---|
| Everpure 市值 / EV | $37.19B / $36.31B（2026-10-01 为 $43.79B / $43.01B） | 市场数据 | `public_comps.csv`，2026-12-02[^ep-comps] |
| Everpure EV/未来 12 个月收入 | 约 7.0x（此前约 8.5x） | 估算；未来 12 个月收入 = FY2027 指引中值 | `public_comps.csv`，2026-12-02[^ep-comps] |
| FY2027 收入指引 | $5.20–5.21B，+42%（由 $5.03–5.07B 上调） | 公司指引（FY2027 ≈ Feb 2026–Jan 2027） | Q3 FY2027 新闻稿，2026-11-18[^ep-q3] |
| FY2027 非 GAAP 营业利润指引 | $1.08–1.09B（由 $940–960M 上调） | 公司指引 | Q3 FY2027 新闻稿，2026-11-18[^ep-q3] |
| FY2028 初步展望 | 收入 $7.0–7.3B；非 GAAP 营业利润 $1.7–1.9B | 公司披露的初步展望，并非正式指引（FY2028 ≈ Feb 2027–Jan 2028） | 分析师会议新闻稿，2026-09-23[^ep-fam] |
| FY2026 收入 | >$3.6B，+16% | GAAP（FY2026 ≈ Feb 2025–Feb 1 2026） | Q4 FY2026 新闻稿，2026-02[^ep-q4] |
| 订阅 ARR | $2.2B，+20% | 公司披露的 KPI，Q3 FY2027 | Q3 FY2027 新闻稿[^ep-q3] |
| Q3 FY2027 收入 / 产品 / 订阅服务 | $1,459.8M（+51%）/ $947.8M（+77%）/ $512.0M（+19%） | GAAP | Q3 FY2027 新闻稿[^ep-q3] |
| Q2 FY2027 收入 / 产品 / 订阅服务 | 约 $1.19B / $687M / $499M | GAAP | Q2 FY2027 新闻稿[^ep-q2] |
| FY2026 自由现金流（FCF） | $616M | 非 GAAP | Q4 FY2026 新闻稿[^ep-q4] |
| 1touch 对价 | $125.0M 现金；约占市值 0.3% | GAAP（10-Q）；比率为估算 | 10-Q，2026-06[^ep-10q] |
| 现代数据软件 TAM | $9B（2026）→ $22B（2030E），CAGR 26%+；总 TAM $108B → $207B | 公司估算；日历年，全球不含中国，产品收入口径 | 分析师日演示材料，2026-09-23[^ep-deck] |
| Veeam–Securiti | $1.725B（约为 1touch 价格的 14 倍） | 已披露；比率为估算 | Business Wire，2025-12-11[^securiti] |
| Proofpoint–Varonis | 交易价值约 $6.3B（股权价值约 $5.71B） | 已披露，2026-12-28 完成 | 8-K，2026-10-15；委托书，2026-11-16[^varonis-8k][^varonis-proxy] |
| VAST Data 估值 | 投后估值 $30B | 公司披露，约一半为老股转让 | Apr 2026[^vast-f] |
| 70B 级模型上 1M token 的 KV 缓存 | 约 330 GB | 估算 | 作者测算[^kv-math] |

*图 45.9 — 与同行的数据智能交易相比，1touch 交易规模很小。这与"自建加合作"的姿态相符，而不是试图买下一个平台。*

<a id="storage-bridge"></a>
## 存储桥接

> **存储桥接。** 上述所有向上延伸的选项，都依赖于本图谱不再重复讲解的存储特性：湖仓提交所需的 S3 条件写入正确性和元数据延迟、驻留闪存的 ANN 索引所需的小块随机读尾延迟、KV 缓存重新加载所需的持续吞吐量，以及以较低生产影响进行分类所需的快照和元数据访问能力。配套的 *Everpure Tech Atlas* 介绍了 FlashBlade、FlashArray 和协议细节。这里的要点是：第 3 层到第 6 层的每一款产品，其可信度都来自与合作伙伴共同发布的第 1 层基准测试。

<a id="conversation-playbook"></a>
## 对话手册

**向产品经理提出的问题**

1. "哪些 Data Intelligence 部署覆盖了非 Everpure 存储？有多大比例的客户是从这里起步，而不是从 Everpure 阵列起步？"
2. "当客户运行 Unity Catalog 或 Horizon 时，我们的分类结果最终落在哪里？由谁来执行？"
3. "对于 KVA 和 Data Stream，客户最先要求哪些 NVIDIA 参考设计认证？我们与 CMX 合作伙伴相比如何？"
4. "哪项指标能显示三个新向量朝着到 FY2030 约占收入 20% 的目标取得的进展？何时可以披露？"

**向工程师提出的问题**

1. "一次全量分类扫描相比增量扫描，对生产性能的代价是多少？采样是如何调优的？"
2. "对于 KV 缓存重新加载，把前缀放在 FlashBlade 上与重新计算相比，p99 首 token 时间分别是多少？在什么并发水平下？"
3. "在并发提交的情况下，OpenSharing 连接器为 Iceberg 和 Delta 读取提供的一致性保证，是否与云对象存储相同？"

**好的回答听起来是什么样的。** 它们会区分集成（与某个产品的连接器）和合作关系（联合工程与联合销售）。它们引用印有合作伙伴名字的基准测试。它们把分类描述为向执行点输送的数据，而不是一个与之竞争的控制台。在经济性方面，它们会区分订阅 ARR（其中包括 Evergreen 硬件订阅）与无需 Everpure 阵列即可销售的软件。

**不要这样说**

- "Everpure 正在变成像 Databricks 那样的数据平台。"它的公开举措止步于引擎层之下，并与 Databricks 合作。
- "Data Intelligence 取代了 DSPM 工具。"它在数据发现和数据分类上有重叠，但 DSPM 供应商向安全团队销售的是态势管理和修复。
- "订阅 ARR 证明了软件战略。"ARR 包括存储即服务；数据软件的附加销售并未披露。
- "存储公司收购软件总是失败。"EMC–Greenplum 确实举步维艰，但 Portworx 和 1touch 规模更小、更相邻，且已产品化。
- "KV 缓存卸载是 Everpure 自己的标准。"接口由 NVIDIA 定义（Dynamo、CMX）；存储供应商在其框架内竞争。
- "Everpure 给出了 FY2028 $7B 的指引。"它给出的是 $7.0–7.3B 的初步展望，并表示正式的 FY2028 指引稍后发布。
- "大部分增长来自软件。"Q3 FY2027 的增长主要来自产品收入（+77%）；向上延伸的各向量尚无披露的收入。

<a id="going-deeper"></a>
## 深入阅读

- [第 24 章](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)介绍湖仓对对象存储的要求，[第 18 章](../03-ai-data-stack/ch18-embeddings-and-vector-search.md)介绍 DiskANN 和驻留闪存的向量索引。
- [第 15 章](../02-pipelines-and-governance/ch15-governance-security-privacy.md)介绍数据发现和数据分类数据管道的工作方式，[第 33 章](../04-company-deep-dives/ch33-governance-catalog-security-companies.md)介绍 DSPM 和目录供应商。
- [第 32 章](../04-company-deep-dives/ch32-ai-native-data-companies.md)介绍 VAST、Hammerspace 和 AI 原生数据公司；[第 39 章](../05-business-and-economics/ch39-ma-history.md)介绍完整的并购历史；[第 40 章](../05-business-and-economics/ch40-gtm-partnerships.md)介绍存储与平台的合作关系如何销售。
- NVIDIA 的 Dynamo KV 缓存管理器文档，了解存储必须满足的分层接口。[^dynamo-kv]

<a id="key-terms"></a>
## 关键术语

- [向上层延伸](../glossary.md#moving-up-the-stack)（Moving up the stack）— 从较低层级（如存储）扩展到其上方价值更高的软件层。
- [数据智能](../glossary.md#data-intelligence)（Data intelligence）— 发现数据、对数据分类并为其添加语义上下文，使其他工具和智能体能够使用这些数据的软件。
- [数据发现](../glossary.md#data-discovery)（Data discovery）— 跨系统查找和盘点数据。
- [数据分类](../glossary.md#data-classification)（Data classification）— 按类型和敏感度为数据打标签。
- [数据安全态势管理](../glossary.md#data-security-posture-management)（DSPM）— 将数据分类与访问权限和暴露情况结合起来、对数据风险进行排序的工具。
- [网络弹性](../glossary.md#cyber-resilience)（Cyber resilience）— 主要通过受保护的副本，检测、抵御勒索软件等攻击并从中恢复的能力。
- [湖仓一体](../glossary.md#lakehouse)（Lakehouse）— 基于对象存储上开放表格式的数据仓库级管理。
- [Apache Iceberg](../glossary.md#apache-iceberg) — 湖仓数据领域领先的开放表格式。
- [OpenSharing](../glossary.md#opensharing) — 用于就地共享表的开放协议，被 Databricks Storage Ecosystem 采用。
- [近似最近邻](../glossary.md#approximate-nearest-neighbor)（Approximate nearest neighbor）— 以少量召回率换取大幅加速的向量检索。
- [DiskANN](../glossary.md#diskann) — 基于图的 ANN 索引，旨在从 SSD 提供十亿规模的向量检索服务。
- [分层存储](../glossary.md#tiered-storage)（Tiered storage）— 根据访问频率把数据放置在内存、闪存和对象存储层。
- [KV 缓存](../glossary.md#kv-cache)（KV cache）— 存储的注意力键和值，使模型无需重新计算之前的 token。
- [KV 缓存卸载](../glossary.md#kv-cache-offload)（KV-cache offload）— 将 KV 缓存块从 GPU 显存移到 CPU 内存、本地闪存或网络存储以供复用。
- [模型上下文协议](../glossary.md#model-context-protocol)（Model Context Protocol）— 将 AI 智能体连接到工具和数据源的开放协议。
- [存内计算](../glossary.md#compute-in-memory)（Compute-in-memory）— 把处理单元放在存储器旁边，以避免数据移动。
- [渠道冲突](../glossary.md#channel-conflict)（Channel conflict）— 当供应商的产品与转售或集成该产品的合作伙伴竞争时产生的摩擦。
- [竞合](../glossary.md#coopetition)（Coopetition）— 公司之间同时合作与竞争。
- [附加率](../glossary.md#attach-rate)（Attach rate）— 同时购买附加产品的客户或交易所占比例。
- [订阅 ARR](../glossary.md#subscription-arr)（Subscription ARR）— Everpure 自行定义的、来自订阅产品的年化经常性收入。
- [软件收入占比](../glossary.md#software-mix)（Software mix）— 来自软件和订阅（而非硬件）的收入所占比例。
- [净收入留存率](../glossary.md#net-revenue-retention)（Net revenue retention）— 现有客户群当前收入与一年前相比的比率。

<a id="sources"></a>
## 资料来源

[^db-7b]: Databricks, "Databricks Surpasses $8 Billion Revenue Run-Rate, Growing >70% Year-Over-Year," https://www.databricks.com/company/newsroom/press-releases/databricks-surpasses-8-billion-revenue-run-rate-growing-70-year，发布 2026-12-16；检索 2026-12-30。公司披露，未经审计；以 $236B 估值融资 $4B，由 TPG 领投。新闻稿未说明 $236B 是投前还是投后估值。据此得出的倍数为本书计算。此前的新闻稿：https://www.databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales，发布 2026-08-13（>$7B，增速 >80%；投后估值 $190B）。
[^comps-peers]: AI Data Atlas 数据集 `data/public_comps.csv`，NetApp（EV/未来 12 个月收入 3.5x，基于 FY2027 指引中值）和 Rubrik（12.1x，基于 FY2027 指引中值）两行，均截至 2026-12-02，引用 https://stockanalysis.com/stocks/ntap/statistics/ 和 https://stockanalysis.com/stocks/rbrk/statistics/；检索于 2026-12-03。未来 12 个月收入采用指引作为替代（估算）。2026 年 11 月版使用的是 NetApp 5.1x（2026-10-01）和 Rubrik 16.0x（2026-10-26）。
[^ep-wwt]: World Wide Technology（转载 Pure Storage 新闻稿）, "Pure Storage rebrands to Everpure and announces intent to acquire 1touch," https://www.wwt.com/news/pure-storage-rebrands-to-everpure-and-announces-intent-to-acquire-1touch，发布于 2026-02-23；检索于 2026-11-01。
[^ep-ticker]: Everpure press release, "Everpure to change ticker symbol," https://www.purestorage.com/company/newsroom/press-releases/everpure-to-change-ticker-symbol.html，发布于 2026-04-07（2026-04-17 生效）；Nasdaq，2026-04-07；检索于 2026-11-01（来自 `meta/research-briefing.md`）。
[^ep-fam]: Everpure 新闻稿, "Everpure's Expanding Business Model Fuels New Long-Term Outlook," https://www.everpuredata.com/company/newsroom/press-releases/expanding-business-model-fuels-new-long-term-outlook.html（转载于 https://finviz.com/news/394973/everpures-expanding-business-model-fuels-new-long-term-outlook），发布于 2026-09-23；Motley Fool, "Everpure (P) Q3 2027 Earnings Call Transcript," https://www.fool.com/earnings/call-transcripts/2026/11/19/everpure-p-q3-2027-earnings-call-transcript/，发布于 2026-11-19；检索于 2026-12-03。四个增长向量、三个新向量到 FY2030 约占收入 20% 的目标、FY2028 初步展望（收入 $7.0–7.3B，+39–45%；非 GAAP 营业利润 $1.7–1.9B）以及包括战略并购在内的资本配置优先事项均为公司披露；该展望并非正式指引。
[^ep-deck]: Everpure, Financial Analyst Day slide deck, https://s21.q4cdn.com/687136699/files/content_files/Financial-Analyst-Meeting-Slide-Deck.pdf（会议于 2026-09-23 举行）；检索并阅读于 2026-12-03。TAM 页：$108B（2026）→ $207B（2030E），CAGR 18%+；现代数据软件 $9B → $22B（CAGR 26%+）；核心与核心 AI $51B → $79B；超大规模解决方案 $44B → $97B；规模化 AI $5B → $9B。演示材料注释：全球不含中国，CY2026 和 CY2030，产品收入口径，Everpure 估算。长期模型页：FY28E 收入增长 39–45%，非 GAAP 营业利润率 24–26%；到 FY30 新收入约占总收入 20%；ARR 三年 CAGR >20%；RPO 三年 CAGR >25%（公司披露的目标）。较早的二手报道：NAND Research, https://nand-research.com/everpure-investor-day-pures-four-vector-push-beyond-enterprise-storage/，2026-09。
[^s3tables]: AWS News Blog, "New Amazon S3 Tables: Storage optimized for analytics workloads," https://aws.amazon.com/blogs/aws/new-amazon-s3-tables-storage-optimized-for-analytics-workloads/，发布于 2024-12-03；检索于 2026-11-01。
[^s3-vectors]: AWS News Blog, "Top announcements of AWS re:Invent 2025," https://aws.amazon.com/blogs/aws/top-announcements-of-aws-reinvent-2025，发布于 2025-12；Blocks & Files, "AWS piles on S3 upgrades from vector search to 50 TB objects," https://www.blocksandfiles.com/ai-ml/2025/12/03/aws-piles-on-s3-upgrades-from-vector-search-to-50-tb-objects/1704690，发布于 2025-12-03；检索于 2026-11-01。
[^dremio-pure]: Dremio 合作伙伴页面, https://www.dremio.com/partners/pure-storage/，无日期；Pure Storage/Dremio solution brief, https://dremio.com/wp-content/uploads/2024/10/Dremio-Pure-Storage-Solutions-Brief-1.pdf，发布于 2024-10；检索于 2026-11-01（来自 `meta/research-briefing.md`）。
[^starburst-ep]: Everpure 合作伙伴页面, "Starburst," https://www.everpuredata.com/la/partners/technology-alliance-partners/starburst.html，无日期；检索于 2026-11-01（来自 `meta/research-briefing.md`）。
[^sap-dremio]: Dremio newsroom, "SAP to Acquire Dremio…," https://www.dremio.com/newsroom/sap-to-acquire-dremio-to-unify-sap-and-non-sap-data-to-power-agentic-ai/，发布于 2026-05-04；CIO.com, https://www.cio.com/article/4166881/sap-to-acquire-data-lakehouse-vendor-dremio.html，2026-05；检索于 2026-11-01。交易条款未披露；据 `meta/research-briefing.md`，约于 2026 年 7 月完成。
[^storage-eco]: Databricks blog, "Announcing the Databricks Storage Ecosystem: Governing the Enterprise Data Estate Wherever It Lives," https://www.databricks.com/blog/announcing-databricks-storage-ecosystem-governing-enterprise-data-estate-wherever-it-lives，发布于 2026-06-10；StorageNewsletter, https://www.storagenewsletter.com/2026/06/24/announcing-the-databricks-storage-ecosystem-governing-the-enterprise-data-estate-wherever-it-lives/，2026-06-24；检索于 2026-11-01。
[^everpure-os]: Everpure blog, "Everpure OpenSharing Connector," https://blog.everpuredata.com/products/everpure-opensharing-connector/，发布于 2026-06；检索于 2026-11-01（同第 25 章所引）。厂商声明；自 2026-06-09 起处于私有预览。2026-12-03 的检索中未发现 GA 公告；Databricks 的 Storage Ecosystem 公告将 MinIO（而非 Everpure）列为 GA。
[^sf-s3compat]: Snowflake 文档, "Work with Amazon S3-compatible storage," https://docs.snowflake.com/en/user-guide/data-load-s3-compatible-storage，持续更新文档；检索于 2026-11-01（同第 40 章所引）。厂商名单为厂商自报的测试结果，并非 Snowflake 认证。
[^pure-sf]: Blocks & Files, "Pure gets FlashBlade up close and cloud-adjacent co-lo personal with Snowflake," https://blocksandfiles.com/2022/05/11/pure-gets-flashblade-up-close-and-cloud-adjacent-co-lo-personal-with-snowflake/，发布于 2022-05-11；Snowflake blog, "Now in Private Preview: Using On-Premises Data in Place with Snowflake," https://www.snowflake.com/en/blog/external-tables-on-prem/，2022-06；检索于 2026-11-01（同第 40 章所引）。
[^diskann]: S. Jayaram Subramanya, Devvrit, R. Kadekodi, R. Krishnaswamy, H. V. Simhadri, "DiskANN: Fast Accurate Billion-point Nearest Neighbor Search on a Single Node," NeurIPS 2019, https://papers.nips.cc/paper/2019/hash/09853c7fb1d3f8ee67a61b6bf4a7f8e6-Abstract.html，发布于 2019-12；检索于 2026-11-01。作者的基准测试。
[^milvus26]: Zilliz, "Milvus 2.6: Built for Scale, Designed to Reduce Costs," https://zilliz.com/news/milvus-2-6-built-for-scale-designed-to-reduce-costs，发布于 2025-06-12；BigDATAwire, "Zilliz Releases Milvus 2.6 with Tiered Storage and Int8 Compression to Cut Vector Search Costs," https://www.bigdatawire.com/this-just-in/zilliz-releases-milvus-2-6-with-tiered-storage-and-int8-compression-to-cut-vector-search-costs，发布于 2025-06；检索于 2026-11-01。存储合作伙伴名单（Cohesity、Pure Storage、MinIO、NetApp）依据该报道。
[^ep-ds]: Everpure via PR Newswire, "Everpure Unveils Data-Primacy Architecture for the AI Era," https://www.prnewswire.com/news-releases/everpure-unveils-data-primacy-architecture-for-the-ai-era-302803097.html，发布于 2026-06-17；Everpure newsroom, "Everpure Announces Data Stream," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-data-stream.html，发布于 2026-06-17；SiliconANGLE, https://siliconangle.com/2026/06/17/everpure-accelerates-ai-workloads-data-stream-unveils-data-primacy-architectural-vision/，2026-06-17；检索于 2026-11-01。
[^aidp]: StorageNewsletter, "NVIDIA GTC 2025: Pure Storage Integrates NVIDIA AI Data Platform into FlashBlade," https://www.storagenewsletter.com/2025/03/19/nvidia-gtc-2025-pure-storage-integrates-nvidia-ai-data-platform-into-flashblade/，发布于 2025-03-19；检索于 2026-11-01。
[^kv-math]: 作者估算（非厂商数据）：每 token 的 KV 字节数 = 2（K 和 V）× 80 层 × 8 个 KV 头 × 128 头维度 × 2 字节（FP16）≈ 327,680 字节 ≈ 0.33 MB，采用公开的 Llama-3-70B 类分组查询注意力维度；× 1,000,000 token ≈ 328 GB。与第 19 章的估算一致。计算于 2026-11-01。
[^dynamo-kv]: NVIDIA, "Dynamo Distributed KV Cache Manager," https://docs.nvidia.com/dynamo/latest/architecture/kv_cache_manager.html，持续更新文档；检索于 2026-11-01。
[^nvidia-cmx]: NVIDIA, "CMX context memory storage platform," https://www.nvidia.com/en-us/data-center/ai-storage/cmx/，持续更新文档；Blocks & Files, "Nvidia standardizes GPU cluster KV cache offload to NVMe SSDs," https://blocksandfiles.com/2026/01/06/nvidia-standardizes-gpu-cluster-kv-cache-offload-to-nvme-ssds/，发布于 2026-01-06；检索于 2026-11-01。合作伙伴名单依据行业报道。
[^ep-kva]: Everpure blog, "Pure KVA integrates NVIDIA Dynamo for scalable, low-latency LLM inference," https://blog.everpuredata.com/news-events/pure-kva-integrates-nvidia-dynamo-for-scalable-low-latency-llm-inference/，以及 "Everpure KVA Meets FlashBlade//EXA," https://blog.everpuredata.com/purely-technical/everpure-kva-meets-flashblade-exa-enterprise-kv-caching-at-neocloud-scale/，发布于 2025–2026；检索于 2026-11-01（同第 19 章所引）。厂商声明。PureKVA 于 2026 年 10 月在 FlashBlade 上提供，为公司披露，见 Everpure 2026-09-30 的数据管理新闻稿（列于本章资料来源）。
[^ep-cw]: Computer Weekly, "Everpure aims to bridge AI data gap with Universal Data Intelligence," https://www.computerweekly.com/news/366644438/Everpure-aims-to-bridge-AI-data-gap-with-Universal-Data-Intelligence，发布于 2026-06；检索于 2026-11-01。
[^ep-tz]: Techzine, "Stop vectorizing garbage: inside Everpure's smart AI data pipeline," https://www.techzine.eu/blogs/infrastructure/144105/stop-vectorizing-garbage-inside-everpures-smart-ai-data-pipeline/，发布于 2026-06；检索于 2026-11-01。连接器名单是集成清单，并非已宣布的合作关系。
[^ep-oct]: HPCwire/AIwire, "Everpure enhances Data Intelligence to bolster customer AI projects," https://www.hpcwire.com/aiwire/2026/10/07/verpure-enhances-data-intelligence-to-bolster-customer-ai-projects/，发布于 2026-10-07；检索于 2026-11-01（行业媒体）。
[^dspm-tuckins]: Rubrik，2025 财年 Form 10-K（截至 2025-01-31），https://www.sec.gov/Archives/edgar/data/1943896/000194389625000012/rbrk-20250131.htm，提交于 2025-03-20（Laminar：2023 年 8 月收购，收购对价 $104.9M，其中现金 $90.8M，其余为股票；另有 $23.8M 被预留，作为服务成本计入费用；GAAP）；TechCrunch, https://techcrunch.com/2023/08/08/rubrik-laminar-cloud-security/，发布于 2023-08-08（宣布）；检索于 2026-12-30。
[^securiti]: Veeam via Business Wire, "Veeam Completes Acquisition of Securiti AI to Create the Industry's First Trusted Data Platform for Accelerating Safe AI at Scale," https://www.businesswire.com/news/home/20251211040418/en/Veeam-Completes-Acquisition-of-Securiti-AI-to-Create-the-Industrys-First-Trusted-Data-Platform-for-Accelerating-Safe-AI-at-Scale，发布于 2025-12-11；检索于 2026-11-01。已披露 $1.725B；据 `data/staging/ch39-ma_deals.csv`，于 2025-10-21 宣布。
[^ep-cp]: Blocks & Files, "Everpure extends data and control planes for agentic AI," https://www.blocksandfiles.com/data-management/2026/06/17/everpure-extends-data-and-control-planes-for-agentic-ai/5257407，发布于 2026-06-17；TechTarget, "7 highlights from Pure Accelerate 2026," https://www.techtarget.com/it-infrastructure/opinion/7-highlights-from-Pure-Accelerate-2026，发布于 2026-06；检索于 2026-11-01。
[^tk-bridge]: Samsung, "Samsung Develops Industry's First High Bandwidth Memory with AI Processing Power," https://news.samsung.com/global/samsung-develops-industrys-first-high-bandwidth-memory-with-ai-processing-power，发布于 2021-02-17；SK hynix, "SK hynix Develops PIM, Next-Generation AI Accelerator"（GDDR6-AiM），https://news.skhynix.com/sk-hynix-develops-pim-next-generation-ai-accelerator/，发布于 2022-02-16；Arm, "Driving the Custom Silicon Revolution with Arm Neoverse Compute Subsystems," https://newsroom.arm.com/news/arm-neoverse-subsystems，发布于 2023-08-28；Arm, "Arm expands compute platform to silicon products in historic company first," https://newsroom.arm.com/news/arm-agi-cpu-launch，发布于 2026-03-24；检索于 2026-12-30。关于采用缓慢以及与被授权方冲突的看法为作者观点。
[^dell-aidp]: ITPro, "Dell Technologies just announced a major data platform overhaul – here's what customers can expect," https://itpro.com/infrastructure/dell-technologies-touts-major-data-platform-overhaul-with-nvidia-elastic-and-starburst-collaborations，发布于 2025-10；SiliconANGLE, https://siliconangle.com/2025/10/22/dell-unveils-ai-platform-unlock-enterprise-data-ai-era-dellaidataplatform/，发布于 2025-10-22；Blocks & Files, https://www.blocksandfiles.com/ai-ml/2025/10/22/dell-expands-ai-data-platform-with-search-analytics/1607930，发布于 2025-10-22；检索于 2026-11-01。Data Analytics Engine 的 MCP 服务器计划于 Feb 2026 推出，Data Search Engine 计划于 1H 2026 推出（发布时的厂商声明）。
[^ep-10q]: Everpure, Inc., Form 10-Q for the quarter ended 2026-05-03, SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0001474432/000147443226000061/pstg-20260503.htm，发布于 2026-06；Cleary Gottlieb, "Everpure Completes Acquisition of 1touch," https://www.clearygottlieb.com/news-and-insights/news-listing/everpure-completes-acquisition-of-1touch，发布于 2026-05-11；检索于 2026-11-01。所述现金对价为 $125.0M，可能根据调整和托管安排变动；2026-05-07 完成。
[^tk-vast]: VAST Data 新闻稿："VAST Data Unveils the VAST Data Platform," https://www.vastdata.com/press-releases/vast-unveils-vast-data-platform，发布于 2023-08-01（DataBase 发布时即可用；DataEngine 承诺于 2024 年推出）；"VAST Data Unveils the Operating System for the Thinking Machine," https://www.vastdata.com/press-releases/vast-data-unveils-ai-os-for-thinking-machines，发布于 2025-05-21；VAST DataEngine 产品页，https://www.vastdata.com/platform/dataengine，动态页面；检索于 2026-12-30。
[^vast-ie]: VAST Data, "VAST Data Unveils VAST InsightEngine with NVIDIA," press release, https://www.vastdata.com/press-releases/vast-data-unveils-vast-insightengine-with-nvidia，发布于 2024-10-01；检索于 2026-11-01。
[^vast-f]: AI Data Atlas 数据集 `data/private_funding.csv`，VAST Data F 轮一行（以 $30B 投后估值融资 $1B，公司披露，约一半为老股转让），引用 Quartz, https://qz.com/nvidia-vast-data-series-f-billion-valuation-042226，发布于 2026-04-22；检索于 2026-11-01。
[^netapp-aide]: Blocks & Files, "NetApp disaggregates ONTAP storage and provides an AI Data Engine," https://blocksandfiles.com/2025/10/14/netapp-disaggregates-ontap-storage-and-provides-an-ai-data-engine/，发布于 2025-10-14；TechTarget, https://www.techtarget.com/searchstorage/news/366632757/NetApp-adds-AI-Data-Engine-expands-Nvidia-partnership，2025-10；检索于 2026-11-01。
[^datapelago]: NetApp press release, "NetApp Acquires DataPelago, Making Data AI-Ready at the Infrastructure Layer," https://www.netapp.com/en/newsroom/press-releases/news-rel-20260716-210092/，发布于 2026-07-16；检索于 2026-11-01。交易条款未披露。
[^tk-weka-ddn]: WEKA, "WEKA Introduces NeuralMesh," https://www.weka.io/company/weka-newsroom/press-releases/weka-introduces-neuralmesh/，发布于 2025-06-18；DDN Infinia 产品页，https://www.ddn.com/products/infinia/，动态页面；DDN, "DDN Unveils Infinia 2.4 at RAISE," https://www.ddn.com/press-releases/ddn-unveils-infinia-2-4-at-raise-establishing-the-foundation-layer-for-production-ai-inference-economics-and-sovereign-ai-factories/，发布于 2026-07-07；检索于 2026-12-30。供应商说法。
[^hammerspace-b]: NAND Research, "Research note: Hammerspace $100M Series B to accelerate AI infrastructure growth," https://nand-research.com/research-note-hammerspace-100m-series-b-to-accelerate-ai-infrastructure-growth/，发布于 2025-04；检索于 2026-11-01。估值"超过 $500M"，公司披露。
[^tk-hammerspace]: Hammerspace 产品页（跨现有 NAS、对象和云存储的全局命名空间；自动化数据放置；支持 pNFS、NFS、SMB 和 S3 访问；Data Intelligence），https://hammerspace.com/software/，动态页面；Futurum Group, "Hammerspace Unveils Hyperscale NAS Addressing the AI/HPC Workloads," https://futurumgroup.com/insights/hammerspace-unveils-hyperscale-nas-addressing-the-ai-hpc-workloads/，发布于 2024-02-22（在现有 NAS 之上使用 pNFS Flex Files 和标准 Linux 客户端）；检索于 2026-12-30。
[^cohesity]: Cohesity 关于完成与 Veritas 数据保护业务合并的新闻稿, https://www.cohesity.com/press/，发布于 2024-12-10；检索于 2026-11-01（依据 `data/ma_deals.csv`；合并后公司估值 >$7B，并非交易价格）。
[^tk-backup-ai]: Rubrik, "Rubrik Unlocks AI on Unstructured Data"（Annapurna），https://www.rubrik.com/company/newsroom/press-releases/26/rubrik-unlocks-unstructured-data，发布于 2026-06-09；SiliconANGLE（Annapurna 首次发布，基于 Amazon Bedrock），https://siliconangle.com/2024/12/03/rubrik-expands-cybersecurity-ai-solutions-new-aws-amazon-bedrock-capabilities/，发布于 2024-12-03；Cohesity, "Cohesity Gaia is available now," https://www.cohesity.com/blogs/cohesity-gaia-is-available-now/，发布于 2024-03-15；Cohesity Maestro 新闻稿（Gaia 支持 MCP），https://www.cohesity.com/newsroom/press/cohesity-maestro-data-protection-recovery-and-security-intelligence/，发布于 2026-06-16；Cohesity–Cyera DSPM 新闻稿，https://www.cohesity.com/newsroom/press/cohesity-expands-data-security-portfolio-with-cyera-dspm/，发布于 2026-03-10；检索于 2026-12-30。供应商说法。
[^ep-edc]: Blocks & Files, "Pure Storage Enterprise Data Cloud," https://blocksandfiles.com/2025/06/18/pure-storage-enterprise-data-cloud/，发布于 2025-06-18；IT Brief UK, "Pure Storage unveils Enterprise Data Cloud…," https://itbrief.co.uk/story/pure-storage-unveils-enterprise-data-cloud-flash-upgrades，2025-06；检索于 2026-11-01。
[^ma-csv]: AI Data Atlas 数据集 `data/ma_deals.csv`，包括 EMC–Greenplum（2010-07-06）、Hitachi Data Systems–Pentaho（2015-02-10）、HPE–MapR（2019-08-05）、Pure Storage–Portworx（2020-09-16 宣布；据 Pure Storage 公告约 $370M 现金；为 2025 年前确定的公开记录，审阅者已核定，2026-11-01）、Rubrik–Laminar、Databricks–Tabular（约 $2B，媒体报道，TechCrunch 2024-08）和 SAP–Dremio 各行；各行来源列于 CSV 中（例如 EMC 新闻稿 https://corporate.delltechnologies.com/en-us/newsroom/announcements/2010/07/20100706-01.htm）；检索于 2026-11-01。
[^varonis-8k]: Varonis Systems, Inc., Form 8-K Exhibit 99.1, SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0001361113/000121390026109901/ea030861001ex99-1.htm，发布于 2026-10-15；检索于 2026-11-01。每股 $49.75 现金；签约时预计 1H 2027 完成。
[^ep-q2]: Everpure, "Everpure Announces Second Quarter Fiscal 2027 Financial Results," https://investor.everpuredata.com/news-and-events/press-releases/press-release-details/2026/Everpure-Announces-Second-Quarter-Fiscal-2027-Financial-Results/default.aspx，发布于 2026-08-26；检索于 2026-11-01（数值依据 `data/company_financials.csv`）。Q2 FY2027 = May–Aug 2 2026。产品毛利率 66.2%，处于公司 65–70% 长期区间的低端（据 `meta/verified-facts.md` 第 20 项）。订阅服务占比（约 42%）为我们的估算：$499M ÷ 约 $1.19B。
[^ep-q4]: Everpure, Q4 FY2026 earnings press release (8-K Ex. 99.1), https://www.sec.gov/Archives/edgar/data/1474432/000147443226000015/pstg-ex991q4fy2026.htm，发布于 2026-02-25；检索于 2026-11-01。FY2026 收入 >$3.6B（+16%），订阅 ARR $1.924B，RPO $3.7B，FCF $616M（非 GAAP）；Q4 订阅服务 $440M，占约 $1.1B 收入的约 40%（我们的估算）。
[^ep-comps]: AI Data Atlas 数据集 `data/public_comps.csv`，Everpure 一行：市值 $37.19B，EV $36.31B，未来 12 个月收入 $5.205B（FY2027 指引中值），EV/未来 12 个月收入约 7.0x，截至 2026-12-02，来自 https://stockanalysis.com/stocks/p/statistics/；检索于 2026-12-03。上一版：$43.79B、$43.01B、约 8.5x，截至 2026-10-01。1touch 比率：$125.0M ÷ $37.19B ≈ 0.3%（估算）。
[^ep-q3]: Everpure, Form 8-K Ex. 99.1, "Everpure Announces Third Quarter Fiscal 2027 Financial Results," https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm，发布于 2026-11-18；检索于 2026-12-03（据 `meta/verified-facts.md` 第 25 项及 `meta/refresh-2026-12/r1-public-findings.md`）。Q3 FY2027 = 截至 2026-11-01 的季度。收入 $1,459.8M（+51%），产品 $947.8M（+77%），订阅服务 $512.0M（+19%），均为 GAAP；订阅 ARR $2.2B（公司披露的 KPI）；RPO $4.2B（+44%）；毛利率 GAAP 68.0% / 非 GAAP 69.2%（非 GAAP 产品毛利率 67.3%）；非 GAAP 营业利润 $345.0M（23.6%）；FCF $264.8M（非 GAAP）；FY2027 指引为收入 $5.20–5.21B、非 GAAP 营业利润 $1.08–1.09B；已拿下第二家前五大超大规模云厂商的设计订单；MLPerf Storage v3.0 排名为公司披露。2027 年年中的出货时间来自电话会议（媒体报道的文字记录）。订阅占比 ≈ $512.0M ÷ $1,459.8M ≈ 35%（估算）。
[^ep-dm]: Everpure 新闻稿, "Everpure Announces New Data Management Capabilities for Production AI at Scale," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-new-data-management-capabilities-for-production-ai.html（另见 PR Newswire, https://www.prnewswire.com/news-releases/everpure-announces-new-data-management-capabilities-for-production-ai-at-scale-302893569.html），发布于 2026-09-30；检索于 2026-12-03（经由 `meta/refresh-2026-12/r4-product-findings.md`）。2026 年 10 月提供以及"最多 20 倍"的首 token 时间（TTFT）数字均为公司披露的厂商声明。
[^s3t-2026]: AWS What's New, "Amazon S3 Tables now support writing rows directly into Apache Iceberg tables at up to 80% lower cost," https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/，发布于 2026-11-29；AWS What's New，托管的 Hive 到 Iceberg 迁移, https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-managed-migration-hive-to-iceberg/，发布于 2026-11-04；AWS What's New，Iceberg V3 数据类型, https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-s3-tables-iceberg-v3-data-types/，发布于 2026-09-30；检索于 2026-12-03。成本说法为 AWS 所称。
[^athena-duckdb]: Amazon, "2026 AWS re:Invent News Briefing," https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates，发布于 2026-11-30（持续更新）；GeekWire, https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/，发布于 2026-12-01；检索于 2026-12-03。公开预览。
[^netapp-peak]: NetApp 新闻稿, https://www.netapp.com/newsroom/press-releases/news-rel-20260925-520072/，发布于 2026-09-25；HPCwire/BigDATAwire, "NetApp Completes Acquisition of PEAK:AIO," https://www.hpcwire.com/bigdatawire/this-just-in/netapp-completes-acquisition-of-peakaio/，发布于 2026-11-02；检索于 2026-12-03。条款未披露。
[^netapp-q2]: NetApp, Form 8-K Ex. 99.1（Q2 FY2027 业绩，截至 2026-10-30 的季度）, https://www.sec.gov/Archives/edgar/data/0001002047/000119312526483686/ntap-ex99_1.htm，发布于 2026-12-01；检索于 2026-12-03。收入 $2.30B（+35%，GAAP）；面向 GPU 密集型 AI 基础设施服务商推出 NetApp Novus（公司披露）。
[^varonis-proxy]: Varonis Systems, 最终委托书（DEFM14A）, https://www.sec.gov/Archives/edgar/data/1361113/000121390026120640/ea0310652-03.htm，发布于 2026-11-16；检索于 2026-12-03。特别股东大会定于 2026-12-22。2026-12-28 完成：Proofpoint 新闻稿，https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-completes-acquisition-varonis，发布 2026-12-28；股东于 2026-12-22 批准：Varonis Form 8-K，https://www.sec.gov/Archives/edgar/data/1361113/000121390026131948/ea0316198-8k_varonis.htm；检索 2026-12-30。
[^sap-h1]: SAP SE, Half-Year Report 2026, Form 6-K Ex. 99.2, https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm，发布于 2026-07-23；检索于 2026-12-03。Dremio 现金对价 ≈ €0.5B（IFRS，初步）；按 ECB 汇率 1.1770（2026-05-07）折合约 ≈ $590M，为估算。
[^crwd-zs]: CrowdStrike 与 Zscaler 联合新闻稿, Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001535527/000110465926130785/tm2630454d1_ex99-1.htm，发布于 2026-11-23；检索于 2026-12-03（据 `meta/verified-facts.md` 第 23 项）。全股票交易；按 CrowdStrike 2026-11-20 收盘价计企业价值约 $43.9B；待完成。
