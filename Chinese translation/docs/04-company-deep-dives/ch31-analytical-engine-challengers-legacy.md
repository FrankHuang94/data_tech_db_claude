# 31. 分析引擎挑战者与传统平台
> **状态：** 上市与非上市公司混合 · **总部：** 各不相同（见概览表）· **成立：** 各不相同（见概览表）· **最新估值/市值：** ClickHouse 投后估值 $15B（媒体报道，2026 年 1 月）；Palantir 市值 $443B、Teradata 市值 $3.24B（2026-12-02）· **最后核实：** 2026-12-03

<a id="tldr"></a>
## 要点速览（TL;DR）

- **两个阵营，一场战争。** 开源与云端挑战者（ClickHouse、DuckDB 与 MotherDuck、Trino 与 Starburst、Dremio、Firebolt，以及 Druid 和 Pinot 的商业厂商）凭借性价比攻击特定工作负载。传统厂商（Teradata、Cloudera、SAP、IBM，以及现归 Rocket Software 所有的 Vertica）则依靠长期合同守住庞大的存量客户群。两个阵营都受到 Databricks、Snowflake 和超大规模云厂商的挤压（[第 25 章](ch25-databricks.md)、[第 26 章](ch26-snowflake.md)、[第 28 章](ch28-hyperscaler-data-platforms.md)）。
- **ClickHouse 是突围而出的挑战者。** 它在 2026 年 1 月以 **$15B** 估值融资 $400M（媒体报道），是 2025 年 5 月估值的 2.4 倍；公司称在 2026 年 5 月已突破 **$250M 年度经常性收入（ARR），客户超过 4,000 家**（公司披露）。可观测性和 AI 智能体遥测是其增长引擎。2026 年 11 月，它还收购了 **Xata**，使自家的 Managed Postgres 正式可用（GA），并与 AWS 签署了一份五年期框架协议，称将在 AWS 上投入超过 $1.5B（公司披露）。[^ch-seriesd][^ch-arr][^ch-xata][^ch-aws]
- **独立厂商正在被吸收，且大多低于其 2022 年的估值。** SAP 收购了 **Dremio**（2026-07-06 完成），据 SAP 半年报，现金对价约 **€0.5B**，约为 Dremio 2022 年 $2B 估值的 0.3 倍（我们的计算）。**MongoDB 收购了 Firebolt**（2026-11-16 完成），扣除所获约 $85M 现金后的现金对价约 $164M，而其 2022 年估值约为 $1.4B。AWS 于 2026 年 9 月完成对 **DuckLabs** 的收购，并于 2026-12-01 预览了 **Amazon Athena powered by DuckDB**；DuckDB 本身仍在 DuckDB Foundation 名下保持 MIT 许可。OpenText 以 $150M 将 **Vertica** 出售给 Rocket Software。[^sap-h1][^mdb-10q][^aws-duck][^athena-duck][^vertica-sale] Starburst 如今是最大的独立 Trino 厂商，其最近一轮有定价的融资还停留在 2022 年。
- **传统厂商便宜自有其原因。** 在 Q3 2026 收入下降 4% 之后，Teradata 的估值约为 **1.7 倍 EV/过去 12 个月收入**；而在 Q3 2026 增长 96% 之后，**Palantir** 的估值约为 **59 倍 EV/过去 12 个月收入**；若按 `data/public_comps.csv` 中的 FY2026 指引口径，约为 51 倍 EV/未来 12 个月收入（stockanalysis，2026-12-02 收盘）。Palantir Foundry 的[本体（ontology）](../glossary.md#ontology)实质上是一个带有操作型回写能力的语义层，被当作 AI 操作系统卖给高管。[^comps-tdc][^comps-pltr]
- **Everpure 视角。** 本地部署的湖仓一体（lakehouse）引擎（Starburst、Dremio、Cloudera、自管 ClickHouse）是本地 S3 对象存储天然的软件合作伙伴。Everpure 已公开发布与 Dremio 和 Starburst 合作的 FlashBlade 参考方案。Dremio 并入 SAP，改变了这项合作中坐在谈判桌对面的人；而 Dell 已经在自家的 AI Data Platform 中嵌入了 Starburst。[^dremio-pure][^starburst-ep][^dell-starburst]

<a id="snapshot-table"></a>
## 概览表

| 公司 | 状态 / 所有者 | 总部 / 成立 | 负责人（公开记录） | 规模指标 | 最新估值或市值 | 主要投资方 / 所有者 |
|---|---|---|---|---|---|---|
| ClickHouse | 非上市；收购了 Xata（2026-11-09） | 从 Yandex 分拆；2021 年 9 月注册成立[^ch-inc] | Aaron Katz（CEO）† | ARR >$250M，客户 >4,000 家（2026 年 5 月，公司披露）[^ch-arr] | 投后估值 $15B（2026 年 1 月，媒体报道；未发现之后有定价融资）[^ch-seriesd] | Dragoneer（D 轮）、Khosla（C 轮）、Index、Benchmark[^ch-seriesc][^ch-inc] |
| DuckDB / DuckLabs | MIT 项目；DuckLabs 已并入 AWS（2026 年 9 月起） | Amsterdam；2018 年起源于 CWI 研究，Labs 于 2021 年分拆[^duck-history] | Hannes Mühleisen、Mark Raasveldt（创始人） | 员工 >30 人（2026 年）；duckdb.org 月独立访客 >8M（公司披露）[^duck-history][^duck-40k] | 条款未披露[^aws-duck] | AWS（收购方）；知识产权由 DuckDB Foundation 持有 |
| MotherDuck | 非上市 | Seattle；2022 年† | Jordan Tigani（CEO）† | 未披露 | 投后估值约 $400M（2023 年 9 月，媒体报道）[^motherduck] | Felicis、a16z |
| Starburst | 非上市 | Boston；2017 年† | Justin Borgman（CEO）† | 未披露 | D 轮 $250M，估值约 $3.35B（2022 年 2 月，媒体报道）[^starburst-d] | Alkeon（D 轮领投） |
| Dremio | 已被 SAP 收购（2026-07-06 完成） | Santa Clara；2015 年† | 已整合进 SAP Business Data Cloud | 未披露 | 现金对价约 €0.5B（SAP 半年报；约 $590M，估算）；最近一次非上市估值 $2B（E 轮，2022 年 1 月，公司披露）[^sap-h1][^dremio-e] | SAP（所有者） |
| Firebolt | 已被 MongoDB 收购（2026-11-16 完成） | Tel Aviv / 美国；2019 年† | Benjamin Wagner（出售时的 CEO；联合创始人 Eldad Farkash 于 2025 年卸任）† | 未披露 | 扣除所获约 $85M 现金后现金对价约 $164M（MongoDB 10-Q）；最近一次非上市估值约 $1.4B（C 轮，2022 年 1 月，媒体报道）[^mdb-10q][^firebolt] | MongoDB（所有者） |
| Teradata（TDC） | 上市，NYSE | San Diego；1979 年† | Steve McMillan（CEO）† | 过去 12 个月收入约 $1.67B（GAAP）；总 ARR $1.512B，云 ARR $700M（Q3 2026，公司披露）[^tdc-q3] | 市值 $3.24B，EV $2.90B（2026-12-02）[^comps-tdc] | 公众流通股 |
| Cloudera | 非上市（自 2021 年起由 KKR、CD&R 持有） | Santa Clara；2008 年† | Charles Sansbury（CEO）† | 私有化后无经审计数据 | 私有化股权价值 $5.3B（2021 年）[^ma-cloudera] | KKR、Clayton Dubilier & Rice |
| Palantir（PLTR） | 上市，Nasdaq | Florida 州 Aventura（2026 年初之前为 Denver）；2003 年† | Alex Karp（CEO）† | Q3 2026 收入 $2.31B，+96%（GAAP）；过去 12 个月约 $7.29B[^pltr-q3][^comps-pltr] | 市值 $443B，EV $433B（2026-12-02）[^comps-pltr] | 公众流通股 |
| SAP（SAP） | 上市，NYSE / Xetra | Walldorf；1972 年† | Christian Klein（CEO）† | Q3 2026 收入 €10.27B，云业务 +26%（IFRS）[^comps-sap] | 市值 $237B（2026-12-02）[^comps-sap] | 公众流通股 |
| IBM（IBM） | 上市，NYSE | Armonk；1911 年† | Arvind Krishna（CEO）† | Q3 2026 收入 $17.1B；Data 业务 +19%，含 Confluent（GAAP）[^comps-ibm] | 市值 $239B（2026-12-02）[^comps-ibm] | 公众流通股 |
| Vertica | 自 2026-05-11 起归 Rocket Software（Bain Capital 旗下投资组合公司）所有 | Massachusetts；2005 年（以 Vertica Systems 之名） | 不适用（隶属 Rocket） | 在 OpenText FY2025（截至 2025 年 6 月）中收入约 $80M（公司披露）[^vertica-sale] | 现金出售价格 $150M（2026-02-02 宣布）[^vertica-sale] | Rocket Software |

*图 31.1 — 概览。标有 † 的单元格（总部、成立年份、CEO）属于背景事实；CEO 以及 Palantir 的新总部已于 2026-12-30 复核。[^ceo-check] 其余内容均有脚注。挑战者几乎不披露任何经审计数据，只有 ClickHouse 公布了近期的 ARR 下限。其中三行（Dremio、Firebolt、Vertica）如今已有披露的退出价格，且三者都远低于此前的非上市或上市估值。上市传统厂商的价值跨越两个数量级，这更多反映的是增长预期，而非存量客户规模。*

<a id="origin-story-and-strategic-arc"></a>
## 起源与战略演进

本章涉及的公司来自三波浪潮。每一波都始于某家大型互联网公司或研究实验室为自身需求打造的引擎，又都以传统厂商收购幸存者告终。

**第一波：MPP 一体机（1980 年代–2011 年）。** Teradata 以软硬件一体机的形式，向银行、零售商和电信运营商销售无共享（shared-nothing）的[大规模并行处理（massively parallel processing）](../glossary.md#massively-parallel-processing)数据仓库。2000 年代的列式存储和一体机初创公司大多在大约一年之内相继出售：SAP 收购 Sybase（$5.8B，2010 年），IBM 收购 Netezza（$1.7B，2010 年），HP 收购 Vertica（2011 年），Teradata 收购 Aster Data 的剩余股权（$263M，2011 年）。[^ma-sybase][^ma-netezza][^ma-vertica][^ma-aster] [第 5 章](../01-data-systems-foundations/ch05-analytical-engines.md)解释了这些引擎所开创的列式存储与向量化执行，本章不再赘述。

**第二波：Hadoop 与 SQL-on-Hadoop（2008–2021 年）。** Cloudera（2008 年成立）和 Hortonworks 将 Apache Hadoop 商业化。Facebook 工程师在 2012 年创建了 **Presto**，用于在公司的 Hadoop 数据仓库上运行交互式 SQL，并于 2013 年以 Apache License 发布。[^trino-rename][^presto-psf] Teradata 的应对是收购 SQL-on-Hadoop 团队（Hadapt，2014 年）和一家 Hadoop 咨询公司（Think Big，2014 年）。[^ma-hadapt][^ma-thinkbig] Hadoop 发行商始终没能及时建成云服务。Cloudera 与 Hortonworks 以全股票方式合并，合并估值 $5.2B（2019 年 1 月完成）；MapR 的资产在 2019 年归入 HPE；2021 年，KKR 和 CD&R 以约 $5.3B 将 Cloudera 私有化。[^ma-hortonworks][^ma-mapr][^ma-cloudera]

**第三波：面向云和笔记本电脑的开放引擎（2016–2026 年）。** 2016 年 6 月，Yandex 开源了 ClickHouse——其网站分析产品 Metrica 背后的引擎。[^ch-history] Presto 的创建者离开 Facebook，于 2019 年 1 月成立 Presto Software Foundation；在 Facebook 将 Presto 名称置于 Linux Foundation 之下注册商标后，他们于 2020 年 12 月将自己的分支更名为 **Trino**。[^trino-rename] DuckDB 于 2018 年在 CWI Amsterdam 起步，并在 SIGMOD 2019 上亮相。[^duck-history] ClickHouse, Inc. 于 2021 年 9 月注册成立并完成 $50M A 轮融资，DuckDB Labs 则于 2021 年 7 月从 CWI 分拆。[^ch-inc][^duck-history] 随后，2026 年的整合潮开启：SAP–Dremio、AWS–DuckLabs、OpenText 将 Vertica 出售给 Rocket Software，以及 11 月的 MongoDB–Firebolt。[^sap-dremio][^aws-duck][^vertica-sale][^mdb-firebolt]

Palantir 不属于这三波浪潮。它于 2003 年为情报分析而创立，为商业客户打造了 Foundry，2020 年 9 月在 NYSE 直接上市（2024 年 11 月将上市地转至 Nasdaq），并于 2023 年推出人工智能平台（AIP）。这些日期属于公认背景知识。它的"数据平台"是一个应用层构造——本体——而不是查询引擎。

```mermaid
timeline
    title 分析引擎、挑战者与传统厂商，2008 至 2026 年
    2008 : Cloudera 成立 : Hadoop 走向商业化
    2010 : SAP 收购 Sybase : IBM 收购 Netezza
    2011 : HP 收购 Vertica : Teradata 收购 Aster Data
    2012 : Presto 在 Facebook 诞生 : Druid 开源
    2013 : Presto 以 Apache License 发布
    2014 : Teradata 收购 Hadapt 与 Think Big
    2016 : Yandex 开源 ClickHouse : Apache Arrow 发布
    2017 : Starburst 成立 : Vertica 转入 Micro Focus
    2019 : Presto Software Foundation 成立 : DuckDB 0.1 亮相 SIGMOD : Cloudera 与 Hortonworks 完成合并
    2020 : PrestoSQL 更名为 Trino : Palantir 直接上市
    2021 : ClickHouse Inc 注册成立 : DuckDB Labs 分拆 : Cloudera 私有化
    2022 : MotherDuck 与 DuckDB Labs 建立合作
    2023 : Palantir 推出 AIP
    2024 : DuckDB 1.0 : ClickHouse 收购 PeerDB
    2025 : SAP Business Data Cloud 携手 Databricks : ClickHouse 估值 63.5 亿美元 : SAP 将 BigQuery 与 Snowflake 纳入 BDC
    2026 : ClickHouse 估值 150 亿美元 : Rocket 收购 Vertica : SAP 收购 Dremio : AWS 收购 DuckLabs : DuckDB 2.0 : MongoDB 收购 Firebolt : 基于 DuckDB 的 Athena 预览
```

*图 31.2 — 三波浪潮：一体机被系统厂商收购（2010–11 年），Hadoop 发行版整合并被私有化（2019–21 年），开放引擎先融风险资本、再被吸收（2026 年），同时最后一个传统引擎（Vertica）也易手。日期来自所引资料；Druid 2012 年、Starburst 2017 年和 Palantir AIP 2023 年依据公认背景知识，SAP Business Data Cloud（2025 年 2 月）由 SAP 后来的合作伙伴公告确认。[^sap-snow]*

<a id="product-and-technology"></a>
## 产品与技术

### ClickHouse

ClickHouse 是一个向量化列式存储，其核心表引擎 [MergeTree](../glossary.md#mergetree) 将每次插入写成一个已排序、不可变的"数据片段（part）"，并在后台合并这些片段。稀疏主键索引指向每 8,192 行组成的数据块，因此针对某个时间范围的查询只读取所需的数据块。这一设计源自 Yandex Metrica：该产品需要在原始事件上实现亚秒级的自定义报表，而不是依赖预聚合的多维数据集。Yandex 披露该产品的集群有 374 台服务器，存储超过 20 万亿行数据。[^ch-history][^ch-paper] 核心团队发表于 VLDB 2024 的论文是对它最好的单篇描述。[^ch-paper]

ClickHouse Cloud 运行一个名为 SharedMergeTree 的变体，它把全部表数据放在共享对象存储中，使计算副本无状态。[^ch-smt] 自管的 ClickHouse 在本地 NVMe 上依然运行良好，这也是它出现在本地可观测性技术栈中的原因。自 2024 年以来，其产品战略是补齐引擎周边的组件：Postgres 变更数据捕获（CDC）（PeerDB）、可观测性界面（HyperDX，现为 ClickStack）和 LLM 追踪（Langfuse）。[^ch-peerdb][^ch-hyperdx][^ch-langfuse] 其逻辑很简单：日志、追踪和智能体遥测都是宽表、以追加写入为主的事件表，而 ClickHouse 正是处理这类事件表最便宜的快速引擎。

2026 年 11 月，其战略从分析扩展到操作型数据库。2026-11-09，ClickHouse 在 AWS 上正式推出（GA）**ClickHouse Managed Postgres**（Google Cloud 上为私有预览），并收购了 **Xata**——一家柏林公司，其面向智能体的 Postgres 服务提供即时分支（branching）和缩容至零（scale-to-zero）；条款未披露。Xata 的功能将在"未来几个月"并入 Managed Postgres。同一天，它还推出了公开测试版的 ClickHouse Observability 和私有预览的 ClickHouse Security。[^ch-xata] 两周后，ClickHouse 将与 AWS 的关系扩展为一份五年期框架协议：ClickHouse 称将在 AWS 上的软件、服务和解决方案方面投入超过 $1.5B，AWS 的市场进入资金提高到 2024 年 12 月水平的最多四倍，且其 AWS 客户数自那时以来已增至四倍（均为公司披露；这是一份框架协议，而非披露的承诺消费额度）。[^ch-aws] 这一模式与 Databricks 和 Snowflake 走过的路相同：为应用掌握 Postgres，并让其数据与分析引擎只隔一跳。

<a id="duckdb-and-motherduck"></a>
### DuckDB 与 MotherDuck

DuckDB 是一个[进程内数据库（in-process database）](../glossary.md#in-process-database)：一个运行在 Python 笔记本、应用程序或浏览器内部的库，不需要服务器。它把向量化引擎带到分析师本来就在工作的地方。它可以直接读取 Parquet、CSV、Iceberg 和 Delta 文件，包括 S3 上的文件。[^duck-history] 其商业论点是：大多数分析查询规模都很小。MotherDuck 对 Amazon 公开的 Redshift 集群数据集进行分析后发现，只有约 0.03% 的查询扫描量超过 10 TB（厂商分析）。[^md-redshift][^redset] DuckDB 2.0（2026 年 10 月 21 日）新增了名为 Quack 的客户端-服务器协议、异步 I/O 和 VARIANT 类型。[^duck-200] 这让 DuckDB 首次走出"单进程"的框框。

其组织架构颇为特别。**DuckDB Foundation** 拥有知识产权，并使其保持 MIT 许可。**DuckLabs**（2026 年由 DuckDB Labs 更名）雇用核心工程师。**MotherDuck** 运营托管云服务，并根据 2022 年 11 月宣布的合作关系向 DuckLabs 采购工程服务。[^duck-history] DuckLake 是该团队推出的表格式，把湖的元数据保存在 SQL 数据库中，已于 2026 年 4 月发布 1.0 版（[第 7 章](../01-data-systems-foundations/ch07-open-table-formats.md)）。[^duck-history]

2026 年 8 月 26 日，AWS 签署了收购 DuckLabs 的最终协议，条款未披露。团队留在 Amsterdam，DuckDB、DuckLake 和 Quack 在 Foundation 名下保持 MIT 许可，Foundation 还将设立技术咨询委员会。[^aws-duck][^duck-aws-blog] AWS 将 DuckDB 定位为对智能体友好、擅长在 S3 上原地分析数据的引擎。交易于 2026 年 9 月完成：DuckLabs 称其于当月加入 AWS，Amazon 的 Q3 2026 业绩公告也将这笔收购列为已完成，但双方均未公布具体日期。[^ducklabs-close] 到 2026 年 9–10 月，AWS 已在 Aurora PostgreSQL 中推出由 DuckDB 驱动的分析功能（据 `data/ma_deals.csv`）。[^aws-duck][^aurora-duck]

**基于 DuckDB 的 Athena。** 第一款完整的 AWS 产品在 re:Invent 上亮相。2026-12-01，AWS 在五个区域推出公开预览版 **Amazon Athena powered by DuckDB**，宣称速度最高可达 Athena 引擎 v3 的 2 倍，对扫描 100 GB 及以上的查询成本最多降低 50%（公司声称）。一款名为 **DuckDB Scales** 的分布式附加组件可将大型查询拆分到多个节点上执行，AWS 称将于 2027 年将其开源。AWS 还表示 DuckDB 将于 2027 年进入 EMR 和 Redshift；基于 DuckDB 的 Athena 目标于 2027 年 GA，AWS 建议在此之前生产环境继续使用引擎 v3。[^athena-duck] 按项目的发布日历，DuckDB 2.0.1 LTS 于 2026-11-20 随后推出。[^duck-cal] [第 23 章](../03-ai-data-stack/ch23-real-time-analytics-htap.md)介绍了技术层面的内容。

**这对 MotherDuck 意味着什么。** 看多的解读是：MotherDuck 所依赖的引擎如今由云计算领域财力最雄厚的公司出资支持，而且许可证无法被收回。看空的解读是：MotherDuck 的工程合作伙伴现在为最有可能在 S3 上推出竞争性无服务器 DuckDB 服务的超大规模云厂商工作，而随着基于 DuckDB 的 Athena 推出，AWS 如今已预览了正是这样一项服务。自 2023 年 B 轮（投后估值约 $400M，媒体报道）以来，MotherDuck 没有公开披露过有定价的融资。[^motherduck] 值得追问的是：DuckLabs 的工程合同能否在交易后延续？在失去对核心团队的优先接触后，MotherDuck 的差异化（本地加云的混合执行、共享、托管目录）是否足够？

<a id="trino-and-starburst"></a>
### Trino 与 Starburst

Trino 是一个**本身不带存储**的分布式 SQL 引擎。协调节点负责规划查询，工作节点通过连接器拉取数据：对象存储上的 Hive 和 Iceberg 表，以及关系型数据库、Kafka 等众多数据源。这使它成为[查询联邦（query federation）](../glossary.md#query-federation)的标准引擎——即用一条 SQL 语句跨系统关联数据，而无需先把数据复制进数据仓库。Starburst 由曾在 Teradata 维护 Presto 的前 Teradata 工程师创立，销售 Starburst Enterprise（自管）和 Starburst Galaxy（SaaS）。它推广"Icehouse"模式（这是它对"Trino 加对象存储上的 Iceberg"的叫法），并推出 Warp Speed，在工作节点 SSD 上缓存和索引列数据（加速效果为厂商宣称）。[^warp] Dell 的 Data Lakehouse（2024 年春季 GA）以 OEM 方式基于 Starburst 引擎构建，且这一关系仍在延续：Dell 的 AI Data Platform 以"powered by Starburst"为卖点，并在 Dell Technologies World 2026 上宣布了 GPU 加速查询和向量索引功能，目标在 2026–27 年推出（厂商声称）。[^dell-starburst] Starburst 自身则于 2026 年 5 月推出了面向智能体式 AI 的 Enterprise Intelligence Platform（分析师报道）。[^dell-starburst]Everpure 发布了基于 FlashBlade、Iceberg 和 Starburst 的"Scalable Lakehouse Analytics"参考架构。[^starburst-ep]

### Dremio

Dremio 基于 [Apache Arrow](../glossary.md#apache-arrow)（它在 2016 年参与共同创建的内存列式标准）构建了一个 Iceberg 原生的湖仓引擎。[^arrow-tlp] 它增加了类 Git 的目录（Project Nessie，以 Arctic 名义销售），后来又支持 **Apache Polaris**——一个 Iceberg REST 目录，已于 2026 年毕业成为 Apache 顶级项目。[^polaris] 它的卖点是在数据湖上提供自助式 SQL，用 reflections（物化加速结构）替代数据副本，且可部署在任何云或本地环境。正是这种本地部署能力，促使 Everpure 为混合 Iceberg 湖仓打造了 FlashBlade–Dremio 联合解决方案。[^dremio-pure] SAP 收购 Dremio，是为了在其 Business Data Cloud 内把非 SAP 数据与 SAP 数据一并查询，所宣称的目标是智能体式 AI。[^sap-dremio] SAP 半年报显示，现金对价约为 **€0.5B**（2026-07-06 完成），此外 Prior Labs 约 €0.4B、Reltio 总对价 €1,076M；SAP 预计 Dremio 和 Prior Labs 将合计摊薄 2026 年非 IFRS 营业利润超过 €100M。[^sap-h1] 在 SAP TechEd（2026 年 10 月）上，SAP 展示了成果：Business Data Cloud 的原生 Apache Iceberg 支持和基于 Apache Polaris 构建的通用目录，以及横跨 SQL Server、MongoDB、Oracle 和 Postgres 的 Dremio 查询联邦和 Dremio 的 reflections。这些湖仓能力计划于 Q1 2027 正式可用。[^sap-teched26][^sap-ga]

<a id="real-time-and-other-challengers-brief"></a>
### 实时及其他挑战者（简述）

- **Firebolt** 于 2020 年推出，是一款基于稀疏索引、面向低延迟和高并发分析的云数据仓库。其最近一轮有定价融资是 2022 年 1 月的 $100M C 轮，报道估值约 $1.4B。[^firebolt] **MongoDB 于 2026-11-16 收购了它**，扣除所获约 $85M 现金后的现金对价约 $164M（MongoDB 10-Q），即股权价值约 $249M，约为 2022 年估值的五分之一（我们的计算）。Firebolt 累计融资约 $270M（媒体报道）。[^mdb-10q][^mdb-firebolt] 其引擎将作为自动同步的"实时分析"与 MongoDB 并行运行，Firebolt 目前仍继续服务现有客户。参见[第 29 章](ch29-operational-database-vendors.md)。
- **Imply**（Apache Druid）和 **StarTree**（Apache Pinot）销售基于数据段（segment）的引擎，用于面向用户的亚秒级仪表盘。Imply 于 2025 年 9 月围绕"可观测性数据仓库"Lumi 重新定位。StarTree 最近一次披露的融资是 2022 年的 $47M B 轮。[^imply-lumi][^startree][^druid-paper]

<a id="legacy-platforms"></a>
### 传统平台

- **Teradata** 销售最早的无共享 MPP 数据仓库，长期使用 Vantage 品牌。2026 年 5 月，它将产品重新发布为 **Autonomous Knowledge Platform**（2026 年 7 月正式可用），在超大规模云上以 Teradata Cloud（原 VantageCloud）、在本地以 Teradata Factory 的形式销售。[^tdc-brand] ClearScape Analytics 提供库内分析和机器学习。其强项是在大型银行和电信企业中为数千个并发查询提供混合工作负载管理。
- **Cloudera** 销售混合数据平台：将 Hadoop 时代的老技术栈（Spark、Hive、Impala、NiFi、Kafka）重新以 Iceberg 表为中心组织，同一套软件既可本地部署也可运行在公有云上，再加上在受监管数据旁运行模型的"私有 AI"卖点。私有化以来，它收购了 Verta（模型管理，2024-06-03 宣布）和 Octopai 的数据血缘与目录平台（2024-11-14 宣布签约），两笔价格均未披露[^cloudera-ma]，以及捷克 Kubernetes 与多云管理公司 Taikun（2025-08-04 宣布；条款未披露），以便在任何云或数据中心运行其平台。[^cloudera-taikun]
- **SAP** 在 S/4HANA 之下运行其内存列式存储 **HANA**。Datasphere 是其数据仓库服务；**Business Data Cloud**（BDC）于 2025 年 2 月推出，并与 Databricks 合作（"SAP Databricks"），是将 SAP 应用数据作为受治理数据产品对外开放的总体框架。SAP Databricks 由 SAP 自己以 OEM 产品形式销售，客户用 BDC 容量单位付费；与 Databricks 的收入分成未披露。[^sap-bdc] 随后 SAP 加入了 Google BigQuery（2025 年 10 月），并在 2025 年 11 月 4 日加入 Snowflake：**SAP Snowflake**（通过 SAP 购买和开通的 Snowflake 账户）和 **SAP BDC Connect for Snowflake**（与现有账户零拷贝共享）；两者均于 2026-05-04 正式可用。[^sap-snow][^sap-ga] 到 2026 年 10 月的 TechEd，SAP 已将 Databricks、Snowflake、Google、AWS 和 Microsoft 列为 BDC Connect 零拷贝合作伙伴。其中 Databricks（2025 年 9 月 GA）、Snowflake（2026 年 5 月）和 BigQuery（2026 年 7 月）已上线；Microsoft Fabric 计划于 Q1 2027 末推出（媒体报道），Amazon Athena 计划于 H1 2027 推出。[^sap-teched26][^sap-ga] 如今，Dremio 是 SAP 在这一框架内处理非 SAP 数据的自有引擎，与各合作伙伴平台并列。
- **IBM** 销售 Db2、Netezza Performance Server（复活的一体机）和 **watsonx.data**——一个于 2023 年推出、基于 Iceberg 之上的 Presto 和 Spark 的湖仓，到 2026 年 12 月其引擎列表还包括 OpenSearch（搜索）和 Cassandra（操作型数据）。[^wxd] IBM 在 2025–26 年对 DataStax 和 Confluent 的收购表明，它是在为 watsonx 买入数据层，而不是自建。[^ibm-datastax][^ibm-confluent]
- **Vertica** 是源自 C-Store 研究脉络的列式存储，先后从 HP 转到 HPE、Micro Focus（2017 年），并随 OpenText 收购 Micro Focus（2023 年 1 月完成）归入 OpenText。[^ma-vertica] 随后 OpenText 将其列为非核心业务，以 **$150M 现金**出售给 Bain Capital 旗下投资组合公司 **Rocket Software**（2026-02-02 宣布，2026-05-11 完成）。OpenText 称，Vertica 在其截至 2025 年 6 月的财年中带来约 $80M 收入，因此售价不到收入的 2 倍（我们的计算）。[^vertica-sale] HP 2011 年的这笔收购，最终落到了许多传统引擎的归宿：一家大型机与传统软件整合商。

<a id="palantirs-ontology"></a>
### Palantir 的本体

Palantir 不是分析引擎，但它争夺的是同一笔高管预算："让我们的数据能为 AI 所用。"Foundry 通过数据管道（pipeline）整合来自源系统的数据，再将其映射为一个**本体**。本体包含带属性的**对象类型**（Customer、Aircraft、Purchase Order）、对象之间的**链接类型**，以及**动作类型**——即可以修改数据并回写至源系统的受治理操作。[^palantir-ontology] 应用程序、分析师以及自 2023 年起的 AIP 智能体，面对的是对象和动作，而不是表和 SQL。

```mermaid
flowchart LR
    subgraph SRC["源系统"]
        ERP["ERP，例如 SAP"]
        MES["工厂与传感器数据"]
        CRM["CRM 与工单"]
        DOCS["文档"]
    end
    subgraph INT["集成层"]
        PIPE["数据管道与转换<br/>版本化数据集"]
    end
    subgraph ONT["本体"]
        OBJ["对象类型<br/>客户、订单、机器"]
        LNK["链接类型<br/>订单属于客户"]
        ACT["动作类型<br/>重排订单、创建工单"]
        FN["函数与逻辑"]
    end
    subgraph USE["使用方"]
        APPS["运营应用<br/>Workshop、Quiver"]
        AIP["AIP 智能体与 LLM 工具"]
        HUM["人工审批"]
    end
    ERP --> PIPE
    MES --> PIPE
    CRM --> PIPE
    DOCS --> PIPE
    PIPE --> OBJ
    OBJ --> LNK
    OBJ --> FN
    LNK --> APPS
    FN --> AIP
    APPS --> ACT
    AIP --> HUM
    HUM --> ACT
    ACT -->|"回写"| ERP
    ACT -->|"回写"| CRM
```

*图 31.4 — Palantir 的本体模型（重新绘制的概念图，并非 Palantir 原图）。数据经由数据管道流入，成为带类型的对象和链接，再以受治理动作的形式流出并回写至源系统。正是这个回写闭环，使它区别于只读的语义层。*

> **类比：数字孪生。** 本体是企业的数字孪生（digital twin），而不是喷气发动机的数字孪生。在晶圆厂里，孪生体映射每一台设备、每一个批次和每一套工艺配方，制造执行系统可以把配方变更推送回设备。Palantir 对订单、货运和机器做的是同样的事：对象映射现实中的实体，链接映射它们之间的关系，动作则是流回 ERP 的受控"配方变更"。普通的[语义层（semantic layer）](../glossary.md#semantic-layer)（[第 14 章](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md)）是一个只读的孪生体：它定义"收入"的含义，却无法修改一笔订单。

<a id="vendor-comparison"></a>
### 厂商对比

| 厂商 | 引擎类型 | 存储模型 | 部署方式 | 许可 / 开放程度 | 最佳工作负载 | 表格式 | 所有权趋势 |
|---|---|---|---|---|---|---|---|
| ClickHouse | 向量化列式，MergeTree | 本地 NVMe 或对象存储（SharedMergeTree） | 自管、ClickHouse Cloud | 核心为 Apache 2.0 | 实时分析、可观测性、AI 遥测；如今也包括 Postgres | 原生；可读取 Iceberg 和 Delta | 独立，$15B；收购方（Xata） |
| DuckDB / MotherDuck | 进程内向量化 | 文件；DuckLake；MotherDuck 服务 | 库、浏览器、托管云；Athena（预览） | MIT（Foundation） | 单节点分析、嵌入式、智能体 | Parquet、Iceberg、Delta、DuckLake | DuckLabs 已归入 AWS |
| Trino / Starburst | 分布式 SQL，无自有存储 | 任意数据湖或联邦数据源 | 自管、Galaxy SaaS、OEM | Trino 为 Apache 2.0；专有附加组件 | 联邦查询、Iceberg 湖仓 | Iceberg、Delta、Hudi、Hive | 独立 |
| Dremio | 基于 Arrow 的湖仓引擎 | 对象存储上的 Iceberg | 云、本地部署 | 开放核心 | 自助式湖仓 SQL | 以 Iceberg 为先 | 归 SAP 所有 |
| Firebolt | 带稀疏索引的云数据仓库 | 托管存储 | SaaS、自托管；正在成为 MongoDB 的实时分析 | 开放核心（公司自称）；提供免费自托管版[^fb-lic] | 高并发仪表盘；基于实时操作型数据的分析 | 托管 | 归 MongoDB 所有（2026 年 11 月） |
| Druid / Imply、Pinot / StarTree | 基于数据段并带索引 | 本地数据段加深层存储 | 自管、SaaS | 核心为 Apache 2.0 | 面向用户的亚秒级分析 | 原生数据段 | 独立 |
| Teradata（原 Vantage） | 无共享 MPP | 本地或对象存储 | 本地部署、超大规模云 | 专有 | 高并发下的混合工作负载 | 原生；可读写 Iceberg 和 Delta[^tdc-otf] | 上市，约 1.7 倍 EV/过去 12 个月收入；债务已偿清 |
| Cloudera | Spark、Impala、Hive、NiFi | HDFS 或对象存储 | 本地部署、公有云、混合 | 开源组件，订阅制 | 混合湖仓、受监管数据 | Iceberg | 私募股权持有 |
| SAP HANA / BDC | 内存列式存储加数据湖 | 内存；BDC 中为对象存储 | SAP 云、本地 HANA | 专有 | SAP 应用分析 | 经 Databricks 支持 Delta；经 Dremio 和 Snowflake 支持 Iceberg；BigQuery 连接器 | 外购与合作 |
| IBM Db2 / Netezza / watsonx.data | 行式与 MPP；Presto 和 Spark | 本地；对象存储上的 Iceberg | 本地部署、IBM Cloud、混合 | 专有加开放引擎 | 大型机周边及受监管场景 | Iceberg | 外购 |
| Vertica（Rocket Software） | 列式 MPP | 本地或对象存储（Eon 模式） | 本地部署、云 | 专有 | 电信、广告技术分析 | 原生；Parquet 外部表 | 由 OpenText 以 $150M 出售（2026 年） |
| Palantir Foundry | 基于集成数据的本体 | Foundry 数据集加已连接数据源 | 云、本地部署、涉密环境 | 专有 | 运营决策、AI 智能体 | 默认为 Foundry 数据集；也可选用 Iceberg 表，并自带 Iceberg REST 目录[^pltr-iceberg] | 上市，约 59 倍 EV/过去 12 个月收入（约 51 倍 EV/未来 12 个月收入，FY2026 指引；2026-12-02） |

*图 31.3 — 厂商对比表（12 家厂商 × 8 个维度）。开放引擎的差别主要在于所处的位置（笔记本电脑、集群、联邦层）；传统厂商的差别主要在于它们变现的是谁的存量客户。*

<a id="how-it-makes-money"></a>
## 盈利模式

**开放核心加云服务。** ClickHouse、Starburst 和 Dremio 采用[开放核心（open core）](../glossary.md#open-core)打法：引擎免费，公司对托管服务（计算与存储按用量计费）或带安全、治理和支持的企业版收费。ClickHouse Cloud 对计算和存储按用量分别计费。Starburst 同时销售 Galaxy 用量和 Enterprise 订阅。这种经济模式取决于能否把庞大开源用户群中的一小部分转化为付费客户。只有当大规模、高质量地运行引擎本身很难时，这一模式才行得通——分布式的 ClickHouse 和 Trino 确实如此，单节点的 DuckDB 则远非如此。

**DuckDB 的例外。** DuckDB 很容易运行，因此在运维上几乎没有可变现的空间。DuckLabs 的收入来自支持和工程合同，MotherDuck 销售协作与混合执行能力，而 AWS 可以通过 S3 和 Aurora 的用量，以及在基于 DuckDB 的 Athena GA 之后通过 Athena 的按查询收费，间接变现 DuckDB。[^duck-history][^aurora-duck][^athena-duck] 这就是为什么超大规模云厂商是天然的买家。

**传统厂商的维护年金。** Teradata、Cloudera、IBM 和 Vertica 从长期部署的客户那里获得经常性的订阅和维护收入。这类收入像一只缓慢摊还的债券：毛利率高、增长低，续约风险集中在几百个大客户身上。Teradata 的战略指标是云 ARR 的增速能否足以抵消本地部署业务的流失。

**Palantir 的大合同模式。** Palantir 销售企业和政府合同，通常先通过短期"训练营（bootcamp）"，在几天内用潜在客户自己的数据做出一个可用的用例。这些训练营对客户免费或低价，费用大多由 Palantir 自行承担，因此是销售成本而非收入来源。[^pltr-10k] 其过去 12 个月的 GAAP 毛利率约为 85%（截至 2026-12-02 过去 12 个月为 84.7%）。[^comps-pltr] 收入随构建在本体之上的用例数量增长，这使净扩张成为关键驱动因素。

> **类比：授权费与存量客户。** 开源引擎就像开放指令集：采用免费，所以传播很广，但所有者只能靠在其之上增加的东西赚钱。Teradata 则相反，更接近一座运行成熟制程节点的老旧晶圆厂。它的客户黏性强，因为重新认证工艺成本高昂；产量缓慢萎缩，剩余晶圆的利润率不错；战略问题在于是再投资还是收割。

<a id="financials"></a>
## 财务数据

只有上市公司公布经审计的数据。以下非上市公司数据均为公司披露或媒体报道。

- **ClickHouse。** 截至 2026 年 5 月 27 日，ARR 超过 $250M，客户超过 4,000 家，ARR 同比增长超过两倍（公司披露）。[^ch-arr] 按 2026 年 1 月 $15B 的估值计算，相当于约 **60 倍**的过往 ARR，尚未计入 5 月以来的任何增长（我们的计算，估算）。[^ch-seriesd]
- **Teradata**（财年 = 日历年）。Q3 2026 收入为 **$399M，下降 4%**（GAAP），经常性收入 $359M（−2%）。**总 ARR 为 $1.512B（+1%；按固定汇率 +2%）**，**公有云 ARR 为 $700M（+11%）**，占总额的 46%（公司披露的 KPI）。非 GAAP 营业利润率为 21.8%，长期债务已全部偿清，FY2026 总 ARR 增长 2–4% 的指引得到重申，Q4 收入指引为下降 4–6%。[^tdc-q3] 过去 12 个月收入约 **$1.67B**（GAAP），低于上一季度时的约 $1.69B。[^fin-tdc] 市值 $3.24B，企业价值 $2.90B（净现金），因此约为 **1.7 倍 EV/过去 12 个月收入**（2026-12-02）。[^comps-tdc] 云 ARR 增长约 11%，但规模尚不足以阻止总收入萎缩。
- **Palantir**（财年 = 日历年）。FY2025 收入 **$4.48B**（GAAP）。[^fin-pltr] **Q3 2026 收入为 $2,313.4M，增长 96%**（GAAP）。**美国商业收入 $984M（+148%）首次超过美国政府收入（$953M，+96%）。** GAAP 营业利润率为 47%，调整后营业利润率为 62%（非 GAAP），Palantir 将 FY2026 收入指引上调至 **$8.530–8.534B**（公司指引）。[^pltr-q3] 过去 12 个月收入约 $7.29B。截至 2026-12-02，市值 $443.0B，EV $432.6B，约为 **59 倍 EV/过去 12 个月收入**，按财年指引代理口径约为 51 倍 EV/未来 12 个月收入（若将 Q4 指引年化则约为 41 倍；我们的计算）。[^comps-pltr]
- **SAP**（财年 = 日历年）。Q3 2026 总收入 **€10.27B**（IFRS），云收入 +26%，当期云业务积压订单 €24.14B（+28%）。市值约 $237B（2026-12-02，低于 2026-10-30 的 $274B）。[^comps-sap] SAP 半年报还披露了其 2026 年数据类交易的对价：Dremio 约 €0.5B，Prior Labs 约 €0.4B，Reltio €1,076M。[^sap-h1]
- **IBM**（财年 = 日历年）。Q3 2026 收入 **$17.1B**（GAAP，按固定汇率计 +6%），其中 Data 业务线增长 19%，受 Confluent 收购（2026 年 3 月 17 日完成）推高。市值约 $239B（2026-12-02）。[^comps-ibm][^ibm-confluent]

![对数刻度的水平条形图，比较 2026-12-02 收盘时的最新估值或市值：Palantir $443B、IBM $239B 和 SAP $237B 市值；ClickHouse $15B 非上市投后估值（2026 年 1 月）；Starburst $3.4B 非上市投后估值（2022 年 2 月）；Teradata $3.2B 市值；Dremio $2.0B 和 Firebolt $1.4B 分别为其 2026 年被 SAP 和 MongoDB 收购前的最近一次非上市估值；MotherDuck $0.4B 非上市投后估值（2023 年 9 月）](../../../docs/assets/charts/ch31_valuations.png)

*图 31.5 — 最新估值或市值，口径不一。非上市挑战者 ClickHouse 的估值约为 Teradata 市值的 4.6 倍，而收入约只有后者的七分之一（ClickHouse 为公司披露的 ARR，Teradata 为 GAAP 过去 12 个月收入，口径不同）。Starburst 和 Firebolt 的柱值为媒体报道的 2022 年估值；Dremio 和 Firebolt 的柱值为最近一次非上市估值，而它们 2026 年的出售价格（约 €0.5B，以及扣除现金后约 $164M）要低得多。StarTree 没有披露估值。来源：`scripts/charts/ch31_valuations.py`，数据取自 `data/private_funding.csv` 和 `data/public_comps.csv`（上市公司市值为 2026-12-02 收盘数据）。[^sap-h1][^mdb-10q]*

**为什么 Palantir 是异类：一个算例。** 在约 59 倍 EV/过去 12 个月收入的水平上，假设 Palantir 的 EV 维持在 $433B，而市场最终给出仍然慷慨的 15 倍收入倍数，那么收入需要达到约 $28.8B，即过去 12 个月约 $7.29B 基数的约 4.0 倍。按 50% 的年增速需要约 3.4 年，按 30% 则需要约 5.2 年（我们的计算；仅作说明，并非预测）。Q3 2026 的 96% 增长缩短了这条跑道：10 月时，同样的计算需要 4.7 倍，按 50% 增速需要 3.8 年。相比之下，Snowflake 的估值约为 16.6 倍 EV/未来 12 个月收入（2026-12-02；见[第 26 章](ch26-snowflake.md)）。市场是在为 Palantir 多年保持高增长以及经营杠杆买单，而不是在为一个数据库买单。注意，59 倍是 EV 除以过去 12 个月收入；按 `data/public_comps.csv` 中的 FY2026 指引代理口径约为 51 倍，按年化的 Q4 指引约为 41 倍。

<a id="customers-and-go-to-market"></a>
## 客户与市场进入

**自下而上与自上而下。** 开放引擎先赢得开发者。ClickHouse 由构建可观测性或面向客户分析的平台工程师选用。DuckDB 通过笔记本里的一条 `pip install` 进入企业，其网站在 2026 年年中的月独立访客超过 800 万（公司披露）。[^duck-40k] Trino 则通过需要同时查询多个系统的数据平台团队进入。商业化动作紧随采用之后，这使获客成本保持在低位，但转化率不确定。

**传统厂商向 CIO 销售。** Teradata、IBM、SAP 和 Cloudera 向受监管行业的中央 IT 部门销售多年期合同。它们的客户更看重工作负载管理、安全认证和支持服务，而不是单次查询的标价。SAP 的市场进入（GTM）优势独一无二：它拥有人人都想要其数据的那套应用，因此 Business Data Cloud 和 Dremio 可以作为"用 AI 使用 SAP 数据的原生方式"来销售。[^sap-dremio]

**Palantir 向业务运营者销售。** Palantir 的销售对象是 COO、工厂经理或国防项目办公室，通常带着一个具体用例和截止日期。它的合作伙伴生态如今包括了它曾经绕开的那些数据平台。它既是数据仓库数据的使用者，也是竞争者。

**OEM 与嵌入。** Starburst 与 Dell 的合作、Aurora 中的 DuckDB 以及 Postgres 中的 pg_duckdb 表明，开放引擎正通过其他厂商的产品扩散。[^aurora-duck] 对存储厂商而言，OEM 是重要的路径：嵌入一体机或存储平台中的引擎，无需单独的销售周期即可触达客户。

<a id="ma-and-investments"></a>
## 并购与投资

| 日期 | 收购方 | 标的 | 金额 | 买到了什么 | 结果 |
|---|---|---|---|---|---|
| 2010-05 | SAP | Sybase | $5.8B（已披露） | ASE 和 IQ 数据库 | IQ 与 HANA 并存延续[^ma-sybase] |
| 2010-09 | IBM | Netezza | $1.7B（已披露） | 数据仓库一体机 | 更名，后以 Netezza Performance Server 复活[^ma-netezza] |
| 2011-02 | HP | Vertica | 未披露 | 列式存储 | 转入 Micro Focus（2017 年），后归 OpenText（2023 年）[^ma-vertica] |
| 2011-03 | Teradata | Aster Data（剩余 89%） | $263M（已披露） | MapReduce 式分析 | 并入 Vantage[^ma-aster] |
| 2014 | Teradata | Hadapt 资产；Think Big | 未披露 | SQL-on-Hadoop 团队；Hadoop 服务 | Hadoop 转型未能成功[^ma-hadapt][^ma-thinkbig] |
| 2018-10 | Cloudera | Hortonworks | 合并股权价值 $5.2B（全股票） | 结束 Hadoop 价格战 | 增长停滞；被私有化[^ma-hortonworks] |
| 2021-06 | KKR 与 CD&R | Cloudera | 约 $5.3B（每股 $16） | 私有化（take-private） | 自 2021 年 10 月起非上市[^ma-cloudera] |
| 2024-07 | ClickHouse | PeerDB | 未披露 | Postgres CDC | 已在 ClickPipes 中上线[^ch-peerdb] |
| 2025-03 | ClickHouse | HyperDX | 未披露 | 可观测性界面 | 成为 ClickStack 的界面[^ch-hyperdx] |
| 2025-08 | Cloudera | Taikun | 未披露 | Kubernetes 与多云管理 | 捷克团队成为欧洲研发中心[^cloudera-taikun] |
| 2026-01 | ClickHouse | Langfuse | 未披露 | LLM 可观测性 | 与 $400M 融资同时宣布[^ch-langfuse] |
| 2026-02 | Rocket Software | Vertica（来自 OpenText） | $150M 现金（已披露） | 列式 MPP 及其客户群 | 2026-05-11 完成；约为 Vertica 约 $80M 收入的 1.9 倍（我们的计算）[^vertica-sale] |
| 2026-05 | SAP | Dremio | 约 €0.5B 现金（SAP 半年报；约 $590M，估算） | Iceberg 湖仓引擎 | 2026-07-06 完成；并入 Business Data Cloud；约为其 2022 年估值的 0.3 倍[^sap-dremio][^sap-h1] |
| 2026-08 | AWS | DuckLabs | 未披露 | DuckDB 核心团队 | 2026 年 9 月完成（具体日期未披露）；项目在 Foundation 名下保持 MIT 许可；基于 DuckDB 的 Athena 于 2026 年 12 月预览[^aws-duck][^ducklabs-close][^athena-duck] |
| 2026-11 | ClickHouse | Xata | 未披露 | 智能体原生 Postgres（分支、缩容至零） | 并入 ClickHouse Managed Postgres（同日 GA）[^ch-xata] |
| 2026-11 | MongoDB | Firebolt | 扣除所获约 $85M 现金后现金对价约 $164M（10-Q） | 实时分析引擎 | 2026-11-16 完成；按股权口径约为其 2022 年估值的五分之一（我们的计算）[^mdb-10q][^mdb-firebolt] |

*图 31.6 — 交易表。买家类型反复出现：应用和系统厂商收购引擎（2010–11 年，以及 2026 年再次出现），私募股权及其支持的整合商收购增长放缓的平台（Cloudera、Vertica），一家操作型数据库厂商如今收购了一个分析引擎（MongoDB–Firebolt），而唯一资金充裕的挑战者（ClickHouse）收购相邻工具以成为平台。ClickHouse 还收购了 LibreChat（2025-11-04 宣布）和 RunReveal（2026-09-01 宣布），条款未披露。[^ch-librechat]*

**2026 年的退出支付了多少。** 2026 年的交易中有三笔披露了价格，它们讲述了一个关于 2021–22 年估值的一致故事。

| 标的（收购方） | 交易前最近一次估值（日期、口径） | 退出价格（口径） | 退出价格 ÷ 最近估值（我们的计算） | 启示 |
|---|---|---|---|---|
| Dremio（SAP） | 投后估值 $2.0B（2022 年 1 月，公司披露） | 约 €0.5B 现金，约 $590M（SAP 半年报；汇率换算为估算） | 约 0.3x | 一个具有战略意义的 Iceberg 引擎和目录，以远低于其风投估值的价格被收购 |
| Firebolt（MongoDB） | 投后估值约 $1.4B（2022 年 1 月，媒体报道） | 扣除所获约 $85M 现金后现金对价约 $164M；毛额约 $249M（MongoDB 10-Q） | 按毛额约 0.18x；扣除现金后约 0.12x | 低于 Firebolt 累计融资的约 $270M；后期投资者亏损 |
| Vertica（Rocket Software） | 无单独估值（隶属 OpenText） | $150M 现金（已披露） | 约 1.9 倍收入（约 $80M，公司披露） | 传统引擎以较低的个位数收入倍数成交 |
| DuckLabs（AWS） | 无定价融资 | 未披露 | 不适用 | 超大规模云厂商买下了团队；许可证仍为 MIT |
| Xata（ClickHouse） | 未披露 | 未披露 | 不适用 | 为获取面向智能体的 Postgres 功能而进行的补强收购 |

*图 31.6a — 2026 年退出价格与最近一次估值对比。资料来源：SAP Half-Year Report 2026、MongoDB 10-Q、OpenText 新闻稿、AWS 与 ClickHouse 公告。[^sap-h1][^mdb-10q][^mdb-firebolt][^vertica-sale][^ducklabs-close][^ch-xata] 作为对照，ClickHouse 自身 2026 年 1 月的 $15B 估值约为其公司披露 ARR 的 60 倍；本表显示的是增长撑不起估值的挑战者会有怎样的结局。*

**SAP 为什么收购 Dremio。** SAP 的客户希望为 AI 智能体把 SAP 数据与其他所有数据结合起来。与 Databricks、BigQuery 和 Snowflake 的合作为 SAP 带来了湖仓覆盖面，但也让强大的合作伙伴横亘在 SAP 与客户的非 SAP 数据之间。[^sap-snow] 拥有一个 Iceberg 引擎和一个与 Polaris 对齐的目录，让 SAP 对这些"其他所有数据"有了自己的控制点（control point）。Forrester 将此举描述为 SAP 瞄准 AI 数据控制平面。[^sap-dremio] 整合风险在于文化。Dremio 的价值来自中立、可部署于任何地方，而 SAP 旗下的 Dremio 将以其能否保持这一点来接受评判。价格与逻辑同样重要。按约 €0.5B（按我们数据集中使用的欧洲央行汇率约合 $590M，为估算）计算，SAP 支付的价格约为 Dremio 2022 年 $2B 估值的 0.3 倍。[^sap-h1] 买家之所以能低价获得一个具有战略意义的引擎，是因为独立的湖仓引擎市场已不再按 2022 年的价格买单。

**MongoDB 为什么收购 Firebolt。** MongoDB 的客户构建需要基于实时数据采取行动的应用和智能体，而在此之前，这项工作中分析的那一半会离开 MongoDB，流向 Snowflake、Databricks 或 ClickHouse。Firebolt 为它提供了一个与操作型存储并行运行、自动同步的低延迟引擎。这是通过收购实现的混合事务分析处理（HTAP），与[第 29 章](ch29-operational-database-vendors.md)所述的 Postgres 圈地运动方向相反。这一价格——扣除 Firebolt 自有现金后约 $164M 现金——对 MongoDB 而言很小（不到其企业价值的 1%），对 Firebolt 的 2022 年投资者而言则是亏损。[^mdb-10q][^mdb-firebolt]

**AWS 为什么收购 DuckLabs。** DuckDB 已经成为数据科学家默认的本地引擎，也越来越多地成为需要快速分析文件的 AI 智能体的默认引擎。AWS 获得了核心团队、一种把快速分析能力植入每一项触及 S3 的服务的方式，以及对蚕食 Redshift 和 EMR 的"小数据"论点的回应。它付出的代价是一项治理承诺：代码在独立的 Foundation 名下保持 MIT 许可。[^duck-aws-blog] 交易完成三个月后，产品逻辑已经显现：AWS 的无服务器 SQL 服务 Athena 正在基于 DuckDB 重建，AWS 还计划于 2027 年将 DuckDB 引入 EMR 和 Redshift。[^athena-duck]

<a id="competitive-position"></a>
## 竞争地位

```mermaid
quadrantChart
    title 开放程度与增长势头（作者判断，非实测数据）
    x-axis 专有并依赖存量客户 --> 开源且云原生
    y-axis 增长势头弱 --> 增长势头强
    quadrant-1 有势头的开放挑战者
    quadrant-2 专有增长者
    quadrant-3 收割与防守
    quadrant-4 开放但停滞
    ClickHouse: [0.85, 0.88]
    DuckDB MotherDuck: [0.92, 0.72]
    Starburst Trino: [0.72, 0.45]
    SAP 旗下 Dremio: [0.62, 0.50]
    MongoDB 旗下 Firebolt: [0.50, 0.30]
    Imply Druid: [0.70, 0.30]
    StarTree Pinot: [0.74, 0.36]
    Palantir: [0.15, 0.92]
    SAP BDC: [0.30, 0.58]
    Cloudera: [0.45, 0.28]
    Teradata: [0.12, 0.12]
    IBM 数据业务: [0.28, 0.48]
    Rocket 旗下 Vertica: [0.18, 0.12]
```

*图 31.7 — 定位（作者判断）。开放本身并不会带来增长势头：ClickHouse 和 DuckDB 有势头，Druid 和 Pinot 的厂商则大多没有。Palantir 是专有阵营中的例外。非上市公司的势头根据披露的 ARR、融资和交易活动推断；上市公司则依据报告的增长。*

**ClickHouse 对比 Databricks 和 Snowflake。** ClickHouse 凭借成本优势赢得对延迟敏感、高并发的事件分析。借助 Managed Postgres 和 Xata，它如今也在效仿二者向操作型数据库的扩张，而其 AWS 框架协议则为它带来了两家更大平台早已拥有的那种超大规模云联合销售渠道。[^ch-xata][^ch-aws] Databricks 正在构建实时引擎并收购安全分析公司，Snowflake 则收购了 Observe，二者都瞄准 ClickHouse 在可观测性领域的滩头阵地（[第 25 章](ch25-databricks.md)、[第 26 章](ch26-snowflake.md)）。ClickHouse 的防线是性价比，以及平台厂商无法复制的开源用户基础。

**Starburst 对比 Dremio 对比平台厂商。** 二者都主打"在数据所在之处查询数据湖，包括本地部署"。Dremio 卖给 SAP 后，Starburst 成为面向混合环境的主要独立联邦查询和 Iceberg 引擎厂商。交易宣布后不久，Starburst 就发表了相关评论。[^starburst-dremio] 二者面临的结构性威胁是：Databricks、Snowflake 和各大云厂商如今都能读取 Iceberg，而目录联邦（[第 8 章](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)）正在侵蚀联邦查询这一细分市场。基于 DuckDB 的 Athena 则在低端为 AWS 上的数据湖 SQL 增加了一个廉价的无服务器选项。

**Teradata 和 Cloudera 对比迁移工具。** Teradata 的主要竞争对手是迁移项目。Databricks 在 2025 年收购了 BladeBridge，并将其代码转换工具免费用于迁移，明确包括从 Teradata 迁移。[^bladebridge] 迁移成本每降低一分，Teradata 的流失风险就上升一分。Teradata 的 Q3 2026 数据展示了这场赛跑：云 ARR 增长 11% 至 $700M，但总 ARR 仅增长 1%，收入下降 4%。[^tdc-q3]

**Palantir 对比所有人，又不与任何人竞争。** Palantir 与 Databricks 和 Snowflake 的智能体产品争夺"企业数据上的 AI"这一叙事，但它往往又运行在它们的数据之上。它的护城河是本体加上前置部署工程（forward-deployed engineering），而不是存储或计算。

<a id="why-its-winning--bull-case"></a>
## 制胜原因 / 看多逻辑

1. **ClickHouse 拥有一个被平台厂商低估的增长引擎。** 可观测性数据的增长快于业务数据，AI 智能体又带来了追踪和评估数据。ARR 增长两倍多、超过 $250M（公司披露），说明需求拉动是真实的。[^ch-arr]
2. **开放引擎正在成为基础设施。** Aurora 以及如今 Athena 中的 DuckDB、Dell AI Data Platform 和 IBM watsonx.data 中的 Trino，以及无处不在的 Arrow，意味着无论最终哪些公司攫取利润，这些引擎都将存续数十年。[^aurora-duck][^athena-duck][^dell-starburst]
3. **本地部署和主权需求有利于混合部署厂商。** 一项由 Cloudera 委托的调查显示，66% 的受访者在过去 12 个月内把 AI 工作负载从公有云迁回；AWS 自己也在 2026 年 1 月推出了欧洲主权云。[^cloudera-survey][^aws-esc] Cloudera、Teradata、Starburst 和 SAP-Dremio 销售的软件都能在数据必须留驻的地方运行。
4. **传统厂商的现金流很便宜。** Teradata 以约 1.7 倍 EV/过去 12 个月收入的估值、持有净现金且长期债务已偿清，其定价已反映衰退预期。总 ARR 仍在小幅增长（Q3 2026 为 +1%），云 ARR 增长 11%，因此只要收入企稳，它就是典型的价值股或私有化候选标的。Vertica 以不到 2 倍收入的价格出售，显示了这类资产的成交水平。目前没有已公布的私有化进程（2026-12-30 核查）。公开记录中的激进投资者 Lynrock Lake 于 2026 年 2 月争取到两个董事席位并接受了停购（standstill）条款；到 7 月，其持股已从 10.0% 降至 6.6%，按协议条款，停购限制约于 2026 年 12 月 15 日到期。[^tdc-lynrock][^comps-tdc][^tdc-q3][^vertica-sale]
5. **Palantir 证明语义层可以比引擎更值钱。** 本体通过回写把数据转化为决策，而这正是智能体创造价值的地方。Q3 2026 收入增长 96%，其中美国商业收入增长 148% 且如今已超过美国政府收入，这支持了这一论点。[^pltr-q3]

<a id="risks--bear-case-and-open-questions"></a>
## 风险 / 看空逻辑与待解问题

1. **挑战者估值跑在收入前面。** ClickHouse 约 60 倍过往 ARR 的估值需要多年极高的增长来支撑。2026 年的退出显示了 2022 年估值的真实价值：Dremio 的售价约为其最近一次非上市估值的 0.3 倍，Firebolt 约为五分之一（我们的计算）。Starburst 和 StarTree 2021–22 年的估值尚未重新定价，很可能高于这些公司如今能卖出的价格。[^ch-seriesd][^sap-h1][^mdb-10q]
2. **平台厂商吞并细分市场。** 每一项重要的引擎功能（Iceberg 读取、向量化执行、联邦查询、实时摄取）如今都在 Databricks 和 Snowflake 的路线图上。挑战者需要找到一个自己便宜数倍、而不仅仅是更快的工作负载。
3. **超大规模云厂商的引力。** AWS 拥有 DuckDB 的核心团队，可能挤压 MotherDuck 和其他基于 DuckDB 的初创公司，正如 AWS 服务过去挤压过其他开源厂商那样。自 2026-12-01 起处于预览阶段的基于 DuckDB 的 Athena 是第一场直接检验。[^athena-duck]
4. **传统厂商的衰退是结构性的。** Teradata 的收入多年来大致持平甚至下滑，免费的迁移工具又加速了客户流失。[^bladebridge] Cloudera 的非上市状态掩盖了其发展轨迹，而私募股权持有意味着几年内会出售或重新上市。
5. **Palantir 的估值倍数没有安全边际。** 在约 59 倍 EV/过去 12 个月收入的水平上，增长一旦放缓，倍数就会急剧压缩。上面的算例显示了仍需实现多少收入。
6. **待解问题。** MotherDuck 与 DuckLabs 的工程合同能否在 AWS 内部延续？基于 DuckDB 的 Athena 能否在 2027 年 GA？SAP 会让 Dremio 继续可部署于非 SAP 的本地环境吗？MongoDB 会继续把 Firebolt 作为独立产品销售吗？Teradata 的云 ARR（+11%）能否在收入下滑迫使其出售之前跑赢本地部署业务的流失？Starburst 下一步是融资、出售还是合作？

<a id="relevance-to-everpure"></a>
## 与 Everpure 的相关性

> **存储桥接。** 除 Palantir 外，本章的每个引擎都能从兼容 S3 的对象存储中读取 Iceberg 或 Parquet。Trino、Dremio 和 Cloudera 把对象存储作为记录系统，并依赖 SSD 缓存。ClickHouse 将本地 NVMe 用于热数据片段，将对象存储用于大部分数据。这些引擎对本地存储的要求是：范围 GET 的高聚合吞吐量、快速的元数据操作和强一致性。FlashBlade 的对象存储性能请参阅姊妹篇 *Everpure Tech Atlas*。

公开记录显示，Everpure（前身为 Pure Storage；NYSE: P）拥有一份面向混合 Iceberg 湖仓的 FlashBlade–Dremio 联合解决方案简介（2024 年），其合作伙伴页面上还有一份 Starburst 参考架构。[^dremio-pure][^starburst-ep] 记录还显示，Everpure 正通过收购 1touch 向技术栈上层移动，1touch 的数据发现与数据分类技术已成为 Everpure Data Intelligence。[^everpure-1touch] 本地湖仓引擎是让本地 S3 存储在分析和 AI 中发挥作用的软件。在实践中，它们是企业为分析而采购大型对象存储的主要原因。

**基于公开信息，战略团队可能评估的选项：**

| 选项 | 含义 | 为何可能重要 | 注意事项 |
|---|---|---|---|
| 与 SAP 重新签订 Dremio 合作 | 把 SAP Business Data Cloud 作为合作伙伴，借助 BDC 基于 Polaris 的新目录（计划于 Q1 2027 正式可用），将 FlashBlade 定位为 SAP 与非 SAP Iceberg 数据的本地落地区 | SAP 的存量客户规模庞大且受监管；本地 SAP 环境需要数据湖 | SAP 可能偏向超大规模云存储（AWS、Google 和 Microsoft 均为 BDC Connect 合作伙伴）；Dremio 的本地部署在 SAP 内部的优先级未知 |
| 深化与 Starburst 的关系 | 推出联合的 FlashBlade 上 Icehouse 方案，可能像 Dell 那样采用 OEM 形式 | Starburst 如今是主要的独立混合引擎；相对 Databricks 和 Snowflake 保持中立 | Starburst 的资金状况不透明；Dell 是直接的存储竞争对手，并以"powered by Starburst"作为其 AI Data Platform 的卖点 |
| 在 Everpure 上认证自管 ClickHouse | 经验证的方案，将 ClickHouse 冷数据片段分层至本地 S3，面向可观测性和 AI 遥测 | ClickHouse 是增长最快的挑战者；遥测数据量大且对主权敏感 | ClickHouse 的增长主要来自其自有云服务 |
| 与 Cloudera 和 Teradata 合作推进混合 AI | 为 Cloudera 的 Iceberg 湖仓和基于对象存储的 Teradata 提供参考设计 | 二者都向希望数据留在本地的受监管行业销售；一项厂商调查报告了回迁趋势[^cloudera-survey] | 二者的增长或在萎缩、或不透明；合作价值取决于它们的销售管道 |
| 将 Data Intelligence 与引擎目录打通 | 把源自 1touch 的分类标签推送到 Polaris、Iceberg REST 目录或 Trino 策略中 | 把存储侧元数据转化为查询引擎中的强制执行 | 目录厂商正在构建自己的分类功能（[第 8 章](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)） |

*图 31.8 — 合作选项（仅基于公开信息）。SAP 拥有 Dremio 是最大的变化：一个中立的引擎合作伙伴，已经成为一家拥有自有云和超大规模云联盟的应用厂商的一部分。*

关于存储厂商向技术栈上层移动的更广泛规律，请参阅[第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)。关于本地湖仓的经济性，请参阅[第 24 章](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)。

<a id="conversation-playbook"></a>
## 对话手册

**向产品经理、高管或合作伙伴提出的三个问题**

1. *问 SAP 或 Dremio：*"Dremio 是否会继续作为面向非 SAP 数据的独立本地 Iceberg 引擎进行销售和支持？采用哪些存储认证？" *好的回答*会给出具体的产品线、支持承诺和合作伙伴计划，而不是"一切都并入 Business Data Cloud"。
2. *问 Starburst：*"你们的收入中自管或混合部署与 Galaxy 各占多少？Dell 这样的 OEM 合作伙伴与存储合作伙伴如何并存？" *好的回答*会给出方向，并坦诚说明渠道冲突规则。
3. *问 ClickHouse：*"你们超过 $250M 的 ARR 中，可观测性和 AI 遥测占多少？有多少以自管方式运行并采用对象存储分层？" *好的回答*会把 Cloud 与自管区分开来，并说明分层架构。

**向工程师或合作伙伴架构师提出的三个问题**

1. "在本地 S3 上运行 Trino 或 Dremio，规模化时的瓶颈是什么：GET 吞吐量、LIST 与元数据调用，还是缓存未命中？" *好的回答：*给出请求速率和缓存命中率的具体数字，而不是"视情况而定"。
2. "在 ClickHouse 中，冷数据片段如何迁移到对象存储？查询触及这些片段时 p99 延迟会怎样？" *好的回答：*清楚描述存储策略、缓存机制和预期延迟。
3. "Palantir 的动作如何回写到 SAP？失败和权限如何处理？" *好的回答：*描述事务边界和审计轨迹，而不是做一场演示。

**好的回答听起来是什么样的。** 它们会把开源项目与公司区分开，给出收入口径标签（ARR、年化运行率、GAAP），并承认平台厂商在哪些方面已追平挑战者。它们把目录和部署位置视为战略杠杆，而不是引擎基准测试。

**不要这样说**

- "DuckDB 被 AWS 收购了。" *AWS 收购的是 DuckLabs 这家公司（于 2026 年 9 月完成）；DuckDB 在独立的 DuckDB Foundation 名下保持 MIT 许可。基于 DuckDB 的 Athena 是一项处于预览阶段的 AWS 服务，而不是许可证的变化。*
- "ClickHouse 赚了 $15B。" *$15B 是媒体报道的投后估值；ARR 超过 $250M（公司披露）。*
- "Trino 和 Presto 是同一个项目。" *二者同源，但 Trino 是创建者的分支，于 2020 年 12 月更名；Presto 则在 Linux Foundation 下继续发展。*
- "Palantir 的估值是 59 倍远期收入。" *约 59 倍是 EV 除以过去 12 个月收入（2026-12-02）；按 FY2026 指引代理口径约为 51 倍，按年化的 Q4 指引约为 41 倍。*
- "Teradata 现在是一家云公司了。" *云 ARR 在增长，但大部分收入仍来自本地部署和混合部署的存量客户。*
- "Dremio 是一个中立的合作伙伴。" *自 2026 年年中起，它已是 SAP 的一部分。*
- "SAP 从未披露收购 Dremio 的价格。" *SAP 半年报给出的现金对价约为 €0.5B。*
- "Firebolt 是一家独立的挑战者。" *MongoDB 已于 2026-11-16 将其收购。*
- "Vertica 属于 OpenText。" *OpenText 已以 $150M 将其出售给 Rocket Software；交易于 2026-05-11 完成。*

<a id="key-terms"></a>
## 关键术语

- [本体（Ontology）](../glossary.md#ontology) — 由业务对象、链接和动作组成的受治理模型；Palantir 的核心抽象。
- [回写（Write-back）](../glossary.md#write-back) — 分析或 AI 应用修改源系统中的数据，而不仅仅是读取。
- [数字孪生（Digital twin）](../glossary.md#digital-twin) — 映射物理或业务实体并能对其采取行动的实时软件模型。
- [语义层（Semantic layer）](../glossary.md#semantic-layer) — 对业务指标和实体的共享、受治理的定义。
- [MergeTree](../glossary.md#mergetree) — ClickHouse 的核心表引擎，由在后台合并的已排序、不可变数据片段组成。
- [进程内数据库（In-process database）](../glossary.md#in-process-database) — 作为库在应用程序内部运行的数据库，例如 DuckDB。
- [查询联邦（Query federation）](../glossary.md#query-federation) — 在多个系统中原地查询数据，无需先复制。
- [Icehouse](../glossary.md#icehouse) — Starburst 对基于 Trino 和 Iceberg 构建的湖仓的称呼。
- [开放核心（Open core）](../glossary.md#open-core) — 一种商业模式：开源核心免费，专有功能或服务收费。
- [私有化（Take-private）](../glossary.md#take-private) — 通常由私募股权收购一家上市公司，随后使其退市。
- [OEM](../glossary.md#oem) — 一家厂商将另一家厂商的产品嵌入自身产品中的安排。
- [混合数据平台（Hybrid data platform）](../glossary.md#hybrid-data-platform) — 一套既能在本地运行、也能在公有云中运行的数据软件栈。
- [大规模并行处理（Massively parallel processing）](../glossary.md#massively-parallel-processing) — 把查询分散到多个节点上执行，每个节点各自拥有一部分数据。
- [Apache Arrow](../glossary.md#apache-arrow) — 标准的内存列式格式，由 Dremio 参与共同创建。
- [湖仓一体（Lakehouse）](../glossary.md#lakehouse) — 在对象存储中的开放文件上实现数据仓库级的管理与性能。
- [数据主权（Data sovereignty）](../glossary.md#data-sovereignty) — 要求数据在某一司法辖区内留存和处理的规则。

<a id="sources"></a>
## 资料来源

[^ch-seriesd]: Bloomberg, "ClickHouse Lands $15 Billion Valuation in AI Database Race," https://bloomberg.com/news/articles/2026-01-16/clickhouse-lands-15-billion-valuation-in-ai-database-race，发布 2026-01-16；Business Wire 新闻稿（经 Standard-Journal 转载），https://www.standard-journal.com/ap/business/article_fc7656bf-059e-533c-9dae-7646b95fb9eb.html，2026-01-16；检索 2026-11-01（经由 `data/private_funding.csv`）。估值为媒体报道；$400M D 轮由 Dragoneer 领投。
[^ch-seriesc]: Bloomberg, "Khosla-Led Deal Values Data Startup ClickHouse at $6.35 Billion," https://bloomberg.com/news/articles/2025-05-29/khosla-led-deal-values-data-startup-clickhouse-at-6-35-billion，发布 2025-05-29；检索 2026-11-01（经由 `data/private_funding.csv`）。媒体报道。
[^ch-arr]: ClickHouse via Business Wire, "ClickHouse Tops $250M ARR and 4,000 Customers…," https://www.businesswire.com/news/home/20260527813115/en/，发布 2026-05-27；检索 2026-11-01（经由 `data/staging/merged/ch23-company_financials.csv` 及第 23 章）。公司披露的 ARR，为下限值。
[^ch-inc]: ClickHouse via Business Wire, "ClickHouse, Inc. Announces Incorporation, Along With $50M In Series A Funding," https://businesswire.com/news/home/20210920005219/en/，发布 2021-09-20；检索 2026-11-01（经由第 23 章）。
[^ch-history]: ClickHouse documentation, "ClickHouse history," https://clickhouse.com/docs/about-us/history（来源：github.com/ClickHouse/clickhouse-docs, docs/about-us/history.md），持续更新的文档；检索 2026-11-01。Yandex Metrica 的起源及集群数据为公司披露；该页面未注明开源月份。
[^ch-paper]: R. Schulze, T. Schreiber, I. Yatsishin, R. Dahimene, A. Milovidov, "ClickHouse — Lightning Fast Analytics for Everyone," PVLDB 17(12): 3731–3744, https://www.vldb.org/pvldb/vol17/p3731-schulze.pdf，发布 2024；检索 2026-11-01。
[^ch-smt]: ClickHouse documentation, "SharedMergeTree," https://clickhouse.com/docs/cloud/reference/shared-merge-tree，无日期；检索 2026-11-01（经由第 23 章）。
[^ch-peerdb]: TechCrunch, "Real-time database startup ClickHouse acquires PeerDB to expand its Postgres support," https://techcrunch.com/2024/07/30/real-time-database-startup-clickhouse-acquires-peerdb-to-expand-its-postgres-support，发布 2024-07-30；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^ch-hyperdx]: ClickHouse blog, "ClickHouse acquires HyperDX: the future of open-source observability," https://clickhouse.com/blog/clickhouse-acquires-hyperdx-the-future-of-open-source-observability，发布 2025-03-13；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^ch-langfuse]: ClickHouse blog, "ClickHouse acquires Langfuse," https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability，发布 2026-01-16；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^ceo-check]: 管理层信息于 2026-12-30 复核：ClickHouse, https://clickhouse.com/company/our-story；MotherDuck, https://motherduck.com/blog/；Starburst, https://www.starburst.io/about/；Firebolt（Benjamin Wagner），MongoDB Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/1441816/000162828026074373/a2026-11x17xblogpost.htm，2026-11-17，2025 年 Eldad Farkash 交棒给 Hemanth Vedagarbha 见 https://www.prnewswire.com/il/news-releases/firebolt-appoints-hemanth-vedagarbha-to-ceo-as-global-expansion-accelerates-302543592.html；Teradata，Q3 2026 业绩公告（见 tdc-q3）；Cloudera, https://www.cloudera.com/about/leadership.html；Palantir（CEO 及位于 Florida 州 Aventura 的办公地址），Form 10-Q, https://www.sec.gov/Archives/edgar/data/1321655/000132165526000048/pltr-20260930.htm，提交 2026-11-03，以及将 Denver 列为原地址的 FY2025 Form 10-K；SAP, https://www.sap.com/about/company/leadership.html；IBM, https://newsroom.ibm.com/arvind-krishna。
[^ch-librechat]: ClickHouse, "ClickHouse acquires LibreChat…," https://clickhouse.com/blog/clickhouse-acquires-librechat，发布 2025-11-04；ClickHouse, "ClickHouse welcomes RunReveal," https://clickhouse.com/blog/clickHouse-welcomes-runreveal，发布 2026-09-01；检索 2026-12-30。条款未披露。
[^duck-history]: DuckDB, "DuckDB and Its Ecosystem"（历史页面），https://duckdb.org/history/（来源：github.com/duckdb/duckdb-web, history.md），持续更新的文档；检索 2026-11-01。涵盖：2018 年在 CWI 起步、DuckDB 0.1 亮相 SIGMOD 2019、DuckDB Labs 于 2021-07-14 分拆、DuckDB Foundation 2021 年成立、MotherDuck 合作 2022-11、DuckDB 1.0 于 2024-06-03 发布、DuckLake 1.0 于 2026-04-13 发布、更名为 DuckLabs 及员工 >30 人（2026 年）、AWS 公告 2026-08-26，以及 DuckDB 2.0 于 2026-10-21 发布。公司披露。
[^duck-aws-blog]: M. Raasveldt, H. Mühleisen, "DuckLabs to Join AWS, Projects to Remain Open Source," DuckDB blog, https://duckdb.org/2026/08/26/ducklabs-to-join-aws.html（来源：github.com/duckdb/duckdb-web, _posts/2026-08-26-ducklabs-to-join-aws.md），发布 2026-08-26；检索 2026-11-01。文中称预计于 2026 年 9 月初生效。
[^aws-duck]: Amazon, "AWS to acquire DuckLabs, the Amsterdam-based company behind DuckDB," https://www.aboutamazon.com/news/company-news/aws-ducklabs，发布 2026-08-26；The Register, "AWS buys DuckLabs, the people behind the popular in-process OLAP database," https://www.theregister.com/databases/2026/08/26/aws-buys-ducklabs-the-people-behind-the-popular-in-process-olap-database/5292590，2026-08-26；检索 2026-11-01（经由第 23 章及整合者备注）。条款未披露；交易完成由 AWS News Blog 2026-08-31 的每周综述所表明（见 ducklabs-close）。
[^duck-40k]: DuckDB blog, "Thank You for 40 000 Stars on GitHub," https://duckdb.org/2026/08/05/github-40k-stars.html（来源：github.com/duckdb/duckdb-web），发布 2026-08-05；检索 2026-11-01。访客数据为公司披露。
[^duck-200]: DuckDB blog, "Announcing DuckDB 2.0.0 LTS," https://duckdb.org/2026/10/21/announcing-duckdb-200.html（来源：github.com/duckdb/duckdb-web），发布 2026-10-21；检索 2026-11-01。
[^motherduck]: The Register, "MotherDuck funding," https://theregister.com/2023/09/21/motherduck_funding/，发布 2023-09-21；检索 2026-11-01（经由 `data/private_funding.csv`）。$52.5M B 轮；约 $400M 投后估值为媒体报道。
[^md-redshift]: MotherDuck blog, "Redshift Files: The Hunt for Big Data," https://motherduck.com/blog/redshift-files-hunt-for-big-data/，发布 2024-08-07；检索 2026-12-30。厂商分析。
[^redset]: A. van Renen et al., "Why TPC Is Not Enough: An Analysis of the Amazon Redshift Fleet," PVLDB 17(11), https://vldb.org/pvldb/vol17/p3694-saxena.pdf，发布 2024；检索 2026-11-01（经由第 23 章）。
[^aurora-duck]: AWS documentation, "How Aurora PostgreSQL analytics works," https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-analytics-how-it-works.html，无日期；检索 2026-11-01（经由第 23 章）。
[^trino-rename]: M. Traverso, D. Sundstrom, D. Phillips, "We're rebranding PrestoSQL as Trino," Trino blog, https://trino.io/blog/2020/12/27/announcing-trino.html（来源：github.com/trinodb/trino.io, _posts/2020-12-27-announcing-trino.md），发布 2020-12-27；检索 2026-11-01。Presto 于 2012 年在 Facebook 创建；Presto Software Foundation 成立于 2019 年 1 月；Linux Foundation 旗下的 Presto Foundation 成立于 2019 年 9 月。
[^presto-psf]: Trino (Presto Software Foundation), "Presto Software Foundation launch," https://trino.io/blog/2019/01/31/presto-software-foundation-launch.html（来源：github.com/trinodb/trino.io），发布 2019-01-31；检索 2026-11-01。文中称 Presto 于 2013 年以 Apache License 发布。
[^starburst-d]: StartupIntros, "Starburst Series D," https://startupintros.com/news/2022-02-01-starburst-series-d，2022-02；检索 2026-11-01（经由 `data/private_funding.csv`；聚合网站来源）。约 $3.35B 估值为媒体报道，经审阅者确认为 2025 年前的公认事实；更正已暂存于 `data/staging/review-part-4b-private_funding.csv`。
[^warp]: Starburst, "Announcing the public preview of Warp Speed in Starburst Galaxy," https://www.starburst.io/blog/announcing-warp-speed-starburst-galaxy/，2023；检索 2026-11-01（经由第 24 章）。加速效果为厂商宣称。
[^starburst-ep]: Everpure, "Technology Alliance Partners: Starburst," https://www.everpuredata.com/la/partners/technology-alliance-partners/starburst.html，无日期；检索 2026-11-01（经由 `meta/research-briefing.md`）。
[^starburst-dremio]: Starburst blog, "Dremio acquired by SAP," https://starburst.io/blog/dremio-acquired-by-sap/，2026；检索 2026-11-01（列于 `meta/sources.md`；本次未重新阅读该页面）。
[^dremio-e]: Dremio, "Dremio raises $160M in Series E, doubles valuation to $2 billion," https://www.dremio.com/newsroom/dremio-raises-160m-in-series-e-doubles-valuation-to-2-billion，发布 2022-01-25；检索 2026-11-01（经由 `data/private_funding.csv`）。公司披露。
[^sap-dremio]: Dremio newsroom, "SAP to Acquire Dremio to Unify SAP and Non-SAP Data to Power Agentic AI," https://www.dremio.com/newsroom/sap-to-acquire-dremio-to-unify-sap-and-non-sap-data-to-power-agentic-ai/，发布 2026-05-04；CIO.com, https://www.cio.com/article/4166881/sap-to-acquire-data-lakehouse-vendor-dremio.html，2026-05；Forrester, "SAP is targeting the AI data control plane," https://www.forrester.com/blogs/sap-is-targeting-the-ai-data-control-plane/，2026-05；检索 2026-11-01（经由 `meta/research-briefing.md` 和 `meta/sources.md`）。据 SAP Half-Year Report 2026，于 2026-07-06 完成（见 sap-h1）。
[^dremio-pure]: Dremio 合作伙伴页面，https://www.dremio.com/partners/pure-storage/，无日期；Pure Storage/Dremio solution brief, https://dremio.com/wp-content/uploads/2024/10/Dremio-Pure-Storage-Solutions-Brief-1.pdf，2024-10；检索 2026-11-01（经由 `meta/research-briefing.md`）。
[^arrow-tlp]: Dremio, "The Origin and History of Apache Arrow," https://www.dremio.com/blog/origin-and-history-of-apache-arrow，无日期（文中称顶级项目公告日期为 2016-02-17）；检索 2026-11-01（经由第 6 章）。
[^polaris]: Apache Software Foundation, "The Apache Software Foundation graduates two open source projects from incubator," https://news.apache.org/foundation/entry/the-apache-software-foundation-graduates-two-open-source-projects-from-incubator，发布 2026-03-05；检索 2026-11-01（经由 `meta/sources.md`）。
[^firebolt]: `data/private_funding.csv`，Firebolt 行（C 轮，2022 年 1 月；约 $100M，估值约 $1.4B，媒体报道），截至 2026-11-01。经审阅者确认为 2025 年前的公认事实；未检索到一手资料 URL；更正已暂存于 `data/staging/review-part-4b-private_funding.csv`。
[^fb-lic]: Firebolt, "About Firebolt"（"Open core"）, https://www.firebolt.io/about，以及 FAQ（Firebolt Core，即免费自托管版）, https://www.firebolt.io/faq，持续更新的文档；Firebolt blog, "Introducing Firebolt Core"（当时引擎仍为闭源）, https://www.firebolt.io/blog/introducing-firebolt-core，发布 2025-06-23；检索 2026-12-30。未查阅许可证文本。
[^imply-lumi]: Imply via Business Wire, "Imply Launches Imply Lumi: The Industry's First Observability Warehouse," https://www.businesswire.com/news/home/20250908960771/en，发布 2025-09-08；检索 2026-11-01（经由第 23 章）。"首个"为公司说法。
[^startree]: BigDATAwire, "StarTree uncorks $47 million for Pinot," https://www.hpcwire.com/bigdatawire/2022/08/29/startree-uncorks-47-million-for-pinot/，发布 2022-08-29；检索 2026-11-01（经由 `data/private_funding.csv`）。
[^druid-paper]: F. Yang et al., "Druid: A Real-time Analytical Data Store," SIGMOD 2014, http://static.druid.io/docs/druid.pdf，发布 2014-06；检索 2026-11-01（经由第 23 章）。
[^palantir-ontology]: Palantir, "Ontology overview," Foundry documentation, https://www.palantir.com/docs/foundry/ontology/overview/，持续更新的文档；检索 2026-11-01（经由第 19 章）。
[^comps-pltr]: stockanalysis.com, "Palantir statistics," https://stockanalysis.com/stocks/pltr/statistics/，2026-12-02 收盘；检索 2026-12-03（经由 `data/public_comps.csv`）。市值 $442.96B，EV $432.63B，过去 12 个月收入 $7.29B（EV/过去 12 个月收入 59.4 倍），按 FY2026 指引中值（$8.532B）计 EV/未来 12 个月收入 50.7 倍，按 Q4 指引 ×4 计约 40.8 倍（估算），过去 12 个月 GAAP 毛利率 84.7%。市场数据。较早快照（2026-10-30）：$442.43B，EV $433.23B，EV/过去 12 个月收入 70.3 倍。
[^fin-pltr]: stockanalysis.com, Palantir revenue and statistics, https://stockanalysis.com/stocks/pltr/revenue/ 和 https://stockanalysis.com/stocks/pltr/statistics/，数据截至 2026-10-30；检索 2026-11-01（经由 `data/company_financials.csv`）。FY2025 收入 $4.48B，截至 Q2 2026 过去 12 个月收入 $6.16B，GAAP。
[^comps-tdc]: stockanalysis.com, "Teradata statistics," https://stockanalysis.com/stocks/tdc/statistics/，2026-12-02 收盘；检索 2026-12-03（经由 `data/public_comps.csv`）。市值 $3.24B，EV $2.90B，过去 12 个月收入 $1.67B（1.7 倍）。较早快照（2026-10-28）：$3.19B，EV $2.88B，过去 12 个月收入 $1.69B。
[^fin-tdc]: stockanalysis.com, "Teradata revenue," https://stockanalysis.com/stocks/tdc/revenue/，数据截至 2026-10-23；检索 2026-11-01（经由 `data/company_financials.csv`）。过去 12 个月 GAAP 收入。
[^comps-sap]: stockanalysis.com, "SAP statistics," https://stockanalysis.com/stocks/sap/statistics/，2026-12-02 收盘（市值 $236.6B；2026-10-30 为 $273.8B），检索 2026-12-03；SAP SE Form 6-K, Q3 2026 quarterly statement, https://www.sec.gov/Archives/edgar/data/0001000184/000110465926118617/tm2628113d1_ex99-1.htm，发布 2026-10-21；检索 2026-11-01（经由 `data/public_comps.csv`）。IFRS 数据。
[^comps-ibm]: stockanalysis.com, IBM statistics, https://stockanalysis.com/stocks/ibm/statistics/，2026-12-02 收盘（市值 $238.8B），检索 2026-12-03；IBM Form 8-K Ex. 99.1 (Q3 2026), https://www.sec.gov/Archives/edgar/data/0000051143/000005114326000093/ibm-20261021xex991.htm，发布 2026-10-21；检索 2026-11-01（经由 `data/public_comps.csv`）。GAAP。
[^ibm-confluent]: StockTitan (IBM press release), "IBM completes acquisition of Confluent," https://www.stocktitan.net/news/IBM/ibm-completes-acquisition-of-confluent-making-real-time-data-the-lbuwdbharsqe.html，发布 2026-03-17；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^ibm-datastax]: DBTA, "IBM Officially Closes Acquisition of DataStax," https://www.dbta.com/Editorial/News-Flashes/IBM-Officially-Closes-Acquisition-of-DataStax-169711.aspx，发布 2025-05；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^wxd]: IBM, "IBM watsonx.data," https://www.ibm.com/products/watsonx-data，持续更新的文档；检索 2026-12-30。公司披露。
[^ma-sybase]: SAP investor release, "SAP to acquire Sybase," https://www.sap.com/investors/en/financial-news/ad-hoc-news/2010/05/934992.html，发布 2010-05-12；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^ma-netezza]: WilmerHale, "Netezza to be acquired for $1.7 billion in cash," https://www.wilmerhale.com/en/insights/news/netezza-to-be-acquired-for-1-7-billion-in-cash-september-22-2010，发布 2010-09-22；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^ma-vertica]: TechCrunch, "HP acquires data management and real-time analytics company Vertica," https://techcrunch.com/2011/02/14/hp-acquires-data-management-and-real-time-analytics-company-vertica/，发布 2011-02-14；检索 2026-11-01（经由 `data/ma_deals.csv`；后续所有权依据 CSV 备注；OpenText 通过收购 Micro Focus（2023 年 1 月完成）取得所有权，属于 2025 年前的公认事实）。
[^ma-aster]: Teradata Form 8-K (Aster Data merger agreement), https://www.sec.gov/Archives/edgar/data/0000816761/000119312511054332/d8k.htm，发布 2011-03-03；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^ma-hadapt]: BigDATAwire, "Teradata acquires Revelytix, Hadapt," https://bigdatawire.com/2014/07/22/teradata-acquires-revelytix-hadapt，发布 2014-07-22；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^ma-thinkbig]: SiliconANGLE, "Teradata buys out the hottest Hadoop consultancy in Silicon Valley," https://siliconangle.com/2014/09/04/teradata-buys-out-the-hottest-hadoop-consultancy-in-silicon-valley/，发布 2014-09-04；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^ma-hortonworks]: TechCrunch, "Cloudera and Hortonworks announce $5.2 billion merger," https://techcrunch.com/2018/10/03/cloudera-and-hortonworks-announce-5-2-billion-merger，发布 2018-10-03；检索 2026-11-01（经由 `data/ma_deals.csv`）。为合并后股权价值，而非支付价格。
[^ma-mapr]: HPE press release, "HPE advances its intelligent data platform with acquisition of MapR business assets," https://hpe.com/us/en/newsroom/press-release/2019/08/hpe-advances-its-intelligent-data-platform-with-acquisition-of-mapr-business-assets.html，发布 2019-08-05；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^ma-cloudera]: `data/ma_deals.csv`，KKR 与 CD&R 对 Cloudera 的私有化（$5.3B，每股 $16，2021-06-01 宣布，2021-10-08 完成）；2025 年中以前的背景知识，经审阅者确认为公认事实。
[^bladebridge]: Databricks press release, "Databricks acquires BladeBridge technology and talent," https://www.databricks.com/company/newsroom/press-releases/databricks-acquires-bladebridge-technology-and-talent，发布 2025-02-05；检索 2026-11-01（经由 `data/ma_deals.csv`）。
[^cloudera-survey]: Virtualization Review, "Cloudera survey: 66 percent repatriated AI workloads from public cloud," https://virtualizationreview.com/articles/2026/08/12/cloudera-survey-66-percent-repatriated-ai-workloads-from-public-cloud.aspx，发布 2026-08-12；检索 2026-11-01（经由第 24 章）。厂商委托的调查。
[^aws-esc]: Amazon press release, "AWS Launches AWS European Sovereign Cloud and Announces Expansion Across Europe," https://press.aboutamazon.com/2026/1/aws-launches-aws-european-sovereign-cloud-and-announces-expansion-across-europe，发布 2026-01-14；检索 2026-11-01（经由第 24 章）。
[^sap-bdc]: SAP News Center, "SAP and Databricks Open a Bold New Era of Data and AI," https://news.sap.com/2025/02/sap-databricks-open-bold-new-era-data-ai/，发布 2025-02-13；Databricks blog, "Introducing SAP Databricks"（由 SAP 在 Azure、AWS 和 Google Cloud 上销售）, https://www.databricks.com/blog/introducing-sap-databricks；SAP, "Breaking Down the SAP BDC Pricing Model"（SAP Databricks 列为 OEM，以容量单位计）, https://assets.dm.ux.sap.com/sap-user-groups/pdfs/260416_breaking_down_the_sap_bdc_pricing_model.pdf，日期 2026-04-16；检索 2026-12-30。公司披露。
[^sap-snow]: SAP News, "SAP and Snowflake…" (SAP Snowflake; SAP BDC Connect for Snowflake), https://news.sap.com/2025/11/sap-snowflake-data-enterprise-ai-business-data-fabric/，发布 2025-11-04；Business Wire，2025-11-04；检索 2026-11-01，经由 `meta/verified-facts.md` #12。计划上市日期为公司披露。
[^sap-ga]: Snowflake Docs，发布说明 "SAP BDC Zerocopy Connector (General availability)"（涵盖 SAP Snowflake 与 SAP BDC Connect for Snowflake）, https://docs.snowflake.com/en/release-notes/2026/other/2026-05-04-Snowflake-SAP-zerocopy-integration，2026-05-04；Databricks，2025 年 9 月发布说明（SAP BDC Connector 于 2025-09-10 GA）, https://docs.databricks.com/aws/en/release-notes/product/2025/september；Google Cloud, "SAP and Google Cloud launch BDC Connect for BigQuery," https://cloud.google.com/blog/products/sap-google-cloud/sap-and-google-cloud-launch-bdc-connect-for-bigquery，发布 2026-07-27；SAP，Sapphire 2026 创新指南（Amazon Athena 计划于 H1 2027）, https://www.sap.com/topics/events/sapphire/innovation-news-guide-2026，以及 TechEd 2026 创新指南（湖仓能力计划于 Q1 2027）, https://www.sap.com/topics/events/teched/innovation-news-guide-2026；heise online（Microsoft Fabric 计划于 Q1 2027 末推出；媒体报道）, https://www.heise.de/news/SAP-bleibt-Vertragspartner-Databricks-Funktionen-wandern-in-Business-Data-Cloud-11540369.html，发布 2026-11-27；检索 2026-12-30。
[^everpure-1touch]: World Wide Technology（转载 Pure Storage 新闻稿），"Pure Storage rebrands to Everpure and announces intent to acquire 1touch," https://www.wwt.com/news/pure-storage-rebrands-to-everpure-and-announces-intent-to-acquire-1touch，发布 2026-02-23；检索 2026-11-01（经由 `meta/research-briefing.md`）。
[^sap-h1]: SAP SE, Half-Year Report 2026, Form 6-K Ex. 99.2, https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm，发布 2026-07-23；检索 2026-12-03（经由 refresh note r4-product 和 `data/ma_deals.csv`）。IFRS：Dremio 于 2026-07-06 完成，现金对价约 €0.5B；Prior Labs 于 2026-07-16 完成，约 €0.4B；Reltio 总对价 €1,076M；Dremio 和 Prior Labs 合计摊薄 2026 年非 IFRS 营业利润超过 €100M（公司指引）。美元换算（Dremio 约 $590M）为估算，采用数据集中使用的欧洲央行汇率 1.1770。
[^sap-teched26]: SAP News, "Advancing SAP Lakehouse and New Data Fabric Innovations in SAP Business Data Cloud," https://news.sap.com/2026/10/sap-lakehouse-new-data-fabric-innovations-sap-bdc-autonomous-enterprise/，发布 2026-10-29；检索 2026-12-03（经由 refresh note r4-product）。公司披露。
[^mdb-10q]: MongoDB, Inc., Form 10-Q for the quarter ended 2026-10-31, Note 12 (subsequent events), https://www.sec.gov/Archives/edgar/data/0001441816/000162828026076464/mdb-20261031.htm，提交 2026-12；检索 2026-12-03。Firebolt Analytics Inc. 于 2026-11-16 被收购，总对价约 $164M 现金，已扣除所获约 $85M 现金，可能调整（GAAP 披露）；约 $249M 毛额及与 2022 年估值的比率为我们的计算。
[^mdb-firebolt]: MongoDB blog, "MongoDB acquires Firebolt," https://mongodb.com/company/blog/news/mongodb-acquires-firebolt，发布 2026-11-17；Calcalist, https://www.calcalistech.com/ctechnews/article/anq8b3yg3，发布 2026-11-17（价格远低于 2022 年 $1.4B 估值；累计融资约 $270M；媒体报道）；`meta/verified-facts.md` 第 24 项；检索 2026-12-03。
[^vertica-sale]: OpenText, "OpenText to divest Vertica for US$150 million," https://www.opentext.com/about/press-releases/opentext-to-divest-vertica-for-us150-million，发布 2026-02-02（Form 8-K：https://www.sec.gov/Archives/edgar/data/1002638/000100263826000011/pressreleaseverticadivesti.htm）；OpenText, "OpenText completes US$150 million divestiture of Vertica to Rocket Software," https://www.opentext.com/uk/about/press-releases/opentext-completes-us-150-million-divestiture-of-vertica-to-rocket-software，发布 2026-05-11；检索 2026-12-03。价格已披露（未扣除税费、费用及调整）；OpenText FY2025（截至 2025-06-30）中约 $80M 收入为公司披露；倍数为我们的计算。
[^athena-duck]: Amazon, "2026 AWS re:Invent News Briefing," https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates，发布 2026-11-30（实时更新）；GeekWire, "Amazon's DuckDB bet takes shape as AWS rebuilds Athena data service around the popular database," https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/，发布约 2026-12-01；检索 2026-12-03。公开预览；速度和成本数字为公司声称；2027 年 GA 及开源计划为公司披露。
[^ducklabs-close]: DuckLabs 公司网站（称 DuckLabs 于 2026 年 9 月加入 Amazon Web Services）, https://ducklabs.com/；Amazon.com, Inc.，Q3 2026 业绩公告，Form 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm，发布 2026-10-29；AWS News Blog，2026-08-31 每周综述（当时为已签署最终协议）, https://aws.amazon.com/blogs/aws/aws-weekly-roundup-welcome-ducklabs-to-the-team-agentic-resource-discovery-ard-and-more-august-31-2026/；InfoQ, "Amazon acquires DuckLabs," https://www.infoq.com/news/2026/10/amazon-acquires-ducklabs，发布 2026-10-17；检索 2026-12-30。具体完成日期未披露。
[^duck-cal]: DuckDB, "Release calendar," https://duckdb.org/release_calendar，持续更新的文档；检索 2026-12-03（DuckDB 2.0.1 LTS 列于 2026-11-20；1.5.x 支持延长至 2027 年 3 月）。
[^ch-xata]: ClickHouse blog, "ClickHouse Managed Postgres is generally available, and ClickHouse acquires Xata," https://clickhouse.com/blog/managed-postgres-ga-xata-acquisition，发布 2026-11-09；Runtime Wire, "ClickHouse acquires Xata and ships Managed Postgres as it builds beyond analytics," https://runtimewire.com/article/clickhouse-acquires-xata-and-ships-managed-postgres-as-it-builds-beyond，约 2026-11-09；检索 2026-12-03。条款未披露；GA 和预览标签为公司披露。
[^ch-aws]: ClickHouse blog, "ClickHouse expands AWS strategic collaboration to scale unified enterprise AI data stack," https://clickhouse.com/blog/clickhouse-expands-aws-strategic-collaboration-scale-unified-enterprise-ai-data-stack，发布 2026-11-23；检索 2026-12-03。公司披露的框架协议（五年内超过 $1.5B），并非披露的承诺消费额度。
[^tdc-q3]: Teradata Corporation, Form 8-K Ex. 99.1, Q3 2026 results, https://www.sec.gov/Archives/edgar/data/0000816761/000162828026071034/tdc09302026exhibit991.htm，发布 2026-11-05；检索 2026-12-03（经由 refresh note r1-public 和 `data/company_financials.csv`）。收入为 GAAP；ARR 为公司披露的 KPI；利润率为非 GAAP；指引为公司指引。
[^tdc-brand]: Teradata, "Introducing the Teradata Autonomous Knowledge Platform," https://www.teradata.com/press-releases/2026/introducing-the-autonomous-knowledge-platform，发布 2026-05-07；Teradata, "Teradata Autonomous Knowledge Platform Reaches General Availability Across Cloud and On-Premises," https://www.teradata.com/press-releases/2026/teradata-autonomous-knowledge-platform-availability，发布 2026-07-15；产品页面, https://www.teradata.com/platform/cloud；VantageCloud 与 AI Factory 的更名见 IT Leaders（Impress，日文，媒体报道）, https://it.impress.co.jp/articles/-/29384；检索 2026-12-30。
[^tdc-otf]: Teradata, "Open Table Formats," https://www.teradata.com/platform/open-table-formats，持续更新的文档；检索 2026-12-30。公司披露。
[^tdc-lynrock]: Teradata，关于合作协议的 Form 8-K, https://www.sec.gov/Archives/edgar/data/816761/000162828026007274/tdc-20260210.htm，提交 2026-02-11；Lynrock Lake，Schedule 13D 修订, https://www.sec.gov/Archives/edgar/data/816761/000092189526000319/primary_doc.xml（10.0%，2026-02-12）与 https://www.sec.gov/Archives/edgar/data/816761/000092189526001779/primary_doc.xml（6.6%，2026-07-08）；2027 年董事提名窗口见 2026 年委托书, https://www.sec.gov/Archives/edgar/data/816761/000081676126000011/tdc-20260325.htm；检索 2026-12-30。停购条款于 12 月中旬到期系我们依据协议条款推算。
[^pltr-q3]: Palantir Technologies Inc., Form 8-K Ex. 99.1, Q3 2026 results, https://www.sec.gov/Archives/edgar/data/0001321655/000132165526000045/a2026q3ex991pressrelease.htm，发布 2026-11-02；检索 2026-12-03（经由 refresh note r1-public 和 `data/company_financials.csv`）。收入及分部收入为 GAAP；调整后营业利润率为非 GAAP；FY2026 指引为公司指引。
[^pltr-iceberg]: Palantir，Foundry 文档, "Iceberg tables," https://www.palantir.com/docs/foundry/data-integration/iceberg-tables，以及 "Iceberg tables: Overview," https://www.palantir.com/docs/foundry/iceberg/overview，持续更新的文档；检索 2026-12-30。
[^pltr-10k]: Palantir Technologies Inc., Form 10-K for FY2025（自然年）, https://www.sec.gov/Archives/edgar/data/1321655/000132165526000011/pltr-20251231.htm，提交 2026-02-17；检索 2026-12-30。训练营与试点起初以免费或低价提供。
[^cloudera-taikun]: Cloudera, "Cloudera Acquires Taikun to Deliver Cloud Experience to Data Anywhere for AI Everywhere," https://www.cloudera.com/about/news-and-blogs/press-releases/2025-08-04-cloudera-acquires-taikun-to-deliver-cloud-experience-to-data-anywhere-for-ai-everywhere.html，发布 2025-08-04；检索 2026-12-03。条款未披露。
[^cloudera-ma]: Cloudera, "Cloudera Makes Bold Bet on Strategic Acquisition of Verta's Operational AI Platform," https://www.cloudera.com/about/news-and-blogs/press-releases/2024-06-03-cloudera-acquires-verta.html，发布 2024-06-03；Cloudera via GlobeNewswire（AAP）, "Cloudera to Acquire Octopai's Platform…," https://www.aap.com.au/aapreleases/globenewswire9273697/，发布 2024-11-14（当时预计当月底前完成）；检索 2026-12-30。两份新闻稿均未给出价格。
[^dell-starburst]: Dell Technologies blog, "Two Years In: How Dell and Starburst are Removing the Data Bottleneck for Enterprise AI," https://www.dell.com/en-us/blog/two-years-in-how-dell-and-starburst-are-removing-the-data-bottleneck-for-enterprise-ai/，发布 2026（Dell Technologies World 2026）；Starburst blog, "Powered by Starburst: Dell AI Data Platform with NVIDIA," https://starburst.io/blog/starburst-dell-nvidia，2026；Futurum Group，对 Starburst Enterprise Intelligence Platform 的分析（2026-05-28），https://futurumgroup.com/?p=90705；检索 2026-12-03。性能数字和 GA 时间为厂商声称。
