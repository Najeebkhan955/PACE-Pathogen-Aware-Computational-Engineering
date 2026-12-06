# Phase14C package-manifest audit

## Scope and preservation

The original package manifest at `S12/DATA/Phase14C_output_manifest.json` is preserved unchanged because it is part of the original S12 supplementary record. This companion audit checks each of its 19 expected package entries against the current public repository manifest by basename, byte count, and SHA-256. It does not reconstruct, regenerate, or fabricate any Phase14C output.

## Verification result

**15 of 19 entries are present in the repository and match the original manifest's expected byte count and SHA-256 exactly. Four entries are not present in the current tracked repository.**

| Manifest entry | Repository location | Result |
|---|---|---|
| `Phase14C_Figure_AD_heatmap.png` | `S08/DATA/Phase14C_Figure_AD_heatmap.png` | Verified |
| `Phase14C_Figure_original_vs_refit.png` | `S08/DATA/Phase14C_Figure_original_vs_refit.png` | Verified |
| `Phase14C_all7_aligned_out_of_fold_residuals.csv` | `S05/DATA/Phase14C_all7_aligned_out_of_fold_residuals.csv` | Verified |
| `Phase14C_all7_endpoint_applicability_domain.csv` | `S08/DATA/Phase14C_all7_endpoint_applicability_domain.csv` | Verified |
| `Phase14C_heldout_residual_quantiles.csv` | `S05/DATA/Phase14C_heldout_residual_quantiles.csv` | Verified |
| `Phase14C_independent_verification.json` | `S12/DATA/Phase14C_independent_verification.json` | Verified |
| `Phase14C_original_leads_rank_and_filter_stress.csv` | `S08/DATA/Phase14C_original_leads_rank_and_filter_stress.csv` | Verified |
| `Phase14C_original_leads_uncertainty_envelope.csv` | `S08/DATA/Phase14C_original_leads_uncertainty_envelope.csv` | Verified |
| `Phase14C_original_vs_reconstructed_model_predictions.csv` | `S08/DATA/Phase14C_original_vs_reconstructed_model_predictions.csv` | Verified |
| `Phase14C_reproducibility_run_log.txt` | `S12/DATA/Phase14C_reproducibility_run_log.txt` | Verified |
| `original_PACE_90D_features_readonly_copy.py` | `S12/DATA/original_PACE_90D_features_readonly_copy.py` | Verified |
| `phase14c_export_aligned_residuals.py` | `S12/DATA/phase14c_export_aligned_residuals.py` | Verified |
| `phase14c_independent_verifier.py` | `S12/DATA/phase14c_independent_verifier.py` | Verified |
| `phase14c_make_figures.py` | `S12/DATA/phase14c_make_figures.py` | Verified |
| `phase14c_reproduce_audit.py` | `S12/DATA/phase14c_reproduce_audit.py` | Verified |

## Four unresolved manifest entries

The following entries are listed in the preserved Phase14C output manifest but were not found by basename anywhere in the current tracked repository:

1. `PACE_Phase14C_Original_Leads_AD_Uncertainty_and_GA_Reproducibility_Report.md`
2. `Phase14C_integrity_and_summary.json`
3. `Phase14C_seven_original_input_sha256.csv`
4. `README_Phase14C_Package.md`

The expected paths `S12/DATA/<filename>` were checked across all 17 branches returned by the repository branch search. Exact-filename commit searches returned no matching commits. The repository connector available for this audit does not expose tag/release enumeration, and direct GitHub tag/release pages could not be inspected through the web interface; therefore, this report does **not** claim an exhaustive tag/release search or that the four files never existed outside the inspected branch paths.

## Interpretation and action

- The 15 located files match their original manifest byte counts and SHA-256 values; they are not altered or copied.
- The four absent resources remain explicitly unresolved. No substitute content has been created.
- The original `S12/DATA/Phase14C_output_manifest.json` and all S12 supplementary materials remain unchanged.
- If the four original package files are recovered from the original execution workspace or an archived release, they can be added with their original bytes and hashes. Until then, the original manifest should be read as an expected package inventory, not as proof that all 19 resources are currently deposited in this repository.
