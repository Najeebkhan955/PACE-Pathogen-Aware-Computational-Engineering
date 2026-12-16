# PACE archived feature-matrix reproduction audit

## Result

**The archived 90-descriptor feature matrix was reproduced exactly after restoring its archived storage dtype (float32).** The audit was performed against the original S06 archive, not against a proxy dataset or a newly generated sample.

## Archived source and integrity

- Archive: reconstructed as `PACE_Phase8_ESM2_results.zip` from the nine tracked parts `S06/DATA/PACE_Phase8_ESM2_results.zip.part001` through `.part009` (the standalone ZIP is not tracked)
- Archive size: 18,662,769 bytes
- Reconstructed archive SHA-256: 9daf9f932a07ec46121e9e65508c11d68874ceae5d771ec8dd7a3961342edeea
- ZIP integrity: passed
- Archive members: 7
- Embedded feature source: pace_original_features.py
- Embedded feature-source SHA-256: bbab620e5593d98e0bfc66c2e54129ca0e040a67321d08e7d679dc19bcd38200
- S06 manifest input_feature_sha256: exact match to the embedded source

The archived source module is also preserved at S12/DATA/pace_original_features.py. Its functional code body is identical to code/original_PACE/features.py after the module import/docstring header. The ordered feature-name lists match exactly and contain 90 descriptors (28 global + 20 AAC + 42 CTD). The archived module's inherited docstring says “PACE-70 feature set”; that header is a stale label and does not describe the implemented or archived matrix dimension.

## Archived matrix contents

The archive's all_embeddings_and_features.npz contains:

| Array | Shape | Stored dtype |
|---|---:|---|
| sequences | 12,979 | Unicode strings |
| X90 | 12,979 × 90 | float32 |
| ESM2_320D | 12,979 × 320 | float32 |

All 12,979 sequences were recovered from the archive. They are canonical amino-acid sequences, with lengths from 5 to 60 residues.

## Numerical regeneration

The audit regenerated all 12,979 × 90 feature values from the archived sequence array using both the archived feature module and the current canonical feature module.

| Check | Result |
|---|---:|
| Archived/current feature-code body | Identical |
| Ordered feature names | Identical |
| Deterministic 5-sequence smoke panel | Exact match |
| Full archived matrix rows | 12,979 |
| Full archived matrix columns | 90 |
| Full matrix cells | 1,168,110 |
| Exact match after casting regenerated values to archived float32 dtype | **Yes** |
| Relative/absolute tolerance check (rtol 1e-6, atol 1e-7) | Passed |
| Noncanonical or invalid sequence count | 0 |

A direct comparison of the archive's float32 values with regenerated float64 values is not bitwise equal because it compares different storage precisions. The largest raw absolute difference is 0.0300449657 in amphipathicity_ratio, where the values are approximately 807,853; its maximum relative difference is only 5.9139 × 10⁻⁸. After casting the regenerated matrix to float32, all 1,168,110 cells match the archived matrix exactly. The small raw absolute difference is therefore float32 storage quantization, not a feature-definition or sequence-order discrepancy.

## Scope and interpretation

This audit establishes numerical reproduction of the archived X90 feature matrix from the archived sequence order and the archived/current feature-engine code. It does not independently regenerate the ESM-2 320-dimensional embeddings, retrain downstream classifiers, or rerun the upstream dataset curation from live source repositories.

The workflow produces a machine-readable JSON audit and a ZIP-member inventory as a GitHub Actions artifact named pace-feature-matrix-archive-audit. The generating audit script is code/audit_feature_matrix_archive.py; it reconstructs and verifies the split archive in an ephemeral CI workspace and does not alter the tracked archive parts or scientific result files.

## Reproducibility maintenance

For future environment-level replay, record and pin the Python, NumPy, and Biopython versions used for feature generation alongside the existing model and source manifests. Keep the archived float32 storage dtype explicit when comparing saved matrices with regenerated floating-point arrays.
