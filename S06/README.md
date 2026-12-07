# S06 — Protein language models and QMAP transfer

## Research overview

S06 contains the representation-learning and external quantitative-model benchmarking program for PACE. It compares the core 90-descriptor sequence representation with composition–length features, ESM-2 protein-language-model representations, hybrid feature strategies, and QMAP-based quantitative prediction outputs.

## Contents and analytical role

- **Descriptor benchmark:** independently recalculated split metrics and group-level performance summaries for the PACE feature framework.
- **ESM-2 evaluation:** prediction outputs and metrics from protein-language-model sequence representations.
- **Hybrid representation analysis:** comparative records combining sequence-derived descriptors and pretrained representations.
- **Composition–length benchmark:** reference results based on sequence composition and peptide length.
- **QMAP quantitative benchmark:** peptide-level MIC prediction outputs, split-level metrics, and experimental activity-discrimination summaries.
- **Paired comparisons:** split-wise differences and grouped summaries for model benchmarking.
- **Archive manifest:** metadata identifying the associated result archive and its packaged contents.

The workbook offers a compact comparison of the evaluated representation families. Detailed CSV files preserve split-level metrics and predictions, while archived results provide the broader numerical outputs associated with the benchmark.

## Archived feature-matrix reproduction

The split Phase 8 archive has been reconstructed and its SHA-256 verified. Its all_embeddings_and_features.npz contains 12,979 ordered sequences, a 12,979 × 90 float32 PACE matrix (X90), and a 12,979 × 320 float32 ESM-2 matrix. The embedded pace_original_features.py SHA-256 matches the S06 manifest. The archived and current PACE feature-engine bodies and feature-name ordering are identical.

A full regeneration from the 12,979 archived sequences reproduced all 1,168,110 X90 cells exactly after casting regenerated values to the archive's float32 storage dtype. The raw float64-versus-float32 comparison has a maximum relative difference of 5.9139 × 10⁻⁸, consistent with storage precision. The ESM-2 embeddings were inventoried but not independently regenerated in the feature-matrix audit. The Phase 8 reproduction notebook now pins the archived Hugging Face model revision, hard-fails on any mismatch in the eight archived source-file SHA-256 checksums and the embedded feature-engine checksum, and records SHA-256 hashes for the generated float32 arrays. These controls improve replayability but do not themselves constitute an independent embedding regeneration; that remains a separate verification milestone. See [the full feature-matrix audit](../docs/17_FEATURE_MATRIX_ARCHIVE_REPRODUCIBILITY_AUDIT.md) and [the Phase 8 reproduction notebook](../code/notebooks/PACE_Phase8_ESM2_Independent_Benchmark.ipynb).

## Recommended use

Use benchmark-specific cohort and metric definitions when comparing representation families. Keep the PACE 90-descriptor sequence-search model distinct from ESM-2, hybrid, and QMAP comparator evaluations.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| independently_recalculated_split_metrics.csv | 30 | pace_phase11b_verified/independently_recalculated_split_metrics.csv | `d05af69c9b0bab3f2e157394e57c31d84cdf7c87e92257dbb634516d5bfb90a5` |
| verified_group_means.csv | 6 | pace_phase11b_verified/verified_group_means.csv | `d0d52f7b819ac23569ac796c1d11ad9f02b17d76eb6aa7262bbb2a5b9cad3df3` |
| paired_five_split_differences.csv | 15 | pace_phase11b_verified/paired_five_split_differences.csv | `8814a7767d3435e10ba20381f5748003e540a269c0143bfaceeb62c52c5a2e00` |
| QMAP_experimental_MIC_binarized_OOF.csv | 3610 | pace_phase12b_analysis/QMAP_experimental_MIC_binarized_OOF.csv | `af6b911f5c144d5f2fec6d3648a1283e87bc09d8b4b74dc4182e41fceb7d4967` |
| QMAP_experimental_activity_discrimination_metrics.csv | 12 | pace_phase12b_analysis/QMAP_experimental_activity_discrimination_metrics.csv | `5022c8bddb21a845e3aa769521973e94e20cd5728ceae632a31639688d612fd0` |
| QMAP_five_split_paired_differences.csv | 5 | pace_phase12b_analysis/QMAP_five_split_paired_differences.csv | `51dce015bc2bd39a107526611edeedbe12d7ffbfbfa06cb67269ed9c0d230e4b` |
| PACE_Phase8_ESM2_results.zip |  | PACE_Phase8_ESM2_results.zip | `9daf9f932a07ec46121e9e65508c11d68874ceae5d771ec8dd7a3961342edeea` |
| qmap_oof_predictions.csv | 14282 | PACE_Phase11B_QMAP_Results.zip::qmap_oof_predictions.csv | `e6f138f05a1335ca36ea00469a2e3c158c50656032148a3b5c8f852f40497c81` |
| qmap_split_metrics.csv | 30 | PACE_Phase11B_QMAP_Results.zip::qmap_split_metrics.csv | `4d09d89efa776ff2898381dbd8a7e27d5cac4d67bbe60f152c15e10fb448fcb2` |
| manifest.json |  | PACE_Phase8_ESM2_results.zip::manifest.json | `5b19ced319511979f2642cacdc171d8afa8babaef41a8696ef97a7e27adec681` |
| S06_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `4ae54bafda770ee9f8a693ef263881519e2b71b6158675cc1462155d197b43ea` |
