# Publication Verification Report — AXIOUM M3 (v1.0.0)

**Date:** 24 December 2026  
**Final PDF:** `paper/AXIOUM_M3_Representation_Before_Reasoning.pdf`  
**LaTeX Source:** `paper/main.tex`  
**Compiler:** MiKTeX-pdfTeX 4.27 (MiKTeX 26.5), 3 passes, `--disable-installer -interaction=nonstopmode -halt-on-error` (no `latexmk`).

## 1. Compilation Results
- Pass 1, 2, 3 exit codes: `0`, `0`, `0`.
- Total pages: **16**
- File size: **537,688 bytes**
- Undefined citations: **0**
- Unresolved cross-references: **0**
- Overfull boxes: **0**
- Errors: **0**
- Non-blocking warnings: `pdfTeX warning (ext4): destination with the same identifier` from `hyperref` + `float` `[H]` (cosmetic anchor warning only; all links/numbers render accurately).

## 2. PDF Metadata & Searchable Text
- Title: `Targeted Gains, Limited Transfer: A 2% Adapter on a Frozen 4-bit Language Model`
- Author: `T. Naveen Raghavan`
- Subject: `AXIOUM M3 Technical Preprint (v1.0.0)`
- Keywords: `parameter-efficient fine-tuning, LoRA, rsLoRA, QLoRA, NF4, Qwen3-1.7B, structured-state reasoning, grounding, FACTS Grounding, BBH, MuSR, AXIOUM M3`
- PDF version: `1.5`
- Searchable extracted characters (PyMuPDF 2.3 / 1.28.7): **47,437 characters** across all 16 pages.

## 3. Visual Inspection Checklist (Every Page Inspected)
All 16 pages were rendered at 130 DPI via PyMuPDF and visually inspected (initial 17-page build had a 3-line orphan on page 12; tightened closing statements so `AI-use disclosure`, `Author biography`, and `Author sign-off and license` fit cleanly on page 11, then re-verified pages 11 and 12 of the final 16-page build):

| Check | Status |
|---|---|
| Title & author information (p. 1) | Passed |
| Abstract & Introduction (p. 1) | Passed |
| Related work, equations, parameter accounting (pp. 2–3) | Passed |
| Lineage diagram (Fig. 1) & training summary table (Table 1) (pp. 3–4) | Passed |
| Data, overlap check, evaluation protocol (pp. 4–5) | Passed |
| Benchmark tables (Tables 2–10) (pp. 6–9) | Passed |
| Historical FP32 / M2 recovery & FACTS Grounding pilot (pp. 8–9) | Passed |
| Failure analysis, artifacts, reproducibility table (Table 11) (p. 10) | Passed |
| Limitations, Conclusion, AI-use disclosure, Author biography, Author sign-off & CC BY 4.0 license (p. 11) | Passed — orphan page eliminated |
| References `[1]`–`[29]` (pp. 12–13) | Passed |
| Appendix A paired tables (Tables 12–15) (p. 14) | Passed |
| Appendix B data composition & held-out example (Table 16) (p. 15) | Passed |
| Family accuracy figure (Fig. 2, `generated/family.pdf`) & Appendix C historical M2 table (Table 17) (p. 16) | Passed |
| Page margins, typography, page breaks | Passed |

## 4. Remaining Limitations / Notes
- `AXIOUM_M3_Representation_Before_Reasoning.pdf` and `paper/main.tex` match exactly (freshly compiled from `paper/main.tex`).
- Research is frozen: no additional training, weight changes, or new benchmark runs were performed.
- No DOI or arXiv identifier exists yet; none are fabricated in the manuscript.
