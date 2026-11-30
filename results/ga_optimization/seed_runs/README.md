# Genetic-algorithm seed-run exports

This directory stores the compressed CSV exports (`.csv.gz`) produced by the multi-seed genetic-algorithm objective-ablation experiments.

## File groups

- `full_seed_*.csv.gz` — full objective configuration.
- `no_amp_recognition_seed_*.csv.gz` — ablation without AMP-recognition contribution.
- `no_charge_seed_*.csv.gz` — ablation without charge penalty.
- `no_hemolysis_seed_*.csv.gz` — ablation without hemolysis/selectivity contribution.
- `no_mean_mic_seed_*.csv.gz` — ablation without mean-MIC contribution.
- `no_novelty_seed_*.csv.gz` — ablation without novelty contribution.
- `no_worst_case_seed_*.csv.gz` — ablation without worst-case MIC contribution.
- `recognition_potency_only_seed_*.csv.gz` — recognition-plus-potency configuration.

The numeric suffix identifies the random seed. Keep each file compressed and preserve its original filename so it can be matched to the corresponding configuration and seed in the summary tables and analysis scripts.

## Interpretation and reproducibility

These files are optimization-run exports, not experimental assay measurements. They contain model-guided search outputs and should be interpreted together with the configuration definitions, paired-seed comparisons and multiple-testing results in the S09/S10 supplementary materials. They do not establish that generated peptide candidates have measured antimicrobial activity.

To inspect an individual file with Python:

```python
import pandas as pd

df = pd.read_csv("full_seed_29.csv.gz", compression="gzip")
print(df.head())
```
