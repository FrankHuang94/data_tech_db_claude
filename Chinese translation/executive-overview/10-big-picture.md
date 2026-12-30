=== ten A
title: 十件必须知道的事
lead: 整个行业可以压缩成一句话：数据变开放了，所以价值从“存放数据的地方”移到了“解释和管控数据的地方”。
refs: 0.2、8、27、37、39、44、45
src: Databricks 新闻稿 2026-08-13、2026-12-16；Snowflake 8-K 2026-12-02；Everpure 新闻稿 2026-11-18 与 10-Q（2026-06）；`data/ma_deals.csv`。

1. **数据行业干的是一件事：** 把业务系统里的记录搬到能分析的地方，解释清楚，再交给人或 AI 使用。每一层都有专门的公司。
2. **存算分离是过去十五年最重要的架构决定。** 数据放在便宜的对象存储里，算力按需开关。Snowflake 靠它起家，如今人人如此。
3. **开放格式赢了。** Parquet 文件加 Iceberg 或 Delta 表格式，让同一份数据可以被任何引擎读取。锁定不再来自文件。
4. **锁定上移到了目录。** 谁管理表的指针、权限和血缘，谁就站在每个引擎的必经之路上。这是当前最重要的控制点。
5. **两家独立平台领跑。** Databricks 年化运行率超过 $8B、增速超过 70%（公司披露，2026 年 12 月）；Snowflake 季度产品收入 $1.68B、增长 45%（GAAP，2026 年 8–10 月）。产品已高度趋同。
6. **云厂商既是房东又是对手。** Databricks 和 Snowflake 跑在 AWS、Azure、Google Cloud 上，付给它们成本，也和它们抢客户。
7. **AI 智能体成了新用户。** 它们查询更频繁、更不耐烦，还会自己创建数据库。它们最缺的是可信的上下文：定义、权限和血缘。
8. **中间层正在被买走。** Informatica、Confluent、Neon、Tabular、DuckLabs、Dremio 都已归入大平台；安全公司成了 2026 年末最大的买家。
9. **估值看增长，但只看增长不够。** 增速只解释上市可比公司约 30% 的估值差异（本书回归，2026-12-02），其余可能来自留存、利润结构和 AI 敞口（作者判断）。
10. **存储公司都在往上走。** Everpure 以 $125.0M 收购 1touch（GAAP，2026 年 5 月完成），买的是“认识数据”的能力，而不是查询引擎。先例提示买整个引擎风险最高；买元数据能力是否更好，仍待验证。

:::key
对外讲这个行业时，按这条线索展开就不会乱：**存储 → 格式 → 目录 → 引擎 → 语义 → 智能体**。越靠左越开放、越像大宗商品；越靠右越接近决策，争夺也越激烈。
:::

:::warn
最常被说错的三个数字：$8B 是 Databricks 的年化运行率，不是 GAAP 收入；$236B 是 2026-12-16 宣布的私募轮次估值，不是市值，公司未说明是投前还是投后；$190B 是 2026 年 8 月的上一轮，已经过时。
:::

=== numbers A
title: 关键数字一览
lead: 记住这 20 个数字和它们的口径，就能跟上大多数行业对话。
refs: 0.2、0.3、26、28、37、41
src: 各公司 2026 年 8–12 月财报与新闻稿；市场数据为 2026-12-02 收盘（早于 Snowflake Q3 财报）；Gartner 2025-05、2025-12。

## 平台与云

{{kpi4:
>$8B|Databricks 收入年化运行率，同比 >70%|公司披露，未经审计；2026 年 8–10 月
$236B|Databricks 最新一轮融资估值，8 月为 $190B|公司披露；2026-12-16 宣布
$1.68B|Snowflake 季度产品收入，同比 +45%|GAAP；Q3 FY2027（2026 年 8–10 月）
129%|Snowflake 净收入留存率（NRR）|公司披露；Q3 FY2027
$46.0B|AWS 季度收入，同比 +39%|GAAP 分部；2026 年 7–9 月
$30.7B|Google Cloud 季度收入，同比 +103%|GAAP 分部，含 TPU 系统销售；同期
+48%|Microsoft Azure 同比增速|GAAP；Q1 FY2027（2026 年 7–9 月）
$638B|Oracle 剩余履约义务（RPO）|公司披露；2026-11-30，上季度 $664B
}}

## 估值与交易

{{kpi4:
16.6x|Snowflake 的 EV/未来 12 个月收入|估算；2026-12-02
约 29.5x|Databricks 估值 ÷ 年化运行率|估算，与左侧不可直接比较
5.6x|24 家可比公司的估值倍数中位数，10 月为 6.7x|估算；2026-12-02
0.12x|增速每高 1 个百分点对应的倍数，R² = 0.30|本书回归，23 家公司
$43.9B|CrowdStrike 收购 Zscaler，数据集中最大交易|已披露，全股票，待完成
约 $11B|IBM 收购 Confluent，约 9.4x FY2025 收入|已披露；2026 年 3 月完成
$119.7B|2024 年全球数据库市场，2026 年预测 $161B|Gartner 估算 / 预测
$15B|ClickHouse 估值，ARR 超过 $250M|媒体报道；ARR 为公司披露
}}

## Everpure

{{kpi4:
$1.46B|季度收入，同比 +51%|GAAP；Q3 FY2027（截至 2026-11-01）
$5.20–5.21B|FY2027 收入指引，本财年第三次上调|公司指引；2026-11-18
约 7.0x|EV/未来 12 个月收入，市值 $37.19B|估算；2026-12-02
$125.0M|收购 1touch 的现金对价，约占市值 0.3%|GAAP（10-Q）；2026-05-07 完成
}}

:::note
**三处读数陷阱。** 一、云厂商的高增长主要来自 AI 算力，四家的财报都不单列数据产品收入。二、Snowflake 的倍数用上市公司企业价值除以指引推算的收入，Databricks 用私募股权估值除以自报运行率，分子分母都不同。三、估值普遍回落：10 月到 12 月间，24 家中有 18 家倍数下降。
:::

=== map A
title: 一页市场地图
lead: 行业可以画成九层。最大的几家公司都在试图占满全部九层，其余公司守住其中一两层。
refs: 0.2、25–34
src: `data/public_comps.csv`（2026-12-02）、`data/private_funding.csv`、`data/ma_deals.csv`。

{{stack:
9　智能体与应用|Palantir、Salesforce、ServiceNow、SAP、Workday|靠业务流程和写入权限取胜；Palantir 市值 $443B
8　AI 数据|Pinecone、Weaviate、Qdrant、Zilliz；Unstructured、Reducto；Scale AI、Mercor、Snorkel|Mercor $20B（公司披露，2026-11）；Scale AI 隐含约 $29B（媒体报道，2025-06）
7　语义层与 BI|Power BI、Tableau、Looker；Sigma、Omni、ThoughtSpot、Cube、AtScale|前端在商品化，业务定义在升值
6　管道与流处理|Fivetran + dbt Labs、Airbyte、Redpanda、Astronomer；Confluent（IBM）、Informatica（Salesforce）|整合最彻底的一层
5　分析平台与引擎|Databricks、Snowflake、ClickHouse、Starburst、Teradata；BigQuery、Redshift、Fabric|独立平台与云厂商正面竞争
4　运营型数据库|Oracle、MongoDB、Supabase、Redis、Cockroach Labs；Aurora、Spanner、HorizonDB|Postgres 成为新应用的默认选择
!3　目录与治理|Unity Catalog、Horizon / Polaris、Glue、Purview；Collibra、Atlan；Cyera、BigID、Varonis（Proofpoint）|当前的控制点。Everpure 借 1touch 进入
2　表格式与文件格式|Iceberg、Delta Lake、Hudi；Parquet、Arrow、Lance|开放标准，本身难以收费
!1　基础设施与对象存储|AWS、Azure、Google Cloud；Everpure、NetApp、Dell、VAST Data、MinIO|一切的底座；VAST $30B（公司披露，2026-04）
}}

:::cols c3
### 谁占得最满
**Microsoft、AWS、Google** 几乎每一层都有自家产品。**Databricks 和 Snowflake** 从第 5 层向上下延伸，已覆盖第 2 到第 9 层的大部分，但不拥有第 1 层。

|||
### 谁最脆弱
只做一个功能、又恰好处在平台扩张路径上的公司：独立向量数据库、独立连接器、独立目录。功能一旦变成免费赠品，定价权就没了。

|||
### 谁守得住
占据必经之路的（目录、身份），性能领先一个数量级的（ClickHouse），或者拥有业务写入权限的（SAP、Salesforce）。
:::/cols

:::ev
Everpure 的本业在第 1 层，通过 Data Intelligence（原 1touch）伸到第 3 层，Data Stream 和 PureKVA 触及第 8 层的一部分。第 4、5 层的公司既是工作负载来源，也是合作伙伴。
:::

=== journey A
title: 一个字节的旅程：从下单到 AI 回答
lead: 一笔订单要经过六到八个系统，AI 才能谈论它。几乎每一跳都换一种形态、晚一点到达，多数还会多出副本。
refs: 1、9、11、22
src: 延迟为全书第 1 章给出的典型量级，随实现方式变化很大；图为本册绘制。

{{pic:journey|同一笔订单的八种样子。前五步每步都留下副本，第 6 步只解释和把关，不复制数据。放大细看：第 1–2 步见 [[p:pic-internals]]，第 4 步见 [[p:pic-parquet]] 和 [[p:pic-commit]]，第 6 步见 [[p:pic-semantic]]，第 7 步见 [[p:pic-hnsw]]。}}

:::cols c2
### 为什么要搬这么多次
因为没有一种引擎能同时做好所有事。记账要快、要准、每次只动几行；分析要扫描几十亿行却只看几列；AI 检索要按“相似度”找内容。三种访问模式对磁盘、内存和索引的要求互相冲突，所以系统分家，管道应运而生。

|||
### 搬运的代价
每次复制都有四种成本：重复的存储、延迟、出错的机会，以及一次权限丢失。最后一项最常被忽视：数据离开源系统后，原来的访问控制往往没有跟着走。治理公司的生意就从这里来。
:::/cols

## 四种工作负载，四种脾气

| 工作负载 | 典型动作 | 对存储的要求 | 代表系统 |
|---|---|---|---|
| OLTP（交易） | 改几行，毫秒内完成，绝不丢失 | 小块随机读写，日志刷盘延迟要低 | Oracle、PostgreSQL、MySQL |
| OLAP（分析） | 扫描海量行，只看几列 | 大块顺序读，看吞吐 | Snowflake、BigQuery、Databricks SQL |
| 流处理 | 事件一到就处理 | 持续顺序写，保留数天 | Kafka、Flink |
| AI | 训练准备、嵌入、检索 | 吞吐与随机读并重 | Spark / Ray、向量索引、特征服务 |

:::key
2005 到 2020 年，技术栈因工作负载不同而**分化**；2020 年以后重新**聚合**。今天的大部分产品发布和并购，都在抢聚合之后那一层的控制权。
:::

:::ev
存储位于每一跳的下方，治理横跨每一跳。这两个横向层正是 Everpure 公开布局的位置，也解释了它为什么会对“数据从哪来、是什么、谁能看”感兴趣。
:::

=== value A
title: 价值为什么向上移动
lead: 当格式开放、存储便宜、引擎可以替换，能收溢价的就只剩“知道数据是什么意思、谁能用”的那几层。
refs: 7、8、14、39、44
src: 定价权高低为作者判断，用于示意，不是实测数据；交易金额见 `data/ma_deals.csv`。

{{dia:value_shift|技术栈越靠下越像大宗商品，越靠上越接近决策。格数只表示相对高低。}}

## 三段推理

1. **格式开放，文件不再锁人。** 过去数据存进 Oracle 或 Teradata，搬出来就要重做。今天一张 Iceberg 表可以同时被 Snowflake、Spark、Trino 和 DuckDB 读取，引擎之间可以比价。
2. **目录成为收费站。** 引擎可以换，但每个引擎都要先问目录：表的最新版本在哪、我有没有权限、给我一把临时钥匙。换目录意味着重建全部策略和血缘，成本高得多。
3. **智能体放大了“含义”的价值。** 人看到可疑数字会去问同事，智能体不会。模型本身在变便宜，而经过定义、授权、可追溯的数据并没有变便宜。

## 钱已经投了票

| 时期 | 争的是哪一层 | 标志性交易（口径） |
|---|---|---|
| 2024 | 表格式 | Databricks–Tabular，约 $2B（媒体报道） |
| 2025 | Postgres 与 AI 人才 | Databricks–Neon，约 $1B（媒体报道）；Snowflake–Crunchy Data，$164.5M（10-Q）；Meta–Scale AI 49%，$14.3B（媒体报道） |
| 2025–26 | 给智能体用的上下文 | Salesforce–Informatica，约 $8B（已披露）；IBM–Confluent，约 $11B（已披露） |
| 2026 | 安全与数据智能 | Everpure–1touch，$125.0M（GAAP）；Proofpoint–Varonis，约 $6.3B（2026-12-28 完成）；CrowdStrike–Zscaler，约 $43.9B（待完成） |

:::warn
“价值上移”不等于“底层没有价值”。底层规模巨大，且 AI 带来了新的性能需求：Everpure 的产品收入在 2026 年 8–10 月同比增长 77%（GAAP）。准确的说法是：底层赚的是规模和性能的钱，上层赚的是控制权的钱，两者的估值逻辑不同。
:::

:::note
**反方观点也要会讲。** 目录接口同样在标准化（Iceberg REST、Apache Polaris），目录本身也可能商品化。本书仍倾向于目录会攫取价值，因为 API 开放并不会带走已经写好的策略、血缘和业务含义。如果企业更换目录变得像更换引擎一样常见，这个判断就错了。
:::
