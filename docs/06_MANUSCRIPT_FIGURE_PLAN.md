# PACE Manuscript Figure Plan

## Scope
This plan maps the current S01–S12 analysis outputs to a coherent manuscript figure sequence. It distinguishes existing repository artwork from newly prepared preliminary summary plots and from figures that still require source-level plotting. Predicted outputs are not experimental measurements.

## Proposed main-text sequence

| Figure | Proposed content | Primary source | Status / interpretation |
|---|---|---|---|
| Figure 1 | PACE end-to-end workflow: data curation, AMP classification, quantitative MIC and HC50 prediction, candidate generation, multi-objective selection, and computational characterization | S01–S08 documentation and workflow records | Conceptual schematic still to be drawn; ensure each stage matches implemented code |
| Figure 2 | AMP classification benchmark across PACE 90D, ESM-2, hybrid, and composition 21D representations; held-out and external ROC–AUC | S02/DATA/independently_recomputed_classification_metrics.csv | Preliminary summary plot prepared from the all-eligible matched subset (held-out n=1,328; external n=1,722); not a ROC curve |
| Figure 3 | Six pathogen-associated MIC regression endpoints using R² for PACE 90D, ESM-2, and hybrid representations; endpoint sample sizes | S04/DATA/quantitative_metrics.csv | Preliminary summary plot uses only the six pathogen-associated MIC endpoint groups. The source table also contains HC₅₀ rows, which are excluded from Figure 3; the summary file does not identify split details or uncertainty intervals, so neither is inferred |
| Figure 4 | HC50 model comparison using R² and MAE across five regression models | S05/DATA/hemolysis_all5_model_metrics.csv | Preliminary summary plot prepared; retain Ridge's negative R² to show the complete comparison |
| Figure 5 | Optimization trajectory and candidate-selection trade-offs | S08–S10 run histories and selection records | Requires source-level plot design; show objective definitions and seed/run scope |
| Figure 6 | Final 20-peptide computational profile: six pathogen-associated MIC estimates, HC50/selectivity estimates, sequence properties, and applicability-domain assessment | S08/DATA/Phase14C_original_leads_uncertainty_envelope.csv and related Phase14C files | Existing repository AD heatmap can support the AD panel; all potency/HC50 values must be labelled as model predictions |
| Figure 7 (optional) | Comparative peptide-library analysis across PACE, HydrAMP, and reconstructed AMPGAN v2 collections | S11 | Prefer supplementary placement unless the comparison is central to the manuscript |

## Recommended supplementary figures
- Figure S1: dataset and peptide curation overview (S01).
- Figure S2: classification diagnostics, subgroup/length-stratified evaluation, and calibration where supported (S02).
- Figure S3: quantitative MIC residual/error distributions by pathogen (S04).
- Figure S4: HC50 uncertainty and prediction diagnostics (S05).
- Figure S5: representation and feature-family benchmarks, including the verified 90-descriptor implementation (S06).
- Figure S6: species-aware versus pooled endpoint comparisons (S07).
- Figure S7: objective sensitivity/ablation results with explicit two-seed scope (S09).
- Figure S8: fixed-weight versus NSGA-II matched-run comparisons with multiplicity-adjusted inference (S10).
- Figure S9: comparative library length, diversity, novelty, and common-surrogate rescoring sensitivity (S11).

## Interpretation safeguards
1. Separate measured benchmark labels from predictions for newly designed sequences.
2. State evaluation split, cohort size, endpoint, transformed units, and validation protocol in every caption.
3. Do not call a metric-comparison bar/dot plot an ROC curve or calibration plot.
4. S09 results are based on two seeds; the novelty-hinge and charge-hinge terms had zero nonzero contributions in the audited sensitivity table.
5. For S10, report multiplicity-adjusted q-values; no comparison in the audited 14-test table had BH-FDR q<0.05.
6. S11 common-model rescoring is computational comparison, not independent experimental validation; describe AMPGAN v2 candidates as reconstructed.
7. The S08 applicability-domain figure supports distance-based domain screening, not predictive accuracy or experimental efficacy.

## Figure production status
The preliminary Figures 2–4 were generated in the ChatGPT working session as PNG files. They are not yet committed as binary assets in this repository. The existing repository figure inventory remains authoritative for committed artwork until the PNG assets are added through a binary-capable upload route.
