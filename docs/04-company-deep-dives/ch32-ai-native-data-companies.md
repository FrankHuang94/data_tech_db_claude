# 32. AI-Native Data Companies
> **Status:** mostly private · **HQ:** various (US, Europe, Israel) · **Founded:** 2016–2023 for most profiled companies · **Latest valuation/market cap:** from ~$0.5B (Hammerspace, Apr 2025) to $30B (VAST Data, Apr 2026), company-stated or press-reported post-money; Mercor $20B (Nov 2026, company-stated) · **Last verified:** 2026-12-03

## TL;DR

- **Five groups, five different businesses.** "AI-native data company" covers (A) [vector database](../glossary.md#vector-database) vendors, (B) document-parsing and ETL-for-AI tools, (C) training-data and labeling suppliers, (D) AI data-infrastructure platforms that grew out of storage, and (E) enterprise AI search. They share a buyer, the AI team, but have very different gross margins, moats and exit paths. This chapter profiles each group; the underlying technology is in [Ch 17](../03-ai-data-stack/ch17-unstructured-data-processing.md), [Ch 18](../03-ai-data-stack/ch18-embeddings-and-vector-search.md) and [Ch 20](../03-ai-data-stack/ch20-training-data-supply-chain.md).
- **The money went to the bottom and the top of the stack, not the middle.** VAST Data raised at **$30B** (Apr 2026, company-stated, about half secondary), Meta paid **$14.3B for 49% of Scale AI** (Jun 2025, press-reported, ~$29B implied), and Mercor closed a **$750M Series D at $20B** (Nov 2026, company-stated), double its October 2025 mark. Pure-play vector databases raised $18M–$100M rounds, and Pinecone's last priced round (2023, $750M post-money) is now more than three years old.[^vast-f][^meta-scale][^mercor-d][^pinecone-b]
- **[Feature absorption](../glossary.md#feature-absorption) is the defining risk, and it has now produced an exit.** Vector search became a feature of Postgres, MongoDB, Elastic, Databricks, Snowflake and, since December 2025, of Amazon S3 itself (S3 Vectors GA). In October 2026 the first of the 2022–23 vector-database start-ups exited: **Chroma agreed to join Replit**, an AI app-building platform (terms undisclosed), and is shutting its hosted Chroma Cloud (writes stopped 2026-11-22; reads stop 2026-12-22). Document parsing is being absorbed by data platforms (Snowflake bought Datavolo) and by frontier models that read PDFs directly.[^s3-vectors][^chroma-replit][^datavolo]
- **Neutrality is an asset you can sell only once.** After the Meta deal, Scale AI's CEO left for Meta and major lab customers reportedly pulled back; Scale appointed Francis deSouza as CEO from August 2026. Rivals gained share and marks: Mercor's valuation rose from $10B to $20B in about 13 months. The lesson applies to any supplier that takes equity from one customer in a concentrated market.[^meta-scale][^tk-scale-after][^scale-ceo][^mercor-d]
- **Everpure angle.** VAST Data is the closest public comparable for "storage company moving up the stack": it now sells a database, an event/function engine and a retrieval engine on its storage. Everpure is on a parallel but different path (Enterprise Data Cloud, the 1touch acquisition, Data Stream on the NVIDIA AI Data Platform, and since September 2026 an MCP interface to Data Intelligence and PureKVA for inference context). At its September 2026 analyst meeting Everpure named "Modern Data Software" as one of three new growth vectors. The open question for a strategy team is how far up the stack to go alone, and where to partner.[^everpure-ds][^1touch][^ep-dm][^ep-fam]

## Snapshot table

| Group | Representative companies | Latest marks (basis, date) | Scale markers (labelled) | Business model | Status of the group |
|---|---|---|---|---|---|
| (A) Vector databases | Pinecone, Weaviate, Qdrant, Zilliz/Milvus, Chroma (joining Replit), LanceDB, turbopuffer | Pinecone $750M (press-reported, Apr 2023); Qdrant $50M Series B (Mar 2026, valuation undisclosed); LanceDB $30M Series A (Jun 2025) | No audited revenue; few public ARR claims | Usage-based serverless; open core plus managed cloud | First exit (Chroma to Replit, Oct 2026, hosted cloud shut); prices compressing |
| (B) Unstructured / ETL for AI | Unstructured, LlamaIndex, Reducto, Datavolo (now Snowflake), Vectara, Contextual AI | Reducto $75M Series B (Oct 2025); Unstructured $40M Series B (Mar 2024); Datavolo acquired (Nov 2024, undisclosed) | No audited revenue | Per-page or per-document API pricing; enterprise platform licences | Early; platform absorption under way |
| (C) Training data / labeling | Scale AI, Surge AI, Mercor, Snorkel, Turing | Scale ~$29B implied (Meta, Jun 2025, press-reported); Mercor $20B (Nov 2026, company-stated); Surge in talks up to $25B (Jul 2025, press-reported, not confirmed closed); Snorkel $3.5B (Sep 2026, company-stated) | Revenue concentrated in a handful of frontier labs; Snorkel ~$375M run-rate (company-stated, Sep 2026) | Services: pass-through contractor cost plus margin; marketplaces take a cut | Fast-growing, volatile, customer-concentrated |
| (D) AI data infrastructure | VAST Data, Hammerspace, WEKA, DDN, NetApp, Everpure | VAST $30B (company-stated, Apr 2026); Hammerspace >$0.5B (company-stated, Apr 2025) | VAST >$500M committed ARR at Series F (company-stated, not audited); NetApp and Everpure are public | Software licences on commodity or own hardware; subscriptions | Well funded; racing up the stack |
| (E) Enterprise AI search / context | Glean | $7.2B (press-reported, Jun 2025) | ~$300M ARR (company-stated, May 2026) | Per-seat SaaS | Growing; squeezed by suites |

*Figure 32.1 — Group snapshot. Marks are private, often stale and set by preferred shares; none of these companies publishes audited financials. Sources: `data/private_funding.csv` and footnotes in the text.[^pf]*

## Origin story and strategic arc

The AI-native data category formed in three waves. Each one was triggered by a change in what the model needed from data.

**Wave 1: retrieval for search and recommendations (2017–2022).** Before ChatGPT, vector search was a niche used inside large consumer companies. Milvus, built by Zilliz, was released as open source in 2019 and later moved under the LF AI & Data Foundation.[^zilliz-b] Pinecone was founded in 2019 by Edo Liberty, a former research director at Amazon, and sold a managed vector index to engineering teams. Weaviate (Amsterdam) and Qdrant (Berlin, written in Rust) followed with open-source engines. VAST Data, founded in 2016, was then a pure flash-storage company. Scale AI, founded in 2016, labelled images for autonomous-vehicle programmes.[^tk-origins]

**Wave 2: the RAG boom (late 2022–2024).** [Retrieval-augmented generation](../glossary.md#retrieval-augmented-generation) made every enterprise want a vector index. Pinecone raised $100M at a $750M valuation in April 2023 and Weaviate raised a $50M Series B the same month.[^pinecone-b][^weaviate-b] Chroma raised a seed round as the default local store for LangChain-era prototypes.[^tk-chroma] A second layer appeared upstream: companies that turn messy PDFs, slides and scans into clean text chunks (Unstructured, LlamaIndex's LlamaParse, Reducto). Scale AI pivoted from images to reinforcement learning from human feedback ([RLHF](../glossary.md#reinforcement-learning-from-human-feedback)) for chat models and raised $1B at $13.8B in May 2024.[^scale-f]

**Wave 3: absorption and consolidation (2024–2026).** Incumbents started buying or copying. OpenAI bought Rockset (2024). Snowflake bought Datavolo (2024). MongoDB bought Voyage AI for $220M (2025). IBM bought DataStax (2025). CoreWeave bought Weights & Biases for ~$1.7B (press-reported, 2025).[^rockset][^datavolo][^voyage][^datastax][^cw-wb] AWS shipped S3 Vectors.[^s3-vectors] Meta's Scale AI deal (June 2025) was the largest single transaction. At the infrastructure layer the opposite happened: VAST Data's valuation more than tripled to $30B, and storage incumbents (Everpure, NetApp) bought software to move into data preparation.[^vast-f][^1touch][^datapelago]

The wave reached the vector-database start-ups themselves in late 2026. On 2026-10-23 Chroma announced it would join Replit, which wants ChromaDB as the "context layer" for its enterprise agents. The buyer was an application platform, not a database vendor, and the hosted Chroma Cloud is being switched off rather than grown. Only the open-source engine (Apache 2.0) and the team carry on.[^chroma-replit] In the same weeks, money kept flowing to the layers above and below: Modal (serverless GPU compute) raised at $15.75B in October, Mercor at $20B and LangChain at $3B in November.[^modal-d][^mercor-d][^langchain-c]

```mermaid
timeline
    title AI-native data deals and rounds 2023 to 2026
    2023 : Pinecone raises 100M dollars at 750M : Weaviate Series B : VAST Data Series E at 9.1B
    2024 : Qdrant Series A : Scale AI Series F at 13.8B : Databricks buys Lilac : OpenAI buys Rockset : Snowflake buys Datavolo
    2025 : MongoDB buys Voyage AI : IBM buys DataStax : CoreWeave buys Weights and Biases : NVIDIA buys Gretel : Hammerspace Series B : Meta takes 49 percent of Scale AI : Pinecone names new CEO : Reducto Series B : S3 Vectors GA
    2026 : Everpure buys 1touch : Qdrant Series B : VAST Data Series F at 30B : NetApp buys DataPelago : Nscale agrees to buy Anyscale : Replit agrees to buy Chroma : Mercor Series D at 20B
```

*Figure 32.2 — The money moved from standalone retrieval (2023) to acquisitions by platforms (2024–2025) and to infrastructure-scale and expert-data rounds (2026). The first vector-database exit, Chroma to Replit, closed the cycle as an absorption. Sources: `data/private_funding.csv`, `data/ma_deals.csv`.[^pf][^ma]*

## Product and technology

The map below places the companies by layer. Read it bottom-up: data lands on a storage and data platform, is parsed and chunked, embedded and indexed for retrieval, and separately turned into labelled training and evaluation sets. Applications such as enterprise search sit on top. The dashed arrows show who is absorbing whom.

```mermaid
flowchart TB
    subgraph APPS["Apps and context layer"]
        A1["Glean<br/>enterprise AI search"]
        A2["Vectara, Contextual AI<br/>RAG platforms"]
    end
    subgraph EVAL["Labeling and evaluation"]
        L1["Scale AI, Surge AI"]
        L2["Mercor, Turing, Snorkel"]
    end
    subgraph RET["Vector and retrieval"]
        V1["Pinecone, Weaviate, Qdrant"]
        V2["Zilliz Milvus,<br/>Chroma (joining Replit)"]
        V3["turbopuffer, LanceDB<br/>object-storage native"]
        V4["Absorbers: pgvector, MongoDB,<br/>Elastic, S3 Vectors"]
    end
    subgraph PROC["Processing and ETL for AI"]
        P1["Unstructured, Reducto,<br/>LlamaIndex"]
        P2["Snowflake Openflow<br/>ex-Datavolo"]
    end
    subgraph DATA["Storage and data platform"]
        D1["VAST Data<br/>DataBase, InsightEngine"]
        D2["Hammerspace, WEKA, DDN"]
        D3["Everpure, NetApp<br/>public incumbents"]
    end
    DATA --> PROC
    PROC --> RET
    PROC --> EVAL
    RET --> APPS
    EVAL --> APPS
    V4 -.->|"absorbs"| V1
    D1 -.->|"moves up into"| RET
    D3 -.->|"moves up into"| PROC
```

*Figure 32.3 — The AI-data-infrastructure landscape (author's map). The pure plays sit in the middle layers; the platforms below and above are expanding into them. Chroma is shown in its old layer; from late 2026 it becomes part of an application platform (Replit).*

### (A) Vector databases

A vector database stores [embeddings](../glossary.md#embedding) and answers "find the k most similar items" using an [approximate nearest neighbor](../glossary.md#approximate-nearest-neighbor) index (HNSW graphs, IVF partitions, DiskANN-style flash graphs; see [Ch 18](../03-ai-data-stack/ch18-embeddings-and-vector-search.md)). The engineering contest is about three things: memory cost per stored vector, filtered-search quality (similarity plus metadata predicates), and freshness under continuous writes.

- **Pinecone** is closed-source and fully managed. Its serverless architecture, launched in early 2024, separates storage (index files on cloud object storage) from compute and bills per read unit, write unit and stored GB.[^tk-pinecone-serverless] In September 2025 Ash Ashutosh, previously founder of Actifio and an executive at Google, became CEO; founder Edo Liberty became Chief Scientist.[^pinecone-ceo] The company was press-reported to have explored a sale in 2025; we found no announced transaction or new priced round through 2026-12-03.[^tk-pinecone-sale] Its 2026 product moves show a company repositioning away from "vector database": **Nexus**, a "knowledge engine" for agents (generally available 2026-08-06), bring-your-own-cloud deployment (GA 2026-09-23), and **pg_pinecone**, an open-source extension that brings Pinecone search to Postgres data (2026-10-27). Three days after Chroma's announcement it published a guide to migrating off Chroma Cloud. Its company boilerplate cites 10,000+ customers (company-stated).[^pinecone-2026]
- **Weaviate, Qdrant and Zilliz** are open core: an Apache-licensed engine that developers run for free, plus a managed cloud, hybrid "bring your own cloud" ([BYOC](../glossary.md#bring-your-own-cloud)) deployments and enterprise features. Qdrant raised a $50M Series B in March 2026 led by AVP, taking total funding to about $88M.[^qdrant-b] Zilliz commercialises Milvus, the most widely deployed open-source engine at large scale; its last confirmed round was a $60M Series B extension in 2022.[^zilliz-b]
- **Chroma** started as an embedded, developer-first store, raised an $18M seed in April 2023, and added a hosted service, Chroma Cloud, built on object storage.[^tk-chroma] On 2026-10-23 it announced it would join **Replit** (terms undisclosed). Chroma Cloud is being wound down over 60 days: writes stopped on 2026-11-22 and reads stop on 2026-12-22. Self-hosted ChromaDB stays Apache 2.0, and Replit says it will contribute upstream.[^chroma-replit] The deal is evidence for this chapter's thesis. The most-downloaded prototype store of the RAG era was worth more as a feature inside an agent-building platform than as a standalone cloud business, and the buyer chose to switch off the revenue line rather than run it.
- **LanceDB and turbopuffer** are the new design. Both treat object storage as the primary home of the index and cache hot data on local NVMe. LanceDB is built on the open [Lance](../glossary.md#lance) columnar format, which targets fast random access for multimodal training and retrieval data.[^lance-paper] It raised a $30M Series A in June 2025.[^lancedb-a] turbopuffer, founded in 2023, sells an object-storage-first search engine. In December 2025 it took an undisclosed round from existing backer Lachy Groom and new investor Thrive Capital. Coverage named Anthropic, Atlassian, Cursor and Notion as customers, and the CEO said sales grew tenfold in 2025 (press-reported). Aggregator reports of a ~$100M run-rate and profitability by March 2026 are unconfirmed [VERIFY: turbopuffer run-rate].[^tk-turbopuffer][^turbopuffer-25]

> **Bridge: standalone DRAM makers vs integrated memory controllers.** In the early 2000s the memory controller sat on a separate northbridge chip, and chipset vendors made a living there. AMD (2003) and then Intel (2008) moved the controller onto the CPU die, and most independent chipset businesses disappeared. DRAM makers survived because they owned something the CPU vendor could not integrate: process technology and fab scale for the memory itself. Vector search is the memory controller of the RAG stack. The function is being integrated into every database and into S3. Standalone vendors survive only if, like the DRAM makers, they own a scale or cost advantage the integrator cannot copy. For vector databases that means the cheapest way to store and serve billions of vectors, not a better API.

### (B) Unstructured data and ETL for AI

Most enterprise knowledge sits in PDFs, slide decks, scanned forms and emails. Before any of it can be embedded, it has to be parsed (text, tables, layout, images), cleaned and split into chunks with metadata ([Ch 17](../03-ai-data-stack/ch17-unstructured-data-processing.md)). The hard part is tables and multi-column layouts, where a wrong reading order silently corrupts retrieval.

- **Unstructured** offers open-source partitioning libraries and a paid serverless pipeline with connectors to sources and vector stores. It raised a $40M Series B in March 2024; a Contrary Research estimate (not a reported figure) puts its valuation near $230M.[^unstructured-b]
- **Reducto** uses vision-language models plus layout models to parse complex documents and sells per-page API access to enterprises and AI application builders. It raised a $24.5M Series A (2025) and a $75M Series B led by Andreessen Horowitz in October 2025, about $108M in total.[^reducto-b]
- **LlamaIndex** grew from an open-source RAG framework into LlamaCloud and LlamaParse, a hosted parsing and indexing service.[^tk-llamaindex]
- **Datavolo**, founded by the creators of Apache NiFi, built multimodal ingestion pipelines. Snowflake bought it in November 2024 and relaunched it as **Openflow**.[^datavolo]
- **Vectara** and **Contextual AI** sell end-to-end RAG platforms (parse, index, retrieve, generate with grounding checks). Contextual AI's CEO, Douwe Kiela, co-authored the original 2020 RAG paper.[^tk-rag-platforms]

### (C) Training data and labeling

Frontier labs buy three kinds of data work: preference judgments for RLHF, expert-written demonstrations and reasoning traces (coding, maths, law, medicine), and evaluation sets. The industry has moved from low-cost crowd annotation to **[expert data](../glossary.md#expert-data)**, where the input is a PhD or a senior engineer paid by the hour. Ch 20 covers the supply chain; here we focus on the businesses.

- **Scale AI** combined a large contractor workforce (Remotasks/Outlier) with tooling and government work. Meta's June 2025 investment of ~$14.3B bought a 49% non-voting stake and brought founder-CEO Alexandr Wang to Meta's superintelligence effort; Jason Droege became interim CEO.[^meta-scale] Press reports said Google, OpenAI and others then reduced or ended work with Scale, and in July 2025 Scale cut about 14% of staff.[^tk-scale-after] On 2026-07-30 Scale named Francis deSouza, a former Google Cloud COO and Illumina CEO, as its permanent CEO from 2026-08-10, with Droege staying on through the transition.[^scale-ceo] We found no new priced round or tender for Scale in 2026; secondary-market aggregators quote implied values of roughly $11–14B, well below the Meta-implied $29B, but those are low-reliability estimates, not marks.[^scale-secondary]
- **Surge AI**, bootstrapped by Edwin Chen, was press-reported to have passed $1B of revenue in 2024 and to be in talks in July 2025 to raise at up to a $25B valuation.[^surge-bbg][^tk-surge-rev]
- **Mercor** runs a marketplace that recruits and pays domain experts for labs. It raised at a $2B valuation in February 2025 and a $350M Series C at $10B in October 2025 (company-confirmed).[^tk-mercor] On 2026-11-10 it announced a **$750M Series D at $20B** (company-stated; Reuters reported the terms from Mercor's statement, and investors did not confirm them). Reuters lists Benchmark, Felicis, Fundomo, Nvidia and Apollo-affiliated funds among the investors. No lead was named, pre- versus post-money was not specified, and part of the round funded an employee tender of undisclosed size. Mercor disclosed no new revenue figure.[^mercor-d]
- **Snorkel AI** moved from programmatic labeling software toward expert data services. It raised $100M at $1.3B in May 2025 and then $350M at $3.5B in September 2026 (Insight Partners and S32), citing a revenue run-rate of about $375M (all company-stated; Reuters reported >$350M).[^snorkel] At ~9x run-rate it is priced well below the software-style marks above, closer to what a services mix would justify. **Turing** moved from developer staffing to coding and reasoning data for labs.[^tk-snorkel-turing]

### (D) AI data infrastructure

This group started in storage and now sells itself as the data layer for AI factories. The storage mechanics are in the companion *Everpure Tech Atlas*; the strategic question here is how far up the stack each company is going.

- **VAST Data** built its storage on a **[disaggregated shared-everything](../glossary.md#disaggregated-shared-everything)** (DASE) architecture: stateless servers ("CNodes") access all NVMe flash enclosures over an NVMe fabric, so capacity and performance scale independently. On that base VAST added the **VAST DataBase** (a tabular store inside the same system), a **DataEngine** for event triggers and functions, and an **InsightEngine** that embeds and indexes data as it lands, built with NVIDIA. In 2025 it began calling the whole stack an "AI operating system".[^tk-vast-products] It raised $118M at $9.1B in December 2023 and about $1B at $30B in April 2026, roughly half of it secondary, with NVIDIA participating. Alongside the Series F it stated **more than $500M of committed ARR** exiting its FY2026, more than $4B of cumulative bookings and positive free cash flow (all company-stated, unaudited).[^vast-e][^vast-f] GPU clouds are its signature customers; a large multi-year CoreWeave agreement was reported in late 2025.[^tk-vast-cw] In February 2026 VAST added **CNode-X**, servers that put GPUs inside its storage cluster, sold first through Cisco and Supermicro, with HPE and Lenovo developing their own CNodes.[^vast-oem] We found no new round or IPO filing for VAST between mid-October and 2026-12-03.[^pf]
- **Hammerspace** sells software, not boxes. Its global data platform presents one [global namespace](../glossary.md#global-namespace) across existing storage silos and clouds and serves GPU servers through the standard Linux [parallel NFS](../glossary.md#parallel-nfs) client, so no proprietary client is needed. It raised a $100M Series B led by Altimeter in April 2025 at a valuation the company put "over $500M".[^hammerspace-b][^tk-hammerspace-tech]
- **WEKA** (parallel file system, rebranded around "NeuralMesh" in 2025) and **DDN** (EXAScaler for HPC, Infinia object store for AI) are the other private specialists. DDN took a Blackstone investment in early 2025.[^tk-weka-ddn] In July 2026 WEKA launched NeuralMesh 6 and its first WEKA-branded hardware, aimed at agentic and inference workloads, with GA planned for the second half of 2026 (company-stated).[^weka-nm6] We found no new priced round for WEKA (last mark $1.6B, May 2024) or a confirmed one for Hammerspace in 2026.[^pf]
- **NetApp** announced a disaggregated all-flash system (AFX) and an "AI Data Engine" in 2025, bought DataPelago, a GPU-accelerated data-processing startup, in July 2026, and completed the purchase of **PEAK:AIO**, a UK software-defined AI storage company working on scale-out metadata and parallel NFS, on about 2026-11-02 (terms undisclosed).[^tk-netapp-afx][^datapelago][^peakaio] It reported Q2 FY2027 revenue of $2.30B, up 35% (GAAP; quarter ended 2026-10-30), and launched NetApp Novus for GPU-heavy AI infrastructure providers.[^ntap-q2]
- **Everpure** launched Enterprise Data Cloud (June 2025), closed the $125M 1touch acquisition (May 2026), relaunched it as Data Intelligence, and shipped **Data Stream**, which vectorises data for AI pipelines on FlashBlade and NVIDIA GPUs using the NVIDIA AI Data Platform reference design (June 2026).[^edc][^1touch][^everpure-ds] A 2026-09-30 release, with availability stated for October 2026, added a native **[Model Context Protocol](../glossary.md#model-context-protocol)** (MCP) interface to Data Intelligence, so agents and security tools can query live data catalogs and see each dataset's sensitivity class. It also added **PureKVA** on FlashBlade, which stages a model's [KV cache](../glossary.md#kv-cache) (its working context) into GPU memory; Everpure claims up to 20x faster time-to-first-token (vendor claim).[^ep-dm]

> **Bridge: a memory vendor moving into compute-in-memory.** Samsung's HBM-PIM and SK hynix's AiM put simple arithmetic units next to DRAM banks, because moving data to the processor costs more energy than the arithmetic itself. The technology works, but adoption has been slow: the host vendor (CPU or GPU) controls the programming model, and software must be rewritten to use it. VAST's DataEngine and InsightEngine, and Everpure's Data Stream, are the storage version of [compute-in-memory](../glossary.md#compute-in-memory): run embedding, filtering and triggers where the data sits. The same constraint applies. NVIDIA, Databricks and Snowflake control the AI programming model, so storage-side compute succeeds where it plugs into their frameworks (NVIDIA AI Data Platform, OpenSharing, Iceberg), not where it asks developers to adopt a new one.

### (E) Enterprise AI search and context

**Glean**, founded in 2019 by Arvind Jain (a Rubrik co-founder), indexes a company's SaaS applications, documents and chat with permission-aware connectors, and layers an assistant and agents on top. It is the leading independent "context layer" for knowledge workers. It raised $150M at a $7.2B valuation in June 2025 (press-reported) and cited ~$300M ARR in May 2026 (company-stated).[^glean]

## How it makes money

| Group | Pricing unit | What drives gross margin | Margin direction | Main pricing pressure |
|---|---|---|---|---|
| (A) Vector DBs | Read/write units and GB-stored (serverless); pods or nodes; enterprise BYOC licences | Where the index lives (RAM vs NVMe vs object storage); multi-tenant packing | Improving for object-storage-native designs | pgvector (free), S3 Vectors, bundled vector search in every database |
| (B) ETL for AI | Per page or per document; platform subscription | Model inference cost per page (vision-language models are expensive) | Pressured until model costs fall | Hyperscaler document AI services; frontier models reading files natively |
| (C) Labeling | Per task or per hour, plus margin over contractor pay | Contractor cost pass-through; utilisation of expert pools | Low and services-like | Lab insourcing; marketplaces bidding up expert pay |
| (D) AI data infra | Software licence per TB or per node; subscriptions; some appliance revenue | Software share of the bill vs hardware pass-through | High when software-only (Hammerspace) or licence-led (VAST) | NVIDIA reference designs commoditise the base layer |
| (E) Enterprise search | Per seat per month | Indexing compute and LLM inference per query | Pressured by inference cost | Microsoft Copilot, Google Gemini Enterprise and data-platform agents bundled into existing suites |

*Figure 32.4 — Unit economics by group (author synthesis from public pricing pages and filings). Only the infrastructure group has software-like margins at scale; labeling is a services business with a software multiple.*

**Vector databases: a worked example of pricing compression.** Take 100 million documents chunked and embedded at 1,024 dimensions in 32-bit floats. That is 100M × 1,024 × 4 bytes ≈ 410 GB of raw vectors before index overhead (our arithmetic). Held in RAM on cloud instances, an HNSW index of that size needs several large memory-optimised servers running all month. Held as files on object storage at S3 Standard's list price of about $0.023 per GB-month, the same 410 GB costs roughly $9 a month to store, and compute is paid only when queries arrive.[^tk-s3-price] The object-storage-native designs (Pinecone serverless, turbopuffer, LanceDB, S3 Vectors) accept higher tail latency, typically tens to ~100 ms rather than single-digit ms, in exchange for one to two orders of magnitude lower storage cost (estimate).[^s3-vectors] Once AWS sells that trade-off as a native S3 feature, a standalone vendor's price ceiling for "cheap, large, good-enough" retrieval falls to roughly what S3 charges. What remains billable is low-latency serving, filtered and [hybrid search](../glossary.md#hybrid-search) quality, multi-tenancy at scale, and operations.

**Open core vs closed serverless.** Open-core vendors (Weaviate, Qdrant, Zilliz, Chroma, LanceDB) win adoption cheaply, since developers download the engine, but they convert only a small share of users to paid cloud or enterprise plans, and a hyperscaler can host the same engine (see [Ch 38](../05-business-and-economics/ch38-open-source-strategy.md)). Closed serverless vendors (Pinecone, turbopuffer) capture every query but must win against a free default (pgvector) on every new project.

**Labeling: services revenue, software valuation.** A labeling company's revenue is mostly what it pays experts plus a margin. Gross margins therefore look like a staffing firm's, not a software firm's. That is an inference from the business model: Scale, Surge and Mercor are private and publish no audited gross margins, and none disclosed one with its 2025–26 rounds. Revenue is also concentrated: a few frontier labs account for most of the spend, so one lost lab can remove a large share of revenue in a quarter. The valuation case rests on growth and on the claim that the data, tooling and evaluation know-how compound into a moat.

**Infrastructure: licence-led software on someone else's hardware.** VAST and Hammerspace sell software that runs on servers built by partners, which keeps hardware pass-through off (or low in) their revenue line and supports software-like gross margins. The incumbents (Everpure, NetApp) sell integrated systems with subscriptions. Everpure's GAAP gross margin was 68.4% in Q2 FY2027 (quarter ended 2026-08-02) and 68.0% in Q3 FY2027 (quarter ended 2026-11-01; 69.2% non-GAAP), down from 74.1% non-GAAP a year earlier. Product revenue (+77%, 67.3% non-GAAP product margin) outgrew subscription services (+19%, 72.6%), so the mix shifted toward hardware (our reading). NetApp's non-GAAP gross margin fell to 66.5% in its October quarter. In both cases, AI hardware demand is lifting revenue faster than margin.[^everpure-comps][^ep-q3][^ntap-q2]

## Financials

None of the private companies here publishes audited financials. What exists is a series of private marks and company-stated run-rates, usually disclosed alongside a fundraise. The two charts below show what the dataset holds.

![Bar chart of vector-database funding rounds from 2022 to 2026: Zilliz 60M dollars in 2022, Chroma 18M, Weaviate 50M and Pinecone 100M in 2023, Qdrant 28M in 2024, LanceDB 30M in 2025 and Qdrant 50M in 2026](../assets/charts/vector_db_funding.png)

*Figure 32.5 — Vector-database rounds stayed small, between $18M and $100M, and no pure play has priced an up-round above Pinecone's 2023 $750M mark in the dataset. One of the seven rounds shown (Chroma's 2023 seed) has since ended in an absorption by Replit. Source: `data/private_funding.csv`.*

![Horizontal bar chart of the latest private valuation marks for data and AI-data companies, led by VAST Data at 30B dollars, Scale AI at 29B, Mercor at 20B, Modal Labs at 15.8B and ClickHouse at 15B dollars, with Cyera at 12B and Glean at 7.2B dollars](../assets/charts/private_marks_latest.png)

*Figure 32.6 — Excluding Databricks, AI-native companies hold three of the four largest private marks in the data universe: VAST Data (infrastructure), Scale AI and Mercor (training data). Modal (AI compute, $15.75B shown rounded) is the fourth. Several 2021–2022 marks (Fivetran, Collibra, Cockroach Labs) are stale, and Eon's $7B (Dec 2026) rests on secondary reports only [VERIFY: Eon Series E]. Source: `data/private_funding.csv`.*

**Reading the marks.**

- **VAST Data, $30B (Apr 2026, company-stated).** About half the $1B round was a secondary sale by existing holders, so the new money into the company was about $500M.[^vast-f] A [secondary sale](../glossary.md#secondary-sale) at a headline price says less about primary demand than a fully primary round does. VAST's own scale marker at the round was more than $500M of committed ARR (company-stated). That puts the mark at up to ~60x committed ARR (our arithmetic), and committed ARR is a contract metric, not recognised revenue.[^vast-f] For scale, Everpure's market capitalisation was ~$37.2B on 2026-12-02 (down from ~$43.8B on 2026-10-01) against FY2027 revenue guidance of $5.20–5.21B, about 7.0x EV/NTM revenue on the dataset's FY-guide basis.[^everpure-comps] On headline numbers the private market now values VAST at roughly four-fifths of Everpure's public market cap. The bases differ: VAST's figure is a preferred-share post-money set partly by secondary sales, Everpure's is a traded common-equity value, and only Everpure's revenue is audited.
- **Mercor, $20B (Nov 2026, company-stated).** The mark doubled in about 13 months, but it came with no revenue figure. Mercor did not say whether $20B is pre- or post-money, and part of the round was an employee tender.[^mercor-d] Treat it as evidence that labs still pay up for expert data, not as a priced multiple.
- **Modal Labs, $15.75B (Oct 2026, press-reported post-money).** Modal sells serverless GPU compute, inference and sandboxes rather than data, but it is the clearest AI-infrastructure comparable with a stated run-rate. It cited an annualised run-rate above $1B, up from ~$300M in May 2026 (company-stated), which puts the round at about 16x run-rate (our arithmetic). That is a quarter of VAST's multiple on committed ARR.[^modal-d]
- **Scale AI, ~$29B implied (Jun 2025, press-reported).** Meta's price was set for a non-voting minority stake that also bought a CEO. It is not a clean arm's-length mark for the remaining business, which then lost customers.[^meta-scale][^tk-scale-after]
- **Glean, $7.2B (Jun 2025, press-reported).** At ~$300M company-stated ARR in May 2026, the June 2025 mark is ~24x current ARR (our arithmetic, estimate) and probably below what a 2026 round would price if growth held.[^glean]
- **Pinecone, $750M (Apr 2023, press-reported).** No priced round followed in more than three years, during which the category's prices compressed. A sale below the last preferred price would put the [liquidation preference](../glossary.md#liquidation-preference) stack ahead of common shareholders and employees.[^pinecone-b]
- **Hammerspace, ">$500M" (Apr 2025, company-stated).** A floor rather than a precise post-money.[^hammerspace-b]
- **LangChain, $3B (Nov 2026, company-stated).** The agent-framework company behind LangSmith raised a $300M Series C led by CapitalG. MongoDB Ventures and Salesforce Ventures were among the new investors. LangChain said more than 7,000 organisations use LangSmith but disclosed no ARR.[^langchain-c] Database vendors and application vendors are investing in the orchestration layer that decides which store an agent queries.

**The autumn 2026 re-marks, side by side.** Between October and mid-November 2026 three AI-infrastructure companies re-priced sharply while the vector-database cohort did not price at all.

| Company | Layer | Prior mark (date) | New mark (date, basis) | Step-up | Scale marker disclosed (label) |
|---|---|---|---|---|---|
| Modal Labs | AI compute and inference | $4.65B (May 2026) | $15.75B (Oct 2026, press-reported post-money) | ~3.4x in ~5 months | >$1B annualised run-rate (company-stated) |
| Mercor | Expert training data | $10B (Oct 2025) | $20B (Nov 2026, company-stated) | ~2.0x in ~13 months | None disclosed |
| LangChain | Agent framework and LLMOps | $1.25B (Oct 2025) | $3B (Nov 2026, company-stated) | ~2.4x in ~13 months | >7,000 LangSmith organisations (company-stated) |
| Cyera (for contrast, see [Ch 33](ch33-governance-catalog-security-companies.md)) | Data security | $12B (Jun 2026) | "Over $12B" (Sep 2026 extension, company-stated) | Flat | Not disclosed |
| Pinecone (for contrast) | Vector database | $750M (Apr 2023) | No priced round since | n/a | 10,000+ customers (company-stated) |

*Figure 32.7 — Re-marks, October–November 2026. The money went to compute, expert data and agent orchestration, the layers that grew with agent usage, while the retrieval store in the middle did not reprice. Step-ups are our arithmetic on the marks shown. Sources: `data/private_funding.csv`.[^modal-d][^mercor-d][^langchain-c][^pinecone-2026][^pf]*

## Customers and go-to-market

**Vector databases** sell bottom-up. A developer starts on a free tier or open-source build, the project goes to production, and a platform team later negotiates an enterprise contract or BYOC deployment. Cloud marketplaces matter because they let customers burn committed cloud spend. The weakness of this motion is that the same developer can start on pgvector or MongoDB Atlas Vector Search already in the stack, and many do; MongoDB bought Voyage AI precisely to make its built-in option good enough.[^voyage]

**ETL-for-AI vendors** sell to two buyers: AI application startups that call the parsing API (high volume, price-sensitive) and enterprise data teams that need governed pipelines (smaller volume, higher price). The second buyer increasingly gets the capability inside Snowflake (Openflow, Document AI) or Databricks, so standalone vendors win where accuracy on hard documents is visibly better.[^datavolo]

**Labeling companies** sell to perhaps ten serious buyers: the frontier labs, hyperscalers and a few large enterprises and governments. Contracts are large, project-based and can be cancelled quickly. Trust is the product: labs send unreleased model outputs and evaluation plans to these vendors, so a perceived conflict (such as a competitor owning 49%) is a commercial event, not just a governance one.[^tk-scale-after]

**AI data infrastructure** sells top-down into AI factories, GPU clouds, national labs and large enterprises, usually alongside NVIDIA's reference designs. Certification in NVIDIA programmes and placement in GPU-cloud builds are the main channel. VAST also sells through server OEM partners: Cisco and Supermicro were the first to sell its CNode-X GPU servers in 2026, and HPE and Lenovo are developing their own CNodes.[^vast-oem] Databricks named VAST Data among storage vendors coming to its Storage Ecosystem after launch partners Everpure, MinIO and Qumulo.[^storage-eco]

**Glean** sells top-down to CIOs on a per-seat basis and competes for the same budget line as Microsoft Copilot and Google's enterprise agents.[^glean]

## M&A and investments

| Date | Acquirer / investor | Target | Value (basis) | Rationale | Outcome |
|---|---|---|---|---|---|
| 2024-03 | Databricks | Lilac | Undisclosed | Curate unstructured text for GenAI | Team joined Mosaic AI[^lilac] |
| 2024-06 | OpenAI | Rockset | Undisclosed | Real-time indexing for retrieval | External service wound down (customers moved off by late 2024)[^rockset] |
| 2024-11 | Snowflake | Datavolo | Undisclosed | Multimodal ingestion (NiFi) | Became Snowflake Openflow[^datavolo] |
| 2025-02 | MongoDB | Voyage AI | $220M (disclosed) | Embedding and reranking models inside Atlas | Integrated into Atlas Vector Search[^voyage] |
| 2025-02 | IBM | DataStax | Undisclosed | Astra DB vector/NoSQL plus Langflow for watsonx | Closed 2025-05-28[^datastax] |
| 2025-03 | CoreWeave | Weights & Biases | ~$1.7B (press-reported) | GPU cloud adds the ML developer layer | Closed 2025-05-05[^cw-wb] |
| 2025-03 | NVIDIA | Gretel | Undisclosed (nine figures, press-reported) | Synthetic training data | ~80 staff joined NVIDIA[^gretel] |
| 2025-06 | Meta | Scale AI (49%, non-voting) | ~$14.3B (press-reported) | Talent and data capacity for Meta's superintelligence lab | CEO left for Meta; customers pulled back[^meta-scale] |
| 2025-08 | Databricks | Tecton (assets) | Undisclosed | Real-time feature serving for agents | Asset deal[^tecton] |
| 2026-02 | Everpure | 1touch | $125M (disclosed cash) | Data discovery, classification and semantic context | Closed 2026-05-07; now Data Intelligence[^1touch] |
| 2026-06 | NVIDIA | Kumo AI | ~$400M (press-reported) | Relational foundation models that predict directly on business tables | Closed[^kumo] |
| 2026-07 | NetApp | DataPelago | Undisclosed | GPU-accelerated data processing at the storage layer | Runs as a subsidiary[^datapelago] |
| 2026-07 | Nscale | Anyscale | $1.65B in Nscale equity (disclosed in Nscale's S-1) | GPU cloud adds the Ray compute layer | Pending; closing tied to Nscale's IPO (S-1/A filed 2026-11-12)[^anyscale] |
| 2026-09 | NetApp | PEAK:AIO | Undisclosed | Scale-out metadata and parallel-NFS namespace for GPU clusters | Completed ~2026-11-02[^peakaio] |
| 2026-10 | Replit | Chroma | Undisclosed | ChromaDB as the "context layer" for Replit's enterprise agents | Announced 2026-10-23; Chroma Cloud reads end 2026-12-22; OSS continues[^chroma-replit] |

*Figure 32.8 — AI-data deals 2024–2026. Buyers are data platforms, databases, GPU clouds, chip makers, storage vendors and, for the first time, an application platform (Replit). No pure-play vector database has been bought by a hyperscaler. Source: `data/ma_deals.csv`.*

Four patterns stand out. First, **GPU clouds are buying the software layer above them** (CoreWeave–W&B, Nscale–Anyscale), the same logic as a foundry adding design services. Second, **database and data-platform vendors buy the retrieval and ingestion pieces** rather than the standalone vector databases: the embedding model (Voyage) and the pipeline (Datavolo) were worth more to them than another index. Third, **storage vendors are buying metadata and processing software** priced in the low hundreds of millions or less (1touch at $125M; DataPelago and PEAK:AIO undisclosed), not $1B+ platforms.[^1touch][^datapelago][^peakaio] For scale, 1touch's $125M was about 0.3% of Everpure's ~$37.2B market cap on 2026-12-02 (our arithmetic): a capability tuck-in, not a bet-the-company move, and nothing in the public record says more about Everpure's intentions than that.[^everpure-comps] Fourth, **vector-database exits look like absorptions**. The first one, Chroma, went to an application platform at an undisclosed price, and the buyer closed the hosted service. Founders and preferred holders in the cohort should expect the same: team-and-engine deals rather than revenue multiples.[^chroma-replit]

> **Bridge: a foundry customer taking equity in a key supplier.** In 2012 Intel, TSMC and Samsung bought minority stakes in ASML to fund EUV development. ASML stayed neutral and became more valuable, for two reasons: the stakes were capped and passive, and no customer could substitute for ASML's tools.[^tk-asml] Meta–Scale fails both tests. The stake was 49%, the founder moved to the investor, and labeling is substitutable: Surge, Mercor and in-house teams could absorb the work. A supplier in a concentrated market can take strategic equity safely only when it is irreplaceable and the investor is visibly passive.

## Competitive position

| Company | Group | Founded | Latest round / valuation (date, basis) | Model | Open source? | Differentiation | Absorption risk |
|---|---|---|---|---|---|---|---|
| Pinecone | A | 2019 | $100M Series B at $750M (Apr 2023, press-reported) | Closed serverless SaaS plus BYOC; Nexus "knowledge engine" | No (pg_pinecone extension is open source) | First mover; managed serverless at scale | High |
| Weaviate | A | 2019 | $50M Series B (Apr 2023, valuation undisclosed) | Open core + cloud | Yes (BSD-3) | Hybrid search, modules, BYOC | High |
| Qdrant | A | 2021 | $50M Series B (Mar 2026, undisclosed) | Open core + cloud | Yes (Apache 2.0) | Rust engine; filtering and quantisation; edge | Medium–high |
| Zilliz / Milvus | A | 2017 | $60M Series B extension (2022, undisclosed) | Open core + cloud | Yes (Apache 2.0, LF AI & Data) | Billion-scale distributed engine; GPU indexes | Medium–high |
| Chroma | A | 2022 | $18M seed (Apr 2023, press-reported); joining Replit (Oct 2026, undisclosed) | Open source; hosted cloud winding down | Yes (Apache 2.0) | Developer default for prototypes | Realised: absorbed by an app platform |
| LanceDB | A | 2022 | $30M Series A (Jun 2025, undisclosed) | Open source + cloud | Yes (Apache 2.0) | Lance format for multimodal data on object storage | Medium |
| turbopuffer | A | 2023 | Undisclosed round (Dec 2025; Lachy Groom, Thrive Capital; press-reported) | Closed serverless | No | Object-storage-first cost structure | Medium |
| Unstructured | B | 2022 | $40M Series B (Mar 2024, ~$230M est.) | Open core + serverless API | Yes (library) | Connectors and partitioning breadth | High |
| Reducto | B | 2023 | $75M Series B (Oct 2025, undisclosed) | Per-page API | No | Accuracy on complex layouts | Medium–high |
| LlamaIndex | B | 2022 | $19M Series A (Mar 2025, Norwest-led, valuation undisclosed) | OSS framework + LlamaCloud | Yes (framework) | Developer mindshare in RAG/agents | High |
| Scale AI | C | 2016 | ~$29B implied (Jun 2025, press-reported) | Data services + government | No | Scale, tooling, defence work | Medium (insourcing) |
| Surge AI | C | 2020 | Talks up to $25B (Jul 2025, press-reported) | Expert data services | No | Quality reputation with labs | Medium |
| Mercor | C | 2023 | $750M Series D at $20B (Nov 2026, company-stated) | Expert marketplace | No | Recruiting engine for experts | Medium |
| VAST Data | D | 2016 | ~$1B Series F at $30B (Apr 2026, company-stated) | Software licence + subscription | No | DASE plus database and AI engines | Low–medium |
| Hammerspace | D | 2018 | $100M Series B, >$500M (Apr 2025, company-stated) | Software licence | Uses standard Linux NFS client | Global namespace over existing storage | Medium |
| Glean | E | 2019 | $150M Series F at $7.2B (Jun 2025, press-reported) | Per-seat SaaS | No | Permission-aware connectors across SaaS | Medium–high |

*Figure 32.9 — Grouped comparison of 16 AI-native data companies. Founding years and licences are from company materials and settled pre-2025 background knowledge (reviewer-checked, not re-retrieved live); absorption risk is author judgment, except for Chroma, where it has happened. Funding: `data/private_funding.csv`.[^pf][^tk-origins][^chroma-replit][^turbopuffer-25][^mercor-d][^pinecone-2026]*

```mermaid
quadrantChart
    title Absorption risk vs differentiation (author judgment)
    x-axis Low differentiation --> High differentiation
    y-axis Low absorption risk --> High absorption risk
    quadrant-1 Differentiated but exposed
    quadrant-2 Feature at risk
    quadrant-3 Niche but safe
    quadrant-4 Durable platforms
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

*Figure 32.10 — Positioning (author judgment, not measured data). Most of the middle-layer pure plays sit in the "feature at risk" quadrant; only infrastructure with deep engineering and expert-data suppliers with a quality brand sit toward "durable". Chroma is plotted at its pre-deal position; its October 2026 move to Replit is the first case of the top-left quadrant playing out.*

**Who is winning, group by group.**

- **(A) Vector DBs:** the *capability* is winning and the *category* is losing. The likely survivors are the engines with a structural cost edge (object-storage-native designs such as turbopuffer and LanceDB), the open-source standard at billion scale (Milvus), and whichever managed service ends up inside a larger platform. The Chroma deal adds a buyer type: application and agent platforms that want retrieval as built-in memory. The survivors' own moves point the same way. Pinecone now sells a "knowledge engine" and ships a Postgres extension, which is a bid to sit above pgvector rather than compete with it.[^chroma-replit][^pinecone-2026] Likely acquirers: database vendors (MongoDB with Voyage AI and IBM with DataStax have bought in this area), data platforms, agent and app platforms, observability and search vendors, and storage vendors seeking a vector-on-flash story.
- **(B) ETL for AI:** accuracy leaders (Reducto) are winning enterprise deals today. The long-run risk is that parsing becomes a model capability. Likely acquirers: Snowflake and Databricks (both buy ingestion), Fivetran–dbt, hyperscalers and storage vendors adding "AI-ready data" pipelines.
- **(C) Labeling:** quality and neutrality are winning. Surge and Mercor gained from Scale's loss of neutrality, and Mercor's $20B round in November 2026 put a priced mark on that shift.[^mercor-d] Full acquisitions by labs are unlikely because they would recreate Scale's conflict; minority stakes and acquihires are more likely.
- **(D) AI data infrastructure:** VAST is winning the GPU-cloud segment and the valuation contest. Its scale makes an IPO a more likely path than a sale. Hammerspace and WEKA are plausible targets for storage OEMs or server makers.
- **(E) Glean:** winning among independents, but the large suites (Microsoft, Google, Salesforce, ServiceNow) and data platforms (Snowflake CoWork, Databricks Genie One) all sell an "enterprise context" story to the same CIO. Logical acquirers would be application-suite vendors; none has been reported.

## Why it's winning / bull case

1. **Data, not models, becomes the scarce input.** As model quality converges, the advantage moves to proprietary data, its preparation and its retrieval. Every group here sells a piece of that, and enterprise AI budgets are still growing.
2. **Infrastructure scale is real.** VAST's step from $9.1B to $30B in about 28 months (December 2023 to April 2026), with NVIDIA participating, shows that GPU buyers pay for data platforms that keep accelerators busy.[^vast-e][^vast-f] Storage-born platforms own the bytes, which is the hardest thing for an upper layer to replicate.
3. **Expert data is a growing, not shrinking, market.** Reasoning models and agents need expert demonstrations and evaluations that cannot be scraped. The bidding for Surge, Mercor's $20B round and Meta's price for Scale imply that labs see this as a multi-year spend.[^surge-bbg][^mercor-d][^meta-scale]
4. **Object-storage-native retrieval can win on cost.** If vector search becomes a storage-cost problem, designs built on object storage can undercut RAM-based incumbents and run anywhere an S3 API exists, including on-prem flash.
5. **Acquirers are active and well funded.** Databases, data platforms, GPU clouds and storage vendors have all paid for AI-data capabilities since 2024, which supports exit values even for companies that cannot stand alone.

## Risks / bear case and open questions

1. **Absorption.** Vector search is in S3, Postgres, MongoDB and every data platform; parsing is in Snowflake, Databricks and the hyperscalers; enterprise search is in Microsoft 365 and Google Workspace. Standalone vendors must be visibly better on cost or quality every year.[^s3-vectors][^voyage][^datavolo]
2. **Stale preferred marks.** Pinecone ($750M, 2023), Weaviate and Zilliz have not priced an up-round in years. Exits below the last preferred price leave little for common holders.[^pinecone-b]
3. **Customer concentration and neutrality in labeling.** A handful of labs buy most expert data, and labs can insource. Scale's experience shows a single equity deal can move share overnight.[^tk-scale-after]
4. **NVIDIA as the standard-setter.** The NVIDIA AI Data Platform reference design gives every storage vendor the same blueprint. That helps adoption but erodes differentiation, and NVIDIA's own investments (VAST) and acquisitions (Gretel, Run:ai) show it can pick winners.[^vast-f][^gretel][^nvidia-aidp]
5. **Run-rate opacity.** The few revenue figures available are company-stated or press-reported run-rates disclosed around fundraises. Mercor's $20B round came with none.
6. **Hosted-service risk for customers.** Chroma Cloud customers had 30 days to stop writing and 60 days to move reads. A vendor exit can become an outage for the buyer. Enterprise buyers will price that risk into contracts with the remaining independents, through data-export rights, escrow and BYOC.[^chroma-replit]
7. **Open questions.** Does Pinecone sell, and to whom? We found no sale or new priced round through 2026-12-03, only product moves (Nexus, BYOC, pg_pinecone). Does VAST file for an IPO, and what does its gross margin look like under audit? Does Scale stabilise under Francis deSouza, its CEO since August 2026? Do frontier models make document parsing a commodity within two years?[^pinecone-2026][^scale-ceo]

## Relevance to Everpure

> **Storage bridge.** VAST, Hammerspace, WEKA, DDN, NetApp and Everpure all serve the same AI factories. The differences in storage architecture (DASE, parallel NFS, parallel file systems, unified file and object) are covered in the companion *Everpure Tech Atlas*. This chapter treats them only as starting points for moving up into the data layer.

**The comparable set, compared neutrally on public information.**

| Dimension | VAST Data | Hammerspace | NetApp | Everpure |
|---|---|---|---|---|
| Starting point | Software-defined all-flash (DASE) | Data orchestration over others' storage | Unified storage (ONTAP) | Flash arrays and subscription (Evergreen) |
| Up-stack moves | DataBase, DataEngine, InsightEngine, "AI operating system"; CNode-X GPU servers (2026) | Global namespace, data placement for GPUs | AFX, AI Data Engine; DataPelago and PEAK:AIO acquisitions; Novus | Enterprise Data Cloud; 1touch → Data Intelligence (MCP interface, Oct 2026); Data Stream; PureKVA |
| Build vs buy | Mostly built | Built | Built plus acquisitions (2026) | Built plus acquisition (2026) |
| Works across third-party storage? | Mainly its own platform | Yes, by design | Mainly its own | Data Intelligence: yes, including third-party storage |
| NVIDIA alignment | Investor and partner | Partner | AI Data Platform partner | Data Stream on NVIDIA AI Data Platform |
| Data-platform partners | Named as coming to Databricks Storage Ecosystem | — | Named as coming to Databricks Storage Ecosystem | Databricks Storage Ecosystem launch partner |
| Latest scale marker (label) | >$500M committed ARR (company-stated, Apr 2026) | Not disclosed | Q2 FY2027 revenue $2.30B, +35% (GAAP) | Q3 FY2027 revenue $1.46B, +51% (GAAP) |

*Figure 32.11 — Storage-born companies moving up the stack (public information only). Sources: footnotes in this chapter.[^tk-vast-products][^vast-oem][^tk-hammerspace-tech][^tk-netapp-afx][^datapelago][^peakaio][^ntap-q2][^everpure-ds][^1touch][^ep-dm][^ep-q3][^storage-eco]*

The strategic difference is scope. VAST is trying to *become* the AI data platform, with its own database and function engine, which puts it in partial competition with Databricks and Snowflake. Everpure's public moves so far are about *understanding and preparing* data (discovery, classification, vectorisation) while partnering with the data platforms (Databricks Storage Ecosystem) and NVIDIA. Hammerspace sits closest to Everpure's Data Intelligence in one respect: both claim value across storage the customer already owns.[^everpure-ds][^storage-eco]

**What Everpure's autumn 2026 disclosures add, from the data-layer angle.** Three public facts sharpen the comparison.

- *The segment now has a name.* At its Financial Analyst Meeting on 2026-09-23, Everpure grouped its business into four growth vectors. The one relevant here is **Modern Data Software**: Data Intelligence, Data Stream, Portworx, Resilience and Cloud. The other new vectors are FlashBlade//EXA for neoclouds and AI natives (which Everpure labels "Scale AI", unrelated to the company Scale AI) and DirectFlash for hyperscalers. Everpure targets the three new vectors at about 20% of revenue by FY2030 (company-stated). It gave a preliminary FY2028 outlook (FY2028 ≈ Feb 2027–Jan 2028) of $7.0–7.3B revenue and $1.7–1.9B non-GAAP operating income, an initial outlook rather than formal guidance.[^ep-fam]
- *The core is growing fast enough to fund it.* Q3 FY2027 revenue was $1,459.8M, up 51% (GAAP), with product revenue up 77% and subscription ARR of $2.2B (+20%, company-stated). Everpure raised FY2027 revenue guidance a third time, to $5.20–5.21B, and its non-GAAP operating income guide to $1.08–1.09B. The release has an "Advancing Data Primacy" section citing Data Intelligence and PureKVA, but it discloses no separate data-software revenue. The only 1touch figure is $125.3M of acquisition cash in the nine-month cash-flow statement.[^ep-q3]
- *The interfaces are standard ones.* Data Intelligence exposes catalogs and sensitivity labels through MCP, the protocol agent platforms already speak. PureKVA targets the inference context tier rather than a database. Both fit the "plug into others' frameworks" constraint described in the compute-in-memory bridge above, not VAST's "adopt our engine" path.[^ep-dm]

> **Storage bridge.** PureKVA and similar [KV-cache offload](../glossary.md#kv-cache-offload) features from other AI-storage vendors compete for the same new tier: model context that overflows GPU memory. The tier economics (HBM vs DRAM vs flash) belong in the companion *Everpure Tech Atlas*. For this chapter the point is that the KV cache is becoming a data-management object, with its own questions of placement, reuse and governance.[^ep-dm]

**Options a strategy team might evaluate, based on public information:**

| Option | What it would mean | Why it could matter | Watch-outs |
|---|---|---|---|
| Vector-on-flash partnerships | Certify object-storage-native engines (LanceDB, turbopuffer-style designs, Milvus on S3) on FlashBlade object storage | Retrieval cost is becoming a storage-cost problem; on-prem and sovereign RAG needs a fast S3 target | Partners may prefer hyperscaler S3; Data Stream overlap must be managed |
| Tuck-in in parsing or retrieval | Buy a document-parsing or vector-engine team to strengthen Data Stream | Small deals (1touch scale) fit the pattern; capabilities sit next to Data Intelligence | High absorption risk; buying a feature that platforms give away |
| Stay the neutral data layer | Deepen Databricks, Snowflake and NVIDIA integrations rather than building a database | Avoids VAST's channel conflict with data platforms | Cedes up-stack value capture to partners |
| Context-layer connectors | Get the Data Intelligence MCP interface (Oct 2026) adopted by enterprise search and agent platforms (Glean-type, LangChain-type frameworks, app platforms such as Replit) | Classification and permissions are what context layers need; MCP lowers the integration cost | Platforms may build their own discovery; MCP itself is still changing |
| Inference-context tier | Position PureKVA-style KV-cache staging with inference stacks and GPU clouds | Agent workloads multiply context reuse; the tier is new and unclaimed | Competes with GPU-cloud and NVIDIA-native designs; vendor performance claims need independent tests |
| Watch the private comps | Track VAST, Hammerspace and WEKA marks and any IPO filings; watch exits like Chroma for cheap teams | A VAST S-1 would be the first audited view of the "storage to AI platform" model | Marks are private, partly secondary and company-stated |

*Figure 32.12 — Options framing (public information only; not a statement of Everpure plans).*

See [Ch 24](../03-ai-data-stack/ch24-data-meets-compute-and-storage.md) for data gravity and [Ch 45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) for the broader storage-moves-up-the-stack pattern.

## Conversation playbook

**Three questions for executives or PMs at these companies**

1. *To a vector-database vendor:* "What share of new workloads do you win against pgvector or S3 Vectors already in the customer's stack, and on what criterion?" *A good answer* names a measurable edge (cost per million vectors at a stated latency, filtered-recall numbers, tenant counts) and admits where the built-in option is good enough.
2. *To a labeling vendor:* "What share of revenue comes from your top three customers, and how do you prove neutrality to labs that compete with each other?" *A good answer* gives a concentration range and describes data-segregation controls and ownership structure, not just "we are independent".
3. *To VAST, Hammerspace or a storage peer:* "Which of your data services run inside NVIDIA's reference design, and which ask developers to adopt your own APIs?" *A good answer* separates standard interfaces (S3, NFS, Iceberg, NIM) from proprietary ones and says which customers use the latter in production.

**Three questions for engineers or partners**

1. "Where does the index live: RAM, local NVMe or object storage, and what is p99 latency at 1 billion vectors with a metadata filter?" *Good:* explicit tiering and real numbers with test conditions.
2. "How do you parse a scanned, multi-column PDF with nested tables, and how do you measure parsing accuracy?" *Good:* a named benchmark or internal evaluation set, and failure cases.
3. "If a customer's documents live on on-prem object storage, can your pipeline read them in place, and how are permissions carried through to retrieval?" *Good:* an S3-compatible path plus permission propagation, not "copy to our cloud first".

**What good answers sound like.** They quantify cost per stored vector or per page, separate list price from realised price, and are candid about which features platforms now give away. In labeling they talk about expert quality and customer concentration, not headcount.

**Don't say this**

- "Vector databases are a big standalone market." *The capability is everywhere; standalone vendors raised small rounds and face S3 Vectors and pgvector.*
- "Meta acquired Scale AI." *Meta bought a 49% non-voting stake; Scale remains a separate company.*
- "VAST is a storage company valued at $30B." *VAST positions itself as an AI data platform, and about half the $30B round was secondary.*
- "Glean's valuation is $7.2B today." *That was the June 2025 mark; ARR has since grown (company-stated).*
- "RAG means you need a vector database." *Many RAG systems use hybrid search in existing databases or search engines.*
- "Everpure competes with VAST on the same strategy." *Public moves differ: Everpure emphasises data intelligence and partnering with data platforms; VAST is building its own database and engine layer.*
- "Mercor is a $10B company." *That was October 2025; it announced a $20B round in November 2026 (company-stated, with no revenue disclosed).*
- "Chroma was acquired, so Chroma Cloud is a safe production choice." *The reverse: Replit is shutting Chroma Cloud (reads end 2026-12-22); only self-hosted ChromaDB continues.*
- "Everpure's 'Scale AI' vector means a stake in Scale AI." *It is Everpure's label for selling FlashBlade//EXA to neoclouds and AI natives; there is no link to the company.*

## Key terms

- [Vector database](../glossary.md#vector-database) — a database built to store embeddings and answer similarity queries at scale.
- [Approximate nearest neighbor](../glossary.md#approximate-nearest-neighbor) — similarity search that trades a little recall for large speed gains.
- [Embedding](../glossary.md#embedding) — a numeric vector representing meaning, produced by a model.
- [Vector index](../glossary.md#vector-index) — the data structure (HNSW, IVF, DiskANN) that makes similarity search fast.
- [Hybrid search](../glossary.md#hybrid-search) — combining keyword and vector similarity in one ranked result.
- [Retrieval-augmented generation](../glossary.md#retrieval-augmented-generation) — fetching relevant content at query time and adding it to a model's prompt.
- [Feature absorption](../glossary.md#feature-absorption) — a standalone product's core function becoming a bundled feature of a larger platform.
- [Open core](../glossary.md#open-core) — free open-source engine plus paid cloud or enterprise features.
- [Bring your own cloud](../glossary.md#bring-your-own-cloud) — a vendor-managed service deployed inside the customer's own cloud account.
- [Lance](../glossary.md#lance) — LanceDB's open columnar format for multimodal and vector AI data.
- [Document parsing](../glossary.md#document-parsing) — turning PDFs, slides and scans into structured text, tables and layout.
- [Reinforcement learning from human feedback](../glossary.md#reinforcement-learning-from-human-feedback) — training a model from human preference judgments.
- [Expert data](../glossary.md#expert-data) — training and evaluation data written or judged by domain experts.
- [Disaggregated shared-everything](../glossary.md#disaggregated-shared-everything) — VAST's architecture of stateless servers sharing all flash over a fabric.
- [Global namespace](../glossary.md#global-namespace) — one file-system view spanning many storage systems and locations.
- [Parallel NFS](../glossary.md#parallel-nfs) — an NFS extension that lets clients read data from many servers in parallel.
- [Compute-in-memory](../glossary.md#compute-in-memory) — placing processing next to memory to avoid moving data.
- [Enterprise AI search](../glossary.md#enterprise-ai-search) — permission-aware search and assistants over a company's own applications and documents.
- [Secondary sale](../glossary.md#secondary-sale) — existing holders selling shares to new investors; no new money reaches the company.
- [Liquidation preference](../glossary.md#liquidation-preference) — preferred shareholders' right to be repaid before common in a sale.
- [Acquihire](../glossary.md#acquihire) — a deal whose main purpose is hiring the target's team.

## Sources

Method note: live web search was unavailable while this chapter was drafted (session search budget exhausted). Figures come from the atlas datasets and Phase 0 research notes, which cite the primary URLs below. Items from the drafter's background knowledge (pre-mid-2025) that could not be re-checked are labelled "training knowledge" and marked [VERIFY]. December 2026 refresh: notes marked "retrieved 2026-12-03" were checked live or taken from the integrator's refresh findings (`meta/refresh-2026-12/`) and `meta/verified-facts.md` items 23–26.

[^pf]: AI Data Atlas dataset `data/private_funding.csv` (rows for Pinecone, Weaviate, Qdrant, Zilliz, Chroma, LanceDB, Unstructured, Reducto, Scale AI, Mercor, Modal Labs, LangChain, Hammerspace, VAST Data, WEKA, Glean, Eon, Anyscale), as_of 2026-12-03 for refreshed rows; per-row sources listed in the CSV; retrieved 2026-12-03. "No new round found" statements refer to the refresh sweep of 2026-10-15 to 2026-12-03 (`meta/refresh-2026-12/r2-private-findings.md`), not proof of absence.
[^ma]: AI Data Atlas dataset `data/ma_deals.csv`, as_of 2026-12-03 for refreshed rows; per-row sources listed in the CSV; retrieved 2026-12-03.
[^pinecone-b]: Crunchbase News, "Pinecone raises $100M Series B" (vector database funding), https://news.crunchbase.com/ai-robotics/startup-venture-funding-database-pinecone, published 2023-04-27; retrieved 2026-11-01. Valuation press-reported.
[^pinecone-ceo]: Pinecone blog, "Moving Pinecone forward with Ash Ashutosh as CEO," https://pinecone.io/blog/growing-ai-ambitions, published 2025-09-08; VentureBeat, https://venturebeat.com/data-management/pinecone-founder-edo-liberty-steps-aside-as-ceo-and-appoints-googler-ash, published 2025-09; retrieved 2026-11-01.
[^tk-pinecone-sale]: Press reports (2025) that Pinecone explored a sale, as noted in `data/private_funding.csv` and `meta/research-notes-funding.md`; original article not re-opened; retrieved 2026-11-01. Press-reported [VERIFY: publisher, date, status].
[^tk-pinecone-serverless]: Pinecone, serverless architecture launch (January 2024) and usage-based pricing (read units, write units, storage); training knowledge (pre-mid-2025), reviewer-confirmed as settled; current price list not re-checked.
[^weaviate-b]: Clay (aggregator), "Weaviate funding," https://www.clay.com/dossier/weaviate-funding, n.d.; retrieved 2026-11-01. Low-priority source; Index Ventures lead per dataset [VERIFY: day].
[^qdrant-b]: TechTarget, "Qdrant raises $50M in funding to fuel vector database growth," https://techtarget.com/searchdatamanagement/news/366640132/Qdrant-raises-50M-in-funding-to-fuel-vector-database-growth, published 2026-03; retrieved 2026-11-01. Earlier Series A: Maginative, https://www.maginative.com/article/qdrant-secures-28m-for-open-source-vector-database-tech/, 2024-01.
[^zilliz-b]: Zilliz news, "Vector database company Zilliz Series B extension," https://zilliz.com/news/vector-database-company-zilliz-series-b-extension, published 2022-08; retrieved 2026-11-01. Milvus open-source history (2019) and LF AI & Data graduation (June 2021) from settled pre-2025 knowledge, reviewer-confirmed.
[^tk-chroma]: SiliconANGLE, "Chroma bags $18M to speed up AI models with its embedding database," https://siliconangle.com/2023/04/06/chroma-bags-18m-speed-ai-models-embedding-database/, published 2023-04-06; Chroma blog, https://trychroma.com/blog/seed; via `data/private_funding.csv` (seed row corrected in the December 2026 refresh); retrieved 2026-12-03. $18M press-reported; lead (Quiet Capital) per training knowledge. Chroma Cloud's launch date no longer matters for the analysis, given its wind-down.
[^lancedb-a]: PitchBook profile, LanceDB, https://pitchbook.com/profiles/company/493221-61, n.d.; retrieved 2026-11-01. Lead investor unconfirmed.
[^lance-paper]: W. Pace et al. (LanceDB), "Lance: Efficient Random Access in Columnar Storage through Adaptive Structural Encodings," arXiv:2504.15247, https://arxiv.org/abs/2504.15247v1, published 2025-04-21; retrieved 2026-11-01.
[^tk-turbopuffer]: turbopuffer company materials (founding 2023 by Simon Eskildsen; object-storage-first architecture); training knowledge (pre-mid-2025). Funding and named customers now sourced in the next note.
[^tk-origins]: Founding years and founders (Pinecone 2019, founder Edo Liberty ex-AWS research; Weaviate 2019; Qdrant 2021; Zilliz 2017; Chroma 2022; LanceDB 2022; turbopuffer 2023; Unstructured 2022; LlamaIndex 2022; Reducto 2023; VAST Data 2016; Scale AI 2016; Surge AI 2020; Mercor 2023; Hammerspace 2018; Glean 2019, founder Arvind Jain, Rubrik co-founder) and open-source licences (Weaviate BSD-3; Qdrant, Milvus, Chroma, Lance Apache 2.0); training knowledge (pre-mid-2025), reviewer-checked as settled fact; not re-retrieved 2026-11-01.
[^unstructured-b]: Contrary Research, Unstructured profile, https://research.contrary.com/, 2025–2026; retrieved 2026-11-01. ~$230M valuation is Contrary's estimate, not reported.
[^reducto-b]: PR Newswire, "Reducto Raises $75M Series B to Define the Future of AI Document Intelligence," https://www.prnewswire.com/news-releases/reducto-raises-75m-series-b-to-define-the-future-of-ai-document-intelligence-302581462.html, published 2025-10-14; retrieved 2026-11-01. Company-stated.
[^tk-llamaindex]: LlamaIndex blog, "Announcing our Series A and LlamaCloud general availability," https://www.llamaindex.ai/blog/announcing-our-series-a-and-llamacloud-general-availability, published 2025-03-04 (via `data/private_funding.csv`: $19M, Norwest-led, Greylock participating; company-stated); retrieved 2026-11-01.
[^datavolo]: Snowflake press release, "Snowflake Agrees to Acquire Open Data Integration Platform Datavolo," https://www.snowflake.com/news/snowflake-agrees-to-acquire-open-data-integration-platform-datavolo/, published 2024-11-20; TechCrunch, 2024-11-20; retrieved 2026-11-01.
[^tk-rag-platforms]: Vectara and Contextual AI product positioning and funding (Vectara Series A 2024; Contextual AI Series A 2024); Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks," NeurIPS 2020 (Kiela co-author); training knowledge (pre-mid-2025), not re-verified 2026-11-01 [VERIFY: round sizes].
[^scale-f]: Silicon UK (via dataset), https://www.silicon.co.uk/cloud/ai/surge-ai-funding-620404, n.d.; `data/private_funding.csv` row Scale AI Series F ($1B at $13.8B, Accel-led, company-stated; announced 2024-05-21, reviewer-confirmed as settled pre-2025 fact), retrieved 2026-11-01.
[^meta-scale]: TechCrunch, "Scale AI confirms 'significant' investment from Meta, says CEO Alexandr Wang is leaving," https://techcrunch.com/2025/06/13/scale-ai-confirms-significant-investment-from-meta-says-ceo-alexandr-wang-is-leaving/, published 2025-06-13; CNBC via NBC Chicago, https://www.nbcchicago.com/news/business/money-report/scale-ais-alexandr-wang-confirms-departure-for-meta-as-part-of-14-3-billion-deal/3767336/, published 2025-06; DeepLearning.AI The Batch, https://www.deeplearning.ai/the-batch/meta-invests-14-3-billion-in-scale-ai-hires-ceo-alexandr-wang, 2025-06; retrieved 2026-11-01. Press-reported.
[^tk-scale-after]: Press reports (Reuters, Bloomberg, TechCrunch, June–July 2025) that Google, OpenAI and others reduced work with Scale AI after the Meta deal, and that Scale cut ~14% of staff in July 2025; customer exits also noted in `data/private_funding.csv`; training knowledge for the layoff figure, not re-verified 2026-11-01 [VERIFY].
[^surge-bbg]: Bloomberg, "Scale rival Surge AI in talks for funding at $25 billion value," https://www.bloomberg.com/news/articles/2025-07-30/scale-rival-surge-ai-in-talks-for-funding-at-25-billion-value, published 2025-07-30; retrieved 2026-11-01. Press-reported; no close confirmed.
[^tk-surge-rev]: Press reports (2025) that Surge AI exceeded $1B revenue in 2024 while bootstrapped; training knowledge, not re-verified 2026-11-01 [VERIFY].
[^tk-mercor]: TechCrunch, "Mercor quintuples valuation to $10B with $350M Series C," https://techcrunch.com/2025/10/27/mercor-quintuples-valuation-to-10b-with-350m-series-c/, published 2025-10-27 (company-confirmed; Felicis-led; prior Series B $100M at $2B, Feb 2025); via `data/private_funding.csv`; retrieved 2026-12-03.
[^tk-snorkel-turing]: Turing Series E (~$111M at ~$2.2B, Mar 2025), press-reported; training knowledge, not re-verified 2026-11-01 [VERIFY]. Turing numbers deliberately kept out of the prose. Snorkel figures now sourced separately (see next note).
[^snorkel]: Snorkel AI press releases, "Snorkel AI raises $100 million to build better evaluators for AI models," https://snorkel.ai/press/snorkel-ai-raises-100-million-to-build-better-evaluators-for-ai-models/, 2025-05-29, and "Snorkel AI raises $350M to scale the data factory for frontier AI," https://snorkel.ai/press/snorkel-ai-raises-350m-to-scale-the-data-factory-for-frontier-ai/, published 2026-09-22 (TechCrunch 2026-09-22 corroborates); via `data/private_funding.csv`; retrieved 2026-11-01. Valuations and run-rate company-stated.
[^tk-vast-products]: VAST Data product announcements: VAST DataBase (2023), DataEngine, InsightEngine with NVIDIA (Oct 2024) and "AI Operating System" positioning (2025); DASE architecture white paper; training knowledge (pre-mid-2025), not re-verified 2026-11-01 [VERIFY].
[^vast-e]: HPCwire (VAST Series E), https://www.hpcwire.com/?p=189419, published 2023-12; retrieved 2026-11-01. Company-stated $9.1B [VERIFY: lead].
[^vast-f]: VAST Data press release, "VAST Series F financing at $30 billion valuation," https://www.vastdata.com/press-releases/vast-series-f-financing-at-30-billion-valuation, published 2026-04-21; Quartz, "Nvidia-backed VAST Data Series F at $30B," https://qz.com/nvidia-vast-data-series-f-billion-valuation-042226, published 2026-04-22; via `data/private_funding.csv` (corrected row); retrieved 2026-12-03. Company-stated: $30B post-money, more than half of the ~$1B secondary, >$500M committed ARR exiting FY2026, >$4B cumulative bookings, positive FCF. Lead investor not confirmed. The ~60x multiple is our arithmetic.
[^tk-vast-cw]: Press reports (late 2025) of a multi-year commercial agreement between VAST Data and CoreWeave (reported ~$1.17B); training knowledge, not re-verified 2026-11-01 [VERIFY]. Amount kept out of the prose.
[^hammerspace-b]: NAND Research, "Research note: Hammerspace $100M Series B to accelerate AI infrastructure growth," https://nand-research.com/research-note-hammerspace-100m-series-b-to-accelerate-ai-infrastructure-growth/, published 2025-04; retrieved 2026-11-01. Valuation "over $500M", company-stated.
[^tk-hammerspace-tech]: Hammerspace technical materials (global data platform, Hyperscale NAS using the standard Linux pNFS v4.2 client, 2024); training knowledge (pre-mid-2025), reviewer-confirmed as settled; not re-retrieved 2026-11-01.
[^tk-weka-ddn]: WEKA Series E (May 2024, $1.6B per `data/private_funding.csv`) and NeuralMesh rebrand (2025; WEKA press release "WEKA Introduces NeuralMesh," https://www.weka.io/company/weka-newsroom/press-releases/weka-introduces-neuralmesh/, retrieved 2026-12-03); DDN Infinia and Blackstone investment (Jan 2025, ~$300M at ~$5B, press-reported); training knowledge, not re-verified 2026-11-01 [VERIFY]. Amounts kept out of the prose.
[^tk-netapp-afx]: NetApp AFX and AI Data Engine announcements (NetApp INSIGHT, Oct 2025); training knowledge, not re-verified 2026-11-01 [VERIFY].
[^datapelago]: NetApp press release, "NetApp Acquires DataPelago," https://www.netapp.com/en/newsroom/press-releases/news-rel-20260716-210092/, published 2026-07-16; retrieved 2026-11-01.
[^edc]: Blocks & Files, "Pure Storage Enterprise Data Cloud," https://blocksandfiles.com/2025/06/18/pure-storage-enterprise-data-cloud/, published 2025-06-18; retrieved 2026-11-01.
[^1touch]: Everpure, Inc., Form 10-Q (quarter ended 2026-05-03), https://www.sec.gov/Archives/edgar/data/0001474432/000147443226000061/pstg-20260503.htm, published 2026-06; Cleary Gottlieb, "Everpure Completes Acquisition of 1touch," https://www.clearygottlieb.com/news-and-insights/news-listing/everpure-completes-acquisition-of-1touch, published 2026-05-11; Computer Weekly, https://www.computerweekly.com/news/366644438/Everpure-aims-to-bridge-AI-data-gap-with-Universal-Data-Intelligence, 2026-06; retrieved 2026-11-01. $125.0M cash consideration per 10-Q.
[^everpure-ds]: Everpure via PR Newswire, "Everpure Unveils Data-Primacy Architecture for the AI Era," https://www.prnewswire.com/news-releases/everpure-unveils-data-primacy-architecture-for-the-ai-era-302803097.html, published 2026-06-17; SiliconANGLE, https://siliconangle.com/2026/06/17/everpure-accelerates-ai-workloads-data-stream-unveils-data-primacy-architectural-vision/, 2026-06-17; retrieved 2026-11-01.
[^everpure-comps]: AI Data Atlas dataset `data/public_comps.csv`, Everpure row as_of 2026-12-02 (market cap $37.19B, EV $36.31B, NTM proxy = FY2027 guide midpoint $5.205B, EV/NTM 7.0x; estimate), citing https://stockanalysis.com/stocks/p/statistics/; earlier snapshot as_of 2026-10-01 (market cap $43.79B, ~8.5x on the $5.03–5.07B guide); Q2 figures from Everpure, "Everpure Announces Second Quarter Fiscal 2027 Financial Results," https://investor.everpuredata.com/news-and-events/press-releases/press-release-details/2026/Everpure-Announces-Second-Quarter-Fiscal-2027-Financial-Results/default.aspx, published 2026-08; retrieved 2026-12-03. GAAP gross margin; revenue guidance company-stated; FY2027 ≈ Feb 2026–Jan 2027.
[^nvidia-aidp]: Pure Storage via Seeking Alpha PR, "Pure Storage Integrates NVIDIA AI Data Platform into FlashBlade," https://seekingalpha.com/pr/20038454-pure-storage-integrates-nvidia-ai-data-platform-into-flashblade-to-fuel-enterprise-ai, published 2025-03; retrieved 2026-11-01.
[^storage-eco]: Databricks blog, "Announcing the Databricks Storage Ecosystem: Governing the Enterprise Data Estate Wherever It Lives," https://www.databricks.com/blog/announcing-databricks-storage-ecosystem-governing-enterprise-data-estate-wherever-it-lives, published 2026-06-10; retrieved 2026-11-01.
[^s3-vectors]: Amazon Web Services, "Top announcements of AWS re:Invent 2025," https://aws.amazon.com/blogs/aws/top-announcements-of-aws-reinvent-2025, published 2025-12; Blocks & Files, "AWS piles on S3 upgrades from vector search to 50 TB objects," https://www.blocksandfiles.com/ai-ml/2025/12/03/aws-piles-on-s3-upgrades-from-vector-search-to-50-tb-objects/1704690, published 2025-12-03; retrieved 2026-11-01. Company-stated (up to 2B vectors per index, ~100 ms queries).
[^tk-s3-price]: AWS, Amazon S3 pricing page (S3 Standard, first 50 TB, us-east-1, ~$0.023 per GB-month), https://aws.amazon.com/s3/pricing/; long-standing list price from settled pre-2025 knowledge (reviewer-confirmed); not re-checked live for 2026 changes.
[^voyage]: Seeking Alpha, "MongoDB acquires Voyage AI for $220M to boost AI search," https://seekingalpha.com/news/4412466-mongodb-acquires-voyage-ai-for-220m-to-boost-ai-search, published 2025-02-24; retrieved 2026-11-01.
[^datastax]: DBTA, "IBM Officially Closes Acquisition of DataStax," https://www.dbta.com/Editorial/News-Flashes/IBM-Officially-Closes-Acquisition-of-DataStax-169711.aspx, published 2025-05; retrieved 2026-11-01.
[^cw-wb]: CoreWeave IR, "CoreWeave Completes Acquisition of Weights & Biases," https://investors.coreweave.com/news/news-details/2025/CoreWeave-Completes-Acquisition-of-Weights--Biases/default.aspx, published 2025-05-05; Maginative, https://www.maginative.com/article/coreweave-acquires-weights-biases-in-a-1-7-billion-ai-cloud-play/, 2025-03; retrieved 2026-11-01. ~$1.7B press-reported.
[^gretel]: TechCrunch, "Nvidia reportedly acquires synthetic data startup Gretel," https://techcrunch.com/2025/03/19/nvidia-reportedly-acquires-synthetic-data-startup-gretel, published 2025-03-19; retrieved 2026-11-01.
[^lilac]: InfoWorld, "Databricks acquires Lilac AI," https://www.infoworld.com/article/3714681/databricks-acquires-lilac-ai-to-boost-data-quality-for-llm-training.html, published 2024-03; retrieved 2026-11-01.
[^rockset]: OpenAI–Rockset acquisition (announced 2024-06-21, terms undisclosed; Rockset's hosted service was wound down for external customers later in 2024), per `data/ma_deals.csv`; settled pre-2025 knowledge, reviewer-confirmed; primary URL not re-retrieved.
[^tecton]: Fenwick, "Fenwick Represents Databricks in Acquisition of the Assets of Tecton," https://www.fenwick.com/insights/experience/fenwick-represents-databricks-in-acquisition-of-the-assets-of-tecton, published 2025-08; retrieved 2026-11-01.
[^anyscale]: Nscale, Form S-1/A (Amendment No. 1), SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0002110365/000119312526458722/ck0002110365-20261112.htm, filed 2026-11-12; Nscale Form S-1, https://www.sec.gov/Archives/edgar/data/0002110365/000119312526395475/ck0002110365-20260918.htm, filed 2026-09-18; via `data/ma_deals.csv` (corrected row); retrieved 2026-12-03. Definitive agreement signed 2026-07-28 (announced 2026-07-30); $1.65B settled in Nscale equity (disclosed); closing conditioned on and expected with Nscale's IPO; no pricing found as of 2026-12-03.
[^glean]: TechCrunch, "Enterprise AI startup Glean lands a $7.2B valuation," https://techcrunch.com/2025/06/10/enterprise-ai-startup-glean-lands-a-7-2b-valuation, published 2025-06-10 (Series F $150M, Wellington-led; press-reported); ~$300M ARR (May 2026, company-stated) per `data/private_funding.csv`, from secondary sources; retrieved 2026-12-03 [VERIFY: primary press release for ARR].
[^tk-asml]: ASML Customer Co-Investment Program (2012), under which Intel (15%), TSMC (5%) and Samsung (3%) took minority equity stakes and co-funded EUV R&D; settled historical fact (reviewer-confirmed), primary ASML release not re-retrieved.
[^chroma-replit]: Dealroom, "Replit buys Chroma to give its agents memory, shuts cloud in 60 days," https://dealroom.co/news/167742-replit-buys-chroma-to-give-its-agents-memory-shuts-cloud-in-60-days/, published 2026-10-28; Runtime Wire, "Chroma joins Replit to build a context layer for company agents," https://runtimewire.com/article/chroma-joins-replit-agent-context, published 2026-10; AlphaSignal, https://alphasignal.ai/news/replit-acquires-chromadb-and-shuts-down-chroma-cloud-in-60-days, 2026-10; via `data/ma_deals.csv`; retrieved 2026-12-03. Announced 2026-10-23 in a Chroma blog post by CEO Jeff Huber ("Chroma is joining Replit"; first-party post not retrieved); terms undisclosed; closing not confirmed. Chroma Cloud writes stopped 2026-11-22 and reads stop 2026-12-22; self-hosted ChromaDB stays Apache 2.0.
[^pinecone-2026]: Pinecone blog and newsroom (RSS feed https://www.pinecone.io/rss): "Pinecone Nexus Is Now in Public Preview" (2026-07-01), "Nexus GA" (2026-08-06), "Pinecone BYOC: Trusted AI Knowledge in the Customer Cloud" (https://www.pinecone.io/blog/byoc-generally-available/, 2026-09-23), "How to Migrate from Chroma Cloud to Pinecone" (https://www.pinecone.io/blog/migrate-chroma-cloud-to-pinecone/, 2026-10-26), "Introducing pg_pinecone: Open-Source Search for Your Postgres Data" (https://www.pinecone.io/blog/introducing-pg-pinecone/, 2026-10-27); retrieved 2026-12-03. Customer count (10,000+) is company boilerplate (company-stated). No funding, sale or leadership item found in 2026 posts.
[^mercor-d]: Reuters via Investing.com, "AI training startup Mercor valued at $20 billion in latest funding round," https://www.investing.com/news/stock-market-news/ai-training-startup-mercor-valued-at-20-billion-in-latest-funding-round-5016179, published 2026-11-10; via `data/private_funding.csv`; retrieved 2026-12-03. $750M Series D at $20B, company-stated (terms from Mercor's statement; not confirmed by investors); pre/post-money unspecified; no lead named; part employee tender (size undisclosed).
[^modal-d]: TheNextWeb, "Modal raises $750M at $15.75bn valuation as run rate tops $1bn," https://thenextweb.com/news/modal-750m-series-d-15-75bn-valuation, published 2026-10-14; TechCrunch, "Source: Inference provider Modal Labs closing in on $750M round at $15.75B valuation," https://techcrunch.com/2026/09/28/source-inference-provider-modal-labs-closing-in-on-750m-round-at-15-75b-valuation/, published 2026-09-28; via `data/private_funding.csv`; retrieved 2026-12-03. Accel-led; valuation press-reported post-money; >$1B annualised run-rate (up from ~$300M in May 2026) company-stated; prior $355M Series C at $4.65B (May 2026, press-reported). The ~16x multiple is our arithmetic.
[^langchain-c]: LangChain blog, "Series C," https://www.langchain.com/blog/series-c, published 2026-11-13; TheNextWeb, https://thenextweb.com/news/langchain-300m-series-c-3bn-valuation-capitalg-langsmith, published 2026-11-16; via `data/private_funding.csv`; retrieved 2026-12-03. $300M at $3B, CapitalG-led, company-stated; new investors include GIC, DFJ Growth, Salesforce Ventures, Insight, QuantumLight and MongoDB Ventures; >7,000 LangSmith organisations, company-stated; no ARR disclosed. Prior mark $1.25B (Oct 2025, press-reported).
[^scale-ceo]: Axios, "Scale AI taps former Google Cloud executive as new CEO," https://axios.com/2026/07/30/scale-ai-google-cloud-coo-francis-desouza, published 2026-07-30; Scale AI blog, "Scale appoints new CEO," https://scale.com/blog/scale-appoints-new-ceo, 2026-07-30; retrieved 2026-12-03. Francis deSouza CEO effective 2026-08-10 (company-stated); Jason Droege interim CEO June 2025 to August 2026.
[^scale-secondary]: DefiLlama pre-IPO tracker, https://defillama.com/pre-ipo/scale-ai (~$13.7B, 2026-11-22), and StockAnalysis private-company page, https://stockanalysis.com/private/scale-ai/ (~$10.95B, Hiive-implied, 2026-11-30); accessed 2026-12-03 via `meta/refresh-2026-12/r2-private-findings.md`. Estimates from secondary-market aggregators; low reliability; not priced rounds.
[^turbopuffer-25]: BetaKit, "Ex-Shopify engineers raise fresh financing to scale Turbopuffer's AI search," https://betakit.com/ex-shopify-engineers-raise-fresh-financing-to-scale-turbopuffers-ai-search/, published 2025-12-19; retrieved 2026-12-03. Round size and valuation undisclosed; Lachy Groom (existing) and Thrive Capital (new); customers named in coverage; tenfold 2025 sales growth per the CEO's LinkedIn post (press-reported). Run-rate and profitability claims (Sacra, ~2026-03) are aggregator-sourced and unconfirmed.
[^vast-oem]: HPCwire, "VAST adds GPUs into clusters with CNode-X," https://www.hpcwire.com/2026/02/25/vast-adds-gpus-into-clusters-with-cnode-x/, published 2026-02-25; Cisco partner page, "Cisco and VAST Data," https://www.cisco.com/site/us/en/solutions/global-partners/vast/index.html, n.d.; retrieved 2026-12-03. Cisco and Supermicro are the first OEMs to sell CNode-X; HPE and Lenovo are developing specialised CNodes (press-reported).
[^weka-nm6]: WEKA news, "WEKA Debuts NeuralMesh 6 to Power Enterprise and Agentic AI Workloads at Production Scale," https://www.weka.io/news/neuralmesh-6-enterprise-agentic-ai, published 2026-07-21; SiliconANGLE, https://siliconangle.com/2026/07/21/wekaio-revamps-ai-data-storage-platform-unveils-first-hardware-agentic-workloads/, published 2026-07-21; retrieved 2026-12-03. GA in 2H 2026, company-stated.
[^peakaio]: NetApp press release (intent), https://www.netapp.com/newsroom/press-releases/news-rel-20260925-520072/, published 2026-09-25; HPCwire/BigDATAwire, "NetApp Completes Acquisition of PEAK:AIO," https://www.hpcwire.com/bigdatawire/this-just-in/netapp-completes-acquisition-of-peakaio/, published 2026-11-02; via `data/ma_deals.csv`; retrieved 2026-12-03. Terms undisclosed.
[^ntap-q2]: NetApp, Form 8-K Ex. 99.1 (Q2 FY2027, quarter ended 2026-10-30; NetApp FY ends late April, FY2027 ≈ May 2026–Apr 2027), https://www.sec.gov/Archives/edgar/data/0001002047/000119312526483686/ntap-ex99_1.htm, published 2026-12-01; retrieved 2026-12-03. Revenue $2,300M (+35%, GAAP); non-GAAP gross margin 66.5%; NetApp Novus launch; FY2027 revenue guide raised to $8.925–9.175B (company guidance).
[^ep-q3]: Everpure, Form 8-K Ex. 99.1, "Everpure Announces Third Quarter Fiscal 2027 Financial Results," https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm, published 2026-11-18; `meta/verified-facts.md` item 25; retrieved 2026-12-03. Quarter ended 2026-11-01; revenue $1,459.8M (+51%, GAAP); product $947.8M (+77%); subscription services $512.0M (+19%); subscription ARR $2.2B (+20%, company-stated KPI); GAAP gross margin 68.0%, non-GAAP 69.2% (product 67.3%, subscription 72.6%); FY2027 revenue guide $5.20–5.21B and non-GAAP operating income guide $1.08–1.09B (company guidance); nine-month acquisition cash $125.3M (GAAP).
[^ep-dm]: Everpure press release, "Everpure Announces New Data Management Capabilities for Production AI at Scale," https://www.everpuredata.com/company/newsroom/press-releases/everpure-announces-new-data-management-capabilities-for-production-ai.html (PR Newswire mirror https://www.prnewswire.com/news-releases/everpure-announces-new-data-management-capabilities-for-production-ai-at-scale-302893569.html), published 2026-09-30; retrieved 2026-12-03. Availability "October 2026" and the "up to 20x faster time-to-first-token" figure are company-stated vendor claims.
[^ep-fam]: Everpure press release, "Everpure's Expanding Business Model Fuels New Long-Term Outlook," https://www.everpuredata.com/company/newsroom/press-releases/expanding-business-model-fuels-new-long-term-outlook.html, published 2026-09-23 (Financial Analyst Meeting); Motley Fool, "Everpure (P) Q3 2027 Earnings Call Transcript," https://www.fool.com/earnings/call-transcripts/2026/11/19/everpure-p-q3-2027-earnings-call-transcript/, published 2026-11-19 (outlook reiterated); retrieved 2026-12-03. Preliminary FY2028 outlook (revenue $7.0–7.3B; non-GAAP operating income $1.7–1.9B) and the ~20%-by-FY2030 target are company-stated, not formal guidance.
[^kumo]: Fortune, "Nvidia snaps up Kumo AI in latest acquisition," https://fortune.com/2026/06/03/nvidia-snaps-up-kumo-ai-in-latest-acquisition/, published 2026-06-03; via `data/ma_deals.csv`; retrieved 2026-12-03. ~$400M per The Information (press-reported); Nvidia did not disclose terms.
