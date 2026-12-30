# MYCELIA | Technical reports

**Matteo Manescotto** · [ORCID](https://orcid.org/0009-0000-3467-5864)

Version 0.1.0 · technical reports, not peer-reviewed.

## A 2021 GPU. A 305 tok/s peak. A separate million-token test.

**RTX 3070 Ti · 8 GiB VRAM · 64 GiB system RAM · Windows · Basaltere v4 / Qwen-family local inference**

| Highlight | Measured result |
| :--- | :--- |
| Short-request output peak | **304.859 tokens/s** — 455 output tokens in 1.492492 s |
| Decode-only peak (same short request) | **387.3 tokens/s** — historically reported, not recomputed |
| Staged long-context experiment | **1,024,329 actual prompt tokens** (1,048,576 configured ceiling); **52/52** exact retrieval/revision checks |
| Retrieval after context reuse | **2.41 s** retrieval; 2.55 s revision, after 1,024,000 tokens were reused |

These are separate historical experimental regimes, not simultaneous or sustained throughput. The long-context result uses staged construction and reuse, not a cold million-token prefill; full client wall time was 763.49 s including cooldown. Neither a world record nor general task quality is claimed. [Measurement boundaries and limitations](TRACK_A/MANUSCRIPT.md#3-results) · [Recomputation, aggregate data and provenance](TRACK_A/).

- [Beyond Tokens per Second](TRACK_A/MANUSCRIPT.md) — resource-bounded evaluation of local language-model inference. [Code and data](TRACK_A/)
- [When a token is not a byte](TRACK_B/MANUSCRIPT.md) — bounded communication and verifiable state transfer in local agentic workflows. [Code and data](TRACK_B/)

Each companion contains an original recomputation script, scoped aggregate evidence, citation metadata, provenance and limitations. The reports distinguish isolated peaks from sustained task performance and byte compression from measured model-token savings.

**Licensing:** original Python code is MIT; manuscripts and original aggregate data are CC BY 4.0, as detailed in each track's licence and notice files. Third-party works retain their own licences. No exclusion by organisation.

## Reusable tuning companion

- [Local inference tuning skill, offline candidate planner and evidence evaluator](local-inference-tuning/) · [ZIP package](local-inference-tuning-v0.1.0.zip). New deterministic software tests, not new inference performance claims.

Ad majora.
