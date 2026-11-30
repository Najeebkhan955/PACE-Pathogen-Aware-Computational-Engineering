# S05 — Hemolysis prediction and uncertainty

## Research overview

S05 presents the PACE erythrocyte-hemolysis modeling collection. It brings together curated source hemolysis records, HC₅₀ prediction outputs, model-performance summaries, out-of-fold residuals, and uncertainty-oriented analyses used to characterize the hemolysis component of computational peptide prioritization.

## Contents and analytical role

- **Curated hemolysis records:** peptide-level source observations used for HC₅₀ modeling.
- **Out-of-fold predictions:** model-generated HC₅₀ estimates retained for evaluation and comparison.
- **Similarity-cluster evaluation:** prediction records grouped by sequence-similarity structure.
- **Split-conformal outputs:** interval-oriented prediction tables from the documented evaluation workflow.
- **Model metrics:** comparative performance summaries for evaluated hemolysis models.
- **Residual quantiles and aligned residuals:** numerical records for uncertainty characterization.
- **Candidate integration:** data used alongside MIC predictions to calculate model-based selectivity measures.

The workbook summarizes the principal hemolysis analyses, while CSV files preserve peptide-level predictions, source records, and residual information. S05 provides the hemolysis evidence component integrated with the six MIC endpoints in the PACE candidate-ranking framework.

## Recommended use

Keep measured HC₅₀ observations separate from predicted candidate HC₅₀ values. When presenting selectivity, state the calculation used and identify model-derived values appropriately.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| hemolysis_300tree_extratrees_oof.csv | 1271 | pace_phase7_hemolysis/hemolysis_300tree_extratrees_oof.csv | `43957a33dae059684382c9a61034dcda4830653ac0e215941160fa6c3f7aa949` |
| hemolysis_similarity_cluster_oof.csv | 1271 | pace_phase7_hemolysis/hemolysis_similarity_cluster_oof.csv | `00bdc483895527e5a443464d5486f89d7f06ccdd1b780fcde35ae5e7e5f250a8` |
| hemolysis_split_conformal_oof.csv | 1271 | pace_phase7_hemolysis/hemolysis_split_conformal_oof.csv | `83ff9df06bcf2895b6db856e25b203c39412df3c9483c871fbebfdb197b84c67` |
| hemolysis_all5_model_metrics.csv | 5 | pace_phase7_hemolysis/hemolysis_all5_model_metrics.csv | `f42521611cc62c649c1e03fa0261bf9650c4d3a48688ed871a10a0f0038deca0` |
| Phase14C_heldout_residual_quantiles.csv | 14 | pace_phase14c_analysis/Phase14C_heldout_residual_quantiles.csv | `da5b4824c8b221f9d5588939872815e8ef912fb65aa0e0cd98ccbb746b3ee8fd` |
| Phase14C_all7_aligned_out_of_fold_residuals.csv | 10049 | pace_phase14c_analysis/Phase14C_all7_aligned_out_of_fold_residuals.csv | `4b54628b55d7ea8c4d74f10fcc954f2aef82d7b803fbe3f49a1d18459cdfdc2b` |
| S05_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `47b55be6c234a6f06092e5ab23adba6af471f8483c57940a343bd7166d7c02a0` |
