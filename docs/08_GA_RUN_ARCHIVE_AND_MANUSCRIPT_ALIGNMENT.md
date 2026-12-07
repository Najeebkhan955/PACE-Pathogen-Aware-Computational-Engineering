# Genetic-algorithm run archive and manuscript alignment

## Verified archive inventory

The repository contains 80 compressed seed-level GA result files under [`results/ga_optimization/seed_runs/`](../results/ga_optimization/seed_runs/). Filename enumeration confirms eight configuration prefixes, each represented by the same ten random seeds. This supports the manuscript description of **eight GA configurations × ten seeds = 80 configuration–seed runs**.

| Configuration | Number of seed exports |
|---|---:|
| Full PACE objective | 10 |
| No AMP recognition | 10 |
| No charge | 10 |
| No hemolysis/selectivity | 10 |
| No mean MIC | 10 |
| No novelty | 10 |
| No worst-case MIC | 10 |
| Recognition + potency only | 10 |
| **Total** | **80** |

The shared seed set is **7, 29, 41, 73, 101, 131, 173, 211, 257, and 307**. The files are named `<configuration>_seed_<seed>.csv.gz`; the per-directory README provides the complete configuration mapping.

## Important distinction: the 80-run archive versus S09 and S10

The 80-file archive and the focused supplementary analyses are related to GA optimization but are not interchangeable experimental designs:

- **Primary eight-configuration archive:** eight configurations × ten shared seeds = 80 configuration–seed exports. These are stored in `results/ga_optimization/seed_runs/`.
- **S09 focused objective-ablation analysis:** five configurations × two seeds (7 and 29), with 10 run summaries, 450 history records, and 200 candidate records. This is a separate sensitivity analysis with its own phase-specific files.
- **S10 optimizer comparison:** ten matched seeds comparing fixed-weight GA with NSGA-II. This is an algorithm comparison, not an eight-configuration ablation matrix.

The prior documentation described the seed archive as being traceable to “configuration summaries in the S09/S10 supplementary materials,” which could incorrectly imply that S09 or S10 directly documents all 80 archive runs. This guide and the seed-archive README now explicitly separate those scopes.

## Recommended manuscript wording

“Eight genetic-algorithm objective configurations were evaluated across ten shared random seeds, yielding 80 configuration–seed runs. The corresponding compressed seed-level result exports are archived in `results/ga_optimization/seed_runs/`. Separate focused objective-sensitivity and optimizer-comparison analyses are reported in Supplementary Collections S09 and S10, respectively.”

Use this wording only for the primary archive experiment. Report S09's five-configuration/two-seed design and S10's ten-seed GA-versus-NSGA-II comparison separately when describing those analyses.

## Verification boundary

This inventory confirms the complete configuration-by-seed filename matrix. The compressed CSV.GZ exports preserve run-level candidate-pool records; they should not be assumed to contain every candidate-level prediction cache or full generation history unless those records are present in the individual files. Filename counts alone do not establish that every run completed successfully or that every manuscript summary can be regenerated. Those claims require content-level validation against the relevant run outputs and analysis source.
