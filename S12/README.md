# S12 — Data availability and reproducible code

## Research overview

S12 is the computational methods, analysis-code, and research-record collection for PACE. It preserves phase-specific analysis scripts, independent verification utilities, numerical manifests, reproducibility logs, and supporting code packages that accompany the main PACE pipeline.

## Contents and analytical role

- **Phase-specific analysis scripts:** programs for benchmark reconstruction, comparative rescoring, residual export, figure generation, and numerical summaries.
- **Independent verification tools:** scripts and machine-readable records used to check selected analytical outputs.
- **Model and feature references:** archived feature-generation code and model-related metadata.
- **Reproducibility records:** run logs, output manifests, source fingerprints, and verification summaries.
- **Colab and notebook resources:** interactive research materials for selected classification and optimization analyses.
- **Packaged code archives:** compressed collections of computational resources associated with documented research phases.
- **Supplementary workbook:** a navigable index of S12 computational materials.

S12 complements code/original_PACE, which contains the primary PACE workflow, and code/analysis, which organizes canonical working copies of phase-specific scripts. The S12 folder retains the supplementary research record and its associated file-level provenance.

## Feature-engine provenance and dimensionality

The archived feature-engine implementation in `DATA/pace_original_features.py` contains **90 descriptors**: 28 global sequence descriptors, 20 amino-acid-composition features, and 42 composition/transition descriptors across seven CTD attributes (28 + 20 + 42 = 90). Its inherited module docstring says “PACE-70 feature set”; that header is inconsistent with the implemented feature list and the 90-dimensional arrays used by the Phase 14C workflow. The source file is preserved unchanged for provenance. The accompanying `original_PACE_90D_features_readonly_copy.py` is byte-identical to this archived feature-engine file, so the two paths are provenance copies rather than separate implementations.

## Verification scope

The Phase 14C independent-verification record reports arithmetic and exported-table checks for 20 original leads across seven endpoints (140 prediction comparisons), recalculation of mean and worst-target MIC summaries, pairwise sequence-similarity checks, applicability-domain threshold checks, and matching hashes for seven original input files. These checks support consistency of the archived numerical outputs; they do not establish prospective prediction coverage, experimental antimicrobial activity, or clinical efficacy. The accompanying stress-test frequencies are scenario-based sensitivity summaries, not calibrated probabilities for future outcomes.

## Recommended use

Start with the S12 workbook and relevant phase report, then follow the listed script and data references. Use the primary pipeline guide for the ordered PACE workflow and repository integrity utilities to verify packaged files. Preserve archived source copies when updating canonical working scripts, and record any new execution environment, inputs, and output hashes.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| phase14c_independent_verifier.py |  | pace_phase14c_analysis/phase14c_independent_verifier.py | `e24bd25224951d5f753cc8fe9b9513cbf085fd396408fc9970551c58e38bd6fa` |
| phase14c_export_aligned_residuals.py |  | pace_phase14c_analysis/phase14c_export_aligned_residuals.py | `6f958918b3891fb4caa0245edc99b2ef4699030b59023d519efa79fb97e9dc2d` |
| phase14c_reproduce_audit.py |  | pace_phase14c_analysis/phase14c_reproduce_audit.py | `a6c1a67850f6c05577273a65665817b732d0be7b4ba1d34146d3c66ea4b2c0a3` |
| phase14c_make_figures.py |  | pace_phase14c_analysis/phase14c_make_figures.py | `1e2699f5d31dec9eed7c24c5079eb84ddcbdc978c5bff0ca838e986928ac104b` |
| Phase14C_output_manifest.json |  | pace_phase14c_analysis/Phase14C_output_manifest.json | `c581dd4f62d182eeb55909ff899d0f0d0aecc3bb5abbee13695c3e9ee01d45b5` |
| Phase14C_independent_verification.json |  | pace_phase14c_analysis/Phase14C_independent_verification.json | `d3d2b0b2fa3cb482262b00fdc0a46e8f6b03ef20eb4ad4ce2e37b43f1721697c` |
| verify_phase14b.py |  | pace_phase14b_verified/verify_phase14b.py | `44f7faa3286e231016a092c0971911f85be4723609894b01217194a903bea9bc` |
| PACE_Phase11E5_Independent_Audit_and_Phase11F_Comparative_Report.md |  | pace_phase11f_analysis/PACE_Phase11E5_Independent_Audit_and_Phase11F_Comparative_Report.md | `da4e484c8cff2db430f9b24b2699a68c669a824be1c563954e01403cc32f5a24` |
| Phase14C_reproducibility_run_log.txt |  | pace_phase14c_analysis/Phase14C_reproducibility_run_log.txt | `a5a42f97fe79977bc064fdf16dfc6feff13da0466ebdd8c55919f0de1a8c544d` |
| PACE_reproducibility_code.zip |  | PACE_reproducibility_code.zip | `8a72718087b551b968ed0c85652ae40dda029ae61a5dc7c7cbff87184eceace7` |
| PACE_Phase14B_AMPScanner_Independent_Colab.ipynb |  | PACE_Phase14B_AMPScanner_Independent_Colab.ipynb | `32a695afeea58b0a0dae75746212ded39b9738ffe075790d1e106c5f9d63df90` |
| PACE_Phase10B_Controlled_Colab_and_Audit.zip |  | PACE_Phase10B_Controlled_Colab_and_Audit.zip | `e81ce77dd59001ef747561f8236243bdf6fb9a4b962551f27ffefc479bb1fcb6` |
| pace_original_features.py |  | PACE_Phase8_ESM2_results.zip::pace_original_features.py | `bbab620e5593d98e0bfc66c2e54129ca0e040a67321d08e7d679dc19bcd38200` |
| manifest.json |  | PACE_Phase8_ESM2_results.zip::manifest.json | `5b19ced319511979f2642cacdc171d8afa8babaef41a8696ef97a7e27adec681` |
| phase11_descriptive_benchmark.py |  | PACE_Phase11_Analysis_Only_Package.zip::phase11_descriptive_benchmark.py | `a435a8a2cb8f7a393e19e5ac9a26076681342bf0f0e2d4ce183913fb90335d95` |
| phase11_common_quantitative_rescoring.py |  | PACE_Phase11_Analysis_Only_Package.zip::phase11_common_quantitative_rescoring.py | `16c7dddce37675753ba8153b80428642c76eb9041f20c8013ed732f8e78d1325` |
| phase11_length_matched_archive_diagnostic.py |  | PACE_Phase11_Analysis_Only_Package.zip::phase11_length_matched_archive_diagnostic.py | `be11bdb8daae21a5df56066ea7f606d0127001d0b6c4781ed9266f1d45d65048` |
| phase15_build.py |  | phase15_build.py | `494bffd877edae650d5d6af9a59e1a10980bf86d78cca94af7b194b7e7bb953e` |
| original_PACE_90D_features_readonly_copy.py |  | pace_phase14c_analysis/original_PACE_90D_features_readonly_copy.py | `bbab620e5593d98e0bfc66c2e54129ca0e040a67321d08e7d679dc19bcd38200` |
| S12_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `85ffa6bd25e847a74c0cef1faa0e279bede5880524481461741944eaa19b9058` |
