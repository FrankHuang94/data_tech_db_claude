# 28. 超大规模云厂商的数据平台：AWS、Google、Microsoft 与 Oracle
> **状态：** 上市公司（四大集团）：AWS（Amazon，NASDAQ: AMZN）· Google Cloud（Alphabet，NASDAQ: GOOGL）· Microsoft（NASDAQ: MSFT）· Oracle（NYSE: ORCL）· **总部：** Seattle；Mountain View；Redmond；Austin（Oracle 已于 2026-11-10 在 Nashville 为未来的全球总部破土动工）[^orcl-hq] · **成立：** Amazon 1994 年（AWS 2006 年）；Google 1998 年；Microsoft 1975 年；Oracle 1977 年 · **最新市值：** ~$2.84T / ~$3.59T / ~$3.54T / ~$334B（stockanalysis.com，2026-12-02 收盘）· **最后核实：** 2026-12-03

<a id="tldr"></a>
## 要点速览（TL;DR）

- **超大规模云厂商（hyperscaler）就是最大的数据库厂商。** 在 Gartner 的数据库市场份额排名中，AWS、Microsoft、Oracle 和 Google 位居前列；Gartner 估算该市场 **2024 年规模为 $119.7B，同比增长 13.4%**（分析师估算）。[^gartner-dbms] 四家公司都不单独披露数据库或分析业务收入。它们的数据产品归属于各自的云业务分部，而这些分部如今的增长主要由 AI 基础设施驱动。
- **最新一个季度增长明显提速，但主要来自 AI 算力而非数据产品。** Google Cloud 在 Q3 2026 增长 **103%，达到 $30.7B**（GAAP 分部收入，含 TPU 系统销售）。[^goog-q3] Azure 在 Microsoft 的 Q1 FY2027（2026 年 7–9 月）增长 **48%，达到 $33.2B**（GAAP 产品线收入）。[^msft-q1] Oracle 的云基础设施（OCI）在其 Q1 FY2027（2026 年 6–8 月）增长 **121%**，剩余履约义务（RPO）为 **$664B**；下一季度业绩于 2026-12-14 公布，OCI 增长 **146%** 至 $10.0B，RPO 为 $638B。[^orcl-q1][^orcl-q2] **AWS** 分部销售额在 Q3 2026 增长 **39%，达到 $46.0B**（GAAP 分部收入；约五年来最快增速，高于 Q2 2026 的 37%），Amazon 称该业务的**年化运行率为 $184B**（公司披露）。按收入计，AWS 仍是四家中规模最大、增速最慢的。[^amzn-q3]
- **每家云厂商都提供完整的数据栈，并把制造锁定效应的环节免费送出。** 对象存储、开放表格式（Iceberg 或 Delta）、目录、数据仓库、操作型数据库、向量/RAG 层和 BI 都有原生产品。目录和[零 ETL（zero-ETL）](../glossary.md#zero-etl)复制之所以便宜甚至免费，是因为它们能把数据和工作负载拉到云厂商的计费表上。
- **它们与 Databricks 和 Snowflake 竞争，同时又从后者身上赚钱。** 两家公司都把租用超大规模云基础设施的支出计入营业成本，都通过云市场销售，让客户消耗承诺消费额度合同。Azure Databricks 是 Microsoft 的第一方服务；2026 年 10 月，Oracle 又宣布 Snowflake 将成为由 Oracle 计费的 OCI 第一方服务。[^orcl-snow] 与此同时，Redshift、BigQuery、Fabric 和 Oracle 的 Autonomous AI Lakehouse 都在争夺同一笔预算。
- **2026 年秋季的大会季把数据栈的更多环节推进了云厂商的自有服务。** 在 re:Invent 上，AWS 推出了 **Amazon Athena on DuckDB** 公开预览（2026-12-01），这是其收购 DuckLabs 后的首款产品；AWS 还允许应用把数据行直接流式写入 S3 Iceberg 表（S3 Tables **PutRows**，2026-11-29）。[^athena-duck][^s3t-putrows] Microsoft 在 Ignite 上宣布 **Azure HorizonDB** 正式可用（2026-11-17）。Google 宣布 Knowledge Catalog 的语义模型支持正式可用（2026-11-04），Oracle 则为其 Autonomous AI Lakehouse 增加了对 Iceberg 的完整 SQL 写入能力（2026-10-26）。[^ignite26][^gcp-adc26][^orcl-lakehouse26]
- **Everpure 视角。** 超大规模云厂商在默认对象存储层与 Everpure 竞争（S3 事实上是[湖仓一体（lakehouse）](../glossary.md#lakehouse)的底座）。它们同时也是渠道：Everpure Cloud 原生运行在 Azure 上。对 Everpure 有利的逆向趋势是主权和本地部署需求，就连超大规模云厂商自己也在用区域内和本地部署版本来满足这类需求。[^ep-acc26]

<a id="snapshot-table"></a>
## 概览表

| 项目 | AWS（Amazon） | Google Cloud（Alphabet） | Microsoft（Azure、Fabric） | Oracle（OCI、Database） |
|---|---|---|---|---|
| 母公司市值 | ~$2.84T（2026-12-02） | ~$3.59T（2026-12-02） | ~$3.54T（2026-12-02） | ~$334B；EV ~$466B（2026-12-02） |
| 财年 | 自然年 | 自然年 | 截至 6 月 30 日（Q1 FY2027 = 2026 年 7–9 月） | 截至 5 月 31 日（Q1 FY2027 = 2026 年 6–8 月） |
| 最新云收入 | $46.0B，+39%（Q3 2026，GAAP 分部）；分部营业利润 $17.8B；$184B 年化运行率（公司披露） | $30.7B，+103%（Q3 2026，GAAP 分部） | Azure $33.2B，+48%（Q1 FY2027，GAAP 产品线）；Microsoft Cloud $63.9B，+30% | OCI $7.4B，+121%；总收入 $19.3B（Q1 FY2027，GAAP）。Q2 FY2027：OCI $10.0B，+146%；总收入 $22.1B |
| 积压订单信号 | 本章不涉及 | 本章不涉及 | 商业 RPO $677B，+73%（10-Q） | RPO $664B，同比 +$209B；2026-11-30 为 $638B |
| 现金流信号 | 不适用 | Q3 2026 资本开支 $51.4B | Q1 FY2027 资本开支 $39.4B（10-Q；不含融资租赁） | TTM 自由现金流（FCF）**–$28.7B**（经营现金流 $46.9B 减资本开支 $75.7B；非 GAAP） |
| 旗舰数据产品 | S3、S3 Tables、Redshift、Athena、Aurora、DynamoDB、SageMaker | BigQuery、Spanner、AlloyDB、Looker | Fabric/OneLake、Power BI、Azure SQL、Cosmos DB、HorizonDB | Oracle AI Database 26ai、Exadata、Autonomous DB |
| 对 Databricks/Snowflake 的立场 | 托管方、云市场、竞争者；已拥有 DuckLabs（2026 年 9 月完成） | 托管方、云市场、竞争者；与 Unity Catalog 实现双向目录联邦（2026 年 11 月） | 第一方 Azure Databricks；Fabric 与之竞争；Snowflake 签订多年期 Azure 承诺 | 在三大云上都是 Database@ 合作伙伴；Snowflake 将成为 OCI 第一方服务（规划中） |

*图 28.1 — 概览。资料来源：`data/public_comps.csv` 与 `data/company_financials.csv`（stockanalysis.com 快照，2026-12-02 收盘）、Amazon、Alphabet、Microsoft 和 Oracle 向 SEC 提交的文件，以及关于合作关系各行的 Snowflake 和 Oracle 公告。[^comps][^amzn-q3][^goog-q3][^msft-q1][^orcl-q1][^orcl-q2][^orcl-fcf][^sf-q3][^orcl-snow][^uc-gcp] 各家分部口径不同，因此收入一行不可直接比较。*

<a id="origin-story-and-strategic-arc"></a>
## 起源与战略演进

<a id="aws-storage-first-everything-else-on-top"></a>
### AWS：先做存储，其他一切建在其上

Amazon 于 2006 年 3 月推出 S3，早于 EC2。[^history] 二十年后，这一先后顺序仍能解释 AWS 的数据战略。S3 成为企业存放文件的默认之地，此后的每一款分析产品都被设计为从 S3 读取数据。DynamoDB（2012 年）源自 Amazon 2007 年关于其购物车存储系统的 Dynamo 论文。[^dynamo][^history] Redshift（2012 年 11 月发布）以价格优势冲击本地部署数据仓库，AWS 称按预留定价每 TB 每年不到 $1,000。[^redshift-2012] Aurora（2014 年）把数据库引擎与一个共享的、日志结构化的存储服务分离开来。[^aurora] Glue 和 Athena（2016–17 年）让 S3 无需加载到别处即可查询。[^glue-ga]

2019 年推出的 RA3 节点在基于 S3 的托管存储之上，为 Redshift 实现了[存算分离（separation of storage and compute）](../glossary.md#separation-of-storage-and-compute)。这是对 Snowflake 的直接回应。[^ra3-launch] 自 2022 年以来，主线变成了消除数据管道、把表直接放进存储*内部*。零 ETL 集成把 Aurora 和 DynamoDB 复制到 Redshift。[^zetl-2022][^zetl-ga] S3 Tables（2024 年 12 月）让托管 Apache Iceberg 成为 S3 的一种原生存储桶类型。[^s3tables] S3 Vectors 在 re:Invent 2025 上正式发布（GA）。[^reinvent25] 2026 年 8 月，AWS 同意以未披露金额收购 DuckDB 背后的公司 **DuckLabs**。DuckDB 仍在独立的 DuckDB Foundation 下保持 MIT 许可，AWS 将其定位于智能体（agent）和 S3 上的就地分析。[^ducklabs] 交易于 2026 年 9 月完成，DuckLabs 成为 AWS 的子公司；确切日期未披露。[^ducklabs-close] 三个月后，AWS 预览了基于 DuckDB 重建的 Athena。[^athena-duck]

<a id="google-the-research-lab-that-productised-its-papers"></a>
### Google：把论文产品化的研究实验室

Google 的数据产品是其内部系统的商业版本，这些系统最早都在研究论文中描述过：Bigtable（2006 年）、Dremel（2010 年）和 Spanner（2012 年）。[^bigtable][^dremel][^spanner] BigQuery 是 Dremel 对外的产品形态，2010 年发布预览，约在 2011–2012 年正式可用。[^dremel20] 它从第一天起就是无服务器的，客户从不需要规划集群规模。它的短板在市场进入（GTM），而不在技术。因此 Google 收购了 Looker（$2.6B，2020 年 2 月完成）以获得语义层（semantic layer），又收购了 Dataform（2020 年）以获得 SQL 数据转换能力。[^looker-acq][^dataform] 随后 BigLake 和 BigQuery Omni 把 BigQuery 扩展到开放格式和其他云。2025–26 年的阶段主题是智能体：Agentspace 于 2025 年 10 月更名为 **Gemini Enterprise**，Dataplex Universal Catalog 于 2026 年更名为 **Knowledge Catalog**，Vertex AI 于 2026 年 4 月更名为 **Gemini Enterprise Agent Platform**。[^gemini-ent][^gcp-kc][^vertex-rename]

<a id="microsoft-from-sql-server-to-a-saas-lake"></a>
### Microsoft：从 SQL Server 到 SaaS 数据湖

Microsoft 的数据业务建立在 SQL Server 和 Excel 之上，后来又加上 Power BI。Azure SQL Database 和 Cosmos DB（2017 年）把这一业务搬上了云。[^history] 决定性的合作发生在 2017–18 年：Microsoft 没有自建 Spark 平台，而是把 **Azure Databricks** 做成第一方服务，由 Microsoft 负责销售、计费和支持。[^adb-ga] Azure Synapse（2019 年）是 Microsoft 自研统一分析平台的一次较弱尝试。**Microsoft Fabric** 于 2023 年 5 月发布、2023 年 11 月正式可用，取代 Synapse 成为战略押注。它是一个 SaaS 分析套件，建立在单一的租户级数据湖 **OneLake** 之上，沿用与 Power BI Premium 相同的容量计费模式。[^fabric-launch] 在 Ignite 2025 上，Microsoft 宣布 Fabric 的操作型数据库正式可用，预览了 **Fabric IQ** 语义层，并预览了可横向扩展的 PostgreSQL 服务 **Azure HorizonDB**。[^ignite25] HorizonDB 在 Ignite 2026 上正式可用。[^ignite26]

<a id="oracle-the-incumbent-turned-ai-landlord"></a>
### Oracle：从守成者变身 AI 房东

Oracle 在 1979 年推出了最早的商用 SQL 数据库之一，[^history] 至今仍拥有最深厚的关键任务 OLTP 装机基础。其硬件战略（Exadata，2008 年）和 **Autonomous Database**（2017 年发布）都旨在把这一基础留在 Oracle 自研的基础设施上。[^history] OCI 的“Gen 2”云起步较晚。随后 Oracle 完成了两次转向。第一，它不再坚持让客户迁往 OCI，而是把 Oracle Database 硬件放进竞争对手的云*内部*：**Oracle Database@Azure**（2023 年发布）、**@Google Cloud** 和 **@AWS**（2024 年）。[^history][^oracle-dbazure] 第二，它成为 AI 实验室的算力房东。这让 OCI 成为本章中增长最快的云业务线，并填满了它的积压订单。2025 年 10 月更名为 **Oracle AI Database 26ai**，把向量、智能体和湖仓访问能力放进了核心数据库。[^oracle-aiworld]

```mermaid
timeline
    title 超大规模云厂商数据产品发布史 2006 至 2026
    2006 : Amazon S3 上线 : Bigtable 论文
    2010 : Dremel 论文与 BigQuery 预览
    2012 : DynamoDB 上线 : Redshift 发布 : Spanner 论文
    2014 : Aurora 发布 : Google 收购 Firebase
    2017 : Cosmos DB 与 Cloud Spanner : Autonomous Database 发布 : AWS Glue
    2018 : Azure Databricks 作为第一方服务正式可用
    2019 : Redshift RA3 托管存储 : Google 同意收购 Looker : Microsoft 收购 Citus Data
    2022 : AWS 发布零 ETL : AlloyDB 推出
    2023 : Microsoft Fabric 正式可用 : Oracle Database at Azure 发布
    2024 : S3 Tables : Oracle Database at Google Cloud 与 AWS : 新一代 SageMaker 发布
    2025 : Aurora DSQL 正式可用 : S3 Vectors 正式可用 : Gemini Enterprise : Oracle AI Database 26ai : Fabric IQ 与 HorizonDB 预览
    2026 : 更名 Knowledge Catalog : BigQuery 跨云湖仓 : AWS 收购 DuckLabs : Oracle RPO 达 6640 亿美元 : HorizonDB 正式可用 : Athena on DuckDB 预览
```

*图 28.2 — 二十年的产品发布。每家云厂商都从存储和单一数据库（2006–2014 年）走向托管数据仓库（2012–2019 年），再走向存储内部的开放表、零 ETL 和智能体（2022–2026 年）。2026 年一行包含 re:Invent 2026 和 Ignite 2026 的发布。[^athena-duck][^ignite26]*

<a id="product-and-technology"></a>
## 产品与技术

<a id="the-four-stacks-side-by-side"></a>
### 四套技术栈并排对比

四家云厂商如今都提供了[第 1 章](../01-data-systems-foundations/ch01-data-stack-map.md)所述数据栈的每一层。差别在于*各家把哪一层当作锚点*。AWS 以存储为锚：S3 是记录系统，其他一切都从它读取。Google 以查询引擎为锚，因为客户冲着 BigQuery 而来。Microsoft 以 SaaS 工作空间以及 Office/Power BI 用户为锚。Oracle 以数据库本身为锚，并把它带到客户偏好的任何一朵云上。

```mermaid
flowchart LR
    subgraph AWS["AWS：以存储为锚"]
        direction TB
        A1["S3 加 S3 Tables<br/>托管 Iceberg"] --> A2["Glue Data Catalog<br/>SageMaker Catalog"]
        A2 --> A3["Redshift、Athena、EMR"]
        A3 --> A4["Aurora、DSQL、DynamoDB"]
        A4 --> A5["Bedrock 知识库、S3 Vectors"]
        A5 --> A6["QuickSight"]
    end
    subgraph GCP["Google Cloud：以引擎为锚"]
        direction TB
        G1["Cloud Storage 加 Lakehouse<br/>Iceberg，原 BigLake"] --> G2["Knowledge Catalog<br/>原 Dataplex"]
        G2 --> G3["BigQuery<br/>源自 Dremel"]
        G3 --> G4["Spanner、AlloyDB、Bigtable"]
        G4 --> G5["Gemini Enterprise<br/>Agent Platform"]
        G5 --> G6["Looker"]
    end
    subgraph MS["Microsoft：以工作空间为锚"]
        direction TB
        M1["ADLS 加 OneLake<br/>Delta 与 Parquet"] --> M2["OneLake 目录<br/>Purview"]
        M2 --> M3["Fabric Warehouse<br/>Azure Databricks"]
        M3 --> M4["Azure SQL、Cosmos DB<br/>Postgres、HorizonDB"]
        M4 --> M5["Microsoft Foundry<br/>Fabric IQ"]
        M5 --> M6["Power BI"]
    end
    subgraph ORA["Oracle：以数据库为锚"]
        direction TB
        O1["OCI Object Storage<br/>Exadata 存储"] --> O2["Data Catalog<br/>Iceberg 访问"]
        O2 --> O3["Autonomous AI Lakehouse"]
        O3 --> O4["AI Database 26ai<br/>Exadata、Database at 各云"]
        O4 --> O5["AI Vector Search<br/>库内智能体"]
        O5 --> O6["Analytics Cloud"]
    end
```

*图 28.3 — 四套技术栈，自上（存储）而下（BI）。各层可以一一对应，但重心不同：AWS 是 S3，Google 是 BigQuery，Microsoft 是 Fabric 工作空间，Oracle 是数据库引擎。*

| 能力 | AWS | Google Cloud | Microsoft | Oracle |
|---|---|---|---|---|
| 对象存储 | S3（自 re:Invent 2025 起单对象最大 50 TB） | Cloud Storage | Azure Blob / ADLS Gen2；OneLake 作为逻辑层 | OCI Object Storage |
| 托管开放表 | S3 Tables（Iceberg；支持全部 v3 数据类型；PutRows 流式写入，2026 年 11 月） | Google Cloud Lakehouse Iceberg 表（2026 年 4 月前名为 BigLake） | OneLake Delta（通过表 API 和元数据虚拟化支持 Iceberg） | Autonomous AI Lakehouse（Iceberg 读取，外加完整 SQL 创建/更新/删除，2026 年 10 月） |
| 目录 / 数据治理 | Glue Data Catalog、Lake Formation、SageMaker Catalog；AWS Context 图谱（2026 年 12 月） | Knowledge Catalog（原 Dataplex Universal Catalog；语义模型 2026 年 11 月正式可用）；Lakehouse runtime catalog（Iceberg REST；原 BigLake metastore） | OneLake 目录、Microsoft Purview | OCI Data Catalog；Data Safe |
| 数据仓库 / SQL 分析 | Redshift（RA3、Serverless）、Athena（DuckDB 引擎预览，2026 年 12 月） | BigQuery | Fabric Data Warehouse；Synapse（遗留） | Autonomous Data Warehouse |
| Spark / 数据湖处理 | EMR、Glue | Dataproc、BigQuery Spark | Fabric Spark；Azure Databricks（第一方） | OCI Data Flow |
| 关系型 OLTP | Aurora（Postgres/MySQL）、RDS | AlloyDB、Cloud SQL | Azure SQL、SQL Server 2025、Azure Database for PostgreSQL、Fabric HorizonDB（预览） | Oracle AI Database 26ai、Exadata、MySQL HeatWave |
| 分布式 SQL | Aurora DSQL（2025 年 5 月正式可用） | Spanner；面向混合云与边缘的 Spanner Omni（2026 年 11 月正式可用） | Azure HorizonDB（2026 年 11 月正式可用）、Cosmos DB for PostgreSQL | Globally Distributed Database |
| NoSQL / 键值 | DynamoDB | Bigtable、Firestore | Cosmos DB | Oracle NoSQL；核心数据库内的 JSON |
| 零 ETL / 镜像 | Aurora、RDS、DynamoDB 到 Redshift；应用到 S3 Tables；Aurora PostgreSQL 到 S3 Tables（预览） | Spanner、AlloyDB、Cloud SQL 到 BigQuery（正式可用，Next '26） | Fabric 镜像（Azure SQL、Cosmos DB、Snowflake 等） | GoldenGate；库内湖仓 |
| 向量 / RAG | S3 Vectors；Bedrock Knowledge Bases；OpenSearch | BigQuery 向量检索；AlloyDB ScaNN | Azure AI Search；SQL Server 2025 与 Cosmos DB 中的向量 | 核心数据库内的 AI Vector Search |
| AI / 智能体平台 | Bedrock、AgentCore、SageMaker Unified Studio | Gemini Enterprise Agent Platform（原 Vertex AI）；Gemini Enterprise；Data Agent Kit（正式可用） | Microsoft Foundry；Copilot；Fabric IQ（核心功能预览；Copilot 集成 2026 年 11 月正式可用） | OCI Generative AI；库内智能体 |
| BI | QuickSight | Looker、Looker Studio | Power BI | Oracle Analytics Cloud |
| 跨云覆盖 | Database Savings Plans；有限 | 针对 AWS/Azure 数据的 BigQuery 跨云湖仓 | 指向 S3、GCS 等的 OneLake 快捷方式 | Database@AWS、@Azure、@Google Cloud |
| 第三方湖仓 | 通过 Marketplace 提供 Databricks 和 Snowflake | 通过 Marketplace 提供 Databricks 和 Snowflake | Azure Databricks 为第一方；Snowflake 通过 Marketplace | 多云数据库合作伙伴，而非湖仓托管方 |

*图 28.4 — 产品映射：14 项能力 × 四家云厂商。资料来源：re:Invent 2025 与 2026、Next '26、Google 2026 年 11 月的 Agentic Data Cloud 更新、Ignite 2025 与 2026，以及 Oracle AI World 2025 与 2026 的汇总；产品文档。[^reinvent25][^aws-analytics25][^reinvent26][^next26][^gcp-adc26][^ignite25][^ignite26][^oracle-aiworld][^orcl-lakehouse26][^onelake-irc][^biglake-irc] 产品名称及预览/正式可用标签变化频繁；在会议中使用前请核对当前名称。*

**2026 年秋季大会季带来了哪些变化。** 下表列出了四家云厂商在 2026 年 10 月下旬至 12 月初的主要大会上发布的数据层产品。请仔细阅读“状态”一列：好几项重磅发布仍处于预览阶段。

| 云厂商（大会，日期） | 发布内容 | 状态（公司披露） | 对数据栈的意义 |
|---|---|---|---|
| AWS（re:Invent，2026-12-01） | 由 DuckDB 驱动的 Amazon Athena，外加分布式附加组件“DuckDB Scales” | 在 5 个区域公开预览；目标 2027 年正式可用 | DuckLabs 交易后的首款产品；把进程内引擎放到 S3 上的无服务器 SQL 背后 |
| AWS（2026-11-29） | S3 Tables PutRows | 已上线 | 流式数据摄取变成一个存储 API，在简单场景下绕开 Kafka 式数据管道 |
| AWS（re:Invent） | Aurora PostgreSQL 到 S3 Tables 的复制；AWS Context 图谱 | 预览；正式可用 | 零 ETL 落地到开放的 Iceberg；免费的元数据图谱把目录工作拉到 AWS 上 |
| Microsoft（Ignite，2026-11-17） | Azure HorizonDB | 正式可用（AI 功能和 Fabric 镜像仍处于预览） | 超大规模云厂商的横向扩展 Postgres，对标 Aurora、AlloyDB 和 Lakebase |
| Microsoft（Ignite） | Fabric HorizonDB；Azure Databricks 原生使用 OneLake 存储 | 预览；正式可用 | Fabric 工作空间内的操作型 Postgres；同一份数据由 Fabric 和 Unity Catalog 共同治理 |
| Google（Agentic Data Cloud，2026-11-04） | Knowledge Catalog 语义模型；BigQuery Graph；Spanner Omni | 正式可用 | 目录成为横跨 BigQuery、Databricks、Snowflake 和 dbt 定义的智能体上下文 |
| Oracle（AI World，2026-10-26/27） | Autonomous AI Lakehouse 中的 Iceberg 创建/更新/删除；Snowflake 作为 OCI 第一方服务 | 已宣布；Snowflake on OCI 处于规划中，尚无日期 | Oracle 向开放表开放其湖仓，并转售其最大的分析竞争对手 |

*图 28.4a — 2026 年秋季数据层发布。资料来源：re:Invent、Ignite、Google 与 Oracle 的公告。[^athena-duck][^s3t-putrows][^reinvent26][^ignite26][^onelake-adb][^gcp-adc26][^orcl-lakehouse26][^orcl-snow] 预览项目在正式可用前可能变化；AWS 各项状态以 AWS 自己的发布公告为准。*

### AWS

**S3 作为底座。** 几乎所有湖仓引擎，包括 Databricks、Snowflake 外部表、Trino、DuckDB 和 ClickHouse，都把 S3 API 当作存储接口。AWS 的战略是把过去属于引擎的功能*下沉到 S3*。**S3 Tables** 把 Iceberg 表存放在“表存储桶（table bucket）”中，并以托管服务的形式执行压缩合并和快照清理。这把[小文件问题（small-files problem）](../glossary.md#small-files-problem)从客户的待办清单中移除，并让表而非对象成为计费单位。[^s3tables] 在 re:Invent 2025 上，AWS 为 S3 Tables 增加了 Intelligent-Tiering 存储类别和复制功能，在 EMR、Glue 和 S3 Tables 中支持 Iceberg v3，并宣布 **S3 Vectors** 正式可用。S3 Vectors 每个索引最多支持 2B 个向量，查询延迟约 100 ms，AWS 称成本比替代方案最多低 90%（公司说法）。[^reinvent25][^aws-analytics25]

**re:Invent 2026（11 月 30 日至 12 月 4 日）沿着同一方向更进一步。** 三项 S3 Tables 发布对数据架构意义重大。**PutRows**（2026-11-29）允许应用把数据行直接写入 Iceberg 表，中间无需 Kafka、Firehose 或 Spark 作业；数据行约一分钟后即可查询，AWS 称其成本比自建流式摄取最多低 80%（公司说法）。[^s3t-putrows] 一项托管迁移功能可把在 Glue 中注册的 Hive 表就地转换为 Iceberg（2026-11-04），S3 Tables 现已支持全部 Iceberg v3 数据类型，包括 variant 和地理空间类型（2026-09-30）。[^s3t-migrate] 在数据库一侧，AWS 预览了从 Aurora PostgreSQL 到 S3 Tables 的持续复制，这是落地到开放 Iceberg 而非 Redshift 的零 ETL，同时还预览了 Aurora 数据库分支功能。[^reinvent26] 以正式可用形式推出的 **AWS Context** 会免费构建一张图谱，描绘企业数据在 Aurora、RDS、DynamoDB、Athena、Redshift 和 S3 Tables 之间如何关联；其与 Databricks 和 Snowflake 的连接仍处于预览。另外，Glue Data Catalog 于 2026-11-29 推出对 Snowflake Horizon 和 Databricks Unity Catalog 资产的搜索与查询，在该目录可用的所有区域提供，未标注为预览。[^reinvent26] 综合来看，数据摄取、表维护、迁移和元数据都在向贴近存储的服务迁移，而这些服务由 AWS 按自己的计量单位定价。

**引擎与统一层。** Redshift 是数据仓库（RA3 托管存储；Serverless 按 RPU 小时计费）。Athena 和 EMR 分别是无服务器 SQL 和 Spark 选项。2024–25 年的“新一代 SageMaker”把 SageMaker 从机器学习工具变成了伞形产品。**SageMaker Unified Studio** 是覆盖 Redshift、Athena、EMR、Glue 和 Bedrock 的统一工作空间。**SageMaker Lakehouse** 通过一个兼容 Iceberg 的目录对外暴露 S3 和 Redshift 数据。[^sm-lakehouse][^aws-analytics25] Glue Data Catalog 和 Lake Formation 仍是底层的权限与元数据引擎。该目录支持 [Iceberg REST 目录（Iceberg REST catalog）](../glossary.md#iceberg-rest-catalog)协议，因此第三方引擎也能使用它。[^glue-irc]

**操作型数据库。** Aurora 是 AWS 最大的关系型数据库业务（兼容 Postgres 和 MySQL，采用日志结构化共享存储）。**Aurora DSQL** 于 2025 年 5 月 27 日正式可用，是一款具备多区域强一致性的无服务器分布式 SQL 数据库。AWS 的可用性设计目标为单区域 99.99%、多区域 99.999%（公司披露）。[^dsql-ga] DynamoDB 是键值存储的主力。**Bedrock Knowledge Bases** 把检索增强生成（RAG）打包成产品：它对文档进行切块、嵌入并存入向量存储，再为 Bedrock 模型检索。[^bedrock-kb] DuckLabs 为 AWS 带来了一个可以嵌入其他服务运行的进程内引擎。由 DuckDB 驱动的分析功能最先在 Aurora PostgreSQL 中上线。[^ducklabs] 更大的一步出现在 2026-12-01：**由 DuckDB 驱动的 Amazon Athena** 在五个区域进入公开预览，成为首个基于 DuckDB 重建的 AWS 分析服务。AWS 称其速度最高可达 Athena 引擎 v3 的 2 倍，对扫描 100 GB 及以上数据的查询成本最多低 50%（公司说法）。分布式附加组件 **DuckDB Scales** 可把大型查询拆分到多个节点上执行，AWS 表示将于 2027 年将其开源。AWS 还表示 DuckDB 将在 2027 年进入 EMR 和 Redshift，并建议在 Athena-on-DuckDB 正式可用（目标 2027 年）之前，生产环境继续使用引擎 v3。[^athena-duck] AWS 的模型服务 Bedrock 已被超过 300,000 家组织用于推理（公司披露，re:Invent 2026）。[^reinvent26]

### Google Cloud

**BigQuery 就是产品本身。** BigQuery 把存储（Colossus 文件系统，采用专有列式格式）、计算（Dremel “slot”）和分布式内存 shuffle 层拆分开，并通过 Google 的数据中心网络连接起来。客户可以按扫描的 TB 数付费（按需），也可以购买预留的 slot 容量。[^dremel20] 由于它在“无服务器”一词流行之前就已是无服务器形态，客户无需规划集群规模，也不会忘记关闭闲置的仓库，这仍是它相对预置型竞品的主要优势。**Lakehouse**（2026 年 4 月前名为 BigLake）把 BigQuery 的治理能力扩展到 Cloud Storage 中的 Iceberg 表。其元数据存储暴露 Iceberg REST 端点，使 Spark 和其他引擎可以共享同一批表。[^biglake-irc] BigQuery ML 和 Gemini in BigQuery 让分析师在数据仓库内训练模型并生成 SQL 或 Python。

**Next '26 的变化。** 从 Spanner、AlloyDB 和 Cloud SQL 到 BigQuery 的实时复制现已正式可用，复制到 Iceberg 表的功能处于预览阶段。**跨云湖仓**让 BigQuery 无需搬迁即可查询存放在 AWS 或 Azure 中的数据。BigQuery 的远程 [MCP](../glossary.md#model-context-protocol) 服务器已正式可用。[^next26] **Knowledge Catalog**（原 Dataplex Universal Catalog；API 名称不变）是数据治理与语义元数据层。Google 把它定位为智能体的上下文，而不仅仅是数据清单。[^gcp-kc]

**2026 年 11 月的更新。** Google 的“Agentic Data Cloud”更新（2026-11-04）宣布 Knowledge Catalog 对语义模型的支持正式可用，覆盖 BigQuery、Looker LookML、Databricks、Snowflake、dbt 和 SAP 的定义。它增加了与 Oracle AI Database@Google Cloud、Snowflake、Databricks Unity Catalog、Atlan 和 Collibra 的元数据联邦；Google 称内部测试显示智能体准确度提高约 4 倍、token 用量最多减少 75%（公司说法）。BigQuery Graph 和 Data Agent Kit（面向 VS Code、Claude Code 和 Antigravity，内置原生 MCP 工具）正式可用，无边界湖仓的跨云互连和缓存也正式可用；Google 还表示其托管的 Iceberg 数据量同比增长超过两倍（公司披露）。[^gcp-adc26] 两周后，Databricks 与 Google 宣布双向目录联邦：Unity Catalog 可以挂载 Google 托管的 Iceberg 表，BigQuery 也可以在不复制的情况下读取 Unity Catalog 托管的表。[^uc-gcp] 这正是 Google 模式的缩影：在引擎上与 Databricks 竞争，在目录上与之合作，以确保数据始终可以从 BigQuery 查询。

**操作型数据库。** Spanner 是基于 [TrueTime](../glossary.md#truetime) 的全球分布式 SQL 数据库（见[第 4 章](../01-data-systems-foundations/ch04-distributed-databases.md)）。**AlloyDB** 是 Google 兼容 PostgreSQL 的服务，具备解耦的存储层、用于分析查询的内存**列式引擎**，以及基于 **ScaNN**（Google 自研的近似最近邻（ANN）库）的向量索引。[^alloydb] 同一次 11 月更新还增加了 AlloyDB 对 Iceberg 的直接访问（可与实时 Postgres 数据行关联查询），预览了 **AlloyDB Express** 和“面向智能体的 PostgreSQL”模式，并宣布 **Spanner Omni** 正式可用，使 Spanner 可在混合云、边缘和其他云环境中运行。[^gcp-adc26] Bigtable（宽列）和 Firestore（文档型，来自对 Firebase 的收购）覆盖 NoSQL 一端。在最上层，**Gemini Enterprise**（原 Agentspace）是面向员工的智能体产品，可跨企业数据源检索，并连接 BigQuery 和 Looker 的语义。[^gemini-ent]

### Microsoft

**Fabric 与 OneLake。** Fabric 是一个 SaaS 套件，涵盖数据工程（Spark）、Data Factory 数据管道、数据仓库、实时智能、数据科学和 Power BI。所有这些都建立在 **OneLake** 之上，每个租户一个逻辑数据湖。OneLake 以 Delta Lake 格式（Parquet 加事务日志）存储表，并可向 Iceberg 读取方暴露这些表。[^onelake-irc] 有两种机制让它做到“一份副本”。**快捷方式（Shortcuts）**是指针，可把 ADLS、S3、Google Cloud Storage 等存储中的数据挂载到 OneLake 而无需复制。**镜像（Mirroring）**把 Azure SQL、Cosmos DB 和 Snowflake 等操作型数据库持续复制为 OneLake 中的 Delta 表。镜像计算免费，每购买一个容量单位还附带免费的镜像存储。[^fabric-mirror] Ignite 2025 宣布 **Fabric 数据库**（Fabric 内的 SQL 数据库和 Cosmos DB）正式可用，并将面向智能体的语义“本体”层 **Fabric IQ** 与 Work IQ、Foundry IQ 一同推出预览。[^ignite25] Ignite 2026（11 月 17–20 日）推出了 **Fabric HorizonDB** 预览，这是 Fabric 内的一款无服务器 Postgres，可在数秒内完成配置、空闲时自动暂停，并以 Delta 格式镜像到 OneLake。Ignite 2026 还宣布 Fabric 中的 Database Hub 正式可用、Fabric IQ 与 Microsoft Copilot 的集成正式可用，以及 Azure Databricks Unity Catalog 托管表原生存储于 OneLake 的功能正式可用，使同一份数据可由两款产品共同治理。[^ignite26][^onelake-adb] Salesforce Data 360 现在可以就地查询 OneLake 数据（正式可用）。[^ignite26]

**数据库与 AI。** Azure SQL 和 **SQL Server 2025** 承载关系型业务。SQL Server 2025 于 2025-11-18 正式发布，带有原生 `VECTOR` 数据类型和距离函数；基于 DiskANN 的向量索引以预览功能形式提供。[^sqlserver25] Cosmos DB 是多模型 NoSQL 服务。在 Azure Database for PostgreSQL 之外，新增了 **Azure HorizonDB**，这是一款可横向扩展、兼容 Postgres 的服务，Microsoft 称其吞吐量最高可达开源 Postgres 的 3 倍（公司说法）。它于 2025 年推出预览，并在 Ignite 2026 上正式可用；其 AI 函数、AI 数据管道和到 Fabric 的镜像仍处于预览阶段，Azure Database Migration Service 中的 Oracle 到 PostgreSQL 迁移功能也是如此。[^ignite25][^ignite26] **Microsoft Purview** 负责在 Microsoft 365 和 Azure 之间进行数据分类、数据血缘和数据防泄漏（见[第 15 章](../02-pipelines-and-governance/ch15-governance-security-privacy.md)）。[^purview] **Microsoft Foundry**（原 Azure AI Foundry）是模型与智能体平台。**Power BI** 是分发引擎，把 Fabric 推到数以百万计的现有用户面前。

### Oracle

**数据库即平台。** **Oracle AI Database 26ai**（2025 年 10 月）把向量检索、JSON/关系二元性、图和智能体功能内置于核心引擎。其主张是让 AI 走向数据，而不是把数据复制到 AI 服务中。[^oracle-aiworld] **Exadata** 是 Oracle 的工程化系统：数据库服务器加存储服务器，在靠近数据的位置执行 SQL 过滤（“smart scan”），并通过 RDMA 互连。运行在 **Exascale** 上的 Exadata Database Service（一种多租户池化版本），以及可查询对象存储中 Iceberg 数据的 **Autonomous AI Lakehouse**，均在 Oracle AI World 上宣布正式可用。[^oracle-aiworld] **MySQL HeatWave** 为 MySQL 增加了内存分析引擎。

**Oracle AI World 2026（Las Vegas，自 2026-10-26 起）。** Oracle 的核心信息是：面向智能体的信任应当在数据库内部强制执行。其 **Deep Trust AI Architecture** 对每一个 SQL 请求应用终端用户的访问规则（Deep Data Security），并允许管理员把支出上限等业务规则声明为智能体无法绕过的 **SQL 断言（SQL assertions）**。[^orcl-deeptrust] Autonomous AI Lakehouse 获得了对 Iceberg 表的完整 SQL 创建、更新和删除能力，以及一个基于 Essbase 的业务模拟引擎；Business Semantic Layer 和 AI Data Catalog 则承诺“在 12 个月内”推出，因此尚不是产品。[^orcl-lakehouse26] Oracle 还表示，计划为其在 AWS、Azure 和 Google Cloud 上的数据库服务申请 FedRAMP 授权（这是计划，而非认证）。[^orcl-fedramp]

**Database@ 各大云。** Oracle 把 Exadata 硬件安装在 Microsoft、Google 和 AWS 的数据中心里，并在那里以服务形式运行 Oracle Database。客户通过宿主云的云市场购买，并消耗其在该云上的承诺额度。截至 2025 年 10 月，Database@Azure 已在 28 个区域运行，Database@Google Cloud 在 8 个区域运行、另有 9 个在规划中。Oracle Database@AWS 正在扩张，但我们未找到官方区域数量。[^oracle-dbazure][^oracle-aiworld] 这是本章中竞合关系最清晰的案例：三家竞争对手托管 Oracle 的硬件，因为它们客户最重要的数据库就运行在这些硬件上。2026 年 10 月，这种安排开始反向运作。Oracle 宣布 **Snowflake 将成为原生的 OCI 第一方服务**，由 Oracle 负责定价和计费，Oracle Universal Credits 也可用于该服务。目前尚未公布上线日期或定价。[^orcl-snow]

> **深入（L3）。** BigQuery 的速度来自三个解耦的层级，而不是某个巧妙的索引。存储位于 Colossus 上，采用列式格式，其编码和统计信息让引擎得以跳过数据。计算是按查询阶段分配的 Dremel 工作节点池（“slot”）。中间结果通过一个独立的远程内存 **shuffle** 服务传递，因此各阶段可以独立扩展，某个工作节点失败也不会丢失 shuffle 数据。Melnik 等人 2020 年发表于 VLDB 的回顾论文详细介绍了无服务器调度、解耦 shuffle 和列式存储如何从 2010 年的设计演进而来。[^dremel20] AWS Redshift RA3 和 Snowflake 则通过在对象存储前用本地 SSD 缓存热数据，实现了类似的分离。

<a id="how-it-makes-money"></a>
## 盈利模式

<a id="pricing-units-and-where-the-margin-sits"></a>
### 计价单位与利润所在

超大规模云厂商以类似基础设施的单位为数据产品定价：每 GB 每月的存储、请求次数、扫描的 TB 数（Athena、BigQuery 按需）、slot 小时或 RPU 小时（BigQuery 版本、Redshift Serverless）、DynamoDB 读/写单位，以及**容量单位**（Fabric 和 Power BI Premium，一个由所有 Fabric 工作负载共享的预留资源池；见[基于容量的定价（capacity-based pricing）](../glossary.md#capacity-based-pricing)）。数据产品很少需要单独自负盈亏，它的回报来自它所带动的计算、存储和网络消费。BigQuery 客户还会购买 Cloud Storage、Dataflow、Vertex/Gemini token 和出口流量。Fabric 客户通常早已为 Microsoft 365 和 Power BI 席位付过费。

这就是制造黏性的环节之所以便宜或免费的原因：

- **目录。** Glue Data Catalog 在免费额度之上按对象数和请求数收取少量费用，Microsoft 则把 OneLake 目录并入 Fabric 容量。[^glue-pricing] Google 的 Knowledge Catalog 对自动摄取的技术元数据（如 BigQuery 表条目和模式）免收存储费；客户自行添加的元数据约为每 GiB 每月 $2，血缘、数据质量和剖析任务按每计算单元小时 $0.089 计费（Iowa 标价）。[^gcp-kc-price]AWS 在 re:Invent 2026 上更进一步：AWS Context 的图谱创建和存储均免费（公司披露）。[^reinvent26] 免费的目录，本质上是为“决定哪个引擎能读取数据”的那一层支付的获客成本（见[第 8 章](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)）。
- **[零 ETL](../glossary.md#zero-etl)与镜像。** AWS 对 Aurora 到 Redshift 的零 ETL 不收取额外费用，客户只为源端和目标端资源付费，包括变更捕获 I/O、首次快照导出和跨可用区传输。例外是经由 Glue 接入的应用数据源，按数据量计费。Fabric 镜像计算也是免费的。[^zetl-ga][^glue-pricing][^fabric-mirror] 消除数据管道，就消除了使用 Fivetran、Informatica 或 Databricks Lakeflow 的一个理由，也消除了把分析副本放在同一朵云之外的一个理由。零 ETL 就像一家免费帮你拆箱的搬家公司，但只会把东西搬进它自己的房子。S3 Tables PutRows 把这一思路扩展到事件流：直接写入由存储托管的 Iceberg 表的数据行，无需另找流处理或数据摄取厂商。[^s3t-putrows] 见[第 9 章](../02-pipelines-and-governance/ch09-pipeline-patterns.md)。
- **免费迁移与抵扣额度。** 数据库迁移工具和迁移资助额度的逻辑相同：云厂商一次性承担转换成本，然后连续多年赚取运行率收入。

<a id="committed-spend-the-hyperscalers-take-or-pay"></a>
### 承诺消费额度：超大规模云厂商的“照付不议”

大客户会签订多年期**承诺消费协议**。AWS 的协议历来称为 Enterprise Discount Program（EDP；如今一般称为私有定价协议），Microsoft 的是 **Microsoft Azure Consumption Commitment（MACC）**，Google 也有同类的承诺合同。客户承诺在三年内消费比如 $100M，以换取折扣，任何差额仍需付费。通过云厂商**云市场**购买的合格第三方软件也计入承诺额度。Microsoft 在文档中写明，合格购买按税前价格的 100% 计入 MACC。[^macc] Google 同样公布为 100%，但不含未运行在 Google Cloud 上的产品、专业服务以及其他少数类别。[^gcp-drawdown] AWS 没有公布比例，只表示云市场私有报价可用于满足 EDP 承诺；自 2025 年 5 月起，它为完全运行在 AWS 上的产品加注标识，并称这些产品会继续计入客户权益。[^aws-commit] 上限属于合同条款，通常约为 25%（咨询机构估算；见[第 40 章](../05-business-and-economics/ch40-gtm-partnerships.md)）。

> **类比：照付不议（take-or-pay）供货协议。** MACC 或 EDP 相当于云领域的**照付不议晶圆或存储器供货协议**。买方承诺采购量并为差额付费，供应商则获得建设产能（这里是数据中心）所需的可见度。云市场消耗是其中的巧妙之处：这就好比 TSMC 允许客户把承诺的晶圆量花在*第三方*的芯片上，只要订单经过 TSMC 的账簿。客户花的是已承诺的预算，因此 Databricks 和 Snowflake 卖得更多。超大规模云厂商保住了承诺额度、赚取云市场费用，同时还托管这些工作负载。Oracle 的 $664B RPO 则是供应商一侧的镜像：由 AI 实验室*与*房东签订的照付不议算力合同。[^orcl-q1]

<a id="group-level-economics"></a>
### 集团层面的经济性

数据产品所在分部的经济性差异很大。Google Cloud 的营业利润在 Q3 2026 升至 **$11.1B，上年同期为 $3.6B**，对应收入 $30.7B（GAAP）。[^goog-q3] Oracle 则处于相反的阶段。其过去十二个月资本开支 **$75.7B** 超过了 **$46.9B** 的经营现金流，自由现金流为 **–$28.7B**（非 GAAP，经营现金流减资本开支，截至 2026-10-20）。Oracle 还出售了 **$20B 普通股**来为建设融资。[^orcl-fcf][^comps] 另一端，AWS 在 Q3 2026 实现了 **$17.8B 的分部营业利润**，上年同期为 $11.4B，在 $46.0B 销售额上的利润率约为 39%（GAAP 分部；利润率为我们的计算）。[^amzn-q3] 数据库许可证和支持服务（Oracle 传统的高毛利业务）实际上正在为一场 AI 基础设施建设提供资金，而这场建设的回报取决于少数几个大租户。

<a id="financials"></a>
## 财务数据

四家公司都没有单列“数据平台”收入。最好的公开替代指标是图 28.5 中的云分部数据，其中混合了数据产品、通用计算，以及越来越多的 AI 加速器。

![2024 年 Q3 至 2026 年 Q3 云分部收入同比增速折线图。截至 2025 年 Q3，AWS 增速为 17% 至 20%，Google Cloud 和 Azure 约为 30% 至 40%，Oracle OCI 约为 45% 至 55%。到最新季度，Oracle OCI 达到 121%，Google Cloud 103%，Azure 48%，AWS 39%（Q2 2026 为 37%）。侧边柱状图显示最新季度收入：AWS $46.0B（Q3 2026），Google Cloud $30.7B，Azure 约 $33.2B，OCI 约 $7.4B](../../../docs/assets/charts/ch28_cloud_growth.png)

*图 28.5 — 2025 至 2026 年间，在 AI 算力推动下，Google、Microsoft 和 Oracle 的云业务增速大致翻了一倍到两倍；AWS 在最大的基数上把增速从 20% 提高到 39%，大约翻了一倍。Q4 2025 至 Q2 2026 之间的多数季度未汇编，因此以虚线连接空缺。资料来源：`data/ch28_cloud_segments.csv`。[^segments][^amzn-q3]*

| 厂商 | 最新期间 | 云收入 | 同比增速 | 口径 | 驱动因素 |
|---|---|---|---|---|---|
| AWS | Q3 2026（2026 年 7–9 月） | $46.0B | +39% | GAAP 分部（Amazon 8-K） | 约五年来最快增速，高于 Q2 2026 的 37%；$184B 年化运行率（公司披露）[^amzn-q3] |
| Google Cloud | Q3 2026 | $30.7B | +103% | GAAP 分部 | TPU 系统销售和 AI 基础设施；营业利润 $11.1B[^goog-q3] |
| Microsoft Azure | Q1 FY2027（2026 年 7–9 月） | $33.2B | +48% | GAAP 产品线（Microsoft 10-Q；首个 Azure 季度金额） | AI 算力；超出公司给出的约 45% 的固定汇率指引[^msft-q1] |
| Oracle OCI | Q1 FY2027（2026 年 6–8 月） | $7.4B | +121% | GAAP 收入项目（Oracle 10-Q） | CPU/GPU 基础设施约 $6.5B，+151%（媒体报道）；Q2 FY2027 实际为 $10.0B，+146%[^orcl-q1][^orcl-q2] |

*图 28.6 — 最新云分部数据。各分部口径不同：Google Cloud 包含 Workspace；Azure 是 Microsoft Cloud 中的一条产品线；OCI 仅为 Oracle 的基础设施业务线。*

**AWS。** AWS 分部销售额在 Q3 2026 为 **$46.0B，增长 39%**（GAAP 分部收入，2026-10-29 公布），为约五年来最快增速，高于 Q2 2026 的 37%。Amazon 称该业务的**年化运行率为 $184B**（公司披露；即单季度 × 4）。Amazon 合并净销售额为 $201.9B（+12%），因此 AWS 占收入不到四分之一，却是主要增长引擎。[^amzn-q3] 一年前 AWS 增长 20% 至 $33.0B（Q3 2025），这本身已是从 2025 年上半年 17–17.5% 的再加速。[^segments] 按收入计，它仍是最大的云厂商；按百分比计，它仍是四家中增速最慢的。按绝对金额计，AWS 同比增加约 $13.0B，而 Google Cloud 约为 $15.5B（作者根据分部数据计算），因此本季度 Google 新增收入多于 AWS。AWS 分部营业利润为 **$17.8B**，Q3 2025 为 $11.4B（GAAP 分部），可见此次提速伴随着经营杠杆，而不是以牺牲利润为代价。[^amzn-q3] 按 2026-12-02 收盘价计，Amazon 市值约为 $2.84T。[^comps]

**Google Cloud。** 103% 的增长是真实的，但需要仔细解读。对 8-K 的报道指出，TPU 系统销售有所贡献，这意味着 Google 如今在销售 AI 加速器系统，而不仅仅是出租。[^goog-q3][^comps] Alphabet Q3 2026 资本开支为 **$51.4B**。财报发布后股价下跌超过 8%（媒体报道），表明投资者在增长与资本开支之间进行了权衡。[^comps] 就数据平台分析而言，BigQuery 在这部分收入中的占比并未披露。

**Microsoft。** Q1 FY2027 总收入为 $92.3B（GAAP），Microsoft Cloud 达到 $63.9B，增长 30%（公司自定义口径）。[^msft-q1] 该季度的 10-Q 首次把 Azure 列为单独的收入项目：**$33.2B**，上年同期为 $22.4B（GAAP）。此前 Microsoft 只给出季度增速，以及偶尔公布的年度里程碑，例如 FY2026“超过 $100B”。这意味着 Azure 每季度比 AWS 的 $46.0B 少约 $13B，不过两者口径不同：前者是按用量计费的服务产品线（包括数据与分析以及 GPU 算力），后者是整个 AWS 分部。商业 RPO 为 **$677B（+73%）**，购建物业及设备支出为 **$39.4B**（不含融资租赁）。[^msft-q1] Fabric 收入未在财务报表中单独列示，但管理层会在电话会上不定期给出年化运行率数据（见下文 Fabric 采用一节）。

**Oracle。** Q1 FY2027 总收入为 $19.3B（GAAP），其中 OCI 为 $7.4B，RPO 达到 **$664B，同比增加 $209B**。[^orcl-q1] 增加 $209B 意味着一年前约为 $455B，与 Oracle 在 2025 年 9 月报告的跃升相符。媒体报道把那次跃升的大部分归因于与 **OpenAI** 签订的多年期算力合同，据《华尔街日报》报道，该合同从 2027 年起约**五年、总额约 $300B**（媒体报道；Oracle 在其公告中未点名交易对手）。OpenAI 随后称该合作在五年内超过 $300B（公司披露，2025-09-23）。[^openai-oracle] Oracle 给出的 FY2027 收入指引至少为 $90B，按 2026-12-02 收盘价计，EV/未来 12 个月收入约为 5.2x（EV ~$466B，市值 ~$334B；2026-10-23 时分别为 ~5.7x 和 ~$382B）；由于存在净负债，EV 远高于市值。[^comps] Q2 FY2027（2026 年 9–11 月）业绩于 2026-12-14 公布，晚于上述市场数据日期：OCI 增长 146% 至 $10.0B，总收入增长 38% 至 $22.1B，RPO 为 $638B，比上一季度减少 $26B。[^orcl-q2] 看多者把积压订单视为 AI 时代的收入可见度；看空者则指出，这些订单高度集中、后置，并且在自由现金流为负的情况下依靠债务和股权融资。

<a id="customers-and-go-to-market"></a>
## 客户与市场进入

<a id="coopetition-with-databricks-and-snowflake"></a>
### 与 Databricks 和 Snowflake 的竞合

超大规模云厂商与独立数据平台之间的关系，是这个市场中最重要的商业动态。每一美元 Databricks 或 Snowflake 收入，都会以*三种*方式为超大规模云厂商带来收入：平台作为营业成本购买的基础设施、云市场费用，以及客户承诺额度的消耗。同时，它也*替代*了客户本可能花在 Redshift、BigQuery 或 Fabric 上的一美元。

```mermaid
flowchart LR
    CUST["企业客户"]
    subgraph HYP["超大规模云厂商"]
        COMMIT["承诺消费额度<br/>EDP、MACC、Google 承诺合同"]
        MKT["云市场<br/>联合销售、费用、私有报价"]
        INFRA["计算、存储、网络"]
        NATIVE["原生竞品<br/>Redshift、BigQuery、Fabric"]
    end
    subgraph IND["独立平台"]
        DBX["Databricks"]
        SNOW["Snowflake"]
    end
    CUST -->|"签订多年期承诺"| COMMIT
    CUST -->|"通过其购买平台"| MKT
    MKT -->|"消耗"| COMMIT
    MKT -->|"扣除费用后付款"| DBX
    MKT -->|"扣除费用后付款"| SNOW
    DBX -->|"营业成本"| INFRA
    SNOW -->|"营业成本"| INFRA
    NATIVE -.->|"争夺同一笔预算"| DBX
    NATIVE -.->|"争夺同一笔预算"| SNOW
    CUST -.->|"或直接购买"| NATIVE
```

*图 28.7 — 竞合（coopetition）。实线箭头表示资金流向；虚线箭头表示竞争。无论客户选择哪个平台，超大规模云厂商都能在基础设施和承诺额度上获益，这正是它会与竞争对手联合销售的原因。*

**Microsoft 的版本最为深入。** 自 2018 年 3 月正式可用以来，Azure Databricks 一直是 Azure 的第一方服务。Microsoft 负责销售、计费并提供一线支持，其消费与任何 Azure 服务一样计入 MACC。[^adb-ga] Microsoft 至少从 2019 年 E 轮起就是 Databricks 的投资者。[^funding] 然而 Fabric 是 Microsoft 面向同一批买家的自有产品，而且 Fabric 镜像可以把 Snowflake 和 Azure Databricks 的数据复制到 OneLake。[^fabric-mirror] 无论哪种情况 Microsoft 都会赢，但走向哪一边取决于其一线销售的激励机制。这使得与 Microsoft 的关系成为 Databricks 最大的单一渠道风险（见[第 25 章](ch25-databricks.md)）。2026 年 11 月两者再度走近：Azure Databricks 原生把 Unity Catalog 托管表存储在 OneLake 中的功能正式可用。[^onelake-adb] Snowflake 也押注了 Microsoft：其 Q3 FY2027 公告（2026-12-02）描述了一项为期约五年、金额达数十亿美元的 Azure 消费承诺（公司披露）。两天后提交的 10-Q 披露，11 月签署的一份云协议承诺在 2026 年 12 月至 2032 年 2 月间至少支出 $3.0B；文件未点名服务商，但日期和期限与 Azure 交易吻合。[^sf-q3][^sf-commit]

**AWS 和 Google 采用云市场模式。** Databricks 和 Snowflake 都通过 AWS Marketplace 和 Google Cloud Marketplace 销售。Snowflake 称其 AWS Marketplace 年交易额已超过 $3B，累计合同总额超过 $8.6B（公司披露，2026 年 12 月）。[^sf-q3] 公开资料中未找到 Databricks 的同类总额（2026-12-30 查证）；它在 2024 年 10 月称其 AWS 业务年化运行率已超过 $1B，云市场是推动因素之一（公司披露）。[^dbx-aws]在供给侧，Snowflake 的 10-K 显示，截至 2026-01-31，不可撤销采购承诺项下的未来最低付款为 $2.68B，主要用于云基础设施。2026 年 4 月，它又承诺在截至 2031 年 3 月的五年内至少支出 $6.0B，每个合同年度最低 $0.9B 至 $1.25B；这与其 5 月宣布的 $6B AWS 协议相符。[^sf-commit]Databricks 的无服务器产品同样把云成本转入自身的营业成本（见[第 25 章](ch25-databricks.md)和[第 26 章](ch26-snowflake.md)）。规模较小的引擎也沿用同一模板。ClickHouse 于 2026-11-23 与 AWS 签订了一份五年期框架协议，称将在 AWS 上的软件、服务和解决方案中投入超过 $1.5B，AWS 提供的市场进入资金最高可达 2024 年 12 月协议的四倍（公司披露；属于框架协议，并非已披露的承诺消费额度）。[^ch-aws]

> **类比：IDM 与无晶圆厂（fabless）芯片公司。** 超大规模云厂商是**整合元件制造商（IDM）**：它们拥有晶圆厂（数据中心），自研芯片（Graviton、TPU、Maia），并销售成品（Redshift、BigQuery、Fabric）。Databricks 和 Snowflake 是**无晶圆厂公司**：它们设计产品，向 IDM 租用晶圆厂产能，因此基础设施计入营业成本。Snowflake 的非 GAAP 产品毛利率在 Q3 FY2027 为 72.6%，上年同期为 76%，这就是向代工厂付费后的无晶圆厂毛利率。由于 AI 工作负载的贡献利润率较低，Snowflake 把 FY2027 该毛利率指引下调至 73.5%，这正是代工账单开始显现。[^sf-q3][^sf-q2] 与半导体行业一样，无晶圆厂公司的执行力往往胜过 IDM 的内部设计团队。IDM 乐于向它们出售产能，但在合同续约时掌控着定价、路线图节奏和客户关系。IDM 最好的武器不是更好的芯片，而是捆绑销售，Intel 当年的平台折扣就是例证。在这里，与 Power BI 捆绑的 Fabric、与 Aurora 捆绑的零 ETL 扮演的正是这一角色。

<a id="fabric-adoption-and-market-share"></a>
### Fabric 的采用与市场份额

Microsoft 在 FabCon 2025 上表示，Fabric 已有超过 **19,000 家付费客户**（公司披露，经二手回顾报道）。[^fabric-cust] 在 2026 年 1 月的财报电话会（Q2 FY2026）上，Satya Nadella 表示 Fabric 的**年化收入运行率超过 $2B**，客户超过 31,000 家，收入同比增长 60%。到 2026 年 7 月的电话会（Q4 FY2026），Fabric 付费客户已超过 **40,000 家**，增长超过 60%（均为公司披露）。[^fabric-calls] 一家付费客户可能只是一笔小额容量采购，因此这个数字更能说明覆盖广度而非深度。$2B 的年化运行率约为 Databricks >$8B 的四分之一（均为公司披露的年化运行率，口径不同；Databricks 为 2026 年 12 月数据）。[^db-7b]Fabric 真正的优势在于分发：每个 Power BI Premium 租户都已拥有可以运行 Fabric 工作负载的容量。

在市场份额方面，Gartner 的 DBMS 研究估算 **2024 年**市场总规模为 **$119.7B**（分析师估算，+13.4%）。其截至 2025 年的收入排名自 2022 年以来前五名未变，依次为 AWS、Microsoft、Oracle、Google 和 IBM（媒体报道）。[^gartner-dbms] Gartner 分析师把 Snowflake 和 Databricks 列入份额上升的较小厂商。公开资料中未找到各厂商的具体份额（2026-12-30 查证）。到 2024 年，云 DBMS 已占市场的大部分（根据 Gartner 摘要估算；见 `data/market_sizes.csv`）。[^gartner-dbms]

<a id="ma-and-investments"></a>
## 并购与投资

超大规模云厂商大多自建数据产品而非收购。即便收购，它们买的也是缺失的一层能力或一个开发者社区，而不是收入。

| 日期 | 收购方 | 标的 | 金额 | 交易逻辑 | 结果 |
|---|---|---|---|---|---|
| 2014 年 10 月 | Google | Firebase | 未披露 | 移动后端即服务 | 成为 Firestore 和 Google 的应用平台[^ma] |
| 2019 年 1 月 | Microsoft | Citus Data | 未披露 | 分布式 Postgres | Azure Cosmos DB for PostgreSQL；支撑 HorizonDB 背后的 Postgres 战略[^ma] |
| 2019 年 2 月 | Google | Alooma | 未披露 | 通往 BigQuery 的数据管道 | 并入迁移工具[^ma] |
| 2019 年 6 月（2020 年 2 月完成） | Google | Looker | $2.6B（已披露） | 语义层与 BI | Google Cloud 的 BI 与语义层[^looker-acq] |
| 2020 年 12 月 | Google | Dataform | 未披露 | SQL 数据转换 | 在 BigQuery 内免费提供[^dataform] |
| 2026 年 8 月 | AWS | DuckLabs（DuckDB） | 未披露 | 面向智能体和 S3 的进程内分析 | 2026 年 9 月完成（确切日期未披露）；DuckDB 在 DuckDB Foundation 下保持 MIT 许可；Athena on DuckDB 自 2026-12-01 起预览[^ducklabs][^ducklabs-close][^athena-duck] |
| 2009 年 | Oracle | GoldenGate | 未披露 | 基于日志的复制 | 至今仍是 Oracle 的复制与 CDC 产品[^goldengate] |

*图 28.8 — 部分数据层交易。超大规模云厂商的数据类并购大多是补强型收购，战略性资金则投向资本开支和少数股权。*

规模更大的“投资”是对独立厂商的入股。Microsoft、AWS 以及 Google 旗下的 CapitalG 都出现在 Databricks 的融资历史中。[^funding] 入股一家同时与你竞争的公司是一种对冲：它让合作伙伴保持利益一致，而且如果对方胜出，你也能获益。

<a id="competitive-position"></a>
## 竞争地位

| 维度 | AWS | Google Cloud | Microsoft | Oracle | Databricks | Snowflake |
|---|---|---|---|---|---|---|
| 锚定资产 | S3 | BigQuery | Fabric 工作空间与 Power BI 存量用户 | Oracle Database 与 Exadata | Unity Catalog 与湖仓 | 托管数据仓库与 Horizon |
| 开放格式立场 | S3 Tables 中的 Iceberg | 通过 Lakehouse（原 BigLake）支持 Iceberg | 原生 Delta，可读 Iceberg | 通过 Autonomous AI Lakehouse 支持 Iceberg | Delta 加 UniForm（Iceberg） | Iceberg 表正式可用；Polaris |
| 多云覆盖 | 弱 | 中（跨云湖仓） | 中（快捷方式） | 强（三大云上的 Database@） | 强（三大云） | 强（三大云） |
| 操作型数据库深度 | 很高 | 高 | 高 | 很高（关键任务） | 新兴（Lakebase） | 新兴（Snowflake Postgres） |
| BI 分发能力 | 弱（QuickSight） | 中（Looker） | 很高（Power BI） | 低 | 中（AI/BI） | 低 |
| 智能体叙事 | Bedrock、AgentCore、SageMaker | Gemini Enterprise、Agent Platform、Data Agent Kit | Foundry、Copilot、Fabric IQ | 库内智能体；Deep Trust 管控 | Agent Bricks、Genie One | CoWork、CoCo、Cortex |
| 规模指标 | 每季度 $46.0B，+39%（Q3 2026，GAAP 分部） | 每季度 $30.7B，+103% | Azure 每季度约 $33.2B，+48%；Fabric 年化运行率 >$2B | OCI 约 $7.4B，+121%；RPO $664B | 年化运行率 >$8B（公司披露，2026 年 12 月） | 每季度 $1.74B，+43%；产品收入 +45%（Q3 FY2027，GAAP） |

*图 28.9 — 竞争矩阵（定性各行为作者判断）。资料来源：图 28.4–28.6；Databricks 和 Snowflake 公告；Microsoft 财报电话会。[^db-7b][^sf-q3][^fabric-calls] 各规模指标不可直接比较。*

这个矩阵说明了为什么没有一家云厂商能取代独立厂商。每家超大规模云厂商在自己的云*内部*最强，但大型企业同时运行两到三朵云，需要一个横跨各云的统一治理和分析层。Databricks 和 Snowflake 是中立选项。Oracle 通过把 Exadata 带进每一朵云，在数据库层让自己成为中立方。Google 的跨云湖仓和 Microsoft 的 OneLake 快捷方式，都是在不要求客户迁移数据的前提下伸手触及竞争对手存储的尝试。

<a id="why-its-winning--bull-case"></a>
## 制胜原因 / 看多逻辑

1. **分发和捆绑胜过功能。** Fabric 触达每一个 Power BI 租户，零 ETL 触达每一个 Aurora 客户，BigQuery 触达每一个 Google Workspace 和 Google Ads 分析团队。即便是“够用”的产品，只要预装好并能消耗现有承诺额度，也能胜出。
2. **存储引力。** 大多数企业的湖仓数据早已存放在 S3、ADLS 或 Cloud Storage 中。S3 Tables、S3 Vectors 以及现在的 PutRows 把表管理、向量检索和流式数据摄取移入存储服务，于是超大规模云厂商掌握了独立引擎所依赖的那一层。[^s3tables][^reinvent25][^s3t-putrows]
3. **它们从竞争对手身上赚钱。** 基础设施、云市场费用和承诺额度消耗意味着，Databricks 或 Snowflake 赢单，超大规模云厂商同样赢。这是任何独立厂商都不具备的对冲。
4. **操作型数据库是护城河。** Aurora、DynamoDB、Spanner、Azure SQL、Cosmos DB 和 Oracle Database 承载着记录系统。从这些系统到云厂商自家数据仓库的零 ETL，是通往分析的最短路径。
5. **AI 需求正在填满产能。** Google Cloud 和 OCI 的三位数增长、Azure 的 48% 以及 AWS 的 39%（约五年来最快）表明，AI 工作负载正在落到超大规模云基础设施上，数据产品也随之受益。[^amzn-q3][^goog-q3][^msft-q1][^orcl-q1]

<a id="risks--bear-case-and-open-questions"></a>
## 风险 / 看空逻辑与待解问题

1. **在 AI 资本开支的故事里，数据产品只是零头。** 增长如今由 GPU 和 TPU 产能驱动。如果 AI 需求放缓，资本开支（Alphabet 单季度 $51.4B、Microsoft 单季度 $39.4B；Oracle TTM $75.7B）将变成折旧负担，而数据产品无法填补这一缺口。[^comps][^orcl-fcf]
2. **Oracle 的集中度与融资风险。** $664B 的积压订单之下，是为负的自由现金流、沉重的净负债和一次 $20B 的股票发行。据报道，其中大部分与单一交易对手挂钩，而该交易对手自身的融资依赖资本市场。[^orcl-q1][^openai-oracle]
3. **开放格式削弱锁定效应。** 存放在客户自有存储上、由开放目录治理的 Iceberg 和 Delta，让任何引擎都能竞标任何工作负载。超大规模云厂商帮助推动了这些格式的标准化，也因此降低了客户离开它们自家数据仓库的成本。
4. **产品蔓延与频繁更名。** Agentspace 变成 Gemini Enterprise，Dataplex 变成 Knowledge Catalog，Vertex AI 变成 Agent Platform，Azure AI Foundry 变成 Microsoft Foundry。Microsoft 如今销售两款都叫 HorizonDB 的产品（Azure HorizonDB 已正式可用，Fabric HorizonDB 处于预览），AWS 在 DuckDB 预览期间也让 Athena 跑在两套引擎上。持续的更名和产品重叠反映出战略摇摆，也让买家困惑。独立厂商的单一平台叙事更容易销售。
5. **监管与主权。** 欧盟《数据法案》（EU Data Act）的转换规则和主权云要求，提高了超大规模云厂商捆绑策略的成本，并有利于境内或本地部署方案。
6. **待解问题。** 云收入中数据与分析占多大比例？Databricks 和 Snowflake 的消费中有多少经由云市场流转？Fabric 超过 $2B 的年化运行率能否转化为数据仓库支出中的大份额？Athena on DuckDB 能否如计划在 2027 年正式可用？AWS 是否会兑现承诺开源 DuckDB Scales？作为 OCI 第一方服务的 Snowflake 将如何定价，与 Oracle 自家的 Autonomous AI Lakehouse 相比又如何？

<a id="relevance-to-everpure"></a>
## 与 Everpure 的相关性

**竞争。** 超大规模云厂商的对象存储是湖仓和 AI 数据的默认归宿，而 AWS 正在把表（S3 Tables）、向量（S3 Vectors）和行级流式数据摄取（PutRows）内置进存储服务。[^s3tables][^reinvent25][^s3t-putrows] 这抬高了任何本地对象存储平台的门槛：它需要具备感知 Iceberg 的管理能力、面向向量的数据管道和直接的数据摄取路径，而不仅仅是兼容 S3 API。

**合作。** Everpure Cloud 支持 Azure 原生虚拟机（在 Accelerate 2026 上宣布正式可用）。Everpure 的 Data Intelligence 连接器覆盖对象存储、Databricks、Snowflake、SQL Server 和 Oracle。[^ep-acc26][^ep-di] Everpure 还是 Databricks Storage Ecosystem 的首发合作伙伴，因此运行在超大规模云上的 Databricks 工作空间可以通过 OpenSharing 治理和查询存放在 Everpure 存储上的表。[^storage-eco][^everpure-os]

**逆向趋势。** 数据主权（data sovereignty）和 AI 数据引力正把部分数据推回客户可控的基础设施。超大规模云厂商自己也通过 Oracle Database@ 部署、主权云区域和本地部署版本（Azure Local、Google Distributed Cloud、Oracle Cloud@Customer，以及 2026 年 11 月正式可用的 Google Spanner Omni）承认了这一点。AWS 于 2026 年 1 月推出了 **European Sovereign Cloud**。[^oracle-dbazure][^aws-esc][^gcp-adc26]

> **存储桥接。** 对超大规模云厂商而言，存储是一种近乎亏本引流的底座，其真正价值在于吸引来的计算。S3 Tables 和 S3 Vectors 把表维护和向量检索推入这一底座。本地对象存储平台的竞争点在于数据必须存放在哪里以及它暴露的元数据，而不在于原始吞吐量。关于 S3 语义和对象存储性能，请参阅配套的 *Everpure Tech Atlas*。

**基于公开信息，战略团队可能评估的选项：**

| 选项 | 含义 | 为何可能重要 | 注意事项 |
|---|---|---|---|
| 可消耗 MACC/EDP 的云市场上架 | 通过 Azure 和 AWS 云市场销售 Everpure Cloud 和 Evergreen 订阅 | 客户可以把已承诺的云预算花在 Everpure 上；获得联合销售渠道 | 云市场费用；货架由超大规模云厂商掌控 |
| 感知 Iceberg 的本地对象存储层 | 在 FlashBlade 上提供类似 S3 Tables 的托管 Iceberg 维护，以及类似 PutRows 的直接行写入路径 | 为主权湖仓匹配超大规模云厂商的功能组合 | 需要目录互操作性（Polaris、Unity、Glue REST）和流处理合作伙伴 |
| 主权 AI 数据定位 | 瞄准无法将 AI 数据放在公有云存储上的受监管客户 | 与 Data Stream 和 Data Intelligence 相契合 | 超大规模云厂商的主权区域正在缩小差距 |
| 以 Data Intelligence 作为跨云分类器 | 对 S3、ADLS、OneLake 和本地存储中的数据进行分类 | 任何单一云厂商都不提供的中立层 | Purview 和 Knowledge Catalog 是捆绑提供的，近乎免费 |

*图 28.10 — 选项（仅基于公开信息）。*

关于数据引力和出口流量费的经济性，见[第 24 章](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)；关于云市场联合销售机制，见[第 40 章](../05-business-and-economics/ch40-gtm-partnerships.md)。

<a id="conversation-playbook"></a>
## 对话手册

**向超大规模云厂商产品负责人或合作伙伴经理提出的三个问题**

1. “你们的数据与分析消费中，有多大比例来自云市场上的第三方平台、多大比例来自原生服务？一线销售在两者上分别如何计酬？” *好的回答*会承认两者都计入销售配额和承诺额度，并说明原生产品在哪些方面享有额外激励。
2. “哪些云市场购买计入客户的承诺额度，按什么比例计入？” *好的回答*会说出资格规则和任何上限，并把私有报价与按目录价购买区分开来。
3. “目录（Glue、Knowledge Catalog、OneLake 目录）是用来治理其他引擎读取的数据，还是只服务你们自己的引擎？” *好的回答*会说出 Iceberg REST 端点、凭证下发机制以及支持哪些外部引擎。

**向工程师或合作伙伴架构师提出的三个问题**

1. “当 S3 Tables 或 Google Lakehouse（原 BigLake）的 Iceberg 表由你们的引擎写入时，Databricks 或 Snowflake 也能安全地写入吗？” *好的回答：*具体说明由目录协调的提交，以及哪些引擎已获认证可以写入，而不仅仅是读取。
2. “零 ETL 或镜像如何处理模式变更和删除？端到端延迟是多少？” *好的回答：*清楚描述 CDC 路径及其限制，以及源端模式变更时会发生什么。
3. “使用 Database@Azure 或 @AWS 时，Exadata 硬件放在哪里、由谁运维、与宿主云之间的网络如何连接？” *好的回答：*硬件由 Oracle 运维、位于宿主云的数据中心内，通过低延迟私有互连连接，并通过宿主云计费。

**好的回答听起来是什么样的。** 它们会把*存储*、*目录*和*引擎*分开，并指出哪一层制造锁定效应。它们使用厂商自己的计量单位（slot、RPU、容量单位），并承认云市场联合销售意味着无论客户选择哪款产品，超大规模云厂商往往都是赢家。

**不要这样说**

- “Google Cloud 103% 的增长说明 BigQuery 正在击败 Snowflake。” *增长主要来自 AI 基础设施，包括 TPU 系统销售；BigQuery 收入并未披露。*
- “Oracle 有 $664B 的收入即将到来。” *RPO 是已签约的积压订单，高度后置、集中，并取决于交易对手的支付能力。*
- “Azure Databricks 是 Microsoft 的产品。” *它是 Databricks 的平台，由 Microsoft 作为第一方服务销售和计费；Microsoft 自己的产品是 Fabric。*
- “Fabric 以专有格式存储数据。” *OneLake 存储的是 Delta/Parquet，并暴露兼容 Iceberg 的元数据。*
- “超大规模云厂商想干掉 Databricks 和 Snowflake。” *它们通过基础设施、云市场费用和承诺额度消耗从两家身上赚钱。*
- 把“Dataplex”或“Agentspace”当作现行名称。*它们现在分别叫 Knowledge Catalog 和 Gemini Enterprise。*
- “AWS 收购了 DuckDB，Athena 现在就跑在它上面。” *AWS 收购的是 DuckLabs 这家公司；DuckDB 在其基金会下保持 MIT 许可。Athena on DuckDB 是公开预览（自 2026-12-01 起），目标在 2027 年正式可用。*
- “HorizonDB 仍处于预览阶段。” *Azure HorizonDB 已在 Ignite 2026 上正式可用；处于预览的是 Fabric HorizonDB，那是 Fabric 内另一款独立的无服务器 Postgres。*

<a id="key-terms"></a>
## 关键术语

- [超大规模云厂商（Hyperscaler）](../glossary.md#hyperscaler) — 以全球数据中心规模运营的云服务商（AWS、Microsoft Azure、Google Cloud；通常也包括 Oracle OCI）。
- [承诺消费额度（Committed spend）](../glossary.md#committed-spend) — 承诺在某朵云上消费最低金额以换取折扣的多年期合同。
- [MACC](../glossary.md#macc) — Microsoft Azure Consumption Commitment，Microsoft 的承诺消费合同。
- [EDP](../glossary.md#edp) — AWS Enterprise Discount Program，AWS 历史上的承诺消费合同。
- [云市场（Cloud marketplace）](../glossary.md#cloud-marketplace) — 超大规模云厂商的线上商店，第三方软件可在其中购买并计入云账单。
- [云市场消耗（Marketplace drawdown）](../glossary.md#marketplace-drawdown) — 把云市场购买计入客户的云承诺额度。
- [第一方服务（First-party service）](../glossary.md#first-party-service) — 由云厂商自己销售、计费和支持的合作伙伴产品，例如 Azure Databricks。
- [竞合（Coopetition）](../glossary.md#coopetition) — 与同一家公司同时竞争与合作。
- [S3 Tables](../glossary.md#s3-tables) — AWS 存放在 S3 表存储桶中的托管 Apache Iceberg 表。
- [S3 Vectors](../glossary.md#s3-vectors) — AWS 内置于 S3 的向量存储与查询能力。
- [OneLake](../glossary.md#onelake) — Microsoft Fabric 的单一租户级逻辑数据湖。
- [OneLake 快捷方式（OneLake shortcut）](../glossary.md#onelake-shortcut) — 无需复制即可把外部数据挂载到 OneLake 的指针。
- [Microsoft Fabric](../glossary.md#microsoft-fabric) — Microsoft 基于 OneLake 和 Power BI 容量构建的 SaaS 分析套件。
- [BigQuery](../glossary.md#bigquery) — Google 源自 Dremel 的无服务器数据仓库。
- [Slot](../glossary.md#slot) — BigQuery 的查询计算容量单位。
- [Knowledge Catalog](../glossary.md#knowledge-catalog) — Google Cloud 的数据治理与元数据目录，原名 Dataplex Universal Catalog。
- [Exadata](../glossary.md#exadata) — Oracle 的工程化数据库硬件，把 SQL 过滤下推到存储服务器。
- [超大规模云上的数据库（Database at hyperscaler）](../glossary.md#database-at-hyperscaler) — Oracle 在 Azure、Google Cloud 和 AWS 数据中心内运行基于 Exadata 的 Oracle Database 的模式。
- [剩余履约义务（Remaining performance obligations）](../glossary.md#remaining-performance-obligations) — 已签约但尚未确认的收入（积压订单）。
- [照付不议（Take-or-pay）](../glossary.md#take-or-pay) — 无论是否实际使用，买方都需为承诺量付费的合同。
- [零 ETL（Zero-ETL）](../glossary.md#zero-etl) — 托管复制服务，无需客户自建数据管道即可让操作型数据在分析中可查询。
- [数据镜像（Data mirroring）](../glossary.md#data-mirroring) — 把源数据库持续复制到另一平台的存储中。
- [Iceberg REST 目录（Iceberg REST catalog）](../glossary.md#iceberg-rest-catalog) — 引擎读取和提交 Iceberg 表所用的开放 HTTP 协议。
- [基于容量的定价（Capacity-based pricing）](../glossary.md#capacity-based-pricing) — 为预留的计算资源池付费，而非按查询付费。
- [存算分离（Separation of storage and compute）](../glossary.md#separation-of-storage-and-compute) — 存储与查询计算独立扩展。
- [湖仓一体（Lakehouse）](../glossary.md#lakehouse) — 在对象存储中的开放文件之上实现数据仓库级的管理与性能。
- [数据主权（Data sovereignty）](../glossary.md#data-sovereignty) — 要求数据受特定司法辖区的法律与控制约束。
- [整合元件制造商（Integrated device manufacturer）](../glossary.md#integrated-device-manufacturer) — 既设计又制造芯片的芯片公司；本章用作超大规模云厂商的类比。
- [无晶圆厂（Fabless）](../glossary.md#fabless) — 只设计芯片、租用制造产能的芯片公司；本章用作 Databricks/Snowflake 的类比。

<a id="sources"></a>
## 资料来源

[^gartner-dbms]: Gartner, "Market Share: Database Management Systems, Worldwide"（摘要），https://www.gartner.com/en/documents/6494271 与 https://www.gartner.com/en/documents/5441963，2025 年发布；The Register, "Gartner DBMS chart," https://www.theregister.com/2026/04/21/gartner_bamboozling_dbms_chart_shows/，2026-04-21 发布；经由 AI Data Atlas `data/market_sizes.csv`（2024 = $119.7B，+13.4%）；2026-12-30 检索。分析师估算；厂商排名依据 The Register 对 Gartner “DBMS Market Share Ranks: 2011-2025”的报道。
[^goog-q3]: Alphabet Inc., Form 8-K Exhibit 99.1, "Alphabet Announces Third Quarter 2026 Results," https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm，2026-10-28 发布；经由 `data/public_comps.csv`；2026-11-01 检索。GAAP。
[^msft-q1]: Microsoft Corp., 截至 2026-09-30 季度的 Form 10-Q, https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm，以及 Form 8-K Exhibit 99.1, https://www.sec.gov/Archives/edgar/data/789019/000119312526436122/msft-ex99_1.htm，均于 2026-10-28 提交；2026-12-30 检索。Q1 FY2027 = 2026 年 7–9 月（财年截至 6 月 30 日）。收入 $92,279M（+19%）、Azure $33,165M（上年同期 $22,384M，+48%）、商业 RPO $677B（+73%）以及购建物业及设备支出 $39,367M 为 GAAP 披露；Microsoft Cloud $63.9B（+30%）为公司自定义口径。Azure 增速指引（固定汇率约 45%）出自 Q4 FY2026 财报电话会，https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4，2026-07-29。
[^amzn-q3]: Amazon.com, Inc., Form 8-K Exhibit 99.1, Q3 2026 results（截至 2026-09-30 的季度），https://www.sec.gov/Archives/edgar/data/0001018724/000101872426000038/amzn-20260930xex991.htm，2026-10-29 发布；经由 `meta/verified-facts.md` 第 2 项；2026-11-01 检索。AWS 分部净销售额 $46.0B（+39%；Q2 2026 为 +37%），GAAP；$184B 年化运行率为公司披露；Amazon 合并净销售额 $201.9B（+12%）。AWS 分部营业利润 $17.8B，Q3 2025 为 $11.4B（GAAP 分部）：Amazon, "Amazon.com announces third quarter results," https://aboutamazon.com/news/company-news/amazon-earnings-q3-2026-report，2026-10-29 发布；2026-12-03 检索。
[^orcl-q1]: Oracle Corp., Form 8-K Exhibit 99.1, Q1 FY2027 业绩，https://www.sec.gov/Archives/edgar/data/1341439/000119312526387905/orcl-ex99_1.htm，2026-09-10 发布，以及截至 2026-08-31 季度的 Form 10-Q, https://www.sec.gov/Archives/edgar/data/1341439/000119312526389274/orcl-20260831.htm，2026-09-11 提交；2026-12-30 检索。Q1 FY2027 = 2026 年 6–8 月。总收入 $19,345M、云基础设施 $7,388M、RPO $664B；GAAP。CPU/GPU 拆分为媒体报道：StorageNewsletter, https://storagenewsletter.com/2026/09/23/oracle-fiscal-1q27-financial-results，2026-09-23。
[^orcl-q2]: Oracle Corp., Form 8-K Exhibit 99.1, Q2 FY2027 业绩（截至 2026-11-30 的季度），https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm，2026-12-14 发布；2026-12-30 检索。收入为 GAAP；该季度自由现金流 -$24.4B 为非 GAAP。
[^orcl-fcf]: AI Data Atlas `data/company_financials.csv`，Oracle TTM 经营现金流 $46,940M，资本开支 –$75,660M，FCF –$28,720M（stockanalysis.com，https://stockanalysis.com/stocks/orcl/statistics/），截至 2026-10-20；2026-11-01 检索。输入项为 GAAP；FCF 为非 GAAP。
[^comps]: AI Data Atlas `data/public_comps.csv`，Amazon、Alphabet、Microsoft 和 Oracle 各行（stockanalysis.com 统计页面，https://stockanalysis.com/stocks/amzn/statistics/ 等），2026-12-02 收盘（市值分别为 $2.84T、$3.59T、$3.54T 和 $334.19B；Oracle EV $466.25B，以 FY2027“至少 $90B”指引下限计 EV/未来 12 个月收入 5.2x）；较早的快照为 2026-10-23 至 2026-10-30（Oracle $382B，5.7x）；2026-12-03 检索。市场数据。
[^segments]: AI Data Atlas `data/ch28_cloud_segments.csv`；各行取自 Amazon、Alphabet、Microsoft 和 Oracle 向 SEC 提交的季度业绩（文件内附各附件链接）；2026-12-30 检索。
[^history]: AWS, "Announcing Amazon S3 - Simple Storage Service," https://aws.amazon.com/about-aws/whats-new/2006/03/13/announcing-amazon-s3---simple-storage-service/，2006-03-13；W. Vogels, "Amazon DynamoDB," https://www.allthingsdistributed.com/2012/01/amazon-dynamodb.html，2012-01-18；Microsoft Azure 博客（Cosmos DB），https://azure.microsoft.com/en-us/blog/azure-cosmos-db-microsofts-globally-distributed-multi-model-database-service/，2017-05-10；Oracle Database 19c Concepts（Oracle V2，1979 年），https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/introduction-to-oracle-database.html；The Register（Exadata），https://www.theregister.com/2008/09/25/exadata_oracle_appliance，2008-09-25；Oracle 博客（Autonomous Database，OpenWorld 2017），https://blogs.oracle.com/database/?p=2924，2017-11-07；Google Cloud（Oracle Database@Google Cloud），https://www.googlecloudpresscorner.com/2024-06-11-Oracle-and-Google-Cloud-Announce-a-Groundbreaking-Multicloud-Partnership，2024-06-11；Oracle（Database@AWS），https://www.oracle.com/news/announcement/ocw24-oracle-and-amazon-web-services-announce-strategic-partnership-2024-09-09/，2024-09-09；2026-12-30 检索。
[^dynamo]: G. DeCandia et al., "Dynamo: Amazon's Highly Available Key-value Store," SOSP 2007, https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf，2007-10 发布；2026-11-01 检索。
[^redshift-2012]: Computerworld, "Amazon introduces data warehouse service," https://www.computerworld.com/article/1401411/amazon-introduces-data-warehouse-service.html，2012-11-28 发布；2026-11-01 检索。AWS 的定价说法。
[^aurora]: A. Verbitski et al., "Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases," SIGMOD 2017, https://pdos.csail.mit.edu/6.824/papers/aurora.pdf，2017-05 发布；W. Vogels, "Amazon Aurora ascendant," https://www.allthingsdistributed.com/2019/03/amazon-aurora-design-cloud-native-relational-database.html，2019-03 发布；2026-11-01 检索。
[^glue-ga]: AWS What's New, "Amazon Athena now integrates with AWS Glue," https://aws.amazon.com/about-aws/whats-new/2017/08/amazon-athena-now-integrates-with-aws-glue，2017-08-14 发布；2026-11-01 检索。
[^ra3-launch]: AWS What's New, "Amazon Redshift introduces RA3 nodes with managed storage enabling independent compute and storage scaling," https://aws.amazon.com/about-aws/whats-new/2019/12/amazon-redshift-announces-ra3-nodes-managed-storage/，2019-12 发布；2026-11-01 检索。
[^zetl-2022]: Amazon, "AWS Announces Two New Capabilities to Move Toward a Zero-ETL Future on AWS," https://press.aboutamazon.com/2022/11/aws-announces-two-new-capabilities-to-move-toward-a-zero-etl-future-on-aws，2022-11-29 发布；2026-11-01 检索。
[^zetl-ga]: AWS What's New, "AWS announces general availability of Amazon Aurora MySQL zero-ETL integration with Amazon Redshift," https://aws.amazon.com/about-aws/whats-new/2023/11/aws-general-availability-amazon-aurora-mysql-zero-etl-integration-redshift/，2023-11-07 发布；AWS, "Amazon Aurora pricing"（零 ETL 集成费用），https://aws.amazon.com/rds/aurora/pricing/，持续更新文档；2026-12-30 检索。
[^s3tables]: AWS News Blog, "New Amazon S3 Tables: Storage optimized for analytics workloads," https://aws.amazon.com/blogs/aws/new-amazon-s3-tables-storage-optimized-for-analytics-workloads/，2024-12-03 发布；2026-11-01 检索。性能数据为厂商说法。
[^reinvent25]: AWS News Blog, "Top announcements of AWS re:Invent 2025," https://aws.amazon.com/blogs/aws/top-announcements-of-aws-reinvent-2025，2025-12 发布；Blocks & Files, "AWS piles on S3 upgrades from vector search to 50 TB objects," https://www.blocksandfiles.com/ai-ml/2025/12/03/aws-piles-on-s3-upgrades-from-vector-search-to-50-tb-objects/1704690，2025-12-03 发布；2026-11-01 检索。
[^aws-analytics25]: AWS Big Data Blog, "AWS analytics at re:Invent 2025: unifying data, AI and governance at scale," https://aws.amazon.com/blogs/big-data/aws-analytics-at-reinvent-2025-unifying-data-ai-and-governance-at-scale，2025-12 发布；2026-11-01 检索。
[^sm-lakehouse]: AWS News Blog, "Amazon S3 Tables integration with Amazon SageMaker Lakehouse is now generally available," https://aws.amazon.com/blogs/aws/amazon-s3-tables-integration-with-amazon-sagemaker-lakehouse-is-now-generally-available，2025-03-13 发布；2026-11-01 检索。
[^glue-pricing]: AWS, "AWS Glue pricing"（Data Catalog 存储与请求费用、免费额度），https://aws.amazon.com/glue/pricing/，持续更新文档；2026-12-30 检索。
[^gcp-kc-price]: Google Cloud, "Knowledge Catalog (formerly Dataplex) pricing," https://cloud.google.com/dataplex/pricing，持续更新文档；2026-12-30 检索。存储为每月前 1 MiB 之后每 GiB 小时 $0.002739726；标准处理每 DCU 小时 $0.06，每月免费 100 DCU 小时；高级处理每 DCU 小时 $0.089。血缘元数据不在免费范围内。
[^glue-irc]: AWS Storage Blog, "Access data in Amazon S3 Tables using PyIceberg through the AWS Glue Iceberg REST endpoint," https://aws.amazon.com/blogs/storage/access-data-in-amazon-s3-tables-using-pyiceberg-through-the-aws-glue-iceberg-rest-endpoint/，无日期；2026-11-01 检索。
[^dsql-ga]: AWS What's New, "Amazon Aurora DSQL is now generally available," https://aws.amazon.com/about-aws/whats-new/2025/05/amazon-aurora-dsql-generally-available，2025-05-27 发布；Business Wire, https://www.businesswire.com/news/home/20250527678337/en，2025-05-27；2026-11-01 检索。公司披露的设计目标。
[^bedrock-kb]: AWS, "Retrieve data and generate AI responses with Amazon Bedrock Knowledge Bases," Amazon Bedrock User Guide, https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html，持续更新文档；2026-12-30 检索。AWS 提供托管型和客户自管型两种。
[^ducklabs]: Amazon, "AWS to acquire DuckLabs," https://www.aboutamazon.com/news/company-news/aws-ducklabs，2026-08-26 发布；The Register, "AWS buys DuckLabs, the people behind the popular in-process OLAP database," https://www.theregister.com/databases/2026/08/26/aws-buys-ducklabs-the-people-behind-the-popular-in-process-olap-database/5292590，2026-08-26 发布；经由 `data/ma_deals.csv` 与整合者备注；2026-11-01 检索。交易条款未披露。
[^bigtable]: F. Chang et al., "Bigtable: A Distributed Storage System for Structured Data," OSDI 2006, https://research.google/pubs/bigtable-a-distributed-storage-system-for-structured-data/，2006-11 发布；2026-11-01 检索。
[^dremel]: S. Melnik et al., "Dremel: Interactive Analysis of Web-Scale Datasets," PVLDB 3(1), https://research.google/pubs/pub36632/，2010 年发布；2026-11-01 检索。
[^dremel20]: S. Melnik et al., "Dremel: A Decade of Interactive SQL Analysis at Web Scale," PVLDB 13(12), https://www.vldb.org/pvldb/vol13/p3461-melnik.pdf，2020 年发布；2026-11-01 检索。
[^spanner]: J. C. Corbett et al., "Spanner: Google's Globally-Distributed Database," OSDI 2012, https://www.usenix.org/conference/osdi12/technical-sessions/presentation/corbett，2012-10 发布；2026-11-01 检索。
[^looker-acq]: Alphabet Investor Relations, "Google to Acquire Looker," https://abc.xyz/investor/news/news-details/2019/Google-to-Acquire-Looker-06-06-2019/default.aspx，2019-06-06 发布；TechCrunch, "Google closes $2.6B Looker acquisition," https://techcrunch.com/2020/02/13/google-closes-2-6b-looker-acquisition/，2020-02-13 发布；2026-11-01 检索。
[^dataform]: Google Cloud blog, "Welcoming Dataform to BigQuery," https://cloud.google.com/blog/products/data-analytics/welcoming-dataform-to-bigquery，2020-12-08 发布；2026-11-01 检索。
[^gemini-ent]: Atlan, "Gemini Enterprise (Formerly Agentspace)," https://atlan.com/know/ai-agent/ai-agent-applications/google-agentspace/，2026 年发布；2026-11-01 检索。二手来源；更名日期为 2025-10-09。
[^gcp-kc]: Google Cloud documentation, "Knowledge Catalog (formerly Dataplex) overview," https://docs.cloud.google.com/dataplex/docs/overview，2026-11-01 访问；Atlan, "Google Knowledge Catalog," https://atlan.com/know/ai-agent/gcp/google-knowledge-catalog/，2026 年发布；2026-11-01 检索。
[^vertex-rename]: Google Cloud blog, "Introducing Gemini Enterprise Agent Platform"（称其为 Vertex AI 的演进），https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform，2026-04-22 发布；2026-12-30 检索。
[^next26]: G-gen, "Next '26: What's new in BigQuery," https://blog.g-gen.co.jp/entry/next-26-whats-new-in-bigquery，2026-04 发布；2026-11-01 检索。二手来源（Google Cloud 合作伙伴）。
[^biglake-irc]: Google Cloud blog, "BigLake metastore now supports Iceberg REST Catalog," https://cloud.google.com/blog/products/data-analytics/biglake-metastore-now-supports-iceberg-rest-catalog/，2025-11-19 发布；2026-11-01 检索。
[^alloydb]: Google Cloud documentation, "AlloyDB for PostgreSQL overview"（列式引擎；ScaNN 向量索引），https://cloud.google.com/alloydb/docs/overview，持续更新文档；2026-12-30 检索。
[^adb-ga]: Microsoft Azure blog, "Azure Databricks, industry-leading analytics platform powered by Apache Spark"（正式可用），https://azure.microsoft.com/en-us/blog/azure-databricks-industry-leading-analytics-platform-powered-by-apache-spark/，2018-03-22 发布；2026-12-30 检索。
[^fabric-launch]: Microsoft Azure blog, "Introducing Microsoft Fabric: The data platform for the era of AI," https://azure.microsoft.com/en-us/blog/introducing-microsoft-fabric-data-analytics-for-the-era-of-ai/，2023-05-23 发布；Microsoft Fabric blog, "Prepare your data for AI innovation with Microsoft Fabric—now generally available," https://www.microsoft.com/en-us/microsoft-fabric/blog/2023/11/15/prepare-your-data-for-ai-innovation-with-microsoft-fabric-now-generally-available/，2023-11-15 发布；2026-12-30 检索。
[^ignite25]: Microsoft Azure blog, "Azure at Microsoft Ignite 2025: all the intelligent cloud news explained," https://azure.microsoft.com/en-us/blog/azure-at-microsoft-ignite-2025-all-the-intelligent-cloud-news-explained/，2025-11 发布；Redmond Magazine, https://redmondmag.com/articles/2025/11/18/big-data-platform-changes-emerge-at-ignite-as-microsoft-broadens-its-azure-focus.aspx，2025-11-18 发布；2026-11-01 检索。
[^onelake-irc]: Microsoft Learn, "OneLake table APIs for Iceberg," https://learn.microsoft.com/en-us/fabric/onelake/table-apis/onelake-iceberg-table-apis，无日期；2026-11-01 检索。
[^fabric-mirror]: Microsoft Learn, "Open mirroring in Microsoft Fabric" 与 "Cost of mirroring," https://learn.microsoft.com/en-ie/fabric/database/mirrored-database/open-mirroring，持续更新文档；2026-11-01 检索。
[^purview]: Microsoft Learn, "Data lineage in classic Data Catalog"（Microsoft Purview），https://learn.microsoft.com/en-us/purview/concept-data-lineage，2026-11-01 访问；2026-11-01 检索。
[^fabric-cust]: Theobald Software, "SAP Meets Microsoft Fabric: Key Takeaways from FabCon 2025," https://theobald-software.com/en/blog/fabcon-2025，2025-04 发布；2026-11-01 检索。公司披露数据，经二手回顾转述。
[^oracle-aiworld]: Oracle, "Oracle Database@Google Cloud adds new Oracle AI Database services…," https://www.oracle.com/news/announcement/ai-world-oracle-database-at-google-cloud-adds-new-oracle-ai-database-services-2025-10-14/，2025-10-14 发布；2026-11-01 检索。
[^oracle-dbazure]: Oracle, "Oracle Database@Azure powers cloud migrations for organizations across the world," https://www.oracle.com/news/announcement/ai-world-oracle-database-at-azure-powers-cloud-migrations-for-organizations-across-the-world-2025-10-14/，2025-10-14 发布；2026-11-01 检索。
[^openai-oracle]: OpenAI, "OpenAI, Oracle, and SoftBank expand Stargate with five new AI data center sites," https://openai.com/index/five-new-stargate-sites/，2025-09-23 发布（公司披露：五年内超过 $300B）；TechCrunch 转述《华尔街日报》报道（$300B，约五年，自 2027 年起），https://techcrunch.com/2025/09/10/openai-and-oracle-reportedly-ink-historic-cloud-computing-deal/，2025-09-10 发布（媒体报道）；2026-12-30 检索。
[^macc]: Microsoft Learn, "Azure Consumption Commitment Benefit," https://learn.microsoft.com/en-us/marketplace/azure-consumption-commitment-benefit，2025-09-25 更新；2026-12-30 检索。须通过 Azure 门户购买；部署在本地或混合环境的许可不计入。
[^gcp-drawdown]: Google Cloud documentation, "Google Cloud Marketplace commitment drawdown rates," https://cloud.google.com/marketplace/docs/commit-drawdown，2026-12-15 更新；2026-12-30 检索。
[^aws-commit]: AWS Marketplace blog, "AWS Marketplace announces upcoming expansion to SaaS product catalog"（政策自 2025-05-01 生效；“Deployed on AWS”标识），https://aws.amazon.com/blogs/awsmarketplace/aws-marketplace-announces-upcoming-expansion-to-saas-product-catalog/，2025 年；AWS Marketplace 电子书，"Managing Your Cloud Costs with Solutions in AWS Marketplace"（私有报价与 EDP 承诺），https://d1.awsstatic.com/Marketplace/solutions-center/downloads/AWS-Marketplace-Cloud-Cost-Optimization-EBook.pdf，未注明日期；2026-12-30 检索。该博客未点名 EDP。
[^funding]: Databricks 新闻稿：E 轮，Microsoft 参投，https://databricks.com/company/newsroom/press-releases/databricks-250-million-funding-supports-explosive-growth-and-global-demand-for-unified-analytics-brings-valuation-to-2-75-billion，2019-02-05 发布；G 轮，AWS 和 CapitalG 为新增战略投资者，Microsoft 继续投资，https://databricks.com/company/newsroom/press-releases/databricks-raises-1-billion-series-g-investment-at-28-billion-valuation，2021-02-01 发布；2026-12-30 检索。另见 `data/private_funding.csv`。
[^sf-q2]: Snowflake via Business Wire, "Snowflake Reports Financial Results for the Second Quarter of Fiscal 2027," https://secure.businesswire.com/news/home/20260902386235/en/Snowflake-Reports-Financial-Results-for-the-Second-Quarter-of-Fiscal-2027，2026-09-02 发布；2026-11-01 检索。GAAP 收入；非 GAAP 产品毛利率；FY2027 = 2026 年 2 月至 2027 年 1 月。
[^db-7b]: Databricks, "Databricks Surpasses $8 Billion Revenue Run-Rate, Growing >70% Year-Over-Year," https://www.databricks.com/company/newsroom/press-releases/databricks-surpasses-8-billion-revenue-run-rate-growing-70-year，2026-12-16 发布；2026-12-30 检索。公司披露的年化运行率，未经审计。
[^ma]: AI Data Atlas `data/ma_deals.csv` 中 Google–Firebase（Bloomberg，2014-10-21）、Microsoft–Citus Data（Microsoft 博客，2019-01-24）和 Google–Alooma（TechCrunch，2019-02-19）各行，截至 2026-11-01。
[^goldengate]: Visual Studio Magazine, "Oracle Acquires GoldenGate Software," https://visualstudiomagazine.com/Articles/2009/07/23/Oracle-Acquires-GoldenGate-Software.aspx，2009-07-23 发布；2026-11-01 检索。
[^ep-acc26]: TechTarget, "7 highlights from Pure Accelerate 2026," https://www.techtarget.com/it-infrastructure/opinion/7-highlights-from-Pure-Accelerate-2026，2026-06 发布；2026-11-01 检索。
[^ep-di]: Techzine, "Stop vectorizing garbage: inside Everpure's smart AI data pipeline," https://www.techzine.eu/blogs/infrastructure/144105/stop-vectorizing-garbage-inside-everpures-smart-ai-data-pipeline/，2026-06 发布；2026-11-01 检索。连接器清单以报道为准；属于集成，而非已宣布的合作伙伴关系。
[^storage-eco]: Databricks blog, "Announcing the Databricks Storage Ecosystem: Governing the Enterprise Data Estate Wherever It Lives," https://www.databricks.com/blog/announcing-databricks-storage-ecosystem-governing-enterprise-data-estate-wherever-it-lives，2026-06-10 发布；2026-11-01 检索。
[^everpure-os]: Everpure blog, "Everpure OpenSharing Connector," https://blog.everpuredata.com/products/everpure-opensharing-connector/，2026-06 发布；2026-11-01 检索。厂商说法；自 2026-06-09 起私有预览。
[^orcl-hq]: Oracle, "Oracle celebrates groundbreaking on future global headquarters in Nashville," https://oracle.com/news/announcement/oracle-celebrates-groundbreaking-on-future-global-headquarters-in-nashville-2026-11-10/，2026-11-10 发布；2026-12-03 检索。公司披露；Nashville 园区仍在建设中，因此当前总部仍列为 Austin。
[^orcl-snow]: Oracle, "Oracle Expands Native AI and Data Services on OCI with Snowflake," https://www.oracle.com/news/announcement/ai-world-oracle-expands-native-ai-and-data-services-on-oci-with-snowflake-2026-10-27/，2026-10-27 发布；2026-12-03 检索（经由更新研究备注 r4-product）。规划中；未披露上线日期或定价。
[^athena-duck]: Amazon, "2026 AWS re:Invent News Briefing," https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates，2026-11-30 发布（实时更新）；GeekWire, "Amazon's DuckDB bet takes shape as AWS rebuilds Athena data service around the popular database," https://www.geekwire.com/2026/amazons-duckdb-bet-takes-shape-as-aws-rebuilds-athena-data-service-around-the-popular-database/，约 2026-12-01 发布；TechRepublic, https://www.techrepublic.com/article/news-amazon-athena-duckdb-query-costs/，2026-12 发布；2026-12-03 检索。公开预览；性能和成本数据为公司说法；正式可用时间（2027 年）为公司披露。
[^s3t-putrows]: AWS What's New, "Amazon S3 Tables now support writing rows directly into Apache Iceberg tables at up to 80% lower cost," https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-direct-streaming-ingestion/，2026-11-29 发布；2026-12-03 检索。成本比较为公司说法。
[^s3t-migrate]: AWS What's New, "Amazon S3 Tables managed migration from Hive to Iceberg," https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-tables-managed-migration-hive-to-iceberg/，2026-11-04 发布；AWS What's New, "Amazon S3 Tables support Iceberg V3 data types," https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-s3-tables-iceberg-v3-data-types/，2026-09-30 发布；2026-12-03 检索。
[^reinvent26]: Amazon, "2026 AWS re:Invent News Briefing," https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates，2026-12-04 更新。各项发布状态以 AWS What's New 公告为准：AWS Context 正式可用，https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/，2026-12-01；Aurora PostgreSQL 到 S3 Tables（预览），https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-s3-tables-preview/，以及 Aurora 分支（预览），https://aws.amazon.com/about-aws/whats-new/2026/12/aurora-postgresql-branching-preview/，均为 2026-12-02；Glue Data Catalog 集成，https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-third-party-catalog-integrations/，2026-11-29。2026-12-30 检索。Bedrock 组织数量为公司披露。
[^ducklabs-close]: DuckLabs 官网首页（称其于 2026 年 9 月加入 Amazon Web Services），https://ducklabs.com/，未注明日期；Amazon.com, Inc., Form 8-K Exhibit 99.1, Q3 2026 业绩（将 DuckLabs 列为已收购），https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm，2026-10-29 发布；AWS News Blog 每周综述，https://aws.amazon.com/blogs/aws/aws-weekly-roundup-welcome-ducklabs-to-the-team-agentic-resource-discovery-ard-and-more-august-31-2026/，2026-08-31 发布（当时仅签署协议，尚未交割）；2026-12-30 检索。
[^ignite26]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/，2026-11-17 发布；2026-12-03 检索。正式可用/预览标签为公司披露。
[^onelake-adb]: Microsoft Fabric blog, "OneLake: The unified foundation for data, context, governance, and AI," https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/onelake-the-unified-foundation-for-data-context-governance-and-ai/5423035，2026-11-17 发布；2026-12-03 经由搜索摘要检索（页面抓取被阻止）。公司披露。
[^gcp-adc26]: Google Cloud blog, "What's new across Google's Agentic Data Cloud," https://cloud.google.com/blog/products/databases/whats-new-across-googles-agentic-data-cloud，2026-11-04 发布；2026-12-03 检索。准确度和 token 数据为基于内部基准测试的公司说法；Iceberg 增长为公司披露。
[^uc-gcp]: Databricks blog, "Advancing Catalog Interoperability with Unity Catalog and Google Cloud's Borderless Lakehouse," https://www.databricks.com/blog/advancing-catalog-interoperability-unity-catalog-and-google-clouds-borderless-lakehouse，2026-11-17 发布；2026-12-03 检索。
[^orcl-deeptrust]: Oracle, "Oracle Announces Deep Trust AI Architecture to Help Enterprises Innovate with Confidence," https://www.oracle.com/news/announcement/ai-world-oracle-announces-deep-trust-ai-architecture-to-help-enterprises-innovate-with-confidence-2026-10-26/，2026-10-26 发布；2026-12-03 检索。
[^orcl-lakehouse26]: Oracle, "Oracle Advances Autonomous AI Lakehouse with Business Semantic Layer and Expanded Support for Iceberg Data," https://www.oracle.com/news/announcement/ai-world-oracle-advances-autonomous-ai-lakehouse-with-business-semantic-layer-and-expanded-support-for-iceberg-data-2026-10-26/，2026-10-26 发布；2026-12-03 检索。语义层和 AI Data Catalog 属于前瞻性表述（“在 12 个月内”）。
[^orcl-fedramp]: Oracle, "Oracle plans to expand multicloud AI database services to US government and public sector workloads," https://www.oracle.com/news/announcement/ai-world-oracle-plans-to-expand-multicloud-ai-database-services-to-us-government-and-public-sector-workloads-2026-10-27/，2026-10-27 发布；2026-12-03 检索。为既定计划，而非已获授权。
[^sqlserver25]: Microsoft Azure SQL Dev Blog, "SQL Server 2025 embraces vectors: setting the foundation for empowering your data with AI," https://devblogs.microsoft.com/azure-sql/sql-server-2025-embraces-vectors-setting-the-foundation-for-empowering-your-data-with-ai，2025-11-18 发布；2026-12-03 检索。VECTOR 类型和函数在 RTM 时正式可用；DiskANN 向量索引作为预览功能启用。
[^fabric-calls]: Microsoft, "FY26 Second Quarter Earnings Conference Call" transcript, https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/TranscriptQandAFY26q2，2026-01-28 发布（Fabric 年化收入运行率 >$2B，客户 >31,000 家，收入同比 +60%）；Microsoft, "FY26 Fourth Quarter Earnings Conference Call" transcript, https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/TranscriptFY26Q4.docx，2026-07-29 发布（Fabric 付费客户 >40,000 家，增长 >60%）；2026-12-03 经由电话会记录的搜索摘要检索。公司披露；Microsoft 财年截至 6 月 30 日。
[^sf-q3]: Snowflake, "Snowflake Reports Financial Results for the Third Quarter of Fiscal 2027," via Yahoo Finance/Business Wire, https://finance.yahoo.com/markets/stocks/articles/snowflake-reports-financial-results-third-210500698.html，2026-12-02 发布；Snowflake Form 8-K exhibit, https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000046/fy2027q3earnings.htm；2026-12-03 检索（经由 `meta/verified-facts.md` 第 26 项和更新备注 r1-public）。Q3 FY2027 = 2026 年 8–10 月：总收入 $1,735.4M（+43%），产品收入 $1,681.7M（+45%），GAAP；非 GAAP 产品毛利率 72.6%（上年同期 76%）；FY2027 非 GAAP 产品毛利率指引 73.5%；Azure 承诺和 OCI 第一方计划以公告中的表述为准。
[^sf-commit]: Snowflake Inc., 附注 11 "Commitments and Contingencies"：FY2026（截至 2026-01-31 财年）Form 10-K, https://www.sec.gov/Archives/edgar/data/1640147/000164014726000008/snow-20260131.htm，2026-03-20 提交；截至 2026-04-30 季度的 Form 10-Q, https://www.sec.gov/Archives/edgar/data/1640147/000164014726000030/snow-20260430.htm，2026-05-29 提交；截至 2026-10-31 季度的 Form 10-Q, https://www.sec.gov/Archives/edgar/data/1640147/000164014726000051/snow-20261031.htm，2026-12-04 提交；2026-12-30 检索。附注未点名云服务商；与 AWS 和 Azure 的对应关系是本书根据金额、日期和期限作出的判断。
[^dbx-aws]: Databricks, "Databricks Strengthens Partnership with AWS to Deliver Advanced Generative AI Capabilities," https://www.databricks.com/company/newsroom/press-releases/databricks-strengthens-partnership-aws-deliver-advanced-generative，2024-10-15 发布；2026-12-30 检索。公司披露。
[^ch-aws]: ClickHouse blog, "ClickHouse expands AWS strategic collaboration to scale unified enterprise AI data stack," https://clickhouse.com/blog/clickhouse-expands-aws-strategic-collaboration-scale-unified-enterprise-ai-data-stack，2026-11-23 发布；2026-12-03 检索。公司披露的框架协议，并非承诺消费额度。
[^aws-esc]: Amazon press release, "AWS Launches AWS European Sovereign Cloud and Announces Expansion Across Europe," https://press.aboutamazon.com/2026/1/aws-launches-aws-european-sovereign-cloud-and-announces-expansion-across-europe，2026-01-14 发布；2026-11-01 检索（经由第 24 章和第 31 章）。
