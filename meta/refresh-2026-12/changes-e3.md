# December 2026 refresh: change log, editor e3

Chapters: ch32, ch33, ch34. All set to "Last verified: 2026-12-03". Checks after editing: QA report OK, Mermaid lint 0 failures, links 0 broken, every footnote defined and used.

## Counts

- **[VERIFY] markers:** 77 → 50.
  - 36 old markers were resolved.
  - 9 narrower markers were added, each logged in `meta/open-questions.md` (rows tagged e3).
- **Web searches:** about 19, plus 4 fetches.
- **Staged files:**
  - `data/staging/e3-ma_deals.csv`: 4 rows missing from the CSV (Alation–Numbers Station, Commvault–Satori Cyber, Workday–Paradox, Workday–Sana).
  - `meta/staging/e3-glossary.md`: 6 terms.

## ch32 — AI-native data companies

### Vector databases
- Chroma is joining Replit (announced 2026-10-23, terms undisclosed). Chroma Cloud is being wound down: writes stopped 2026-11-22 and reads stop 2026-12-22.
  - This is framed as the first exit from the vector-DB cohort, and it was an absorption.
  - The change runs through the TL;DR, snapshot, origin story, map, product section, competitive table, M&A table, risks and playbook.
- Pinecone 2026 status:
  - No sale or priced round was found.
  - Nexus "knowledge engine" GA (2026-08-06); BYOC GA (2026-09-23); open-source pg_pinecone (2026-10-27).
  - Published a Chroma Cloud migration guide; 10,000+ customers (company-stated).
- turbopuffer: undisclosed round in Dec 2025 (Lachy Groom, Thrive Capital). This resolves the funding [VERIFY]; the run-rate is still unconfirmed.

### Training data
- Mercor: $750M Series D at $20B (2026-11-10, company-stated). It replaces the "~$10B [VERIFY]" figure in the text, tables and timeline.
- Scale AI: Francis deSouza named CEO from 2026-08-10. Secondary-market estimates of ~$11–14B are labelled as low reliability.

### New marks and comparison table
- Modal: $15.75B (Oct 2026); >$1B run-rate; ~16x run-rate (estimate).
- LangChain: $3B Series C (Nov 2026).
- A new Figure 32.7 compares the autumn 2026 re-marks with the vector cohort. Later figures are renumbered 32.8–32.12.

### AI data infrastructure
- VAST: company-stated figures at its Series F (>$500M committed ARR, >$4B cumulative bookings, positive FCF) resolve the ARR [VERIFY].
  - Its mark is now ~60x committed ARR; the earlier hypothetical sensitivity was removed.
  - CNode-X OEMs (Cisco, Supermicro; HPE and Lenovo in development) resolve the OEM [VERIFY].
- WEKA: NeuralMesh 6 and its first hardware (Jul 2026). No new WEKA round was found, and no confirmed Hammerspace round.
- NetApp:
  - PEAK:AIO completed ~2026-11-02 (added to the M&A table).
  - Q2 FY2027 revenue $2.30B (+35%); non-GAAP gross margin 66.5%; Novus launched.

### Everpure (data-layer angle)
- Q3 FY2027: revenue $1,459.8M (+51%); GAAP gross margin 68.0%; FY2027 guide $5.20–5.21B. No separate data-software revenue is disclosed.
- Market cap $37.2B and ~7.0x EV/NTM (2026-12-02). The VAST-to-Everpure ratio is now about four-fifths.
- 2026-09-30 release: Data Intelligence native MCP interface, privacy-first file intelligence, PureKVA KV-cache staging (vendor claim of up to 20x TTFT).
- Financial Analyst Meeting (2026-09-23):
  - The "Modern Data Software" growth vector.
  - Preliminary FY2028 outlook: $7.0–7.3B revenue and $1.7–1.9B non-GAAP operating income.
  - New vectors targeted at ~20% of revenue by FY2030.
  - Everpure's "Scale AI" vector is disambiguated from the company Scale AI.

### Other changes
- M&A table:
  - Added NVIDIA–Kumo AI (~$400M, press-reported), NetApp–PEAK:AIO and Replit–Chroma.
  - Nscale–Anyscale is now "$1.65B in Nscale equity, disclosed in S-1; pending, tied to the Nscale IPO", which resolves its [VERIFY].
  - A fourth M&A pattern was added: vector-DB exits look like absorptions.
- Comparison table, options table and storage bridge:
  - The Everpure/VAST/NetApp comparison table gains a scale-marker row.
  - New options: "Inference-context tier" and MCP adoption.
  - A storage bridge on the KV cache as a data-management object.
- Chart captions:
  - Figure 32.5 now covers Chroma's $18M seed, so the range is $18M–$100M.
  - Figure 32.6 now shows Mercor and Modal in the top four, with Eon $7B flagged [VERIFY].
- Footnotes:
  - Glean now cites TechCrunch (was Wikipedia).
  - Mercor, Chroma and VAST footnotes now cite primary or tier-(d) sources.
  - About 16 new footnotes.

## ch33 — Governance, catalog and data-security companies

### Header and snapshot
- Cyera is "over $12B" (company-stated, Series G plus a flat $400M Goldman Sachs extension in Sep 2026). Total raised is >$2.7B.
- Varonis: vote on 2026-12-22. Q3 2026 revenue $189.5M (+17%); SaaS ARR $774.6M (+42%; +24% excluding conversions).
- data.world closed in Q3 2025, per ServiceNow (exact day [VERIFY]).
- 1touch: founded 2017; New York HQ with Israeli R&D. Resolves the [VERIFY].

### Proofpoint–Varonis proxy (DEFM14A, 2026-11-16)
- Total funds of ~$6.315B (equity, debt repayment, convertible notes, fees) reconcile the $6.3B headline with the $5.71B equity value. Resolves the [VERIFY].
- Deal terms:
  - HSR filed 2026-10-19.
  - Clearances needed in Australia, France, Italy, Luxembourg and the UK.
  - Termination fees $211.7M / $423.3M.
  - Spread ~1.1% (2026-12-02).
- Multiples:
  - ~8.1x SaaS ARR on the headline value; ~7.4x on equity value.
  - ~7.2x guided revenue on a rough EV (estimate).

### Cyera
- Figure 33.5 gains a fifth bar for the flat extension. The labels are now company-stated for the Series G and the extension.
- Oasis Security purchase: ~$1B, company-confirmed. Closing date [VERIFY].

### New subsection and Figure 33.8 (Jul–Nov 2026 timeline)
- CrowdStrike–Zscaler (~$43.9B EV, all-stock, 1.135 exchange ratio, ~34% premium; close 2H CrowdStrike FY2028), framed as consolidation among buyers.
- CrowdStrike–Fiddler ($400.0M) and Dreadnode ($77.2M).
- Palo Alto–Applied Compute ($4.5B; ~45x run-rate, estimate).
- Dynatrace–Arize ($915M, closed 2026-10-01).
- Collibra–trail ML.
- Later figures are renumbered 33.9–33.10.

### Precedent multiples table
- Refreshed to 2026-12-02: Rubrik 12.1x, Everpure 7.0x, Commvault 5.1x, Dynatrace 5.8x.
- Seven deal rows added (Zscaler, Applied Compute, Oasis, Arize, Fiddler, Cyera extension).
- Informatica CY2024 GAAP revenue of $1.64B confirmed from its 8-K. Resolves the [VERIFY].

### Other deals
- Commvault–Satori Cyber: announced 2025-07-24, completed. Resolves the [VERIFY].
- Alation–Numbers Station: May 2025. Resolves the [VERIFY].
- Zscaler is now described as a target. The "Zscaler DSPM acquisitions" [VERIFY] is removed.
- Eon $7B noted as secondary-only [VERIFY].
- Snowflake–Natoma marked closed at $128.3M.

### Platforms, risks and Everpure
- Platforms moving into business context:
  - Snowflake Business Ontology (private preview).
  - Databricks Genie Ontology GA.
  - Google Knowledge Catalog semantic-model GA and federation with Atlan and Collibra.
  - Purview previews at Ignite 2026.
- New bear point on buyer concentration. Open questions updated.
- Everpure section:
  - Data Intelligence MCP and file intelligence (2026-09-30).
  - The Q3 FY2027 release's "Advancing Data Primacy" section; $125.3M acquisition cash; goodwill $462.3M.
  - Sizing restated against $37.19B. Comparison against Cyera–Oasis added.
  - New CrowdStrike/Palo Alto partner row.
- Three new "Don't say this" items.

## ch34 — Data platforms of the application giants

### Market data and snapshot
- All five vendors updated to the 2026-12-02 close:
  - CRM $158.3B and 4.2x (pre-release; ~11% lower after hours).
  - NOW $93.5B and 6.2x (−34% since 2026-10-01).
  - SAP $236.6B and 5.3x.
  - WDAY $41.9B and 4.0x.
  - PLTR $443.0B and 50.7x NTM (59.4x TTM).
- The TL;DR de-rating bullet, Figure 34.1, Figure 34.7 (financials table), Figure 34.8 (multiple chart, now 8–13x) and the relative-scale paragraph are rewritten.
  - Palantir is now worth ~five-sixths of the four incumbents combined, up from two-thirds.

### Salesforce Q3 FY2027
- Revenue $11.63B (+13%), including $470M Informatica; ~9% ex-Informatica (estimate).
- New GAAP line "Data 360, Platform & Other": $3.70B (+26% cc).
- Agentforce + Data 360 ARR is no longer disclosed.
- 7.2B Agentic Work Units; 177T records ingested, 146T via Zero Copy.
- cRPO $33.6B (+14%); FY2027 guide $46.25–46.40B; Q4 guide +8–10%.
- Dreamforce 2026 (AIforce, Agent Context Engine); Data 360 MCP Server GA; Data 360–OneLake federation GA.
- New TL;DR bullet "The scorecard changed". Bear case and open questions updated.

### ServiceNow
- data.world closed in Q3 2025 (day [VERIFY]).
- Pyramid Analytics added (closed 2026-03-10).
- AI Control Tower is now the Super Intelligence Control Tower, with Control Tower net new ACV up >6x. Resolves the product-status [VERIFY].
- Q3 2026: revenue $4,106M (+20.5%); cRPO $13.65B.
- AI ACV target $1.7B. Replaces the "Now Assist ACV" [VERIFY].

### SAP
- Disclosed deal values from the Half-Year Report:
  - Reltio €1,076M (closed 2026-05-07).
  - Dremio ~€0.5B cash (closed 2026-07-06; ~30% of its 2022 $2B mark).
  - Prior Labs ~€0.4B cash (closed 2026-07-16).
  - >€100M expected profit dilution; USD estimates at ECB 1.1770.
- TechEd Berlin:
  - Native Iceberg and a Polaris-based catalog.
  - Dremio federation.
  - BDC Connect partners: Databricks, Snowflake, Google, AWS, Microsoft (Fabric timing [VERIFY]).
  - Reltio GA; Ontology Manager; SAP Databricks expansion.
- SAP BDC Zerocopy Connector for Snowflake GA 2026-05-04. The managed SAP Snowflake GA date remains [VERIFY].

### Workday
- Paradox closed 2025-10-01 ($1.0B cash, press-reported via SEC filing).
- Sana closed 2025-11-04 (~$1.1B). Resolves the [VERIFY]s.
- Snowflake zero-copy GA 2026-10-07. Databricks and Salesforce GA still [VERIFY].
- Q3 FY2027: revenue $2.705B; subscription +12.8%; 12-month backlog $9.216B; Q4 subscription guide +10%; ~$150M new AI ACV.

### Palantir, Oracle and Microsoft
- Palantir–Databricks partnership (2025-03-13; AIP and Ontology via Unity Catalog and Delta Sharing; terms undisclosed). Resolves the [VERIFY]; the graph line is now solid.
- Palantir Q3 2026: $2.31B (+96%); US commercial ahead of US government.
- Oracle:
  - Product names confirmed: Fusion Data Intelligence (Deep Insight agents planned) and AI Agent Studio for Fusion Applications (no additional cost). Resolves the [VERIFY]s.
  - Autonomous AI Lakehouse: Iceberg create/update/delete and a planned semantic layer.
  - Snowflake as a first-party OCI service (planned).
- Microsoft: Fabric IQ integrations GA; Azure HorizonDB GA.

### Tables, graph and remaining sections
- Comparison table (Figure 34.4): all seven rows refreshed.
- Zero-copy graph (Figure 34.5): new OneLake and SAP BDC Connect edges; three links moved to GA.
- Deal table (Figure 34.9): rows added for Paradox, Sana, Pyramid, Reltio, Dremio (value) and Prior Labs. SAP's ~€2.0B and Workday's ~$2.1B totals added.
- Everpure section:
  - Two new data points: 146T of 177T Data 360 records arrive by zero copy (so storage leverage sits with the lakehouse), and BDC is now Iceberg-native.
  - The Dremio option now carries SAP's ~€0.5B price and dilution guidance.
  - The SaaS-copies option now mentions the MCP interface.
- Two new "Don't say this" items.
