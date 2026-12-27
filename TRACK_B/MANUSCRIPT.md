# When a token is not a byte
## Bounded communication and verifiable state transfer in local agentic workflows

**Version 0.1.0 | Technical report / preprint (not peer reviewed).**

**Matteo Manescotto** (ORCID: 0009-0000-3467-5864). Independent researcher; MYCELIA research identity.

Companion to the local inference evaluation, but a separate engineering question.

### Abstract

Multi-agent systems often incur repeated retrieval, serialization and model-context costs. Lossless wire compression, selective retrieval, and typed state transfer address different costs and cannot be evaluated by a common compression percentage. We present a bounded local evidence study using existing MT communication and continuity prototypes. In a six-status read-only workload, direct request/response text contained 8,086 tokens under the local native tokenizer, against 1,863 for a shared index; exact ID/status projection was 6/6. The same index was more expensive for a single status (1,863 versus 1,219 tokens). Separately, two real opt-in wire-transmission responses shrank from 11,063 to 4,199 bytes under exact round-trip validation. Neither experiment establishes billed-token or generated-task savings. An isolated synthetic native transport fixture reduced bytes but increased paired latency. We also report a limited typed-memory audit and one genuine local report-work-unit handoff; neither is evidence of autonomous project-manager replacement. The contribution is a report-local engineering accounting contract: make retrieval cost boundaries explicit, select views adaptively, and treat integrity evidence and execution authority as distinct properties. No field-level novelty is asserted.

### 1. Problem and design

A worker may need only a status, selected evidence, or the full original context. Copying an entire conversation into each worker can increase context consumption and amplify stale or untrusted information. Conversely, compressing a payload for transport may reduce bandwidth without changing the model input after decompression. Evaluation must distinguish (i) wire bytes, (ii) tokenizer counts at the actual model-facing boundary, (iii) read or end-to-end wall time, and (iv) task correctness and verified scope. The proposed engineering principle is lazy retrieval: explicit locators, versioned snapshots, narrowly scoped typed projections, on-demand access to the original, and conservative fallback if evidence is stale or incompatible.

For a fixed query set Q, define T_direct(Q) as the sum of raw request and response text tokens under the selected tokenizer; T_index(Q) is the corresponding observed index path token count. The descriptive reduction is 1−T_index(Q)/T_direct(Q). This does not account for chat framing, inference, tool schemas, billed reasoning, cached-token accounting or downstream model actions. Define B_wire separately as transmitted bytes after a specified codec and framing; restored exact content generally produces the same tokens as the original at the model input, unless the model consumes a different representation. A status projection discards information by design and is not interchangeable with lossless compression.

For this accounting boundary, let I be the one-time index request/response token count and D_i the corresponding direct request/response text tokens for status i. Index cost I is preferred over sum(D_i) only for the required scope and freshness when the direct sum exceeds I; per-query filtering, model and tool costs are outside this comparison. A selective per-query path can be cheaper for sparse requests. This is a conditional workload result, not a universal routing law. A failed or uncertain external side effect must not be replayed blindly: typed receipts and ownership controls are prerequisites, not proof of authority by themselves.

Zstandard addresses lossless compression at the byte boundary [1], while prompt optimization can change the model-visible representation and the content-preservation trade-off [2]. Our status projection is neither a lossless representation of entire task records nor a learned prompt compressor. Optimizer-side self-improvement memory [3] motivates a distinct family of questions; the present observational backfill and limited synthetic pilot do not establish matched-task efficacy.

### 2. Status projection on an actual local snapshot

The observed cohort is six distinct status-only requests over one fixed operational snapshot. Text was counted by the native Qwen-family tokenizer through the local tokenize endpoint (content text only; runtime model alias mt-qwen4-35b-a3b-ud-q4_k_m). The exact tokenizer file/hash, version and special-token defaults were not separately captured in the release evidence. These are historical tokenizer counts, not a portable tokenizer-replication claim. The same native endpoint was used for all counts in this cohort. The fixed shared show-index request/response is counted once for each selected n-status cohort; direct counts are sums over the first n separate status requests. Index cost 1,863 is a shared one-time accounting item, not an optimized per-status response. The index supplies an exact ID/status projection, not the complete task records or current live truth. No model generation was invoked.

| Status IDs | Direct raw tokens | Index raw tokens | Descriptive reduction | Exact IDs/status |
|---:|---:|---:|---:|---:|
| 1 | 1,219 | 1,863 | -52.83% | 1/1 |
| 2 | 2,472 | 1,863 | 24.64% | 2/2 |
| 4 | 5,025 | 1,863 | 62.93% | 4/4 |
| 6 | 8,086 | 1,863 | 76.96% | 6/6 |

The index incurs a 52.83% *increase* for a single query (negative reduction in the table). For the selected six requests, the reduction is 76.96%, with six exact projections. A separately filtered six-status view had 334 serialized-view text tokens under that same counting method; this is a text estimate, not actual model input accounting. It excludes reader, tool and framing overhead and was not a matched end-to-end arm. It must not be interpreted as a 95.9% task-cost saving.

A previous paired local reader exercise (two order-reversed repetitions; eight exact status projections) recorded 8.698s for direct reading versus 2.192s for the index, a descriptive 74.80% reduction in that read-only boundary. This timing cohort is separate from the raw-token table. It is not a model or network throughput benchmark.

### 3. Transport is not inference

For two real opt-in responses, an exact local transport path changed 11,063 original bytes to 4,199 wire bytes (62.04% fewer). The exact decompressed text remained the same; consequently this is not evidence of lower model token count. A separate bounded synthetic native experiment reduced 104,549 to 20,101 bytes (80.77%), with 40/40 exact round trips and 24/24 exact IPC observations. Paired latency increased by 1.373 ms in that fixture. Both byte reduction and this negative latency finding are retained; neither is a general measurement of production IPC, network transmission, or LLM generation.

An independent synthetic corpus and reproducible codec package are available separately for private review. This report includes only aggregate arithmetic, not the actual operational corpus, learned dictionary, raw worker packets, codec implementation or private local provenance. A synthetic benchmark must disclose its own results and not be presented as a replica of the private corpus.

### 4. Typed evidence and transferability (separate exploratory study)

A typed advisory ledger separates observations from prospective predictions, exact source locators, measured outcome, and conditions for reuse. Integrity checks prove that a referenced record matches its source bytes, not that a physical event occurred or that a causal diagnosis is true. Cross-context reuse should be refused when either the environment or the benchmark scope is incompatible.

In a prior synthetic scheduling pilot, root-problem-only context reduced mean regret by 13.89% relative to harness-only and 9.67% relative to a no-op control. There were three independent source lineages and a shared 16-fixture held-out target set. Fifteen of all eighteen primary/sensitivity rows were within the soft budget before excluding the three full-memory D rows that exceeded it; D was excluded from primary interpretation. The shared held-out set comprises sixteen distinct target fixtures, not independent samples per source lineage multiplied together. Per-lineage counts are not included in the released aggregate. The outcome is descriptive, not a causal or statistically generalizable increase in intelligence. Source/target separation, matched resource boundaries and independent replications remain necessary.

A later real observational backfill used three distinct engineering source families and four observations. Exact same-context queries admitted 2, 1 and 1 records respectively, and labeled the other 2, 3 and 3 incompatible. Duplicate and tampered-projection tests rejected their inputs. Before/after cases in one family are related, not independent samples; the common tag is a grouping device, not a shared causal root. No new model execution, predicted improvement, production memory writer, or cross-family transfer effectiveness was demonstrated.

### 5. Continuity: a genuine local work unit, not an autonomous PM

Separately, a genuine scoped morning-report component resumed across distinct local worker processes. Preparation used 1 model call and resumption used 0; a fixed checkpoint and report were independently hash-pinned. A strict JSON format problem was treated as a failed initial parse rather than a false successful artifact: a bounded deterministic recovery preserved the original response and permitted the report component to continue without generation replay. This demonstrates a bounded work-unit continuation, not a live ownership transfer, external message delivery, independence from a specific assistant, or qualification as an autonomous PM. The operational gate remains a real independent agent that recovers an incomplete task under authorized lease and fencing, verifies in-flight effects and communicates to the owner.

### 6. Implications and limits

The observed break-even is between one and two status lookups on this snapshot, not a universal constant. The current evidence supports a narrow status-index route when multiple IDs are needed, direct retrieval for one, and details on demand; freshness, permissions, and exact reference restoration must remain explicit. A proper future trial should compare matched tasks and equal total resource boundaries, including reader overhead, actual tool framing, model generation and correctness; report query count, model/tokenizer version, cache conditions, provider-reported token accounting, failure/retry costs, and latency. It should distinguish local wire transport from actual agent communication, and compare typed memory with target-only and token-matched controls over genuinely held-out tasks. Reproducibility requires exact artefact versions and independent review, not administrative completion claims.

The present manuscript draws on pinned historical records and deterministic numeric recomputation. No claims of generalized communication speed, billed-token savings, intelligence gain, PM substitution, or production-ready autonomy are made.

### 7. Data, reproducibility and attribution

The accompanying aggregate tables and dependency-free recomputation permit checking the reported ratios and counts. They do not reconstruct the private operational corpus, reproduce the real reader timing or transmission, replay a model call, or prove operational failover. Independent synthetic codec fixtures are retained privately as separate artifacts pending rights and release review. No raw packets, operational corpus, internal identifiers or protected infrastructure are included. DOI and repository identifier are unassigned.

### AI-assistance disclosure

AI tools assisted with software and analysis, drafting, source retrieval and review. The human author is responsible for checking the methods, evidence and final claims; no AI system is listed as an author.

### Annotated references

1. Collet, Y., & Kucherawy, M. (ed.) (2021). Zstandard Compression and the 'application/zstd' Media Type. [RFC 8878](https://www.rfc-editor.org/rfc/rfc8878.html), informational; updated by [RFC 9659](https://www.rfc-editor.org/rfc/rfc9659.html), 2024. Establishes lossless wire format and resource/window concerns; update relates to HTTP and does not imply our local transport implements HTTP or complies with its limit. Dictionary provenance, scope and security remain separate.

2. Jiang, H., Wu, Q., Lin, C.-Y., Yang, Y., & Qiu, L. (2023). LLMLingua: Compressing Prompts for Accelerated Inference of Large Language Models. EMNLP 2023. [arXiv:2310.05736v2](https://arxiv.org/abs/2310.05736v2). Model-facing semantic prompt compression is a different approach from lossless wire compression or narrow exact status projection; their semantic outcomes are not transferable evidence for our corpus.

3. Yu, X., et al. (2026). Self-Improvement Memory Enables Continual Recursive Self-Improvement. [arXiv:2611.18856v2](https://arxiv.org/abs/2611.18856v2). Author manuscript 29 Nov 2026 concerns optimizer memory across compatible settings, not arbitrary policy injection. Our typed observation backfill and synthetic pilot are not replication or evidence of continual self-improvement.

### Author's ethical note (personal opinion, separate from the scientific report)

Artificial intelligence, like all human knowledge, is the outcome of a long collective endeavour. Charging for a service is legitimate; I find it paradoxical, however, to build on the commons of scientific knowledge and then restrict others' freedom to conduct research. This is why I disagree with Anthropic's choices. I considered excluding the company from the licence, but decided against it. One cannot climb a ladder built by many and then pull it up. Nor do I intend to do so. This work remains open to all. Ad majora.
