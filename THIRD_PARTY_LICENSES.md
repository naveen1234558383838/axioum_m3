# Third-party source and license audit
Checked 24 December 2026 against source cards/repositories and the archived `dataset_provenance.json` inventories. Licenses listed are declared upstream terms, not a legal opinion that every transformed training row is cleared. The exact recorded revision is supplied where present. This project does not relicense upstream material.

## M3 final training pool (not redistributed)

| Source | Rows | Archived revision | Upstream license | Source |
|---|---:|---|---|---|
| AXIOUM original | 2,002 | local | Author-owned where verified; training not released | Local original records |
| OpenAI GSM8K | 747 | 740312add88f781978c0658806c59bc2815b9866 | MIT | https://huggingface.co/datasets/openai/gsm8k ; https://github.com/openai/grade-school-math/blob/master/LICENSE |
| Reasoning Core procedural-pile | 599 | 0e3216537b0cb7df8709c6cae34bfceae6450068 | CC BY 4.0 | https://huggingface.co/datasets/reasoning-core/procedural-pile |
| HuggingFaceH4 UltraChat 200k | 550 | 8049631c405ae6576f93f445c6b8166f76f5505a | MIT | https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k |
| NVIDIA OpenMathInstruct-2 | 450 | 469216e3f46f4dacf476b382e192485ea51a143e | CC BY 4.0 | https://huggingface.co/datasets/nvidia/OpenMathInstruct-2 |
| NVIDIA OpenCodeInstruct | 449 | 8f3ba5bafe4d6e8db46082cf7ae6741bc370604d | CC BY 4.0 | https://huggingface.co/datasets/nvidia/OpenCodeInstruct |
| Team-ACE ToolACE | 250 | 6bda777c88d21e5a204703c1ee45597a8fa4f734 | Apache 2.0 (dataset card) | https://huggingface.co/datasets/Team-ACE/ToolACE |
| Verified teacher capabilities | 60 | local | Per-generation provenance and rights not independently established | Local verification labels |
| Verified teacher constraints | 8 | local | Per-generation provenance and rights not independently established | Local verification labels |
| Total | 5,115 | | | |

MIT requires retaining upstream copyright/permission notices in redistributed copies. Apache-2.0 requires license and applicable notices, preservation of attribution, and identifying modifications where required. CC BY 4.0 requires appropriate attribution, source/license link and indication of changes. CC BY-SA 4.0 adds share-alike requirements for adapted material. See https://opensource.org/license/mit, https://www.apache.org/licenses/LICENSE-2.0, https://creativecommons.org/licenses/by/4.0/legalcode and https://creativecommons.org/licenses/by-sa/4.0/legalcode.

These terms are broadly permissive subject to conditions; there is no finding that training itself was prohibited. The transformed, mixed file is withheld because copying all records would require mapping them individually to their original sources and notices, verifying teacher text and any nested third-party restrictions, and confirming ownership of original content. License metadata alone is not sufficient.

## Inherited M2
The Stage A/B files contain GSM8K and UltraChat source labels (MIT), deterministic generator/code verifier/knowledge graph/original labels, local teacher examples and Stage B correction labels. The deterministic and teacher labels do not certify upstream rights. `allenai/tulu-3-sft-mixture` was listed as available in M2 provenance (ODC-BY-1.0, separate third-party content terms; https://huggingface.co/datasets/allenai/tulu-3-sft-mixture), but no matching explicit source label appears in the two recovered training files, so use is not asserted. Other datasets merely discovered in manifests are not asserted to have been used. No inherited training text is released.

## Model artifacts (not redistributed)
- Qwen/Qwen3-1.7B, pinned 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e: displayed Apache 2.0, https://huggingface.co/Qwen/Qwen3-1.7B.
- Recorded local teachers SmolLM3-3B-bnb-4bit and Qwen3-8B-bnb-4bit (Unsloth): model cards Apache 2.0, https://huggingface.co/unsloth/SmolLM3-3B-bnb-4bit and https://huggingface.co/unsloth/Qwen3-8B-bnb-4bit. Qwen3-4B M2 local teacher card also Apache 2.0, https://huggingface.co/Qwen/Qwen3-4B. Model licenses are not blanket licenses for every generated training record. Teacher identities are recorded in the research dossier; exact generation attribution is not verified.

## Evaluated third-party benchmarks (numeric predictions/labels only, no questions)
| Benchmark | Declared license | Source |
|---|---|---|
| ARC-Challenge and ARC-Easy | CC BY-SA 4.0 | https://huggingface.co/datasets/allenai/ai2_arc |
| HellaSwag | MIT (licensing section; archived metadata null) | https://huggingface.co/datasets/Rowan/hellaswag |
| MMLU | MIT | https://huggingface.co/datasets/cais/mmlu |
| TruthfulQA | Apache 2.0 | https://github.com/sylinrl/TruthfulQA |
| WinoGrande | CC BY for data, Apache 2.0 code (archived metadata null; source README does not specify CC BY version) | https://github.com/allenai/winogrande |
| GSM8K | MIT | https://github.com/openai/grade-school-math |
| BIG-Bench Hard | MIT project license; upstream task rights may vary | https://github.com/suzgunmirac/BIG-Bench-Hard/blob/main/LICENSE |
| MuSR | CC BY 4.0 | https://huggingface.co/datasets/TAUR-Lab/MuSR |

Benchmark text is omitted; no claim is made to license third-party question sets. Original research code is MIT; original synthetic held-out records and author-owned evaluation annotations are CC BY 4.0, as authorized by T. Naveen Raghavan. Manuscript copyright remains separate. Full benchmark datasets must be obtained independently from the respective source and governed by its terms. Archived provenance lists additional evaluation candidates (MATH-500, DROP, HotpotQA, SQuAD v2, procedural-pile test), not retained results or redistributed files.
