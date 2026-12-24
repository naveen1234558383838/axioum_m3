# AXIOUM M3

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25606092.svg)](https://doi.org/10.5281/zenodo.25606092)

**Targeted Gains, Limited Transfer: A 2% Adapter on a Frozen 4-bit Language Model**

**T. Naveen Raghavan** — 17-year-old independent AI researcher.

- **Official DOI:** [10.5281/zenodo.25606092](https://doi.org/10.5281/zenodo.25606092)
- **Zenodo record:** [https://zenodo.org/records/25606092](https://zenodo.org/records/25606092) (Concept DOI: `10.5281/zenodo.25606091`)
- **GitHub release:** [v1.0.0 — AXIOUM M3 — Representation Before Reasoning](https://github.com/naveen1234558383838/axioum_m3/releases/tag/v1.0.0)

Retrospective case study of a frozen NF4 `Qwen/Qwen3-1.7B` backbone with a configured 34,865,152-parameter rsLoRA adapter (1.9861% of logical parameters). No new training or weight modification is required to reproduce the evaluation analysis.

## Key Results (Frozen Research)
- **Structured state (matched, n=213):** 3/213 base NF4 vs 137/213 M3 jointly correct (shared training templates); strict JSON validity 90/213 → 213/213; mean generated tokens 35.63 → 21.83 (38.73% reduction).
- **Excluding memory, tools, and runtime metadata:** 3/162 vs 86/162 jointly correct.
- **Spatial length:** M3 solved 26/29 within the training move range (3–5 moves) vs 13/38 beyond (6–9 moves; descriptive Fisher exact p=4.344×10⁻⁶).
- **Six-task multiple-choice (normalized, n=1,200):** 562/1,200 base NF4 (46.83%), 591/1,200 base FP16 (49.25%), 591/1,200 M3 (49.25%). Equal totals do not establish equivalence (81 M3-only vs 81 FP16-only). Historical M2 (49.58%) vs historical FP32 (47.83%) is reported separately as unmatched context.
- **GSM8K (n=100):** Confounded by differential truncation (89% base vs 0% M3 at 768 tokens).
- **External diagnostics (M3-only, unmatched, n=2,756):** 1,021/2,756 (37.05%) across ten BBH variants and one MuSR task.
- **FACTS Grounding pilot:** 28/30 completed (2 OOM); local Qwen2.5-3B-Instruct judge scored 26/40 on calibration controls (diagnostic only). Author confirms a subsequent GPT Astra assessment; original grades and aggregate score were not recovered, so no numeric score is claimed.

## Final Manuscript
- **PDF:** [paper/AXIOUM_M3_Representation_Before_Reasoning.pdf](paper/AXIOUM_M3_Representation_Before_Reasoning.pdf)
- **LaTeX source:** [paper/main.tex](paper/main.tex)
- **License (manuscript):** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Repository Structure
- `paper/`: final preprint PDF and consolidated LaTeX source (`main.tex`).
- `generated/`: derived tables, statistics, and family accuracy figure (`family.pdf`).
- `data/`: original synthetic state held-out records and predictions; numeric six-task, GSM8K, and external item scores (no third-party benchmark question text).
- `scripts/`: `verify_public.py` reproduces retained metrics and statistics from public data; `load_model.py` and `inference.py` load the pinned public weights with SHA-256 verification.
- `configs/model_manifest.json`: pinned model revision and integrity hashes.
- `verification/`: statistical, inference, environment, and publication verification reports.
- `THIRD_PARTY_NOTICES.md`, `DATA_PROVENANCE.md`, `LICENSE_AUDIT.md`, `DATA_LICENSE.md`, `CLAIM_TO_EVIDENCE.md`.

## Reproduce Statistical Analysis
```sh
python -m pip install numpy scipy
python -X utf8 scripts/verify_public.py
```

## Build Final Manuscript (MiKTeX / pdflatex)
```sh
pdflatex -interaction=nonstopmode -jobname=AXIOUM_M3_Representation_Before_Reasoning -output-directory=paper paper/main.tex
pdflatex -interaction=nonstopmode -jobname=AXIOUM_M3_Representation_Before_Reasoning -output-directory=paper paper/main.tex
pdflatex -interaction=nonstopmode -jobname=AXIOUM_M3_Representation_Before_Reasoning -output-directory=paper paper/main.tex
```

## Model Weights (Pinned Public Revision)
The serialized NF4 base and selected Stage D RL adapter are hosted on [Hugging Face](https://huggingface.co/Naveen-1234/AXIOUM-M3) under **Apache 2.0**:
- **Pinned revision:** [`f293969192b2142cc97a9b3e71b7419f6f91c083`](https://huggingface.co/Naveen-1234/AXIOUM-M3/tree/f293969192b2142cc97a9b3e71b7419f6f91c083)
- **NF4 base SHA-256:** `b96301ae1d6c52683de967a23db1cae2e375cb845cc58266867facd89394ac33`
- **Adapter SHA-256:** `2a5cb6d53605d10ce89debacc81735cc394cddeb750a5f35475d2e9b664e21ce`

Both weight SHA-256 values remain unchanged. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

## Author Biography
T. Naveen Raghavan is a 17-year-old independent AI researcher investigating state-centric intelligence and explicit world representations in artificial intelligence. His research explores the hypothesis that reliable reasoning should emerge from structured representations of identity, knowledge, environmental context and sequential state transitions, rather than depend entirely on opaque token-generation processes. His long-term objective is to develop AI systems capable of representing their own functional state, grounding information in its source, maintaining coherent world states and reasoning through verifiable state transitions. AXIOUM M3 represents the first experimental milestone in this research direction, investigating whether targeted adaptation can improve structured-state reasoning and recover general capabilities without increasing the underlying model scale.

## Licensing Summary
- **Original manuscript:** CC BY 4.0
- **Original synthetic held-out evaluation data & author annotations:** CC BY 4.0
- **Original adapter weights (Hugging Face):** Apache 2.0
- **Original analysis code (`scripts/`):** MIT
- **Third-party components:** Respective upstream licenses (see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [LICENSE_AUDIT.md](LICENSE_AUDIT.md)).

The full mixed-source training file remains withheld. AI-use disclosure: the author drafted the study; ChatGPT (OpenAI) assisted with retrospective analysis, scripting, editing, and typesetting; Claude (Anthropic) reviewed the manuscript and proposed statistical checks. No AI system is an author, and the author takes full responsibility for all claims.
