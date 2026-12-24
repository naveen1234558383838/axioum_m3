# License Audit — AXIOUM M3 (v1.0.0)

**Audit date:** 24 December 2026  
**Auditor:** Publication engineering workflow (automated web verification against authoritative upstream cards/repositories; **not legal advice**).

## 1. Summary

| Category | Verified Permissive | Withheld / Unresolved | Risk for Public Release v1.0.0 |
|---|---|---|---|
| Original manuscript | CC BY 4.0 | None | **Low / Cleared** |
| Original analysis code (`scripts/`) | MIT | None | **Low / Cleared** |
| Original synthetic held-out data (`data/state_heldout_and_predictions.jsonl`) | CC BY 4.0 | None (automated check; author confirmed originality) | **Low / Cleared** |
| Evaluation numeric scores (`data/*.csv`) | Author outputs; no upstream text | None | **Low / Cleared** |
| Model weights (HF `Naveen-1234/AXIOUM-M3`) | Apache 2.0 (base Qwen3-1.7B + original adapter) | Note: NF4 modification & Apache 2.0 text already present on HF repo | **Low / Cleared** |
| Mixed-source training file (5,115 rows) | Upstream datasets are MIT / Apache 2.0 / CC BY 4.0 | 68 local teacher rows lack per-row rights audit; row-level notices unmapped | **WITHHELD** (not in public release) |
| Inherited M2 training files | Partial | Unverified local teacher / deterministic labels | **WITHHELD** (not in public release) |
| Third-party benchmark question text | ARC is CC BY-SA 4.0; WinoGrande CC BY version unspecified; BBH upstream tasks vary | Redistributing question text could trigger share-alike or attribution ambiguities | **WITHHELD** (only numeric IDs/scores released) |
| FACTS Grounding documents & Astra grades | Dataset is CC BY 4.0 | Astra grades unrecovered; documents omitted | **WITHHELD** (summary only in paper) |

## 2. Verified Upstream Licenses

Authoritative upstream license declarations verified on 24 December 2026:

1. **Qwen/Qwen3-1.7B** — `Apache-2.0` (Hugging Face model card; revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`).
2. **openai/gsm8k** — `MIT` (`https://github.com/openai/grade-school-math/blob/master/LICENSE`).
3. **HuggingFaceH4/ultrachat_200k** — `MIT` (Hugging Face dataset card).
4. **nvidia/OpenMathInstruct-2** — `CC-BY-4.0` (Hugging Face dataset card).
5. **nvidia/OpenCodeInstruct** — `CC-BY-4.0` (Hugging Face dataset card).
6. **Team-ACE/ToolACE** — `Apache-2.0` (Hugging Face dataset card).
7. **reasoning-core/procedural-pile** — `CC-BY-4.0` (Hugging Face dataset card).
8. **google/FACTS-grounding-public** — `CC-BY-4.0` (Hugging Face dataset card).
9. **suzgunmirac/BIG-Bench-Hard** — `MIT` (repository LICENSE; individual upstream BIG-Bench task rights may vary).
10. **TAUR-Lab/MuSR** — `CC-BY-4.0` (Hugging Face dataset card).
11. **huggingface/transformers** — `Apache-2.0`.
12. **huggingface/peft** — `Apache-2.0`.
13. **bitsandbytes-foundation/bitsandbytes** — `MIT`.
14. **EleutherAI/lm-evaluation-harness** — `MIT`.
15. **huggingface/accelerate, datasets, safetensors, huggingface_hub** — `Apache-2.0`.

## 3. Unresolved Conditions (Non-Blocking for Current Public Artifacts)

The following items are **unresolved** and are therefore explicitly **excluded** from the public GitHub repository, release ZIPs, Zenodo deposit, and arXiv package:

- Per-row attribution and rights verification for the 68 `verified_teacher_*` rows in the M3 training pool (and 258 `verified_local_teacher` rows in inherited M2 files).
- Exact CC BY version for `allenai/winogrande` data (source README does not specify version; mitigated by not redistributing WinoGrande text).
- Individual upstream task licenses nested inside `suzgunmirac/BIG-Bench-Hard` (mitigated by not redistributing BBH text).
- Exact upstream model card license verification for `Qwen2.5-3B-Instruct` used solely as a local diagnostic judge in the FACTS Grounding pilot (not redistributed).
- Unrecovered GPT Astra grading outputs from the FACTS Grounding pilot (cannot be audited or redistributed).

## 4. Conclusion

**No material licensing blocker affects the public v1.0.0 release artifacts** (manuscript PDF/LaTeX, original analysis scripts, original synthetic held-out evaluation records, numeric benchmark scores, and documentation), because all unresolved third-party/mixed-source materials are excluded.
