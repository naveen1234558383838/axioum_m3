# AXIOUM M3 — Verified Reproducibility

## Research repositories
- Official DOI: https://doi.org/10.5281/zenodo.25606092 (`10.5281/zenodo.25606092`)
- Zenodo record: https://zenodo.org/records/25606092 (Concept DOI: `10.5281/zenodo.25606091`)
- GitHub: https://github.com/naveen1234558383838/axioum_m3
- GitHub Release v1.0.0: https://github.com/naveen1234558383838/axioum_m3/releases/tag/v1.0.0
- Hugging Face: https://huggingface.co/Naveen-1234/AXIOUM-M3
- Pinned public weight revision: `f293969192b2142cc97a9b3e71b7419f6f91c083`
- Original upload revision: `0068245b56dafb0462dc76fc5d7ff568aba3a852`

Both weight SHA-256 values were confirmed unchanged at the public release revision.

## Checkpoint identity
- Selected checkpoint: M3 Stage D RL
- Adapter SHA-256: `2a5cb6d53605d10ce89debacc81735cc394cddeb750a5f35475d2e9b664e21ce`
- NF4 base SHA-256: `b96301ae1d6c52683de967a23db1cae2e375cb845cc58266867facd89394ac33`

## Verification performed (2026-12-24)
- Remote and local weight hashes matched.
- Archived statistical results were recalculated via `scripts/verify_public.py`.
- Multilingual UTF-8 portability was corrected.
- Recovered NF4 model and adapter loaded successfully.
- Local inference generated the expected spatial coordinates in the author's single smoke test; its prompt was not archived.
- Final manuscript consolidated into `paper/main.tex`, compiled with MiKTeX `pdflatex` to `paper/AXIOUM_M3_Representation_Before_Reasoning.pdf`, and visually verified page by page.

## Local verification environment
- Windows
- Python 3.13.5
- NVIDIA Quadro RTX 4000 Max-Q, 8 GB
- PyTorch 2.6.0+cu124
- Transformers 5.20.2
- PEFT 0.21.2
- BitsAndBytes 0.51.0
- Accelerate 1.15.0

## Reproduce archived statistics
```sh
python -X utf8 scripts/verify_public.py
```

## Compile final manuscript (without latexmk)
```sh
pdflatex -interaction=nonstopmode -halt-on-error -jobname=AXIOUM_M3_Representation_Before_Reasoning -output-directory=paper paper/main.tex
pdflatex -interaction=nonstopmode -halt-on-error -jobname=AXIOUM_M3_Representation_Before_Reasoning -output-directory=paper paper/main.tex
pdflatex -interaction=nonstopmode -halt-on-error -jobname=AXIOUM_M3_Representation_Before_Reasoning -output-directory=paper paper/main.tex
```

## Run model inference
```sh
python -X utf8 scripts/inference.py --prompt "Your prompt"
```

The model repository is public; no authentication is required to download these files.

## Limitations
Statistical recalculation, manuscript compilation, and checkpoint-based smoke-test inference have been demonstrated. Independent reproduction of all benchmark predictions and full training reproduction have not been established. Training records, notebooks, optimizer states, and intermediate checkpoints are not distributed.
