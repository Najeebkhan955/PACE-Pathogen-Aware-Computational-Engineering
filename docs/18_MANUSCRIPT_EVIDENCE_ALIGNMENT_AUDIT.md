# Manuscript-facing evidence alignment audit

## Scope

This is a repository-content and cross-document consistency audit. It checks whether manuscript-facing statements and figure plans point to deposited records and whether important interpretation limits are visible. It does not rerun models, recalculate scientific results, recreate missing files, or assign final journal figure numbers.

## 1. Primary GA run design

The primary GA record is internally consistent across the run inventory, summary, and manuscript-alignment notes:

- `results/ga_optimization/seed_runs/` contains 80 compressed exports: eight named configurations and ten shared seeds.
- `results/ga_optimization/GA_run_summary.csv` contains 80 data rows (one header plus 80 records).
- `results/ga_optimization/GA_posthoc_screening_summary.csv` contains 480 data rows (one header plus 480 screening assessments).
- `results/ga_optimization/GA_exploratory_paired_tests.csv` contains 42 data rows (one header plus 42 paired comparisons).

The eight-by-ten experiment must remain distinct from S09's focused five-configuration/two-seed analysis and S10's ten-seed fixed-weight-GA versus NSGA-II comparison. The canonical 8 × 10 execution source is the Colab notebook; a separate maintained Python runner is not deposited. See [GA run records and manuscript alignment](08_GA_RUN_RECORDS_AND_MANUSCRIPT_ALIGNMENT.md) and [the GA results guide](../results/ga_optimization/README.md).

## 2. Manuscript figure plan and available assets

The current figure plan is a proposal, not a final manuscript numbering authority:

- **Figure 1:** conceptual workflow schematic; still to be drawn.
- **Figures 2–4:** preliminary summary-metric plots described in the figure plan and caption notes. The notes state that the PNGs were generated in a working session and are not committed as repository assets.
- **Figure 5:** optimization trajectory/trade-off visualization; requires source-level plot design.
- **Figure 6:** candidate characterization; the S08 applicability-domain heatmap is an existing repository asset, while candidate predictions remain model-derived.
- **Optional Figure 7:** generative-library comparison; S11 is the supporting collection.

The committed [figure inventory](05_FIGURE_INDEX.md) lists the two existing S08 figure assets and their supporting CSV records. It intentionally does not assign manuscript figure numbers. Do not cite the preliminary Figures 2–4 as downloadable repository figures until their binary assets and plotting sources are deposited. Confirm the final figure sequence after the manuscript layout is fixed.

## 3. Numerical source-table checks

The source paths named in the preliminary figure plan are present:

- S02 classification summary: 30 data rows; the all-eligible held-out cohort has 1,328 records. The external all-eligible cohort size is recorded in the same table and should be copied from the relevant rows when writing the final caption.
- S04 quantitative summary: 21 data rows, including six pathogen-associated MIC endpoints and HC50 rows. Figure 3 is explicitly limited to the six MIC endpoint groups.
- S05 hemolysis summary: five model rows, each based on 1,271 observations. Ridge's negative R² is retained rather than omitted.

These are source-table inventory checks, not a fresh statistical reproduction. The figure-plan notes correctly avoid implying ROC curves, calibration curves, confidence intervals, or split details that are not encoded in the summary tables. Confirm evaluation protocol, transformations, and units against the full methods and phase-specific records before submission.

## 4. Cluster-aware sensitivity and uncertainty reporting

The deposited paired HC50 sensitivity table contains two metric rows and records 1,271 peptide rows, 544 sequence clusters, 2,000 bootstrap replicates, and seed 20261206. The two cluster-bootstrap intervals for relative error increase are above zero. The accompanying analysis notes correctly limit interpretation to the comparison of the two saved prediction columns; it is not a controlled isolation of split strategy or external validation.

The separate S03 90D-minus-21D grouped-CV bootstrap table records 1,200 iterations and an interval that includes zero. Keep these two bootstrap analyses distinct; they use different data and resampling designs.

## 5. Interpretation and unresolved provenance

- S10's 14-test paired comparison table contains ten matched seeds and no BH-adjusted q-value below 0.05. Report adjusted results, not isolated nominal p-values.
- The 28-row exploratory MIC feature-family sign-flip summary is deposited, but its exact generating script, paired row-level inputs, and complete Monte Carlo settings are not. The existing provenance audit already records this limitation; do not describe it as independently reproduced.
- The Phase14C package audit records 15 of 19 manifest entries verified and four missing. Do not reconstruct the absent files or present their expected hashes as verification of deposited files.
- The 20 candidate peptides and their MIC, HC50, selectivity, applicability-domain, and ranking values remain computational outputs. Do not describe them as experimentally validated.

See [analysis evidence and project records](09_ANALYSIS_EVIDENCE_AND_PROJECT_RECORDS.md), [data and statistical provenance](12_DATA_AND_STATISTICAL_PROVENANCE.md), [Phase14C package audit](15_PHASE14C_PACKAGE_MANIFEST_AUDIT.md), and [MIC sign-flip provenance audit](16_MIC_SIGN_FLIP_SENSITIVITY_AUDIT.md).

## Audit outcome

The key manuscript-facing counts and source-table locations are consistent with the deposited records inspected for this audit. The principal submission-readiness gaps are not new scientific analyses: they are depositing the preliminary figure assets with their plotting sources, finalizing manuscript figure numbering/captions against the submitted manuscript, and recovering or explicitly retaining the unresolved provenance items described above.
