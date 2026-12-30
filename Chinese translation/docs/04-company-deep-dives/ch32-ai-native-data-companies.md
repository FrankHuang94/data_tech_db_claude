# 32. AI 原生数据公司
> **状态：** 以非上市公司为主 · **总部：** 各不相同（美国、欧洲、以色列）· **成立：** 本章所介绍的公司大多成立于 2016–2023 年 · **最新估值/市值：** 从约 $0.5B（Hammerspace，2025 年 4 月）到 $30B（VAST Data，2026 年 4 月）不等，均为公司披露或媒体报道的投后估值；Mercor $20B（2026 年 11 月，公司披露）· **最后核实：** 2026-12-03

<a id="tldr"></a>
## 要点速览（TL;DR）

- **五个类别，五种截然不同的生意。** "AI 原生数据公司"涵盖：(A) [向量数据库（vector database）](../glossary.md#vector-database)厂商；(B) 文档解析与面向 AI 的 ETL 工具；(C) 训练数据与数据标注供应商；(D) 由存储起家的 AI 数据基础设施平台；(E) 企业级 AI 搜索。它们面对同一类买家——AI 团队——但毛利率、护城河和退出路径大相径庭。本章逐一剖析各类别；底层技术见[第 17 章](../03-ai-data-stack/ch17-unstructured-data-processing.md)、[第 18 章](../03-ai-data-stack/ch18-embeddings-and-vector-search.md)和[第 20 章](../03-ai-data-stack/ch20-training-data-supply-chain.md)。
- **资金流向了技术栈的底层和顶层，而非中间层。** VAST Data 以 **$30B** 估值完成融资（2026 年 4 月，公司披露，约一半为老股转让），Meta 以 **$14.3B 收购 Scale AI 49% 股权**（2025 年 6 月，媒体报道，隐含估值约 $29B），Mercor 则以 **$20B 估值完成 $750M D 轮融资**（2026 年 11 月，公司披露），估值较 2025 年 10 月翻倍。纯向量数据库公司的融资轮次在 $18M–$100M 之间，而 Pinecone 最近一次定价融资（2023 年，投后估值 $750M）距今已超过三年。[^vast-f][^meta-scale][^mercor-d][^pinecone-b]
- **[功能吸收（feature absorption）](../glossary.md#feature-absorption)是决定性风险，而且它现在已经催生了一笔退出交易。** 向量检索已成为 Postgres、MongoDB、Elastic、Databricks、Snowflake 的一项功能，自 2025 年 12 月起更成为 Amazon S3 本身的功能（S3 Vectors 正式发布）。2026 年 10 月，2022–23 年那批向量数据库初创公司中出现了第一笔退出：**Chroma 同意加入 Replit**——一家 AI 应用构建平台（条款未披露），并正在关停其托管服务 Chroma Cloud（写入已于 2026-11-22 停止；读取将于 2026-12-22 停止）。文档解析正被数据平台（Snowflake 收购了 Datavolo）以及能直接读取 PDF 的前沿模型所吸收。[^s3-vectors][^chroma-replit][^datavolo]
- **中立性是一种只能卖一次的资产。** Meta 交易之后，Scale AI 的 CEO 转投 Meta，据报道多家主要 AI 实验室客户随之缩减合作；Scale 任命 Francis deSouza 自 2026 年 8 月起出任 CEO。竞争对手的份额和估值随之上升：Mercor 的估值在约 13 个月内从 $10B 升至 $20B。这一教训适用于任何在集中市场中接受单一客户入股的供应商。[^meta-scale][^tk-scale-after][^scale-ceo][^mercor-d]
- **Everpure 视角。** VAST Data 是"存储公司向技术栈上层延伸"最接近的可比对象：它如今在自家存储之上销售数据库、事件/函数引擎和检索引擎。Everpure 走的是一条平行但不同的路径（Enterprise Data Cloud、收购 1touch、基于 NVIDIA AI Data Platform 的 Data Stream，以及自 2026 年 9 月起面向 Data Intelligence 的 MCP 接口和用于推理上下文的 PureKVA）。在 2026 年 9 月的分析师会议上，Everpure 将"Modern Data Software"列为三个新增长方向之一。对战略团队而言，待解的问题是：独自向上延伸到哪一层，以及在哪些环节寻求合作。[^everpure-ds][^1touch][^ep-dm][^ep-fam]

<a id="snapshot-table"></a>
## 概览表

| 类别 | 代表公司 | 最新估值（口径，日期） | 规模指标（已标注口径） | 商业模式 | 类别现状 |
|---|---|---|---|---|---|
| (A) 向量数据库 | Pinecone、Weaviate、Qdrant、Zilliz/Milvus、Chroma（正加入 Replit）、LanceDB、turbopuffer | Pinecone $750M（媒体报道，2023 年 4 月）；Qdrant $50M B 轮（2026 年 3 月，估值未披露）；LanceDB $30M A 轮（2025 年 6 月） | 无经审计收入；公开披露 ARR 的极少 | 按用量计费的无服务器模式；开放核心加托管云 | 首笔退出（Chroma 并入 Replit，2026 年 10 月，托管云关停）；价格持续压缩 |
| (B) 非结构化数据 / 面向 AI 的 ETL | Unstructured、LlamaIndex、Reducto、Datavolo（现属 Snowflake）、Vectara、Contextual AI | Reducto $75M B 轮（2025 年 10 月）；Unstructured $40M B 轮（2024 年 3 月）；Datavolo 被收购（2024 年 11 月，金额未披露） | 无经审计收入 | 按页或按文档计费的 API；企业平台许可 | 早期阶段；平台吸收正在进行 |
| (C) 训练数据 / 数据标注 | Scale AI、Surge AI、Mercor、Snorkel、Turing | Scale 隐含估值约 $29B（Meta，2025 年 6 月，媒体报道）；Mercor $20B（2026 年 11 月，公司披露）；Surge 洽谈估值最高 $25B（2025 年 7 月，媒体报道，未确认完成）；Snorkel $3.5B（2026 年 9 月，公司披露） | 收入集中于少数几家前沿实验室；Snorkel 年化运行率约 $375M（公司披露，2026 年 9 月） | 服务模式：外包人员成本转嫁加利润；平台型市场抽取佣金 | 增长快、波动大、客户集中 |
| (D) AI 数据基础设施 | VAST Data、Hammerspace、WEKA、DDN、NetApp、Everpure | VAST $30B（公司披露，2026 年 4 月）；Hammerspace >$0.5B（公司披露，2025 年 4 月） | VAST 在 F 轮时承诺 ARR 超过 $500M（公司披露，未经审计）；NetApp 与 Everpure 为上市公司 | 运行于通用或自有硬件之上的软件许可；订阅 | 资金充裕；竞相向上层延伸 |
| (E) 企业级 AI 搜索 / 上下文 | Glean | $7.2B（媒体报道，2025 年 6 月） | ARR 约 $300M（公司披露，2026 年 5 月） | 按用量或混合计费（按用户加用量） | 增长中；受办公套件挤压 |

*图 32.1 — 类别概览。估值均为私募估值，往往已过时，且由优先股定价；这些公司均未公布经审计的财务报表。资料来源：`data/private_funding.csv` 及正文脚注。[^pf]*

<a id="origin-story-and-strategic-arc"></a>
## 起源与战略演进

AI 原生数据这一类别分三波形成，每一波都由模型对数据需求的变化所触发。

**第一波：服务于搜索与推荐的检索（2017–2022 年）。** 在 ChatGPT 出现之前，向量检索只是大型消费互联网公司内部使用的小众技术。Zilliz 打造的 Milvus 于 2019 年开源，后来转入 LF AI & Data Foundation。[^zilliz-b] Pinecone 由前 Amazon 研究总监 Edo Liberty 于 2019 年创立，向工程团队销售托管向量索引。Weaviate（阿姆斯特丹）和 Qdrant（柏林，以 Rust 编写）随后推出了开源引擎。成立于 2016 年的 VAST Data 当时还是一家纯闪存存储公司。同样成立于 2016 年的 Scale AI 则为自动驾驶项目标注图像。[^tk-origins]

**第二波：RAG 热潮（2022 年末–2024 年）。** [检索增强生成（retrieval-augmented generation，RAG）](../glossary.md#retrieval-augmented-generation)让每家企业都想要一个向量索引。Pinecone 于 2023 年 4 月以 $750M 估值融资 $100M，Weaviate 同月完成 $50M B 轮融资。[^pinecone-b][^weaviate-b] Chroma 作为 LangChain 时代原型项目默认的本地存储完成了种子轮融资。[^tk-chroma] 上游又出现了另一层：将杂乱的 PDF、幻灯片和扫描件转换为干净文本块的公司（Unstructured、LlamaIndex 的 LlamaParse、Reducto）。Scale AI 从图像标注转向为聊天模型提供[人类反馈强化学习（RLHF）](../glossary.md#reinforcement-learning-from-human-feedback)数据，并于 2024 年 5 月以 $13.8B 估值融资 $1B。[^scale-f]

**第三波：吸收与整合（2024–2026 年）。** 在位者开始收购或模仿。OpenAI 收购了 Rockset（2024 年）。Snowflake 收购了 Datavolo（2024 年）。MongoDB 以 $220M 收购 Voyage AI（2025 年）。IBM 收购了 DataStax（2025 年）。CoreWeave 以约 $1.7B 收购 Weights & Biases（媒体报道，2025 年）。[^rockset][^datavolo][^voyage][^datastax][^cw-wb] AWS 推出了 S3 Vectors。[^s3-vectors] Meta 对 Scale AI 的交易（2025 年 6 月）是单笔规模最大的交易。基础设施层的情况则恰恰相反：VAST Data 的估值增长三倍以上，达到 $30B；存储领域的在位者（Everpure、NetApp）则收购软件，向数据准备领域延伸。[^vast-f][^1touch][^datapelago]

这一浪潮在 2026 年末波及向量数据库初创公司本身。2026-10-23，Chroma 宣布将加入 Replit；Replit 希望把 ChromaDB 作为其企业智能体的"上下文层"。买方是一家应用平台，而非数据库厂商；托管的 Chroma Cloud 将被关停而非继续发展，只有开源引擎（Apache 2.0）和团队得以延续。[^chroma-replit] 同一时期，资金继续流向其上方和下方的层级：Modal（无服务器 GPU 计算）于 10 月以 $15.75B 估值融资，Mercor 和 LangChain 则于 11 月分别以 $20B 和 $3B 估值融资。[^modal-d][^mercor-d][^langchain-c]

```mermaid
timeline
    title 2023 至 2026 年 AI 原生数据领域的交易与融资
    2023 : Pinecone 以 750M 美元估值融资 100M 美元 : Weaviate B 轮 : VAST Data E 轮估值 9.1B 美元
    2024 : Qdrant A 轮 : Scale AI F 轮估值 13.8B 美元 : Databricks 收购 Lilac : OpenAI 收购 Rockset : Snowflake 收购 Datavolo
    2025 : MongoDB 收购 Voyage AI : IBM 收购 DataStax : CoreWeave 收购 Weights and Biases : NVIDIA 收购 Gretel : Hammerspace B 轮 : Meta 入股 Scale AI 百分之 49 : Pinecone 任命新 CEO : Reducto B 轮 : S3 Vectors 正式发布
    2026 : Everpure 收购 1touch : Qdrant B 轮 : VAST Data F 轮估值 30B 美元 : NetApp 收购 DataPelago : Nscale 同意收购 Anyscale : Replit 同意收购 Chroma : Mercor D 轮估值 20B 美元
```

*图 32.2 — 资金从独立的检索产品（2023 年）转向平台发起的收购（2024–2025 年），再转向基础设施级别和专家数据领域的大额融资（2026 年）。首笔向量数据库退出——Chroma 并入 Replit——以"被吸收"的方式为这一周期画上句号。资料来源：`data/private_funding.csv`、`data/ma_deals.csv`。[^pf][^ma]*

<a id="product-and-technology"></a>
## 产品与技术

下图按层级排列各家公司，应自下而上阅读：数据落在存储与数据平台上，经过解析和切块，再被嵌入并建立索引以供检索；另一路则被加工成带标注的训练集和评估集。企业搜索等应用位于最上层。虚线箭头表示谁正在吸收谁。

```mermaid
flowchart TB
    subgraph APPS["应用与上下文层"]
        A1["Glean<br/>企业级 AI 搜索"]
        A2["Vectara、Contextual AI<br/>RAG 平台"]
    end
    subgraph EVAL["数据标注与评估"]
        L1["Scale AI、Surge AI"]
        L2["Mercor、Turing、Snorkel"]
    end
    subgraph RET["向量与检索"]
        V1["Pinecone、Weaviate、Qdrant"]
        V2["Zilliz Milvus、<br/>Chroma（正加入 Replit）"]
        V3["turbopuffer、LanceDB<br/>对象存储原生"]
        V4["吸收者 pgvector、MongoDB、<br/>Elastic、S3 Vectors"]
    end
    subgraph PROC["面向 AI 的处理与 ETL"]
        P1["Unstructured、Reducto、<br/>LlamaIndex"]
        P2["Snowflake Openflow<br/>原 Datavolo"]
    end
    subgraph DATA["存储与数据平台"]
        D1["VAST Data<br/>DataBase、InsightEngine"]
        D2["Hammerspace、WEKA、DDN"]
        D3["Everpure、NetApp<br/>上市在位者"]
    end
    DATA --> PROC
    PROC --> RET
    PROC --> EVAL
    RET --> APPS
    EVAL --> APPS
    V4 -.->|"吸收"| V1
    D1 -.->|"向上延伸至"| RET
    D3 -.->|"向上延伸至"| PROC
```

*图 32.3 — AI 数据基础设施全景（作者绘制）。纯业务公司位于中间层；其下方和上方的平台正在向中间层扩张。图中 Chroma 仍显示在其原有层级；自 2026 年末起，它将成为一家应用平台（Replit）的一部分。*

<a id="a-vector-databases"></a>
### (A) 向量数据库

向量数据库存储[嵌入（向量）（embedding）](../glossary.md#embedding)，并借助[近似最近邻（approximate nearest neighbor，ANN）](../glossary.md#approximate-nearest-neighbor)索引（HNSW 图、IVF 分区、DiskANN 式闪存图；见[第 18 章](../03-ai-data-stack/ch18-embeddings-and-vector-search.md)）回答"找出最相似的 k 个条目"这类查询。工程上的竞争集中在三点：每个存储向量的内存成本、带过滤条件的检索质量（相似度加元数据谓词），以及持续写入下的数据新鲜度。

- **Pinecone** 闭源且完全托管。其无服务器架构于 2024 年初推出，将存储（存放在云对象存储上的索引文件）与计算分离，并按读取单元、写入单元和存储 GB 数计费。[^tk-pinecone-serverless] 2025 年 9 月，曾创立 Actifio 并在 Google 担任高管的 Ash Ashutosh 出任 CEO；创始人 Edo Liberty 改任首席科学家。[^pinecone-ceo] 2025 年 8 月，The Information 报道称公司正在探索出售，Oracle、IBM、MongoDB 和 Snowflake 被视为潜在买家（媒体报道）；新任 CEO 随后表示出售并非目标。截至 2026-12-30，我们未发现任何已宣布的交易或新的定价融资。[^tk-pinecone-sale] 其 2026 年的产品动作显示，公司正在摆脱"向量数据库"的定位：面向智能体的"知识引擎" **Nexus**（2026-08-06 正式发布）、自带云部署（2026-09-23 正式发布），以及开源扩展 **pg_pinecone**——将 Pinecone 检索能力带到 Postgres 数据上（2026-10-27）。在 Chroma 宣布消息三天后，Pinecone 发布了一份迁出 Chroma Cloud 的指南。其公司简介称拥有 10,000 多家客户（公司披露）。[^pinecone-2026]
- **Weaviate、Qdrant 和 Zilliz** 采用开放核心（open core）模式：开发者可免费运行的 Apache 许可引擎，加上托管云、混合式"自带云"（[bring your own cloud，BYOC](../glossary.md#bring-your-own-cloud)）部署和企业级功能。Qdrant 于 2026 年 3 月完成由 AVP 领投的 $50M B 轮融资，累计融资额约 $88M。[^qdrant-b] Zilliz 将 Milvus 商业化，后者是在大规模场景中部署最广的开源引擎；其最近一次经确认的融资是 2022 年 $60M 的 B 轮扩展融资。[^zilliz-b]
- **Chroma** 起初是一款嵌入式、以开发者为先的存储，于 2023 年 4 月完成 $18M 种子轮融资，后来增加了构建在对象存储之上的托管服务 Chroma Cloud。[^tk-chroma] 2026-10-23，它宣布将加入 **Replit**（条款未披露）。Chroma Cloud 将在 60 天内逐步关停：写入已于 2026-11-22 停止，读取将于 2026-12-22 停止。自托管的 ChromaDB 仍采用 Apache 2.0 许可，Replit 表示将向上游贡献代码。[^chroma-replit] 这笔交易为本章的论点提供了佐证：RAG 时代下载量最大的原型存储，作为智能体构建平台中的一项功能，比作为一项独立的云业务更有价值，而且买方选择关掉这条收入线，而不是继续运营它。
- **LanceDB 和 turbopuffer** 代表新一代设计。二者都将对象存储视为索引的主要存放地，并把热数据缓存在本地 NVMe 上。LanceDB 构建于开放的 [Lance](../glossary.md#lance) 列式格式之上，该格式面向多模态训练与检索数据的快速随机访问。[^lance-paper] 它于 2025 年 6 月完成 $30M A 轮融资。[^lancedb-a] 成立于 2023 年的 turbopuffer 销售一款以对象存储为先的搜索引擎。2025 年 12 月，它完成了一轮金额未披露的融资，参投方为现有投资者 Lachy Groom 和新投资者 Thrive Capital。相关报道列出的客户包括 Anthropic、Atlassian、Cursor 和 Notion，CEO 称其 2025 年销售额增长了十倍（媒体报道）。2026 年 7 月，曾采访其 CEO 的 The Pragmatic Engineer 报道称，turbopuffer 的年化运行率已突破 $100M，而初始融资不足 $1M（媒体报道，未经审计）。公司未公布估值。[^tk-turbopuffer][^turbopuffer-25]

> **类比：独立 DRAM 厂商与集成内存控制器。** 2000 年代初，内存控制器位于独立的北桥芯片上，芯片组厂商以此为生。AMD（2003 年）和随后的 Intel（2008 年）将控制器移入 CPU 裸片，大多数独立芯片组业务随之消失。DRAM 厂商之所以存活，是因为它们拥有 CPU 厂商无法集成的东西：存储器本身的制程技术和晶圆厂规模。向量检索就是 RAG 技术栈中的内存控制器。这项功能正被集成进每一个数据库，乃至 S3。独立厂商只有像 DRAM 厂商那样，掌握集成者无法复制的规模或成本优势，才能生存。对向量数据库而言，这意味着以最低成本存储和服务数十亿个向量，而不是更好的 API。

<a id="b-unstructured-data-and-etl-for-ai"></a>
### (B) 非结构化数据与面向 AI 的 ETL

企业的大部分知识存在于 PDF、幻灯片、扫描表单和电子邮件中。任何内容在被嵌入之前，都必须先经过解析（文本、表格、版式、图像）、清洗，并切分为带元数据的文本块（[第 17 章](../03-ai-data-stack/ch17-unstructured-data-processing.md)）。难点在于表格和多栏版式——一旦阅读顺序出错，检索结果就会在无声无息中被污染。

- **Unstructured** 提供开源的文档切分库，以及付费的无服务器数据管道，并附带连接各类数据源和向量存储的连接器。它于 2024 年 3 月完成 $40M B 轮融资；Contrary Research 的一项估算（并非报道数字）认为其估值接近 $230M。[^unstructured-b]
- **Reducto** 结合视觉-语言模型与版式模型解析复杂文档，并向企业和 AI 应用开发者按页出售 API 访问。它完成了 $24.5M A 轮融资（2025 年），并于 2025 年 10 月完成由 Andreessen Horowitz 领投的 $75M B 轮融资，累计约 $108M。[^reducto-b]
- **LlamaIndex** 从一个开源 RAG 框架发展为 LlamaCloud 和 LlamaParse——一项托管的解析与索引服务。[^tk-llamaindex]
- **Datavolo** 由 Apache NiFi 的创建者创立，构建多模态数据摄取管道。Snowflake 于 2024 年 11 月将其收购，并以 **Openflow** 之名重新推出。[^datavolo]
- **Vectara** 和 **Contextual AI** 销售端到端 RAG 平台（解析、索引、检索，以及带事实依据校验的生成）。两家公司都在 2024 年年中完成 A 轮融资：Vectara 为 $25M，Contextual AI 为 $80M。此后 Contextual AI 失去了研究核心：2026 年 5 月，Google DeepMind 获得其技术许可，并聘走 20 多名研究人员，其中包括联合创始人兼 CEO Douwe Kiela（2020 年最初那篇 RAG 论文的合著者），据报道金额为 $80M 至 $100M（媒体报道）。这是一笔"许可加招聘"交易，而非收购。[^tk-rag-platforms]

<a id="c-training-data-and-labeling"></a>
### (C) 训练数据与数据标注

前沿实验室采购三类数据服务：用于 RLHF 的偏好判断，专家撰写的示范与推理轨迹（编程、数学、法律、医学），以及评估集。行业已从低成本的众包标注转向 **[专家数据（expert data）](../glossary.md#expert-data)**，其投入是按小时计酬的博士或资深工程师。第 20 章介绍供应链；本节聚焦于这些企业本身。

- **Scale AI** 将庞大的外包人员队伍（Remotasks/Outlier）与工具链和政府业务结合在一起。Meta 于 2025 年 6 月投资约 $14.3B，获得 49% 的无投票权股份，并将创始人兼 CEO Alexandr Wang 招入 Meta 的超级智能项目；Jason Droege 出任临时 CEO。[^meta-scale] 媒体报道称，Google、OpenAI 等随后削减或终止了与 Scale 的合作；2025 年 7 月，Scale 裁减约 200 人，约占员工总数的 14%（媒体报道）。[^tk-scale-after] 2026-07-30，Scale 任命曾任 Google Cloud COO 和 Illumina CEO 的 Francis deSouza 为正式 CEO，自 2026-08-10 起生效，Droege 在过渡期内留任。[^scale-ceo] 我们未发现 Scale 在 2026 年有新的定价融资或要约收购；二级市场聚合网站给出的隐含估值约为 $11–14B，远低于 Meta 交易隐含的 $29B，但这些只是可靠性较低的估算，而非正式估值。[^scale-secondary]
- **Surge AI** 由 Edwin Chen 以自有资金创办，据媒体报道其 2024 年收入已超过 $1B，并于 2025 年 7 月洽谈以最高 $25B 的估值融资。[^surge-bbg][^tk-surge-rev]
- **Mercor** 运营一个为实验室招募领域专家并支付报酬的平台型市场。它于 2025 年 2 月以 $2B 估值融资，并于 2025 年 10 月以 $10B 估值完成 $350M C 轮融资（公司确认）。[^tk-mercor] 2026-11-10，它宣布以 **$20B 估值完成 $750M D 轮融资**（公司披露；Reuters 依据 Mercor 的声明报道了这些条款，投资方并未确认）。Reuters 列出的投资方包括 Benchmark、Felicis、Fundomo、Nvidia 以及 Apollo 旗下基金。本轮未指明领投方，也未说明是投前还是投后估值，且部分资金用于一次规模未披露的员工股份要约收购。Mercor 未披露新的收入数字。[^mercor-d]
- **Snorkel AI** 从程序化标注软件转向专家数据服务。它于 2025 年 5 月以 $1.3B 估值融资 $100M，随后于 2026 年 9 月以 $3.5B 估值融资 $350M（Insight Partners 和 S32），并称收入年化运行率约 $375M（均为公司披露；Reuters 报道为 >$350M）。[^snorkel] 按约 9 倍年化运行率计，其定价远低于上文那些软件式估值，更接近服务型业务组合所能支撑的水平。**Turing** 则从开发者人力派遣转向为实验室提供编程与推理数据；它于 2025 年 3 月以 $2.2B 估值融资 $111M（媒体报道）。[^tk-snorkel-turing]

<a id="d-ai-data-infrastructure"></a>
### (D) AI 数据基础设施

这一类别起步于存储，如今将自己定位为 AI 工厂的数据层。存储机制见配套的 *Everpure Tech Atlas*；这里的战略问题是：每家公司要向技术栈上层延伸多远。

- **VAST Data** 的存储基于**[分解式全共享（disaggregated shared-everything）](../glossary.md#disaggregated-shared-everything)**（DASE）架构：无状态服务器（"CNode"）通过 NVMe 网络访问全部 NVMe 闪存机柜，使容量与性能可独立扩展。在此基础上，VAST 增加了 **VAST DataBase**（同一系统内的表格存储）、用于事件触发器和函数的 **DataEngine**，以及与 NVIDIA 合作打造、在数据落地时即进行嵌入和建索引的 **InsightEngine**。2025 年，它开始将整个技术栈称为"AI 操作系统"。[^tk-vast-products] 它于 2023 年 12 月以 $9.1B 估值融资 $118M，又于 2026 年 4 月以 $30B 估值融资约 $1B（其中约一半为老股转让），NVIDIA 参与其中。在 F 轮融资的同时，它披露截至 FY2026 末的**承诺 ARR 超过 $500M**、累计订单额超过 $4B，且自由现金流为正（均为公司披露，未经审计）。[^vast-e][^vast-f] GPU 云是其标志性客户；2025 年 11 月，它宣布与 CoreWeave 签订价值 $1.17B 的商业协议（公司披露；未说明期限）。[^tk-vast-cw] 2026 年 2 月，VAST 推出 **CNode-X**——将 GPU 放入其存储集群内的服务器，首先通过 Cisco 和 Supermicro 销售，HPE 和 Lenovo 则在开发各自的 CNode。[^vast-oem] 在 10 月中旬至 2026-12-03 期间，我们未发现 VAST 有新的融资轮或 IPO 申报。[^pf]
- **Hammerspace** 卖的是软件，而不是硬件盒子。其全球数据平台在现有存储孤岛和云之上呈现统一的[全局命名空间（global namespace）](../glossary.md#global-namespace)，并通过标准 Linux [并行 NFS（parallel NFS）](../glossary.md#parallel-nfs)客户端为 GPU 服务器提供数据，因此无需专有客户端。它于 2025 年 4 月完成由 Altimeter 领投的 $100M B 轮融资，公司称估值"超过 $500M"。[^hammerspace-b][^tk-hammerspace-tech]
- **WEKA**（并行文件系统，自 2025 年 6 月起以"NeuralMesh"之名销售）和 **DDN**（面向 HPC 的 EXAScaler、面向 AI 的 Infinia 对象存储）是另外两家非上市专业厂商。2025 年 1 月，Blackstone 以 $5B 估值向 DDN 投资 $300M（公司披露）。[^tk-weka-ddn] 2026 年 7 月，WEKA 推出 NeuralMesh 6 及其首款 WEKA 品牌硬件，面向智能体式和推理工作负载，计划于 2026 年下半年正式发布（公司披露）。[^weka-nm6] 我们未发现 WEKA 在 2026 年有新的定价融资（最近一次估值为 $1.6B，2024 年 5 月），也未发现 Hammerspace 有经确认的新融资。[^pf]
- **NetApp** 于 2025 年发布了分解式全闪存系统（AFX）和"AI Data Engine"，于 2026 年 7 月收购了 GPU 加速数据处理初创公司 DataPelago，并于 2026-11-02 前后完成了对 **PEAK:AIO** 的收购——这是一家致力于横向扩展元数据和并行 NFS 的英国软件定义 AI 存储公司（条款未披露）。[^tk-netapp-afx][^datapelago][^peakaio] 它公布的 Q2 FY2027 收入为 $2.30B，同比增长 35%（GAAP；截至 2026-10-30 的季度），并推出了面向 GPU 密集型 AI 基础设施提供商的 NetApp Novus。[^ntap-q2]
- **Everpure** 推出了 Enterprise Data Cloud（2025 年 6 月），完成了 $125M 的 1touch 收购（2026 年 5 月）并将其更名为 Data Intelligence 重新推出，还发布了 **Data Stream**——该产品采用 NVIDIA AI Data Platform 参考设计，在 FlashBlade 和 NVIDIA GPU 上为 AI 数据管道将数据向量化（2026 年 6 月）。[^edc][^1touch][^everpure-ds] 2026-09-30 发布的一份新闻稿（称于 2026 年 10 月上市）为 Data Intelligence 增加了原生的 **[模型上下文协议（Model Context Protocol）](../glossary.md#model-context-protocol)**（MCP）接口，使智能体和安全工具能够查询实时数据目录，并查看每个数据集的敏感度分类。它还在 FlashBlade 上增加了 **PureKVA**，可将模型的 [KV 缓存（KV cache）](../glossary.md#kv-cache)（即其工作上下文）预置到 GPU 内存中；Everpure 称首个 token 生成时间最多可加快 20 倍（厂商说法）。[^ep-dm]

> **类比：内存厂商进军存内计算。** Samsung 的 HBM-PIM 和 SK hynix 的 AiM 将简单的运算单元放在 DRAM 存储体旁边，因为把数据搬运到处理器所耗费的能量，比运算本身还多。这项技术可行，但普及缓慢：主机厂商（CPU 或 GPU）掌控编程模型，软件必须重写才能利用它。VAST 的 DataEngine 和 InsightEngine，以及 Everpure 的 Data Stream，是[存内计算（compute-in-memory）](../glossary.md#compute-in-memory)的存储版本：在数据所在之处运行嵌入、过滤和触发器。同样的约束依然适用。NVIDIA、Databricks 和 Snowflake 掌控着 AI 编程模型，因此存储侧计算要想成功，必须接入它们的框架（NVIDIA AI Data Platform、OpenSharing、Iceberg），而不是要求开发者采用一套新框架。

<a id="e-enterprise-ai-search-and-context"></a>
### (E) 企业级 AI 搜索与上下文

**Glean** 由 Arvind Jain（Rubrik 联合创始人）于 2019 年创立，通过具备权限感知能力的连接器为企业的 SaaS 应用、文档和聊天内容建立索引，并在其上叠加助手和智能体。它是面向知识工作者的领先独立"上下文层"。它于 2025 年 6 月以 $7.2B 估值融资 $150M（媒体报道），并于 2026 年 5 月称 ARR 约 $300M（公司披露）。[^glean]

<a id="how-it-makes-money"></a>
## 盈利模式

| 类别 | 计价单位 | 毛利率的驱动因素 | 毛利率走向 | 主要价格压力 |
|---|---|---|---|---|
| (A) 向量数据库 | 读/写单元与存储 GB 数（无服务器）；pod 或节点；企业 BYOC 许可 | 索引存放位置（RAM、NVMe 还是对象存储）；多租户装箱效率 | 对象存储原生设计在改善 | pgvector（免费）、S3 Vectors、各数据库内置的向量检索 |
| (B) 面向 AI 的 ETL | 按页或按文档；平台订阅 | 每页的模型推理成本（视觉-语言模型很贵） | 在模型成本下降前承压 | 超大规模云厂商的文档 AI 服务；可原生读取文件的前沿模型 |
| (C) 数据标注 | 按任务或按小时计费，在外包人员报酬之上加价 | 外包人员成本转嫁；专家资源池的利用率 | 偏低，类似服务业 | 实验室自建团队；平台型市场推高专家报酬 |
| (D) AI 数据基础设施 | 按 TB 或按节点的软件许可；订阅；部分一体机收入 | 软件在账单中的占比与硬件转嫁 | 纯软件（Hammerspace）或以许可为主（VAST）时较高 | NVIDIA 参考设计使底层商品化 |
| (E) 企业搜索 | 按用户、按用量或两者结合 | 索引计算及每次查询的 LLM 推理 | 受推理成本挤压 | Microsoft Copilot、Google Gemini Enterprise 以及捆绑在现有套件中的数据平台智能体 |

*图 32.4 — 各类别的单位经济模型（作者根据公开定价页面和公司文件归纳）。只有基础设施类别在规模化后拥有软件式毛利率；数据标注是一门享受软件估值倍数的服务生意。*

**向量数据库：价格压缩的算例。** 假设有 1 亿份文档，切块后以 1,024 维、32 位浮点数进行嵌入。在计入索引开销之前，原始向量即为 100M × 1,024 × 4 字节 ≈ 410 GB（我们的计算）。若以 HNSW 索引的形式放在云实例的 RAM 中，这一规模需要数台大型内存优化服务器全月运行。若以文件形式存放在对象存储上，按 S3 Standard 约 $0.023 每 GB-月的标价计算，同样 410 GB 每月存储费用约 $9，而计算只在查询到来时才付费。[^tk-s3-price] 对象存储原生设计（Pinecone 无服务器、turbopuffer、LanceDB、S3 Vectors）接受更高的尾部延迟——通常为数十毫秒至约 100 毫秒，而非个位数毫秒——以换取低一到两个数量级的存储成本（估算）。[^s3-vectors] 一旦 AWS 把这种权衡作为 S3 的原生功能出售，独立厂商在"便宜、大容量、够用"的检索场景中的价格上限，就会跌到大致与 S3 收费相当的水平。剩下可收费的是：低延迟服务、带过滤条件的检索与[混合检索（hybrid search）](../glossary.md#hybrid-search)质量、大规模多租户能力，以及运维。

**开放核心与闭源无服务器。** 开放核心厂商（Weaviate、Qdrant、Zilliz、Chroma、LanceDB）以低成本赢得采用——开发者直接下载引擎即可——但只有一小部分用户会转化为付费云服务或企业版用户，而且超大规模云厂商也可以托管同一引擎（见[第 38 章](../05-business-and-economics/ch38-open-source-strategy.md)）。闭源无服务器厂商（Pinecone、turbopuffer）可以从每一次查询中获取收入，但在每个新项目上都必须击败一个免费的默认选项（pgvector）。

**数据标注：服务型收入，软件式估值。** 数据标注公司的收入主要是其支付给专家的报酬再加上一部分利润。因此其毛利率看起来像人力派遣公司，而非软件公司。这是根据商业模式作出的推断：Scale、Surge 和 Mercor 均为非上市公司，未公布经审计的毛利率，也没有一家在 2025–26 年的融资中披露过毛利率。收入还高度集中：少数几家前沿实验室贡献了大部分支出，因此失去一家实验室就可能在一个季度内抹去很大一部分收入。其估值逻辑建立在增长之上，以及这样一种主张：数据、工具和评估方面的专业积累会不断复利，形成护城河。

**基础设施：运行在他人硬件上、以许可为主导的软件。** VAST 和 Hammerspace 销售运行在合作伙伴所造服务器上的软件，这使硬件转嫁收入不计入（或很少计入）其收入项，从而支撑软件式毛利率。在位者（Everpure、NetApp）销售带订阅的集成系统。Everpure 在 Q2 FY2027（截至 2026-08-02 的季度）的 GAAP 毛利率为 68.4%，在 Q3 FY2027（截至 2026-11-01 的季度）为 68.0%（非 GAAP 为 69.2%），低于一年前 74.1% 的非 GAAP 毛利率。产品收入（+77%，非 GAAP 产品毛利率 67.3%）的增速超过了订阅服务（+19%，72.6%），因此收入结构向硬件倾斜（我们的解读）。NetApp 在其 10 月季度的非 GAAP 毛利率降至 66.5%。在这两家公司，AI 硬件需求推动收入的增速都快于毛利率。[^everpure-comps][^ep-q3][^ntap-q2]

<a id="financials"></a>
## 财务数据

本章所涉及的非上市公司均未公布经审计的财务报表。现有的只是一系列私募估值和公司披露的年化运行率，通常在融资时一并披露。下面两张图展示了数据集中的内容。

![2022 至 2026 年向量数据库融资轮次柱状图：Zilliz 60M 美元（2022 年），Chroma 18M、Weaviate 50M 与 Pinecone 100M（2023 年），Qdrant 28M（2024 年），LanceDB 30M（2025 年），Qdrant 50M（2026 年）](../../../docs/assets/charts/vector_db_funding.png)

*图 32.5 — 向量数据库的融资规模一直不大，介于 $18M 与 $100M 之间；在数据集中，没有任何一家纯业务公司以高于 Pinecone 2023 年 $750M 的估值完成上调估值的定价融资。图中七轮融资中有一轮（Chroma 2023 年的种子轮）此后以被 Replit 吸收告终。资料来源：`data/private_funding.csv`。*

![数据与 AI 数据公司最新私募估值横向柱状图，VAST Data 以 30B 美元居首，其次为 Scale AI 29B、Mercor 20B、Modal Labs 15.8B 和 ClickHouse 15B 美元，Cyera 为 12B 美元，Glean 为 7.2B 美元](../../../docs/assets/charts/private_marks_latest.png)

*图 32.6 — 剔除 Databricks 后，数据领域最高的四个私募估值中有三个属于 AI 原生公司：VAST Data（基础设施）、Scale AI 和 Mercor（训练数据）。第四个是 Modal（AI 计算，$15.75B，图中四舍五入显示）。部分 2021–2022 年的估值（Fivetran、Collibra、Cockroach Labs）已经过时，而 Eon 的 $7B（2026 年 12 月）是最新估值，为公司披露。资料来源：`data/private_funding.csv`。*

**解读这些估值。**

- **VAST Data，$30B（2026 年 4 月，公司披露）。** 在这轮 $1B 的融资中，约一半是现有股东的老股转让，因此真正进入公司的新资金约为 $500M。[^vast-f] 与完全由新股构成的融资相比，以标题价格进行的[老股转让（secondary sale）](../glossary.md#secondary-sale)对一级市场需求的说明力更弱。VAST 在本轮融资时自己给出的规模指标是承诺 ARR 超过 $500M（公司披露）。据此，该估值最高约为承诺 ARR 的 60 倍（我们的计算），而承诺 ARR 是一个合同指标，并非已确认收入。[^vast-f] 作为参照，2026-12-02 时 Everpure 的市值约为 $37.2B（低于 2026-10-01 的约 $43.8B），FY2027 收入指引为 $5.20–5.21B，按数据集的财年指引口径计算，EV/未来 12 个月收入约 7.0 倍。[^everpure-comps] 按标题数字计算，私募市场如今给 VAST 的估值约为 Everpure 公开市值的五分之四。但两者口径不同：VAST 的数字是部分由老股转让决定的优先股投后估值，Everpure 的则是交易中的普通股价值，且只有 Everpure 的收入经过审计。
- **Mercor，$20B（2026 年 11 月，公司披露）。** 该估值在约 13 个月内翻倍，但并未附带任何收入数字。Mercor 没有说明 $20B 是投前还是投后估值，且本轮部分资金用于员工股份要约收购。[^mercor-d] 应将其视为实验室仍愿为专家数据支付高价的证据，而非一个有定价依据的倍数。
- **Modal Labs，$15.75B（2026 年 10 月，媒体报道的投后估值）。** Modal 销售的是无服务器 GPU 计算、推理和沙箱，而非数据，但它是披露了年化运行率的 AI 基础设施可比公司中最清晰的一家。它称年化运行率已超过 $1B，高于 2026 年 5 月的约 $300M（公司披露），据此本轮估值约为年化运行率的 16 倍（我们的计算），仅为 VAST 基于承诺 ARR 倍数的四分之一。[^modal-d]
- **Scale AI，隐含估值约 $29B（2025 年 6 月，媒体报道）。** Meta 的价格针对的是一笔无投票权的少数股权投资，同时还"买下"了一位 CEO。对于此后流失客户的剩余业务而言，这并不是一个干净的公平交易估值。[^meta-scale][^tk-scale-after]
- **Glean，$7.2B（2025 年 6 月，媒体报道）。** 以 2026 年 5 月公司披露的约 $300M ARR 计算，2025 年 6 月的估值约为当前 ARR 的 24 倍（我们的计算，估算），若增长得以保持，这很可能低于 2026 年新一轮融资的定价。[^glean]
- **Pinecone，$750M（2023 年 4 月，媒体报道）。** 此后三年多没有任何定价融资，而这段时间该类别的价格持续压缩。若以低于最近一轮优先股价格出售，[清算优先权（liquidation preference）](../glossary.md#liquidation-preference)的层级将排在普通股股东和员工之前。[^pinecone-b]
- **Hammerspace，">$500M"（2025 年 4 月，公司披露）。** 这是一个下限，而非精确的投后估值。[^hammerspace-b]
- **LangChain，$3B（2026 年 11 月，公司披露）。** 这家开发了 LangSmith 的智能体框架公司完成了由 CapitalG 领投的 $300M C 轮融资，新投资者包括 MongoDB Ventures 和 Salesforce Ventures。LangChain 称有超过 7,000 家组织使用 LangSmith，但未披露 ARR。[^langchain-c] 数据库厂商和应用厂商都在投资编排层——正是这一层决定智能体去查询哪个存储。

**2026 年秋季的重新估值，并列对比。** 2026 年 10 月至 11 月中旬，三家 AI 基础设施公司的估值大幅重估，而向量数据库公司群体则完全没有定价融资。

| 公司 | 所处层级 | 此前估值（日期） | 新估值（日期，口径） | 增幅 | 披露的规模指标（口径） |
|---|---|---|---|---|---|
| Modal Labs | AI 计算与推理 | $4.65B（2026 年 5 月） | $15.75B（2026 年 10 月，媒体报道的投后估值） | 约 5 个月内约 3.4 倍 | 年化运行率 >$1B（公司披露） |
| Mercor | 专家训练数据 | $10B（2025 年 10 月） | $20B（2026 年 11 月，公司披露） | 约 13 个月内约 2.0 倍 | 未披露 |
| LangChain | 智能体框架与 LLMOps | $1.25B（2025 年 10 月） | $3B（2026 年 11 月，公司披露） | 约 13 个月内约 2.4 倍 | LangSmith 组织用户 >7,000 家（公司披露） |
| Cyera（作为对照，见[第 33 章](ch33-governance-catalog-security-companies.md)） | 数据安全 | $12B（2026 年 6 月） | "超过 $12B"（2026 年 9 月扩展融资，公司披露） | 持平 | 未披露 |
| Pinecone（作为对照） | 向量数据库 | $750M（2023 年 4 月） | 此后无定价融资 | 不适用 | 10,000 多家客户（公司披露） |

*图 32.7 — 2026 年 10–11 月的重新估值。资金流向了随智能体使用量一同增长的层级——计算、专家数据和智能体编排，而位于中间的检索存储没有重新定价。增幅为我们根据所示估值计算得出。资料来源：`data/private_funding.csv`。[^modal-d][^mercor-d][^langchain-c][^pinecone-2026][^pf]*

<a id="customers-and-go-to-market"></a>
## 客户与市场进入

**向量数据库**采用自下而上的销售方式。开发者从免费层或开源版本起步，项目进入生产，之后由平台团队谈判企业合同或 BYOC 部署。云市场很重要，因为客户可以借此消耗承诺的云消费额度。这种模式的弱点在于：同一位开发者也可以直接使用技术栈中已有的 pgvector 或 MongoDB Atlas Vector Search 起步，而且很多人确实如此；MongoDB 收购 Voyage AI，正是为了让其内置选项变得"够用"。[^voyage]

**面向 AI 的 ETL 厂商**面对两类买家：调用解析 API 的 AI 应用初创公司（量大、对价格敏感），以及需要受治理数据管道的企业数据团队（量小、价格较高）。第二类买家越来越多地在 Snowflake（Openflow、Document AI）或 Databricks 内部获得这一能力，因此独立厂商只有在难处理文档上的准确率明显更好时才能胜出。[^datavolo]

**数据标注公司**的严肃买家或许只有十家左右：前沿实验室、超大规模云厂商，以及少数大型企业和政府。合同金额大、以项目为基础，且可以迅速取消。信任就是产品：实验室会把尚未发布的模型输出和评估计划交给这些供应商，因此一旦出现被感知到的利益冲突（例如竞争对手持股 49%），这就是一个商业事件，而不仅仅是公司治理问题。[^tk-scale-after]

**AI 数据基础设施**采用自上而下的方式，销往 AI 工厂、GPU 云、国家实验室和大型企业，通常与 NVIDIA 的参考设计一同出现。获得 NVIDIA 计划的认证、进入 GPU 云的建设方案，是主要渠道。VAST 也通过服务器 OEM 合作伙伴销售：Cisco 和 Supermicro 在 2026 年率先销售其 CNode-X GPU 服务器，HPE 和 Lenovo 则在开发各自的 CNode。[^vast-oem]Databricks 在首发合作伙伴 Everpure、MinIO 和 Qumulo 之后，将 VAST Data 列为即将加入其 Storage Ecosystem 的存储厂商之一。[^storage-eco]

**Glean** 自上而下地向 CIO 销售，采用按用量计费，或"每活跃用户固定费用加用量"的混合方案，与 Microsoft Copilot 和 Google 的企业智能体争夺同一预算科目。[^glean]

<a id="ma-and-investments"></a>
## 并购与投资

| 日期 | 收购方 / 投资方 | 标的 | 金额（口径） | 交易逻辑 | 结果 |
|---|---|---|---|---|---|
| 2024-03 | Databricks | Lilac | 未披露 | 为生成式 AI 整理非结构化文本 | 团队并入 Mosaic AI[^lilac] |
| 2024-06 | OpenAI | Rockset | 未披露 | 面向检索的实时索引 | 对外服务关停（客户于 2024 年末前迁出）[^rockset] |
| 2024-11 | Snowflake | Datavolo | 未披露 | 多模态数据摄取（NiFi） | 成为 Snowflake Openflow[^datavolo] |
| 2025-02 | MongoDB | Voyage AI | $220M（已披露） | 在 Atlas 内提供嵌入与重排序模型 | 集成进 Atlas Vector Search[^voyage] |
| 2025-02 | IBM | DataStax | 未披露 | 为 watsonx 引入 Astra DB 向量/NoSQL 能力及 Langflow | 2025-05-28 完成交割[^datastax] |
| 2025-03 | CoreWeave | Weights & Biases | 约 $1.7B（媒体报道） | GPU 云增加机器学习开发者层 | 2025-05-05 完成交割[^cw-wb] |
| 2025-03 | NVIDIA | Gretel | 未披露（九位数，媒体报道） | 合成训练数据 | 约 80 名员工加入 NVIDIA[^gretel] |
| 2025-06 | Meta | Scale AI（49%，无投票权） | 约 $14.3B（媒体报道） | 为 Meta 超级智能实验室获取人才与数据产能 | CEO 转投 Meta；客户缩减合作[^meta-scale] |
| 2025-08 | Databricks | Tecton（资产） | 未披露 | 面向智能体的实时特征服务 | 资产收购[^tecton] |
| 2026-02 | Everpure | 1touch | $125M（已披露现金对价） | 数据发现、数据分类与语义上下文 | 2026-05-07 完成交割；现为 Data Intelligence[^1touch] |
| 2026-06 | NVIDIA | Kumo AI | 约 $400M（媒体报道） | 直接在业务数据表上进行预测的关系型基础模型 | 已完成交割[^kumo] |
| 2026-07 | NetApp | DataPelago | 未披露 | 在存储层进行 GPU 加速的数据处理 | 以子公司形式运营[^datapelago] |
| 2026-07 | Nscale | Anyscale | $1.65B，以 Nscale 股权支付（Nscale 的 S-1 中披露） | GPU 云增加 Ray 计算层 | 待完成；交割与 Nscale 的 IPO 挂钩（2026-11-12 提交 S-1/A）[^anyscale] |
| 2026-09 | NetApp | PEAK:AIO | 未披露 | 面向 GPU 集群的横向扩展元数据与并行 NFS 命名空间 | 约 2026-11-02 完成[^peakaio] |
| 2026-10 | Replit | Chroma | 未披露 | 将 ChromaDB 作为 Replit 企业智能体的"上下文层" | 2026-10-23 宣布；Chroma Cloud 读取于 2026-12-22 终止；开源项目延续[^chroma-replit] |

*图 32.8 — 2024–2026 年 AI 数据领域交易。买方包括数据平台、数据库厂商、GPU 云、芯片厂商、存储厂商，以及首次出现的应用平台（Replit）。尚无任何纯向量数据库公司被超大规模云厂商收购。资料来源：`data/ma_deals.csv`。*

有四个规律值得注意。第一，**GPU 云正在收购其上方的软件层**（CoreWeave–W&B、Nscale–Anyscale），其逻辑与晶圆代工厂增加设计服务相同。第二，**数据库与数据平台厂商收购的是检索和数据摄取环节**，而非独立的向量数据库：对它们而言，嵌入模型（Voyage）和数据管道（Datavolo）比再多一个索引更有价值。第三，**存储厂商收购的是元数据与数据处理软件**，价格在数亿美元的低端区间或更低（1touch 为 $125M；DataPelago 和 PEAK:AIO 未披露），而非 $1B 以上的平台。[^1touch][^datapelago][^peakaio] 作为参照，1touch 的 $125M 约为 2026-12-02 时 Everpure 约 $37.2B 市值的 0.3%（我们的计算）：这是一笔能力补强型的小规模收购，而非押上公司命运的举动；公开记录中也没有任何信息能比这更多地说明 Everpure 的意图。[^everpure-comps] 第四，**向量数据库的退出看起来更像是被吸收**。第一笔退出——Chroma——以未披露的价格并入一家应用平台，且买方关闭了托管服务。这一群体中的创始人和优先股股东应预期同样的结果：以团队加引擎为对象的交易，而非按收入倍数定价。[^chroma-replit]

> **类比：晶圆代工客户入股关键供应商。** 2012 年，Intel、TSMC 和 Samsung 购入 ASML 的少数股权，为 EUV 研发提供资金。ASML 保持了中立，价值也随之提升，原因有二：这些持股有上限且是被动的，而且没有任何客户能替代 ASML 的设备。[^tk-asml] Meta–Scale 交易在这两项检验上都不合格。持股比例达 49%，创始人转投投资方，而且数据标注是可替代的：Surge、Mercor 和实验室内部团队都能承接这些工作。在集中市场中，供应商只有在自身不可替代、且投资方明显保持被动时，才能安全地接受战略股权投资。

<a id="competitive-position"></a>
## 竞争地位

| 公司 | 类别 | 成立 | 最近一轮融资 / 估值（日期，口径） | 模式 | 是否开源？ | 差异化 | 被吸收风险 |
|---|---|---|---|---|---|---|---|
| Pinecone | A | 2019 | $100M B 轮，估值 $750M（2023 年 4 月，媒体报道） | 闭源无服务器 SaaS 加 BYOC；Nexus"知识引擎" | 否（pg_pinecone 扩展为开源） | 先发者；规模化的托管无服务器服务 | 高 |
| Weaviate | A | 2019 | $50M B 轮（2023 年 4 月，估值未披露） | 开放核心 + 云 | 是（BSD-3） | 混合检索、模块化、BYOC | 高 |
| Qdrant | A | 2021 | $50M B 轮（2026 年 3 月，未披露） | 开放核心 + 云 | 是（Apache 2.0） | Rust 引擎；过滤与量化；边缘部署 | 中–高 |
| Zilliz / Milvus | A | 2017 | $60M B 轮扩展融资（2022 年，未披露） | 开放核心 + 云 | 是（Apache 2.0，LF AI & Data） | 十亿级分布式引擎；GPU 索引 | 中–高 |
| Chroma | A | 2022 | $18M 种子轮（2023 年 4 月，媒体报道）；正加入 Replit（2026 年 10 月，未披露） | 开源；托管云正在关停 | 是（Apache 2.0） | 原型开发的开发者默认选择 | 已成现实：被应用平台吸收 |
| LanceDB | A | 2022 | $30M A 轮（2025 年 6 月，未披露） | 开源 + 云 | 是（Apache 2.0） | 面向对象存储上多模态数据的 Lance 格式 | 中 |
| turbopuffer | A | 2023 | 金额未披露的一轮融资（2025 年 12 月；Lachy Groom、Thrive Capital；媒体报道） | 闭源无服务器 | 否 | 以对象存储为先的成本结构 | 中 |
| Unstructured | B | 2022 | $40M B 轮（2024 年 3 月，估算约 $230M） | 开放核心 + 无服务器 API | 是（库） | 连接器与文档切分的覆盖广度 | 高 |
| Reducto | B | 2023 | $75M B 轮（2025 年 10 月，未披露） | 按页计费 API | 否 | 复杂版式上的准确率 | 中–高 |
| LlamaIndex | B | 2022 | $19M A 轮（2025 年 3 月，Norwest 领投，估值未披露） | 开源框架 + LlamaCloud | 是（框架） | 在 RAG/智能体领域的开发者心智份额 | 高 |
| Scale AI | C | 2016 | 隐含估值约 $29B（2025 年 6 月，媒体报道） | 数据服务 + 政府业务 | 否 | 规模、工具链、国防业务 | 中（实验室自建） |
| Surge AI | C | 2020 | 洽谈估值最高 $25B（2025 年 7 月，媒体报道） | 专家数据服务 | 否 | 在实验室中的质量口碑 | 中 |
| Mercor | C | 2023 | $750M D 轮，估值 $20B（2026 年 11 月，公司披露） | 专家平台型市场 | 否 | 专家招募引擎 | 中 |
| VAST Data | D | 2016 | 约 $1B F 轮，估值 $30B（2026 年 4 月，公司披露） | 软件许可 + 订阅 | 否 | DASE 加数据库与 AI 引擎 | 低–中 |
| Hammerspace | D | 2018 | $100M B 轮，>$500M（2025 年 4 月，公司披露） | 软件许可 | 使用标准 Linux NFS 客户端 | 覆盖现有存储的全局命名空间 | 中 |
| Glean | E | 2019 | $150M F 轮，估值 $7.2B（2025 年 6 月，媒体报道） | 按用量或混合计费 SaaS | 否 | 覆盖各类 SaaS 的权限感知连接器 | 中–高 |

*图 32.9 — 16 家 AI 原生数据公司的分组比较。成立年份和许可证信息来自公司资料，未逐项重新打开；被吸收风险为作者判断，Chroma 除外——它的被吸收已经发生。融资数据：`data/private_funding.csv`。[^pf][^tk-origins][^chroma-replit][^turbopuffer-25][^mercor-d][^pinecone-2026]*

```mermaid
quadrantChart
    title 被吸收风险与差异化（作者判断）
    x-axis 低差异化 --> 高差异化
    y-axis 低被吸收风险 --> 高被吸收风险
    quadrant-1 有差异化但暴露于风险
    quadrant-2 功能面临被吸收
    quadrant-3 小众但安全
    quadrant-4 持久型平台
    Pinecone: [0.45, 0.80]
    Weaviate: [0.38, 0.72]
    Qdrant: [0.50, 0.62]
    Zilliz: [0.48, 0.66]
    Chroma: [0.30, 0.78]
    LanceDB: [0.66, 0.45]
    turbopuffer: [0.60, 0.55]
    Unstructured: [0.34, 0.82]
    Reducto: [0.58, 0.62]
    Scale AI: [0.55, 0.58]
    Surge AI: [0.72, 0.40]
    VAST Data: [0.82, 0.30]
    Hammerspace: [0.66, 0.42]
    Glean: [0.62, 0.70]
```

*图 32.10 — 定位图（作者判断，并非实测数据）。大多数中间层纯业务公司落在"功能面临被吸收"象限；只有拥有深厚工程积累的基础设施公司，以及具备质量品牌的专家数据供应商，才偏向"持久型"一侧。Chroma 的位置为交易前的定位；它在 2026 年 10 月转投 Replit，是左上象限情形首次成为现实的案例。*

**各类别中谁在胜出。**

- **(A) 向量数据库：** 胜出的是这项*能力*，输掉的是这个*类别*。可能的幸存者包括：具备结构性成本优势的引擎（turbopuffer、LanceDB 等对象存储原生设计）、十亿级规模下的开源标准（Milvus），以及最终被纳入更大平台的某个托管服务。Chroma 交易增加了一类买家：希望把检索作为内置记忆的应用与智能体平台。幸存者自身的动作也指向同一方向。Pinecone 如今销售一款"知识引擎"，并推出了 Postgres 扩展，这是试图位于 pgvector 之上，而不是与其正面竞争。[^chroma-replit][^pinecone-2026] 可能的收购方：数据库厂商（MongoDB 收购 Voyage AI、IBM 收购 DataStax，均已在这一领域出手）、数据平台、智能体与应用平台、可观测性与搜索厂商，以及寻求"闪存上的向量"故事的存储厂商。
- **(B) 面向 AI 的 ETL：** 准确率领先者（Reducto）当下正在赢得企业订单。长期风险在于解析变成模型自带的能力。可能的收购方：Snowflake 和 Databricks（二者都在收购数据摄取能力）、Fivetran–dbt、超大规模云厂商，以及增加"AI 就绪数据"管道的存储厂商。
- **(C) 数据标注：** 质量和中立性正在胜出。Surge 和 Mercor 从 Scale 丧失中立性中获益，而 Mercor 在 2026 年 11 月的 $20B 融资为这一转变给出了一个定价估值。[^mercor-d] 实验室整体收购标注公司的可能性不大，因为那会重现 Scale 的利益冲突；少数股权投资和人才收购（acquihire）的可能性更大。
- **(D) AI 数据基础设施：** VAST 正在赢得 GPU 云细分市场和估值竞赛。其规模使 IPO 比出售更可能成为退出路径。Hammerspace 和 WEKA 是存储 OEM 或服务器厂商可能的收购标的。
- **(E) Glean：** 在独立厂商中胜出，但大型套件厂商（Microsoft、Google、Salesforce、ServiceNow）和数据平台（Snowflake CoWork、Databricks Genie One）都在向同一位 CIO 推销"企业上下文"的故事。合乎逻辑的收购方是应用套件厂商；目前尚无相关报道。

<a id="why-its-winning--bull-case"></a>
## 制胜原因 / 看多逻辑

1. **稀缺的投入品变成了数据，而非模型。** 随着模型质量趋同，优势转向专有数据及其准备和检索。这里的每个类别都在出售其中的一部分，而企业的 AI 预算仍在增长。
2. **基础设施规模是真实的。** VAST 在约 28 个月内（2023 年 12 月至 2026 年 4 月）从 $9.1B 跃升至 $30B，且有 NVIDIA 参与，表明 GPU 买家愿意为能让加速器保持忙碌的数据平台买单。[^vast-e][^vast-f] 存储起家的平台拥有数据字节本身，这是上层最难复制的东西。
3. **专家数据是一个增长中而非萎缩中的市场。** 推理模型和智能体需要无法靠抓取获得的专家示范与评估。对 Surge 的竞价、Mercor 的 $20B 融资以及 Meta 为 Scale 支付的价格，都意味着实验室将其视为多年期支出。[^surge-bbg][^mercor-d][^meta-scale]
4. **对象存储原生的检索可以在成本上胜出。** 如果向量检索变成一个存储成本问题，那么构建在对象存储上的设计就能以更低价格击败基于 RAM 的在位者，并可在任何提供 S3 API 的地方运行，包括本地闪存。
5. **收购方活跃且资金充裕。** 自 2024 年以来，数据库厂商、数据平台、GPU 云和存储厂商都曾为 AI 数据能力付费，这为退出价值提供了支撑，即便对那些无法独立生存的公司也是如此。

<a id="risks--bear-case-and-open-questions"></a>
## 风险 / 看空逻辑与待解问题

1. **被吸收。** 向量检索已进入 S3、Postgres、MongoDB 和每一个数据平台；解析已进入 Snowflake、Databricks 和各超大规模云厂商；企业搜索已进入 Microsoft 365 和 Google Workspace。独立厂商每年都必须在成本或质量上明显更胜一筹。[^s3-vectors][^voyage][^datavolo]
2. **过时的优先股估值。** Pinecone（$750M，2023 年）、Weaviate 和 Zilliz 已多年未完成上调估值的定价融资。若以低于最近一轮优先股价格退出，留给普通股股东的所剩无几。[^pinecone-b]
3. **数据标注领域的客户集中度与中立性。** 少数几家实验室购买了大部分专家数据，而且实验室可以自建团队。Scale 的经历表明，一笔股权交易就可能在一夜之间改变市场份额。[^tk-scale-after]
4. **NVIDIA 作为标准制定者。** NVIDIA AI Data Platform 参考设计给了每家存储厂商同一份蓝图。这有助于采用，却削弱了差异化；而 NVIDIA 自身的投资（VAST）和收购（Gretel、Run:ai）表明，它可以挑选赢家。[^vast-f][^gretel][^nvidia-aidp]
5. **年化运行率不透明。** 现有的少量收入数字，都是在融资前后公司披露或媒体报道的年化运行率。Mercor 的 $20B 融资则完全没有附带此类数字。
6. **客户面临的托管服务风险。** Chroma Cloud 的客户只有 30 天时间停止写入、60 天时间迁移读取。厂商的退出可能变成买方的服务中断。企业买家将在与其余独立厂商的合同中为这一风险定价，手段包括数据导出权、第三方托管（escrow）和 BYOC。[^chroma-replit]
7. **待解问题。** Pinecone 会出售吗？卖给谁？截至 2026-12-03，我们未发现出售或新的定价融资，只有产品层面的动作（Nexus、BYOC、pg_pinecone）。VAST 会申请 IPO 吗？其毛利率在审计之下会是什么样子？Scale 能否在 2026 年 8 月上任的 CEO Francis deSouza 带领下企稳？前沿模型会否在两年内让文档解析沦为商品？[^pinecone-2026][^scale-ceo]

<a id="relevance-to-everpure"></a>
## 与 Everpure 的相关性

> **存储桥接。** VAST、Hammerspace、WEKA、DDN、NetApp 和 Everpure 服务的是同一批 AI 工厂。它们在存储架构上的差异（DASE、并行 NFS、并行文件系统、统一文件与对象存储）见配套的 *Everpure Tech Atlas*。本章仅将其视为向数据层延伸的起点。

**基于公开信息对可比公司进行中立比较。**

| 维度 | VAST Data | Hammerspace | NetApp | Everpure |
|---|---|---|---|---|
| 起点 | 软件定义的全闪存（DASE） | 在他人存储之上进行数据编排 | 统一存储（ONTAP） | 闪存阵列与订阅（Evergreen） |
| 向上延伸的举措 | DataBase、DataEngine、InsightEngine、"AI 操作系统"；CNode-X GPU 服务器（2026 年） | 全局命名空间、面向 GPU 的数据放置 | AFX、AI Data Engine；收购 DataPelago 和 PEAK:AIO；Novus | Enterprise Data Cloud；1touch → Data Intelligence（MCP 接口，2026 年 10 月）；Data Stream；PureKVA |
| 自建还是收购 | 以自建为主 | 自建 | 自建加多项收购（2026 年） | 自建加收购（2026 年） |
| 能否跨第三方存储工作？ | 主要限于自有平台 | 能，这是设计初衷 | 主要限于自有平台 | Data Intelligence：能，包括第三方存储 |
| 与 NVIDIA 的协同 | 投资方兼合作伙伴 | 合作伙伴 | AI Data Platform 合作伙伴 | Data Stream 基于 NVIDIA AI Data Platform |
| 数据平台合作伙伴 | 被列为即将加入 Databricks Storage Ecosystem | — | 被列为即将加入 Databricks Storage Ecosystem | Databricks Storage Ecosystem 首发合作伙伴 |
| 最新规模指标（口径） | 承诺 ARR >$500M（公司披露，2026 年 4 月） | 未披露 | Q2 FY2027 收入 $2.30B，+35%（GAAP） | Q3 FY2027 收入 $1.46B，+51%（GAAP） |

*图 32.11 — 存储起家、向技术栈上层延伸的公司（仅基于公开信息）。资料来源：本章脚注。[^tk-vast-products][^vast-oem][^tk-hammerspace-tech][^tk-netapp-afx][^datapelago][^peakaio][^ntap-q2][^everpure-ds][^1touch][^ep-dm][^ep-q3][^storage-eco]*

战略上的差别在于范围。VAST 试图*成为* AI 数据平台本身，拥有自己的数据库和函数引擎，这使它与 Databricks 和 Snowflake 形成部分竞争。Everpure 迄今的公开举措着眼于*理解和准备*数据（数据发现、数据分类、向量化），同时与数据平台（Databricks Storage Ecosystem）和 NVIDIA 合作。在一个方面，Hammerspace 与 Everpure 的 Data Intelligence 最为接近：二者都主张在客户已有的存储之上创造价值。[^everpure-ds][^storage-eco]

**从数据层角度看，Everpure 2026 年秋季的披露补充了什么。** 三项公开事实让这一比较更加清晰。

- *这一业务板块现在有了名字。* 在 2026-09-23 的金融分析师会议上，Everpure 将其业务归入四个增长方向。与本章相关的是 **Modern Data Software**：Data Intelligence、Data Stream、Portworx、Resilience 和 Cloud。其他新增长方向是面向新兴云（neocloud）和 AI 原生企业的 FlashBlade//EXA（Everpure 将其标为"Scale AI"，与 Scale AI 公司无关），以及面向超大规模云厂商的 DirectFlash。Everpure 的目标是到 FY2030 时三个新增长方向贡献约 20% 的收入（公司披露）。它给出了初步的 FY2028 展望（FY2028 ≈ 2027 年 2 月–2028 年 1 月）：收入 $7.0–7.3B，非 GAAP 营业利润 $1.7–1.9B；这是初步展望，而非正式指引。[^ep-fam]
- *核心业务的增长足以为其提供资金。* Q3 FY2027 收入为 $1,459.8M，同比增长 51%（GAAP），其中产品收入增长 77%，订阅 ARR 为 $2.2B（+20%，公司披露）。Everpure 第三次上调 FY2027 收入指引，至 $5.20–5.21B，并将非 GAAP 营业利润指引上调至 $1.08–1.09B。新闻稿中有一节"Advancing Data Primacy"，提及 Data Intelligence 和 PureKVA，但未单独披露数据软件收入。唯一与 1touch 相关的数字，是九个月现金流量表中 $125.3M 的收购现金支出。[^ep-q3]
- *接口采用的是标准接口。* Data Intelligence 通过 MCP——智能体平台已在使用的协议——开放数据目录和敏感度标签。PureKVA 瞄准的是推理上下文层，而非数据库。两者都符合上文存内计算类比中所述的"接入他人框架"这一约束，而不是 VAST 那条"采用我们的引擎"的路径。[^ep-dm]

> **存储桥接。** PureKVA 以及其他 AI 存储厂商类似的 [KV 缓存卸载（KV-cache offload）](../glossary.md#kv-cache-offload)功能，争夺的是同一个新层级：溢出 GPU 内存的模型上下文。这一层级的经济性（HBM、DRAM 与闪存的比较）属于配套的 *Everpure Tech Atlas* 的范畴。就本章而言，要点在于 KV 缓存正在成为一个数据管理对象，有其自身的放置、复用和治理问题。[^ep-dm]

**基于公开信息，战略团队可能评估的选项：**

| 选项 | 含义 | 为何可能重要 | 注意事项 |
|---|---|---|---|
| 闪存上的向量合作 | 在 FlashBlade 对象存储上认证对象存储原生引擎（LanceDB、turbopuffer 式设计、运行在 S3 上的 Milvus） | 检索成本正在变成存储成本问题；本地部署和主权 RAG 需要一个高速的 S3 目标 | 合作伙伴可能更偏好超大规模云厂商的 S3；需管理与 Data Stream 的重叠 |
| 在解析或检索领域进行补强收购 | 收购一支文档解析或向量引擎团队，以加强 Data Stream | 小规模交易（1touch 量级）符合既有模式；这些能力与 Data Intelligence 相邻 | 被吸收风险高；买下的是平台免费赠送的功能 |
| 保持中立数据层定位 | 深化与 Databricks、Snowflake 和 NVIDIA 的集成，而不是自建数据库 | 避免 VAST 与数据平台之间的渠道冲突 | 将技术栈上层的价值获取让给合作伙伴 |
| 上下文层连接器 | 推动 Data Intelligence 的 MCP 接口（2026 年 10 月）被企业搜索和智能体平台采用（Glean 类、LangChain 类框架、Replit 等应用平台） | 数据分类与权限正是上下文层所需要的；MCP 降低了集成成本 | 平台可能自建数据发现能力；MCP 本身仍在变化 |
| 推理上下文层 | 将 PureKVA 式的 KV 缓存预置能力与推理技术栈和 GPU 云结合起来定位 | 智能体工作负载成倍增加上下文复用；这一层级是新的，尚无主导者 | 与 GPU 云和 NVIDIA 原生设计竞争；厂商的性能说法需要独立测试验证 |
| 跟踪非上市可比公司 | 跟踪 VAST、Hammerspace 和 WEKA 的估值及任何 IPO 申报文件；关注 Chroma 这类退出，以低价获取团队 | VAST 的 S-1 将首次提供"从存储到 AI 平台"模式的经审计视角 | 估值为私募估值，部分来自老股转让，且为公司披露 |

*图 32.12 — 选项框架（仅基于公开信息；并非对 Everpure 计划的陈述）。*

数据引力见[第 24 章](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md)，更广泛的"存储向技术栈上层延伸"模式见[第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)。

<a id="conversation-playbook"></a>
## 对话手册

**向这些公司的高管或产品经理提出的三个问题**

1. *问向量数据库厂商：* "在客户技术栈中已有 pgvector 或 S3 Vectors 的情况下，你们能赢下多大比例的新工作负载？依据的是什么标准？" *好的回答*会指出一个可衡量的优势（在给定延迟下每百万向量的成本、带过滤条件的召回率数据、租户数量），并坦承在哪些场景下内置选项已经够用。
2. *问数据标注厂商：* "前三大客户贡献了多大比例的收入？面对彼此竞争的各家实验室，你们如何证明自己的中立性？" *好的回答*会给出集中度区间，并说明数据隔离控制措施和股权结构，而不只是一句"我们是独立的"。
3. *问 VAST、Hammerspace 或其他存储同行：* "你们的哪些数据服务运行在 NVIDIA 参考设计之内，哪些要求开发者采用你们自己的 API？" *好的回答*会区分标准接口（S3、NFS、Iceberg、NIM）与专有接口，并说明哪些客户在生产环境中使用后者。

**向工程师或合作伙伴提出的三个问题**

1. "索引存放在哪里：RAM、本地 NVMe 还是对象存储？在 10 亿向量规模、带元数据过滤条件时，p99 延迟是多少？" *好的回答：* 明确的分层方案，以及附带测试条件的真实数据。
2. "你们如何解析一份带嵌套表格的扫描版多栏 PDF？又如何衡量解析准确率？" *好的回答：* 一个有名称的基准测试或内部评估集，以及失败案例。
3. "如果客户的文档存放在本地对象存储上，你们的管道能否就地读取？权限又如何一路传递到检索环节？" *好的回答：* 兼容 S3 的访问路径加上权限传递，而不是"先复制到我们的云上"。

**好的回答听起来是什么样的。** 它们会量化每个存储向量或每页的成本，区分标价与实际成交价，并坦率说明哪些功能平台如今已免费提供。在数据标注领域，它们谈的是专家质量和客户集中度，而不是人员规模。

**不要这样说**

- "向量数据库是一个庞大的独立市场。" *这项能力无处不在；独立厂商的融资规模很小，并且面临 S3 Vectors 和 pgvector 的竞争。*
- "Meta 收购了 Scale AI。" *Meta 买的是 49% 的无投票权股份；Scale 仍是一家独立公司。*
- "VAST 是一家估值 $30B 的存储公司。" *VAST 将自己定位为 AI 数据平台，而且这轮 $30B 估值融资中约一半是老股转让。*
- "Glean 目前的估值是 $7.2B。" *那是 2025 年 6 月的估值；此后 ARR 已有增长（公司披露）。*
- "RAG 意味着你需要一个向量数据库。" *许多 RAG 系统使用现有数据库或搜索引擎中的混合检索。*
- "Everpure 与 VAST 采取同样的战略竞争。" *两者的公开举措不同：Everpure 侧重数据智能以及与数据平台合作；VAST 则在构建自己的数据库和引擎层。*
- "Mercor 是一家估值 $10B 的公司。" *那是 2025 年 10 月的估值；它在 2026 年 11 月宣布了一轮 $20B 估值的融资（公司披露，未披露收入）。*
- "Chroma 被收购了，所以 Chroma Cloud 是一个安全的生产环境选择。" *恰恰相反：Replit 正在关停 Chroma Cloud（读取于 2026-12-22 终止）；只有自托管的 ChromaDB 会延续下去。*
- "Everpure 的'Scale AI'增长方向意味着持有 Scale AI 的股份。" *这是 Everpure 对向新兴云和 AI 原生企业销售 FlashBlade//EXA 的业务标签，与该公司毫无关联。*

<a id="key-terms"></a>
## 关键术语

- [向量数据库（Vector database）](../glossary.md#vector-database) — 专为存储嵌入并大规模响应相似度查询而构建的数据库。
- [近似最近邻（Approximate nearest neighbor）](../glossary.md#approximate-nearest-neighbor) — 以少量召回率换取大幅速度提升的相似度检索。
- [嵌入（Embedding）](../glossary.md#embedding) — 由模型生成、表示语义的数值向量。
- [向量索引（Vector index）](../glossary.md#vector-index) — 让相似度检索变快的数据结构（HNSW、IVF、DiskANN）。
- [混合检索（Hybrid search）](../glossary.md#hybrid-search) — 在同一个排序结果中结合关键词匹配与向量相似度。
- [检索增强生成（Retrieval-augmented generation）](../glossary.md#retrieval-augmented-generation) — 在查询时获取相关内容并将其加入模型提示词。
- [功能吸收（Feature absorption）](../glossary.md#feature-absorption) — 独立产品的核心功能变成更大平台的捆绑功能。
- [开放核心（Open core）](../glossary.md#open-core) — 免费的开源引擎，加上付费的云服务或企业级功能。
- [自带云（Bring your own cloud）](../glossary.md#bring-your-own-cloud) — 部署在客户自有云账户内、由厂商托管的服务。
- [Lance](../glossary.md#lance) — LanceDB 面向多模态和向量 AI 数据的开放列式格式。
- [文档解析（Document parsing）](../glossary.md#document-parsing) — 将 PDF、幻灯片和扫描件转换为结构化的文本、表格和版式。
- [人类反馈强化学习（Reinforcement learning from human feedback）](../glossary.md#reinforcement-learning-from-human-feedback) — 依据人类偏好判断训练模型。
- [专家数据（Expert data）](../glossary.md#expert-data) — 由领域专家撰写或评判的训练与评估数据。
- [分解式全共享（Disaggregated shared-everything）](../glossary.md#disaggregated-shared-everything) — VAST 的架构，无状态服务器通过网络共享全部闪存。
- [全局命名空间（Global namespace）](../glossary.md#global-namespace) — 跨越多个存储系统和地点的单一文件系统视图。
- [并行 NFS（Parallel NFS）](../glossary.md#parallel-nfs) — 一种 NFS 扩展，允许客户端并行地从多台服务器读取数据。
- [存内计算（Compute-in-memory）](../glossary.md#compute-in-memory) — 将处理能力放在存储器旁边，以避免数据搬运。
- [企业级 AI 搜索（Enterprise AI search）](../glossary.md#enterprise-ai-search) — 针对企业自有应用和文档、具备权限感知能力的搜索与助手。
- [老股转让（Secondary sale）](../glossary.md#secondary-sale) — 现有股东将股份出售给新投资者；公司本身不获得新资金。
- [清算优先权（Liquidation preference）](../glossary.md#liquidation-preference) — 在公司被出售时，优先股股东先于普通股股东获得偿付的权利。
- [人才收购（Acquihire）](../glossary.md#acquihire) — 以招揽标的公司团队为主要目的的交易。

<a id="sources"></a>
## 资料来源

方法说明：数据来自本 atlas 的数据集和下列来源。2026-12-30，本章所有仍标记为待核对的条目均已对照公司公告、论文或具名媒体报道重新打开核对，各注释注明了所用来源。图 32.9 中的成立年份和许可证来自公司资料，未逐项重新打开。标注"检索 2026-12-03"的注释来自 12 月初的更新。

[^pf]: AI Data Atlas 数据集 `data/private_funding.csv`（Pinecone、Weaviate、Qdrant、Zilliz、Chroma、LanceDB、Unstructured、Reducto、Scale AI、Mercor、Modal Labs、LangChain、Hammerspace、VAST Data、WEKA、Glean、Eon、Anyscale 各行），更新过的行 as_of 2026-12-03；各行来源列于 CSV 中；检索 2026-12-03。"未发现新融资"之类的表述是指 2026-10-15 至 2026-12-03 的更新排查（`meta/refresh-2026-12/r2-private-findings.md`），并不能证明不存在。
[^ma]: AI Data Atlas 数据集 `data/ma_deals.csv`，更新过的行 as_of 2026-12-03；各行来源列于 CSV 中；检索 2026-12-03。
[^pinecone-b]: Crunchbase News, "Pinecone raises $100M Series B"（向量数据库融资），https://news.crunchbase.com/ai-robotics/startup-venture-funding-database-pinecone，发布 2023-04-27；检索 2026-11-01。估值为媒体报道。
[^pinecone-ceo]: Pinecone blog, "Moving Pinecone forward with Ash Ashutosh as CEO," https://pinecone.io/blog/growing-ai-ambitions，发布 2025-09-08；VentureBeat, https://venturebeat.com/data-management/pinecone-founder-edo-liberty-steps-aside-as-ceo-and-appoints-googler-ash，发布 2025-09；检索 2026-11-01。
[^tk-pinecone-sale]: CTech（Calcalist）, "AI database startup Pinecone weighs sale amid rising competition," https://www.calcalistech.com/ctechnews/article/rz31q82b5，发布 2025-08-31，援引 The Information（与投资银行进行了初步讨论）；TechTarget, "Vector database vendor Pinecone eyes future under new CEO," https://www.techtarget.com/searchdatamanagement/news/366631366/Vector-database-vendor-Pinecone-eyes-future-under-new-CEO，发布 2025-09-18；检索 2026-12-30。媒体报道。
[^tk-pinecone-serverless]: Pinecone, "Introducing Pinecone Serverless," https://www.pinecone.io/blog/serverless/，发布 2024-01-16；Pinecone 价目页（读取单元、写入单元、按 GB 计的存储），https://www.pinecone.io/pricing/，动态页面；检索 2026-12-30。
[^weaviate-b]: SiliconANGLE, "Weaviate reels in $50M for its AI-optimized vector database," https://siliconangle.com/2023/04/21/weaviate-reels-50m-ai-optimized-vector-database/，发布 2023-04-21；Goodwin（公司法律顾问），https://goodwinlaw.com/en/news-and-events/news/2023/04/04_21-weaviate-raises-50-million，发布 2023-04-21；检索 2026-12-30。Index Ventures 领投，Battery Ventures 参投。
[^qdrant-b]: TechTarget, "Qdrant raises $50M in funding to fuel vector database growth," https://techtarget.com/searchdatamanagement/news/366640132/Qdrant-raises-50M-in-funding-to-fuel-vector-database-growth，发布 2026-03；检索 2026-11-01。此前的 A 轮：Maginative, https://www.maginative.com/article/qdrant-secures-28m-for-open-source-vector-database-tech/，2024-01。
[^zilliz-b]: Zilliz news, "Vector database company Zilliz Series B extension," https://zilliz.com/news/vector-database-company-zilliz-series-b-extension，发布 2022-08；检索 2026-11-01。Milvus 开源历史（2019 年）及从 LF AI & Data 毕业（2021 年 6 月）来自 2025 年以前已成定论的知识，经审校确认。
[^tk-chroma]: SiliconANGLE, "Chroma bags $18M to speed up AI models with its embedding database," https://siliconangle.com/2023/04/06/chroma-bags-18m-speed-ai-models-embedding-database/，发布 2023-04-06；Chroma blog, https://trychroma.com/blog/seed；经由 `data/private_funding.csv`（种子轮一行已在 2026 年 12 月更新中更正）；检索 2026-12-30。$18M，由 Quiet Capital 领投（公司披露）。鉴于 Chroma Cloud 正在关停，其发布日期对分析已不再重要。
[^lancedb-a]: PitchBook profile, LanceDB, https://pitchbook.com/profiles/company/493221-61，无日期；检索 2026-11-01。领投方未确认。
[^lance-paper]: W. Pace et al. (LanceDB), "Lance: Efficient Random Access in Columnar Storage through Adaptive Structural Encodings," arXiv:2504.15247, https://arxiv.org/abs/2504.15247v1，发布 2025-04-21；检索 2026-11-01。
[^tk-turbopuffer]: turbopuffer，"turbopuffer"（Simon Eskildsen 的发布文章：2023 年开始开发；对象存储加 SSD 缓存），https://turbopuffer.com/blog/turbopuffer；检索 2026-12-30。融资情况和具名客户的来源见下一条注释。
[^tk-origins]: 成立年份与创始人（Pinecone 2019 年，创始人 Edo Liberty 曾任职 AWS 研究部门；Weaviate 2019 年；Qdrant 2021 年；Zilliz 2017 年；Chroma 2022 年；LanceDB 2022 年；turbopuffer 2023 年；Unstructured 2022 年；LlamaIndex 2022 年；Reducto 2023 年；VAST Data 2016 年；Scale AI 2016 年；Surge AI 2020 年；Mercor 2023 年；Hammerspace 2018 年；Glean 2019 年，创始人 Arvind Jain，Rubrik 联合创始人）及开源许可证（Weaviate BSD-3；Qdrant、Milvus、Chroma、Lance 均为 Apache 2.0）；来自公司资料，未逐项重新打开。
[^unstructured-b]: Contrary Research, Unstructured profile, https://research.contrary.com/，2025–2026；检索 2026-11-01。约 $230M 的估值为 Contrary 的估算，并非报道数字。
[^reducto-b]: PR Newswire, "Reducto Raises $75M Series B to Define the Future of AI Document Intelligence," https://www.prnewswire.com/news-releases/reducto-raises-75m-series-b-to-define-the-future-of-ai-document-intelligence-302581462.html，发布 2025-10-14；检索 2026-11-01。公司披露。
[^tk-llamaindex]: LlamaIndex blog, "Announcing our Series A and LlamaCloud general availability," https://www.llamaindex.ai/blog/announcing-our-series-a-and-llamacloud-general-availability，发布 2025-03-04（据 `data/private_funding.csv`：$19M，Norwest 领投，Greylock 参投；公司披露）；检索 2026-11-01。
[^datavolo]: Snowflake press release, "Snowflake Agrees to Acquire Open Data Integration Platform Datavolo," https://www.snowflake.com/news/snowflake-agrees-to-acquire-open-data-integration-platform-datavolo/，发布 2024-11-20；TechCrunch，2024-11-20；检索 2026-11-01。
[^tk-rag-platforms]: SiliconANGLE, "Vectara raises $25M, debuts new RAG-optimized Mockingbird model," https://siliconangle.com/?p=663870，发布 2024-07-16（FPV Ventures 与 Race Capital 共同领投）；Greycroft, "Leading Contextual AI's Series A," https://www.greycroft.com/?p=6761，发布 2024-08-01（$80M）；Reuters 经 Yahoo Finance, "Google DeepMind hires staff from Contextual AI in licensing deal, source says," https://finance.yahoo.com/sectors/technology/articles/google-deepmind-hires-staff-contextual-194051475.html，发布 2026-05-19（$80M–$90M）；Bloomberg 经 Bloomberg Law, https://news.bloomberglaw.com/antitrust/google-hires-staff-from-ai-startup-contextual-in-licensing-deal，发布 2026-05-19（约 $100M）；Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," https://arxiv.org/abs/2005.11401，2020 年（Kiela 为合著者）；检索 2026-12-30。
[^scale-f]: Silicon UK（经由数据集），https://www.silicon.co.uk/cloud/ai/surge-ai-funding-620404，无日期；`data/private_funding.csv` 中 Scale AI F 轮一行（$1B，估值 $13.8B，Accel 领投，公司披露；2024-05-21 宣布，经审校确认为 2025 年以前已成定论的事实），检索 2026-11-01。
[^meta-scale]: TechCrunch, "Scale AI confirms 'significant' investment from Meta, says CEO Alexandr Wang is leaving," https://techcrunch.com/2025/06/13/scale-ai-confirms-significant-investment-from-meta-says-ceo-alexandr-wang-is-leaving/，发布 2025-06-13；CNBC via NBC Chicago, https://www.nbcchicago.com/news/business/money-report/scale-ais-alexandr-wang-confirms-departure-for-meta-as-part-of-14-3-billion-deal/3767336/，发布 2025-06；DeepLearning.AI The Batch, https://www.deeplearning.ai/the-batch/meta-invests-14-3-billion-in-scale-ai-hires-ceo-alexandr-wang，2025-06；检索 2026-11-01。媒体报道。
[^tk-scale-after]: TechCrunch, "Google reportedly plans to cut ties with Scale AI," https://techcrunch.com/2025/06/14/google-reportedly-plans-to-cut-ties-with-scale-ai/，发布 2025-06-14（援引 Reuters）；TechCrunch, "OpenAI drops Scale AI as a data provider following Meta deal," https://techcrunch.com/2025/06/18/openai-drops-scale-ai-as-a-data-provider-following-meta-deal/，发布 2025-06-18（OpenAI 称在该交易之前已开始缩减合作）；TechCrunch, "Scale AI lays off 14% of staff, largely in data-labeling business," https://techcrunch.com/?p=3028564，发布 2025-07-16（援引 Bloomberg；另终止与 500 名外包人员的合作）；检索 2026-12-30。媒体报道。
[^surge-bbg]: Bloomberg, "Scale rival Surge AI in talks for funding at $25 billion value," https://www.bloomberg.com/news/articles/2025-07-30/scale-rival-surge-ai-in-talks-for-funding-at-25-billion-value，发布 2025-07-30；检索 2026-11-01。媒体报道；未确认完成。
[^tk-surge-rev]: Reuters 经 AOL, "Exclusive: Scale AI's bigger rival Surge AI seeks up to $1 billion capital raise, sources say," https://www.aol.com/news/exclusive-scale-ais-bigger-rival-152327362.html，发布 2025-07-01；检索 2026-12-30。2024 年收入超过 $1B，Scale AI 同期为 $870M；已盈利且未接受外部融资（媒体报道）。
[^tk-mercor]: TechCrunch, "Mercor quintuples valuation to $10B with $350M Series C," https://techcrunch.com/2025/10/27/mercor-quintuples-valuation-to-10b-with-350m-series-c/，发布 2025-10-27（公司确认；Felicis 领投；此前 B 轮为 $100M，估值 $2B，2025 年 2 月）；经由 `data/private_funding.csv`；检索 2026-12-03。
[^tk-snorkel-turing]: TechCrunch, "Turing, a key coding provider for OpenAI and other LLM producers, raises $111M at a $2.2B valuation," https://techcrunch.com/2025/03/06/turing-a-key-coding-provider-for-openai-and-other-llm-producers-raises-111m-at-a-2-2b-valuation，发布 2025-03-06；检索 2026-12-30（E 轮由 Khazanah Nasional 领投；媒体报道）。Snorkel 的数据来源见下一条注释。
[^snorkel]: Snorkel AI press releases, "Snorkel AI raises $100 million to build better evaluators for AI models," https://snorkel.ai/press/snorkel-ai-raises-100-million-to-build-better-evaluators-for-ai-models/，2025-05-29，以及 "Snorkel AI raises $350M to scale the data factory for frontier AI," https://snorkel.ai/press/snorkel-ai-raises-350m-to-scale-the-data-factory-for-frontier-ai/，发布 2026-09-22（TechCrunch 2026-09-22 予以佐证）；经由 `data/private_funding.csv`；检索 2026-11-01。估值与年化运行率均为公司披露。
[^tk-vast-products]: VAST Data 新闻稿："VAST Data Unveils the VAST Data Platform," https://www.vastdata.com/press-releases/vast-unveils-vast-data-platform，发布 2023-08-01（DataBase 发布时即可用；DataEngine 承诺于 2024 年推出）；"VAST Data Unveils Groundbreaking VAST InsightEngine with NVIDIA," https://www.vastdata.com/press-releases/vast-data-unveils-vast-insightengine-with-nvidia，发布 2024-10-01；"VAST Data Unveils the Operating System for the Thinking Machine," https://www.vastdata.com/press-releases/vast-data-unveils-ai-os-for-thinking-machines，发布 2025-05-21；VAST 白皮书（DASE 架构），https://www.vastdata.com/whitepaper，持续更新文档；检索 2026-12-30。
[^vast-e]: VAST Data 新闻稿，"VAST Data Closes Series E Funding Round, Nearly Triples Valuation to $9.1 Billion," https://www.vastdata.com/press-releases/vast-series-e-funding-triples-valuation，发布 2023-12-06；检索 2026-12-30。$118M，由 Fidelity Management & Research Company 领投；估值为公司披露。
[^vast-f]: VAST Data 新闻稿，"VAST Data Valued at $30 Billion as AI Drives a New Infrastructure Stack," https://www.vastdata.com/press-releases/vast-series-f-financing-at-30-billion-valuation，发布 2026-04-22；The Next Web, https://thenextweb.com/news/vast-data-1b-raise-30b-valuation-nvidia-ai-storage，发布 2026-04-22；经由 `data/private_funding.csv`；检索 2026-12-30。公司披露：估值 $30B，新股与老股合计约 $1B，截至 FY2026 末承诺 ARR >$500M，累计订单额 >$4B，自由现金流为正；Drive Capital 领投，Access Industries 共同领投。拆分比例（老股转让超过 $500M）为媒体报道。约 60 倍的倍数为我们的计算。
[^tk-vast-cw]: VAST Data 新闻稿，"VAST Data Secures Commercial Partnership Deal with CoreWeave for $1.17 Billion to Power the Next Generation of AI," https://www.vastdata.com/press-releases/vast-data-secures-commercial-partnership-deal-with-coreweave，发布 2025-11-06；Reuters 经 The Star, https://www.thestar.com.my/tech/tech-news/2025/11/06/exclusive-nvidia-backed-vast-data-inks-117-billion-ai-deal-with-coreweave，发布 2025-11-06（VAST 称此类合同通常为期三至五年）；检索 2026-12-30。
[^hammerspace-b]: NAND Research, "Research note: Hammerspace $100M Series B to accelerate AI infrastructure growth," https://nand-research.com/research-note-hammerspace-100m-series-b-to-accelerate-ai-infrastructure-growth/，发布 2025-04；检索 2026-11-01。估值"over $500M"（超过 $500M），公司披露。
[^tk-hammerspace-tech]: Hammerspace 产品页（跨现有 NAS、对象和云存储的统一全局命名空间；支持 pNFS、NFS、SMB 和 S3 访问），https://hammerspace.com/software/，动态页面；Futurum Group, "Hammerspace Unveils Hyperscale NAS Addressing the AI/HPC Workloads," https://futurumgroup.com/insights/hammerspace-unveils-hyperscale-nas-addressing-the-ai-hpc-workloads/，发布 2024-02-22（NFS 4.2 Flex Files 与标准 Linux 客户端）；检索 2026-12-30。
[^tk-weka-ddn]: WEKA, "WEKA Nets $140M in Series E Funding at $1.6B Valuation," https://www.weka.io/news/weka-nets-140m-in-series-e-funding-at-1-6b-valuation，发布 2024-05-15（Valor Equity Partners 领投）；WEKA, "WEKA Introduces NeuralMesh," https://www.weka.io/company/weka-newsroom/press-releases/weka-introduces-neuralmesh/，发布 2025-06-18；DDN 与 Blackstone 新闻稿（经 Nasdaq），https://www.nasdaq.com/press-release/blackstone-invests-300-million-5-billion-valuation-ddn-ai-and-data-intelligence，发布 2025-01-09；DDN Infinia 产品页，https://www.ddn.com/products/infinia/，动态页面；检索 2026-12-30。估值为公司披露。
[^tk-netapp-afx]: NetApp 新闻稿，"NetApp Introduces Comprehensive Enterprise-Grade Data Platform for AI," https://www.netapp.com/newsroom/press-releases/news-rel-20251014-129058/，发布 2025-10-14；检索 2026-12-30。AFX 在 AFX 1K 系统上运行分解式 ONTAP；AI Data Engine 是 ONTAP 的扩展。
[^datapelago]: NetApp press release, "NetApp Acquires DataPelago," https://www.netapp.com/en/newsroom/press-releases/news-rel-20260716-210092/，发布 2026-07-16；检索 2026-11-01。
[^edc]: Blocks & Files, "Pure Storage Enterprise Data Cloud," https://blocksandfiles.com/2025/06/18/pure-storage-enterprise-data-cloud/，发布 2025-06-18；检索 2026-11-01。
[^1touch]: Everpure, Inc., Form 10-Q（截至 2026-05-03 的季度），https://www.sec.gov/Archives/edgar/data/0001474432/000147443226000061/pstg-20260503.htm，发布 2026-06；Cleary Gottlieb, "Everpure Completes Acquisition of 1touch," https://www.clearygottlieb.com/news-and-insights/news-listing/everpure-completes-acquisition-of-1touch，发布 2026-05-11；Computer Weekly, https://www.computerweekly.com/news/366644438/Everpure-aims-to-bridge-AI-data-gap-with-Universal-Data-Intelligence，2026-06；检索 2026-11-01。据 10-Q，现金对价为 $125.0M。
[^everpure-ds]: Everpure via PR Newswire, "Everpure Unveils Data-Primacy Architecture for the AI Era," https://www.prnewswire.com/news-releases/everpure-unveils-data-primacy-architecture-for-the-ai-era-302803097.html，发布 2026-06-17；SiliconANGLE, https://siliconangle.com/2026/06/17/everpure-accelerates-ai-workloads-data-stream-unveils-data-primacy-architectural-vision/，2026-06-17；检索 2026-11-01。
[^everpure-comps]: AI Data Atlas 数据集 `data/public_comps.csv`，Everpure 一行 as_of 2026-12-02（市值 $37.19B，EV $36.31B，未来 12 个月收入代理值 = FY2027 指引中值 $5.205B，EV/未来 12 个月收入 7.0 倍；估算），引用 https://stockanalysis.com/stocks/p/statistics/；较早快照 as_of 2026-10-01（市值 $43.79B，按 $5.03–5.07B 指引计约 8.5 倍）；Q2 数据来自 Everpure, "Everpure Announces Second Quarter Fiscal 2027 Financial Results," https://investor.everpuredata.com/news-and-events/press-releases/press-release-details/2026/Everpure-Announces-Second-Quarter-Fiscal-2027-Financial-Results/default.aspx，发布 2026-08；检索 2026-12-03。GAAP 毛利率；收入指引为公司披露；FY2027 ≈ 2026 年 2 月–2027 年 1 月。
[^nvidia-aidp]: Pure Storage via Seeking Alpha PR, "Pure Storage Integrates NVIDIA AI Data Platform into FlashBlade," https://seekingalpha.com/pr/20038454-pure-storage-integrates-nvidia-ai-data-platform-into-flashblade-to-fuel-enterprise-ai，发布 2025-03；检索 2026-11-01。
[^storage-eco]: Databricks blog, "Announcing the Databricks Storage Ecosystem: Governing the Enterprise Data Estate Wherever It Lives," https://www.databricks.com/blog/announcing-databricks-storage-ecosystem-governing-enterprise-data-estate-wherever-it-lives，发布 2026-06-10；检索 2026-11-01。
[^s3-vectors]: Amazon Web Services, "Top announcements of AWS re:Invent 2025," https://aws.amazon.com/blogs/aws/top-announcements-of-aws-reinvent-2025，发布 2025-12；Blocks & Files, "AWS piles on S3 upgrades from vector search to 50 TB objects," https://www.blocksandfiles.com/ai-ml/2025/12/03/aws-piles-on-s3-upgrades-from-vector-search-to-50-tb-objects/1704690，发布 2025-12-03；检索 2026-11-01。公司披露（每个索引最多 2B 个向量，查询约 100 毫秒）。
[^tk-s3-price]: AWS, Amazon S3 pricing page（S3 Standard，首 50 TB，us-east-1，约 $0.023 每 GB-月），https://aws.amazon.com/s3/pricing/；长期沿用的标价，来自 2025 年以前已成定论的知识（经审校确认）；未针对 2026 年的变化进行实时核对。
[^voyage]: Seeking Alpha, "MongoDB acquires Voyage AI for $220M to boost AI search," https://seekingalpha.com/news/4412466-mongodb-acquires-voyage-ai-for-220m-to-boost-ai-search，发布 2025-02-24；检索 2026-11-01。
[^datastax]: DBTA, "IBM Officially Closes Acquisition of DataStax," https://www.dbta.com/Editorial/News-Flashes/IBM-Officially-Closes-Acquisition-of-DataStax-169711.aspx，发布 2025-05；检索 2026-11-01。
[^cw-wb]: CoreWeave IR, "CoreWeave Completes Acquisition of Weights & Biases," https://investors.coreweave.com/news/news-details/2025/CoreWeave-Completes-Acquisition-of-Weights--Biases/default.aspx，发布 2025-05-05；Maginative, https://www.maginative.com/article/coreweave-acquires-weights-biases-in-a-1-7-billion-ai-cloud-play/，2025-03；检索 2026-11-01。约 $1.7B 为媒体报道。
[^gretel]: TechCrunch, "Nvidia reportedly acquires synthetic data startup Gretel," https://techcrunch.com/2025/03/19/nvidia-reportedly-acquires-synthetic-data-startup-gretel，发布 2025-03-19；检索 2026-11-01。
[^lilac]: InfoWorld, "Databricks acquires Lilac AI," https://www.infoworld.com/article/3714681/databricks-acquires-lilac-ai-to-boost-data-quality-for-llm-training.html，发布 2024-03；检索 2026-11-01。
[^rockset]: OpenAI–Rockset 收购（2024-06-21 宣布，条款未披露；Rockset 的托管服务于 2024 年晚些时候对外部客户关停），据 `data/ma_deals.csv`；2025 年以前已成定论的知识，经审校确认；原始 URL 未重新检索。
[^tecton]: Fenwick, "Fenwick Represents Databricks in Acquisition of the Assets of Tecton," https://www.fenwick.com/insights/experience/fenwick-represents-databricks-in-acquisition-of-the-assets-of-tecton，发布 2025-08；检索 2026-11-01。
[^anyscale]: Nscale, Form S-1/A (Amendment No. 1), SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0002110365/000119312526458722/ck0002110365-20261112.htm，提交 2026-11-12；Nscale Form S-1, https://www.sec.gov/Archives/edgar/data/0002110365/000119312526395475/ck0002110365-20260918.htm，提交 2026-09-18；经由 `data/ma_deals.csv`（已更正的行）；检索 2026-12-03。最终协议于 2026-07-28 签署（2026-07-30 宣布）；$1.65B 以 Nscale 股权结算（已披露）；交割以 Nscale 的 IPO 为条件并预计与之同步完成；截至 2026-12-03 未发现 IPO 定价。
[^glean]: Glean 新闻稿，"Glean Surpasses $300M ARR: Unrivaled Enterprise Context Fuels AI Adoption," https://glean.com/press/glean-surpasses-300m-arr-unrivaled-enterprise-context-fuels-ai-adoption，发布 2026-05-28（公司披露）；TechCrunch, https://techcrunch.com/2026/05/28/gleans-top-line-crosses-300m-as-ai-budget-cutting-becomes-its-major-selling-point/，发布 2026-05-28（提供按用量和混合计费方案，因此该数字有一部分并非严格意义上的经常性收入）；TechCrunch, "Enterprise AI startup Glean lands a $7.2B valuation," https://techcrunch.com/2025/06/10/enterprise-ai-startup-glean-lands-a-7-2b-valuation，发布 2025-06-10（F 轮 $150M，Wellington 领投；媒体报道）；检索 2026-12-30。
[^tk-asml]: ASML Customer Co-Investment Program（2012 年），Intel（15%）、TSMC（5%）和 Samsung（3%）据此入股少数股权并共同资助 EUV 研发；已成定论的历史事实（经审校确认），ASML 原始新闻稿未重新检索。
[^chroma-replit]: Dealroom, "Replit buys Chroma to give its agents memory, shuts cloud in 60 days," https://dealroom.co/news/167742-replit-buys-chroma-to-give-its-agents-memory-shuts-cloud-in-60-days/，发布 2026-10-28；Runtime Wire, "Chroma joins Replit to build a context layer for company agents," https://runtimewire.com/article/chroma-joins-replit-agent-context，发布 2026-10；AlphaSignal, https://alphasignal.ai/news/replit-acquires-chromadb-and-shuts-down-chroma-cloud-in-60-days，2026-10；经由 `data/ma_deals.csv`；检索 2026-12-03。2026-10-23 由 CEO Jeff Huber 在 Chroma 博客文章（"Chroma is joining Replit"；未检索第一方原文）中宣布；条款未披露；交割未确认。Chroma Cloud 写入于 2026-11-22 停止，读取于 2026-12-22 停止；自托管 ChromaDB 仍采用 Apache 2.0。
[^pinecone-2026]: Pinecone 博客与新闻中心（RSS feed https://www.pinecone.io/rss）："Pinecone Nexus Is Now in Public Preview"（2026-07-01）、"Nexus GA"（2026-08-06）、"Pinecone BYOC: Trusted AI Knowledge in the Customer Cloud"（https://www.pinecone.io/blog/byoc-generally-available/，2026-09-23）、"How to Migrate from Chroma Cloud to Pinecone"（https://www.pinecone.io/blog/migrate-chroma-cloud-to-pinecone/，2026-10-26）、"Introducing pg_pinecone: Open-Source Search for Your Postgres Data"（https://www.pinecone.io/blog/introducing-pg-pinecone/，2026-10-27）；检索 2026-12-03。客户数（10,000+）来自公司简介（公司披露）。2026 年的文章中未发现融资、出售或领导层变动相关内容。
[^mercor-d]: Reuters via Investing.com, "AI training startup Mercor valued at $20 billion in latest funding round," https://www.investing.com/news/stock-market-news/ai-training-startup-mercor-valued-at-20-billion-in-latest-funding-round-5016179，发布 2026-11-10；经由 `data/private_funding.csv`；检索 2026-12-03。$750M D 轮，估值 $20B，公司披露（条款来自 Mercor 的声明；投资方未确认）；未说明投前/投后；未指明领投方；部分为员工股份要约收购（规模未披露）。
[^modal-d]: TheNextWeb, "Modal raises $750M at $15.75bn valuation as run rate tops $1bn," https://thenextweb.com/news/modal-750m-series-d-15-75bn-valuation，发布 2026-10-14；TechCrunch, "Source: Inference provider Modal Labs closing in on $750M round at $15.75B valuation," https://techcrunch.com/2026/09/28/source-inference-provider-modal-labs-closing-in-on-750m-round-at-15-75b-valuation/，发布 2026-09-28；经由 `data/private_funding.csv`；检索 2026-12-03。Accel 领投；估值为媒体报道的投后估值；年化运行率 >$1B（高于 2026 年 5 月的约 $300M）为公司披露；此前 C 轮为 $355M，估值 $4.65B（2026 年 5 月，媒体报道）。约 16 倍的倍数为我们的计算。
[^langchain-c]: LangChain blog, "Series C," https://www.langchain.com/blog/series-c，发布 2026-11-13；TheNextWeb, https://thenextweb.com/news/langchain-300m-series-c-3bn-valuation-capitalg-langsmith，发布 2026-11-16；经由 `data/private_funding.csv`；检索 2026-12-03。$300M，估值 $3B，CapitalG 领投，公司披露；新投资者包括 GIC、DFJ Growth、Salesforce Ventures、Insight、QuantumLight 和 MongoDB Ventures；LangSmith 组织用户 >7,000 家，公司披露；未披露 ARR。此前估值 $1.25B（2025 年 10 月，媒体报道）。
[^scale-ceo]: Axios, "Scale AI taps former Google Cloud executive as new CEO," https://axios.com/2026/07/30/scale-ai-google-cloud-coo-francis-desouza，发布 2026-07-30；Scale AI blog, "Scale appoints new CEO," https://scale.com/blog/scale-appoints-new-ceo，2026-07-30；检索 2026-12-03。Francis deSouza 自 2026-08-10 起任 CEO（公司披露）；Jason Droege 于 2025 年 6 月至 2026 年 8 月任临时 CEO。
[^scale-secondary]: DefiLlama pre-IPO tracker, https://defillama.com/pre-ipo/scale-ai（约 $13.7B，2026-11-22），以及 StockAnalysis 非上市公司页面，https://stockanalysis.com/private/scale-ai/（约 $10.95B，Hiive 隐含估值，2026-11-30）；2026-12-03 经由 `meta/refresh-2026-12/r2-private-findings.md` 访问。来自二级市场聚合网站的估算；可靠性低；并非定价融资。
[^turbopuffer-25]: BetaKit, "Ex-Shopify engineers raise fresh financing to scale Turbopuffer's AI search," https://betakit.com/ex-shopify-engineers-raise-fresh-financing-to-scale-turbopuffers-ai-search/，发布 2025-12-19；检索 2026-12-03。融资规模和估值未披露；Lachy Groom（现有投资者）和 Thrive Capital（新投资者）；客户名单见相关报道；2025 年销售额增长十倍来自 CEO 的 LinkedIn 帖子（媒体报道）。年化运行率：The Pragmatic Engineer, "Pushing software engineering limits with 'napkin math'," https://newsletter.pragmaticengineer.com/p/pushing-software-engineering-limits，发布 2026-07-21；检索 2026-12-30（媒体报道）。另有公司已实现盈利的说法，仅见于聚合网站，故未采用。
[^vast-oem]: HPCwire, "VAST adds GPUs into clusters with CNode-X," https://www.hpcwire.com/2026/02/25/vast-adds-gpus-into-clusters-with-cnode-x/，发布 2026-02-25；Cisco partner page, "Cisco and VAST Data," https://www.cisco.com/site/us/en/solutions/global-partners/vast/index.html，无日期；检索 2026-12-03。Cisco 和 Supermicro 是首批销售 CNode-X 的 OEM；HPE 和 Lenovo 正在开发专用 CNode（媒体报道）。
[^weka-nm6]: WEKA news, "WEKA Debuts NeuralMesh 6 to Power Enterprise and Agentic AI Workloads at Production Scale," https://www.weka.io/news/neuralmesh-6-enterprise-agentic-ai，发布 2026-07-21；SiliconANGLE, https://siliconangle.com/2026/07/21/wekaio-revamps-ai-data-storage-platform-unveils-first-hardware-agentic-workloads/，发布 2026-07-21；检索 2026-12-03。2026 年下半年正式发布，公司披露。
[^peakaio]: NetApp press release（意向），https://www.netapp.com/newsroom/press-releases/news-rel-20260925-520072/，发布 2026-09-25；HPCwire/BigDATAwire, "NetApp Completes Acquisition of PEAK:AIO," https://www.hpcwire.com/bigdatawire/this-just-in/netapp-completes-acquisition-of-peakaio/，发布 2026-11-02；经由 `data/ma_deals.csv`；检索 2026-12-03。条款未披露。
[^ntap-q2]: NetApp, Form 8-K Ex. 99.1（Q2 FY2027，截至 2026-10-30 的季度；NetApp 财年于 4 月下旬结束，FY2027 ≈ 2026 年 5 月–2027 年 4 月），https://www.sec.gov/Archives/edgar/data/0001002047/000119312526483686/ntap-ex99_1.htm，发布 2026-12-01；检索 2026-12-03。收入 $2,300M（+35%，GAAP）；非 GAAP 毛利率 66.5%；NetApp Novus 发布；FY2027 收入指引上调至 $8.925–9.175B（公司指引）。
[^ep-q3]: Everpure, Form 8-K Ex. 99.1, "Everpure Announces Third Quarter Fiscal 2027 Financial Results," https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm，发布 2026-11-18；`meta/verified-facts.md` 第 25 项；检索 2026-12-03。截至 2026-11-01 的季度；收入 $1,459.8M（+51%，GAAP）；产品收入 $947.8M（+77%）；订阅服务 $512.0M（+19%）；订阅 ARR $2.2B（+20%，公司披露的 KPI）；GAAP 毛利率 68.0%，非 GAAP 69.2%（产品 67.3%，订阅 72.6%）；FY2027 收入指引 $5.20–5.21B，非 GAAP 营业利润指引 $1.08–1.09B（公司指引）；九个月收购现金支出 $125.3M（GAAP）。
[^ep-dm]: Everpure press release, "Everpure Announces New Data Management Capabilities for Production AI at Scale," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-new-data-management-capabilities-for-production-ai.html（PR Newswire 镜像 https://www.prnewswire.com/news-releases/everpure-announces-new-data-management-capabilities-for-production-ai-at-scale-302893569.html），发布 2026-09-30；检索 2026-12-03。"2026 年 10 月"上市以及"首个 token 生成时间最多加快 20 倍"均为公司披露的厂商说法。
[^ep-fam]: Everpure press release, "Everpure's Expanding Business Model Fuels New Long-Term Outlook," https://www.everpuredata.com/company/newsroom/press-releases/expanding-business-model-fuels-new-long-term-outlook.html，发布 2026-09-23（金融分析师会议）；Motley Fool, "Everpure (P) Q3 2027 Earnings Call Transcript," https://www.fool.com/earnings/call-transcripts/2026/11/19/everpure-p-q3-2027-earnings-call-transcript/，发布 2026-11-19（重申展望）；检索 2026-12-03。初步 FY2028 展望（收入 $7.0–7.3B；非 GAAP 营业利润 $1.7–1.9B）以及到 FY2030 约 20% 的目标均为公司披露，并非正式指引。
[^kumo]: Fortune, "Nvidia snaps up Kumo AI in latest acquisition," https://fortune.com/2026/06/03/nvidia-snaps-up-kumo-ai-in-latest-acquisition/，发布 2026-06-03；经由 `data/ma_deals.csv`；检索 2026-12-03。约 $400M 据 The Information（媒体报道）；Nvidia 未披露条款。
