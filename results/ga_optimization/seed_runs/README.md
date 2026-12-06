# PACE genetic-algorithm seed-level result archive

This directory preserves the seed-level compressed CSV exports for the primary eight-configuration genetic-algorithm experiment. The archive contains **80 CSV.GZ files: eight named optimization configurations × ten shared random seeds**. Each file is one configuration–seed export; retain its filename to preserve provenance.

## Verified experiment inventory

| Configuration | Description | Files |
|---|---|---:|
| `full` | Full PACE objective | 10 |
| `no_amp_recognition` | Ablation without the AMP-recognition contribution | 10 |
| `no_charge` | Ablation without the charge-related penalty | 10 |
| `no_hemolysis` | Ablation without the hemolysis/selectivity contribution | 10 |
| `no_mean_mic` | Ablation without the mean-MIC contribution | 10 |
| `no_novelty` | Ablation without the novelty contribution | 10 |
| `no_worst_case` | Ablation without the worst-target MIC contribution | 10 |
| `recognition_potency_only` | Recognition-plus-potency configuration | 10 |
| **Total** | **8 configurations × 10 seeds** | **80** |

All eight configurations use the same ten seeds: **7, 29, 41, 73, 101, 131, 173, 211, 257, and 307**. The filenames follow the pattern `<configuration>_seed_<seed>.csv.gz`.

## Scope distinction from supplementary collections S09 and S10

The 80-file archive is the seed-level record for the eight-configuration GA experiment described above. It must not be conflated with the separately documented focused analyses in the numbered supplementary collections:

- **S09** contains a later, focused objective-sensitivity/ablation analysis with five configurations and two seeds (7 and 29), represented by its own phase-specific history, run-summary, and lead files. Its five-by-two design is not the inventory of the 80-file archive.
- **S10** contains a controlled fixed-weight GA versus NSGA-II comparison using ten matched seeds. Those ten matched seeds describe the optimizer comparison, not eight GA configurations multiplied by ten seeds.

Accordingly, the manuscript statement of **eight GA configurations and ten seeds (80 configuration–seed runs)** is supported by the filenames in this directory. S09 and S10 provide distinct, additional analyses and should be cited for their own designs and results. Avoid using the number of CSV files as a substitute for a run-level validation where a manuscript table requires specific numerical outputs.

## File groups and configuration definitions

| Filename pattern | Optimization configuration |
|---|---|
| `full_seed_*.csv.gz` | Full PACE objective, combining the defined recognition, potency, selectivity, and sequence-design terms. |
| `no_amp_recognition_seed_*.csv.gz` | Ablation configuration without the AMP-recognition contribution. |
| `no_charge_seed_*.csv.gz` | Ablation configuration without the charge-related penalty. |
| `no_hemolysis_seed_*.csv.gz` | Ablation configuration without the hemolysis/selectivity contribution. |
| `no_mean_mic_seed_*.csv.gz` | Ablation configuration without the mean-MIC contribution. |
| `no_novelty_seed_*.csv.gz` | Ablation configuration without the novelty contribution. |
| `no_worst_case_seed_*.csv.gz` | Ablation configuration without the worst-target MIC contribution. |
| `recognition_potency_only_seed_*.csv.gz` | Recognition-plus-potency configuration. |

## Analytical use

These exports support examination of evolutionary search behavior, candidate composition, objective values, and run-to-run variation. Interpret them with the matching objective definitions and source analysis. Keep original filenames and compressed files unchanged during downstream comparisons so configuration and seed identities remain traceable.

## Reading compressed files

Python and pandas can read the files directly without manual decompression:

```python
import pandas as pd

df = pd.read_csv("full_seed_29.csv.gz", compression="gzip")
print(df.head())
```
