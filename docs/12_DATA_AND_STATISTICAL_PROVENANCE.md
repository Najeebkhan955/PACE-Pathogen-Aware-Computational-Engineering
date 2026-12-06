# PACE data-label and statistical provenance notes

## GRAMPA activity labels

PACE obtains the GRAMPA source table from [`Antimicrobial-Peptides/data/grampa.csv`](https://github.com/zswitten/Antimicrobial-Peptides/blob/master/data/grampa.csv) (Witten & Witten's public compilation of antimicrobial-peptide activity records; see the [upstream README](https://github.com/zswitten/Antimicrobial-Peptides/blob/master/README.md)). The source CSV includes `bacterium`, `sequence`, `unit`, `value`, `has_unusual_modification`, and source/provenance fields. The source repository README describes `value` as MIC and the `unit` field as µM.

Inspection of the actual source CSV shows that `value` is already stored on a base-10 logarithmic scale for MIC in µM. For example, values include `0.3010299957` (log10 of 2 µM), `0.0` (log10 of 1 µM), and `-0.3979400087` (log10 of 0.4 µM). Thus `value` is not a raw concentration despite the README's short description of the field. The source's `unit=uM` identifies the underlying concentration unit; it does not mean that the numeric `value` field is untransformed.

`code/original_PACE/01_curate.py` filters records with unusual modifications, normalizes sequences, retains sequences of 5–60 residues, groups by normalized sequence within the six specified pathogen-associated target groups, and takes the median of `value` (while retaining record count and standard deviation). It does not apply an additional logarithm. The output field `log10_MIC_uM` therefore represents the median of the already log10-transformed source values. Applying another log transformation would be incorrect and would alter the original study labels.

The source table includes measurements aggregated from several AMP resources, including APD, DADP, DBAASP, DRAMP, and YADAMP. Assay protocols and reporting practices can vary across contributing records; the resulting values should be interpreted as compiled experimental MIC-derived labels rather than perfectly harmonized measurements from one standardized assay.

## MIC paired sign-flip sensitivity table

`results/reports/MIC_exploratory_sign_flip_sensitivity.csv` contains 28 endpoint-by-comparator rows, each with the paired sample count, 90D-minus-comparator MAE difference, Monte Carlo sign-flip p-value, and BH-adjusted q-value. Nine of the 28 rows have `BH_q_28 < 0.05` in the deposited table.

The source script, random seed, and Monte Carlo replicate count are not identified by the deposited CSV itself. Repository code search did not return an indexed source match for the output filename or its distinctive output columns. The available GitHub code-search index status is not confirmed, so this is not evidence that no historical source exists in every branch, tag, release, or notebook. The deposited table is preserved; its exact generation procedure is not claimed to be reproduced until the original implementation and all inputs/settings are identified.

This MIC paired sign-flip table is distinct from the HC₅₀ ordinary-versus-similarity-group prediction comparison. The latter uses 1,271 paired peptide rows, 544 sequence clusters, 2,000 cluster-bootstrap replicates, and seed 20261206, with its own script at `code/analysis/cluster_paired_sensitivity_bootstrap.py` and output at `results/uncertainty/cluster_paired_sensitivity_bootstrap.csv`. These are separate endpoints, datasets, resampling units, and analyses.

## Evidence and non-modification statement

This note documents the source-field interpretation and the existing analysis-record status. It does not modify GRAMPA source data, MIC values, model predictions, statistical results, or candidate sequences. Any future regeneration of the MIC sign-flip table requires the original paired observations and a verified specification of the test statistic, exchangeability unit, Monte Carlo procedure, replicate count, random seed, and multiple-testing correction.
