# PACE manuscript publication-readiness checklist

## Scope and status

This checklist maps manuscript-facing claims to the evidence currently deposited in the public repository. It is a documentary audit, not a new statistical analysis, model rerun, or experimental validation. The repository audit cannot confirm the final manuscript's exact wording, citation order, figure/table numbering, or caption accuracy without the submission-ready manuscript and its complete figure/table files.

Use the canonical source files listed below when finalizing the manuscript. Do not copy numerical values from an earlier draft when a source table is available.

## 1. Claims and source-of-record map

| Manuscript topic | Repository source of record | Required manuscript treatment |
|---|---|---|
| AMP recognition and held-out evaluation | S02 collection; S02 supplementary workbook; README summary | State the cohort and evaluation split precisely. Do not conflate the full held-out soft-voting result with the separate eligibility-filtered representation benchmark. |
| External AMP recognition | S02 external comparison records | State the external dataset and overlap/eligibility filtering used for each reported metric. |
| Six pathogen-associated MIC models | S04 quantitative records and supplementary workbook | Report each endpoint separately with its sample size, units/label scale, and evaluation design. |
| HC50 / hemolysis modeling | S05 records and uncertainty files | Retain negative or weak model metrics where present; do not omit the Ridge negative R-squared result from a complete model comparison. |
| 90D versus 21D representation comparison | S03 grouped-CV bootstrap records | The 90D-minus-21D interval includes zero; do not claim a statistically established 90D advantage from this comparison. |
| Cluster-aware HC50 sensitivity | S05 paired prediction input; `code/analysis/cluster_paired_sensitivity_bootstrap.py`; `results/uncertainty/cluster_paired_sensitivity_bootstrap.csv` | Describe this as a paired comparison of saved prediction columns, resampled by sequence cluster—not as a controlled isolation of split strategy or external validation. |
| GA objective ablation | `results/ga_optimization/GA_run_summary.csv`; `results/ga_optimization/seed_runs/`; canonical Phase B Colab notebook | Describe the primary design as eight configurations × ten shared seeds (80 configuration–seed exports). Keep it distinct from S09 and S10. |
| S09 objective sensitivity | S09 collection | Describe separately as five configurations × two seeds. Do not present it as the primary 80-run experiment. |
| S10 GA versus NSGA-II | S10 collection and matched-seed paired comparison table | Report the ten matched seeds and BH-adjusted results; no adjusted q-value is below 0.05 in the deposited 14-test table. |
| Candidate characterization | S08 collection; `docs/05_FIGURE_INDEX.md` | Describe the 20 peptides as computationally prioritized candidates. Applicability-domain scores do not establish biological activity. |
| Prediction uncertainty | `results/uncertainty/` and S05/S08 records | Distinguish residual diagnostics and stress envelopes from calibrated probabilities or prospective validation. |
| Generative-library comparison | `results/generative_benchmarks/` and S11 | Describe HydrAMP and reconstructed AMPGAN v2 records accurately; common-surrogate scores are predictions, not measured antimicrobial activity. |
| MIC feature-family sign-flip analysis | `results/reports/MIC_exploratory_sign_flip_sensitivity.csv`; `docs/16_MIC_SIGN_FLIP_SENSITIVITY_AUDIT.md` | Treat as an exploratory deposited summary. Exact generating code, paired row-level inputs, and complete Monte Carlo settings are not deposited/verified; do not claim independent reproduction. |
| Phase 8 provenance | S06 manifest and nine tracked archive parts; Phase 8 notebook | State the archived provenance and verification route. Do not imply a fresh end-to-end Phase 8 rerun occurred during the repository documentation audit. |

## 2. Figure readiness

The repository's current figure inventory contains two committed raster figures, both in S08:

- `S08/DATA/Phase14C_Figure_AD_heatmap.png`
- `S08/DATA/Phase14C_Figure_original_vs_refit.png`

The following items remain manuscript-production tasks, not verified repository figures:

- Conceptual workflow schematic: not yet deposited as a committed figure asset.
- Preliminary summary plots described as Figures 2–4 in the figure plan: the audit notes say the PNGs were generated in a working session but are not committed. Do not cite them as repository-downloadable assets until deposited with their source data/script.
- Optimization trajectory/trade-off visualization: plot design and source traceability still need completion.
- Candidate-characterization figure: S08 assets are available, but the final manuscript figure selection and caption still need confirmation.
- Optional generative-library comparison: S11 supports a possible figure, but inclusion and numbering are manuscript decisions.

Before submission:
1. Freeze the final figure order after the complete manuscript layout is assembled.
2. Ensure every figure is cited in the text in ascending order.
3. Ensure each caption defines abbreviations, sample sizes, endpoints, units, model/split context, and uncertainty intervals where applicable.
4. Deposit each final figure at publication resolution with its generation script or an explicit source-data mapping.
5. Update `docs/05_FIGURE_INDEX.md` and the relevant S-collection README when new assets are actually added.

## 3. Table and supplementary-material readiness

- Use the numerical CSV/XLSX source records as the source of record for every manuscript table.
- Keep main-text tables distinct from S01–S12 supplementary collections.
- Check that every supplementary table cited in the manuscript exists in the corresponding workbook and has the same title, endpoint, units, sample size, and values as its source CSV.
- Check that all S01–S12 citations are present in the manuscript and that no supplementary item is cited under an outdated collection label.
- Keep the primary GA 8 × 10 archive, S09 ablation, and S10 optimizer comparison separately labelled.
- The supplementary index lists S01–S12 workbooks and collection paths; it is a navigation index, not a substitute for checking individual workbook sheet names and cell values.

## 4. Mandatory interpretation and limitation checks

- Candidate MIC, HC50, selectivity, and ranking values are computational predictions, not laboratory measurements.
- The 20 candidates have not been prospectively experimentally validated in the deposited evidence described by the repository.
- Applicability-domain membership indicates descriptor-space support, not proof of activity or safety.
- Similarity-group evaluation shows increased prediction error relative to random-OOF evaluation across the reported endpoints; do not present random-split performance alone as the whole generalization picture.
- The S03 90D-minus-21D bootstrap interval includes zero.
- The S05 cluster-bootstrap comparison concerns two saved prediction columns and does not isolate split strategy alone.
- The S10 14-test comparison has no BH-adjusted q-value below 0.05; do not emphasize isolated nominal p-values as confirmatory evidence.
- The MIC sign-flip summary is exploratory and its exact provenance is incomplete.
- The Phase14C original manifest lists 19 package entries; 15 are verified in the repository and four are currently unavailable. Do not state that all 19 files are deposited.
- The archived 90D feature matrix was reproduced exactly after restoring float32 storage precision; this does not mean ESM-2 embeddings or every downstream model were independently regenerated.
- Do not describe repository CI as proof of full scientific pipeline reproduction or experimental validation.

## 5. Final manuscript checks requiring the actual manuscript

These cannot be signed off from repository contents alone:

- Exact title, abstract, methods, results, discussion, and conclusion consistency.
- In-text citation completeness and reference-list accuracy.
- Figure and table numbering in order of first mention.
- Every main-text and supplementary figure/table citation resolves to the correct final file.
- Captions match the final plotted values and statistical methods.
- All reported values, rounding, denominators, units, and significance statements match the source records.
- No unsupported causal, clinical, therapeutic, or experimental-validation language.
- Journal-specific formatting, reporting checklist, data/code availability statement, and reference style.

## 6. Release gate

A manuscript should be marked publication-ready only after all of the following are completed:

- [ ] Submission-ready manuscript has been checked line by line against source records.
- [ ] Final figure and table sequence is fixed and cross-referenced in text.
- [ ] Final figure binaries and plotting/source records are deposited and indexed.
- [ ] Main and supplementary tables match canonical CSV/XLSX source records.
- [ ] All limitations above are reflected in the manuscript where relevant.
- [ ] References and data/software citations are verified.
- [ ] Journal-specific requirements are satisfied.
- [ ] Final repository commit or release is cited in the manuscript.

## Audit conclusion

The repository provides a substantial evidence base for the core computational workflow, its supplementary collections, the primary GA run inventory, candidate-characterization records, and several sensitivity/reliability analyses. The current repository documentation does not, by itself, establish that a final manuscript's exact figure/table numbering, captions, citation sequence, or every reported value is correct. Those final checks require the actual submission-ready manuscript and final figure/table package.

No original scientific datasets, model predictions, candidate sequences, statistical result tables, notebooks, or S01–S12 source records were modified to prepare this checklist.
