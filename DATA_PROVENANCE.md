# Data Provenance — AXIOUM M3

This document records the provenance of training pools, inherited data, evaluation datasets, and publicly released evidence files for **AXIOUM M3**.

## 1. Publicly Released Data (`data/`)

| File | Rows / Items | Content | Redistributed? | License Scope |
|---|---:|---|---|---|
| `data/state_heldout_and_predictions.jsonl` | 213 | Original AXIOUM synthetic structured-state held-out prompts, gold targets, and model responses (NF4 base & M3 Stage D RL). | Yes | CC BY 4.0 (author-owned original synthetic records & annotations) |
| `data/six_task_predictions.csv` | 1,200 (200 × 6) | Item IDs, gold labels, raw/normalized predictions for NF4 base, FP16 base, and M3 Stage D RL. No question text. | Yes | Author evaluation output; upstream questions NOT redistributed. |
| `data/gsm8k_predictions.csv` | 100 | Item IDs, numeric gold/predicted answers, completion flags, token counts. No question text. | Yes | Author evaluation output; upstream questions NOT redistributed. |
| `data/external_item_scores.csv` | 2,756 | Document IDs and normalized correctness indicators across 10 BBH variants and 1 MuSR task. No question text. | Yes | Author evaluation output; upstream questions NOT redistributed. |

## 2. Withheld M3 Final Training Pool (5,115 rows)

The mixed-source training file is **NOT redistributed** because per-row attribution, nested upstream notices, and local teacher output provenance have not been independently cleared for public redistribution.

| Recorded Source | Rows | Archived Revision | Upstream License |
|---|---:|---|---|
| AXIOUM original | 2,002 | Local | Author-owned where verified |
| `openai/gsm8k` | 747 | `740312add88f781978c0658806c59bc2815b9866` | MIT |
| `reasoning-core/procedural-pile` | 599 | `0e3216537b0cb7df8709c6cae34bfceae6450068` | CC BY 4.0 |
| `HuggingFaceH4/ultrachat_200k` | 550 | `8049631c405ae6576f93f445c6b8166f76f5505a` | MIT |
| `nvidia/OpenMathInstruct-2` | 450 | `469216e3f46f4dacf476b382e192485ea51a143e` | CC BY 4.0 |
| `nvidia/OpenCodeInstruct` | 449 | `8f3ba5bafe4d6e8db46082cf7ae6741bc370604d` | CC BY 4.0 |
| `Team-ACE/ToolACE` | 250 | `6bda777c88d21e5a204703c1ee45597a8fa4f734` | Apache 2.0 |
| `verified_teacher_capabilities` | 60 | Local | Unverified per-row provenance |
| `verified_teacher_constraints` | 8 | Local | Unverified per-row provenance |
| **Total** | **5,115** | | |

## 3. Inherited M2 Training Pools (NOT redistributed)

M3 warm-starts from the inherited M2 Stage B adapter (A unchanged, B × 0.1). Archived M2 training file row counts:

| Recorded Source | M2 Stage A | M2 Stage B |
|---|---:|---:|
| `deterministic_generator` | 1,079 | 162 |
| `deterministic_knowledge_graph` | 1,200 | 215 |
| `deterministic_python_verifier` | 1,200 | 184 |
| `gsm8k_train` | 1,600 | 230 |
| `original_deterministic` | 647 | 95 |
| `qscd_correction` | 0 | 279 |
| `ultrachat_train` | 1,800 | 272 |
| `verified_local_teacher` | 216 | 42 |
| **Total** | **7,742** | **1,479** |

Note: `allenai/tulu-3-sft-mixture` (ODC-BY-1.0) appeared in an archived M2 manifest as available, but no matching source label appears in the two recovered M2 training files; its use is not asserted.

## 4. FACTS Grounding Pilot (NOT redistributed)

- Source dataset: `google/FACTS-grounding-public` (CC BY 4.0), 860 available prompts.
- Sampling: seed 42, 30 attempts, greedy decoding, 32,768-token context, 1,536-token generation cap; 28 completed, 2 OOM.
- Local judge: `Qwen2.5-3B-Instruct` (diagnostic only; 26/40 on calibration controls, 0/10 on fabricated claims).
- Author-attested GPT Astra evaluation: original per-item grades, calibration records, and aggregate score were **not recovered**; no numeric score is claimed.
- Source documents and grading records are NOT included in the public release.
