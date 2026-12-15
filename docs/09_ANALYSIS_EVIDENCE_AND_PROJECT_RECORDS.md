# Analysis evidence and project-record status

## Purpose

This guide consolidates the availability and interpretation of the study's supporting analysis records: cluster-level paired sensitivity, the primary GA execution source, Phase 8 provenance, and integrated reliability/generative summaries. It distinguishes deposited source data, derived summaries, and analyses for which complete execution records are not deposited. It documents provenance and availability without changing scientific result files or model outputs.

## 1. Cluster-level paired sensitivity

### Available records

- `S03/DATA/independent_sequence_cluster_bootstrap.csv` reports sequence-cluster bootstrap intervals for the grouped-CV discrimination comparison. It records 1,200 bootstrap iterations and uses distinct peptide sequence as the resampling group.
- `S05/DATA/hemolysis_similarity_cluster_oof.csv` contains sequence-level observed values, cluster assignments, group-fold identifiers, group-held-out predictions, and ordinary 150-tree predictions.
- `results/uncertainty/residual_metrics_verified.csv` independently reconciles stored file setd and recalculated residual metrics for random-OOF and similarity-group-OOF evaluation.
- `results/uncertainty/similarity_group_error_increase.csv` summarizes the change in RMSE and MAE under similarity-group evaluation.

### What the current evidence supports

The S03 bootstrap table reports the following grouped-CV values:

| Comparison | Observed | 95% bootstrap interval |
|---|---:|---:|
| 90D PACE descriptors | 0.90425 | 0.88852–0.91931 |
| 21D composition/length | 0.91054 | 0.89493–0.92512 |
| 90D minus 21D | -0.00630 | -0.01688–0.00368 |

The interval for the 90D-minus-21D contrast includes zero; therefore, this table does not establish a statistically clear advantage for the 90D feature family in this comparison.

The S05 file is a prediction-level record suitable for a separately specified cluster-aware paired analysis. It is not itself a cluster-level paired sensitivity summary. The existing uncertainty tables compare random-OOF and similarity-group-OOF residual performance, but they do not replace a pre-specified paired cluster bootstrap of within-cluster prediction differences.

### Cluster-bootstrap paired comparison

The stored file setd S05 table contains 1,271 paired rows across 544 distinct sequence clusters. For each row, the observed HC₅₀ value is compared against both the similarity-group out-of-fold prediction and the stored file setd ordinary 150-tree prediction. The comparison resamples the 544 clusters with replacement (2,000 replicates; fixed xorshift32 seed 20261206), retaining all rows belonging to each sampled cluster. Confidence intervals are percentile intervals over the bootstrap distribution of paired metric differences.

| Metric | Ordinary 150-tree | Similarity-group OOF | Relative increase | 95% cluster-bootstrap interval for relative increase |
|---|---:|---:|---:|---:|
| RMSE (log₁₀ units) | 0.5965 | 0.7089 | 18.84% | 11.23%–26.59% |
| MAE (log₁₀ units) | 0.4557 | 0.5744 | 26.07% | 17.40%–34.23% |

Both paired cluster-bootstrap intervals are above zero, indicating higher error under the similarity-group OOF predictions than under the ordinary 150-tree comparator for this stored file setd HC₅₀ dataset. The point estimates are calculated on the same peptide rows, and the bootstrap resampling unit is the distinct sequence cluster rather than the individual peptide row.

This is a comparison of the two stored file setd prediction columns, not a controlled experiment isolating the effect of data splitting alone: model training and prediction-generation procedures may differ. It is an internal, cluster-aware sensitivity analysis on the deposited dataset, not external validation or a calibrated uncertainty guarantee.

Reproduce from the repository root with:

```bash
python code/analysis/cluster_paired_sensitivity_bootstrap.py
```

The script writes `results/uncertainty/cluster_paired_sensitivity_bootstrap.csv`. The checked-in CSV records the computed point estimates, bootstrap intervals, sample counts, iteration count, and seed.

## 2. GA 80-run experiment and execution entry point

### Canonical deposited records

- `code/notebooks/PACE_PhaseB_GA_10Seed_Ablation_Colab.ipynb` is the canonical notebook for the 10-seed objective-ablation design.
- `results/ga_optimization/GA_run_summary.csv` contains the deposited run-level summary.
- `results/ga_optimization/seed_runs/` contains the compressed run exports; its README documents eight configurations and ten shared seeds.
- `docs/08_GA_RUN_RECORDS_AND_MANUSCRIPT_ALIGNMENT.md` documents the stored file set design and distinguishes it from the separate S09 and S10 experiments.

The stored file setd design is eight objective configurations × ten fixed seeds (80 configuration–seed exports). The notebook specifies a population of 240 and 45 generations per run. The ten seeds are 7, 29, 41, 73, 101, 131, 173, 211, 257, and 307.

### Runner availability

The notebook contains the complete executable workflow, including repository cloning, manifest checks, Phase 8 stored file set reassembly, model refitting, GA objective definitions, checkpointing, result export, and download instructions. The runner code is embedded in notebook cells and relies on a shared in-memory model context created earlier in the notebook.

**Status: executable runner available in the canonical notebook; no separately maintained standalone Python runner is deposited.** Extracting a stand-alone script without preserving the model-fitting context, dependency pins, source acquisition, and checkpoint logic would risk creating a misleading or non-equivalent entry point. The notebook is therefore retained as the canonical execution source rather than duplicating its code.

### Execution route

1. Open the canonical notebook in Google Colab.
2. Run the setup cell to clone the public repository and execute the checksum, repository-manifest, and stored file set-reassembly checks.
3. Run the original-method model-refitting cell and confirm that it reports `ALL TRAINED MODELS READY`.
4. Run the 8 × 10 GA cell. It checkpoints completed runs and produces `PACE_PhaseB_GA_10Seed_Results.zip`.
5. Preserve the downloaded ZIP and its manifest alongside the run summary and per-run compressed exports.

The notebook describes a potentially hour-long execution and notes that a runtime reset loses files stored under `/content`. The stored file setd outputs should be treated as the deposited results; rerunning the notebook is a rerunning the analysis, not a prerequisite for interpreting the existing stored file set.

## 3. Phase 8 source and execution audit

### Deposited provenance

- Notebook: `code/notebooks/PACE_Phase8_ESM2_Independent_Benchmark.ipynb`.
- Stored file set manifest: `S06/DATA/manifest.json`.
- Multipart stored file set: `S06/DATA/PACE_Phase8_ESM2_results.zip.part001` through `part009`.
- Reassembly utility: `code/reassemble_stored file sets.py`.

The manifest records:

| Field | Deposited value |
|---|---|
| Embedding model | `facebook/esm2_t6_8M_UR50D` |
| Model revision | `c731040fcd8d73dceaa04b0a8e6329b345b0f5df` |
| Seed | 2024 |
| Recorded device | CUDA |
| Python | 3.13.16 |
| PyTorch | 2.14.1+cu130 |
| scikit-learn | 1.6.1 |
| Unique sequences | 12,979 |

The manifest also records source URLs, byte counts, and SHA-256 values for six FASTA source files plus the GRAMPA and hemolysis source tables. The 90D input-feature hash is `bbab620e5593d98e0bfc66c2e54129ca0e040a67321d08e7d679dc19bcd38200`.

The quantitative label counts recorded in the manifest are 780 for *E. faecium*, 4,128 for *S. aureus*, 743 for *K. pneumoniae*, 306 for *A. baumannii*, 2,517 for *P. aeruginosa*, 304 for *E. cloacae*, and 1,271 for HC₅₀.

### Execution and verification steps

From the repository root:

```bash
python code/verify_checksums.py
python code/verify_repository_manifest.py
python code/reassemble_stored file sets.py
```

After reassembly, compare the extracted stored file set's `manifest.json` with the deposited `S06/DATA/manifest.json`, verify the recorded source-file SHA-256 values, and inspect the notebook's environment and execution cells. The Phase B notebook also calls these integrity and reassembly utilities before using the Phase 8 stored file set.

**Status: provenance manifest, multipart stored file set, independent-benchmark notebook, and reassembly/verification route are deposited.** This repository-level audit documents the recorded provenance and execution and verification steps; it does not claim that a fresh end-to-end Phase 8 computation was executed as part of this documentation change.

## 4. Reliability and generative-library audit

### Reliability and uncertainty records

The following deposited files provide the numerical basis for reliability reporting:

- `results/uncertainty/uncertainty_envelope_summary.csv`
- `results/uncertainty/HC50_conformal_coverage.csv`
- `results/uncertainty/residual_metrics_verified.csv`
- `results/uncertainty/similarity_group_error_increase.csv`

The HC₅₀ conformal-coverage table reports 1,028/1,271 observations covered at nominal 80% coverage (observed 80.88%; median interval width 1.549 log10 units) and 1,164/1,271 at nominal 90% coverage (observed 91.58%; median interval width 2.047 log10 units).

The residual verification table reports exact or floating-point-negligible agreement between recalculated and stored file setd RMSE, MAE, and 90th-percentile absolute-error values across the seven endpoints and both random-OOF and similarity-group-OOF records. These residual quantiles are explicitly diagnostic and are not a calibrated coverage guarantee for designed PACE leads.

Similarity-group evaluation increases error relative to random-OOF evaluation across the seven listed endpoints: RMSE increases range from 7.50% to 21.76%, and MAE increases range from 15.50% to 32.71%. This is an important generalization-sensitivity result and should be reported as such, rather than hidden inside a single aggregate performance value.

The deposited uncertainty-envelope summary for the 20 original leads reports worst-MIC upper-stress values from 32.52 to 50.34 and SI lower-stress values from 0.404 to 0.694; none of the 20 candidates met the stated stressed upper-MIC-at-most-32 or lower-SI-at-least-10 criteria. These are stress-envelope results, not point-estimate performance or calibrated probabilities.

### Generative-library records

- `results/generative_benchmarks/generative_library_summary.csv`
- `results/generative_benchmarks/generative_common_length_summary.csv`
- `results/generative_benchmarks/generative_common_length_counts.csv`

The full-library summary contains six collections. The 22–25-residue sensitivity summary contains three collections and should be interpreted as a length-band comparison, not as a fully matched experimental benchmark.

For the full-library summary, the deposited model-scored records include:
- PACE original leads: 20/20 satisfy the model cutoffs; mean predicted geometric MIC 2.37 µM, mean predicted worst-target MIC 3.80 µM, and mean predicted SI 68.11-fold.
- PACE post-hoc 12–25-residue collection: 200/200 satisfy the model cutoffs; mean predicted geometric MIC 3.58 µM, mean predicted worst-target MIC 5.73 µM, and mean predicted SI 48.19-fold.
- HydrAMP released collection: 100 unique sequences; 32 satisfy the model cutoffs.
- Reconstructed AMPGAN v2 positive-conditioned collection: 1,000 unique sequences; 441 satisfy the model cutoffs.

These values are common-surrogate model predictions. They are not measured antimicrobial activity, hemolysis, or experimental validation. The AMPGAN collection should be called reconstructed candidates, and the HydrAMP group should be described as the released 100-sequence collection represented in this repository.

### Status

**Status: underlying reliability and generative summary tables are available, and their integrated interpretation is now consolidated here.** This section links the canonical numerical records. It does not re-fit models or regenerate the deposited tables.

## 5. Artifact status at a glance

| Requested item | Current status | Canonical location |
|---|---|---|
| 90D feature-family ablation | Available | `code/notebooks/PACE_90D_Feature_Family_Ablation_Colab_FIXED.ipynb`; `results/reports/PACE_90D_Ablation_Results_Reviewed_v2.xlsx` |
| GA 80-run results | Available | `results/ga_optimization/GA_run_summary.csv`; `results/ga_optimization/seed_runs/` |
| GA 10-seed notebook and runner | Notebook runner available; separate script not deposited | `code/notebooks/PACE_PhaseB_GA_10Seed_Ablation_Colab.ipynb` |
| Cluster-level paired sensitivity | Available; paired cluster-bootstrap results deposited (1,271 rows; 544 clusters; 2,000 replicates) | `code/analysis/cluster_paired_sensitivity_bootstrap.py`; `results/uncertainty/cluster_paired_sensitivity_bootstrap.csv` |
| Species-pooling verification | Available | `S07/DATA/Phase14A_species_pooled_vs_separate_OOF.csv`; `S07/DATA/Phase14A_species_models_scorecard.csv` |
| Phase 8 source and execution audit | Provenance and verification route available; no fresh end-to-end rerun claimed | `S06/DATA/manifest.json`; Phase 8 notebook and nine stored file set parts |
| Reliability/generative audit | Source summaries available; consolidated interpretation documented here | `results/uncertainty/`; `results/generative_benchmarks/` |

## Reporting convention

Use the deposited files as the source of record. Distinguish grouped or cluster-aware evaluation from random splits, paired comparisons from unpaired summaries, and source observations from model predictions. Report the scope and sample size of each analysis. Do not describe model-scored candidate collections as experimentally validated peptides.


## 6. Exploratory MIC feature-family sign-flip sensitivity

The derived table `results/reports/MIC_exploratory_sign_flip_sensitivity.csv` contains 28 comparisons (seven endpoints × four alternative feature families), including sample size, 90D-minus-comparator MAE difference, Monte Carlo sign-flip p-value, and BH-adjusted q-value. Its endpoint sample sizes match those listed in the S04 quantitative metrics summary.

**Status: derived summary available; exact generating code, paired row-level comparison inputs for all feature families, and complete Monte Carlo test settings are not currently deposited or independently verified.** The table should therefore be described as an exploratory deposited analysis, not as an independently reproduced test. The missing provenance items and the exact completion requirements are recorded in [the MIC sign-flip provenance audit](16_MIC_SIGN_FLIP_SENSITIVITY_AUDIT.md).

Do not infer the number of Monte Carlo draws, random seed, two-sided calculation, or zero-difference handling from the p-value precision. Do not claim that the S04 single-prediction OOF table alone reproduces the four feature-family comparisons.
