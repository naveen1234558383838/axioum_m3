# Third-Party Notices — AXIOUM M3

This file documents third-party models, datasets, benchmarks, and software dependencies referenced or used in **AXIOUM M3**. Each third-party component remains governed exclusively by its own upstream license. **T. Naveen Raghavan** does not claim ownership of, nor relicense, any third-party component.

## Scope of original AXIOUM M3 licenses

| Material | License | Notes |
|---|---|---|
| Original manuscript (`paper/main.tex`, `paper/AXIOUM_M3_Representation_Before_Reasoning.pdf`) | CC BY 4.0 | Copyright © 2026 T. Naveen Raghavan. |
| Original synthetic held-out evaluation data (`data/state_heldout_and_predictions.jsonl` original records & author-owned annotations) | CC BY 4.0 | Excludes any third-party benchmark text. |
| Original adapter weights (`selected_adapter/` on Hugging Face) | Apache 2.0 | To the extent of the author's rights; excludes third-party training data. |
| Original analysis code (`scripts/`) | MIT | Copyright © 2026 T. Naveen Raghavan. |
| Third-party components | Upstream licenses below | No relicensing claimed. |

## Base model & local teacher models

| Component | Upstream Source | Pinned / Noted Revision | Declared License | Redistribution / Conditions |
|---|---|---|---|---|
| Qwen3-1.7B | https://huggingface.co/Qwen/Qwen3-1.7B | `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` | Apache 2.0 | Retain copyright/license notice; state modifications (NF4 quantization applied in HF release). |
| SmolLM3-3B-bnb-4bit (teacher, recorded) | https://huggingface.co/unsloth/SmolLM3-3B-bnb-4bit | Recorded in dossier | Apache 2.0 (model card) | Not redistributed; per-row generation rights not independently audited. |
| Qwen3-8B-bnb-4bit (teacher, recorded) | https://huggingface.co/unsloth/Qwen3-8B-bnb-4bit | Recorded in dossier | Apache 2.0 (model card) | Not redistributed; per-row generation rights not independently audited. |
| Qwen3-4B (M2 teacher, recorded) | https://huggingface.co/Qwen/Qwen3-4B | Recorded in dossier | Apache 2.0 (model card) | Not redistributed; per-row generation rights not independently audited. |
| Qwen2.5-3B-Instruct (FACTS pilot judge) | https://huggingface.co/Qwen/Qwen2.5-3B-Instruct | Recorded in pilot | Qwen Research / see upstream card | Diagnostic judge only; not redistributed. |

## Training datasets (NOT redistributed in public release)

| Dataset | Upstream Source | Archived Revision | Declared License | Attribution / Key Conditions |
|---|---|---|---|---|
| OpenAI GSM8K | https://huggingface.co/datasets/openai/gsm8k / https://github.com/openai/grade-school-math/blob/master/LICENSE | `740312add88f781978c0658806c59bc2815b9866` | MIT | Retain copyright & permission notice if redistributed. |
| Reasoning Core procedural-pile | https://huggingface.co/datasets/reasoning-core/procedural-pile | `0e3216537b0cb7df8709c6cae34bfceae6450068` | CC BY 4.0 | Appropriate credit, license link, indicate changes. |
| HuggingFaceH4 UltraChat 200k | https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k | `8049631c405ae6576f93f445c6b8166f76f5505a` | MIT | Retain copyright & permission notice if redistributed. |
| NVIDIA OpenMathInstruct-2 | https://huggingface.co/datasets/nvidia/OpenMathInstruct-2 | `469216e3f46f4dacf476b382e192485ea51a143e` | CC BY 4.0 | Appropriate credit, license link, indicate changes. |
| NVIDIA OpenCodeInstruct | https://huggingface.co/datasets/nvidia/OpenCodeInstruct | `8f3ba5bafe4d6e8db46082cf7ae6741bc370604d` | CC BY 4.0 | Appropriate credit, license link, indicate changes. |
| Team-ACE ToolACE | https://huggingface.co/datasets/Team-ACE/ToolACE | `6bda777c88d21e5a204703c1ee45597a8fa4f734` | Apache 2.0 (dataset card) | Retain notices, license text, indicate changes. |

## Evaluation benchmarks (numeric scores/IDs only; question text NOT redistributed)

| Benchmark | Upstream Source | Declared License | Notes |
|---|---|---|---|
| ARC-Challenge & ARC-Easy | https://huggingface.co/datasets/allenai/ai2_arc | CC BY-SA 4.0 | Share-alike applies to redistributed adapted questions. Only numeric IDs/labels released here. |
| HellaSwag | https://huggingface.co/datasets/Rowan/hellaswag | MIT (licensing section) | Archived metadata null; only numeric IDs/labels released. |
| MMLU | https://huggingface.co/datasets/cais/mmlu | MIT | Only numeric IDs/labels released. |
| TruthfulQA | https://github.com/sylinrl/TruthfulQA | Apache 2.0 | Only numeric IDs/labels released. |
| WinoGrande | https://github.com/allenai/winogrande | CC BY (data; version unspecified in README) / Apache 2.0 (code) | Only numeric IDs/labels released. |
| GSM8K | https://github.com/openai/grade-school-math | MIT | Only numeric IDs, answers, completion/token counts released. |
| BIG-Bench Hard (BBH) | https://github.com/suzgunmirac/BIG-Bench-Hard/blob/main/LICENSE | MIT (project license) | Upstream BIG-Bench task rights may vary. Only item IDs/correctness released. |
| MuSR | https://huggingface.co/datasets/TAUR-Lab/MuSR | CC BY 4.0 | Only item IDs/correctness released. |
| FACTS Grounding | https://huggingface.co/datasets/google/FACTS-grounding-public | CC BY 4.0 | Source documents and grading records are NOT redistributed. |

## Software dependencies

| Package | Upstream Source | Verified Version | Declared License |
|---|---|---|---|
| PyTorch (`torch`) | https://github.com/pytorch/pytorch | 2.6.0+cu124 | BSD-3-Clause (modified; see repo) |
| Transformers | https://github.com/huggingface/transformers | 5.20.2 | Apache 2.0 |
| PEFT | https://github.com/huggingface/peft | 0.21.2 | Apache 2.0 |
| bitsandbytes | https://github.com/bitsandbytes-foundation/bitsandbytes | 0.51.0 | MIT |
| Accelerate | https://github.com/huggingface/accelerate | 1.15.0 | Apache 2.0 |
| datasets | https://github.com/huggingface/datasets | 3.6.0 | Apache 2.0 |
| huggingface_hub | https://github.com/huggingface/huggingface_hub | 2.8.0 | Apache 2.0 |
| safetensors | https://github.com/huggingface/safetensors | 0.8.0 | Apache 2.0 |
| lm-evaluation-harness | https://github.com/EleutherAI/lm-evaluation-harness | Archived evaluation | MIT |
| NumPy | https://github.com/numpy/numpy | 2.2.6 | BSD-3-Clause |
| SciPy | https://github.com/scipy/scipy | 1.18.1 | BSD-3-Clause |
| Matplotlib | https://github.com/matplotlib/matplotlib | Private archive analysis | PSF-based (Matplotlib license) |
| PyMuPDF (`pymupdf`) | https://github.com/pymupdf/PyMuPDF | 2.3 (1.28.7) | AGPL-3.0 / commercial (used only locally for PDF visual QA; NOT bundled in release) |

## License references
- MIT: https://opensource.org/license/mit
- Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/legalcode
