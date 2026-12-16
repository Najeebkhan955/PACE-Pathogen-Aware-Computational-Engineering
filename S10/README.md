# S10 — Controlled fixed-weight GA versus NSGA-II

## Research overview

S10 contains the controlled comparison of the PACE fixed-weight genetic algorithm and the NSGA-II multi-objective optimization approach. It assembles matched-run summaries, seed-level comparisons, algorithm consistency checks, candidate metrics, and numerical records used to evaluate the two search strategies.

## Contents and analytical role

- **Ten-seed summaries:** aggregate optimization statistics for the evaluated algorithms.
- **Paired comparisons:** run-matched statistical comparisons across defined objective and candidate measures.
- **Archive checks:** validation records for packaged optimization outputs.
- **Cross-algorithm consistency:** summaries describing agreement and differences across repeated runs.
- **History checks:** generation-level integrity and consistency records.
- **Lead metrics:** independently recalculated candidate metrics for selected output sets.
- **Controlled results archive:** packaged source tables and supporting analysis outputs.

The S10 workbook provides a readable summary of the algorithm comparison, while CSV tables and the reconstructed ZIP archive retain detailed numerical evidence. The ZIP is represented in the repository by six tracked parts (`PACE_Phase10B_Controlled_Results.zip.part001` through `.part006`); the standalone ZIP is reconstructed in the audit workspace and is not a separate tracked file. The collection complements S09 by evaluating alternative optimization strategies under the documented matched-budget design.

## Recommended use

Use paired and seed-level records together when describing algorithm behavior. Report the number of runs, comparison metric, and statistical procedure alongside summary results.

## Interpretation and statistical reporting notes

The controlled comparison includes ten matched seeds and 9,000 distinct archived sequences per algorithm and seed. Recalculation of the archived three-dimensional hypervolume values reproduces the reported values to floating-point precision, and the cross-algorithm consistency table reports zero prediction disagreement for the shared sequences.

The paired-comparison table reports exact two-sided sign-flip tests and Benjamini–Hochberg adjustment across 14 comparisons. No comparison has an adjusted q-value below 0.05. Some unadjusted p-values are below 0.05; these should be described as nominal, exploratory differences rather than statistically significant findings after multiplicity correction. Interpret performance by metric and selection policy, not as universal superiority of either optimizer.

The history audit also reports different counts for NSGA-II's final-generation unique count and its final archive unique count (8,881–8,947 versus 9,000 across seeds). Keep these fields distinct; their counting scopes should be defined from the underlying workflow before treating them as interchangeable.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| ten_seed_descriptive_means.csv | 4 | pace_phase10b_verified/ten_seed_descriptive_means.csv | `4dff73279155ced082ebdd5e56967f92f064dd7d9cf05be4e6ceaf9abb3b2378` |
| paired_comparisons_independent.csv | 14 | pace_phase10b_verified/paired_comparisons_independent.csv | `ae809347b4bf6fda54c4d25190dfce7c404b6e37bcf5e5ac7c559aa305e1670b` |
| archive_checks.csv | 20 | pace_phase10b_verified/archive_checks.csv | `d7f286733d9fa6c95e34acee3e21382bf6f1b5d14bdca6d3a2e6c89e52d314ac` |
| cross_algorithm_consistency.csv | 10 | pace_phase10b_verified/cross_algorithm_consistency.csv | `95bff535599eff2530fd9a5554eb3339c4bbfc4ef99751d5f20da22ae97d06f3` |
| history_checks.csv | 20 | pace_phase10b_verified/history_checks.csv | `b980f91846bdfaf4c35fe38bfa7c799eb7e3a12a32f5dcc83ea5aeefcb129a7b` |
| lead_metrics_independently_verified.csv | 40 | pace_phase10b_verified/lead_metrics_independently_verified.csv | `9a704e889ed6425a0bef1731a1bc397f4b2e43daf2cb3f538e73491e7d2c15d2` |
| PACE_Phase10B_Controlled_Results.zip (reconstructed from six tracked parts) |  | PACE_Phase10B_Controlled_Results.zip | `54f5e7472bbd0b638813d4415aabbb68134177500a4ea996ad0ee6cb314517cd` |
| S10_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `285682d9ad4704dd9df13071829a68658e197f47b774cb0b2fb77fa79e47ec3d` |
