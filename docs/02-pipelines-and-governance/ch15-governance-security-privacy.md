# 15. Governance, Security and Privacy
> **Depth:** L2 · **Reading time:** ~19 min · **Last verified:** 2026-12-03 · **Prerequisites:** [Ch 8 — Catalogs and metastores](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)

## TL;DR

- Governance answers three questions about every piece of data: *what is it*, *who may use it, and for what purpose*, and *where has it gone*. Classification answers the first, access policy the second and lineage the third. Each depends on the one before, and most failures start with the first: a policy cannot protect a column nobody knows holds card numbers.
- Access control has moved from **roles** to **attributes**. Under [role-based access control](../glossary.md#role-based-access-control) (RBAC), permission is granted to a role, table by table. Under [attribute-based access control](../glossary.md#attribute-based-access-control) (ABAC), a single policy is written against tags on the data and attributes of the user ("mask anything tagged `pii.email` unless purpose = support"), so it covers tables that do not exist yet. Unity Catalog ABAC became generally available in 2026, and Snowflake's tag-based masking is GA.[^uc-abac][^sf-tag]
- A discovery and classification engine is a pipeline: connect, sample, detect (patterns plus checksums, dictionaries, ML and LLM classifiers, exact-data fingerprints), resolve detections to a person, score confidence, write tags to the catalog, then watch for drift. [Data security posture management](../glossary.md#data-security-posture-management) (DSPM) adds a map of who can reach that data and where it is exposed.
- The category is consolidating into larger security and data-protection platforms. Palo Alto bought Dig (2023), Proofpoint agreed to buy Normalyze (2024) and, in October 2026, agreed to buy Varonis for about $6.3B in transaction value (~$5.71B equity value; closed 2026-12-28), and Veeam closed its $1.725B Securiti acquisition (December 2025).[^dig][^normalyze][^varonis-8k][^securiti] Everpure bought 1touch for $125.0M (closed May 2026).[^ep-10q] Security platforms are now buying at a much larger scale: in November 2026 CrowdStrike agreed to buy Zscaler, whose zero-trust platform includes data protection, in an all-stock deal valued at about $43.9B (pending).[^crwd-zs] Cyera is the independent holdout, valued at $12B in June 2026 and at "over $12B" after a $400M extension in September (both company-stated), and it is now a buyer itself (Oasis Security, ~$1B, 2026).[^cyera-g][^cyera-ext][^cyera-oasis]
- Regulation creates the demand. GDPR fines totalled about €7.1B by January 2026,[^dla] the average breach cost $4.44M globally and $10.22M in the US in IBM's 2025 study,[^ibm] and the EU AI Act's data-governance duties for high-risk systems now start on 2 December 2027 for standalone (Annex III) systems and 2 August 2028 for product-embedded (Annex I) systems, after the 2026 AI Omnibus (Regulation (EU) 2026/1744).[^omnibus] AI agents widen the risk because they read far more data than any analyst could.

## Why this matters (business + Everpure lens)

Every data platform in this atlas eventually sells governance. Catalogs ([Ch 8](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)) are where permissions live, which is why Databricks and Snowflake fight over them. Lineage ([Ch 13](ch13-data-quality-observability-lineage.md)) is what makes deletion and audit possible. Semantic layers ([Ch 14](ch14-semantic-layers-and-bi.md)) decide which definitions an AI agent sees. The common question underneath all three is whether the system knows what the data *is*. Only then can it decide who may see it.

Generative AI has made that question urgent. A human analyst queries a few tables. An agent with a retrieval index reads millions of documents, including old file shares no one has classified, and repeats what it finds. IBM's 2025 study found that 20% of surveyed organisations had a breach involving "shadow AI" (unsanctioned AI tools), and that it added about $670,000 to the average cost.[^ibm-ai] Boards that once treated data classification as a compliance chore now treat it as a gate on AI deployment.

For Everpure, this is the most important chapter in Part 2. On 23 February 2026, the day Pure Storage renamed itself Everpure, it announced the purchase of **1touch**, a data discovery, classification and semantic-context company.[^ep-wwt] The deal closed on 7 May 2026 for $125.0M in cash (GAAP, per the 10-Q).[^ep-10q] The technology relaunched in June 2026 as **Everpure Data Intelligence**. Trade coverage describes it as discovering and classifying structured and unstructured data across Everpure arrays, third-party storage, clouds and SaaS without copying the data.[^ep-cw] An October 2026 update added a metadata-only File Edition and a [Model Context Protocol](../glossary.md#model-context-protocol) (MCP) interface for querying classified data in natural language.[^ep-oct]

Why would a storage company buy a classifier? The storage layer sees every byte, including the copies that never reach a catalog: backups, snapshots, exports, scratch buckets and decade-old SMB shares. Governance vendors spend heavily on connectors to reach that data. A storage system already holds it. The argument, in short, is that classification plus semantic context turns raw capacity into *governed, AI-ready* data, and governed data is worth more per terabyte. The section on [who's who](#whos-who) lays out the options a strategy team might evaluate, based on public information.

## How it works

### Access control models: from roles to attributes

**RBAC** is the model most enterprises still run. Permissions such as SELECT on `crm.customers` go to roles such as `analyst_emea`, and users are assigned roles. It is easy to audit ("who has this role?") but scales badly. With 5,000 tables, 40 sensitivity levels and 30 regions, administrators end up creating a role for every combination, which practitioners call *role explosion*. Each new table also needs fresh grants, so protection lags creation.

**ABAC**, formalised in NIST SP 800-162 (2014), evaluates a rule at request time against attributes of the **subject** (department, clearance, location), the **object** (tags such as `pii`, `pci`, `eu_resident`), the **action** and the **environment** (time, device, stated purpose).[^nist-abac] One policy, such as "mask columns tagged `pii.contact` for anyone whose purpose is not `support`", protects every current and future column carrying that tag. The cost is that ABAC is only as good as its tags, which is why it arrived together with automated classification.

Two enforcement forms matter in analytics. **Row-level security** silently adds a filter (`WHERE region = user.region`). **Column-level security** either blocks a column or applies a [dynamic masking](../glossary.md#dynamic-data-masking) function that returns `j***@example.com` instead of the address. Both are applied by the query engine when it rewrites the query, so the user never sees the policy, only its effect.

```mermaid
flowchart LR
    subgraph RBAC["RBAC - permission follows the role"]
        U1["User Maria"] --> R1["Role analyst_emea"]
        R1 --> G1["GRANT SELECT on table A"]
        R1 --> G2["GRANT SELECT on table B"]
        R1 -.-> G3["New table C<br/>no grant yet, so access blocked or forgotten"]
    end
    subgraph ABAC["ABAC - permission follows the tag"]
        U2["User attributes<br/>dept, region, purpose"] --> P["Policy engine<br/>evaluates one rule"]
        T["Data tags<br/>pii.email, eu_resident"] --> P
        E["Context<br/>time, device, agent or human"] --> P
        P --> D1["Allow, filter rows,<br/>mask columns or deny"]
    end
```

*Figure 15.1 — RBAC binds permissions to roles and objects one grant at a time. ABAC evaluates a rule against tags and attributes at query time, so new tables are covered the moment they are tagged.*

**Policy engines** are where rules are written and evaluated. They come in three flavours:

1. **General-purpose decision engines.** [Open Policy Agent](../glossary.md#open-policy-agent) (OPA), a CNCF graduated project, takes a JSON request, evaluates rules in its Rego language and returns a decision. The application or proxy then enforces that decision.[^opa] In August 2025 OPA's creators and most of the Styra team joined Apple. The project's governance and licence did not change.[^opa-apple]
2. **Platform-native engines.** Apache Ranger grew up in the Hadoop ecosystem with plugins for Hive, HDFS, Kafka and Trino.[^ranger] Databricks Unity Catalog now offers ABAC row filters and column masks driven by governed tags (GA 2026).[^uc-abac] Snowflake lets administrators attach a masking policy to a tag, so any column that inherits the tag is masked, and it is extending tag-based policies to row access, aggregation and projection.[^sf-tag]
3. **Overlay vendors.** Immuta and Privacera (founded by Ranger's creators) write policy once and push it down into each platform's native controls, which suits a multi-platform estate.[^immuta][^privacera]

> **Bridge: hardware memory tagging.** ABAC resembles ARM's Memory Tagging Extension. MTE stores a small tag with each 16-byte granule of memory and a matching tag in the pointer, and the hardware checks the two on every access. Under RBAC, by contrast, permission depends on *which page table you are running in*. Data tags play the role of memory tags: the check travels with the data, not with the program. Capability systems such as CHERI go further and make the access right an unforgeable token. The scoped, short-lived credentials that catalogs now issue to query engines ([Ch 8](../01-data-systems-foundations/ch08-catalogs-and-metastores.md)) work on the same principle.

### Inside a discovery and classification engine

Tags have to come from somewhere. A classification engine produces them. Commercial products differ in packaging, but the pipeline underneath is similar.

```mermaid
flowchart LR
    subgraph CONNECT["1 Connect"]
        C1["Agentless API<br/>cloud, SaaS, warehouses"]
        C2["Agent or scanner VM<br/>file shares, on-prem DBs"]
        C3["Network or log taps<br/>data in motion"]
    end
    subgraph SCAN["2 Sample or scan"]
        S1["Metadata first<br/>names, schemas, sizes, owners"]
        S2["Content sample<br/>rows per column, files per folder"]
    end
    subgraph DETECT["3 Detect"]
        D1["Patterns plus checksums<br/>regex, Luhn, IBAN"]
        D2["Dictionaries and proximity rules"]
        D3["ML and NER classifiers"]
        D4["LLM classification<br/>documents, context"]
        D5["Exact data match<br/>hashed fingerprints"]
    end
    ER["4 Entity resolution<br/>link hits to a data subject"]
    CF["5 Confidence score<br/>and human review queue"]
    TG["6 Label and tag<br/>pii.email, pci.pan, eu_resident"]
    subgraph OUT["7 Publish"]
        O1["Catalog<br/>Unity, Horizon, Purview"]
        O2["Policy engines<br/>masking, row filters, DLP"]
        O3["DSPM risk view<br/>access, exposure"]
    end
    MON["8 Monitor drift<br/>new columns, new copies, new access"]
    C1 --> S1
    C2 --> S1
    C3 --> S1
    S1 --> S2
    S2 --> D1
    S2 --> D2
    S2 --> D3
    S2 --> D4
    S2 --> D5
    D1 --> ER
    D2 --> ER
    D3 --> ER
    D4 --> ER
    D5 --> ER
    ER --> CF
    CF --> TG
    TG --> O1
    TG --> O2
    TG --> O3
    O3 --> MON
    MON --> S1
```

*Figure 15.2 — A discovery engine turns raw bytes into tags that catalogs and policy engines can enforce. The loop back from monitoring matters most: data estates change daily, so classification is never finished.*

**Connect.** *Agentless* tools use cloud and SaaS APIs (S3 listing, snapshot sharing, Snowflake's information schema, the Microsoft Graph API). They deploy in hours, which is why the cloud-first DSPM wave (Cyera, Dig, Normalyze, Sentra) is agentless.[^normalyze][^sentra] *Agent or scanner* deployments run a VM or container near on-prem file servers and databases, where no cloud API exists. 1touch's original product also mapped data in motion from network traffic, so it could find data stores no one had listed.[^1touch-inventa] Customers care about the security of the scanner itself. Most modern tools scan inside the customer's account and send only metadata and findings to the vendor's control plane.

**Sample or scan.** A full content scan of a petabyte is expensive. AWS Macie's list price starts at $1.00 per GB inspected, and Google's Sensitive Data Protection also bills discovery by bytes profiled or by subscription unit.[^macie][^gsdp] Macie's rate falls with monthly volume: $1.00 for the first 50 TB, $0.50 for the next 450 TB and $0.25 above 500 TB. One full pass over 1 PB in a single month therefore costs about $0.4M, not the $1M that a flat $1/GB would imply (estimate). Even so, full scans at petabyte scale are a budget line, not a default. Engines therefore triage. They read metadata first (column names, file types, owners, last access). They sample content: a few hundred rows per column is usually enough to classify a structured column, because its values are homogeneous. They deduplicate identical files by hash, and they rescan only what has changed. Unstructured data is harder. A single PDF can mix a contract, a passport scan and a health note, so sampling must be per document and often per page, and images need OCR.

**Detect.** Detectors run from cheap to expensive:

- **Patterns plus validation.** A regex finds 16-digit strings. A Luhn checksum discards about 90% of random digit strings that are not valid card numbers. IBAN and national ID checksums work the same way.
- **Dictionaries and proximity.** A nine-digit number near the words "SSN" or "social security" scores higher than one in a log file.
- **ML and named-entity recognition.** Models tag names, addresses and medical terms in free text. Microsoft Purview's *trainable classifiers* learn document types (résumés, source code, contracts) from examples.[^purview-class]
- **LLM classification.** Large models can read a document and say "this is a merger term sheet" or "this ticket describes a customer's diagnosis." They capture context no pattern can. They are also slow and costly per token, which matters at petabyte scale, and the prompt itself must not leak the data.
- **Fingerprinting and exact data match (EDM).** The customer uploads hashed values from a system of record, such as the real customer table, and the engine flags exact matches anywhere. Purview's EDM works this way.[^purview-class] EDM is the most precise detector, but it only finds data that is already known.

**Resolve entities.** For privacy, finding "an email address" is not enough. The engine must know *whose* it is. Entity resolution links detections across systems to one data subject (customer 4471 = `j.ng@…` = the phone number in a support ticket). That is what turns a classification tool into a privacy tool: it can answer a data subject access request (DSAR) by listing every location holding that person's data. BigID, among others, has long marketed this identity-centric approach.

**Score, tag, publish, monitor.** Each finding carries a confidence score. High-confidence hits become tags automatically, and borderline ones go to a data steward. The tags are written to the catalog and the policy engine, which is where enforcement actually happens. DSPM then overlays *access*: which identities, roles, service accounts and public links can reach each sensitive store. Last, the engine watches for drift, such as a new column, a fresh export to a scratch bucket, or a role that suddenly gained read access.

> **Bridge: wafer inspection.** A classification engine is a fab's defect-inspection flow applied to data. Optical inspection (metadata and regex) is fast and flags candidates. Review SEM (ML and LLM classifiers) is slower and classifies them. Disposition (tag, mask, quarantine, delete) follows the defect code. The economics are the same too. You cannot put every wafer through e-beam review, so you sample by risk, and you tune thresholds to trade escapes (false negatives, here a missed SSN) against overkill (false positives, here masked data that analysts needed). A good vendor can tell you its escape rate on your data, not just a headline accuracy figure.

> **Going deeper (L3).** Confidence scores combine detector outputs much as a Bayesian spam filter combines word evidence. Each detector contributes a likelihood ratio (a Luhn-valid 16-digit string beside "Visa" is strong evidence; a bare 9-digit number is weak), and column-level aggregation over the sample sharpens the estimate. If 180 of 200 sampled values match, the column is tagged even though 10% did not. Ask vendors whether thresholds are calibrated per data source, and how stewards' corrections feed back into the model.

### DSPM: from labels to posture

Classification says what data is. **DSPM**, a category Gartner began tracking around 2022, combines that with *where it sits* and *who can reach it*, then ranks the exposures.[^dspm-market] Typical findings include a production customer snapshot copied to an unencrypted bucket in a test account, a SharePoint folder of payroll files shared with "everyone", or an AI assistant's index built from a share containing health data. DSPM borrows the model of cloud security posture management, which it often plugs into: continuous scanning, a risk score and a remediation ticket. Adjacent capabilities, such as data detection and response (alerting on unusual access) and data loss prevention (blocking data leaving), are converging into the same products. Cyera's $162M purchase of Trail Security, a DLP company, is one example.[^cyera-trail]

### Protecting data that must be used

Classification and policy decide *whether* someone sees data. A second toolkit changes *what* they see.

| Technique | What it does | Reversible? | Typical use | Watch-outs |
|---|---|---|---|---|
| Static masking | Permanently rewrites values in a copy (dev, test, vendor extracts) | No | Non-production copies | Masked copies drift from production; join keys must stay consistent |
| Dynamic masking | Rewrites values at query time based on policy | Underlying data unchanged | Analytics, BI, agents | Only as strong as the policy and its tags; inference via filters is possible |
| Vaulted tokenization | Swaps a value for a random token, keeping the mapping in a secured vault | Yes, via the vault | Card numbers (PCI), national IDs | The vault is a high-value target and a latency hop |
| Vaultless or format-preserving tokenization | Derives the token cryptographically (e.g., format-preserving encryption) so it keeps the shape of the original | Yes, with the key | Legacy systems that validate formats | Key management becomes the control; same input gives the same token, which enables linkage |
| Hashing or pseudonymisation | One-way transform of identifiers | No (but linkable) | Joining datasets without names | Under GDPR, pseudonymised data is still personal data |
| Differential privacy | Adds calibrated noise to aggregate results within a "privacy budget" | Not applicable | Published statistics, collaboration queries | Accuracy falls for small groups; the budget must be managed |
| Clean rooms | Two parties query combined data under agreed rules without seeing each other's rows | Not applicable | Advertising measurement, retail media | Rules and minimum aggregation thresholds carry all the protection |

*Figure 15.3 — Masking hides values, tokenization substitutes them, and differential privacy and clean rooms release only aggregates. The legal point executives miss is that tokenized or pseudonymised data usually remains personal data under GDPR.*[^gdpr]

Differential privacy moved from theory to production when the US Census Bureau used it for the 2020 census.[^census-dp] Clean rooms became a product category around the same time. AWS Clean Rooms went GA in March 2023 and added differential privacy in April 2024.[^aws-cr] Snowflake bought Samooha in December 2023 to build its clean rooms.[^samooha] LiveRamp paid about $200M for Habu in January 2024.[^habu]

> **Bridge: address translation.** Tokenization is a page table for sensitive values. Applications hold a *virtual* identifier (the token) that is useless on its own, and only a privileged translation step (the vault, or the key for format-preserving schemes) maps it to the *physical* value. As with an MMU, the security comes from controlling who can perform the translation, and the cost is the extra lookup on every dereference. Vaultless schemes are like a fixed hash-based mapping: there is no table to walk, but anyone holding the key can translate everything.

### Lineage-based compliance: access, erasure, retention

GDPR gives individuals a right of access (Article 15) and a right to erasure (Article 17), and controllers must respond within one month, extendable by two further months for complex requests.[^gdpr] Doing this at scale requires the classification engine's entity map (where does this person's data live?) and lineage ([Ch 13](ch13-data-quality-observability-lineage.md)) to show which derived tables, features, embeddings and backups it flowed into. Erasure in a lakehouse is not instant either. A DELETE in Iceberg or Delta only removes the row from the *current* snapshot. The bytes persist until compaction and snapshot expiry run ([Ch 7](../01-data-systems-foundations/ch07-open-table-formats.md)). Retention policy, written as tags such as `retain_until=2027-12-31`, is therefore part of governance, not just storage housekeeping. Embeddings and fine-tuned models raise an open question: whether "erasing" a person requires rebuilding the index or retraining the model. Regulators have not settled it.

## Worked example: an agent asks for "customers at risk of churn"

Maria, a customer-success manager in Dublin, asks her company's AI agent: *"Which of my accounts are at risk of churn, and why?"* The agent works through an MCP server and the semantic layer ([Ch 14](ch14-semantic-layers-and-bi.md), [Ch 22](../03-ai-data-stack/ch22-agents-and-data.md)). The relevant data has already been classified:

- `crm.customers`: `email` and `phone` tagged `pii.contact`; `country` drives a row-level tag `eu_resident`; `marketing_objection` is a consent flag.
- `billing.payments`: `card_number` tagged `pci.pan`, stored tokenized.
- `support.tickets.body`: free text, which an LLM classifier tagged `pii.free_text`, with 3% of tickets also tagged `special_category.health` because customers described medical reasons for cancelling.
- `ml.churn_scores`: derived; lineage shows it was built from all three.

```mermaid
sequenceDiagram
    participant M as Maria
    participant A as Agent
    participant S as Semantic layer and MCP server
    participant C as Catalog and policy engine
    participant Q as Query engine
    participant L as Audit log
    M->>A: Which of my accounts are at risk of churn
    A->>S: Request metric churn_risk by account, purpose retention
    S->>C: Who is asking, for what purpose, which tags apply
    C-->>S: Subject Maria via agent, region EMEA, purpose retention
    C-->>S: Rules - rows owned by Maria, mask pii.contact, drop pci.pan
    C-->>S: Rules - exclude health tickets, exclude marketing objections
    S->>Q: Rewritten SQL with row filter and masking functions
    Q-->>S: 42 accounts, churn score, top drivers, masked email
    S-->>A: Governed result with policy notes
    A-->>M: 42 at-risk accounts, drivers are seat decline and open P1 tickets
    S->>L: Log identity, agent, purpose, tags touched, rows returned
```

*Figure 15.4 — The agent never sees raw card numbers, health narratives or accounts outside Maria's book. The policy is evaluated once per request against tags, not written into the agent's prompt.*

Four things happen that a role-based design would struggle with:

1. **Purpose is an attribute.** The same agent answering a fraud investigator would get different columns. GDPR's purpose-limitation principle becomes executable.
2. **Health data is excluded, not masked.** Health information is a special category under GDPR Article 9, and using it to target retention offers would need an Article 9 basis the company almost certainly lacks. The classifier's `special_category.health` tag removes those ticket bodies from the agent's context entirely, while the derived "open P1 ticket" driver survives.
3. **Objections are honoured automatically.** Under GDPR Article 21, a person may object to profiling for direct marketing, and that objection is absolute.[^gdpr] Rows with `marketing_objection = true` are filtered out before scoring reaches a retention campaign. California's new automated-decision rules, which apply from 1 January 2027, may require separate analysis if scores feed "significant decisions." Most retention marketing would not qualify, but counsel should confirm.[^cppa]
4. **The log is the evidence.** The audit record (who, through which agent, for what purpose, which tags) is what a regulator or auditor will ask for. It is also what lets the DSPM tool notice if the agent starts pulling ten times its usual volume.

The failure mode is just as instructive. Suppose an engineer adds a `notes` column to `crm.customers` and an account manager pastes passport numbers into it. Until the classifier's drift scan tags that column, ABAC has nothing to act on, and the agent could surface it. Classification latency, measured in hours or days, is the real exposure window.

## Design choices and trade-offs

| Decision | Option A | Option B | A wins when… | B wins when… |
|---|---|---|---|---|
| Where policy lives | Platform-native (Unity Catalog, Snowflake Horizon) | Central overlay (Immuta, Privacera, OPA) | One dominant platform; native performance and features matter | Several platforms; one auditable policy set across them |
| How to reach data | Agentless APIs | Agents or scanners inside the network | Cloud and SaaS estates; speed to value | On-prem file shares, mainframes, air-gapped sites |
| Scan depth | Sampling plus metadata | Full content scan | Structured columns, petabyte estates, cost limits | Regulated unstructured stores; proof of absence needed |
| Detector mix | Patterns, dictionaries, EDM | ML or LLM classifiers | Known identifiers; explainability for auditors | Free text, documents, novel data types |
| Value protection | Dynamic masking | Tokenization | Analytics with role-dependent views | Payment data and systems of record where raw values must never land |
| Who owns tags | Central governance team | Data producers (data-mesh style) | Regulated firms that need consistency | Fast-moving domains; owners know their data |

*Figure 15.5 — Most real estates mix both columns. The useful question is which option is the default and how exceptions are governed.*

**Steelmanning the alternatives.** The case for *platform-native* policy is strong. Enforcement inside the engine is fastest, cannot be bypassed by a direct connection, and is improving quickly. Unity Catalog and Snowflake both now evaluate tag-driven policies natively.[^uc-abac][^sf-tag] The case for *overlays* is that few large firms run one platform, and auditors want a single answer to "who can see customer data?" On detectors, the case against LLM classification is cost and repeatability: the same document may be labelled differently on two runs, which an auditor will not accept without confidence thresholds and human review. The case for it is that regex never understood a merger memo.

## Who's who

| Vendor | Owner / status (Dec 2026) | Approach | Structured / unstructured | Deployment | Notable deal or funding |
|---|---|---|---|---|---|
| Everpure Data Intelligence (ex-1touch) | Everpure subsidiary since 2026-05-07 | Discovery, classification, semantic context; data in motion and at rest; MCP interface | Both | Hybrid; Everpure and third-party storage, cloud, SaaS | $125.0M cash (GAAP, 10-Q)[^ep-10q][^ep-oct] |
| Cyera | Independent, private | Agentless cloud DSPM plus DLP | Both | SaaS, cloud-first | $600M Series G at $12B (company-stated, Jun 2026) and $400M extension at over $12B (Sep 2026); bought Trail Security for $162M and Oasis Security ($1B, company-stated, closed 2026-09-03)[^cyera-g][^cyera-ext][^cyera-trail][^cyera-oasis] |
| BigID | Independent, private | Identity-centric discovery and privacy | Both | SaaS or self-hosted | Series E (Riverwood) valued "over $1B" (company-stated, 2024)[^bigid] |
| Varonis | Proofpoint (closed 2026-12-28); formerly listed as VRNS | File-permission and activity analytics; DSPM | Mostly unstructured, expanding | SaaS (transition from on-prem) | $6.3B transaction value (~$5.71B equity value), $49.75/share cash; announced 2026-10-15; closed 2026-12-28[^varonis-8k][^varonis-proxy] |
| Securiti | Veeam (closed 2025-12-11) | Privacy operations plus DSPM ("data command center") | Both | Hybrid | $1.725B[^securiti] |
| Normalyze | Proofpoint (agreed 2024-10-29) | Agentless, in-place DSPM scanning | Both | Cloud | Undisclosed[^normalyze] |
| Dig Security | Palo Alto Networks (Prisma Cloud) | Agentless DSPM plus data detection and response | Both | Cloud | $255.4M (GAAP, closed 2023-12-05)[^dig] |
| Sentra | Independent, private | Agentless cloud DSPM | Both | Cloud, SaaS | $50M Series B (Apr 2025); >$100M raised (company-stated)[^sentra] |
| Laminar / Flow / Eureka | Rubrik / CrowdStrike / Tenable | DSPM absorbed into backup and security suites | Both | Cloud | Laminar $104.9M (Aug 2023; S-1); Flow $96.4M net cash (Mar 2024; 10-Q); Eureka $29.2M net cash (2024; 10-Q); all GAAP[^dspm-tuckins] |
| Microsoft Purview | Microsoft | Sensitivity labels, DLP, EDM, trainable classifiers, DSPM for AI | Both; deepest in M365 | Cloud | Licensed through Microsoft 365 and Purview plans[^purview-class][^purview-dspm] |
| Google Sensitive Data Protection | Google Cloud | Inspection, de-identification, discovery profiles | Both | Cloud | Usage or subscription pricing[^gsdp] |
| Amazon Macie | AWS | ML plus managed identifiers for S3 | Mostly unstructured objects in S3 | Cloud | From $1.00/GB inspected, falling to $0.25 above 500 TB a month (list)[^macie] |
| Immuta | Independent, private | ABAC policy overlay; agent data provisioning | Structured | SaaS, pushes into Snowflake and Databricks | $100M Series E (2022)[^immuta] |
| Privacera | Independent, private | Ranger-based cross-platform policy | Structured | SaaS or self-hosted | $50M Series B (2021)[^privacera] |

*Figure 15.6 — Independent DSPM vendors are being bought by security, backup and now storage companies. Cyera is the main well-funded independent left, and the clouds bundle "good enough" classification into their platforms.*

**Positioning.** Three groups compete. *Security platforms* (Palo Alto, Proofpoint, CrowdStrike, Tenable) buy DSPM to add data context to threat and identity products. *Data-protection and backup vendors* (Veeam–Securiti, Rubrik–Laminar) buy it because they already hold copies of everything and want to sell "know what's in your backups." *Data platforms and clouds* (Databricks, Snowflake, Microsoft, Google, AWS) build classification into their catalogs, so tags are created where policy is enforced. Databricks also bought Okera for data-access governance in 2023.[^okera] The clouds kept extending in late 2026. Microsoft previewed Purview DLP for Copilot that blocks sensitive files even when they carry no label, plus data-security controls for AI agents on Windows endpoints.[^ignite26] Oracle's "Deep Trust" architecture enforces each end user's access rules on every SQL request inside the database, and declarative SQL Assertions enforce business rules such as spend limits, so an agent cannot route around them.[^oracle-deeptrust] Varonis's price, about 8.5x its calendar-2026 revenue guidance on the $6.3B transaction value or about 7.7x on the ~$5.71B equity value (estimates using the $737M guidance midpoint), is the clearest public mark for a scaled, public vendor in the category. The deal closed quickly. It was signed on 2026-10-15, stockholders approved it on 2026-12-22, and it closed on 2026-12-28, ahead of the first-half-2027 date given at signing, although it needed US antitrust (HSR) review and clearances in Australia, France, Italy, Luxembourg and the UK.[^varonis-8k][^varonis-proxy] Varonis's SaaS ARR reached $774.6M in Q3 2026 (+42%, company-stated), so the price is about 8.1x SaaS ARR on the transaction value (estimate).[^varonis-q3] Cyera's $12B, reportedly about 80x ARR (a figure the company disputed), is the growth-scarcity mark.[^cyera-g] The largest new signal is CrowdStrike–Zscaler: 1.135 CrowdStrike shares per Zscaler share, about $260.41 a share, a ~34% premium, with close expected in the second half of CrowdStrike's FY2028 (Aug 2027–Jan 2028).[^crwd-zs] In the same month CrowdStrike also bought Dreadnode (AI red-teaming, $77.2M, closed) and agreed to buy Fiddler AI (agent observability, $400.0M).[^crwd-ai] Data security, identity and AI-agent controls are being assembled into a few security platforms.

**Everpure's position.** Everpure followed the backup vendors' logic but from primary storage, and at a far lower price ($125M versus $1.725B for Securiti). Based on public information, options a strategy team might evaluate include:

- *Feature path.* Use Data Intelligence to make Everpure arrays (and rivals' arrays) self-describing, for example by flagging that a FlashBlade bucket feeding a retrieval index contains `special_category` data before Data Stream vectorises it.[^ep-cw]
- *Integration path.* Publish tags into the catalogs customers already run, such as Unity Catalog, Snowflake Horizon and Purview, so that Everpure becomes the classification source and the platforms do the enforcing. This avoids competing with Cyera on security features.
- *Platform path.* Extend into DSPM and access governance. That would put Everpure up against Proofpoint–Varonis, Veeam–Securiti and the clouds, which is a larger market but a much more crowded one.

The bear case is that classification is becoming a free feature of catalogs and clouds. The bull case is that no catalog sees the unstructured and shadow copies that storage sees. [Ch 33](../04-company-deep-dives/ch33-governance-catalog-security-companies.md) profiles these companies, and [Ch 45](../06-history-and-future/ch45-storage-moving-up-the-stack.md) puts the move in the context of storage vendors moving up the stack.

## History and trajectory

```mermaid
timeline
    title Privacy and AI regulation that drives governance demand, 2016 to 2028
    2016 : GDPR adopted in April
    2018 : GDPR applies from 25 May : CCPA signed in California
    2020 : CCPA takes effect : Schrems II invalidates Privacy Shield : CPRA approved by voters
    2021 : China PIPL takes effect 1 November
    2023 : CPRA operative : EU US Data Privacy Framework adopted : Meta fined 1.2 billion euros : EU Data Act published
    2024 : EU AI Act enters into force 1 August
    2025 : DORA applies 17 January : AI Act bans and GPAI duties begin : EU Data Act applies 12 September : Latombe challenge to DPF dismissed : Digital Omnibus proposed
    2026 : California risk assessment rules apply : AI Omnibus law delays high-risk duties : Council mandate on GDPR Omnibus : AI content transparency from 2 December
    2027 : California ADMT rules apply 1 January : Louisiana and Oklahoma laws apply 1 January : Data Act switching fees end : Annex III high-risk duties from 2 December
    2028 : Vermont law applies 1 January : Annex I high-risk duties from 2 August : First California audit filings due
```

*Figure 15.7 — Regulation arrives in waves. Each wave (GDPR 2018, US states from 2020, the AI Act from 2025) has produced a new round of classification and governance spending.*

**Three waves of demand.** *Wave 1 (2016–2019): privacy compliance.* GDPR, adopted in 2016 and applied from May 2018, allows fines of up to €20M or 4% of worldwide turnover, whichever is higher.[^gdpr] It created the DSAR and erasure workloads that BigID, OneTrust and Securiti built businesses on. California followed with the CCPA (effective 2020) and the CPRA (operative 2023).[^ccpa] *Wave 2 (2020–2024): sovereignty and cloud sprawl.* The CJEU's Schrems II judgment (July 2020) struck down the EU–US Privacy Shield and made transfer impact assessments routine.[^schrems] The 2023 Data Privacy Framework survived a first challenge in the EU General Court in September 2025, though an appeal remains possible.[^latombe] China's PIPL (November 2021) added data-localisation and cross-border transfer controls.[^pipl] Meanwhile cloud migration scattered copies across accounts, and cloud-native DSPM appeared to find them. *Wave 3 (2025 onward): AI and resilience.* The EU AI Act entered into force in August 2024.[^aiact] Its Article 10 requires high-risk systems to use training, validation and test data subject to documented governance, and the 2026 Omnibus moved those high-risk obligations to December 2027 (standalone systems) and August 2028 (product-embedded systems).[^omnibus] DORA, applicable to EU financial firms since January 2025, requires ICT risk management and registers of third-party providers.[^dora] The EU Data Act, applicable since September 2025, gives users rights to data from connected products and gives cloud customers switching rights.[^dataact]

In the US, there is still no federal privacy law. By December 2026, 23 states had comprehensive privacy laws on the Future of Privacy Forum's count; trackers that include Florida's narrower law say 24.[^iapp] Four of these laws passed in 2026 and are not yet in force: Louisiana and Oklahoma start on 2027-01-01, Alabama on 2027-05-01 and Vermont on 2028-01-01.[^venable-states] For a multinational, the practical effect is that "where is personal data, whose is it, and which law applies" has to be answered continuously, by machine.

**What's next.** The GDPR part of the EU Digital Omnibus, proposed in November 2025, would have narrowed what counts as personal data and added AI-processing provisions. The Council adopted its negotiating mandate on 2026-10-21. That mandate keeps the current definition of personal data but adds a provision on pseudonymisation and identifiability, extends the breach-notification deadline, replaces the proposed single EU incident-reporting entry point with national ones and modernises cookie rules. The European Parliament had no position yet, so trilogues had not started and GDPR and the Data Act apply unchanged.[^omnibus][^council-omnibus] The AI Omnibus is a separate regulation that is already law, so the AI Act dates above stand. Agent governance (purpose-bound credentials, MCP gateways, per-agent audit) is the next build-out. Snowflake's purchase of Natoma, an MCP gateway company (announced 2026-05-27, closed 2026-06-03, $128.3M preliminary purchase consideration, mostly stock), shows platform vendors moving into this space.[^natoma] Catalog vendors are following: Collibra bought trail ML in October 2026 to check AI systems against the EU AI Act, ISO 42001 and the NIST AI RMF and to enforce policy where agents run.[^collibra-trail]

## Numbers that matter

| Metric | Value | Basis | Source / date |
|---|---|---|---|
| GDPR fines, year from 28 Jan 2025 | ~€1.2B | Survey aggregate | DLA Piper, Jan 2026[^dla] |
| Cumulative GDPR fines, May 2018 to 10 Jan 2026 | ~€7.1B | Survey aggregate | DLA Piper, Jan 2026[^dla] |
| Personal-data breach notifications in Europe | 443 per day (+22%) | Survey aggregate | DLA Piper, Jan 2026[^dla] |
| Largest single GDPR fine | €1.2B (Meta, May 2023) | Regulator decision | Irish Data Protection Commission, 2023-05-22[^meta-fine] |
| Average breach cost, global / US | $4.44M (−9%) / $10.22M | Survey estimate (Ponemon for IBM) | IBM, Jul 2025[^ibm] |
| Extra cost where shadow AI was high | ~$670,000 | Survey estimate | IBM, 2025[^ibm-ai] |
| GDPR maximum fine | €20M or 4% of worldwide turnover | Statute (Art. 83) | GDPR[^gdpr] |
| DSAR response deadline | 1 month, +2 for complex cases | Statute (Art. 12) | GDPR[^gdpr] |
| Amazon Macie inspection price | $1.00 per GB for the first 50 TB a month, $0.50 to 500 TB, $0.25 above | Vendor list price | AWS, retrieved 2026-12-30[^macie] |
| Full scan of 1 PB | ~$0.4M in one month with AWS's volume tiers | Estimate | Derived from [^macie] |
| Proofpoint–Varonis (closed 2026-12-28) | $6.3B transaction value (~$5.71B equity); ~8.5x CY2026 revenue guidance (~7.7x on equity value); ~8.1x Q3 2026 SaaS ARR | Disclosed; multiples are estimates | Varonis 8-K Ex. 99.1, 2026-10-15; DEFM14A, 2026-11-16[^varonis-8k][^varonis-proxy][^varonis-q3] |
| CrowdStrike–Zscaler (pending) | ~$43.9B; 1.135 CRWD shares per ZS share (~34% premium) | Disclosed | Zscaler 8-K, 2026-11-23[^crwd-zs] |
| Veeam–Securiti | $1.725B | Company-stated | Business Wire, 2025-12-11[^securiti] |
| Everpure–1touch | $125.0M cash | GAAP, 10-Q | Everpure 10-Q, 2026-06[^ep-10q] |
| Cyera latest marks | $600M at $12B (Jun 2026); $400M extension at over $12B (Sep 2026) | Company-stated | Cyera, Jun 2026; Goldman Sachs, 2026-09-22[^cyera-g][^cyera-ext] |
| DSPM market size | No agreed figure: $1.36B for 2025 (Research and Markets); other houses run from ~$415M for 2024 to ~$2B for 2025 | Research-house estimates, methods not public | Research and Markets, 2026-12-22; Palo Alto Networks Cyberpedia[^dspm-market] |

*Figure 15.8 — Fines are large but rare. Breach costs and the growing number of AI-related incidents do more to drive budgets. The marks for data context range from about 8x revenue for a scaled listed vendor (Varonis, bought by Proofpoint) to a reported ~80x ARR for a private growth round (Cyera, a figure the company disputed).*

## Storage bridge

> **Storage bridge.** Classification is metadata about content, and storage already holds much of that metadata: object tags, file ACLs, snapshot catalogs, access logs. A storage-resident classifier can scan close to the data without egress, deduplicate scans across snapshots that share blocks, and tag shadow copies (backups, clones, scratch buckets) that no catalog ever registered. The hard parts are the read load placed on production arrays and writing tags *out* to the catalogs where policy is enforced. See the companion *Everpure Tech Atlas* for snapshot, metadata and object-tagging mechanics.

## Conversation playbook

**Questions for a PM**

1. "When your classifier tags a column, where does that tag go: your own console, or Unity Catalog, Snowflake Horizon and Purview, so their engines enforce it? How long does it take?"
2. "What share of your customers' sensitive data findings come from unstructured stores and from copies no catalog knew about?"
3. "How do you price: per GB scanned, per data store, or per identity? What happens to the customer's bill when they double their data?"

**Questions for an engineer**

1. "Walk me through your sampling strategy for a 2 PB S3 estate and a 50 TB SMB share. What are the escape rate and the false-positive rate, measured on real customer data?"
2. "Where do your LLM classifiers run, what data leaves the customer's boundary, and how do you make labels repeatable enough for audit?"
3. "How do you resolve a detection to a specific data subject across systems, and how do you prove an erasure request was completed in backups and derived tables?"

**What good answers sound like.** Specific and measured: "We sample 500 rows per column and escalate to a full scan above 0.8 confidence for `pci` types"; "tags sync to Unity Catalog governed tags within 15 minutes"; "LLM classification runs in the customer's VPC, with no content leaving it." Good answers separate detection accuracy from enforcement and admit that classification latency is a live exposure.

**Don't say this**

- "Tokenized data isn't personal data." Under GDPR, pseudonymised data generally remains personal data if anyone can re-identify it.
- "We have RBAC, so we're governed." Without classification, roles protect tables, not the sensitive columns and documents inside them.
- "DSPM replaces the catalog." DSPM finds and scores risk. Catalogs and engines enforce policy.
- "Classification is a one-time project." Estates change daily. Drift monitoring is the product.
- "The EU AI Act high-risk rules apply from August 2026." The 2026 Omnibus moved them to December 2027 and August 2028.

## Going deeper

- NIST SP 800-162, for the formal ABAC model (subject, object, environment, policy).[^nist-abac]
- OPA documentation, especially Rego and the decision/enforcement split.[^opa]
- Snowflake tag-based masking and Databricks ABAC docs, to see how tags become SQL rewrites.[^sf-tag][^uc-abac]
- Microsoft Purview data classification overview, for EDM, fingerprinting and trainable classifiers.[^purview-class]
- Dwork, McSherry, Nissim and Smith (2006), the founding paper on differential privacy.[^dwork]

## Key terms

- [Role-based access control](../glossary.md#role-based-access-control) — permissions granted to roles, and roles assigned to users.
- [Attribute-based access control](../glossary.md#attribute-based-access-control) — access decided at request time from attributes of user, data, action and context.
- [Row-level security](../glossary.md#row-level-security) — a policy that filters which rows a user can see.
- [Column-level security](../glossary.md#column-level-security) — a policy that blocks or masks specific columns.
- [Dynamic data masking](../glossary.md#dynamic-data-masking) — rewriting sensitive values at query time based on policy.
- [Static data masking](../glossary.md#static-data-masking) — permanently replacing sensitive values in a copy of the data.
- [Tag-based policy](../glossary.md#tag-based-policy) — a policy attached to a tag so it applies to every object carrying that tag.
- [Policy engine](../glossary.md#policy-engine) — software that evaluates access rules and returns allow, deny or transform decisions.
- [Open Policy Agent](../glossary.md#open-policy-agent) — CNCF general-purpose policy engine using the Rego language.
- [Apache Ranger](../glossary.md#apache-ranger) — open-source policy framework for Hadoop-era data platforms.
- [Data classification](../glossary.md#data-classification) — labelling data by type and sensitivity.
- [Data discovery](../glossary.md#data-discovery) — finding where data stores and sensitive data exist.
- [Exact data match](../glossary.md#exact-data-match) — detecting sensitive data by matching hashed values from a reference table.
- [Luhn checksum](../glossary.md#luhn-checksum) — check-digit algorithm that validates card-number candidates.
- [Named-entity recognition](../glossary.md#named-entity-recognition) — ML that tags names, places and other entities in text.
- [Entity resolution](../glossary.md#entity-resolution) — linking records across systems to the same real-world person or thing.
- [Data security posture management](../glossary.md#data-security-posture-management) — continuous discovery of sensitive data, who can access it and where it is exposed.
- [Shadow data](../glossary.md#shadow-data) — copies of data outside governed, catalogued systems.
- [Data loss prevention](../glossary.md#data-loss-prevention) — controls that detect and block sensitive data leaving approved boundaries.
- [Tokenization](../glossary.md#tokenization) — replacing a sensitive value with a surrogate token.
- [Format-preserving encryption](../glossary.md#format-preserving-encryption) — encryption whose output keeps the original value's format.
- [Pseudonymisation](../glossary.md#pseudonymisation) — processing data so it cannot be attributed to a person without separate information.
- [Differential privacy](../glossary.md#differential-privacy) — adding calibrated noise so outputs reveal little about any individual.
- [Data clean room](../glossary.md#data-clean-room) — environment where parties analyse combined data without seeing each other's rows.
- [Data subject access request](../glossary.md#data-subject-access-request) — an individual's legal request to see the personal data held on them.
- [Right to erasure](../glossary.md#right-to-erasure) — GDPR right to have personal data deleted in defined circumstances.
- [Purpose limitation](../glossary.md#purpose-limitation) — principle that data be used only for specified, compatible purposes.
- [Data sovereignty](../glossary.md#data-sovereignty) — data being subject to the laws of the place it is stored or its subjects reside.
- [Model Context Protocol](../glossary.md#model-context-protocol) — open protocol for connecting AI agents to tools and data.

## Sources

[^ep-wwt]: World Wide Technology (reposting Pure Storage press release), "Pure Storage rebrands to Everpure and announces intent to acquire 1touch," https://www.wwt.com/news/pure-storage-rebrands-to-everpure-and-announces-intent-to-acquire-1touch, published 2026-02-23; retrieved 2026-11-01. Also Cleary Gottlieb, "Everpure (f/k/a Pure Storage) to Acquire 1touch," https://www.clearygottlieb.com/news-and-insights/news-listing/everpure-f-k-a-pure-storage-to-acquire-1touch, published 2026-02; retrieved 2026-11-01.
[^ep-10q]: Everpure, Inc., Form 10-Q for the quarter ended 2026-05-03 (1touch closed 2026-05-07; $125.0M stated cash consideration, subject to adjustments and escrow), SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0001474432/000147443226000061/pstg-20260503.htm, published 2026-06; retrieved 2026-11-01. Closing also announced by Cleary Gottlieb, https://www.clearygottlieb.com/news-and-insights/news-listing/everpure-completes-acquisition-of-1touch, 2026-05-11.
[^ep-cw]: Computer Weekly, "Everpure aims to bridge AI data gap with Universal Data Intelligence," https://www.computerweekly.com/news/366644438/Everpure-aims-to-bridge-AI-data-gap-with-Universal-Data-Intelligence, published 2026-06; retrieved 2026-11-01 (via `meta/research-briefing.md`). See also Everpure via PR Newswire, "Everpure Unveils Data-Primacy Architecture for the AI Era," https://www.prnewswire.com/news-releases/everpure-unveils-data-primacy-architecture-for-the-ai-era-302803097.html, 2026-06-17.
[^ep-oct]: HPCwire/AIwire, "Everpure enhances Data Intelligence to bolster customer AI projects," https://www.hpcwire.com/aiwire/2026/10/07/verpure-enhances-data-intelligence-to-bolster-customer-ai-projects/, published 2026-10-07; retrieved 2026-11-01. Trade-press account of File Edition and MCP integration; Everpure's own release not located.
[^1touch-inventa]: 1touch.io (vendor blog syndicated by Security Boulevard), "Sensitive data discovery the 1touch.io Inventa way," https://securityboulevard.com/2021/07/sensitive-data-discovery-the-1touch-io-inventa-way/, published 2021-07; retrieved 2026-11-01. Vendor-authored; describes network-traffic-led, agentless discovery.
[^cyera-g]: SecurityWeek, "Cyera raises $600 million at $12 billion valuation," https://www.securityweek.com/cyera-raises-600-million-at-12-billion-valuation/amp/, published 2026-06; retrieved 2026-11-01 (as recorded in `data/private_funding.csv`). The ~80x ARR multiple was press-reported (Calcalist/TechCrunch per secondary summaries) and disputed by a Cyera spokesperson. Prior round: StorageNewsletter, "Cyera raised $400 million at $9 billion valuation," https://www.storagenewsletter.com/2026/01/06/cyera-raised-400-million-at-9-billion-valuation/, 2026-01-06.
[^cyera-trail]: Cyera, "Cyera acquires Trail Security for $162M…," press release, https://www.cyera.com/press-releases/cyera-acquires-trail-security-for-162m-redefining-ai-powered-data-security-with-comprehensive-data-loss-prevention, published 2024-10-17; retrieved 2026-11-01.
[^bigid]: Foley & Lardner, "Foley represents Riverwood Capital as lead investor in Series E round for BigID," https://www.foley.com/news/2024/03/foley-represents-riverwood-capital-as-lead-investor-in-series-e-round-for-bigid/, published 2024-03; retrieved 2026-11-01. Valuation "over $1B" is company-stated (per `data/private_funding.csv`).
[^varonis-8k]: Varonis Systems, Inc., Form 8-K Exhibit 99.1 (merger agreement with Proofpoint), SEC EDGAR, https://www.sec.gov/Archives/edgar/data/0001361113/000121390026109901/ea030861001ex99-1.htm, published 2026-10-15; retrieved 2026-11-01. SiliconANGLE, "Proofpoint agrees to buy data security company Varonis for $6.3B in cash," https://siliconangle.com/2026/10/15/proofpoint-agrees-to-buy-data-security-company-varonis-for-6-3b-in-cash/, 2026-10-15. Revenue multiple uses the FY2026 (calendar) guidance midpoint of $735–739M in `data/public_comps.csv` (estimate). Per `meta/verified-facts.md` item 14, $6.3B is the transaction value and ~$5.71B the equity value; at signing, close was expected in 1H 2027.
[^normalyze]: Proofpoint, "Proofpoint Signs Definitive Agreement to Acquire Normalyze," press release, https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-signs-definitive-agreement-acquire-normalyze, published 2024-10-29; retrieved 2026-11-01. Terms undisclosed.
[^securiti]: Veeam via Business Wire, "Veeam Completes Acquisition of Securiti AI…," https://www.businesswire.com/news/home/20251211040418/en/Veeam-Completes-Acquisition-of-Securiti-AI-to-Create-the-Industrys-First-Trusted-Data-Platform-for-Accelerating-Safe-AI-at-Scale, published 2025-12-11; retrieved 2026-11-01. $1.725B as stated in deal coverage. Announced 2025-10-21: Veeam, "Veeam to acquire Securiti AI," https://www.veeam.com/company/press-release/veeam-to-acquire-securiti-ai.html; TechCrunch, https://techcrunch.com/2025/10/21/veeam-acquires-data-security-company-securiti-ai-for-1-7bn, published 2025-10-21; retrieved 2026-12-03.
[^dig]: Palo Alto Networks, Form 10-Q for the quarter ended 2024-01-31, https://www.sec.gov/Archives/edgar/data/1327567/000132756724000005/panw-20240131.htm, filed 2024-02-21 (total purchase consideration $255.4M, of which $247.6M cash; closed 2023-12-05; GAAP); Palo Alto Networks press release, https://www.paloaltonetworks.com/company/press/2023/palo-alto-networks--announces-intent-to-acquire-cloud-security-start-up-dig-security, published 2023-10-31 (announcement); retrieved 2026-12-30. The ~$400M headline appears in the press and on the company's own acquisitions page, https://www.paloaltonetworks.com/cyberpedia/palo-alto-networks-strategic-acquisitions, but is not the accounting price. Replacement equity worth $72.0M was also issued, of which $7.8M counts as consideration and the rest is expensed later.
[^sentra]: Sentra via Business Wire, Series B announcement ($50M led by Key1 Capital; >$100M total raised, company-stated), https://www.businesswire.com/news/home/20250422569273/en, published 2025-04-22; retrieved 2026-11-01. Series A: Help Net Security, https://www.helpnetsecurity.com/2023/02/02/sentra-funding/, 2023-02-02.
[^dspm-tuckins]: Tenable Holdings, Form 10-Q for the quarter ended 2024-09-30 (Eureka: $29.2M cash, net of $0.4M cash acquired), https://www.sec.gov/Archives/edgar/data/1660280/000166028024000153/tenb-20240930.htm, published 2024-11, retrieved 2026-11-01; CrowdStrike Holdings, Form 10-Q for the quarter ended 2024-04-30, Note 9 (Flow Security, closed 2024-03-26: $96.4M cash, net of $0.8M cash acquired, plus $0.5M of replacement awards), https://www.sec.gov/Archives/edgar/data/1535527/000153552724000013/crwd-20240430.htm, published 2024-06, retrieved 2026-12-30; Rubrik, Form S-1, Note 4 (Laminar, August 2023: $104.9M purchase consideration, of which $90.8M cash and the rest stock; a further $23.8M held back is expensed as service cost), https://www.sec.gov/Archives/edgar/data/1943896/000119312524083525/d359771ds1.htm, published 2024-04-01, retrieved 2026-12-30.
[^okera]: Futurum Group, "Databricks Acquires Okera," https://futurumgroup.com/insights/databricks-acquires-okera, published 2023-05; retrieved 2026-11-01 (per `data/ma_deals.csv`).
[^immuta]: Immuta via Business Wire, "Immuta Raises $100 Million in Series E Funding," https://www.businesswire.com/news/home/20220608005624/en, published 2022-06-08; Immuta newsroom (2026 agentic data-provisioning launches), https://www.immuta.com/newsroom/press-releases/; retrieved 2026-11-01.
[^privacera]: Insight Partners, "Privacera Secures $50 Million Series B…," https://www.insightpartners.com/ideas/privacera-secures-50-million-series-b-advances-cloud-first-data-governance-and-security-across-global-organizations/, published 2021-03; Privacera leadership page (founders created Apache Ranger), https://privacera.com/leadership/; retrieved 2026-11-01.
[^opa]: Open Policy Agent, "Documentation," https://www.openpolicyagent.org/docs, living document; retrieved 2026-11-01.
[^opa-apple]: T. Koponen, T. Hinrichs, T. Sandall, "A note from Teemu, Tim, and Torin to the Open Policy Agent community," OPA blog, https://openpolicyagent.org/blog/note-from-teemu-tim-and-torin-to-the-open-policy-agent-community-2dbbfe494371, published 2025-08; retrieved 2026-11-01.
[^ranger]: Apache Software Foundation, "Apache Ranger," https://ranger.apache.org/, living document; retrieved 2026-11-01.
[^uc-abac]: Databricks blog, "ABAC row filtering and column masking policies, governed tags and data classification are now generally available," https://www.databricks.com/blog/abac-row-filtering-and-column-masking-policies-governed-tags-and-data-classification-are-now, published 2026-05-13; Databricks release notes, April 2026 (ABAC GA 2026-04-28; governed tags GA 2026-04-02), https://docs.databricks.com/aws/en/release-notes/product/2026/april; retrieved 2026-12-30.
[^sf-tag]: Snowflake documentation, "Tag-based masking policies," https://docs.snowflake.com/en/user-guide/tag-based-masking-policies, and "Attribute-based access control (ABAC) using tag-based policies," https://docs.snowflake.com/en/user-guide/tag-based-policies, living documents; retrieved 2026-11-01. Masking GA; aggregation, row access, projection and join policies listed as public preview for tag-based use.
[^purview-class]: Microsoft Learn, "Data classification overview" (sensitive information types, exact data match, document fingerprinting, trainable classifiers), https://learn.microsoft.com/en-us/purview/data-classification-overview, living document; retrieved 2026-11-01.
[^purview-dspm]: Microsoft Learn, "Microsoft Purview Data Security Posture Management (DSPM) for AI," https://learn.microsoft.com/en-us/purview/dspm-for-ai, living document; retrieved 2026-11-01.
[^gsdp]: Google Cloud, "Sensitive Data Protection pricing" (discovery billed by bytes profiled or subscription units), https://cloud.google.com/sensitive-data-protection/pricing, living document; retrieved 2026-11-01.
[^macie]: AWS, "Amazon Macie pricing," https://aws.amazon.com/macie/pricing/, and "Understanding estimated usage costs for Macie," https://docs.aws.amazon.com/macie/latest/user/account-mgmt-costs-calculations.html, living documents; US East (N. Virginia) list prices from the AWS price file behind the pricing page, https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/macie/USD/current/macie.json: $1.00/GB for the first 50 TB a month, $0.50/GB for the next 450 TB, $0.25/GB above 500 TB; retrieved 2026-12-30. Cost per PB is our arithmetic (estimate).
[^dspm-market]: Palo Alto Networks Cyberpedia, "DSPM market," https://www.paloaltonetworks.com/cyberpedia/dspm-market, n.d.; Research and Markets, "Data Security Posture Management (DSPM) Market - Global Forecast (2026-2036)," GlobeNewswire, https://www.globenewswire.com/news-release/2026/12/22/3426237/0/en/data-security-posture-management-dspm-market-global-forecast-2026-2036-ai-adoption-cloud-data-sprawl-and-regulation-drive-19-2-cagr-and-a-9-96-billion-opportunity.html, published 2026-12-22 ($1.36B in 2025, $1.72B in 2026); retrieved 2026-12-30. The first is a vendor source citing Gartner (2022 Hype Cycle entry; 2025 Market Guide for DSPM dated 2025-09-17, paywalled) and several research houses. Treat all market sizes as estimates.
[^census-dp]: US Census Bureau, "Disclosure Avoidance and the 2020 Census" / differential privacy, https://www.census.gov/programs-surveys/decennial-census/decade/2020/planning-management/process/disclosure-avoidance/differential-privacy.html, living document; retrieved 2026-12-30.
[^aws-cr]: AWS, "AWS Clean Rooms is now generally available," https://aws.amazon.com/about-aws/whats-new/2023/03/aws-clean-rooms-generally-available, published 2023-03-21; "AWS Clean Rooms Differential Privacy is now generally available," https://aws.amazon.com/about-aws/whats-new/2024/04/aws-clean-room-differential-privacy, published 2024-04-10; retrieved 2026-11-01.
[^samooha]: TechCrunch, "Snowflake goes all in on data clean rooms with Samooha acquisition," https://techcrunch.com/2023/12/18/snowflake-goes-all-in-on-data-clean-rooms-with-samooha-acquisition, published 2023-12-18; retrieved 2026-11-01.
[^habu]: LiveRamp Holdings, Form 8-K Exhibit 99.1 (agreement to acquire Habu for ~$200M), https://www.sec.gov/Archives/edgar/data/733269/000110465924004503/tm243478d1_ex99-1.htm, published 2024-01-17; retrieved 2026-11-01.
[^gdpr]: Regulation (EU) 2016/679 (General Data Protection Regulation), EUR-Lex, https://eur-lex.europa.eu/eli/reg/2016/679/oj, published 2016-05-04 (applies from 2018-05-25); Articles 4(5), 9, 12, 15, 17, 21, 83 and Recital 26; retrieved 2026-11-01.
[^dla]: DLA Piper, "DLA Piper GDPR Fines and Data Breach Survey: January 2026," https://www.dlapiper.com/en/insights/publications/2026/01/dla-piper-gdpr-fines-and-data-breach-survey-january-2026, published 2026-01; full report PDF https://blogs.dlapiper.com/advocatus/files/2026/01/dla-piper-gdpr-fines-and-data-breach-survey-2026.pdf; retrieved 2026-11-01.
[^meta-fine]: Data Protection Commission (Ireland), "Data Protection Commission announces conclusion of inquiry into Meta Ireland" (fine set after a binding decision of the European Data Protection Board), https://www.dataprotection.ie/en/news-media/press-releases/Data-Protection-Commission-announces-conclusion-of-inquiry-into-Meta-Ireland, published 2023-05-22; retrieved 2026-12-30.
[^ibm]: IBM, "Cost of a Data Breach Report 2025" (research by Ponemon Institute), https://www.ibm.com/reports/data-breach, published 2025-07; retrieved 2026-11-01. Cross-checked with CyberScoop, https://cyberscoop.com/ibm-cost-data-breach-2025/, 2025-07.
[^ibm-ai]: IBM X-Force, "2025 Cost of a Data Breach Report: Navigating the AI rush without sidelining security," https://www.ibm.com/think/x-force/2025-cost-of-a-data-breach-navigating-ai, published 2025-07; retrieved 2026-11-01. Survey estimates.
[^iapp]: Future of Privacy Forum, "FPF Releases Third Annual Report on the State Comprehensive Privacy Law Landscape" (23 states, Florida excluded), https://fpf.org/blog/fpf-releases-third-annual-report-on-the-state-comprehensive-privacy-law-landscape/, published 2026-12-09; MultiState, "Twenty-Four States Now Have Comprehensive Consumer Privacy Laws" (Florida included), https://www.multistate.us/insider/2026/10/28/twenty-four-states-now-have-comprehensive-consumer-privacy-laws, published 2026-10-28; retrieved 2026-12-30. The IAPP tracker, https://iapp.org/resources/article/us-state-privacy-legislation-tracker, shows its state list to members only.
[^cppa]: California Privacy Protection Agency, "California Finalizes Regulations to Strengthen Consumers' Privacy," https://www.cppa.ca.gov/announcements/2025/20250923.html, published 2025-09-23; Skadden, https://www.skadden.com/insights/publications/2025/10/california-finalizes-cppa-regulations, 2025-10; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^ccpa]: State of California Department of Justice, "California Consumer Privacy Act (CCPA)," https://oag.ca.gov/privacy/ccpa, living document (CCPA effective 2020-01-01; CPRA amendments operative 2023-01-01); retrieved 2026-11-01.
[^aiact]: Regulation (EU) 2024/1689 (Artificial Intelligence Act), EUR-Lex, https://eur-lex.europa.eu/eli/reg/2024/1689/oj, published 2024-07-12 (in force 2024-08-01; Article 10 on data governance); retrieved 2026-11-01.
[^omnibus]: Council of the EU, "Artificial intelligence: Council and Parliament agree to simplify and streamline rules," https://www.consilium.europa.eu/en/press/press-releases/2026/05/07/artificial-intelligence-council-and-parliament-agree-to-simplify-and-streamline-rules/, published 2026-05-07; Future of Privacy Forum, "The AI Act implementation timeline: What changes under the AI Omnibus?," https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus/, 2026 (Regulation (EU) 2026/1744, OJ 2026-07-24; Annex III to 2027-12-02, Annex I to 2028-08-02). GDPR Omnibus status: MediaLaws tracker, https://www.medialaws.eu/digital-omnibus-legislative-tracker/, 2026; retrieved 2026-11-01 (via `meta/research-briefing.md`).
[^dataact]: Regulation (EU) 2023/2854 (Data Act), EUR-Lex, https://eur-lex.europa.eu/eli/reg/2023/2854/oj, published 2023-12-22 (applies from 2025-09-12); Society for Computers and Law, "EU Data Act in force from 12 September 2025," https://www.scl.org/eu-data-act-in-force-from-12-september-2025/, 2025-09; retrieved 2026-11-01.
[^dora]: Regulation (EU) 2022/2554 (Digital Operational Resilience Act), EUR-Lex, https://eur-lex.europa.eu/eli/reg/2022/2554/oj, published 2022-12-27 (applies from 2025-01-17); retrieved 2026-11-01.
[^schrems]: Court of Justice of the EU, Case C-311/18, *Data Protection Commissioner v Facebook Ireland and Maximillian Schrems* ("Schrems II"), judgment of 2020-07-16, https://curia.europa.eu/juris/liste.jsf?num=C-311/18; retrieved 2026-11-01.
[^latombe]: IAPP, "European General Court dismisses Latombe challenge, upholds EU-US Data Privacy Framework," https://iapp.org/news/a/european-general-court-dismisses-latombe-challenge-upholds-eu-us-data-privacy-framework, published 2025-09-03; retrieved 2026-11-01. Case T-553/23.
[^pipl]: National People's Congress of China, "Personal Information Protection Law of the People's Republic of China" (official English text for reference; Articles 38, 40 and 74), http://en.npc.gov.cn.cdurl.cn/2021-12/29/c_694559.htm, published 2021-12-29; retrieved 2026-12-30.
[^natoma]: Snowflake, "Snowflake Announces Intent to Acquire Natoma, Providing Secure Connectivity For The Agentic Enterprise," investor release, https://investors.snowflake.com/news/news-details/2026/Snowflake-Announces-Intent-to-Acquire-Natoma-Providing-Secure-Connectivity-For-The-Agentic-Enterprise/default.aspx, published 2026-05-27; Snowflake Inc., Form 10-Q for the quarter ended 2026-07-31 (closed 2026-06-03; $128.3M preliminary purchase consideration, mostly stock; a further $54.4M of restricted shares is post-combination compensation), https://www.sec.gov/Archives/edgar/data/0001640147/000164014726000037/snow-20260731.htm; retrieved 2026-12-03. The earlier Q1 10-Q (quarter ended 2026-04-30) stated ~$110M.
[^dwork]: C. Dwork, F. McSherry, K. Nissim, A. Smith, "Calibrating Noise to Sensitivity in Private Data Analysis," Theory of Cryptography Conference (TCC 2006), https://doi.org/10.1007/11681878_14, published 2006-03; retrieved 2026-11-01.
[^nist-abac]: V. Hu et al., NIST Special Publication 800-162, "Guide to Attribute Based Access Control (ABAC) Definition and Considerations," https://csrc.nist.gov/pubs/sp/800/162/upd2/final, published 2014-01 (updated 2019); retrieved 2026-11-01.
[^crwd-zs]: Zscaler, Form 8-K / 425 Exhibit 99.1 (joint CrowdStrike–Zscaler release), https://www.sec.gov/Archives/edgar/data/0001713683/000119312526471211/d115803dex991.htm, published 2026-11-23; CrowdStrike 8-K Ex. 99.1, https://www.sec.gov/Archives/edgar/data/0001535527/000110465926130785/tm2630454d1_ex99-1.htm, published 2026-11-23; retrieved 2026-12-03 (via `meta/verified-facts.md` item 23). Value is enterprise value at CrowdStrike's 2026-11-20 close; disclosed. Close needs Zscaler stockholder and regulatory approval.
[^crwd-ai]: CrowdStrike, "CrowdStrike to Acquire Fiddler to Deliver Agent Observability," https://www.crowdstrike.com/en-us/press-releases/crowdstrike-to-acquire-fiddler-to-deliver-agent-observability/, published 2026-11-03; CrowdStrike, Dreadnode release, https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-acquire-dreadnode-advance-ai-trust-and-deliver, published 2026-11-03; CrowdStrike Form 10-Q for the quarter ended 2026-10-31 (Fiddler $400.0M base consideration; Dreadnode closed 2026-11-20 for $77.2M including replacement awards), https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000038/crwd-20261031.htm; retrieved 2026-12-03. Disclosed.
[^cyera-ext]: Goldman Sachs Asset Management, "Cyera and Goldman Sachs $400M investment," press release, https://am.gs.com/en-au/advisors/news/press-release/2026/cyera-goldman-sachs-400m-investment-agentic-enterprise, published 2026-09-22; Cyera, "Cyera raises $600 million at $12 billion valuation…," https://www.cyera.com/press-releases/cyera-raises-600-million-at-12-billion-valuation-to-continue-building-the-trust-layer-for-the-ai-era, published 2026-06; retrieved 2026-12-03. Company-stated.
[^cyera-oasis]: TechCrunch, "Cyera agrees to acquire Oasis Security for $1B…," https://techcrunch.com/2026/07/28/cyera-agrees-to-acquire-Oasis-Security-for-1B-to-safeguard-proliferating-ai-agents/, published 2026-07-28; SecurityWeek, "Cyera acquiring Oasis Security in $1 billion deal," https://www.securityweek.com/cyera-acquiring-oasis-security-in-1-billion-deal/, 2026-07; Cyera press release, "Cyera Completes Acquisition of Oasis Security," https://www.cyera.com/press-releases/cyera-completes-acquisition-of-oasis-security, published 2026-09-03 (completion; "valued at $1 billion"); retrieved 2026-12-30. Value company-stated.
[^varonis-proxy]: Varonis Systems, Inc., definitive proxy statement (DEFM14A), https://www.sec.gov/Archives/edgar/data/1361113/000121390026120640/ea0310652-03.htm, published 2026-11-16; retrieved 2026-12-03. Special meeting 2026-12-22 (record date 2026-11-16); HSR filed 2026-10-19 with the initial waiting period scheduled to end 2026-11-18 (expiry not confirmed); fees and foreign clearances as disclosed. Closed 2026-12-28: Proofpoint press release, https://www.proofpoint.com/us/newsroom/press-releases/proofpoint-completes-acquisition-varonis, published 2026-12-28; stockholder approval on 2026-12-22: Varonis Form 8-K, https://www.sec.gov/Archives/edgar/data/1361113/000121390026131948/ea0316198-8k_varonis.htm; retrieved 2026-12-30.
[^varonis-q3]: Varonis, "Varonis Announces Third Quarter 2026 Financial Results" (Finviz reprint), https://finviz.com/news/414720/varonis-announces-third-quarter-2026-financial-results, published 2026-11-03; retrieved 2026-12-03. SaaS ARR company-stated; the 8.1x multiple is our estimate ($6.3B ÷ $774.6M).
[^ignite26]: Microsoft, "Microsoft Ignite 2026 Book of News," https://news.microsoft.com/events/ignite/2026/book-of-news/, published 2026-11-17; retrieved 2026-12-03. Purview items are in preview.
[^oracle-deeptrust]: Oracle, "Oracle Announces Deep Trust AI Architecture to Help Enterprises Innovate with Confidence," press release, https://www.oracle.com/news/announcement/ai-world-oracle-announces-deep-trust-ai-architecture-to-help-enterprises-innovate-with-confidence-2026-10-26/, published 2026-10-26; retrieved 2026-12-03.
[^council-omnibus]: Council of the EU, "Digital rulebook: Council agrees position to simplify data protection, privacy and cyber reporting rules," press release, https://www.consilium.europa.eu/en/press/press-releases/2026/10/21/digital-rulebook-council-agrees-position-to-simplify-data-protection-privacy-and-cyber-reporting-rules/, published 2026-10-21; retrieved 2026-12-03. Procedure 2025/0360(COD).
[^venable-states]: Venable LLP, "2026 Mid-Year State Privacy Law Update," https://www.venable.com/insights/publications/2026/07/2026-mid-year-state-privacy-law-update, published 2026-07; retrieved 2026-12-03 (Louisiana SB 386 / Act 502; Oklahoma SB 546; Alabama; Vermont effective dates).
[^collibra-trail]: Collibra, "Collibra acquires trail ML to automate AI governance from policy to production," press release, https://www.collibra.com/company/newsroom/press-releases/collibra-acquires-trail-ml-to-automate-ai-governance-from-policy-to-production, published 2026-10-05; retrieved 2026-12-03. Terms undisclosed.
