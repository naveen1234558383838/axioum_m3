# Author review checklist

## Confirmed decisions
- Author: T. Naveen Raghavan. About: 17-year-old independent AI researcher.
- Target repository: dedicated public axioum-m3 (creation and population must be verified before linking as live).
- Original analysis scripts: MIT.
- Original synthetic held-out data and author-owned annotations: CC BY 4.0.
- Disclosure: author drafted study; ChatGPT assisted with analysis, scripting, editing, typesetting; Claude review.
- No full training text, weights or unofficial grounding judgments in public release.

## Final review before submitting a preprint
- Read entire PDF, especially abstract, Tables 3–8, conclusion, limitations, disclosure and availability. Verify the title, name and affiliation are correct.
- Confirm all 213 original state prompts/targets may be released under the stated license; verify no private details or third-party copied content were included in these records. The source labels say axioum_original; automated credential-pattern scan is not a full legal/privacy review.
- Confirm M3 selection, warm-start lineage, recipe description and recorded local teacher identities from the available training notes. Exact execution code/tensors not available. Do not assert replication.
- Confirm that the AI-use disclosure reflects actual involvement, and that the author takes responsibility for the claims and interpretation.
- Confirm the GitHub repository is public, inspect the committed file list, verify code/data license scopes and source licenses, run `python scripts/verify_public.py`, and record the commit SHA or tagged version. Update the manuscript availability paragraph with the verified repository URL.
- Decide the preprint manuscript's own license when depositing (separate from code and data). Review the chosen preprint venue's submission policies, including authorship, AI disclosure, and any endorsement requirements.
- If a full training-data release is later desired: reconstruct per-row upstream source and original notices, confirm teacher output provenance and restrictions, verify all source revisions, apply applicable attribution/share-alike conditions, and conduct secret/privacy review. Do not just add MIT to the entire file.
- If the executed M3 notebook is recovered: remove credentials, embedded private paths/identifiers and unnecessary output; scan all cells and metadata; publish only if the notebook really produced this run.
- No model weights available from this evidence bundle. If later publishing adapter weights independently, check inherited M2 provenance and model license obligations, verify hash and configuration, and do not copy third-party base weights unnecessarily.
