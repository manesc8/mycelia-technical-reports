---
name: local-inference-tuning
description: Evaluate local language-model profile changes by matched workload, measured boundaries, correctness, memory/thermal health and reversible evidence. Offline advisory only.
---
# Local inference tuning
1. Freeze engine, model, tokenizer, effective flags, prompt family, cache conditions and incumbent; record independently. Do not mix cohorts.
2. Choose objective: SPEED (end-to-end output and correct tasks per hour), LONG (native allocation, actual prompt, reused tokens, retrieval/revision), or resource efficiency. Profile labels are experimental shorthand, not universal flags.
3. MAELSTROM-style search: vary one bounded dimension around a measured candidate, seeded sampling plus held-out matched cases, rank by Pareto utility and retain failures. Use no unattended hardware changes. Do not exhaustively repeat closed tests.
   Run python -B planner.py example_plan.json > plan.json; change only declared validated ranges. Budget includes the incumbent. Seeded BFS visits adjacent grid steps; a later generation can use a reviewed candidate as a new incumbent. No automatic application.
4. Keep stock available; sample peak, warm reuse, and cold separately. Compare mixed workflows, not only speculative peaks. Separate accepted draft from output and decode.
5. Reject missing or stale telemetry, incorrect results, non-matching conditions, or unverified rollback. An incomplete result remains HOLD, not a negative inference. An authorized human/runtime gate remains necessary for changes.
6. Evaluate receipts locally using evaluator.py. GO_TO_REVIEW means advisory only, never installation, activation or promotion. The default 5% threshold is a proposed policy, not validated universal optimization.
7. LONG750/LONG1M are evidence-backed scoped staged retrieval/revision candidates; do not infer general quality, one-shot cold capacity or compatibility with wider speculation. No automatic A16xLONG recommendation.
8. Keep raw experiments private; publish de-identified aggregate/limitations and reproducible arithmetic only, under declared licences.
