# Changelog

## v1.0.0 — 2026-12-24
- Consolidated the final approved manuscript into `paper/main.tex` while preserving the original reviewed title, methodology, statistics, scientific wording, and limitations.
- Compiled final preprint PDF: `paper/AXIOUM_M3_Representation_Before_Reasoning.pdf` using MiKTeX `pdflatex` (3 passes) and visually verified every rendered page.
- Incorporated historical FP32 and M2 general-capability recovery comparisons, FACTS Grounding pilot and local judge calibration table, author-attested GPT Astra note (without unverified numerical grade), structured-state token efficiency (35.63 → 21.83 mean tokens, 38.73% reduction), updated author biography, AI-use disclosure, author sign-off, and CC BY 4.0 manuscript license statement.
- Added comprehensive third-party license and provenance audit files: `THIRD_PARTY_NOTICES.md`, `DATA_PROVENANCE.md`, and `LICENSE_AUDIT.md`.
- Updated `README.md`, `CITATION.cff`, and `REPRODUCIBILITY.md`.
- Preserved pinned Hugging Face revision `f293969192b2142cc97a9b3e71b7419f6f91c083` and unchanged model weight SHA-256 digests.
- No additional training, weight changes, or new benchmark experiments were performed (research frozen).

## Pre-v1.0.0 History
- `f48e733`: Preserve reviewed manuscript and add historical FP32, grounding evidence and author biography.
- `dfae5b7`: Correct author name to T. Naveen Raghavan.
- `9b1ce3a`: Publish revised AXIOUM M3 manuscript and pin public Apache-2.0 weights.
- `fe3e252`: Document verified checkpoint inference and statistical reproducibility.
