=== dbx1 D
title: Databricks（一）：从托管 Spark 到 AI 数据平台
toc: Databricks（一）：产品、规模与收入
lead: 一份开放格式的数据、多个引擎、一个治理层。它用这个主张，把数据工程、数仓、AI 和运营数据库装进了同一个平台。
refs: 25、27
src: Databricks 新闻稿 2026-02-09、2026-08-13 及此前各轮；CNBC、Bloomberg、WSJ 2026-11 至 12 月（洽谈）；`data/ch25_databricks_runrate.csv`。

:::cols c21
### 一分钟认识它
- 2013 年由 UC Berkeley 的七位 Spark 创造者创立，总部旧金山，**私营**；CEO Ali Ghodsi。
- 财年截至 1 月 31 日。客户超过 20,000 家（公司披露）。
- 数据留在客户自己的云存储桶里，格式是 Delta 或 Iceberg。
- 收入单位是 **DBU**，相当于“处理能力的千瓦时”，不同工作负载单价不同。

|||
{{stack:
智能体与应用|Agent Bricks、Genie
!Unity Catalog|权限、血缘、模型
引擎|Spark、Photon、Lakebase
开放表|Delta、Iceberg
}}
:::/cols

{{chart:runrate|两条线口径不同，只能看趋势。Databricks 是自报的下限值，且经典模式不含客户付给云厂商的虚拟机费用；Snowflake 是 GAAP 产品收入，含基础设施成本。Databricks 的 2024-07 与 2025-01 两点是公司当时的预测值，前者经媒体报道。}}

## 收入由什么构成（公司披露的年化运行率）

| 业务 | 规模 | 时间 | 意味着什么 |
|---|---|---|---|
| 总计 | >$7B，同比 >80% | 2026 年 5–7 月 | 11 月 CEO 口头描述增速为“每年 70% 到 80%”（媒体报道） |
| 数据仓库 | >$1.5B | 2026-07 | 直接进攻 Snowflake 的主场 |
| AI 产品 | >$1.4B | 2026-01 | 2023 年收购 MosaicML 是起点，但数字涵盖全部 AI 产品 |
| Lakebase（Postgres） | >$100M | 2026-07 | 2025 年收购 Neon 后一年多做到 |

净收入留存率超过 140%，超过 800 家客户年化支出超过 $1M（公司披露，2026-01）。最近披露的全年收入约 $2.6B（截至 2025 年 1 月的财年，媒体报道）。

{{chart:dbx_valuation|历轮投后估值（公司披露）。20 个月从 $62B 到 $190B。媒体报道的 $225–232B 洽谈尚未交割，未画入。}}

:::warn
不要说“Databricks 收入 $7B”。正确说法是“披露的收入年化运行率超过 $7B，未经审计”。它从未发布 GAAP 报表，也没有公开的 S-1。
:::

=== dbx2 D
title: Databricks（二）：并购、多空与和存储的交点
toc: Databricks（二）：并购与多空逻辑
lead: 它靠收购补齐平台支柱：AI、开放格式、Postgres。估值成立的前提是高增长和软件级毛利率能同时持续。
refs: 25、39
src: `data/ma_deals.csv`；PitchBook 分析（Morningstar 转载）经全书第 25 章；Databricks 与 Everpure 博客 2026-06。

## 三笔关键收购，三个控制点

| 时间 | 标的 | 金额（口径） | 买到了什么 | 结果 |
|---|---|---|---|---|
| 2023-06 | MosaicML | $1.3B（已披露，含留任激励） | 大模型训练平台与团队 | 并入 AI 产品线；该线年化运行率 >$1.4B，并非都来自 MosaicML |
| 2024-06 | Tabular | 约 $2B（媒体报道） | Iceberg 创始团队 | 格式之争降温，竞争转向目录 |
| 2025-05 | Neon | 约 $1B（媒体报道） | 无服务器 Postgres | 成为 Lakebase |

此外还收了 Arcion（CDC）、Tecton 资产（特征服务）、Mooncake 和 Electric（Postgres 生态，后者已宣布、未见完成公告）、Panther（安全）、Row Zero（电子表格）。在全书数据集中，它以 16 笔成为最活跃的买家。

:::cols c2
### 看多逻辑
1. **规模化后仍在加速**，超过 $5B 后还能提速的软件公司极少。
2. **握有 AI 控制点**：Unity Catalog 已管到模型、函数和智能体流量。
3. **开放格式降低采购阻力**：“数据留在你自己的桶里”。
4. **产品越多，留存越高**：每个新产品都是同一份合同上的又一块电表。
5. **高估值股票就是收购货币**，不用面对季度审视。

|||
### 看空逻辑
1. **数字未经审计**，年化运行率定义未公开。PitchBook 曾估算其经营价值约 $68.7B。
2. **毛利率会被稀释**：转向无服务器后，云成本计入自己账上。Snowflake 的 72.6% 是现实参照。
3. **开放是双刃剑**：客户换引擎也更容易。
4. **Microsoft 既是渠道又是对手**：Azure Databricks 与 Fabric 并存。
5. **股权激励悬而未决**：“自由现金流为正”没有扣除它。
:::/cols

## 估值怎么看

$190B 约为年化运行率的 27 倍；按洽谈价约为 32–34 倍。除以增速后，每个增长点约 0.34 倍，与 Snowflake 的约 0.39 倍接近。换句话说，**市场给两家的“增长单价”差不多，分歧在于增长能维持多久、利润率最终落在哪里**（估算，口径不可直接比较）。

| 上市情景（作者估算，估值区间有重叠） | 概率 | 要点 |
|---|---|---|
| 看多 | 约 25% | 2027–28 年以不低于洽谈价上市，审计后增速仍 ≥50% |
| 基准 | 约 50% | 2027–28 年以约 $150–230B 上市，毛利率低于 80% |
| 看空 | 约 25% | 推迟到 2028 年后，或明显低于 $190B 上市，倍数向 Snowflake 靠拢 |

:::note
**接下来盯什么：** Q3 年化运行率、新一轮融资是否交割及优先权条款、S-1 何时公开、无服务器占比与其毛利率。
:::

:::ev
Databricks 不能本地部署，但 2026 年 6 月推出 **Storage Ecosystem**，让工作区通过 OpenSharing 协议就地治理和查询本地对象存储中的表。Everpure 是首发合作伙伴，连接器自 2026-06-09 起私有预览，截至 2026-12-03 未发现正式可用公告；同为首发伙伴的 MinIO 已正式可用，并获评 2026 年度 ISV 存储合作伙伴。
:::

=== snow1 D
title: Snowflake（一）：重新加速的上市标杆
toc: Snowflake（一）：架构、收入与增长
lead: 它把存算分离做成了云数仓的标准架构，如今用同一块电表给数据共享、Postgres 和 AI 计费，增长连续四个季度加速。
refs: 26、36
src: Snowflake 8-K 2026-12-02、10-K FY2026；`data/company_financials.csv`；市场数据 2026-12-02 收盘（早于财报）。

:::cols c21
### 一分钟认识它
- 2012 年由两位前 Oracle 工程师与 Vectorwise 联合创始人创立；2020 年 9 月上市（NYSE: SNOW）。
- CEO Sridhar Ramaswamy（2024 年 2 月起，随 Neeva 收购加入）；CFO Brad Floering（2026-12-01 起，15 个月内第二次换帅）。
- 全托管：客户看不到服务器，只看到账单上的 **credit**。
- 财年截至 1 月 31 日。

|||
{{stack:
云服务层|优化器、元数据、权限
虚拟仓库|按秒计费的计算集群
!存储|自有微分区，或 Iceberg 表
}}
:::/cols

{{kpi4:
$1,681.7M|产品收入，+45%|GAAP；Q3 FY2027
129%|净收入留存率，上季度 126%|公司披露
906 家|过去 12 个月产品收入超过 $1M 的客户，+32%|公司披露
$6,232M|FY2027 产品收入指引，+39%|公司指引，第三次上调
}}

{{chart:snow_growth|左：增速从三位数降到 29%，再回到 45%。右：NRR 触底后回升。橙色为 FY2027 各季度（FY2027 = 2026 年 2 月至 2027 年 1 月）。}}

## 怎么赚钱：一块电表量所有东西

1. 客户预先承诺一笔额度，按版本以每 credit 约 $2、$3 或 $4 购买（美国东部标价）。
2. 计算集群开着就消耗 credit：最小号每小时 1 个，每升一档翻倍。
3. **消耗时才确认收入。** 签了大合同不等于有收入；客户优化查询，收入就会放缓。

这解释了 2022–2023 年的教训：客户集体省钱，NRR 从 178% 一路降到 131%。公司自己的性能升级也曾让 FY2023 收入少约 $97M（公司指引假设）。

:::cols c2
### 剩余履约义务（RPO）
$9.57B，同比 +21%，约 55% 预计 12 个月内确认（GAAP）。前两个季度客户**消耗**快于**续签**，RPO 从 $9.77B 降到约 $9.0B；Q3 续约跟上后回升。但同比增速仍低于收入，要看 Q4 续约季能否延续。

|||
### 战略转向
过去靠专有存储锁定客户；如今主动支持 Iceberg，把目录 Polaris 捐给 Apache。它赌的是：放弃一部分存储收入，换来更多计算和 AI 工作负载。目前的加速支持这个判断。
:::/cols

:::key
读 Snowflake 的财报，按这个顺序：产品收入增速 → NRR → 下季指引 → RPO → 产品毛利率 → 股权激励占比。
:::

=== snow2 D
title: Snowflake（二）：利润质量、并购与多空
toc: Snowflake（二）：利润质量与多空逻辑
lead: 争议不在增长，而在利润的质量：非 GAAP 盈利 16.6%，GAAP 亏损 12.9%，中间几乎全是股权激励。
refs: 26、36、39
src: Snowflake 8-K 2026-12-02（调节表）、10-K FY2026；`data/ma_deals.csv`；倍数取 2026-12-02 收盘。

{{chart:snow_bridge|Q3 FY2027 营业利润率：从 GAAP 到非 GAAP（占收入百分比，由公司调节表计算）。}}

:::cols c2
### 股权激励是真实成本
FY2026 股权激励费用 $1,599.5M，占收入 34%，超过当年约 $1.19B 的调整后自由现金流。好消息是比例在降：FY2025 为 41%，最近一季约 26%（本书计算）。

|||
### AI 在压低毛利率
产品毛利率（非 GAAP）从一年前约 76% 降到 72.6%，全年指引下调到 73.5%。AI 推理要付 GPU 和第三方模型的钱。收入在加速，每一美元收入的毛利在变薄。
:::/cols

:::cols c2
### 看多逻辑
1. 约 $6B 年化规模上重新加速到 45%，指引三次上调。
2. 智能体需要受治理的数据，它已经替客户管好了最重要的那部分。
3. 拥抱 Iceberg 消除了竞标中最大的反对理由。
4. 经营杠杆可见：非 GAAP 利润率从 10.5% 升到 16.6%。
5. 审计过的数字，按增长调整后与 Databricks 估值接近。

|||
### 看空逻辑
1. 数据放进 Iceberg 后，任何引擎都能来竞标。
2. AI 收入的毛利率更低，占比越高综合毛利越薄。
3. GAAP 仍亏损，回购主要用来抵消稀释。
4. 效率升级会再次变成收入逆风。
5. 向 AWS、Azure 采购算力，又和它们竞争。
6. 15 个月内两次更换 CFO。
:::/cols

## 收购：买能力，而且买得便宜

| 时间 | 标的 | 金额 | 用途 |
|---|---|---|---|
| 2022-03 | Streamlit | $800M（已披露） | Python 数据应用 |
| 2023-05 | Neeva | $185.4M（10-Q） | AI 搜索团队，带来了现任 CEO |
| 2025-06 | Crunchy Data | $164.5M（10-Q；媒体曾报道约 $250M） | Snowflake Postgres |
| 2026-02 完成 | Observe | $596.2M 初步对价（10-K；媒体曾报道约 $1B） | 可观测性 |
| 2026-06 完成 | Natoma | $128.3M（10-Q） | 智能体与 MCP 网关 |

**给交易人的提醒：** 媒体报道的价格两次明显高于申报文件。用先例定价时，优先采用 10-Q 和 10-K 的数字。

:::cols c2
### 双向承诺正在成为常态
Snowflake 承诺五年内在 AWS 花 $6B，并在约五年内向 Azure 投入“数十亿美元”；作为交换，云厂商的销售帮它卖。Oracle 也宣布将在 OCI 上以第一方服务提供 Snowflake（2026-10 宣布，无上线日期）。均为公司披露。

|||
### 接下来盯什么
AI 用量占比及其毛利率；Q4 续约季的 RPO；产品毛利率能否止跌；股权激励占收入能否降到 20% 左右；新 CFO 的指引风格。
:::/cols

:::ev
Snowflake 只在公有云计算，但其文档支持通过外部 stage 和外部表访问 S3 兼容存储，Pure Storage 曾列在兼容厂商名单上。Snowflake 声明不自行验证第三方产品；FlashBlade 在新版“经测试且合规”要求下的状态，以及 Iceberg 外部卷的支持范围，均**待核实**。与 Databricks 不同，目前没有发现对等的存储合作伙伴计划。
:::

=== h2h D
title: 正面交锋：Databricks 对比 Snowflake
toc: Databricks 与 Snowflake 正面对比
lead: 起点不同，终点相同。真正的差别只剩三处：数据默认放在哪、谁的目录更广、谁的数字经过审计。
refs: 27
src: 两家公司 2026 年 8–12 月披露；市场数据 2026-12-02；第三方标价汇编 2026；工作负载判断为作者观点。

| | Databricks | Snowflake |
|---|---|---|
| 起家客户 | 数据工程师、数据科学家 | 分析师、财务 |
| 状态 | 私营，无 GAAP 报表 | 上市，季度申报 |
| 最新规模 | 年化运行率 >$7B（公司披露，5–7 月） | 季度产品收入 $1.68B，年化约 $6.7B（GAAP，8–10 月） |
| 增速 | >80%（公司披露） | 产品收入 +45%，总收入 +43%（GAAP） |
| 净收入留存率 | >140%（定义未公开） | 129% |
| 价值 | $190B 投后股权估值 | 市值 $105.30B，企业价值 $106.66B |
| 倍数 | 约 27x 年化运行率 | 16.6x 未来 12 个月收入 |
| 默认数据位置 | **客户自己的**对象存储 | **Snowflake 托管**存储，也支持 Iceberg |
| 目录 | Unity Catalog，管到文件、模型、智能体 | Horizon，加捐给 Apache 的 Polaris |
| 计价单位 | DBU，按工作负载定价 | Credit，按版本定价 |
| 云基础设施费用 | 经典模式不含，客户另付；无服务器含 | 始终包含 |
| 运营数据库 | Lakebase（Neon） | Snowflake Postgres（Crunchy Data） |
| 本地存储 | Storage Ecosystem 正式计划 | S3 兼容支持，无正式计划 |

:::note
**价格真的差很多吗？** 按标价，两家最小的无服务器 SQL 单元都约 $3 每小时（$3.00 对约 $2.80）。实际差异来自运行多久、多快自动停机，以及谈到多少折扣。
:::

## 谁赢哪种工作负载（作者判断）

| 工作负载 | 目前占优 | 什么会改变局面 |
|---|---|---|
| 大规模数据工程 | **Databricks** | Snowflake 的 Openflow 与动态表成熟 |
| 机器学习与训练 | **Databricks** | 客户把微调交给模型公司 |
| BI 与 SQL 数仓 | **Snowflake** | Databricks SQL 持续赢得迁移 |
| 数据共享与市场 | **Snowflake** | OpenSharing 成为跨平台标准 |
| 运营型 Postgres | Databricks 略胜 | Snowflake 靠镜像同步留住存量客户 |
| 治理与目录 | Databricks 略胜 | 云厂商目录，或 Polaris 互操作 |
| 业务用户的智能体 | **胶着** | 谁拥有智能体信任的语义层 |

:::cols c2
### 估值差距怎么解释
倍数看上去 27 对 16.6，差很远。除以增速后约为 0.34 对 0.39，几乎持平。差异主要来自增速，而不是市场对其中一家更偏爱。前提是你相信 Databricks 自报的数字。

|||
### 客户往往两家都用
大企业常见的做法是 Databricks 负责加工和 AI，Snowflake 负责报表和共享，中间用 Iceberg 打通。所以“谁会赢”在很多账户里是份额问题，不是生死问题。
:::/cols

:::ev
对存储厂商而言，格式中立、同时服务两家，是显而易见值得评估的选项：目标是同一份本地 Iceberg 或 Delta 表供两边读取。但目前都未到正式可用：Databricks 一侧的 Everpure 连接器仍是私有预览；Snowflake 一侧经 S3 兼容外部卷读取的支持范围**待核实**。
:::

=== hyperscalers D
title: 超大规模云厂商：最大的数据库公司
toc: 超大规模云厂商
lead: 四家云厂商各有整套数据栈，把目录和同步几乎免费送出，目的是把数据和算力留在自己的计费表上。
refs: 28
src: Amazon 8-K 2026-10-29；Alphabet 8-K 2026-10-28；Microsoft 2026-10、Oracle 2026-09（媒体报道）；各厂商大会公告 2026-10 至 12 月。

{{chart:cloud|最新季度云收入与增速。AWS、Google Cloud 为 GAAP 分部收入；Azure、OCI 为媒体对公司公告的报道。各家财年与统计范围不同：Google Cloud 含 Workspace 和 TPU 销售，OCI 只含基础设施。Azure 的 $33.2B 仅见于二手报道，待核实。}}

| | AWS | Google Cloud | Microsoft | Oracle |
|---|---|---|---|---|
| 核心资产 | S3，事实上的行业底座 | BigQuery 与 Spanner | Power BI、Microsoft 365 的分发力 | 关键业务数据库存量 |
| 数仓 / 湖仓 | Redshift、Athena、S3 Tables | BigQuery、BigLake | Fabric、OneLake | Autonomous AI Lakehouse |
| 运营数据库 | Aurora、DynamoDB、DSQL | AlloyDB、Spanner | Azure SQL、Cosmos DB、HorizonDB | AI Database 26ai、Exadata |
| 目录 | Glue、SageMaker Catalog | Knowledge Catalog | OneLake 目录、Purview | OCI Data Catalog |
| 智能体平台 | Bedrock、AgentCore | Gemini Enterprise | Foundry、Copilot、Fabric IQ | 库内智能体 |
| 对两大平台 | 托管方兼对手；拥有 DuckLabs | 托管方兼对手；与 Unity 联邦 | Azure Databricks 为第一方 | 三大云都有其数据库；计划转售 Snowflake |

:::cols c3
### 怎么赚钱
目录和零 ETL 复制便宜甚至免费，因为它们能把工作负载吸过来。真正赚钱的是背后的计算、存储和网络。

|||
### 怎么竞争
**捆绑**：一份合同全包。**第一方位置**：控制台默认选项。**承诺额度**：客户已承诺的消费可以直接抵扣。

|||
### 怎么合作
Databricks 和 Snowflake 是它们的大客户，也在云市场上架。于是同一位客户经理，可能既卖自家产品，也卖对手产品。
:::/cols

## 2026 年秋季的新动作

- **AWS**：Athena on DuckDB 预览；应用可用 PutRows 直接把行写入 S3 上的 Iceberg 表。
- **Microsoft**：Azure HorizonDB（横向扩展的 Postgres）正式可用；Azure Databricks 可原生使用 OneLake 存储。
- **Google**：Knowledge Catalog 语义模型正式可用，能读懂 Databricks、Snowflake 和 dbt 里的定义。
- **Oracle**：湖仓支持对 Iceberg 完整读写；宣布将以第一方服务提供 Snowflake。

:::warn
不要把云收入的高增长当成数据产品的增长。四家的财报都不单列数据库或分析收入（Microsoft 仅在电话会上说过 Fabric 年化运行率超过 $2B），2026 年的提速主要来自 AI 算力。Oracle 的 $664B RPO 也主要是 AI 基础设施合同，伴随着过去 12 个月 −$28.7B 的自由现金流（非 GAAP）。
:::

:::ev
云厂商在对象存储层直接竞争，同时也是渠道：Everpure Cloud 原生运行在 Azure 上。对 Everpure 有利的反向力量是数据主权和本地 AI，但云厂商也在用主权区域和本地版本抢这部分需求。
:::

=== oltp D
title: 运营型数据库：年金、开源标准与新房东
toc: 运营型数据库厂商
lead: Oracle 靠存量收“年金”，MongoDB 是唯一成规模的独立上市公司，其余几乎都建立在 Postgres 上，或已经被收购。
refs: 29、38
src: MongoDB 8-K 与 10-Q 2026-12-01；Oracle 2026-09；`data/ma_deals.csv`；倍数 2026-12-02（估算）。

:::cols c3
### Oracle
市值 $334B，FY2027 收入指引至少 $90B（公司指引）。数据库收入主要是几十年存量的支持费，像年金。战略新招是把自家数据库放进 AWS、Azure、Google 的机房。

|||
### MongoDB
季度收入 $781.7M，+24%（GAAP，Q3 FY2027）；云服务 Atlas +29%，占约 77%。估值约 6.4 倍未来收入。CEO CJ Desai 于 2026-09-28 离职加入 Meta，前任 Dev Ittycheria 临时回归。

|||
### Postgres 阵营
不是一家公司，而是一个标准。许可宽松，所有云都能托管；扩展机制能吸收向量、地理、时序等新类型。Supabase 估值 $10.5B（媒体报道，2026-06）。
:::/cols

## Postgres 圈地：18 个月里的连续动作

| 时间 | 动作 | 金额（口径） |
|---|---|---|
| 2025-05 | Databricks → Neon | 约 $1B（媒体报道） |
| 2025-06 | Snowflake → Crunchy Data | $164.5M（10-Q） |
| 2026-06 | Supabase 融资 | 投后 $10.5B（媒体报道） |
| 2026-11 | ClickHouse → Xata | 未披露 |
| 2026-11 | Azure HorizonDB 正式可用 | 自研 |

**为什么是 Postgres？** 新应用默认用它，AI 编程工具也默认用它。掌握 Postgres，就掌握了新数据产生的第一个地方，之后自然流进自家的分析平台。

:::cols c2
### MongoDB 反向出击
2026-11-16 完成收购分析引擎 Firebolt，现金对价约 $164M（扣除所获现金，10-Q），远低于其 2022 年约 $1.4B 的估值。这是数据集中首笔“交易型数据库收购分析型引擎”，说明交易与分析的融合（HTAP）是双向的。

|||
### 没有自有云的独立厂商多已卖掉
DataStax 归 IBM，Couchbase 归私募 Haveli（约 $1.5B），SingleStore 归 Vector Capital。教训很清楚：开源数据库若不能把托管云做成主业，规模上不去，也守不住。
:::/cols

## 许可证是定价工具，不是道德问题

MongoDB（2018）、Cockroach Labs（2019、2024）、Redis（2024）先后收紧许可，阻止云厂商直接转售。AWS 和 Google 随即支持 Redis 的分叉 **Valkey**，Redis 在 2025 年又加回开源许可。经验法则：**云厂商在这个项目上赚得越多，分叉来得越快。**

:::key
评估运营型数据库公司时，先看云服务收入占比及其增速。Atlas 占比从 FY2024 的 66% 升到约 77%，这条曲线几乎就是它的估值故事。
:::

:::ev
运营数据库是 FlashArray 的传统主场。云托管与“存储分离”的 Postgres 会侵蚀一部分块存储需求；机会在于 Kubernetes 上的数据库服务（Portworx）、秒级克隆，以及以对象存储为后端的新架构。
:::

=== movement D
title: 数据移动公司：18 个月被买空的一层
toc: 数据移动与流处理公司
lead: Informatica、Confluent、Fivetran 与 dbt 相继易主或合并。买家要的不是管道，而是给智能体用的可信上下文。
refs: 30、10、11
src: 交易公告与完成公告（2025-05 至 2026-06）；Confluent 10-K FY2025；Salesforce 8-K 2026-12-02；倍数为本书计算。

| 交易 | 价格 | 收入基数与倍数（估算） | 完成 | 买家的理由 |
|---|---|---|---|---|
| Salesforce → Informatica | 约 $8B 股权价值 | FY2024 收入 $1.64B，约 4.9x | 2025-11-18 | 目录、主数据和集成，支撑 Agentforce |
| IBM → Confluent | 约 $11B 企业价值 | FY2025 收入 $1,166.7M，约 9.4x | 2026-03-17 | 给 watsonx 与智能体的实时数据 |
| Fivetran + dbt Labs | 全股票，无公开价格 | 合并 ARR“接近 $600M”（公司披露） | 2026-06-01 | 从接入到定义的中立层 |

:::cols c2
### 为什么一起卖
1. 平台捆绑了“够用”的连接器。
2. 按连接和按流量计价承受压力。
3. 客户厌倦了把十个工具拼在一起。
4. 2021 年的高估值需要出口。
5. 智能体需要集成、受治理的上下文，单点工具给不了。

|||
### 倍数差异说明什么
Confluent 增长 21%，拿到 9.4 倍；Informatica 增长不到 3%，拿到约 5 倍。**在同一层里，每多一个增长点大约值 0.25 倍收入**（两点估算、价值口径不同，仅供直觉）。2018 年 MuleSoft 曾拿到约 22 倍，那是另一个时代。
:::/cols

## 收购后表现：Informatica 的第一份成绩单

Salesforce 在 Q3 FY2027（2026 年 8–10 月）披露 Informatica 贡献 $470M 收入，约占公司 13% 增速中的 4.6 个百分点；剔除后增长约 9%（本书计算）。同一季度，Salesforce 停止披露 Agentforce 加 Data 360 的 ARR，改为披露一条更宽的 GAAP 收入线（“Data 360、平台及其他”，$3.70B，按固定汇率 +26%，含 Informatica、MuleSoft、Tableau）和用量指标。**外部因此更难判断内生增长。**

## 还独立的公司

| 公司 | 最近价格（口径） | 特点 |
|---|---|---|
| Airbyte | $1.5B（公司披露，2021-12） | 开源，700+ 连接器，可自托管 |
| Redpanda | $1B（公司披露，2025-04） | 兼容 Kafka 的高性能实现 |
| Matillion | $1.5B（媒体报道，2021-09） | 可视化 ELT，转向智能体 |
| Astronomer | $775M（媒体报道，2025-05） | 托管 Airflow |

多数估值停留在 2021 年，可视为潜在标的，但卖方预期往往也停在那一年。

:::warn
把 Fivetran 与 dbt 的“接近 $600M”称为收入是错的。它是公司披露的合并 ARR，不是 GAAP 收入，两家也从未公布经审计的合并报表。
:::

:::ev
流数据的长期保留正移向对象存储，而数据移动工具决定表落在哪里。值得评估的选项包括：与无盘 Kafka 引擎做认证，以及与可自托管的摄取工具共建“落地区”参考设计。IBM 既是潜在伙伴，也是存储对手。
:::

=== challengers D
title: 实时分析、挑战者与传统平台
toc: 实时分析、挑战者与传统平台
lead: 智能体带来大量小而急的查询，让实时引擎变得重要。但真正突围成规模的独立公司只有 ClickHouse，其余多数已低价出售。
refs: 31、23
src: 公司披露、SAP 半年报 2026-07、MongoDB 10-Q；MotherDuck / PVLDB 2024；`data/public_comps.csv` 2026-12-02；`data/private_funding.csv`。

| | 云数据仓库 | 实时分析引擎 | 进程内引擎 |
|---|---|---|---|
| 代表 | Snowflake、BigQuery、Databricks SQL | ClickHouse、Druid、Pinot | DuckDB |
| 典型延迟 | 数秒到数分钟 | 亚秒 | 亚秒，数据量在单机以内 |
| 快的秘诀 | 弹性扩容 | 写入时就排序、预聚合、建索引 | 不走网络，直接读文件 |
| 典型用途 | 财务报表、历史分析 | 客户仪表盘、监控、广告竞价 | 笔记本、嵌入应用、智能体沙箱 |

**为什么现在重要：** 智能体回答一个问题可能连发八次查询，每次 5 秒就是 40 秒，每次 0.2 秒则不到 2 秒。而且大多数查询其实很小：对 Amazon Redshift 公开数据的分析显示，只有约 0.03% 的查询扫描超过 10 TB。

| 公司 | 是什么 | 状态与价格（口径） | 该记住的一点 |
|---|---|---|---|
| **ClickHouse** | 开源实时分析引擎 | $15B（媒体报道，2026-01）；ARR >$250M（公司披露） | 可观测性和 AI 遥测推动增长；反向收购 Xata |
| **DuckDB** | 进程内分析引擎 | DuckLabs 归 AWS（未披露） | 开源项目由基金会持有，MIT 不变 |
| **Starburst** | Trino 商业版，联邦查询 | $3.35B（媒体报道，2022-02） | 最大的独立 Trino 厂商；被 Dell 内嵌 |
| **Dremio** | Iceberg 湖仓引擎 | 归 SAP，约 €0.5B 现金（SAP 半年报） | 约为 2022 年估值 $2B 的 0.3 倍 |
| **Firebolt** | 高并发云数仓 | 归 MongoDB，约 $164M（10-Q） | 约为 2022 年 $1.4B 估值的 0.18 倍（按股权价值约 $249M） |
| **Teradata** | 传统企业数仓 | 市值 $3.24B，约 1.7x 收入 | 收入 −4%；价值股逻辑 |
| **Cloudera** | Hadoop 时代的幸存者 | 私募持有，2021 年 $5.3B 私有化 | 主打混合与受监管数据 |
| **Palantir** | 以“本体”为核心的运营平台 | 市值 $443B，约 51x 未来收入 | 收入 +96%；不是数仓，而是决策系统 |

:::cols c2
### ClickHouse 凭什么突围
- **性能差距是数量级的**，而不是百分之二十。
- 选了平台不擅长的工作负载：海量遥测、毫秒响应。
- 开源获客，云服务变现，客户超过 4,000 家。
- 与 AWS 签下五年框架协议，将投入超过 $1.5B（公司披露，2026-11），用承诺换渠道。

|||
### 其他人为什么没有
“更快的 SQL 数仓”不足以支撑独立公司。Snowflake 和 Databricks 只要追到八成，客户就不愿再多养一个系统。Dremio、Firebolt 的结局说明：**在平台的主战场上，性能优势会很快被抹平。**
:::/cols

:::key
**同一个“企业数据平台”，倍数相差约 30 倍。** Teradata 约 1.7 倍，Palantir 约 51 倍。差别在增长（−4% 对 +96%），也在位置：一个卖可被替代的计算，一个卖嵌进业务流程的决策。
:::

:::ev
本地湖仓引擎是本地 S3 存储的天然搭档。Everpure 已公开与 Dremio、Starburst 的 FlashBlade 参考方案。Dremio 归 SAP 后，谈判桌对面换了人；Starburst 又被 Dell 内嵌进自家 AI 数据平台。伙伴的归属本身就是风险因素。
:::

=== ainative D
title: AI 原生数据公司：五种生意，五种命运
toc: AI 原生数据公司
lead: 钱流向最底层的基础设施和最顶层的人类专业知识，中间的“功能型”公司正在被平台吸收。
refs: 32、17、18、20
src: `data/private_funding.csv`、`data/ma_deals.csv`；公司新闻稿与媒体报道 2025-06 至 2026-12。

| 类别 | 代表 | 最新价格（口径） | 商业模式 | 前景（作者判断） |
|---|---|---|---|---|
| 向量数据库 | Pinecone、Weaviate、Qdrant、Zilliz | Pinecone $750M（媒体报道，2023） | 开放核心加托管云 | 承压：功能已被普遍内置 |
| 文档解析与面向 AI 的 ETL | Unstructured、Reducto、LlamaIndex | Reducto $75M B 轮（2025-10） | 按页计费 | 早期，正被平台吸收 |
| 训练数据 | Scale AI、Mercor、Surge、Snorkel | Mercor $20B；Snorkel $3.5B（公司披露，2026） | 服务型，人力成本转嫁 | 增长快，客户高度集中 |
| AI 数据基础设施 | VAST Data、Hammerspace、WEKA、DDN | VAST $30B（公司披露，2026-04） | 软件许可与订阅 | 资金充裕，向上层延伸 |
| 企业 AI 搜索 | Glean | $7.2B（媒体报道，2025-06） | 按席位 | 增长，但受办公套件挤压 |

:::cols c2
### 功能还是公司？
判断一家 AI 数据初创公司，先问它的核心能力会不会变成别人产品里的一个开关。向量检索已经是 Postgres 的扩展、S3 的选项；解析 PDF 正在变成大模型的自带能力。**留得住价值的是数据、分发或权限，而不是单个算法。**

|||
### 训练数据的隐忧
收入集中在少数几家前沿实验室。一家大客户入股，其他客户就离开（Scale AI）；实验室自建团队，订单就消失。增长极快，但更像专业服务公司，而不是软件公司。估值时要看毛利和客户集中度。
:::/cols

## VAST Data：存储公司向上走的最激进样本

| 层 | VAST 的产品 | 含义 |
|---|---|---|
| 存储 | 解耦式全闪存架构 | 起家业务 |
| 数据库 | VAST DataBase | 在存储里直接放表 |
| 计算 | DataEngine | 函数与事件触发 |
| 检索 | InsightEngine（与 NVIDIA 合作） | 文件写入即嵌入 |

2026 年 4 月以 $30B 估值融资 $1B，约一半为老股转让；当时承诺 ARR 超过 $500M（均为公司披露，未经审计），约合 60 倍。它走的是**自建全栈**路线，代价是与 Databricks、Snowflake 和各类引擎公司都可能成为对手。

:::note
**资金的形状。** 2025–26 年的大额融资集中在两端：底层的基础设施（VAST、Modal $15.75B，媒体报道）和顶层的专家数据（Mercor）。同期纯向量数据库的融资多在 $18M–$100M 之间。
:::

:::key
“AI 原生”不是护城河。先问三件事：平台会不会免费送？最大的三个客户占多少收入？底层模型进步一代，它是更值钱还是更不值钱？
:::

:::ev
VAST 是 Everpure 最直接的参照。两家都在往数据层走，路径不同：VAST 自建数据库和引擎；Everpure 收购元数据能力（1touch），引擎层以合作为主，并推出 Data Stream 和 PureKVA。
:::

=== govcos D
title: 治理与数据安全公司：买家在换，价格在涨
toc: 治理、目录与数据安全公司
lead: 独立业务目录被平台的免费版挤压；数据安全则成为抢手货，安全、备份、应用和存储四类买家都在进场。
refs: 33、15
src: Varonis 8-K 2026-10-15 与委托书 2026-11-16；Zscaler 8-K 2026-11-23；Everpure 10-Q；Cyera 新闻稿 2026；倍数为估算。

:::cols c2
### 业务目录：处境艰难
Collibra $5.25B（2021）、Alation $1.7B（2022）、Atlan $750M（2024），价格都已陈旧。Unity Catalog、Horizon、Purview 和 Knowledge Catalog 随平台附送“够用版”。data.world 归 ServiceNow，Informatica 归 Salesforce。

|||
### 数据安全（DSPM）：正在涨价
Cyera 19 个月从 $3B（媒体报道，2024-11）涨到 $12B（公司披露，2026-06），9 月增资时基本持平；并以约 $1B（媒体报道）收购 Oasis Security。AI 智能体放大了“谁能看到什么”的风险，预算来自安全部门，而不是数据部门。
:::/cols

## 可比交易：给数据智能资产定价的锚

| 交易 | 金额（口径） | 倍数（估算） | 状态 |
|---|---|---|---|
| Proofpoint → Varonis | 约 $6.3B 交易价值；约 $5.71B 股权价值 | 约 8.5x / 7.7x 2026 年收入指引 | 待完成 |
| Veeam → Securiti | $1.725B（已披露） | 无公开收入 | 2025-12 完成 |
| Cyera → Oasis | 约 $1B（媒体报道） | 无公开收入 | 据报道 2026-09 完成 |
| Palo Alto → Dig Security | 约 $400M（媒体报道） | 无公开收入 | 2023 年完成 |
| **Everpure → 1touch** | **$125.0M 现金（GAAP）** | 未披露收入 | 2026-05-07 完成 |
| CrowdStrike → Zscaler | 约 $43.9B，全股票（已披露） | 约 11x 前瞻收入 | 待完成 |

## 四类买家，四种动机

| 买家 | 想要什么 | 例子 |
|---|---|---|
| 安全平台 | 给威胁和身份产品加上数据上下文 | Proofpoint、Palo Alto、CrowdStrike |
| 备份厂商 | 告诉客户“你的副本里有什么” | Veeam、Rubrik |
| 应用厂商 | 自家智能体要用受治理的数据 | Salesforce、ServiceNow、SAP |
| 存储厂商 | 在数据落盘的地方就完成识别 | Everpure |

:::cols c2
### 为什么 1touch 便宜得多
它买的是识别与分类的核心能力，而不是一支面向首席信息安全官的销售队伍。价格约为 Securiti 的十四分之一。好处是整合风险小；代价是要靠自己的渠道把它卖出去，而存储销售不习惯找安全部门。

|||
### 安全平台自己也在合并
CrowdStrike 与 Zscaler 合并后，最有钱的买家更集中、更强势。对后来者来说，剩余的优质标的更少、更贵；对小厂商来说，被收购的窗口仍然开着。
:::/cols

:::warn
别把 DSPM 和业务目录混为一谈。前者的买家是安全负责人，问“哪里有风险”；后者的买家是数据负责人，问“哪份数据可信”。技术起点相同，销售方式完全不同。
:::

:::ev
1touch 于 2026-02-23 宣布收购，2026 年 6 月以 **Data Intelligence** 重新发布，2026 年 10 月提供 MCP 接口。需要持续验证的两个问题：对第三方存储的覆盖有多深，客户会不会为此单独付费。公司尚未披露附加率。
:::

=== appgiants D
title: 应用巨头：为什么都要自己的数据层
toc: 应用巨头的数据平台
lead: 智能体开始替人干活，按席位收费就危险了。应用厂商用数据层守住业务语义和写入权限，再按用量重新收费。
refs: 34
src: Salesforce 8-K 2026-12-02 与 2026-08-26；SAP 6-K 2026-07-23；ServiceNow 8-K 2026-10；`data/public_comps.csv` 2026-12-02。

| 公司 | 数据层 | 智能体 | 市值与倍数 | 最近增速 |
|---|---|---|---|---|
| Salesforce | Data 360、Informatica、MuleSoft | Agentforce | $158.3B，4.2x | +13%（GAAP，Q3 FY2027） |
| SAP | Business Data Cloud、Dremio、Reltio | Joule | $236.6B，5.3x | 云收入 +26%（IFRS，Q3 2026） |
| ServiceNow | Workflow Data Fabric、data.world | Now Assist、Moveworks | $93.5B，6.2x | +20.5%（GAAP，Q3 2026） |
| Workday | Workday Data Cloud | Illuminate、Sana | $41.9B，4.0x | 订阅 +12.8%（GAAP，Q3 FY2027） |
| Palantir | Ontology、Foundry | AIP | $443.0B，50.7x | +96%（GAAP，Q3 2026） |

<p class="cap">倍数为 EV/收入估算：Salesforce、Workday、Palantir 用当年指引，SAP、ServiceNow 用过去 12 个月。</p>

:::cols c2
### 它们有而数据平台没有的
**写入权限和业务语义。** Snowflake 知道“销售机会”表里有哪些列；Salesforce 知道这个机会现在能不能改价、改完要通知谁。智能体要真正办事，最后一步必须回到这些系统里写入。

|||
### 它们缺什么
**跨系统的数据。** 单靠 CRM 或 ERP 里的内容，回答不了涉及供应链、网站行为和财务的问题。所以 2025 年以来它们疯狂补课：集成、主数据、目录、湖仓引擎。
:::/cols

## 买了什么

| 买家 | 标的 | 金额（口径） |
|---|---|---|
| Salesforce | Informatica、MuleSoft、Tableau、Own | 约 $8B、$6.5B、$15.7B、$1.9B（已披露） |
| ServiceNow | Moveworks；data.world；Pyramid Analytics | $2.85B（已披露）；其余未披露 |
| SAP | Reltio、Dremio、Prior Labs | €1,076M、约 €0.5B、约 €0.4B（SAP 半年报） |
| Workday | Paradox、Sana | 各约 $1B |

:::cols c2
### 零拷贝：休战协议
应用厂商与数据平台如今允许对方就地读取自己的表，不再导出。Salesforce 与 Snowflake、Databricks、BigQuery、Redshift 双向打通；SAP 内嵌 Databricks，并连接 Snowflake。双方都不想让客户为难，但都希望智能体跑在自己这边。

|||
### 计价方式在变
Agentforce 从按席位走向按对话、按动作计费。收入从“有多少员工”变成“智能体干了多少活”。2026 年下半年市场先下调了席位模式的估值：10 月至 12 月 2 日，ServiceNow 市值下跌约 34%，Salesforce 约 16%（本书计算）。
:::/cols

:::warn
Salesforce 的 Data 360 ARR（$2.4B，公司披露，Q2 FY2027）里含有 $1.1B 的 Informatica 云 ARR，Agentforce 的统计口径也在同一季度扩大。引用时必须说明，否则会高估内生增长。
:::

:::ev
这些数据云几乎都跑在公有云上，本地机会较窄但真实：SAP 如今拥有 Dremio，而 Dremio 本是 FlashBlade 的合作伙伴；主权部署需要本地基础设施；SaaS 数据的副本仍然需要被发现、分类和保护。
:::
