# S04 — Six ESKAPE MIC regression models

## Research overview

S04 contains the quantitative antimicrobial-potency modeling results for the six ESKAPE-associated MIC endpoint groups used in PACE. It consolidates model predictions, out-of-fold evaluation records, quantitative performance summaries, and supporting analyses of MIC distributions and sequence-level prediction behavior.

## Contents and analytical role

- **Six endpoint-specific regressors:** quantitative prediction records for the named pathogen-associated MIC groups.
- **Out-of-fold predictions:** peptide–endpoint predictions generated under the documented evaluation procedures.
- **Nested and split-conformal records:** complementary evaluation tables for quantitative prediction and interval-oriented analyses.
- **Error-domain tables:** prediction residuals and descriptor-linked records used to characterize model behavior.
- **Pairwise statistics:** comparative summaries of endpoint-level activity patterns.
- **Modification sensitivity:** supporting counts and comparisons for peptide records with specified sequence or chemical modifications.
- **Model benchmark outputs:** quantitative predictions and metric summaries from the broader PACE benchmark collection.

The workbook provides a concise summary of the six-endpoint modeling framework. Detailed CSV records support endpoint-level comparisons, reanalysis, plotting, and integration with candidate-selection outputs in S08.

## Recommended use

Consult endpoint definitions in the source-provenance documentation before combining MIC records. Retain original units and transformation labels when reporting quantitative values, and identify whether each value is an experimental observation or a model prediction.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| extra_trees_out_of_fold.csv | 719 | pace_phase4_analysis/extra_trees_out_of_fold.csv | `3a82a69560a444e5e628f32aa55407d388b5fc6163e6f9269700c7ab58ed3fa9` |
| mic_all6_oof_preds.csv | 5935 | pace_phase5_analysis/mic_all6_oof_preds.csv | `d2c5feaee41050c7dc20baf5084d840d1189658d910c63dff2c0d506f535b7dd` |
| mic_all6_oof_error_domain.csv | 8778 | pace_phase5_analysis/mic_all6_oof_error_domain.csv | `3d38ee8739cc235bf91f245a8dc20f985ca54de48309f553d33678fdb532260e` |
| nested_oof_predictions.csv | 610 | pace_phase6_analysis/nested_oof_predictions.csv | `f415fef6de45dabbb73a1dec9d4affd9ae6bbf6e08eed92def21a58f974ca211` |
| split_conformal_mic_predictions.csv | 2133 | pace_phase6_analysis/split_conformal_mic_predictions.csv | `48e4849bc47149fee51ebbba63731b94804cb52ebd30d7246af3fdee8ca60c43` |
| grampa_pairwise_statistics.csv | 15 | pace_phase4_analysis/grampa_pairwise_statistics.csv | `b3a8aa76b9190be65e5ce85a12f09c38ed1edd8c4884a033387b25d6f5215dab` |
| modification_sensitivity_counts.csv | 6 | pace_phase4_analysis/modification_sensitivity_counts.csv | `d6ec5417755eaa66f35de32c594fabcb9b231b3ee1da8feec565eea834c79909` |
| quantitative_predictions.csv | 30147 | PACE_Phase8_ESM2_results.zip::quantitative_predictions.csv | `2169e8a3b203933ee302779a3803164f61e423b4ec7ebb20122f147eb84f813d` |
| quantitative_metrics.csv | 21 | PACE_Phase8_ESM2_results.zip::quantitative_metrics.csv | `85604320f9aa7c1379b4ec35ded0969d31c541dde4ad9c5f098c440012adad09` |
| S04_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `4ba6618c03290cf32733a75fad1c6e7a67d5f248a1eaf7f383fe0f9a73faeaf9` |
