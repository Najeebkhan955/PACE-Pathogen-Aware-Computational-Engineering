# Genetic-algorithm optimization results

This directory contains derived outputs from the PACE genetic-algorithm optimization and ablation analyses.

## Directory structure

- The CSV files directly in this directory contain run summaries, lead-selection summaries, paired statistical comparisons, novelty-overlap checks, post-hoc screening summaries and rank-stress diagnostics.
- `lead_summary_recalculated.csv` contains recalculated summaries of the selected lead sets across seeds, algorithms and selection policies.
- `seed_runs/` contains the compressed seed-level optimization exports. Its README documents the full-objective and objective-ablation filename groups.

## Interpretation

These files describe computational optimization and model-guided candidate selection. Predicted MIC, selectivity and AMP-probability values are not experimental assay results. Interpret seed-level exports together with the corresponding S09/S10 supplementary methods, configuration definitions and statistical comparisons. The separate `results/generative_benchmarks/` directory contains cross-library generative benchmark summaries and is kept separate because it evaluates generated libraries rather than the GA seed-run outputs.
