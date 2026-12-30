# 18. 嵌入与向量检索
> **深度：** L2 · **阅读时间：** 约 19 分钟 · **最后核实：** 2026-12-03 · **前置阅读：** [第 17 章 — 非结构化数据处理](ch17-unstructured-data-processing.md)，[第 2 章 — 数据模型](../01-data-systems-foundations/ch02-data-models.md)

<a id="tldr"></a>
## 要点速览（TL;DR）

- [嵌入（向量）（embedding）](../glossary.md#embedding)模型将一段文本、一张图片或一个代码文件转换为约 384 到 3,072 维空间中的一个点，其位置使语义相近的内容彼此靠近。于是检索就变成了几何问题：找到离查询点最近的那些点，按余弦相似度或点积打分。
- 精确检索要把查询与每一个已存储的向量逐一比较，规模一大就太慢。生产系统使用[近似最近邻（ANN）](../glossary.md#approximate-nearest-neighbor)索引，以少量[召回率](../glossary.md#recall-at-k)损失换取 100 倍甚至更高的加速。主要类别包括图（[HNSW](../glossary.md#hnsw)、[DiskANN](../glossary.md#diskann)）、聚类（[IVF](../glossary.md#ivf)）和压缩（[乘积量化](../glossary.md#product-quantization)）。
- 内存是硬约束。十亿个 768 维 float32 向量在任何索引结构之前就要占用约 3.1 TB。这种规模的内存内 HNSW 索引需要多台大内存服务器。DiskANN 在 DRAM 中保留一份 64 GB 的压缩副本，而把完整向量和图放在 NVMe 闪存上。仅就介质成本而言，在相近召回率下便宜 25 倍以上（示意性估算，见下文）。
- 市场已经分化。专用向量数据库（vector database）（Pinecone、Weaviate、Qdrant、Milvus/Zilliz、Chroma、LanceDB、turbopuffer、Vespa）与 Postgres、MongoDB、Oracle、SQL Server、Elasticsearch、Redis、Databricks、Snowflake 中"作为功能的向量"竞争，而自 2025 年 12 月起，Amazon S3 本身也加入了竞争。[^s3v] 自 2023 年以来，纯向量数据库公司的融资规模一直不大，而 2022–23 年这批公司中的首个退出案例是被吸收：2026 年 10 月，Replit 同意接纳 Chroma，并在 12 月前关闭其托管服务 Chroma Cloud。[^replit-chroma]
- **Everpure 视角：** 2024–2026 年的各种设计（DiskANN、SPANN/SPFresh、turbopuffer、S3 Vectors、Pinecone 无服务器、Milvus 2.6 分层存储，以及 2026 年关闭之前的 Chroma Cloud）都在把向量数据从 DRAM 推向闪存和对象存储（object storage）。在 NVMe 和 S3 兼容存储上实现十亿级检索，是存储厂商一个具体的机会。

<a id="why-this-matters-business--everpure-lens"></a>
## 为何重要（商业 + Everpure 视角）

检索决定了大语言模型能读到什么。每一个 RAG 系统（[第 19 章](ch19-retrieval-architectures.md)）、每一款企业级"与你的文档对话"产品以及大多数智能体（agent）记忆设计，都始于一次向量查询。如果检索漏掉了正确的段落，模型要么在缺少它的情况下作答，要么凭空编造。因此，检索质量就成了回答质量，而买方愿意为做对这件事付费。

商业问题在于谁能获取这部分支出。2023 年，答案看起来是一个新的数据库类别：Pinecone 于 2023 年 4 月融资 $100M，媒体报道的估值为 $750M。[^pinecone-b] 到 2026 年，几乎每一家老牌数据库都已增加了向量类型和 ANN 索引。MongoDB 以媒体报道的 $220M 收购了嵌入模型公司 Voyage AI（2025 年 2 月）。[^mdb-voyage] AWS 把向量存储变成了一种 S3 存储桶类型。[^s3v] 本章的战略问题是：当这项功能无处不在时，独立向量数据库能否存活。这与[第 2 章](../01-data-systems-foundations/ch02-data-models.md)对每一种专用数据模型提出的问题相同。

对 Everpure 而言，向量是一种形态特殊的存储工作负载。一个十亿向量的语料库是数 TB 的热数据，且被随机访问。工程师曾把它放在 DRAM 中，因为没有别的介质足够快；但闪存原生的索引设计如今使 NVMe 在相近召回率下成为更便宜的层级。Everpure 于 2026 年 6 月发布的 Data Stream 借助 NVIDIA GPU 在 FlashBlade 上对选定数据进行向量化，使公司站在了这一工作负载的生产端。[^ep-ds] Zilliz 将 Pure Storage 列为 Milvus 2.6 分层存储的存储合作伙伴之一，这又使其站在了服务端。[^milvus26]

<a id="how-it-works"></a>
## 工作原理

<a id="from-content-to-coordinates"></a>
### 从内容到坐标

嵌入模型是一种神经网络编码器。它接收一个输入（一个 512 token 的文本分块、一张图片、一个代码函数），输出一个定长的数字列表。对每个输入而言，列表长度都相同：OpenAI 的 text-embedding-3-small 为 1,536 个数字，text-embedding-3-large 为 3,072 个。[^openai-emb] 每个数字都是一个坐标。模型经过训练，使"发票已逾期"和"付款迟了"彼此靠近，而"发票模板"尽管共享一个关键词，却离得更远。

训练方法是**[对比学习](../glossary.md#contrastive-learning)**。模型会看到应当匹配的成对样本（一个问题和回答它的段落，或一张图片和它的说明文字），以及大量不应匹配的样本。每当一对匹配样本的距离比一对不匹配样本更远时，模型就会受到惩罚。经过数十亿次这样的比较，空间中的距离便能反映语义的相似性。没有人去设计单个维度；它们是学出来的，且没有一个维度能干净地对应某个人类概念。

相似度有两种度量方式。**[余弦相似度](../glossary.md#cosine-similarity)**是两个向量夹角的余弦值。当向量被归一化为单位长度时（大多数现代模型都这么做），**点积**就是同一个度量。在单位向量上，按两者中任一种排序都等价于按直线（欧几里得）距离排序。因此大多数数据库同时提供三种度量，由模型的文档决定用哪一种。

```mermaid
flowchart LR
    subgraph INGEST["索引时"]
        D["文档、图片、代码<br/>已在第 17 章完成分块"] --> E1["嵌入模型<br/>编码器"]
        E1 --> V["向量<br/>每个 384 到 3,072 个数字"]
        V --> IDX["ANN 索引<br/>HNSW、IVF-PQ、DiskANN"]
        M["元数据<br/>租户、日期、ACL"] --> IDX
    end
    subgraph QUERY["查询时"]
        Q["用户问题"] --> E2["同一个嵌入模型"]
        E2 --> QV["查询向量"]
        QV --> S["最近邻检索<br/>余弦或点积"]
        IDX --> S
        S --> K["Top-k 分块送往 LLM<br/>或重排序器"]
    end
```

*图 18.1 — 文档和查询必须经过同一个模型。更换模型意味着要对整个语料库重新嵌入，这是这一层主要的切换成本。*

<a id="dimensions-quantization-and-matryoshka"></a>
### 维度、量化与 Matryoshka

维度越多通常意味着检索越好，但在全精度（float32）下，每个维度每个向量要花 4 字节。一个 768 维向量为 3 KB，一个 3,072 维向量为 12 KB，这可能超过它所代表的文本分块本身的大小。有两种技术可以降低这一成本。

**[标量量化](../glossary.md#scalar-quantization)**用更少的比特存储每个坐标。从 float32 降到 int8，体积缩小 4 倍。**[二值量化](../glossary.md#binary-quantization)**每个维度只保留 1 比特（该坐标为正还是为负？），体积缩小 32 倍。Redis 在其向量集合（vector sets）文档中恰好说明了这些权衡：int8 为默认值，二值量化被描述为更快但召回率更低。[^redis] Elasticsearch 的"BBQ"索引会自动对 HNSW 应用二值量化，并称内存可减少约 32 倍。[^elastic] 实践中，系统先在压缩向量上检索出数百个候选项，再用从更便宜层级读取的全精度向量对这些候选项进行**[重新打分](../glossary.md#rescoring)**。

**[Matryoshka 嵌入](../glossary.md#matryoshka-embedding)**缩小的是向量本身。Matryoshka 表示学习（MRL，2022）以俄罗斯套娃命名，它训练模型使前 256 或 512 个坐标本身就已是可用的嵌入向量。[^mrl] 客户可以存储一个短前缀用于快速初筛，并保留完整向量用于重排序。OpenAI 的 2024 年模型、[^openai-emb] Google 的 Gemini Embedding（2025 年 7 月 GA，默认 3,072 维，推荐截断为 1,536 维和 768 维）[^gemini-emb] 以及 Voyage 4（2,048 维到 256 维）[^voyage4] 都支持这一点。Cohere 的 Embed v4（2025 年 4 月）提供 256 到 1,536 维，并支持 int8 和二值输出类型；其后继产品 Embed 5（2026 年 9 月）最高支持 2,048 维。[^cohere-emb]

> **类比：半导体（量化就是 ADC 位深）。** 对嵌入向量做量化，就像为模数转换器选择位深。32 位浮点数是高分辨率采样。int8 编码是一个 8 位 ADC，每个通道保留 256 个电平，对下游任务而言几乎没有损失。二值则是一个 1 位比较器：单独使用很粗糙，但速度快，足以在精确的第二轮之前做初筛。乘积量化（见下文）更接近编解码器中的矢量量化：它依据学习得到的码本对坐标块进行编码，而不是对每个坐标单独取整。

<a id="exact-search-and-the-need-to-approximate"></a>
### 精确检索与近似的必要性

精确的 **[k 最近邻](../glossary.md#k-nearest-neighbors)**（kNN）检索会把查询与每一个已存储的向量比较。对 100 万个 768 维向量而言，每次查询约需 7.7 亿次乘加运算。借助 SIMD 指令，算术本身很便宜；真正的约束是内存带宽，因为每次查询都要流式读取约 3 GB 的 float32 数据。一台内存带宽约 200 GB/s 的多核服务器需要约 15 ms（估算），而 int8 或二值编码，或者每轮批量处理多个查询，都能将其降低数倍。因此，在约 100 万–500 万向量以内（取决于维度、量化方式和查询速率），暴力检索是合理的选择。到 10 亿向量时，每次查询需流式读取约 3 TB 数据，对于交互式使用来说远远太慢。

ANN 索引避免查看大多数向量。其质量以 **recall@k** 衡量：在真实的 10 个最近邻中，索引返回了多少个？recall@10 为 0.95 意味着平均返回 10 个中的 9.5 个。每一种 ANN 设计都要在召回率、延迟和成本（内存、闪存、计算）之间进行三方权衡，每个调优参数都沿着这条前沿移动。

> **类比：晶圆良率。** recall@k 就是检索系统的良率。你可以通过更彻底的测试（更大的搜索列表、探查更多的聚类）来提高良率，代价是测试机时间。也可以购买更好的工艺（更好的索引或更好的嵌入），代价是资本投入。最后几个百分点的良率最昂贵，而经济上的目标良率，是下游缺陷（漏掉一个段落）的代价低于再多一单位测试时间的那个点。一个团队只报"99% 召回率"而不附带延迟和成本，就相当于只报良率而不报周期时间。

<a id="hnsw-a-skip-list-made-of-graphs"></a>
### HNSW：由图构成的跳表

由 Malkov 和 Yashunin 于 2016 年发表的分层可导航小世界（HNSW）图，是大多数产品中的默认索引。[^hnsw] 每个向量都是一个节点，每个节点连接到几十个近邻。检索从一个入口点开始，贪心地移向离查询更近的邻居，当没有更近的邻居时停止。在单层平面图上，这种贪心游走可能需要很多步，因此 HNSW 增加了层级。最底层包含所有节点；每个更高的层级包含一个随机的、呈指数级缩小的样本，并带有更长距离的连接。查询通过几次长跳跨越稀疏的顶层，然后下降，并在稠密的底层进行局部细化。

```mermaid
flowchart TB
    subgraph L2["第 2 层 - 稀疏，长距离连接"]
        A2["入口点 A"] --- F2["F"]
    end
    subgraph L1["第 1 层 - 中等密度"]
        A1["A"] --- C1["C"]
        C1 --- F1["F"]
        F1 --- H1["H"]
    end
    subgraph L0["第 0 层 - 全部向量，短连接"]
        A0["A"] --- B0["B"]
        B0 --- C0["C"]
        C0 --- D0["D"]
        D0 --- F0["F"]
        F0 --- G0["G"]
        G0 --- H0["H"]
        H0 --- J0["J"]
        F0 --- K0["K"]
        K0 --- J0
    end
    QRY["查询向量"] -.->|"1. 从这里开始"| A2
    A2 ==>|"2. 贪心跳跃"| F2
    F2 -.->|"3. 下降"| F1
    F1 ==>|"4. 更近"| H1
    H1 -.->|"5. 下降"| H0
    H0 ==>|"6. 局部细化"| J0
    J0 -.->|"7. 没有更近的邻居"| RES["结果：J 及其<br/>efSearch 候选列表"]
```

*图 18.2 — HNSW 检索：先在稀疏的上层进行几次长跳，再在稠密的底层进行短距离局部搜索。距离计算次数大致随语料库规模的对数增长，而非线性增长。*

三个参数决定了这一权衡。**M** 是每个节点的连接数：M 越高，召回率越好，但会增加内存和构建时间。**efConstruction** 是插入节点时构建器为寻找好邻居所付出的搜索力度。**efSearch** 是查询期间保留的候选列表大小，它是主要的运行时调节旋钮：将其从 40 提高到 400，通常可使召回率接近 0.99，代价是延迟增加数倍（具体曲线取决于数据集）。HNSW 的缺点在于内存。为获得良好性能，图和完整向量都必须驻留在 RAM 中，因为每一跳都是一次随机访问。在 M=16 时，仅底层连接就为每个向量增加约 128 字节（32 个邻居 ID，每个 4 字节）。与 3 KB 的向量相比这很小，但它无法被压缩掉。删除操作也很棘手，因为移除一个节点会在其邻居的连接列表中留下空洞。

> **类比：跳表与页表。** HNSW 是把跳表从一条有序直线推广到高维空间。跳表在链表上方保留快速通道，使一次查找只需 O(log n) 跳而非 n 跳；HNSW 的上层就是这些快速通道。它也类似多级页表：每一级都缩小你在地址空间中所处的区域，直到最后一级指向确切的页面。区别在于 HNSW 的"地址转换"是近似的：一次贪心跳跃偶尔会走错路，丢失的召回率就来自这里。

<a id="ivf-and-product-quantization-partition-then-compress"></a>
### IVF 与乘积量化：先分区，再压缩

第二个类别源自 Meta 和 INRIA 的 FAISS 谱系。[^pq][^faiss] **倒排文件索引（IVF）**在语料库上运行 k-means，找出例如 65,536 个质心，然后把每个向量分配到其最近质心的列表中。查询会与所有质心比较，选出最近的 **nprobe** 个列表（例如 8 个或 64 个），并只扫描这些列表。在 65,536 个列表、nprobe=64 的情况下，查询只触及约 0.1% 的数据。提高 nprobe 会同时提高召回率和成本。

由 Jégou、Douze 和 Schmid 于 2011 年提出的**乘积量化（PQ）**，对这些列表内部的向量进行压缩。[^pq] 它把一个 768 维向量切成 64 个子向量，每个 12 维。对每一个切片，它学习一个由 256 个代表性子向量组成的小型**[码本](../glossary.md#codebook)**。随后每个向量都以 64 个单字节编码存储（每个切片一个）：64 字节而非 3,072 字节，压缩 48 倍。距离通过"查询到码字"距离的查找表计算，因此一次扫描只需读取字节并累加表项，CPU 和 GPU 执行起来非常快。**[IVF-PQ](../glossary.md#ivf-pq)**将两者结合，是在单台机器或单块 GPU 上容纳数十亿向量的标准方法。

```mermaid
flowchart LR
    Q["查询向量<br/>768 维"] --> CQ["与 65,536 个<br/>质心比较"]
    CQ --> NP["保留最近的 nprobe 个<br/>列表，例如 64 个"]
    subgraph IVF["粗量化器 - k-means 聚类"]
        C1["列表 1<br/>靠近质心 1 的向量"]
        C2["列表 2"]
        C3["列表 3 ... 65,536"]
    end
    NP --> C1
    NP --> C2
    subgraph PQ["乘积量化器 - 按切片的码本"]
        S1["64 个切片中的第 1 个<br/>256 项码本"]
        S2["64 个切片中的第 2 个<br/>256 项码本"]
        S3["64 个切片中的第 64 个<br/>256 项码本"]
    end
    C1 --> CODE["每个向量存储为<br/>64 个单字节编码 = 64 B"]
    C2 --> CODE
    S1 --> LUT["查询为每个切片构建<br/>距离查找表"]
    S2 --> LUT
    S3 --> LUT
    CODE --> SCAN["通过查表和加法<br/>扫描编码"]
    LUT --> SCAN
    SCAN --> RR["可选：用完整向量对<br/>顶部候选项重排序"]
```

*图 18.3 — IVF-PQ：聚类决定去哪里找，码本决定为每个候选项打分有多便宜。召回率会损失两次，一次是跳过聚类，一次是压缩，这正是用完整向量重排序很常见的原因。*

Google 的 **ScaNN**（2020）改进了量化步骤。它使用各向异性量化，把误差预算花在对内积排序影响最小的地方。[^scann] 它既有开源版本，也作为 AlloyDB 中的 ScaNN 索引提供；Google 于 2024 年 10 月将其 GA，并声称可扩展到十亿向量以上（公司披露）。[^alloydb]

<a id="diskann-the-memory-hierarchy-applied"></a>
### DiskANN：内存层级的实际应用

Microsoft Research 的 DiskANN（NeurIPS 2019）探讨了当索引无法放进 RAM 时会发生什么。[^diskann] 它的图算法 **[Vamana](../glossary.md#vamana)**构建一个单层图，并在设计中刻意加入长距离边，因此一次检索所需的跳数比 HNSW 的底层更少。其布局遵循内存层级。所有向量的 PQ 压缩副本位于 DRAM 中，每个 64 字节或更少。全精度向量和图的邻居列表位于 SSD 上，并存放在一起，使一次 4 KB 读取就能同时返回某个节点的精确向量及其边。检索利用廉价的内存内编码进行导航，并发出小批量的 SSD 读取以展开最有希望的节点，然后用沿途取回的精确向量进行重排序。

```mermaid
flowchart TB
    Q["查询向量"] --> NAV
    subgraph DRAM["DRAM - 10 亿向量约 64 GB"]
        NAV["束搜索驱动<br/>候选列表"]
        PQC["每个向量的 PQ 编码<br/>每个约 64 B"]
        CACHE["热点图节点缓存<br/>靠近入口点"]
    end
    subgraph NVME["NVMe SSD - 10 亿向量约 3.3 TB"]
        P1["4 KB 页：节点 17<br/>完整向量加邻居 ID"]
        P2["4 KB 页：节点 902"]
        P3["4 KB 页：节点 4,511"]
        P4["... 十亿条节点记录"]
    end
    PQC -->|"近似距离<br/>选择下一批节点"| NAV
    CACHE --> NAV
    NAV -->|"每次往返约 4 次<br/>随机读取的批次"| P1
    NAV --> P2
    NAV --> P3
    P1 -->|"邻居加精确向量"| NAV
    P2 --> NAV
    P3 --> NAV
    NAV --> R["用精确向量重排序<br/>返回 top-k"]
```

*图 18.4 — DiskANN 只在 DRAM 中保留压缩编码。每次查询只触及几十个 SSD 页面，而不是流式读取数 TB 数据，这正是一台带 SSD 的服务器就能服务十亿向量的原因。*

论文的核心结果是：一台 16 核、64 GB RAM 并配一块廉价 SSD 的工作站，在十亿点的 SIFT1B 数据集上实现了超过 5,000 次/秒的查询，在 95%+ 1-recall@1 时平均延迟低于 3 ms（作者的基准测试）。[^diskann] 这些数字与简单算术一致：如果一次查询以每批 4 个的方式展开约 100 个节点，就需要约 25 次往返；按每次 NVMe 随机读取约 100 µs 计算，约为 2.5 ms（估算）。此后，Microsoft 已将 DiskANN 内置于 Azure Cosmos DB（NoSQL API 于 2024 年 11 月 GA）[^cosmos] 和 SQL Server 2025。在 SQL Server 2025 中，VECTOR 类型已 GA，DiskANN 是唯一的 ANN 索引类型，不过截至检索时，Microsoft 文档中本地部署版本的索引仍是预览功能。[^sqlserver] pgvectorscale 为 Postgres 带来了 DiskANN 风格的索引，[^pgvectorscale] Redis 8.2 则新增了 SVS-Vamana 索引类型。[^redis]

> **类比：内存层级（DiskANN 是一种缓存设计）。** DiskANN 是标签与数据的经典分离。CPU 缓存把小的标签放在快速 SRAM 中，把大量数据放在下一级。DiskANN 把小的"标签"（PQ 编码）放在 DRAM 中，用来决定哪些节点值得取回，而把完整的行（精确向量加边）放在 NAND 上。像一个好的缓存一样，它对数据进行布局，使一次取回就能带回下一步所需的全部内容，并把热点行（靠近入口点的节点）固定在更快的层级。任何对 HBM 与 DRAM 的取舍做过定价的人，都已经明白为什么这比把一切都放在最高层级更划算。

<a id="object-storage-spann-and-gpus"></a>
### 对象存储、SPANN 与 GPU

沿内存层级再往下一步是对象存储，在那里一次访问需要数十毫秒（最高约 100 ms），而不是约 100 µs，图遍历便不再奏效。基于聚类的设计在这里更合适。**SPANN**（Microsoft，NeurIPS 2021）把聚类质心放在内存中，把倒排列表放在磁盘上，[^spann] 而 **SPFresh**（SOSP 2023）增加了原地更新。[^spfresh] turbopuffer 的文档描述了一个基于 SPFresh 的质心索引，以对象存储为权威数据源、以 NVMe 为缓存。冷查询会先下载质心，然后以尽可能少的对象存储往返次数取回选中的聚类。[^tpuf] Chroma Cloud（2025 年 8 月）同样结合了 SPANN 和 SPFresh，并使用以对象存储为后端的预写日志（WAL）。[^chroma] 2025 年 12 月 2 日 GA 的 Amazon S3 Vectors 把这一思路推向极致：每个索引最多 20 亿个向量，每个存储桶最多 20 万亿个，AWS 称查询延迟约 100 ms，成本比替代方案最多低 90%（公司披露）。[^s3v]

在另一个极端，GPU 被用于批量构建和检索索引。NVIDIA 的 cuVS 库包含 **[CAGRA](../glossary.md#cagra)**，这是一种为 GPU 并行而设计的图索引（2023）。[^cagra] 它已集成到 FAISS、Milvus 以及 OpenSearch 的远程索引构建器中。一种常见模式是在 GPU 上几分钟内构建好图，再将其转换为 HNSW，以便在 CPU 上更低成本地提供服务。[^cuvs] GPU 最适合索引构建和重新嵌入作业，以及吞吐量极高的批量查询；典型的 RAG 查询流很少需要它们。

<a id="filtering-and-the-hybrid-search-teaser"></a>
### 过滤与混合检索预告

真实的查询都带有条件："这个租户的、2026 年的、该用户有权查看的文档"。把这些条件应用到 ANN 检索上比听起来要难。**[预过滤](../glossary.md#pre-filtering)**先缩小候选集，再在其中检索。对幸存者做暴力检索是精确的，但当过滤条件宽泛时会很慢；只经由匹配节点遍历图则很快，但可能把图切成互不相连的孤岛。**[后过滤](../glossary.md#post-filtering)**先检索再过滤，很简单，但限制性强的过滤条件可能使 10 个结果只剩 2 个。**图内过滤**在遍历过程中检查谓词，Qdrant 的载荷感知 HNSW 和 ACORN 研究设计都是如此。[^acorn] pgvector 0.8.0 的迭代索引扫描通过持续检索直到有足够多的行通过过滤，来修补后过滤的问题。[^pgvector] 过滤选择性是"基准测试表现良好、在生产中却漏掉结果"的向量系统最常见的原因。纯向量检索还会漏掉零件编号、名称等精确词元。因此，生产系统会把它与关键词检索（[BM25](../glossary.md#bm25)）和重排序器配合使用，这就是[第 19 章](ch19-retrieval-architectures.md)讨论的[混合检索](../glossary.md#hybrid-search)模式。

<a id="worked-example-memory-math-for-one-billion-vectors"></a>
## 实例演算：十亿向量的内存计算

假设有 10 亿个分块，以 768 维嵌入，大致相当于一家大型企业或一个中型网页索引的语料库。算术是精确的；价格是示意性假设，并非报价。

- 原始 float32：1,000,000,000 × 768 × 4 字节 = **3.07 TB**（约 2.8 TiB）。
- int8：768 GB。二值：96 GB。按每向量 64 字节的 PQ：**64 GB**。
- M=16 时的 HNSW 底层连接：32 × 4 字节 = 每向量 128 字节，即 **128 GB**。
- DiskANN 在 SSD 上的记录，最大度数为 64（假设）：3,072 + 256 字节 = 3,328 字节，可容纳于一个 4 KB 页面，即约 **3.3 TB** 有效载荷。如果每条记录各占一个 4 KB 扇区，磁盘占用则接近 4.1 TB；下方成本表使用的是有效载荷数字。

```mermaid
xychart-beta
    title "10 亿个 768 维向量：各表示方式的存储占用（GB）"
    x-axis ["float32", "float16", "int8", "HNSW 连接 M=16", "二值", "PQ 64 B"]
    y-axis "GB" 0 --> 3200
    bar [3072, 1536, 768, 128, 96, 64]
```

*图 18.5 — 压缩跨度达 48 倍，从全精度的 3,072 GB 到 PQ 的 64 GB。必须放在 DRAM 中的那部分决定了账单，因此设计问题在于这些柱子中的哪一根放在哪一个层级。算术由作者完成。*

| 设计（单副本） | DRAM | NVMe / 对象存储 | 介质成本（DRAM $8/GB，NVMe $0.12/GB） | 备注 |
|---|---|---|---|---|
| HNSW，float32，全部在 RAM 中 | 3,200 GB | — | ≈ $25,600 | 召回率最高、延迟最低；需要多台大内存节点 |
| HNSW，int8 加重新打分 | 896 GB | 3.1 TB（完整向量） | ≈ $7,500 | 2025–26 年托管服务中常见的默认方案 |
| DiskANN（PQ 在 RAM 中，图在 SSD 上） | 64 GB | 3.3 TB | ≈ $910 | 按 2019 年论文为单节点；低个位数毫秒 |
| 对象存储原生（SPFresh、S3 Vectors） | 仅缓存 | 3.3 TB 在 S3 中 | 按 S3 Standard 代理价 $0.023/GB-月计，约每月 $77 | 热查询约 100 ms，冷查询亚秒级；按查询付费。S3 Vectors 有自己的标价：$0.06/GB-月（3.07 TB 原始向量约合每月 $184），每写入 1 GB $0.20，每百万次查询 $2.50，另加随索引规模增长的数据处理费[^s3-pricing] |

*图 18.6 — 单副本的示意性介质成本（估算；DRAM 和 NVMe 价格为取整假设，请替换为当前报价；S3 Standard 标价来自 AWS）。[^s3-pricing] 在本例中，将完整向量从 DRAM 移到闪存，介质成本约降低 28 倍（$25,600 对约 $910）。将其移到对象存储，则把资本支出变成一笔很小的月租。*

生产环境还要增加副本（通常 2–3 倍）、余量和计算资源，因此绝对金额会更高。但比例关系依然成立，并解释了 2023 年以来的行业方向：把引导检索的字节留在快速内存中，把大部分数据推到闪存或对象存储上。

<a id="design-choices-and-trade-offs"></a>
## 设计选择与权衡

| 算法 | 结构 | 每个 768 维向量的内存（参考值） | 查询延迟特征 | 更新与删除 | 过滤 | 常见于 |
|---|---|---|---|---|---|---|
| Flat（精确 kNN） | 无；全部扫描 | 3,072 B（float32） | 与语料库规模成线性；约 100 万–500 万以下尚可 | 简单 | 精确，任意谓词 | 无索引的 pgvector、FAISS Flat、小型应用 |
| HNSW | 多层邻近图 | 约 3,200 B（向量 + 连接）；int8 更少 | RAM 中亚毫秒到数毫秒 | 插入没问题；删除会留下墓碑 | 后过滤或图内过滤 | pgvector、Qdrant、Weaviate、Milvus、Elastic、Redis、Oracle、MongoDB |
| IVF-Flat / IVF-PQ | k-means 列表，可选 PQ 编码 | 3,072 B 或约 64 B | 数毫秒；通过 nprobe 调节 | 追加容易；数据漂移时需重新聚类 | 按列表过滤 | FAISS、Milvus、LanceDB、Oracle（IVF）、pgvector（IVFFlat） |
| ScaNN | 分区加各向异性量化 | 小（已量化） | 高 QPS 下低毫秒级 | 定期重建/重新训练 | 预过滤/后过滤 | AlloyDB、Vertex AI Vector Search、开源 |
| DiskANN / Vamana | SSD 上的单层图，PQ 在 RAM 中 | RAM 中约 64 B + SSD 上约 3.3 KB | NVMe 上低个位数毫秒 | FreshDiskANN 风格的流式更新 | 有过滤变体 | Azure Cosmos DB、SQL Server 2025、pgvectorscale |
| SPANN / SPFresh | 质心在 RAM 中，倒排列表在磁盘或对象存储上 | RAM 中仅有质心 | SSD 上毫秒级；对象存储上约 100 ms+ | 原地再平衡（SPFresh） | 按聚类过滤 | turbopuffer；Chroma Cloud（2026 年 12 月关闭） |
| CAGRA（GPU） | 为 GPU 优化的固定度数图 | GPU HBM，或导出为 HNSW | 批量吞吐量极高 | 以重建为主 | 有限 | FAISS、Milvus 中的 cuVS，OpenSearch 构建 |

*图 18.7 — 没有哪种算法占绝对优势。内存负担得起时，HNSW 在延迟上胜出。在十亿规模下，IVF-PQ 和 DiskANN 在成本上胜出。对于大规模、多为冷数据、多租户的数据，"聚类放在对象存储上"的设计在成本上胜出。资料来源：本章引用的算法论文和产品文档。*

更深层的权衡在于**内存成本与漏检成本**之间。一个把前 20 个分块送往重排序器的消费级聊天机器人，可以容忍廉价索引带来的 0.90 召回率。法律或医疗检索系统则可能愿意为 0.99 付费。脱离嵌入模型、分块方式和过滤条件，这两个数字都没有多大意义。从强嵌入模型换到弱嵌入模型的团队，损失的质量往往比任何索引设置所能弥补的还要多。

<a id="whos-who"></a>
## 主要参与者

| 产品 | 类型 | 索引算法 | 主要数据层级 | 部署方式 | 2025–26 年要点 |
|---|---|---|---|---|---|
| Pinecone | 专用，闭源 | 专有（无服务器） | 对象存储 + 缓存 | 托管 SaaS | 自 2024 年 1 月起无服务器；自 2025 年 9 月起 CEO 为 Ash Ashutosh[^pinecone-sls][^pinecone-ceo] |
| Weaviate | 专用，开源（BSD） | HNSW、flat、dynamic；PQ/BQ/SQ | RAM + 磁盘 | 开源、云 | 最近一次定价轮为 2023 年 $50M B 轮（CSV）[^funding] |
| Qdrant | 专用，开源（Apache 2.0，Rust） | 载荷感知 HNSW；标量、二值、PQ | RAM 或 mmap 磁盘 | 开源、云、混合 | 2026 年 3 月 $50M B 轮（CSV）[^funding] |
| Milvus / Zilliz | 专用，开源（LF AI） | HNSW、IVF、DiskANN、GPU CAGRA、RaBitQ | 分层：RAM、SSD、对象存储 | 开源、Zilliz Cloud | Milvus 2.6（2025 年 6 月）分层存储，无需 Kafka 的 WAL[^milvus26] |
| Chroma | 专用，开源（Apache 2.0） | 本地 HNSW；云端 SPANN + SPFresh | 对象存储 | 开源；Chroma Cloud 正在关闭 | Chroma Cloud 于 2025 年 8 月发布；公司并入 Replit（2026-10-23 宣布，条款未披露）；Cloud 写入已于 2026-11-22 停止，读取于 2026-12-22 停止；自托管版本仍采用 Apache 2.0[^chroma][^replit-chroma] |
| LanceDB | 嵌入式 / 湖仓格式 | IVF-PQ、HNSW 变体 | 对象存储上的 Lance 文件 | 开源、云 | 2025 年 6 月 $30M A 轮（CSV）[^funding] |
| turbopuffer | 专用，闭源 | SPFresh 质心、BM25 | 对象存储 + NVMe 缓存 | 托管 SaaS | 2025 年 12 月融资，金额未披露：Thrive Capital（新投资方）和 Lachy Groom（媒体报道）[^tpuf-funding] |
| Vespa | 搜索与排序引擎 | HNSW 加张量排序 | RAM + 磁盘 | 开源、Vespa Cloud | 2023 年 10 月从 Yahoo 分拆；2023 年 11 月获 Blossom Capital $31M A 轮投资（公司披露）；未发现后续轮次[^vespa-a] |
| pgvector / pgvectorscale | Postgres 扩展 | HNSW、IVFFlat；StreamingDiskANN | Postgres 页面 | 各大云的 Postgres | 0.8.0 迭代扫描（2024 年 11 月）；0.8.1 支持 PG18[^pgvector] |
| Elasticsearch / OpenSearch | 搜索引擎功能 | HNSW（Lucene）、BBQ；OpenSearch 中的 FAISS | RAM + 磁盘 | 开源、云 | BBQ 二值量化；通过 cuVS 进行 GPU 构建[^elastic][^cuvs] |
| MongoDB Atlas Vector Search | 文档数据库功能 | HNSW、量化 | 搜索节点 | Atlas；社区版于 2026 年 6 月 GA | 2025 年 2 月收购 Voyage AI；2026 年 1 月推出 Voyage 4[^mdb-voyage][^voyage4] |
| Oracle AI Vector Search（26ai） | 关系型数据库功能 | HNSW（内存内）、IVF（分区） | SGA 内存 + 表空间 | 本地部署、OCI、多云 | 26ai 经 2025 年 10 月版本更新取代 23ai；不额外收费[^oracle] |
| SQL Server 2025 / Azure SQL | 关系型数据库功能 | DiskANN | SSD 上的数据库页面 | 本地部署、Azure | VECTOR 类型于 2025 年 11 月 GA；本地部署的索引为预览版[^sqlserver] |
| Azure Cosmos DB | NoSQL 功能 | DiskANN、量化 flat | SSD | Azure | DiskANN 于 2024 年 11 月 GA（NoSQL）[^cosmos] |
| Redis | 内存内功能 | HNSW、FLAT、SVS-Vamana；向量集合 | RAM | 开源、云 | 带 int8/二值量化的向量集合（Redis 8）[^redis] |
| Databricks AI Search（2026 年 6 月前称 Vector Search） | 湖仓功能 | 托管 ANN | Delta 表 + 端点 | Databricks | 存储优化型端点：10 亿+ 向量，约 250–500 ms（公司披露）[^dbx-vs] |
| Snowflake（VECTOR 类型、Cortex Search） | 数据仓库功能 | 托管混合检索 | Snowflake 存储 | Snowflake | 向量 + 关键词混合检索服务[^snow-cortex] |
| Amazon S3 Vectors | 存储服务功能 | 托管（未披露） | S3 | AWS | 2025 年 12 月 GA；每个索引 20 亿向量[^s3v] |
| AlloyDB AI（ScaNN） | Postgres 兼容功能 | ScaNN | RAM + 磁盘 | Google Cloud、AlloyDB Omni | ScaNN 索引于 2024 年 10 月 GA[^alloydb] |

*图 18.8 — 十九款产品，两种商业模式。专用厂商在规模、延迟和调优深度上竞争；功能型厂商以"无需新系统"竞争。对象存储型设计（turbopuffer、S3 Vectors、Pinecone 无服务器，以及 2026 年 12 月关闭之前的 Chroma Cloud）正是价格压缩的来源。*

![数据集中向量数据库融资轮次的柱状图：Zilliz $60M（2022）、Chroma $18M 种子轮（2023）、Weaviate $50M（2023）、Pinecone $100M（2023）、Qdrant $28M（2024）、LanceDB $30M（2025）和 Qdrant $50M（2026），显示自 2023 年以来没有超过 $100M 的轮次](../../../docs/assets/charts/vector_db_funding.png)

*图 18.9 — 自 2023 年以来，纯向量数据库公司的融资轮次规模都不大，Pinecone 2023 年的 B 轮仍是数据集中的最高点。资本反而流向了吸收这一功能的平台。资料来源：`data/private_funding.csv`。Chroma 2023 年 4 月 $18M 的种子轮已在 2026 年 12 月更新中加入；Chroma 2026 年并入 Replit 的退出未披露价格。*[^funding]

<a id="does-the-standalone-vector-database-survive"></a>
### 独立向量数据库能否存活？

**看空逻辑：功能被吸收加上价格压缩。** 我们判断，大多数企业语料库的规模以百万向量计，而非十亿。在这种规模下，在客户已经运行的数据库中使用 pgvector 或 MongoDB 就足够了。这还解决了独立系统带来的问题：让嵌入向量与源数据行保持同步、执行同样的访问控制，以及与关系型过滤条件进行连接。超大规模云厂商已把这类产品变成按 GB 定价的存储功能，例如 S3 Vectors。[^s3v] 融资情况也反映了这一点。Pinecone 自 2023 年以来未进行任何定价轮融资，据报道曾与银行家就出售事宜进行初步接触。Calcalist 援引 The Information 的报道称，Oracle、IBM、MongoDB 和 Snowflake 是潜在买家（媒体报道；尚未宣布交易）。[^pinecone-sale] Weaviate 最近一次定价轮可追溯到 2023 年。[^funding] 当一个类别中的头部公司不再融资时，市场就是在把它当作一项功能来定价。首个退出案例印证了这一点。2026 年 10 月，Replit 同意吸收 Chroma（条款未披露），将其作为企业智能体的"上下文层"。它给 Chroma Cloud 客户 60 天时间迁出：写入已于 2026-11-22 停止，读取于 2026-12-22 停止。只有 Apache 2.0 开源项目继续存在，Replit 承诺向上游贡献代码。[^replit-chroma] 买方要的是团队和嵌入式引擎，而不是托管数据库业务。

**看多逻辑：规模、延迟和专门化工作负载。** 困难场景在增加，而不是减少。代码搜索和智能体记忆产品要跨越海量租户，为数十亿个小型、频繁更新的向量建立索引。推荐和广告系统需要在极高 QPS 下实现低毫秒级延迟。多模态语料库（视频帧、图像）会使向量数量成倍增长。通用数据库难以应对这些场景：Postgres 缓冲池中的 HNSW 会与 OLTP 争夺内存；索引构建会争夺 CPU；在海量命名空间之间实现多租户隔离，也不是关系型引擎的设计初衷。较新的纯向量数据库公司并未试图在功能上击败老牌厂商，而是把平台迁移到对象存储上，以每向量成本取胜。Qdrant 于 2026 年 3 月完成的 $50M B 轮表明，投资者仍然支持有市场牵引力的专注型厂商。[^funding]

**我们的观点。** 市场的中间地带属于"作为功能的向量"，而这个市场大体上已经尘埃落定。独立厂商会在两端存活：超大规模、多租户、成本敏感的一端（对象存储原生设计），以及对延迟要求严苛、高 QPS 的一端（专用引擎和 GPU）。对许多厂商而言，可能的退出方式是被数据库、云或搜索厂商收购，这符合 IBM–DataStax 和 MongoDB–Voyage 的模式（[第 32 章](../04-company-deep-dives/ch32-ai-native-data-companies.md)）。Replit–Chroma 增加了第三类买方：一个应用平台，它想把向量存储用作智能体记忆，却无意为别人的客户运营托管数据库。最有力的反驳是：RAG 质量更多取决于混合检索、重排序和数据新鲜度，而不是原始的 ANN 速度。一家掌握完整检索管道的厂商，有可能成为一个持久的平台，而不只是一项功能。

<a id="history-and-trajectory"></a>
## 历史与发展轨迹

```mermaid
timeline
    title 嵌入与向量检索，2011 至 2026 年
    2011 : Jegou、Douze 和 Schmid 发表乘积量化论文
    2016 : HNSW 论文发布于 arXiv
    2017 : FAISS 十亿级 GPU 检索论文
    2019 : NeurIPS 上的 DiskANN 将十亿向量放在单个 SSD 节点上
    2020 : Google ScaNN
    2021 : SPANN 将倒排列表放在磁盘上
    2022 : MTEB 基准测试与 Matryoshka 嵌入
    2023 : Pinecone 融资 100M 美元 : pgvector 增加 HNSW : MongoDB Atlas Vector Search GA
    2024 : OpenAI text-embedding-3 : Pinecone 无服务器 : AlloyDB ScaNN 与 Cosmos DB DiskANN GA
    2025 : MongoDB 收购 Voyage AI : Oracle AI Database 26ai : SQL Server 2025 : S3 Vectors GA
    2026 : Voyage 4 模型 : Qdrant B 轮 : MongoDB 社区版向量检索 GA : Replit 吸收 Chroma 并关闭 Chroma Cloud
```

*图 18.10 — 算法在 2021 年前已基本成型。2023–2026 年的故事是商业层面的：ChatGPT 之后的一轮融资热潮，随后这一功能迅速被数据库和存储吸收。*

这些算法源自 2011 年至 2021 年间 INRIA、Meta、Microsoft 和 Google 在网络规模图像搜索和广告搜索方面的工作。[^pq][^hnsw][^faiss][^diskann][^scann][^spann] ChatGPT 几乎在一夜之间把它们变成了一个产品类别。2023 年，Pinecone 完成 $100M B 轮融资，[^pinecone-b] pgvector 在 0.5.0 版本中加入 HNSW，[^pgvector-cl] MongoDB 使 Atlas Vector Search 正式 GA。[^mdb-vs] 2024–2025 年的阶段带来了吸收和平台迁移。Pinecone 转向以对象存储为后端的无服务器设计。[^pinecone-sls] Microsoft 将 DiskANN 置入 Cosmos DB 和 SQL Server。[^cosmos][^sqlserver] Oracle 推出了不额外收费的 AI Vector Search。[^oracle] AWS 使向量成为 S3 的基本能力。[^s3v] 嵌入模型被整合进数据库（MongoDB–Voyage），并默认采用 Matryoshka 截断和量化输出。[^mdb-voyage][^gemini-emb][^cohere-emb]

让厂商保持诚实的基准测试是 MTEB，即大规模文本嵌入基准（Massive Text Embedding Benchmark，2022），如今已扩展为覆盖 250 多种语言、500 多项任务的 MMTEB（ICLR 2025）。[^mteb] 其排行榜每隔几个月就会洗牌一次，开放权重模型（BGE、E5、Nomic、Jina、Qwen 系列嵌入模型）经常与商业模型不相上下。在 MMTEB 论文中，总体表现最好的公开模型是相对较小的 multilingual-e5-large-instruct。[^mteb] 对买方而言，这意味着嵌入质量正在快速趋同。持久的成本在于每次模型变更时对语料库的重新嵌入，以及承载结果的索引。

展望 2027 年，可以看到三个方向。第一，更多的分层：对于约 1 亿向量以上的场景，闪存原生和对象存储原生索引将成为默认选项。第二，更多 GPU 辅助的索引构建，因为随着模型改进，重新嵌入的周期会变短。[^cuvs] 第三，检索引擎与 Lance、Iceberg 等湖仓格式融合，使向量成为受治理表中的又一列（[第 7 章](../01-data-systems-foundations/ch07-open-table-formats.md)、[第 24 章](ch24-data-meets-compute-and-storage.md)）。

<a id="numbers-that-matter"></a>
## 关键数字

| 指标 | 数值 | 依据 | 来源 / 日期 |
|---|---|---|---|
| 嵌入大小，OpenAI text-embedding-3-large | 3,072 维（float32 下 12 KB） | 供应商规格；字节数 = 算术 | OpenAI，2024-01-25[^openai-emb] |
| Gemini Embedding 默认大小 | 3,072 维；推荐截断为 1,536 维和 768 维 | 供应商规格 | Google，2025-07-14[^gemini-emb] |
| 10 亿 × 768 维 float32 | 原始约 3.07 TB | 算术 | 本章 |
| 同一语料库使用 PQ（每向量 64 B） | 约 64 GB | 算术 | Jégou 等的方法[^pq] |
| DiskANN 在 SIFT1B 上，单节点 | >5,000 QPS，平均 <3 ms，95%+ 1-recall@1，64 GB RAM | 作者的基准测试 | NeurIPS 2019[^diskann] |
| S3 Vectors 规模 | 每个索引 20 亿向量；每个存储桶 20 万亿；查询约 100 ms | 公司披露 | AWS，2025-12-02[^s3v] |
| Databricks 存储优化型端点 | 10 亿+ 向量；延迟约 250–500 ms | 公司披露（文档） | Databricks 文档，无日期[^dbx-vs] |
| AlloyDB ScaNN | >10 亿向量；p95 < 25 ms | 公司披露 | Google Cloud，2024-10-03[^alloydb] |
| MongoDB–Voyage AI 价格 | $220M | 媒体报道（现金 + 股票） | 2025-02-24[^mdb-voyage] |
| Pinecone B 轮 | $100M，投后估值 $750M | 媒体报道 | 2023-04-27[^pinecone-b] |
| Qdrant B 轮 | $50M | 媒体报道 | 2026-03-12[^funding] |
| 二值量化的内存缩减 | 相对 float32 约 32 倍 | 厂商披露 | Elastic、Redis 文档[^elastic][^redis] |

*图 18.11 — 带进会议的关键数字。各厂商的延迟数字彼此不可比，因为召回率目标、维度和过滤条件各不相同。*

<a id="storage-bridge"></a>
## 存储桥接

> **存储桥接。** 向量检索正在变成一种闪存和对象存储工作负载。DiskANN 风格的索引会在低队列深度下发出成批的 4 KB 小型随机读取，此时尾延迟比带宽更重要。SPFresh 风格和 S3 Vectors 的设计则发出更少、更大的范围 GET 请求，此时首字节时间和每请求成本占主导。重新嵌入和索引构建是为 GPU 供数的大型顺序作业。对于 FlashBlade 这样的本地部署 S3 和 NVMe 平台，基于公开信息，战略团队可能评估的选项包括：与 Milvus（已将 Pure Storage 列为 2.6 分层存储合作伙伴）[^milvus26] 以及其他对象存储原生引擎共同推出认证参考设计；在本地部署提供与 S3 Vectors 兼容的 API；将 Data Stream 从生产嵌入向量扩展到提供嵌入向量服务。[^ep-ds] [第 45 章](../06-history-and-future/ch45-storage-moving-up-the-stack.md)将这些选项置于存储厂商向技术栈上层移动的更广泛模式之中。闪存延迟和对象协议细节参见配套的 *Everpure Tech Atlas*。

<a id="conversation-playbook"></a>
## 对话手册

**向产品经理提问**

1. "你们的中位数客户有多少向量？最大的客户有多少？超过 1 亿向量的客户占多大比例？"（这能表明该产品是在与 pgvector 竞争，还是在与 DiskANN 级系统竞争。）
2. "当客户更换嵌入模型时，重新嵌入会让他们付出多少时间和金钱？你们是否提供帮助？"
3. "你们的索引放在哪里：DRAM、NVMe 还是对象存储？自 S3 Vectors 发布以来，你们每百万向量的成本有何变化？"

**向工程师提问**

1. "你们报出的延迟是在多少 recall@10、何种过滤选择性下，基于哪个数据集？"
2. "对于只匹配语料库 0.1% 的过滤条件，你们如何处理：预过滤、后过滤还是图内过滤？"
3. "在 30% 的向量被更新或删除之后，召回率和延迟会怎样？你们多久重建或压缩一次？"

**好的回答是什么样的。** 它们会同时报出延迟和召回率，并注明百分位和过滤选择性。它们清楚每个层级中每向量占用的字节数（"RAM 中为 int8，NVMe 上为 float32 用于重新打分"）。它们把嵌入模型和分块视为比索引更重要的质量杠杆。它们对删除、压缩和重新嵌入有清晰的计划。

**不要这样说**

- "向量数据库现在已经商品化了。"小规模向量检索确实如此。但在低成本下实现十亿级、多租户、带过滤、保持新鲜的检索，仍然是艰难的工程。
- "维度越高越好。"Matryoshka 截断和量化往往能以很少的字节保留 95%+ 的质量。
- "ANN 是精确的。"它在设计上就是近似的，所以一定要问召回率。
- "RAG 只需要一个向量数据库。"生产级 RAG 需要混合关键词检索、重排序、过滤和访问控制（[第 19 章](ch19-retrieval-architectures.md)）。
- "HNSW 是唯一重要的索引。"在十亿规模下，IVF-PQ、DiskANN 和"聚类放在对象存储上"的设计通常在成本上胜出。

<a id="going-deeper"></a>
## 深入阅读

- Malkov 和 Yashunin 的 HNSW 论文，尤其是关于启发式邻居选择的章节。[^hnsw]
- Subramanya 等的 DiskANN 论文，关于 Vamana 图和 SSD 布局。[^diskann]
- Jégou、Douze 和 Schmid 关于乘积量化的论文，以及概述各类索引的 Faiss 库论文。[^pq][^faiss]
- Chen 等的 SPANN 论文，以及关于便于更新、驻留磁盘的聚类索引的 SPFresh 论文。[^spann][^spfresh]
- turbopuffer 的架构页面，对对象存储原生索引的清晰公开描述。[^tpuf]
- Ootomo 等的 CAGRA 论文，以及 NVIDIA 关于 GPU 构建的 cuVS 集成说明。[^cagra][^cuvs]

> **深入（L3）。** HNSW 的邻居选择并不是"保留最近的 M 个"。只有当一个候选项离新节点比离任何已选邻居都更近时，它才会被保留，这样能保留指向不同方向的边，使图保持可导航。Vamana 用一个大于 1 的松弛因子 α 推广了这一规则，刻意保留一些长边，使单层图也能达到 HNSW 依靠上层才获得的跳数。这一条剪枝规则对质量的影响，比大多数已公开的调优旋钮都更大。

<a id="key-terms"></a>
## 关键术语

- [嵌入（向量）](../glossary.md#embedding) — 一种学习得到的向量表示，相似内容在其中彼此靠近。
- [对比学习](../glossary.md#contrastive-learning) — 将匹配样本对拉近、将不匹配样本对推远的训练方法。
- [余弦相似度](../glossary.md#cosine-similarity) — 以两个向量夹角衡量的相似度。
- [k 最近邻](../glossary.md#k-nearest-neighbors) — 精确查找离查询最近的 k 个向量。
- [近似最近邻](../glossary.md#approximate-nearest-neighbor) — 以少量召回率换取大幅速度和成本收益的检索。
- [k 召回率（Recall at k）](../glossary.md#recall-at-k) — 索引实际返回的真实 top-k 邻居所占的比例。
- [HNSW](../glossary.md#hnsw) — 通过贪心下降进行检索的分层邻近图索引。
- [IVF](../glossary.md#ivf) — 用 k-means 对向量聚类、只检索最近聚类的索引。
- [乘积量化](../glossary.md#product-quantization) — 将向量切片编码为码本索引的压缩方法。
- [码本](../glossary.md#codebook) — 乘积量化所使用的、学习得到的代表性子向量集合。
- [IVF-PQ](../glossary.md#ivf-pq) — IVF 聚类与 PQ 压缩向量的结合。
- [标量量化](../glossary.md#scalar-quantization) — 用更少的比特（例如 int8）存储每个坐标。
- [二值量化](../glossary.md#binary-quantization) — 每个维度存储 1 比特，使体积缩小 32 倍。
- [Matryoshka 嵌入](../glossary.md#matryoshka-embedding) — 其前若干维即可构成可用的较短嵌入向量的嵌入。
- [重新打分](../glossary.md#rescoring) — 用全精度向量对压缩检索得到的候选项重新排序。
- [DiskANN](../glossary.md#diskann) — 驻留 SSD 的图索引，压缩向量保存在 DRAM 中。
- [Vamana](../glossary.md#vamana) — DiskANN 背后的单层图构建算法。
- [CAGRA](../glossary.md#cagra) — NVIDIA cuVS 中为 GPU 优化的图索引。
- [预过滤](../glossary.md#pre-filtering) — 在向量检索之前应用元数据过滤条件。
- [后过滤](../glossary.md#post-filtering) — 在向量检索之后应用元数据过滤条件。
- [混合检索](../glossary.md#hybrid-search) — 结合关键词（BM25）检索与向量检索，通常再加上重排序。
- [BM25](../glossary.md#bm25) — 标准的关键词相关性打分函数。
- [向量数据库](../glossary.md#vector-database) — 主要为存储、索引和查询嵌入向量而构建的数据库。

<a id="sources"></a>
## 资料来源

[^hnsw]: Y. Malkov and D. Yashunin, "Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs," arXiv:1603.09320, https://arxiv.org/abs/1603.09320，发布 2016-03（IEEE TPAMI 42(4), 2018/2020, https://doi.org/10.1109/TPAMI.2018.2889473）；检索 2026-11-01（标准引用）。
[^diskann]: S. Jayaram Subramanya, F. Devvrit, R. Kadekodi, R. Krishnaswamy, H. V. Simhadri, "DiskANN: Fast Accurate Billion-point Nearest Neighbor Search on a Single Node," NeurIPS 2019, https://papers.nips.cc/paper/2019/hash/09853c7fb1d3f8ee67a61b6bf4a7f8e6-Abstract.html，发布 2019-12；Microsoft Research 出版物页面，https://www.microsoft.com/en-us/research/publication/diskann/；检索 2026-11-01。基准测试由作者完成。
[^pq]: H. Jégou, M. Douze, C. Schmid, "Product Quantization for Nearest Neighbor Search," IEEE TPAMI 33(1), https://ieeexplore.ieee.org/document/5432202（开放版本 https://inria.hal.science/inria-00514462），发布 2011-01；检索 2026-11-01（标准引用）。
[^faiss]: J. Johnson, M. Douze, H. Jégou, "Billion-scale similarity search with GPUs," arXiv:1702.08734, https://arxiv.org/abs/1702.08734，发布 2017-02；M. Douze et al., "The Faiss library," arXiv:2401.08281, https://arxiv.org/abs/2401.08281，发布 2024-01；检索 2026-11-01（标准引用）。
[^scann]: R. Guo et al., "Accelerating Large-Scale Inference with Anisotropic Vector Quantization," ICML 2020, arXiv:1908.10396, https://arxiv.org/abs/1908.10396，发布 2019-08/2020-07；检索 2026-11-01（标准引用）。
[^spann]: Q. Chen et al., "SPANN: Highly-efficient Billion-scale Approximate Nearest Neighbor Search," NeurIPS 2021, arXiv:2111.08566, https://arxiv.org/abs/2111.08566，发布 2021-11；检索 2026-11-01（标准引用）。
[^spfresh]: Y. Xu et al., "SPFresh: Incremental In-Place Update for Billion-Scale Vector Search," SOSP 2023, https://dl.acm.org/doi/10.1145/3600006.3613166，发布 2023-10；检索 2026-11-01（未实时抓取）。
[^cagra]: H. Ootomo et al., "CAGRA: Highly Parallel Graph Construction and Approximate Nearest Neighbor Search for GPUs," arXiv:2308.15136, https://arxiv.org/abs/2308.15136，发布 2023-08（ICDE 2024）；检索 2026-11-01（标准引用）。
[^cuvs]: NVIDIA Technical Blog, "Enhancing GPU-Accelerated Vector Search in Faiss with NVIDIA cuVS," https://developer.nvidia.com/blog/enhancing-gpu-accelerated-vector-search-in-faiss-with-nvidia-cuvs，发布 2025；NVIDIA Technical Blog, "Optimizing Vector Search for Indexing and Real-Time Retrieval with NVIDIA cuVS," https://developer.nvidia.com/blog/optimizing-vector-search-for-indexing-and-real-time-retrieval-with-nvidia-cuvs/，发布 2025；NVIDIA cuVS docs, "Integration Patterns," https://docs.nvidia.com/cuvs/user-guide/integration-patterns，无日期；检索 2026-11-01。性能声明为厂商披露。
[^mrl]: A. Kusupati et al., "Matryoshka Representation Learning," NeurIPS 2022, arXiv:2205.13147, https://arxiv.org/abs/2205.13147，发布 2022-05；检索 2026-11-01（标准引用）。
[^mteb]: N. Muennighoff et al., "MTEB: Massive Text Embedding Benchmark," arXiv:2210.07316, https://arxiv.org/abs/2210.07316，发布 2022-10；K. Enevoldsen et al., "MMTEB: Massive Multilingual Text Embedding Benchmark," ICLR 2025, https://proceedings.iclr.cc/paper_files/paper/2025/hash/fc0e3f908a2116ba529ad0a1530a3675-Abstract-Conference.html（arXiv:2502.13595），发布 2025；MTEB leaderboard, https://huggingface.co/spaces/mteb/leaderboard，实时更新；检索 2026-11-01。
[^openai-emb]: OpenAI, "New embedding models and API updates," https://openai.com/index/new-embedding-models-and-api-updates/，发布 2024-01-25；检索 2026-11-01（未实时抓取）。
[^gemini-emb]: Google Developers Blog, "Gemini Embedding now generally available in the Gemini API," https://developers.googleblog.com/en/gemini-embedding-available-gemini-api/，发布 2025-07-14；检索 2026-11-01。厂商披露。
[^cohere-emb]: Cohere documentation, "Cohere's Embed Models"（embed-v4.0 输出维度和嵌入类型），https://docs.cohere.com/docs/cohere-embed，无日期；Microsoft Azure AI Foundry model catalog, "Cohere Embed 4," https://ai.azure.com/catalog/models/embed-v-4-0，2025-12；Cohere 发布说明，"Announcing Embed Multimodal v4," https://docs.cohere.com/changelog/embed-multimodal-v4，发布 2025-04-15；Cohere, "Embed 5: Frontier Embedding Models for Enterprise," https://cohere.com/blog/embed-5，发布 2026-09-30；检索 2026-12-30。
[^voyage4]: IT Brief UK, "MongoDB adds Voyage 4 AI models, automates vector search," https://itbrief.co.uk/story/mongodb-adds-voyage-4-ai-models-automates-vector-search，发布 2026-01；OpenRouter 模型页面，"voyage-4"（维度 2048/1024/512/256），https://openrouter.ai/voyageai/voyage-4，无日期；检索 2026-11-01。
[^mdb-voyage]: MongoDB, Inc., "MongoDB Announces Acquisition of Voyage AI to Enable Organizations to Build Trustworthy AI Applications," 新闻稿，https://www.mongodb.com/press/mongodb-announces-acquisition-of-voyage-ai，发布 2025-02-24；价格依据 Seeking Alpha, "MongoDB acquires Voyage AI for $220M to boost AI search," https://seekingalpha.com/news/4412466-mongodb-acquires-voyage-ai-for-220m-to-boost-ai-search，发布 2025-02-24（媒体报道；MongoDB 在新闻稿中未披露价格）；检索 2026-11-01。与 `data/ma_deals.csv` 一致。
[^mdb-vs]: Constellation Research, "MongoDB Atlas Vector Search, Atlas Search Nodes generally available," https://www.constellationr.com/insights/news/mongodb-atlas-vector-search-atlas-search-nodes-generally-available，发布 2023-12-04；MongoDB, "Now GA: MongoDB Search and Vector Search for Community Edition," https://www.mongodb.com/products/updates/now-ga-mongodb-search-and-vector-search-for-community-edition/，发布 2026-06-30；检索 2026-11-01。
[^s3v]: AWS News Blog, "Amazon S3 Vectors now generally available with increased scale and performance," https://aws.amazon.com/blogs/aws/amazon-s3-vectors-now-generally-available-with-increased-scale-and-performance，发布 2025-12-02；AWS What's New, "Amazon S3 Vectors is now generally available with 40 times the scale of preview," https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-s3-vectors-generally-available/，发布 2025-12-02；延迟和成本声明依据 AWS, "Top announcements of AWS re:Invent 2025," https://aws.amazon.com/blogs/aws/top-announcements-of-aws-reinvent-2025，发布 2025-12；检索 2026-11-01。公司披露。
[^s3-pricing]: AWS, "Amazon S3 pricing"（S3 Standard 和 S3 Vectors，美国东部），https://aws.amazon.com/s3/pricing/，持续更新文档；AWS 的 Amazon S3 价目文件，美国东部（弗吉尼亚北部），https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/us-east-1/index.json，发布 2026-12-14（S3 Standard 前 50 TB 为 $0.023/GB-月；S3 Vectors 为 $0.06/GB-月）；检索 2026-12-30。S3 Vectors 的月费为我们的计算，不含键、元数据、写入和查询。
[^pgvector]: PostgreSQL Global Development Group, "pgvector 0.8.0 Released!," https://www.postgresql.org/about/news/pgvector-080-released-2952/，发布 2024-11；EDB, "pgvector 0.8.1 release notes," https://www.enterprisedb.com/docs/pg_extensions/pgvector/rel_notes/pgvector_0.8.1_rel_notes/，发布 2025；检索 2026-11-01。
[^pgvector-cl]: pgvector 项目，CHANGELOG（0.5.0 增加 HNSW 索引类型，2023-08），https://github.com/pgvector/pgvector/blob/master/CHANGELOG.md，无日期；检索 2026-11-01（未实时抓取）。
[^pgvectorscale]: Timescale (TigerData)，pgvectorscale 代码库（StreamingDiskANN 索引、统计二值量化），https://github.com/timescale/pgvectorscale，无日期；检索 2026-11-01（未实时抓取）。
[^sqlserver]: Microsoft Azure SQL Dev Blog, "SQL Server 2025 embraces vectors: setting the foundation for empowering your data with AI," https://devblogs.microsoft.com/azure-sql/sql-server-2025-embraces-vectors-setting-the-foundation-for-empowering-your-data-with-ai，发布 2025-11-18；Microsoft Learn, "Vector search and vector indexes in the SQL Database Engine," https://learn.microsoft.com/sql/relational-databases/vectors/vectors-sql-server，持续更新文档；检索 2026-11-01。
[^cosmos]: Microsoft Azure Updates, "Generally Available: DiskANN in Azure Cosmos DB for NoSQL," https://azure.microsoft.com/updates/public-preview-diskann-vector-indexing-and-search-in-azure-cosmos-db-nosql，2024-11；Azure Cosmos DB Blog, "Azure Cosmos DB with DiskANN Part 2: Scaling to 1 Billion Vectors with <100ms Search Latency," https://devblogs.microsoft.com/cosmosdb/azure-cosmos-db-with-diskann-part-2-scaling-to-1-billion-vectors-with，发布 2025-04-21；N. Upreti et al., PVLDB 18, https://www.vldb.org/pvldb/vol18/p5166-upreti.pdf，2025；检索 2026-11-01。
[^alloydb]: Google Cloud Blog, "ScaNN for AlloyDB index is GA," https://cloud.google.com/blog/products/databases/scann-for-alloydb-index-is-ga，发布 2024-10-03；检索 2026-11-01。公司披露。
[^oracle]: Oracle, "Oracle AI Database 26ai," https://www.oracle.com/database/ai-native-database-26ai/，发布 2025-10；Oracle AI Vector Search User's Guide (26)，版本更新说明，https://docs.oracle.com/en/database/oracle/oracle-database/26/vecse/july-2025-release-update-23.9.html，无日期；检索 2026-11-01。
[^dbx-vs]: Databricks documentation, "Mosaic AI Vector Search" 及 "Vector Search performance guide," https://docs.databricks.com/aws/en/generative-ai/vector-search 及 https://docs.databricks.com/aws/generative-ai/vector-search-best-practices，持续更新文档；检索 2026-11-01。公司披露。
[^snow-cortex]: Snowflake documentation, "Cortex Search overview," https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-search/cortex-search-overview，持续更新文档；检索 2026-11-01（未实时抓取）。
[^elastic]: Elastic, "Elasticsearch dense_vector field type: bbq_hnsw / Better Binary Quantization," https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/bbq，持续更新文档（预览版本经由 docs-v3-preview.elastic.dev 获取）；检索 2026-11-01。厂商披露。
[^redis]: InfoQ, "Redis Introduces Vector Sets," https://www.infoq.com/news/2025/04/redis-vector-sets，发布 2025-04；S. Sanfilippo, "Vector Sets and Similarity Search," https://redis.antirez.com/fundamental/vector-sets.html，无日期；Redis blog, "Vector indexes in Redis"（8.2 中的 SVS-VAMANA），https://redis.io/blog/vector-indexes-in-redis/，无日期；检索 2026-11-01。
[^milvus26]: Zilliz, "Milvus 2.6: Built for Scale, Designed to Reduce Costs," https://zilliz.com/news/milvus-2-6-built-for-scale-designed-to-reduce-costs，发布 2025-06-12；BigDATAwire, "Zilliz Releases Milvus 2.6 with Tiered Storage and Int8 Compression to Cut Vector Search Costs," https://www.bigdatawire.com/this-just-in/zilliz-releases-milvus-2-6-with-tiered-storage-and-int8-compression-to-cut-vector-search-costs，发布 2025-06；检索 2026-11-01。存储合作伙伴名单（Cohesity、Pure Storage、MinIO、NetApp）依据上述报道。
[^chroma]: Chroma, "Introducing Chroma Cloud," changelog, https://www.trychroma.com/changelog/introducing-chroma-cloud，发布 2025-08；检索 2026-11-01。公司披露。
[^tpuf]: turbopuffer, "Architecture," https://turbopuffer.com/docs/architecture，持续更新文档；检索 2026-11-01。公司披露。
[^tpuf-funding]: BetaKit, "Ex-Shopify engineers raise fresh financing to scale Turbopuffer's AI search," https://betakit.com/ex-shopify-engineers-raise-fresh-financing-to-scale-turbopuffers-ai-search/，发布 2025-12-19；turbopuffer 公司页面（列出 Lachy Groom 和 Thrive 为投资方），https://turbopuffer.com/about，持续更新文档；检索 2026-12-30。媒体报道；金额未披露，也未指明领投方（核查日期 2026-12-30）。
[^vespa-a]: Vespa.ai, "Announcing our series A funding," https://blog.vespa.ai/announcing-our-series-a-funding/，发布 2023-11-01；检索 2026-12-30。公司披露。
[^pinecone-b]: TechCrunch, "Pinecone drops $100M investment on $750M valuation as vector database demand grows," https://techcrunch.com/2023/04/27/pinecone-drops-100m-investment-on-750m-valuation-as-vector-database-demand-grows/，发布 2023-04-27；检索 2026-11-01。媒体报道；与 `data/private_funding.csv` 一致。
[^pinecone-sls]: Pinecone, "Introducing Pinecone Serverless," https://www.pinecone.io/blog/serverless/，发布 2024-01-16；检索 2026-11-01（未实时抓取）。
[^pinecone-ceo]: Pinecone blog, "Moving Pinecone forward with Ash Ashutosh as CEO," https://pinecone.io/blog/growing-ai-ambitions，发布 2025-09-08；VentureBeat, https://venturebeat.com/data-management/pinecone-founder-edo-liberty-steps-aside-as-ceo-and-appoints-googler-ash，2025-09；检索 2026-11-01（经由 `meta/research-briefing.md`）。
[^pinecone-sale]: Calcalist (CTech)，援引 The Information，"AI database startup Pinecone weighs sale amid rising competition," https://www.calcalistech.com/ctechnews/article/rz31q82b5，发布 2025-08-31；检索 2026-12-30。媒体报道；截至检索时尚未宣布交易。
[^acorn]: L. Patel et al., "ACORN: Performant and Predicate-Agnostic Search Over Vector Embeddings and Structured Data," SIGMOD 2024, arXiv:2403.04871, https://arxiv.org/abs/2403.04871，发布 2024-03；Qdrant documentation, "Indexing"（可过滤 HNSW），https://qdrant.tech/documentation/concepts/indexing/，无日期；检索 2026-11-01（未实时抓取）。
[^funding]: `data/private_funding.csv`（Zilliz 2022、Chroma 2023 年 $18M 种子轮〔依据 SiliconANGLE 2023-04-06，于 2026-12-03 加入〕、Weaviate 2023、Pinecone 2023、Qdrant 2024 与 2026、LanceDB 2025 各行），截至 2026-11-01（Chroma 一行为 2026-12-03）；Qdrant B 轮依据 TechTarget, "Qdrant raises $50M in funding to fuel vector database growth," https://techtarget.com/searchdatamanagement/news/366640132/Qdrant-raises-50M-in-funding-to-fuel-vector-database-growth，发布 2026-03；检索 2026-11-01。媒体报道。
[^ep-ds]: Everpure via PR Newswire, "Everpure Unveils Data-Primacy Architecture for the AI Era," https://www.prnewswire.com/news-releases/everpure-unveils-data-primacy-architecture-for-the-ai-era-302803097.html，发布 2026-06-17；Techzine, "Stop vectorizing garbage: inside Everpure's smart AI data pipeline," https://www.techzine.eu/blogs/infrastructure/144105/stop-vectorizing-garbage-inside-everpures-smart-ai-data-pipeline/，2026-06；检索 2026-11-01。
[^replit-chroma]: Dealroom，"Replit buys Chroma to give its agents memory, shuts cloud in 60 days," https://dealroom.co/news/167742-replit-buys-chroma-to-give-its-agents-memory-shuts-cloud-in-60-days/，发布 2026-10-28；Runtime Wire，"Chroma joins Replit to build a context layer for company agents," https://runtimewire.com/article/chroma-joins-replit-agent-context，2026-10；AlphaSignal，https://alphasignal.ai/news/replit-acquires-chromadb-and-shuts-down-chroma-cloud-in-60-days，2026-10；检索 2026-12-03。据多数报道于 2026-10-23 宣布；条款未披露；交割未经确认。未检索两家公司自己发布的文章。
