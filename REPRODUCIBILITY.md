# AXIOUM M3 — Verified Reproducibility

## Research repositories

GitHub:
https://github.com/naveen1234558383838/axioum_m3

Hugging Face:
https://huggingface.co/Naveen-1234/AXIOUM-M3

Verified weight revision:
0068245b56dafb0462dc76fc5d7ff568aba3a852

## Checkpoint identity

Selected checkpoint: M3 Stage D RL.

Adapter SHA-256:
2a5cb6d53605d10ce89debacc81735cc394cddeb750a5f35475d2e9b664e21ce

NF4 base SHA-256:
b96301ae1d6c52683de967a23db1cae2e375cb845cc58266867facd89394ac33

## Verification performed

Date: 2026-12-24

- Remote and local weight hashes matched.
- Archived statistical results were recalculated.
- Multilingual UTF-8 portability was corrected.
- The recovered NF4 model and adapter loaded successfully.
- Local inference generated the expected spatial coordinates.

## Local verification environment

Windows
Python 3.13.5
NVIDIA Quadro RTX 4000 Max-Q, 8 GB
PyTorch 2.6.0+cu124
Transformers 5.20.2
PEFT 0.21.2
BitsAndBytes 0.51.0
Accelerate 1.15.0

## Reproduce archived statistics

python -X utf8 scripts/verify_public.py

## Run model inference

python -X utf8 scripts/inference.py --prompt "Your prompt"

Hugging Face authentication is required while the
model repository remains private.

## Limitations

Statistical recalculation and checkpoint-based inference
have been demonstrated.

Independent reproduction of all benchmark predictions
and full training reproduction have not been established.

The model remains private pending redistribution review.

Training notebooks, optimizer states and intermediate
checkpoints are not distributed.
