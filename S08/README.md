# S08 — PACE candidate peptides and applicability domain

## Research overview

S08 is the principal candidate-results collection for the PACE evolutionary design workflow. It documents the final set of 20 computationally prioritized peptide sequences, their predicted quantitative properties, sequence-level descriptors, diversity measures, applicability-domain assessments, and ranking analyses.

## Contents and analytical role

- **Designed peptide sequences:** FASTA records for the 20 selected PACE candidates.
- **Candidate prediction tables:** six pathogen-associated MIC predictions and HC₅₀ estimates used in candidate characterization.
- **Selectivity descriptors:** model-based selectivity measures integrating predicted hemolysis and antimicrobial potency.
- **Sequence properties:** peptide length, charge, and other sequence-derived characteristics.
- **Applicability-domain results:** descriptor-space assessments across the seven quantitative endpoints.
- **Diversity and novelty records:** sequence-similarity and 3-mer Jaccard comparisons against the reference collection.
- **Ranking and stress analyses:** candidate ordering, uncertainty-envelope records, and comparisons of original and reconstructed model predictions.
- **Figures and workbook:** visual summaries and consolidated tables for candidate-level interpretation.

S08 connects upstream classification and regression models with the final evolutionary-search output. Its workbook is the accessible entry point for candidate summaries; CSV and FASTA files provide sequence-level information for computational follow-up and experimental planning.

## Candidate figures

- [Applicability-domain heatmap](DATA/Phase14C_Figure_AD_heatmap.png) — visual summary of the applicability-domain assessment for the selected candidate set.
- [Original-versus-refit comparison](DATA/Phase14C_Figure_original_vs_refit.png) — visual comparison of predictions from the original and reconstructed/refit model workflow.

Use the figure files together with the corresponding CSV records; retain the model-derived interpretation described above.

## Recommended use

Use the FASTA file as the canonical sequence list and link each candidate to its corresponding row in prediction and descriptor tables. Label MIC, HC₅₀, and selectivity values as model-derived estimates.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| Phase14C_original_leads_uncertainty_envelope.csv | 20 | pace_phase14c_analysis/Phase14C_original_leads_uncertainty_envelope.csv | `b04698a7e6c48eedfd237324bc2fa3b37e6ef114f64467b1bf36e3465dd9c89b` |
| Phase14C_original_leads_rank_and_filter_stress.csv | 20 | pace_phase14c_analysis/Phase14C_original_leads_rank_and_filter_stress.csv | `c303aa15a90b0ea88d66eb3ec6df83c9b6605cb3550cf98fb2d31bbb4dbe41dd` |
| Phase14C_original_vs_reconstructed_model_predictions.csv | 140 | pace_phase14c_analysis/Phase14C_original_vs_reconstructed_model_predictions.csv | `3d7a67421cd4d89ef883aeffbc909146cba5c25f03670ee05d9a9580dd995b8e` |
| Phase14C_all7_endpoint_applicability_domain.csv | 140 | pace_phase14c_analysis/Phase14C_all7_endpoint_applicability_domain.csv | `4097df64fd274109f06fa3fe9de6a082910b3214758f04c433b705cb494ea297` |
| lead_applicability_domain_percentiles.csv | 120 | pace_phase5_analysis/lead_applicability_domain_percentiles.csv | `39fc1e6ba7e4a1b0388f58e901243399d74858b23ebf7eda170ce3f0118596bf` |
| phase2_lead_tradeoff_diagnostics.csv | 20 | pace_reanalysis/phase2_lead_tradeoff_diagnostics.csv | `085cbc067fa48bd2e385bea04ed29ca40eeac3b1026759aa6ffb2aca348811e6` |
| [Phase14C_Figure_AD_heatmap.png](DATA/Phase14C_Figure_AD_heatmap.png) |  | pace_phase14c_analysis/Phase14C_Figure_AD_heatmap.png | `a40593c804910ec10cd6a36d662a4ce1f9982fab464503df9779aa709799eb83` |
| [Phase14C_Figure_original_vs_refit.png](DATA/Phase14C_Figure_original_vs_refit.png) |  | pace_phase14c_analysis/Phase14C_Figure_original_vs_refit.png | `5e6500639ebd81e3bad846801dbe8e707d1e0ee12eb72e78350d2a174329b90c` |
| Supplementary_Data_S2_designed_peptides(1).fasta |  | Supplementary_Data_S2_designed_peptides(1).fasta | `6232f4cdd5c480fce9955be67f19eea36029b3e512c5743af44de9c719d76ba0` |
| S08_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `72f2c3a67a4b9cfc3ab0c8fd7b42947ff4919e5b7ac8d9dccfe78b7921573e6b` |
