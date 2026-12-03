# PACE figure inventory

This index lists the figure assets currently included in the public PACE repository and connects each visual to its supporting numerical records. It is intended as a navigation aid for manuscript preparation and independent inspection; it does not assign manuscript figure numbers.

## Candidate characterization figures (S08)

### Applicability-domain heatmap

**File:** [S08/DATA/Phase14C_Figure_AD_heatmap.png](../S08/DATA/Phase14C_Figure_AD_heatmap.png)

**Description:** Visual summary of the applicability-domain assessment for the 20 selected PACE candidate peptides across the seven quantitative prediction endpoints.

**Supporting records:**
- [Endpoint-level applicability-domain results](../S08/DATA/Phase14C_all7_endpoint_applicability_domain.csv)
- [Candidate applicability-domain percentiles](../S08/DATA/lead_applicability_domain_percentiles.csv)

**Interpretation:** Read the heatmap alongside the endpoint-specific CSV records and the S08 collection notes. Applicability-domain results characterize similarity to the model's represented descriptor space; they are not experimental confirmation of peptide activity.

### Original-versus-refit model comparison

**File:** [S08/DATA/Phase14C_Figure_original_vs_refit.png](../S08/DATA/Phase14C_Figure_original_vs_refit.png)

**Description:** Visual comparison of predictions from the archived original and reconstructed/refit model workflow for the selected candidate set.

**Supporting records:**
- [Original-versus-reconstructed model predictions](../S08/DATA/Phase14C_original_vs_reconstructed_model_predictions.csv)
- [Candidate uncertainty envelope](../S08/DATA/Phase14C_original_leads_uncertainty_envelope.csv)

**Interpretation:** Use the paired numerical records when describing agreement or differences. The comparison is a computational consistency assessment, not a prospective biological validation.

## Figure inventory scope

The current repository tree contains two raster figure assets, both located in S08/DATA and documented above. The numbered S01–S12 collections also contain tables, sequence files, analysis records, and supplementary workbooks; this inventory is limited to the figure-image assets currently present in the repository.

When adding a new manuscript figure, place it in the relevant research collection, provide a descriptive filename, document its supporting data and interpretation in that collection's README, and update this index. Keep original source data and generated figure files traceable to their analysis scripts and input records.
