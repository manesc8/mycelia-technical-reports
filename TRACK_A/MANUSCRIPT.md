# Beyond Tokens per Second
## A resource-bounded evaluation of local language-model inference

**Version 0.1.0 | Technical report / preprint (not peer reviewed).**

**Matteo Manescotto** (ORCID: 0009-0000-3467-5864). Independent researcher; MYCELIA research identity.

### Abstract

A single throughput statistic obscures the practical costs of local language-model inference: memory capacity, prefill, speculative verification, cached-state reuse, correctness, and safe restoration. We present a structured retrospective audit of a commodity Windows workstation with 64 GiB host RAM and an 8 GiB discrete GPU, using the existing Basaltere v4/Qwen-family inference research programme. The validation corpus contains three staged long-context runs, one prospective mixed-workload comparison, and eight selected historical speculative-width observations. A staged native context ceiling of 1,048,576 tokens was exercised with 1,024,329 actual prompt tokens; 52 of 52 scoped retrieval and revision checks were exact, following progressive construction and reuse. In a separate short fixture a historically observed peak of 304.859 output tokens/s was calculated from 455 tokens and 1.492492 seconds of request elapsed time, while decode-only performance was 387.3 tokens/s. This is a peak, not sustained throughput. A matched six-case comparison instead recorded 6/6 exact cases in both width-16 and stock arms, and a 0.231% lower request-completion rate over the measured request interval for width 16 relative to stock. The findings demonstrate the importance of separating capacity, throughput, workload correctness and temporal boundaries. They do not establish generalized performance, a world record, or joint long-context and high-width qualification.

### 1. Motivation and measurement contract

Inference on consumer hardware is a resource-allocation problem: model tensors, recurrent state, key-value memory, transfers, verification and operating-system services compete for limited bandwidth and capacity. A large context ceiling may be useful for retrieval yet impose substantially more construction time than a short request. Speculation may yield high instantaneous output rates on favourable sequences without improving a complete heterogeneous workload. An evaluation should therefore expose these differences rather than collapse them into one score.

For a request i, define n_i as observed output tokens, d_i as accepted draft tokens (not all output tokens), t_i as the measured request elapsed time and w_i as its decode-only duration if actually reported. Define R_e2e(i)=n_i/t_i; R_decode(i)=n_i/w_i; R_draft(i)=d_i/t_i. For a serial set of requests with equivalent accounting boundaries, report the ratio of sums, not the unweighted average of per-request rates. Let S be the count of distinct verified successful tasks and T be the measured full workflow wall time: G=3600S/T correct tasks per hour. This latter semantic-goodput quantity is a proposed objective, not automatically a measured inference-quality result of this audit. For overlapping tasks, use actual elapsed workflow time rather than summing overlapping durations. Report failed attempts, preparation, tool calls, retry and cooldown consistently. Do not mix output and draft counters.

Previous work attacks orthogonal bottlenecks: speculative sampling amortizes target verification [1], block diffusion changes drafting [2], IO-aware attention reduces expensive memory accesses [3], and paging improves KV allocation and reuse [4]. The present measurement objective is constrained local whole-task performance, not a reproduction of those algorithms or results. Studies of long-context performance [5,6] explain why accepted length or a narrow retrieval pass is insufficient to establish broad task competence.

### 2. System and design

The system is a single-node Windows workstation (RTX 3070 Ti, 8 GiB VRAM; 64 GiB RAM). The local engine research uses Basaltere v4, a derivative with upstream components and credit obligations; the full engine is not an original contribution of this project. The exact model pack, quantization, engine-build hash and effective runtime flags must travel with each original run, because these differ between experimental regimes. This draft intentionally does not assert one exact common binary or quantization across unrelated cohorts.

The LONG series is staged: context is progressively filled, re-used and verified with exact known outputs rather than measured as a single cold prompt. The reported wall time separates request work and duty-cycle cooldown; the full client clock includes overhead. Thermal readings and restoration were recorded in the source receipts. The three LONG runs are distinct configurations; repeated retrieval/revision checks within a run are correlated, not independent samples of model capability.

The prospective mixed cohort comprises six cases and eight requests per arm, comparing stock width 8, candidate width 8 and candidate width 16. The Freccia peak cohort is retrospective: selected historical two-request runs, with explicit cache-hit counts. These cohorts are not combined into a joint performance estimate.

### 3. Results

#### 3.1 Native context capacity and staged reuse

| Profile | Native limit | Actual prompt | Reused tokens | Exact checks | Requests (s) | Full client (s) | Retrieval / revision (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LONG600 | 655,360 | 614,714 | 614,400 | 32/32 | 212.37 | 417.79 | 1.79 / 1.79 |
| LONG750 | 786,432 | 758,067 | 757,760 | 39/39 | 276.21 | 519.75 | 2.15 / 1.58 |
| LONG1M | 1,048,576 | 1,024,329 | 1,024,000 | 52/52 | 410.64 | 763.49 | 2.41 / 2.55 |

The 1M ceiling and actual input count are distinct: the actual prompt and reused lengths are 24,247 and 24,576 tokens below the ceiling, respectively. The 2.41 s retrieval and 2.55 s revision measurements follow prior construction and reuse of 1,024,000 tokens; the total client wall time was 763.49 s, including 352.46 s of recorded cooldown. The observed 123/123 checks aggregate the per-profile 32/32, 39/39 and 52/52 correlated checks. The number of distinct fixture identities across profiles is not known from the distributable aggregate, so this is not 123 independent tasks. No cold one-shot 1M, unconstrained long-context quality, or high-width/long-context joint proof follows from them.

#### 3.2 Mixed workload and the cost of widening speculation

| Profile | Exact cases | Requests | Request wall (s) | Task-labelled interval (s) | Pre-cold wait (s) |
|---|---:|---:|---:|---:|---:|---:|
| stock8 | 6/6 | 8 | 17.74346 | 17.77058 | 4.01533 |
| candidate8 | 6/6 | 8 | 17.80342 | 17.83508 | 6.83588 |
| candidate16 | 6/6 | 8 | 17.78450 | 17.81394 | 6.41565 |

With eight requests in both arms, the request-completion rate for candidate16 versus stock8 is -0.2308% over the measured request interval and -0.2434% over the separately recorded task-labelled interval. Neither rate is output tokens/s. The pre-cold wait is reported separately (4.015 s versus 6.416 s); its exclusion or overlap with the task-labelled interval is not established by the available aggregate evidence. Do not combine these intervals or interpret the latter ratio as a complete workflow rate. Both arms answered 6/6 cases exactly. These are one measured run per arm; no confidence interval, inferential equivalence, or generalized superiority is established. The small negative observation and wait difference are retained; further replicated matched workflows are necessary to resolve the practical trade-off.

#### 3.3 Peak and paired width fixtures

The highest exact output E2E observation in this selected cohort was 455 tokens in 1.492492s, or 304.859 tok/s. The same row reported a decode-only rate of 387.3 tok/s and an accepted-draft E2E rate of 282.749 tok/s. These are distinct numerators and time boundaries, not three equivalent throughput measurements. The original decode duration and accepted-draft count are not present in the released aggregate, so these two rates are reported-only historical values; they are not recomputed from 455 output tokens.

| Width | Observed cache condition | Requests | Cache-hit tokens | Aggregate output/request wall (tok/s) |
|---|---|---:|---|---:|
| W14 | cold/cold | 2 | [0, 0] | 249.936 |
| W14 | cold/reused | 2 | [0, 521] | 229.314 |
| W16 | cold/cold | 2 | [0, 0] | 261.555 |
| W16 | cold/reused | 2 | [0, 521] | 232.751 |

The historical warm-labelled cohort contains one cold request and one replay with 521 reused tokens for each width; it is not two warm requests. These short two-request aggregates describe bounded fixtures, not a sustained long-output rate. The width table contains reported aggregate rates only; the individual summed output-token and elapsed-time numerators/denominators are not in the distributed aggregate data, so those rates are not independently recomputable from this package. A separate wider archive review counted 29 output-decode observations, two accepted-draft-decode observations, and one output-E2E observation at or above 300 tok/s; this exploratory selection does not imply a population frequency. These wider counts are reported historical observations and are not independently recomputed by the included arithmetic script.

### 4. Discussion and limitations

The contribution is a report-local measurement and accounting contract illustrating a multi-dimensional envelope, not an asserted new inference algorithm or established field-level novelty. Capacity at approximately one million native context tokens with scoped exact retrieval is a distinct capability from the short-request peak. The mixed workload demonstrates why peak gains must be checked against explicit measured intervals, with pre-cold waiting treated separately until its relation to the task-labelled interval is verified. In a memory-/transfer-constrained system, avoiding redundant prefill and cache copies may matter more than maximizing one decoder rate. Any future claim about these mechanisms should use instrumentation with matched binary, model, tokenizer, prompt, effective precision and cache policy, and should separate causal attribution from observed results.

This study is a retrospective audit with a limited prospective cohort. It is not a controlled comparison with other systems or cloud services. Important limitations are small samples, dependence among checks, heterogeneous experimental histories, no representative quality survey, no joint A16×LONG native result, no sustained >300 tok/s qualification, and no energy-per-token claim. No new hardware run was performed for this manuscript. A proper next campaign should preregister workload families, interleave matched cold and warm runs, retain failures, use same-configuration comparisons, and report uncertainty and safe rollback. Formal evaluation of semantic goodput and comparative memory efficiency remains future work.

### 5. Reproducibility and attribution

This report supplies de-identified aggregate tables and dependency-free arithmetic recomputation. It checks the scoped check totals, peak arithmetic and measured-interval rate ratios; width rates and wider peak counts remain reported-only historical aggregates. It is not raw-trace replay, independent experimental replication, or an executable engine package. Source traces, exact runtime and model pack details for all historical cohorts are not included; full cross-engine comparability and causal attribution remain unresolved. No engine implementation, binaries, model weights, internal task state or machine paths are distributed. Basaltere is a derivative and upstream credits and licences are distinct from the evaluation material; see NOTICE.

The numbers retain their original scope, including the small negative mixed-workload result and correlated checks. No new hardware run was performed. DOI and repository identifier are unassigned.

### AI-assistance disclosure

AI tools assisted with software and analysis, drafting, source retrieval and review. The human author is responsible for checking the methods, evidence and final claims; no AI system is listed as an author.

### Annotated references

1. Leviathan, Y., Kalman, M., & Matias, Y. (2023). Fast Inference from Transformers via Speculative Decoding. ICML, PMLR 202, 19274–19286. [Publisher](https://proceedings.mlr.press/v202/leviathan23a.html). Parallel verification can amortize sequential decoding, subject to acceptance and actual cost. Formal distribution guarantee in their algorithm does not establish parity for our engine, quantization or verifier.

2. Chen, J., Liang, Y., & Liu, Z. (2026). DFlash: Block Diffusion for Flash Speculative Decoding. [arXiv:2602.06036](https://arxiv.org/abs/2602.06036). Establishes block diffusion as an approach to parallel drafting. Do not equate public DFlash with our locally named DFlash2 or attribute their reported acceleration to our engine; source and exact implementation provenance separately required.

3. Dao, T., Fu, D. Y., Ermon, S., Rudra, A., & Ré, C. (2022). FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness. [arXiv:2205.14135](https://arxiv.org/abs/2205.14135). Supports accounting for data movement across memory levels, not a claim that the specific local experimental path implements FlashAttention or its benchmark speed.

4. Kwon, W., et al. (2023). Efficient Memory Management for Large Language Model Serving with PagedAttention. SOSP 2023. [arXiv:2309.06180](https://arxiv.org/abs/2309.06180). KV allocation/sharing and fragmentation matter; their multi-request serving experiments are not a fair single-session baseline.

5. Hsieh, C.-P., et al. (2024). RULER: What's the Real Context Size of Your Long-Context Language Models? COLM 2024. [arXiv:2404.06654v3](https://arxiv.org/abs/2404.06654v3). A broader test of long-context performance than a simple retrieval check; our scoped staged run is not RULER or general capability qualification.

6. Liu, N. F., et al. (2024). Lost in the Middle: How Language Models Use Long Contexts. TACL, 12, 157–173. [DOI 10.1162/tacl_a_00638](https://aclanthology.org/2024.tacl-1.9/). Relevant information location can affect success; design stratified position/length/composition tests before claiming broad long-context competence.

### Author's ethical note (personal opinion, separate from the scientific report)

Artificial intelligence, like all human knowledge, is the outcome of a long collective endeavour. Charging for a service is legitimate; I find it paradoxical, however, to build on the commons of scientific knowledge and then restrict others' freedom to conduct research. This is why I disagree with Anthropic's choices. I considered excluding the company from the licence, but decided against it. One cannot climb a ladder built by many and then pull it up. Nor do I intend to do so. This work remains open to all. Ad majora.
