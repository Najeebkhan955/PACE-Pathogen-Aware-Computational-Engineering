# S03 — Measured potency and weak-activity negative controls

## Research overview

S03 focuses on experimentally measured peptide–pathogen activity and the construction of quantitative activity-control cohorts. It provides a direct evidence layer for interpreting how sequence-based AMP recognition relates to measured antimicrobial potency, with complementary comparisons based on sequence composition and length.

## Contents and analytical role

- **Measured activity-control cohort:** peptide–pathogen observations with defined MIC-based activity categories.
- **Sequence-grouped predictions:** out-of-fold prediction records organized for sequence-aware evaluation.
- **Grouped cross-validation metrics:** performance summaries for specified measured-activity classification tasks.
- **Species-matched comparisons:** paired observations and summary metrics for controlled target comparisons.
- **Threshold sensitivity:** tables documenting activity thresholds used in the control analyses.
- **Classifier–MIC overlap:** cross-tabulations and metrics connecting AMP annotation outputs with measured MIC categories.

The workbook organizes key comparisons into readable scientific tables. CSV files retain individual observations, grouped predictions, pairwise comparisons, and metric calculations for further inspection.

## Recommended use

Use S03 when interpreting classifier behavior against experimentally measured activity. Keep the pathogen endpoint and MIC threshold attached to each result, and use sequence-grouped records when examining performance at peptide level.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| measured_ESKAPE_activity_control_cohort.csv | 2186 | pace_phase12b_analysis/measured_ESKAPE_activity_control_cohort.csv | `6dc1b5680bfef68fc471e1137eb77b3bd5e03dda23d129be2060df291bb56206` |
| measured_ESKAPE_sequence_grouped_OOF_predictions.csv | 2186 | pace_phase12b_analysis/measured_ESKAPE_sequence_grouped_OOF_predictions.csv | `63f9084864c1b232918c40c2e46ce17107cc373c802208ef43b58aa8de893670` |
| measured_ESKAPE_grouped_CV_metrics.csv | 36 | pace_phase12b_analysis/measured_ESKAPE_grouped_CV_metrics.csv | `40e8b034c95a06943406737886f2b579fd63132e5f92daa592934696b8b5ba71` |
| experimental_species_composition_matched_pairs.csv | 563 | pace_phase12b_analysis/experimental_species_composition_matched_pairs.csv | `5556988e697c22e56ffcdd0b3c2d204303a860c231ce71b6482a1bd48d73a773` |
| experimental_species_matched_metrics.csv | 3 | pace_phase12b_analysis/experimental_species_matched_metrics.csv | `dd4bc0529a4c342eb2d4edfd3e6b23551a570be58887dded8756ac57b996a1c6` |
| independent_sequence_cluster_bootstrap.csv | 3 | pace_phase12b_analysis/independent_sequence_cluster_bootstrap.csv | `b3e9fe811845fbdc059457e13ae2071dbb77252b239230c4202ae3bb24fc3fb1` |
| posthoc_threshold_sensitivity.csv | 4 | pace_phase12b_analysis/posthoc_threshold_sensitivity.csv | `798fbf4e3618241cd1b9bbfc7ea437ba905c25d1477c9373a79f4f2b03255330` |
| direct_AMP_classifier_measuredMIC_overlap.csv | 167 | pace_phase12b_analysis/direct_AMP_classifier_measuredMIC_overlap.csv | `38ace7ba657682134bda0d01d097bda1e0e11c2a64580038f2f390810e25e740` |
| direct_AMP_classifier_measuredMIC_overlap_metrics.csv | 12 | pace_phase12b_analysis/direct_AMP_classifier_measuredMIC_overlap_metrics.csv | `bbece35ffcfe18b64cf9ca0f3cb15c87042a31c517d6421d3bf5428aabed30a4` |
| S03_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `15b6ec8bc8e1cfc5e3258dbb7986e9016278ccee8a6fcac277c9996431774787` |
