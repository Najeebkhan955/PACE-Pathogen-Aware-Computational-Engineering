# MIC exploratory sign-flip sensitivity: provenance audit

## Scope

This note audits the deposited summary at `results/reports/MIC_exploratory_sign_flip_sensitivity.csv`. It does not regenerate the statistical analysis or alter any model output.

## What is present

The CSV contains 28 rows: seven endpoints (six pathogen-associated MIC endpoints and HC50) crossed with four comparator feature sets:

- Composition + length (21D)
- Global + AAC (48D)
- Global + CTD (70D)
- AAC + CTD (62D)

Each row records the sample size, the MAE difference (90D PACE minus comparator), a Monte Carlo sign-flip p-value, and a BH-adjusted q-value labelled `BH_q_28`.

The row counts and endpoint sample sizes agree with the corresponding endpoint counts in `S04/DATA/quantitative_metrics.csv`: 780 (*E. faecium*), 4,128 (*S. aureus*), 743 (*K. pneumoniae*), 306 (*A. baumannii*), 2,517 (*P. aeruginosa*), 304 (*E. cloacae*), and 1,271 (HC50). This is a sample-size consistency check only; it does not reproduce the paired differences or p-values.

## Interpretation supported by the deposited table

- The sign convention is explicit: negative `delta_MAE_90D_minus_comparator` favours 90D PACE on MAE; positive values favour the comparator.
- The adjusted q-values are reported for a 28-comparison family. They should be interpreted as exploratory multiplicity-adjusted results, not as proof of general superiority across datasets.
- The strongest adjusted differences in favour of 90D PACE occur for AAC + CTD across several endpoints, while the table also contains comparisons where 90D is not favoured. The results are comparator- and endpoint-dependent.
- The table alone does not provide confidence intervals, the paired row-level residual differences, or enough information to independently assess exchangeability and dependence assumptions.

## Provenance boundary and reproducibility status

The current repository contains the derived 28-row CSV, but this audit did not locate a deposited generating script, a notebook cell that creates this exact file, or a dedicated row-level paired-difference input table for all 28 comparisons. The repository's general MIC out-of-fold table (`S04/DATA/mic_all6_oof_preds.csv`) contains observed values and one prediction column per endpoint; it does not by itself reconstruct the four alternative feature-representation predictions needed for this comparison.

The CSV's Monte Carlo p-values are numerically compatible with a simulation-based procedure, but the exact number of sign permutations/draws, random seed, zero-difference handling, two-sided calculation, and implementation are not documented in the deposited artifact. These details must not be inferred from the displayed p-value precision.

**Status: derived summary available; exact analysis provenance and independent regeneration are not yet verified.**

## Recommended completion

To make this analysis fully reproducible, deposit:

1. The paired out-of-fold predictions or paired absolute-error differences for 90D PACE and each of the four comparator representations, with endpoint, sequence/sample identifier, and fold or split identifier.
2. The exact generating script or notebook cell.
3. The sign-flip procedure specification: number of Monte Carlo draws (or exact enumeration), random seed, two-sided test definition, handling of zero differences, and the multiple-testing family used for BH adjustment.
4. A verification script that regenerates all 28 rows and checks the resulting p-values and q-values against the deposited CSV within a stated numerical tolerance.

Until these are available, cite the CSV as an exploratory deposited summary and do not describe its Monte Carlo sign-flip analysis as independently reproduced.
