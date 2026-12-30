# 0.2 一页纸市场地图
> **深度：** L1 · **阅读时间：** 约 9 分钟 · **最后核实：** 2026-12-03 · **前置阅读：** [0.1 如何使用本图谱](ch00-1-how-to-use.md)

<a id="tldr"></a>
## 要点速览（TL;DR）

- 数据与 AI 数据行业可以画成 **九个层级**，底层是对象存储（object storage），顶层是智能体（agent）与应用。本图谱中的每家公司都位于其中一层或多层，而最大的那些公司正试图占据全部九层。
- 两家具备规模的独立厂商合计价值约 **$340B**（3,400 亿美元）：Databricks 的 **估值为 $236B**，对应 **公司披露的年化运行率 >$8B**（2026-12-16 宣布；8 月为 $190B）；Snowflake 的 **市值为 $105.30B**（2026-12-02）。[^db-dec26][^db-aug26][^comps] 超大规模云厂商（hyperscaler）位于两者之下和身旁，其云业务在 2026 年 9 月季度增长了 39–103%。[^amzn-q3][^msft-q1][^goog-q3]
- **价值正沿着技术栈向上迁移。** 存储容量和通用计算正在商品化。开放格式（Iceberg、Delta、Parquet）使数据变得可移植，因此控制权转移到了位于其上的目录（catalog）、语义层（semantic layer）和智能体接口。
- 技术栈的中间层在 2025–26 年被纷纷出售。Informatica 归入 Salesforce（约 $8B），Confluent 归入 IBM（约 $11B），Dremio 归入 SAP（约 €0.5B 现金），Neon 归入 Databricks，DuckLabs 归入 AWS。2026 年 11 月，MongoDB 收购了 Firebolt，ClickHouse 收购了 Xata。私人资本则集中流向少数赢家：VAST Data（$30B）、Scale AI（隐含约 $29B）、Mercor（$20B）、ClickHouse（$15B）和 Cyera（$12B）。[^ma][^funding]
- Everpure 的公开举措位于第 1 层（存储），自 **$125.0M** 收购 1touch 以来，已延伸至第 3 层（数据发现、数据分类与语义上下文）。[^ep-1touch] [第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)阐述了相关可选方案。

<a id="the-map"></a>
## 地图

下面这张地图就是一页纸上的整本图谱。请自下而上阅读：每一层都依赖于其下一层，而每往上一层，就离提出问题的人或智能体更近一步。

![数据与 AI 数据栈的分层市场地图，共九条水平带，截至 2026-12-03。自下而上依次为：基础设施与对象存储（AWS S3、Azure Blob、Google Cloud Storage、Everpure、NetApp、Dell、VAST Data、MinIO）；文件与表格式（Parquet、Arrow、Lance、Iceberg、被 Databricks 收购的 Tabular、Delta Lake、Hudi）；目录与数据治理（Unity Catalog、Polaris 与 Horizon、Glue、Dataplex、Purview、Collibra、Atlan、Alation、BigID、Cyera、被 Everpure 收购的 1touch、被 Proofpoint 收购的 Varonis、待出售给 CrowdStrike 的 Zscaler）；运营型数据库（Oracle、MongoDB、PostgreSQL、归入 Databricks 的 Neon、归入 Snowflake 的 Crunchy Data、归入 ClickHouse 的 Xata、Supabase、Redis、CockroachDB、DynamoDB、Spanner、Aurora）；分析平台与引擎（Databricks、Snowflake、BigQuery、Redshift、Fabric、ClickHouse、DuckDB、归入 AWS 的 DuckLabs、Trino、Starburst、归入 SAP 的 Dremio、归入 MongoDB 的 Firebolt、Teradata）；数据管道与流处理（Fivetran 与 dbt Labs、Airbyte、归入 Salesforce 的 Informatica、归入 IBM 的 Confluent、Redpanda、Flink、Airflow、Astronomer、归入 Prefect 的 Dagster）；语义层与 BI（Power BI、Tableau、Looker、Sigma、ThoughtSpot、Cube、AtScale）；AI 数据（Pinecone、Weaviate、Qdrant、Milvus 与 Zilliz、Unstructured、LlamaIndex、Scale AI、Snorkel AI、MLflow、归入 CoreWeave 的 Weights and Biases、归入 Replit 的 Chroma、归入 Dynatrace 的 Arize）；以及智能体与应用（Model Context Protocol、Salesforce Agentforce 与 Data 360、ServiceNow、SAP Business Data Cloud、Palantir AIP、Workday Data Cloud）。右侧一个高箭头表示价值向上迁移。Everpure 和 1touch 以朱红色轮廓标出](../../../docs/assets/diagrams/ch00-market-map.svg)

*图 0.2.1 — SV-1，一页纸市场地图（截至 2026-12-03）。九个层级，约 85 家具名公司和项目，以及一个发展方向：价值正从字节转向位于其上的元数据、语义和智能体。标签边框表示上市（实线）、私有（虚线）和开源（灰色）状态；"A → B"表示 2024–26 年的一笔收购，除标注为待完成者外均已完成。Varonis 的标签在该交易于 2026-12-28 完成后已更新。*

三条阅读规则会有所帮助。第一，**层级不等于市场**。一家公司出现在其主要产品所在的位置，但 Databricks 和 Snowflake 如今在九层中的大多数层都有产品，而每家超大规模云厂商几乎在所有层都有产品。第二，**颜色表示层级的角色**。紫色标记两个"语义"层（目录与语义），本图谱认为控制权正在这里积聚。第三，**箭头讲述整合的故事**。大多数"→"标签是在截至 2026 年 12 月的 18 个月内添加的，而且大多从一家独立的专业厂商指向一个平台。12 月更新新增了四个：Firebolt 归入 MongoDB、Xata 归入 ClickHouse、Chroma 归入 Replit、Arize 归入 Dynatrace，另加 Zscaler 待出售给 CrowdStrike（[0.3](ch00-3-whats-new.md)）。

下表补充了每一层的状态和最新估值，数据取自本图谱的数据集。

| 层级 | 代表性公司（状态） | 最新估值或市值（口径，日期） | 深度研究 |
|---|---|---|---|
| 1. 基础设施与对象存储 | Amazon/AWS、Microsoft/Azure、Alphabet/Google Cloud、Everpure、NetApp、Dell（上市）；VAST Data、MinIO（私有） | Amazon $2,840B、Microsoft $3,540B、Alphabet $3,590B 市值；Everpure $37.19B、NetApp $32.75B（均为 2026-12-02）；VAST $30B 投后估值（2026 年 4 月，公司披露）[^comps][^funding] | [28](../04-company-deep-dives/ch28-hyperscaler-data-platforms.md)、[32](../04-company-deep-dives/ch32-ai-native-data-companies.md)、[45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) |
| 2. 文件与表格式 | Parquet、Arrow、Iceberg、Hudi（Apache 项目）；Delta Lake（Linux Foundation）；Lance（LanceDB，私有） | 项目本身没有估值；Tabular → Databricks 约 $2B（2024 年 6 月，媒体报道）[^ma] | [6](../01-data-systems-foundations/ch06-file-formats.md)、[7](../01-data-systems-foundations/ch07-open-table-formats.md) |
| 3. 目录与数据治理 | Unity Catalog（Databricks）、Horizon/Polaris（Snowflake/Apache）、Glue、Dataplex、Purview；Collibra、Atlan、Alation、BigID、Cyera（私有）；Varonis（归入 Proofpoint）；Zscaler（上市） | Cyera "超过 $12B"（$400M 追加融资，2026 年 9 月，公司披露）；Collibra $5.25B（2021 年 11 月，媒体报道）；Alation $1.7B（2022 年 11 月，媒体报道）；BigID $1B（2024 年 3 月，公司披露）；Atlan $750M（2024 年 5 月，公司披露）；1touch → Everpure $125.0M（GAAP）；Varonis → Proofpoint 交易价值约 $6.3B、股权价值约 $5.71B（2026-12-28 完成）；Zscaler → CrowdStrike 约 $43.9B EV（全股票交易，待完成）[^funding][^ma][^ep-1touch][^crwd-zs] | [33](../04-company-deep-dives/ch33-governance-catalog-security-companies.md) |
| 4. 运营型数据库 | Oracle、MongoDB（上市）；Supabase、Redis、Cockroach Labs（私有）；DynamoDB、Aurora、Spanner、Azure HorizonDB（超大规模云厂商服务） | Oracle $334.19B、MongoDB $21.81B（2026-12-02）；Supabase $10.5B（2026 年 6 月 F 轮，媒体报道；2026 年 10 月的 $150M 追加融资未披露估值）；Cockroach Labs $5B（2021 年 12 月，媒体报道）；Neon → Databricks 约 $1B（媒体报道）；Crunchy Data → Snowflake $164.5M（依据 10-Q）；Xata → ClickHouse（2026 年 11 月，未披露）[^comps][^funding][^ma] | [29](../04-company-deep-dives/ch29-operational-database-vendors.md) |
| 5. 分析平台与引擎 | Databricks、ClickHouse、Starburst（私有）；Snowflake、Teradata（上市）；BigQuery、Redshift、Athena、Fabric（超大规模云厂商） | Databricks $236B（2026-12-16 宣布，公司披露；2026-08-13 投后估值为 $190B）；Snowflake $105.30B，16.6x EV/未来 12 个月收入（2026-12-02，估算）；ClickHouse $15B（2026 年 1 月，媒体报道）；Starburst $3.35B（2022 年 2 月，媒体报道）；Teradata $3.24B（2026-12-02）；Dremio → SAP 约 €0.5B 现金（2026 年 7 月完成，已披露）；Firebolt → MongoDB 扣除所获现金后约 $164M 现金（2026-11-16 完成，于 MongoDB 的 10-Q 中披露）；DuckLabs → AWS（约 2026 年 9 月完成）金额未披露[^db-dec26][^db-aug26][^comps][^funding][^ma] | [25](../04-company-deep-dives/ch25-databricks.md)、[26](../04-company-deep-dives/ch26-snowflake.md)、[27](../04-company-deep-dives/ch27-databricks-vs-snowflake.md)、[31](../04-company-deep-dives/ch31-analytical-engine-challengers-legacy.md) |
| 6. 数据管道与流处理 | Fivetran + dbt Labs、Airbyte、Redpanda、Astronomer（私有）；Flink、Airflow（Apache 项目） | Confluent → IBM 约 $11B EV（2026 年 3 月完成）；Informatica → Salesforce 约 $8B 股权价值（2025 年 11 月完成）；Dagster → Prefect（已完成，未披露）；最后一次独立估值为 Fivetran $5.6B（2021）和 dbt Labs $4.2B（2022），公司披露；Airbyte $1.5B（2021）；Redpanda $1B（2025 年 4 月）；Astronomer $775M（2025 年 5 月，媒体报道）[^ma][^funding] | [30](../04-company-deep-dives/ch30-data-movement-streaming-companies.md) |
| 7. 语义层与 BI | Power BI（Microsoft）、Tableau（Salesforce）、Looker（Google）；Sigma、Omni、ThoughtSpot、Cube、AtScale（私有） | Sigma $3B（2026 年 5 月，媒体报道）；Omni $1.5B（2026 年 4 月，公司披露）；ThoughtSpot、Cube 和 AtScale 的估值未收录于数据集[^funding] | [14](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md)、[34](../04-company-deep-dives/ch34-application-giants-data-platforms.md) |
| 8. AI 数据 | Pinecone、Weaviate、Qdrant、Zilliz、Unstructured、LlamaIndex、Snorkel AI、Scale AI、Mercor（私有）；MLflow（开源） | Scale AI 隐含约 $29B（Meta 以 $14.3B 收购 49%，2025 年 6 月，媒体报道）；Mercor $20B（2026 年 11 月，公司披露）；Snorkel AI $3.5B（2026 年 9 月，公司披露）；Pinecone $750M（2023 年 4 月，媒体报道）；W&B → CoreWeave 约 $1.7B（媒体报道）；Arize → Dynatrace $915M（2026 年 10 月完成，已披露）；Chroma → Replit（2026 年 10 月宣布，未披露；Chroma Cloud 即将关闭）[^funding][^ma] | [32](../04-company-deep-dives/ch32-ai-native-data-companies.md)、[21](../03-ai-data-stack/ch21-ml-platforms-feature-stores-llmops.md) |
| 9. 智能体与应用 | Palantir、SAP、Salesforce、ServiceNow、Workday（上市）；Model Context Protocol（开放标准） | Palantir $442.96B、SAP $236.60B、Salesforce $158.32B、ServiceNow $93.45B、Workday $41.92B（均为 2026-12-02）[^comps] | [22](../03-ai-data-stack/ch22-agents-and-data.md)、[34](../04-company-deep-dives/ch34-application-giants-data-platforms.md) |

*图 0.2.2 — 按层级列示公司（市场数据截至 2026-12-02）。最大的价值集中在底部（超大规模云厂商）和顶部（应用与智能体平台）；中间层则是 2025–26 年交易发生的地方。2021–22 年的私募估值尚未重新定价，应视为过时数据。*

<a id="layer-by-layer"></a>
## 逐层解读

**1. 基础设施与对象存储。** 每个现代数据平台都把持久化副本保存在对象存储中：云上是 AWS S3、Azure Blob Storage 或 Google Cloud Storage，本地部署则是 Everpure（FlashBlade）、NetApp、Dell、VAST Data 或 MinIO 提供的 S3 兼容系统。超大规模云厂商在容量上占据主导，并正在把数据库功能直接加入存储 API，例如 S3 Tables 和 S3 Vectors（[第 24 章](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)）。存储同业都在向上延伸：VAST 自建了数据库和引擎，NetApp 先后收购了 DataPelago 和 PEAK:AIO 以提供 AI 元数据服务，Everpure 收购了 1touch（[第 28 章](../04-company-deep-dives/ch28-hyperscaler-data-platforms.md)、[第 32 章](../04-company-deep-dives/ch32-ai-native-data-companies.md)、[第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)）。

**2. 文件与表格式。** Apache Parquet 在磁盘上按列布局数据；Apache Arrow 在内存中做同样的事；Lance 则面向 AI 训练和向量检索所需的随机访问。在此之上，[开放表格式（open table format）](../glossary.md#open-table-format)（Apache Iceberg、Delta Lake、Apache Hudi）把一个装满文件的文件夹变成一张支持原子提交和时间旅行（历史版本查询）的表。这些是开放项目而不是公司，因此价值是在其周边被捕获的。当 Databricks 以媒体报道的约 $2B 收购由 Iceberg 创建者创立的 Tabular 公司[^ma]，且每个主要平台都学会了读写 Iceberg 之后，"格式之争"便告终结（[第 7 章](../01-data-systems-foundations/ch07-open-table-formats.md)、[第 25 章](../04-company-deep-dives/ch25-databricks.md)、[第 38 章](../05-business-and-economics/ch38-open-source-strategy.md)）。

**3. 目录与数据治理。** [技术目录（technical catalog）](../glossary.md#technical-catalog)，例如 Unity Catalog、Snowflake Horizon（及 Apache Polaris）、AWS Glue、Google Dataplex 或 Microsoft Purview，决定哪张表是当前版本以及谁可以读取它。[业务目录（business catalog）](../glossary.md#business-catalog)（Collibra、Alation、Atlan）帮助人们发现并信任数据。数据安全厂商（Cyera、BigID、Varonis）负责发现敏感数据并对其分类。各大平台免费提供自己的目录以争夺控制权，这挤压了独立厂商的空间；而安全领域的买家愿意为数据分类支付高价，Proofpoint 收购 Varonis 就是明证（交易价值约 $6.3B，股权价值约 $5.71B；2026-12-28 完成）。[^ma] 安全领域的整合随后跃升了一个数量级：CrowdStrike 于 2026 年 11 月同意以全股票方式、按约 $43.9B 的企业价值收购 Zscaler（已披露，待完成），后者的零信任平台包含数据保护产品。[^crwd-zs] Everpure 对 1touch 的收购就位于这一层（[第 8 章](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)、[第 33 章](../04-company-deep-dives/ch33-governance-catalog-security-companies.md)）。

**4. 运营型数据库。** Oracle 和 MongoDB 是大型上市厂商。PostgreSQL 是开源标准，而超大规模云厂商运行的数据库数量最多（Aurora、DynamoDB、Spanner）。2025–26 年的主线是 Postgres 圈地战：Databricks 收购了 Neon（约 $1B，媒体报道）并将其重新推出为 Lakebase，Snowflake 收购了 Crunchy Data（依据其 10-Q 为 $164.5M），Supabase 的估值则达到媒体报道的 $10.5B（2026 年 6 月；其 10 月的 $150M 追加融资未披露估值）。[^ma][^funding] 圈地战在 2026 年 11 月仍在继续：ClickHouse 收购了 Xata，并使其自有的 Managed Postgres 全面可用（GA）；Microsoft 也使其横向扩展的 Postgres 服务 Azure HorizonDB 全面可用。[^ma][^ignite] 这一论点基于 Neon 公司披露的一个数字：其平台上超过 80% 的数据库由智能体创建。如果大多数新数据库是由智能体而非人创建的，那么为它们提供服务的无服务器 Postgres 就会成为一个新的控制点（[第 29 章](../04-company-deep-dives/ch29-operational-database-vendors.md)、[第 22 章](../03-ai-data-stack/ch22-agents-and-data.md)）。

**5. 分析平台与引擎。** 这是规模最大的独立利润池。Databricks 和 Snowflake 与 BigQuery、Redshift 和 Microsoft Fabric 竞争，也与 ClickHouse、DuckDB 和 Trino（由 Starburst 商业化）等开放引擎竞争。独立厂商正在被吸收：SAP 收购了 Dremio（约 €0.5B 现金，于 SAP 半年报中披露），AWS 收购了 DuckDB 背后的公司 DuckLabs，并于 2026 年 12 月推出了基于 DuckDB 的 Amazon Athena 公开预览版。运营型数据库厂商 MongoDB 于 11 月以约 $164M 现金（已披露）收购了分析引擎 Firebolt，仅为 Firebolt 2022 年 $1.4B 估值的一小部分。[^ma][^aws-reinvent] ClickHouse 是突围而出的挑战者，估值 $15B，公司披露的 ARR 超过 $250M。Teradata 则展示了传统厂商的交易水平：在 2026 年 Q3 收入下降 4% 的情况下，约为 1.7x EV/收入（以过去收入作为近似），市值 $3.24B（2026-12-02）（[第 25 章](../04-company-deep-dives/ch25-databricks.md)、[第 26 章](../04-company-deep-dives/ch26-snowflake.md)、[第 27 章](../04-company-deep-dives/ch27-databricks-vs-snowflake.md)、[第 31 章](../04-company-deep-dives/ch31-analytical-engine-challengers-legacy.md)）。[^funding][^ch-arr][^comps]

**6. 数据管道与流处理。** 数据摄取（ingestion）工具（Fivetran、Airbyte、Informatica）把数据复制进来；流处理平台（经由 Confluent 的 Kafka、Redpanda、Flink）持续传输事件；编排（orchestration）工具（经由 Astronomer 的 Airflow、Dagster、Prefect）负责调度工作；dbt 负责数据转换。这一层在 18 个月内被纷纷出售：Salesforce 收购了 Informatica，IBM 收购了 Confluent，Fivetran 与 dbt Labs 合并，Prefect 完成了对 Dagster 的收购。买家想要的是为其智能体提供受治理的实时上下文，而不是管道本身（[第 30 章](../04-company-deep-dives/ch30-data-movement-streaming-companies.md)、[第 11 章](../02-pipelines-and-governance/ch11-streaming-and-event-platforms.md)）。

**7. 语义层与 BI。** BI 工具（Power BI、Tableau、Looker、Sigma、ThoughtSpot）负责绘制图表；[语义层](../glossary.md#semantic-layer)（Cube、AtScale、dbt 的 MetricFlow，或各平台自有的语义视图和指标视图）为所有工具一次性定义"收入"的含义。仪表盘正在商品化，因此价值正转向这些定义，因为一个询问"按地区划分的净收入"的智能体需要它们才能得到正确答案。风险资本仍在流向数据仓库原生的 BI：2026 年 Sigma 估值 $3B，Omni 估值 $1.5B。[^funding] 各平台如今正在自行提供这些定义：2026 年末的六周之内，Snowflake 预览了 Business Ontology，Databricks 使 Genie Ontology 全面可用，Google 也使其 Knowledge Catalog 中的语义模型支持全面可用[^sf-expedition][^db-genie][^gcp]（[第 14 章](../02-pipelines-and-governance/ch14-semantic-layers-and-bi.md)、[第 34 章](../04-company-deep-dives/ch34-application-giants-data-platforms.md)）。

**8. AI 数据。** 这一层为模型准备数据。[向量数据库（vector database）](../glossary.md#vector-database)（Pinecone、Weaviate、Qdrant、Milvus/Zilliz）存储用于检索的嵌入（向量）；Unstructured 和 LlamaIndex 解析文档；Scale AI 和 Snorkel AI 提供训练数据；MLflow 和 Weights & Biases 追踪实验。[功能吸收（feature absorption）](../glossary.md#feature-absorption)是主要风险：向量检索如今已是 Postgres、MongoDB、Databricks、Snowflake 乃至 S3 本身的一项功能。2022–23 年那批向量数据库中的首个退出案例印证了这一点：Chroma 于 2026 年 10 月同意加入 Replit，并将关闭其托管服务 Chroma Cloud，而开源数据库将继续存在。LLM 可观测性也走上了同一条路：Dynatrace 完成了对 Arize 的 $915M 收购。[^ma] 高估值反而流向了训练数据供应商，例如估值 $20B 的 Mercor（公司披露，2026 年 11 月），而不是技术栈中间层的工具（[第 32 章](../04-company-deep-dives/ch32-ai-native-data-companies.md)、[第 18 章](../03-ai-data-stack/ch18-embeddings-and-vector-search.md)、[第 20 章](../03-ai-data-stack/ch20-training-data-supply-chain.md)）。

**9. 智能体与应用。** 在顶层，应用厂商掌握着记录系统及其对象的业务含义：Salesforce（Agentforce 与 Data 360）、ServiceNow、SAP（Business Data Cloud）、Workday（Data Cloud）和 Palantir（AIP，构建于其本体之上）。[Model Context Protocol](../glossary.md#model-context-protocol)（MCP）已成为连接智能体与数据源的标准接口。这些厂商如今通过零拷贝（zero-copy）链接而非导出的方式与 Databricks 和 Snowflake 共享数据，这使得应用层既是这些平台的客户，又是它们的竞争对手（[第 34 章](../04-company-deep-dives/ch34-application-giants-data-platforms.md)、[第 22 章](../03-ai-data-stack/ch22-agents-and-data.md)）。

<a id="where-value-is-migrating"></a>
## 价值正向何处迁移

本图谱的核心论点是：数据领域的[价值迁移（value migration）](../glossary.md#value-migration)是向上进行的。下面的流程图把它压缩为四个步骤，并标出了标志每一步的交易。

```mermaid
flowchart LR
    subgraph C["正在商品化"]
        A["存储与计算<br/>对象存储、GPU、引擎"]
        B["开放格式<br/>Parquet、Iceberg、Delta"]
    end
    subgraph P["控制点"]
        K["目录与语义<br/>Unity、Horizon、Polaris、指标视图"]
        G["智能体<br/>MCP、Agentforce、Genie、CoWork"]
    end
    A --> B
    B --> K
    K --> G
    E1["Tabular 归入 Databricks，约 $2B，2024"] -.-> B
    E2["Select Star 归入 Snowflake，1touch 归入 Everpure，Varonis 归入 Proofpoint"] -.-> K
    E3["Informatica 归入 Salesforce，Confluent 归入 IBM"] -.-> K
    E4["Neon、Crunchy Data 与 Xata，面向智能体的 Postgres"] -.-> G
```

*图 0.2.3 — 价值迁移。每往上一步，下一层就变得更可互换，而交易则集中在控制点上：谁运行目录、语义定义和智能体接口，谁就决定数据如何被使用。*

其机制很简单。当数据存放在专有的数据仓库格式中时，数据仓库厂商拥有这些数据，可以同时对存储和计算收费。开放表格式打破了这种绑定：任何引擎现在都能读取同一对象存储上的同一张 Iceberg 表。计算变成了按查询定价的竞争性市场，存储则变成了按每 TB 每月定价的商品。仍然稀缺的，是每个引擎在读取之前都必须询问的那一层：授予提交权限和凭证的目录，以及说明一个数字含义的语义层。智能体再次抬高了赌注，因为一个基于数据采取行动的智能体，在行动之前需要受治理的上下文、权限和数据血缘。

反方观点值得重视。超大规模云厂商几乎免费提供目录，因此这个"控制点"可能永远无法直接产生收入；它的价值反而体现为留存下来的计算支出。而且存储并非纯粹的商品：[数据引力（data gravity）](../glossary.md#data-gravity)、数据主权以及迁移 PB 级数据的成本，仍然赋予持有字节的一方议价能力。这正是 Everpure 的公开战略把存储层与元数据智能结合起来，而不是舍弃其一的原因（[第 44 章](../06-history-and-future/ch44-future-trends.md)、[第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)）。

> **类比：半导体。** 开放表格式之于数据，就像 JEDEC 标准之于 DRAM。一旦任何厂商的内存模组都能在任何服务器中工作，DRAM 就变成了可互换的周期性商品，价值则汇聚到决定数据去向的处理器和内存控制器上。一旦任何引擎都能读取任何厂商的 Iceberg 表，存储和引擎也会以同样的方式变得可互换，价值则汇聚到决定数据含义以及谁可以接触数据的目录和语义层上。

对 Everpure 而言，基于公开信息，这张地图提示了战略团队可能评估的三个问题。阵列级元数据能在第 3 层上走多远（来自 1touch 的 Data Intelligence）？哪些引擎合作伙伴能把第 1 层变成经过认证的湖仓一体（lakehouse）底座（Databricks 的 Storage Ecosystem，Everpure 是其具名的首发合作伙伴，另有 Dremio 和 Starburst 的参考设计）？[^storage-eco] 以及，哪些小型的第 3 层或第 8 层能力买比造更便宜？[第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)将展开讨论这些可选方案。

<a id="the-data-industry-in-10-diagrams"></a>
## 用 10 张图看懂数据行业

如果你只看图，就看这十张。每个链接都指向所在章节的标志性图示。

1. **一个字节的旅程** —— [第 1 章](../01-data-systems-foundations/ch01-data-stack-map.md#the-journey-of-a-byte-one-order-end-to-end)。一笔客户订单要经过六到八个系统，智能体才能讨论它，而每一跳都会增加一份副本、一段延迟和一张账单。
2. **B 树对比 LSM 树** —— [第 3 章](../01-data-systems-foundations/ch03-database-internals.md#storage-engine-1-the-btree)。读优化引擎和写优化引擎做出相反的取舍，而这一选择决定了存储必须服务的 I/O 模式。
3. **行式与列式布局** —— [第 5 章](../01-data-systems-foundations/ch05-analytical-engines.md#row-versus-columnar-layout)。按列存储让一个分析查询只需读取三列而不是五十列，这是每个现代数据仓库的根基。
4. **Iceberg 元数据树** —— [第 7 章](../01-data-systems-foundations/ch07-open-table-formats.md#iceberg-a-tree-of-metadata)。一次提交先写入新文件，再切换一个指针，对象存储正是由此变成了事务型数据库。
5. **目录这一控制点** —— [第 8 章](../01-data-systems-foundations/ch08-catalogs-and-metastores.md#what-a-technical-catalog-actually-does)。每个引擎和智能体都必须经过目录，因此目录的所有者掌握着提交权限、凭证和策略。
6. **Kafka 日志** —— [第 11 章](../02-pipelines-and-governance/ch11-streaming-and-event-platforms.md#the-log-abstraction)。一个分区、复制的只追加日志，让任意数量的消费者按各自的节奏读取同一批事件。
7. **AI 数据生命周期** —— [第 16 章](../03-ai-data-stack/ch16-ai-data-lifecycle.md#the-master-map)。前沿实验室运行第一到第五阶段来产出模型权重；企业则运行第六到第八阶段，用自有数据包裹这些权重。
8. **HNSW 的直观理解** —— [第 18 章](../03-ai-data-stack/ch18-embeddings-and-vector-search.md#hnsw-a-skip-list-made-of-graphs)。向量检索先在稀疏层间进行几次长跳，再做一次短距离的局部搜索，以牺牲少许召回率换取大幅提速。
9. **智能体访问路径** —— [第 22 章](../03-ai-data-stack/ch22-agents-and-data.md#the-access-path-from-agent-to-bytes)。智能体只能通过 MCP、语义层和目录的策略引擎才能触达字节，因此数据治理才是真正的产品。
10. **可比公司散点图** —— [第 37 章](../05-business-and-economics/ch37-public-comps-valuation.md#evntm-against-growth-the-regression)。增长率对估值倍数差异的解释力远不到一半，而 Everpure 位于其增长率所预测的回归线下方。

<a id="numbers-that-matter"></a>
## 关键数字

| 指标 | 数值 | 口径 | 期间 / 截至 |
|---|---|---|---|
| Databricks 估值 | $236B（$4B 融资轮，TPG 领投），8 月投后估值为 $190B；此前媒体报道洽谈估值约 $225–232B | 公司披露；未说明投前或投后 | 2026-12-16 宣布；8 月一轮于 2026-08-13 完成[^db-dec26][^db-aug26][^db-talks] |
| Databricks 收入年化运行率 | >$8B，同比增长 >70%（上一季度为 >$7B、>80%） | 公司披露的年化运行率，未经审计 | 财季 Q3，2026 年 8–10 月[^db-dec26][^db-aug26] |
| Snowflake 产品收入 | $1,681.7M，同比 +45%；NRR 129%；收入超过 $1M 的客户 906 家 | GAAP（NRR 和客户数为公司披露） | Q3 FY2027 = Aug–Oct 2026[^sf-q3] |
| Snowflake FY2027 产品收入指引 | $6,232M（+39%），年内第三次上调 | 公司指引 | FY2027 = Feb 2026–Jan 2027；2026-12-02 发布[^sf-q3] |
| Snowflake 估值倍数 | 16.6x EV/未来 12 个月收入；市值 $105.30B | 估算（基于业绩指引推算的未来 12 个月收入） | 2026-12-02，Q3 业绩发布前的收盘价[^comps] |
| AWS | $46.0B，同比 +39%；年化运行率 $184B | GAAP 分部数据；年化运行率为公司披露 | Q3 2026（7–9 月）[^amzn-q3] |
| Microsoft Azure | 同比 +48% | 媒体对公司新闻稿的摘要报道 | Q1 FY2027 = Jul–Sep 2026[^msft-q1] |
| Google Cloud | $30.7B，同比 +103%（含 TPU 系统销售） | GAAP 分部数据 | Q3 2026（7–9 月）[^goog-q3] |
| Oracle | OCI $10.0B，+146%；RPO $638B | GAAP 产品线；公司新闻稿 | Q2 FY2027 = 2026 年 9–11 月[^orcl-q1] |
| MongoDB 收入 | $781.7M，同比 +24%；Atlas +29% | GAAP；Atlas 增速为公司披露 | Q3 FY2027 = Aug–Oct 2026[^mdb-q3] |
| Salesforce 数据业务分部 | "Data 360, Platform & Other" $3.70B，按固定汇率计算 +26%；Data 360 ARR 最近一次披露为 $2.4B（Q2） | GAAP 分部数据；ARR 为公司披露 | Q3 FY2027 = Aug–Oct 2026；ARR 为 Q2 FY2027[^crm-q3][^crm-q2] |
| 数据库（DBMS）市场 | 2024 年 $119.7B（+13.4%）；预测 2026 年 $161B | 分析师估算 / 预测（Gartner） | 2025-05 和 2025-12 发布[^g-dbms24][^g-dbms-fc] |
| 2025–26 年最大交易 | CrowdStrike–Zscaler 约 $43.9B EV（待完成）；Meta–Scale AI $14.3B 收购 49%（媒体报道）；IBM–Confluent 约 $11B EV；Salesforce–Informatica 约 $8B；Proofpoint–Varonis 交易价值约 $6.3B（股权价值约 $5.71B；2026-12-28 完成）；Palo Alto–Applied Compute $4.5B（待完成）；ServiceNow–Moveworks $2.85B | 除另有注明外均为已披露 | 2025 年 3 月–2026 年 11 月宣布[^ma][^crwd-zs] |
| ClickHouse | 估值 $15B；ARR >$250M | 媒体报道；ARR 为公司披露 | 2026 年 1 月；2026 年 5 月[^funding][^ch-arr] |
| Everpure | 市值 $37.19B，约 7.0x EV/未来 12 个月收入；Q3 FY2027 收入 $1,459.8M（+51%）；FY2027 收入指引 $5.20–5.21B；1touch 现金对价 $125.0M | 估算；GAAP；公司指引；GAAP | 2026-12-02；截至 2026-11-01 的季度；2026-11-18 发布；2026-05-07 完成[^comps][^ep-q3][^ep-1touch] |

*图 0.2.4 — 关键数字（2026 年 12 月更新）。每个数字都带有标签和日期；云业务的增长率主要由 AI 计算驱动，而不是由本地图上的数据产品驱动。请注意其中的分化：Snowflake 和 Everpure 的增长在加速，估值倍数却在下降。*

<a id="key-terms"></a>
## 关键术语

- [开放表格式（Open table format）](../glossary.md#open-table-format) —— 把对象存储上的文件变成事务型表的元数据层。
- [技术目录（Technical catalog）](../glossary.md#technical-catalog) —— 将表名映射到当前元数据并执行访问控制的服务。
- [业务目录（Business catalog）](../glossary.md#business-catalog) —— 帮助人们发现并信任数据的搜索、术语表与数据管理工具。
- [语义层（Semantic layer）](../glossary.md#semantic-layer) —— 受治理的指标和维度定义，可编译为正确的 SQL。
- [向量数据库（Vector database）](../glossary.md#vector-database) —— 专门用于存储嵌入（向量）并查找最近邻的数据库。
- [功能吸收（Feature absorption）](../glossary.md#feature-absorption) —— 一个独立的产品类别变成更大平台中的一项功能。
- [Model Context Protocol](../glossary.md#model-context-protocol) —— 连接 AI 智能体与工具和数据源的开放标准。
- [价值迁移（Value migration）](../glossary.md#value-migration) —— 利润从行业的一个层级转移到另一个层级。
- [数据引力（Data gravity）](../glossary.md#data-gravity) —— 由于迁移成本高昂，大型数据集对计算和应用产生的吸引力。
- [湖仓一体（Lakehouse）](../glossary.md#lakehouse) —— 存放在对象存储上、可被多种引擎查询的开放表。
- [超大规模云厂商（Hyperscaler）](../glossary.md#hyperscaler) —— 最大的几家公有云提供商之一（AWS、Microsoft Azure、Google Cloud、Oracle）。
- **市场地图（Market map）** —— 把公司放置到行业技术栈各层级中的示意图（术语表条目已暂存）。
- **控制点（Control point）** —— 所有其他组件都必须经过的层级，赋予其所有者定价权和策略制定权（术语表条目已暂存）。

<a id="sources"></a>
## 资料来源

[^db-dec26]: Databricks, "Databricks Surpasses $8 Billion Revenue Run-Rate, Growing >70% Year-Over-Year," https://www.databricks.com/company/newsroom/press-releases/databricks-surpasses-8-billion-revenue-run-rate-growing-70-year，发布 2026-12-16；检索 2026-12-30。公司披露，未经审计；以 $236B 估值融资 $4B，由 TPG 领投。新闻稿未说明 $236B 是投前还是投后估值。据此得出的倍数为本书计算。
[^db-aug26]: Databricks, "Databricks Grows >80% YoY, Surpasses $7B Revenue Run-Rate…," https://www.databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales，发布 2026-08-13；检索 2026-11-01。公司披露，未经审计。估值依据 `data/private_funding.csv`。
[^comps]: AI Data Atlas 数据集 `data/public_comps.csv`（市值、EV、EV/未来 12 个月收入），引用 stockanalysis.com 的统计页面（例如 https://stockanalysis.com/stocks/snow/statistics/、https://stockanalysis.com/stocks/p/statistics/、https://stockanalysis.com/stocks/orcl/statistics/），此处引用的每一行均为 2026-12-02 收盘数据；检索 2026-12-03。估值倍数为估算；未来 12 个月收入基于业绩指引推算（Teradata：以过去收入作为近似）。Snowflake 和 Salesforce 的股价早于两家公司 2026-12-02 盘后发布的业绩。
[^funding]: AI Data Atlas 数据集 `data/private_funding.csv`，以下公司的最新数据行：VAST Data (https://www.vastdata.com/press-releases/vast-series-f-financing-at-30-billion-valuation)、Cyera（Goldman Sachs Asset Management 新闻稿，https://am.gs.com/en-au/advisors/news/press-release/2026/cyera-goldman-sachs-400m-investment-agentic-enterprise，2026-09-22）、Collibra (https://www.cnbc.com/2021/11/09/collibra-doubles-valuation-as-investors-chase-next-cloud-winner.html)、Alation (https://blocksandfiles.com/2022/11/03/alation-e-round/)、BigID、Atlan、Supabase（F 轮信息来自 Orrick，2026-06；10 月追加融资信息来自 SiliconANGLE，https://siliconangle.com/2026/10/02/database-startup-supabase-raises-150m-acquires-turso/，2026-10-02）、Cockroach Labs、ClickHouse (https://www.standard-journal.com/ap/business/article_fc7656bf-059e-533c-9dae-7646b95fb9eb.html)、Starburst、Fivetran、dbt Labs、Airbyte、Redpanda、Astronomer、Sigma (https://thenextweb.com/news/sigma-computing-series-e-80-million-3-billion-valuation)、Omni (https://omni.co/blog/press-release-omni-series-c-funding)、Scale AI、Mercor（Reuters，经由 Investing.com，https://www.investing.com/news/stock-market-news/ai-training-startup-mercor-valued-at-20-billion-in-latest-funding-round-5016179，2026-11-10）、Snorkel AI (https://snorkel.ai/press/snorkel-ai-raises-350m-to-scale-the-data-factory-for-frontier-ai/) 和 Pinecone；日期和估值口径以各行所载为准；检索 2026-12-03。
[^ma]: AI Data Atlas 数据集 `data/ma_deals.csv`，以下交易的数据行：Databricks–Tabular（TechCrunch, 2024-08-14）、Databricks–Neon（TechRepublic）、Snowflake–Crunchy Data（Snowflake 10-Q，截至 2025-10-31 的季度）、Salesforce–Informatica（Business Wire, 2025-11-18）、IBM–Confluent（IBM release，2026-03-17 完成）、Meta–Scale AI（TechCrunch, 2025-06-13）、ServiceNow–Moveworks（Business Wire, 2025-12-15）、Veeam–Securiti AI、CoreWeave–Weights & Biases、SAP–Dremio（SAP Half-Year Report 2026, 6-K Ex. 99.2, https://www.sec.gov/Archives/edgar/data/1000184/000110465926087251/tm2621275d1_ex99-2.htm，2026-07-23：现金对价约 €0.5B）、AWS–DuckLabs（AWS News Blog, https://aws.amazon.com/blogs/aws/aws-weekly-roundup-welcome-ducklabs-to-the-team-agentic-resource-discovery-ard-and-more-august-31-2026/，2026-08-31；完成时间按约 2026 年 9 月处理）、Prefect–Dagster（https://dagster.io/ 网站横幅，检索 2026-12-03）、MongoDB–Firebolt（MongoDB Form 10-Q for the quarter ended 2026-10-31, https://www.sec.gov/Archives/edgar/data/0001441816/000162828026076464/mdb-20261031.htm，期后事项附注：2026-11-16 完成，扣除所获约 $85M 现金后约 $164M 现金；MongoDB blog, https://mongodb.com/company/blog/news/mongodb-acquires-firebolt，2026-11-17；2022 年 $1.4B 估值依据 Calcalist，媒体报道）、ClickHouse–Xata（ITPro，约 2026-11-09）、Replit–Chroma（Dealroom, 2026-10-28）、Dynatrace–Arize（https://dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize，2026-10-01）、Palo Alto Networks–Applied Compute（8-K Ex. 99.2，2026-11-18）和 Proofpoint–Varonis（Varonis 8-K exhibit, https://www.sec.gov/Archives/edgar/data/0001361113/000121390026109901/ea030861001ex99-1.htm，2026-10-15；DEFM14A，2026-11-16；完成公告，https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-completes-acquisition-varonis，2026-12-28）；检索 2026-12-03（完成公告检索 2026-12-30）。金额口径（已披露、媒体报道、未披露）以各行记录为准。
[^ep-1touch]: Everpure, Inc., Form 10-Q for the quarter ended 2026-05-03, https://www.sec.gov/Archives/edgar/data/0001474432/000147443226000061/pstg-20260503.htm，发布 2026-06；检索 2026-11-01。$125.0M 现金对价（GAAP）；2026-02-23 宣布，2026-05-07 完成。
[^amzn-q3]: Amazon.com, Inc., Form 8-K Exhibit 99.1 (Q3 2026 results), https://www.sec.gov/Archives/edgar/data/0001018724/000101872426000038/amzn-20260930xex991.htm，发布 2026-10-29；检索 2026-11-01。GAAP 分部收入；年化运行率为公司披露。
[^msft-q1]: Runtime Wire, "Microsoft revenue hits $92.3 billion as Azure growth accelerates to 48%," https://runtimewire.com/article/microsoft-revenue-hits-92-3-billion-as-azure-growth-accelerates-to-48，发布 2026-10；检索 2026-11-01。媒体对 Microsoft FY2027 Q1 新闻稿的摘要报道（Microsoft 财年于 6 月 30 日结束）。
[^goog-q3]: Alphabet Inc., Form 8-K Exhibit 99.1 (Q3 2026 results), https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm，发布 2026-10-28；检索 2026-11-01。GAAP 分部收入。
[^orcl-q1]: Oracle Corp., Form 8-K Exhibit 99.1，Q2 FY2027 业绩，https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm，发布 2026-12-14；检索 2026-12-30。Oracle 财年于 5 月 31 日结束。
[^sf-q3]: Snowflake Inc., Form 8-K Exhibit 99.1, "Snowflake Reports Financial Results for the Third Quarter of Fiscal 2027," https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000046/fy2027q3earnings.htm，发布 2026-12-02；检索 2026-12-03。GAAP 收入；NRR 和客户数为公司披露；业绩指引为公司披露。数值以 `data/company_financials.csv` 中的记录为准。
[^mdb-q3]: MongoDB, Inc., "MongoDB, Inc. Announces Third Quarter Fiscal 2027 Financial Results," https://investors.mongodb.com/news-releases/news-release-details/mongodb-inc-announces-third-quarter-fiscal-2027-financial，发布 2026-12-01；检索 2026-12-03。GAAP；FY2027 = Feb 2026–Jan 2027。
[^crm-q3]: Salesforce, "Salesforce Delivers Record Third Quarter Fiscal 2027 Results," https://investor.salesforce.com/news/news-details/2026/Salesforce-Delivers-Record-Third-Quarter-Fiscal-2027-Results/default.aspx，发布 2026-12-02；检索 2026-12-03。GAAP 分部收入；增速按固定汇率计算；Q3 未披露 Data 360 ARR。
[^crm-q2]: Salesforce, Q2 FY2027 results release (investor.salesforce.com) and investor deck, https://s205.q4cdn.com/626266368/files/doc_financials/2027/q2/，发布 2026-08-26；检索 2026-11-01（经由 `meta/verified-facts.md` 第 19 项）。ARR 为公司披露；FY2027 = Feb 2026–Jan 2027。
[^g-dbms24]: Gartner, DBMS market-share abstract (2024 DBMS revenue $119.7B, +13.4%), https://www.gartner.com/en/documents/6494271，发布 2025-05；检索 2026-11-01。分析师估算；完整报告需付费。
[^g-dbms-fc]: Gartner, "Forecast: Database Management Systems, Worldwide, 2023–2029, 2025 Update," abstract, https://www.gartner.com/en/documents/7229830，发布 2025-12；检索 2026-11-01。分析师预测。
[^ch-arr]: ClickHouse via Business Wire, "ClickHouse Tops $250M ARR and 4,000 Customers…," https://www.businesswire.com/news/home/20260527813115/en/，发布 2026-05-27；检索 2026-11-01。ARR 为公司披露。
[^ep-q3]: Everpure, Inc., Form 8-K Exhibit 99.1, "Everpure Announces Third Quarter Fiscal 2027 Financial Results," https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm，发布 2026-11-18；检索 2026-12-03。GAAP 收入；FY2027 收入指引为公司指引；FY2027 ≈ Feb 2026–Jan 2027。
[^storage-eco]: Databricks blog, "Announcing the Databricks Storage Ecosystem: Governing the Enterprise Data Estate Wherever It Lives," https://www.databricks.com/blog/announcing-databricks-storage-ecosystem-governing-enterprise-data-estate-wherever-it-lives，发布 2026-06-10；检索 2026-11-01（引自第 25 章）。
[^db-talks]: The Next Web, "Databricks in early talks to raise at a $225bn valuation, WSJ reports," https://thenextweb.com/news/databricks-valuation-225bn-funding-talks-ghodsi-ipo，发布 2026-11-21；Bloomberg, "Databricks in Talks for $232 Billion Value With New Funding," https://www.bloomberg.com/news/articles/2026-12-02/databricks-in-talks-for-232-billion-value-with-new-funding，发布 2026-12-02（需付费）；检索 2026-12-03。媒体报道的洽谈；截至 2026-12-03 尚无融资轮完成。
[^crwd-zs]: CrowdStrike Holdings and Zscaler, joint release, Form 8-K Exhibit 99.1, https://www.sec.gov/Archives/edgar/data/0001535527/000110465926130785/tm2630454d1_ex99-1.htm，发布 2026-11-23；检索 2026-12-03。已披露：全股票交易，每股 Zscaler 股票换 1.135 股 CrowdStrike 股票，企业价值约 $43.9B；预计于 CrowdStrike FY2028 下半年（2027 年 8 月–2028 年 1 月）完成交割。
[^ignite]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/，发布 2026-11-17；检索 2026-12-03。Azure HorizonDB 全面可用（GA）；AI 功能和 Fabric 镜像仍处于预览阶段。
[^aws-reinvent]: Amazon, "2026 AWS re:Invent News Briefing," https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates，发布 2026-11-30（持续更新）；GeekWire, https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/，发布 2026-12-01；检索 2026-12-03。基于 DuckDB 的 Athena 处于公开预览阶段（公司披露）。
[^sf-expedition]: Snowflake press release, "Snowflake Helps Enterprises Deploy AI Agents with Trusted Business Context and Built-In Controls," https://www.snowflake.com/en/news/press-releases/expedition-2026-business-ontology-ai-gateway/，发布 2026-11-03；检索 2026-12-03（经由搜索摘要）。Business Ontology 处于私有预览阶段。
[^db-genie]: Databricks press release, "Databricks Launches New Always-on Genie: Autonomous AI for Complex Enterprise Work," https://www.databricks.com/company/newsroom/press-releases/databricks-launches-new-always-genie-autonomous-ai-complex，发布 2026-11-11；检索 2026-12-03。Genie 和 Genie Ontology 全面可用（GA）。
[^gcp]: Google Cloud blog, "What's new across Google's Agentic Data Cloud," https://cloud.google.com/blog/products/databases/whats-new-across-googles-agentic-data-cloud，发布 2026-11-04；检索 2026-12-03。
