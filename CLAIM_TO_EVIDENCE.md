# AXIOUM M3 — claim-to-evidence and verification report

**Author of manuscript:** T. Naveen Raghavan  

## Input identity

- `paper_evidence.zip`: SHA-256 `5f5c3ec7aaa1ea5eb53ac194fa809c61f4c5439477ee25060f10dc74796dc240`
- `Pasted markdown(3).md`: SHA-256 `7a510828e4116c7ed8f700a1d7682b645a7e99a7bc4225b705f006778e18f126`
- Revised case study source, author-updated preprint and research dossier: secondary recipe, history and pilot evidence; they are not treated as primary per-item results.

Archive filenames below are relative to the ZIP. The archive's `inventory.csv` maps hashed filenames to original notebook paths.

## Claim-to-evidence table

| Claim / manuscript location | Evidence | Check and status |
|---|---|---|
| Base identity and pinned revision (Method) | `files/d740c516__base_model_manifest.json`, `files/ff08dcec__model_manifest.json`, `files/83cb4e36__config.json`, three adapter configs | Direct configuration agreement: Qwen/Qwen3-1.7B, snapshot 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e. Explicit adapter revision field is null; snapshot path and base manifest pin the revision. |
| NF4, double quantization, FP16 compute | `files/629e2d67__config.json`, external model manifest | Direct. Logical parameter fraction is not a storage or compute fraction. |
| Rank 32, alpha 64, rsLoRA, dropout 0.05, seven targets, no bias | `files/ff555dd5__adapter_config.json`, `files/145b4c9e__adapter_config.json`, `files/94515c99__adapter_config.json` | Direct. Inventory maps ff555dd5 to selected adapter and historical stage checkpoints. Modules names differ in order only. |
| 28 layers; hidden width 2,048, Q width 2,048, K/V width 1,024, intermediate 6,144 | `files/629e2d67__config.json`, `files/18507e93__config.json` | Direct shapes: 16 attention heads, 8 KV heads, head dimension 128. |
| 34,865,152 configured adapter parameters; 1,720,574,976 base; total 1,755,440,128; 1.9861% | Same configs; shape arithmetic in `analyze.py` | Derived: 28 x 32 x (8192+6144+24576)=34,865,152. Base includes tied embedding matrix, seven linear projections per layer, two hidden RMS norms and Q/K head norms per layer, final RMS norm. No tensor-level check. |
| Training-only 2-output head, 4,098 parameters; assistant-only CE, cosine anchor loss, SmoothL1 aux; coefficients 0.12/0.15; layers 7,14,21,28 and 192 anchors | Author-updated preprint, dossier method section; `files/83cb4e36__config.json` corroborates reference count | Secondary recipe for equations, dim and weights; arithmetic for head 2048 x 2 + 2. Exact executed loss implementation unavailable. |
| M2 B warm start, factor 0.1, A unchanged and B scaled | `files/41a53b3f__warmstart_selection.json`, `files/7cc9d224__selection.json`, dossier | Parent and attenuation value directly logged; exact A/B matrix operation and no merge are secondary recipe descriptions, not tensor-verified. |
| AdamW, wd 0.01, clipping 1, FP16 scaling, microbatch 1, accumulation 4, max length 1536, LR A/B 1.5e-5, C 1e-5, D 5e-6 | `files/83cb4e36__config.json` confirms base LR, accumulation, max length; preprint and dossier specify rest | Mixed: configuration plus secondary recipe. Do not use the M2 optimizer configuration as M3 evidence. |
| Two Tesla T4 GPUs | `files/87b3e858__environment.json` | Direct hardware listing. Student/reference assignments are secondary recipe. GPU-hours unavailable. |
| Policy reward 0.55/0.32/0.08/0.05; failure penalties -0.25/-0.3; group advantages, KL proxy 0.02, replay 0.12, group 3, cap 120 | `files/83cb4e36__config.json` confirms group and cap; `files/23417a99__stage_d_rl_training.json` records method, not GRPO; preprint/dossier provide formula | Secondary exact reward/penalty/optimization implementation; no independent replay or training. |
| A 873 updates/1,140,594 tokens/2700.46s; B 623/708,123/1800.81s; C 174/191,023/492.20s; D 49 updates, 523 attempts | `files/efdc3023__stage_a_sft_training.json`, `files/d6ec3c92__stage_b_representation_training.json`, `files/9da0f730__stage_c_corrective_training.json`, `files/23417a99__stage_d_rl_training.json` | Direct logged summaries. Counters not verified optimizer steps; durations rounded, not total GPU hours. |
| D selected on development guards; C excluded; B, C, D state guards 14/24, 11/24, 14/24 | `files/7cc9d224__selection.json`, stage guard JSONLs and diagnostics; dossier lineage | Direct selection and dev rates; B-to-D inheritance described in dossier. No causal component attribution. |
| Training 5,115 unique rows/prompts/IDs and domain/source mix | `files/f3295b09__final_train.jsonl` | Direct counts, each partition sums to 5,115. Source column includes 747 GSM8K rows; no claim of absence of math training. |
| Synthetic task families and shared templates; train 1–5 and held-out 3–9 spatial moves in both languages | `files/f3295b09__final_train.jsonl`, `files/8ebac3e1__eval_state_heldout.jsonl` | Direct prompt review and regex counts in each language. English/Tamil rows use comparable coordinates and cardinal movements. A separate signature check matches 103 train English/Tamil start-coordinate/move-sequence pairs (multiset intersection); final filtering means not all 343 per-language records are paired. Exact generator seeds/execution not independently recovered. |
| Held-out prompt and target example | `files/8ebac3e1__eval_state_heldout.jsonl`, ID 52b1327bad2b41bd357fd1bb | Direct input and target; reflowed for typesetting, coordinates independently checked. |
| State strict/lenient metrics; family and overlap counts | `state_split.json`, `files/8ebac3e1__eval_state_heldout.jsonl`, `files/0d170545__BASE_NF4__state_heldout.jsonl`, `files/82bbaf5f__STAGE_D_RL__state_heldout.jsonl` | 213 unique identical IDs across gold, predictions and split; independent JSON parse exact equality matches all stored per-item split booleans. Base 90/209/7/16/3; M3 213/213/137/137/137. All families reproduce expected counts. 51/137=37.23%. See state_items.csv and state_families.csv. |
| Exact overlap 0/213, digit-masked 91/213; 62/91 vs 75/122 M3 joint correct | Same state files + final_train.jsonl | Exact complete strings; mask Python re.sub(r'\d+', '<NUM>', prompt) leaves everything else unchanged. Checks against all training prompts. 62/91=68.13%, 75/122=61.48%. Family-confounded, approximate. Memory 0 masked and 25/25 correct. |
| Six tasks: normalized 562/591/591; raw 546/570/587 | M3 double-underscore per-task JSONLs for BASE_NF4, BASE_FP16, STAGE_D_RL, six tasks; `files/b627d910__evaluation_summary.csv` | Three-way IDs and gold labels agree, 200 unique IDs per task. Independently compare raw/norm prediction and gold, assert agreement with recorded correctness. All individual counts reproduce summary. |
| Paired per-task and pooled statistical tests | Same 18 prediction JSONLs and `generated/paired_statistics.csv` | Exact two-sided binomial McNemar; 100,000 paired percentile bootstrap draws on signed differences, fixed seed 20261224, ordinary pooled resampling; Holm over 24 task-level tests jointly. CIs pointwise; pool unadjusted/exploratory. All counts, intervals and p-values generated from CSV, not invented. |
| Pooled normalized NF4: 79/50 discordant, +2.42 pp, CI [0.58,4.25], p=.0134; FP16 81/81, 0 pp, CI [-2.08,2.08], p=1 | Paired statistics CSV | Recomputed: discordance difference equals marginal correct-count difference. Equal counts do not imply same correct items, no equivalence claim. |
| Pooled raw NF4: 82/41, +3.42 pp, CI [1.67,5.25], p=.000276; FP16 83/66, +1.42 pp, CI [-0.58,3.42], p=.1898 | Paired statistics CSV | Recomputed. No per-task test survives joint Holm adjustment at .05; smallest adjusted p=.216988. Findings for this sample, not model-training variance. |
| GSM8K 7/100 vs 45/100; completion 11 vs 100; truncation 89% vs 0%; 747.80 vs 117.89 tokens | `files/a5601711__eval_gsm8k.jsonl`, `files/599b27c7__BASE_NF4__gsm8k.jsonl`, `files/a9c198bb__STAGE_D_RL__gsm8k.jsonl`, evaluation summary | All gold IDs and predictions match. Terminal #### numeric exact scorer independently matches recorded correctness on all items. Completed-only 7/11=63.64% Wilson 95% [35.38,84.83]; 45/100=45%, Wilson [35.61,54.76]. Selected subset, not causal gain/regression. |
| External M3-only 11 tasks, 1,021/2,756; individual table; BBH 3-shot, MuSR 0-shot | Full `*__leaderboard_*_samples.json` dictionaries (exclude debug subset sample files), linked full-size task result JSONs | Unique doc IDs, counts and summed acc_norm checked in all 11 files; full result JSON n-shot and original/effective counts checked. No unadapted run in this task protocol. No external leaderboard ranking. |
| One run; no ablation, control adapter, matched external reference, preregistered equivalence margin | Research design and recovered archive | Study limitations; no evidence of such controls. Absence of records is not evidence of universal absence outside the study. |

## Verification of references

Every retained reference was reopened at its primary source; the sentence it supports is limited to the stated method or benchmark definition. No external numerical performance claims are imported.

| Reference | Primary source | Verified support |
|---|---|---|
| Hu et al., LoRA | https://arxiv.org/abs/2106.09685 | Freezes pretrained weights and adds trainable low-rank updates. |
| Dettmers et al., QLoRA | https://arxiv.org/abs/2305.14314 | Frozen quantized backbone, NF4 and double quantization. |
| Kalajdzievski, rank stabilization | https://arxiv.org/abs/2312.03732 | Scaling by the square root of rank. |
| Suzgun et al., BBH | https://arxiv.org/abs/2210.09261 | Challenging reasoning subtasks and sensitivity to prompting. |
| Sprague et al., MuSR | https://arxiv.org/abs/2310.16049 | Natural-language narratives for multistep soft reasoning. |
| Qwen Team, Qwen3-1.7B | https://huggingface.co/Qwen/Qwen3-1.7B | Base model identity. Exact pinned revision from local manifest, not inferred from current model card. |

## Changes and unresolved evidence

- Corrected the outdated absence-of-predictions claim: the complete matched state, GSM8K and six-task records were recovered. Replaced the old combined-only state result and added actual paired statistics.
- Replaced the description that domain mix could not be recounted with direct counts. Removed intermediary dataset totals and target-token totals that were not necessary for this analysis. The final pool's recorded GSM8K and math sources contradict any statement that M3 had no math data.
- Exact prompt overlap is zero but numeric-template overlap is substantial; the held-out set is not an independent benchmark. English/Tamil move ranges are directly checked. The recorded translation-pairing recipe does not establish that every retained prompt is paired.
- Executed loss/reward code, exact stage-specific optimizer state, tensor checksums and gradient masks, generator seeds, and complete resource use remain unverified. Configuration-derived counts are not observed tensor counts. The recipe is described with the explicit limitation, not presented as independently reproduced.
- No causal claim for a specific training component, no claim of mathematical gain or regression, no equivalence claim, no claim of adapter-driven external grounding change, and no ranking against frontier models.


## Final-review additions and exact numerical change log


| Additional claim | Evidence and check |
|---|---|
| Move-length breakdown | Gold spatial prompts in `files/8ebac3e1__eval_state_heldout.jsonl` joined by the verified 213 IDs with `generated/state_items.csv`. Parse comma-delimited moves and count lengths; training lengths 1–5, held-out 3–9. All requested counts match. |
| 103/343 Tamil prompts share an English start and move sequence | `files/f3295b09__final_train.jsonl`. Parse signed integer coordinate pair, extract moves up to first period after the English/Tamil move-list cue, map each Tamil direction to English, strip move tokens and compare ordered tuples. Both row-membership count and one-to-one multiset intersection give 103. |
| Excluding memory, tools, self: 86/162 vs 3/162 | Verified state item table, omit these three family labels. 86/162=53.09%; 3/162=1.85%. All tools/self masked matches (11/11 and 15/15); both families 100% M3, 0 baseline. Potential convention familiarity, not measured mechanism. |
| Wilson intervals in Tables 3 and 4 | `additional_analysis.py`, `generated/additional_analysis.json`; SciPy binomtest proportion_ci, method Wilson, confidence .95, each marginal count. Pointwise, not paired difference intervals or repeated-training uncertainty. |
| Thinking and generation settings | Gold JSONLs have 213/213 thinking=false (state), 100/100 thinking=true (GSM8K); M3 `files/83cb4e36__config.json` records eval_gen_tokens=768. Actual executed flags and separate held-out state cap not logged in prediction files. Guard caps (192/384) are not substituted for held-out settings. |
| M2 source mix | `files/7d386d7a__stage_a_training.jsonl`, `files/aaf8bc22__stage_b_training.jsonl`; 7,742 and 1,479 rows, respectively, source-label counts directly tabulated below. No assertion of disjoint sets or exact consumed samples. |
| Notebook availability | Archive includes `files/26b2c844__M2_0___notebook_source___original.ipynb` and `files/160d2e86____notebook_source__.ipynb`, plain-text Python exports. M3 has configs, metrics, rollouts, selection, not complete executed notebook/training script or stored weight tensors. |
| Code/data link and license | Source ZIP is delivered privately; evidence archive remains in author's possession. Public archive URL/DOI and mixed training-file redistribution status require author confirmation; no repository or license invented. |

### New move-range values
| Language | Range | n | Base count | M3 count | M3 % |
|---|---|---:|---:|---:|---:|
| pooled | 3-5 | 29 | 0 | 26 | 89.66 |
| pooled | 6-9 | 38 | 1 | 13 | 34.21 |
| spatial | 3-5 | 16 | 0 | 15 | 93.75 |
| spatial | 6-9 | 18 | 1 | 8 | 44.44 |
| spatial_tamil | 3-5 | 13 | 0 | 11 | 84.62 |
| spatial_tamil | 6-9 | 20 | 0 | 5 | 25.00 |

29/67 (43.28%) are within the training length range. The other 38/67 have longer sequences.

### All newly reported Wilson intervals (%)

| Metric/family | NF4 interval | M3 interval |
|---|---|---|
| strict_json | [35.81, 48.97] | [98.23, 100.00] |
| has_both_keys | [95.27, 99.27] | [98.23, 100.00] |
| state_ok | [1.60, 6.63] | [57.68, 70.45] |
| answer_ok | [4.68, 11.85] | [57.68, 70.45] |
| both_ok | [0.48, 4.06] | [57.68, 70.45] |
| memory | [0.00, 13.32] | [86.68, 100.00] |
| tools | [0.00, 25.88] | [74.12, 100.00] |
| self | [0.00, 20.39] | [79.61, 100.00] |
| physics | [1.98, 22.65] | [68.51, 94.30] |
| spatial | [0.52, 14.92] | [50.84, 80.87] |
| spatial_tamil | [0.00, 10.43] | [32.50, 64.78] |
| counterfactual | [0.00, 10.43] | [27.24, 59.19] |
| program | [0.00, 10.15] | [14.60, 43.12] |
| total | [0.48, 4.06] | [57.68, 70.45] |

### Added M2 source counts

| Source | Stage A | Stage B |
|---|---:|---:|
| deterministic_generator | 1079 | 162 |
| deterministic_knowledge_graph | 1200 | 215 |
| deterministic_python_verifier | 1200 | 184 |
| gsm8k_train | 1600 | 230 |
| original_deterministic | 647 | 95 |
| qscd_correction | 0 | 279 |
| ultrachat_train | 1800 | 272 |
| verified_local_teacher | 216 | 42 |
| Total | 7742 | 1479 |

### Additional reference checks

| Reference | Primary source | Why cited |
|---|---|---|
| Li, Guo and Andreas (2025) | https://proceedings.mlr.press/v267/li25r.html | State tracking via permutation composition and relationship of learned mechanisms to generalization. |
| Wu et al. (2024), ReFT | https://arxiv.org/abs/2404.03592 | Representation interventions on frozen language models, distinguished from weight adapters. |
| Petty, Merrill and Sabharwal (2026) | https://arxiv.org/abs/2611.03094 | Hierarchy/benchmark for state-tracking difficulty. No transferred numerical score claimed. |

No new training or model inference. No human-verified grounding scores, official FACTS score, or public archive/license verification.
## Publication revision: move length, disclosure, and availability

- Two-sided exact Fisher tests applied to the M3 joint-correct vs incorrect counts across disjoint move-length groups; descriptive and unadjusted. Pooled p=0.000004344362298164976; English p=0.003077493511308862; Tamil p=0.0012682808156039282. Wilson intervals for both models and all groups: generated/move_length_statistics.csv. All counts unchanged. These tests assume independent items, do not control for correlated family/template/item differences, and the language and pooled tests share observations.
- M3 spatial 26/29 vs 13/38 in abstract and conclusion. Table 8 discussion notes the GSM8K recorded thinking flag and nominal 768-token cap as a plausible truncation explanation, not confirmed execution mode.
- No grounding scores, report or appendix in the publication; document grounding is not evaluated in the case study.
- Complete executed M3 notebook absent from the supplied evidence archive (only M2 and earlier exports). Cannot claim notebook execution or release. No weights inspected. Two local M3 teacher identities recorded in research dossier, generation attribution not independently verified.
- Author explicitly approved MIT for original code and CC BY 4.0 for original synthetic evaluation data. The full training pool is withheld; upstream licenses audited separately in THIRD_PARTY_LICENSES.md. No blanket license on upstream benchmark materials or manuscript.
- Public-data projection includes 213 synthetic items with full recorded model responses, 1,200 paired multiple-choice predictions, 200 GSM8K numeric predictions, 2,756 external correctness records. Direct identifiers are item IDs; upstream prompt text omitted outside original synthetic data. Credential-pattern screening found no matches; this is not a guarantee of every possible secret. scripts/verify_public.py independently recomputes state fields, Fisher, Wilson, paired statistics, GSM8K and external counts. Prompt overlap, training counts and tensor/configuration claims still depend on private source files.
- No new training or inference. Original raw evidence remains private.
