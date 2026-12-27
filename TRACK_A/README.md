# Beyond Tokens per Second

Version 0.1.0. Technical report / preprint, not peer reviewed.

## Scope
Retrospective local inference measurement; scoped context and request-rate arithmetic; no record, sustained >300, generalized quality or joint high-width/long qualification.

## Verify arithmetic (no dependencies)
Run python recompute.py from this folder. This reproduces descriptive arithmetic from aggregate rows only. It does not repeat the underlying experiments, measure performance, replay raw traces, or prove causal effects. Python 3 standard library only.

## Exact content
- MANUSCRIPT.md
- long.csv
- mixed.csv
- width.csv
- peak.csv
- recompute.py
- NOTICE.md
- CITATION.cff
- LICENSE_CODE.txt
- LICENSE_DATA_TEXT.md
- MANUSCRIPT.pdf

## Identity and licence
Matteo Manescotto, ORCID 0009-0000-3467-5864. No DOI or repository identifier is assigned in this package. Original recomputation code (recompute.py): MIT License. Manuscript and aggregate data: CC BY 4.0. See the two licence files and NOTICE. No upstream code or weights are bundled.

The mixed table preserves historical task_wall_s as a task-labelled measured interval; the separate pre-cold wait overlap/exclusion is unresolved. Width aggregate rates are reported-only. Neither constitutes full workflow replication.