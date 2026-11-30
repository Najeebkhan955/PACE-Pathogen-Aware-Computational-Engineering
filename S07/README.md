# S07 — Multi-task species pooling and cross-pathogen evidence

## Research overview

S07 brings together multi-task MIC modeling, species-associated endpoint analysis, and measured cross-pathogen activity evidence. The collection shows how peptide-level activity records are organized across multiple bacterial targets and how pooled and separate endpoint strategies are evaluated within the PACE framework.

## Contents and analytical role

- **Masked multi-task predictions:** peptide-level predictions generated from the multi-endpoint learning framework.
- **Robust multi-task outputs:** complementary prediction records from the specified robust modeling configuration.
- **Species-associated MIC tables:** curated endpoint-level observations and model scorecards.
- **Pooled-versus-separate comparisons:** out-of-fold records and metrics comparing alternative endpoint structures.
- **Sequence-held-out folds:** peptide-level fold assignments supporting grouped evaluation.
- **Paired MIC observations:** matched records enabling direct cross-pathogen comparisons.
- **Measured spectrum summaries:** sequence-level summaries of measured pathogen-coverage patterns.
- **Pairwise effects:** numerical comparisons of measured activity across target groups.

The workbook provides an integrated view of multi-task modeling and measured activity coverage. CSV files retain sequence-level records, model predictions, paired measurements, and summary statistics for deeper analysis.

## Recommended use

Use S07 for questions about cross-target activity patterns and multi-task model behavior. Identify the exact endpoint grouping for every comparison and distinguish measured source-peptide observations from predictions for newly designed candidates.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| masked_multitask_predictions.csv | 8778 | pace_phase5_analysis/masked_multitask_predictions.csv | `6e81bae5688a46b3909ad439c5f94d9a6b46723ce64c1b4584ec58c993055ace` |
| masked_multitask_robust_predictions.csv | 8778 | pace_phase5_analysis/masked_multitask_robust_predictions.csv | `c0040cabd4b5db4ea4af616945b3df3544a2a1514ad05546f67810ebcff9443f` |
| Existing_Phase5_Multitask_Paired_Bootstrap_Sensitivity.csv | 6 | pace_phase13b_scientific_closure/Existing_Phase5_Multitask_Paired_Bootstrap_Sensitivity.csv | `9078721a8f98fb2810594176a82cb01e061f8ea74b82652e00eb1e50f13c2ce4` |
| Phase14A_species_pooled_vs_separate_OOF.csv | 1272 | pace_phase14a_analysis/Phase14A_species_pooled_vs_separate_OOF.csv | `d9d1c8c215433467ed7342847484cd99c1513c9d38f0d7b4aca496842f45b4db` |
| Phase14A_species_models_scorecard.csv | 18 | pace_phase14a_analysis/Phase14A_species_models_scorecard.csv | `6d9de3448193f0562cfa17fa8dcd420f4101f6279e4626e1ed94d891e3868a4f` |
| Phase14A_species_models_sequence_bootstrap.csv | 12 | pace_phase14a_analysis/Phase14A_species_models_sequence_bootstrap.csv | `a55502e60d023869424bb63d7691942fa24fdf3be437cba0f146e6a6d6affdda` |
| Phase14A_species_level_curated_MIC.csv | 1272 | pace_phase14a_analysis/Phase14A_species_level_curated_MIC.csv | `41b98b4676d433b7e717e208696e3fc9752bd2ec3a65d3a0197a888671461c36` |
| Phase14A_peptide_heldout_folds.csv | 10 | pace_phase14a_analysis/Phase14A_peptide_heldout_folds.csv | `da815128f5894d52aab25e7b3e332414cef615d9c2e37a64cf27881226564f07` |
| Phase14A_species_paired_MIC_records.csv | 586 | pace_phase14a_analysis/Phase14A_species_paired_MIC_records.csv | `1953335af3bbd464703d51223ac58c504690b69e7959a2017971ef1643a4e135` |
| Phase14A_paired_source_restricted_sensitivity.csv | 6 | pace_phase14a_analysis/Phase14A_paired_source_restricted_sensitivity.csv | `d3cb974634e9bf1a573018c6533dba9f1e9f8646a5354e155756093724955a88` |
| Phase14A_cross_pathogen_measured_pairwise_effects.csv | 15 | pace_phase14a_analysis/Phase14A_cross_pathogen_measured_pairwise_effects.csv | `aa68000daf44da48f00624ae7cff2d0fd9300fbad1a83a7d6fa8f172dda2f8bd` |
| Phase14A_measured_spectrum_summary.csv | 6 | pace_phase14a_analysis/Phase14A_measured_spectrum_summary.csv | `814def992c44ef0f3dfaf025751212013aa8e91017cf0e29de2a0d5b1da2c992` |
| Phase14A_sequence_level_measured_spectrum.csv | 4477 | pace_phase14a_analysis/Phase14A_sequence_level_measured_spectrum.csv | `1b4b96153fa235b270b5dbc4f182667bf414e782514b80208f324f1febe496b0` |
| Phase14A_source_matched_peptide_level_records.csv | 374 | pace_phase14a_analysis/Phase14A_source_matched_peptide_level_records.csv | `2dfc69a102e5ebd301cde0264fbea22a571584b03e33cee35544c1674d7f6a63` |
| S07_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `cad72b06c6de6e5ddb4202ddaf93f03b63827c028282ce0714c48cf9d69d1baa` |
