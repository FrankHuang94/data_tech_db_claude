# Drawings in the Chinese executive overview (2026-12-30)

Fifteen drawings, made by `scripts/zh_exec_overview_pictures.py`. Primary sources (specifications, papers, price pages, SEC filings) were opened directly on 2026-12-30.

## What the drawings showed to be wrong in the briefing (all corrected)

| # | Page | Was | Now | How the drawing exposed it |
|---|---|---|---|---|
| 1 | RAG | Permission filter shown after reranking | Filter applies during retrieval | Running ten documents through both orders leaves 2 of 4 slots filled, and locked text has already reached the reranker. Ch 19 had it right; the briefing's flow did not |
| 2 | Vector search | DiskANN needs 3.3 TB of flash, about $910, 1/28 of the in-memory cost | 4.1 TB, about $1,004, 1/26 | One 768-dimension node is 3,332 bytes, so a 4 KB sector holds one and wastes 19%. Checked against the open-source layout code. Ch 18 already notes the 4.1 TB case; the briefing had dropped it |
| 3 | Vector search | The paper's 64 GB memory result applied to 768 dimensions | Stated as measured on 128 dimensions; 64 GB is a floor | Reading the paper for the drawing |
| 4 | Data models and distribution | Waiting for the nearest majority across continents takes 60-140 ms | About 70-85 ms; about 150 ms in total when the user is far from the leader | The space-time diagram separates the quorum wait from the user's own round trip |
| 5 | Journey of a byte | Every hop adds a copy | Most hops do; the catalog and semantic layer do not copy data | Counting copies panel by panel |
| 6 | Streaming (Kafka figure) | Consumer B has read to offset 6, but only offsets 8-9 were marked unread | 7, 8 and 9 marked, and the colour explained | Checking counts in the existing figure |

Added, not an error: Snowflake's total RPO fell for two quarters while the part due within 12 months rose from about $4.5B to $5.3B, so the fall looks seasonal. New bookings per quarter are derived by us, not disclosed.

## What rests on assumptions

- Seconds in the small-file and KV-cache drawings (request latency, recompute speed, bandwidth) are illustrative inputs.
- Kafka monthly costs are list-price arithmetic, not a customer bill, and match Ch 11.
- The orders, documents and email text are invented examples.
- The HNSW picture is a real search over 360 two-dimensional points, far smaller than production indexes.

Not changed: Ch 1's key-points list also says each hop copies the data again, which has the same small overstatement as item 5.
