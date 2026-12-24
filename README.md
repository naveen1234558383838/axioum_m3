# AXIOUM M3

**Targeted Gains, Limited Transfer: A 2% Adapter on a Frozen 4-bit Language Model**

T. Naveen Raghavan — 17-year-old independent AI researcher.

Retrospective case study of a frozen NF4 Qwen3-1.7B backbone with a configured 34,865,152-parameter adapter. No new inference or training is required to reproduce the evaluation analysis.

- Structured state: 3/213 base vs 137/213 M3 jointly correct, with shared training templates.
- Excluding memory, tools and self: 3/162 vs 86/162.
- Spatial length: M3 26/29 within training move range vs 13/38 beyond; descriptive Fisher exact p=4.344e-6.
- Six-task normalized: 562/1200 base NF4, 591/1200 base FP16, 591/1200 M3; equal totals do not establish equivalence.
- GSM8K truncation confounds the comparison. No matched external baseline, ablation, or control adapter.

## Files
- paper/: manuscript PDF and LaTeX source; figure in generated/.
- scripts/: `verify_public.py` reproduces retained per-item metrics and statistical analyses from the public data; `analyze.py`, `additional_analysis.py`, and `move_analysis.py` are original audit scripts (the first two require the private archive).
- data/: original synthetic state held-out records and predictions; six-task ID/gold/raw/normalized predictions; GSM8K numeric answers/completion/tokens; external item scores.
- generated/: derived tables, statistics, family figure and configuration arithmetic.
- THIRD_PARTY_LICENSES.md: source and license audit.
- DATA_LICENSE.md: data license scope.
- CLAIM_TO_EVIDENCE.md: claim audit, with unavailable artifacts and limitations.

## Reproduce
```sh
python -m pip install numpy scipy matplotlib
python scripts/verify_public.py
```
Private archive checks, including training prompt overlap, cannot be independently repeated using only the public release. The source package includes the original scripts for use by the author against the archive. No complete executed M3 notebook is available in the release.

## Model weights
The serialized NF4 base and selected Stage D RL adapter are publicly available on [Hugging Face](https://huggingface.co/Naveen-1234/AXIOUM-M3), under Apache 2.0. Use [the pinned public revision](https://huggingface.co/Naveen-1234/AXIOUM-M3/tree/f293969192b2142cc97a9b3e71b7419f6f91c083) (`f293969192b2142cc97a9b3e71b7419f6f91c083`). Both weight SHA-256 values match the original upload. See REPRODUCIBILITY.md. The inference loader does not establish full benchmark or training reproduction.

## Manuscript
- [PDF](paper/AXIOUM_M3_Preprint.pdf)
- [LaTeX source](paper/main.tex)

## Licensing
Original analysis scripts MIT; original synthetic held-out evaluation data and author-owned annotations CC BY 4.0. Third-party licenses and manuscript copyright are separate. The full training file remains withheld; model weights are hosted on Hugging Face. See DATA_LICENSE.md and THIRD_PARTY_LICENSES.md.

The author drafted the study; ChatGPT assisted with analysis, scripting, editing and typesetting; Claude reviewed the manuscript and proposed statistical checks.
