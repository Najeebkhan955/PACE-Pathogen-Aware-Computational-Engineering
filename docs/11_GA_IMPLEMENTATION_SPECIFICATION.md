# PACE genetic-algorithm implementation and run provenance

## Original implementation semantics

`code/original_PACE/05_design_ga.py` implements a fixed-weight scalar-fitness genetic algorithm. Each candidate receives one scalar score; tournament selection ranks candidates by that score. This implementation is not NSGA-II and is not a Pareto-front optimizer. NSGA-II is a separate comparator in the study.

## Scalar fitness as implemented

The script computes the following quantities for each sequence:

- `p_amp`: mean positive-class probability across the fitted AMP-classifier ensemble.
- `mic_mean`: arithmetic mean of the six predicted pathogen-associated MIC outputs.
- `mic_worst`: maximum of the six predicted MIC outputs (the least favourable/highest predicted MIC endpoint).
- `hc50`: predicted HC₅₀ output.
- `ti = hc50 - mic_mean`: modeled selectivity difference on the model-output scale.
- `sim`: maximum Jaccard similarity of 3-mer sets against the known-peptide novelty pool.
- `charge`: calculated net charge using the feature engine's default pH (7.4).

The scalar objective is:

```text
fitness = 2.0*p_amp
        - 1.0*mic_mean
        - 0.5*mic_worst
        + 0.6*clip(ti, -2, 4)
        - 2.0*max(0, sim - 0.55)
        - 0.35*max(0, abs(charge - 6) - 3)
```

The script uses fixed coefficients. They are not dynamically optimized and are not a multi-objective weight vector. The `ti` and MIC terms are combined exactly as the original implementation specifies; this documentation does not rescale or reinterpret the model outputs.

## Search operators and execution settings in this script

| Setting | Source-code value |
|---|---:|
| NumPy random generator | `default_rng(7)` |
| Population | 240 |
| Generations | 45 |
| Elites retained per generation | 24 |
| Tournament size | 3 |
| Crossover probability | 0.60 |
| Mutation probability after parent selection | 0.90 |
| Sequence length | 12–30 residues |
| Allowed alphabet | `ADEFGHIKLNPQRSTVWY` |

For sequences strictly between the length bounds, mutation selects substitution, insertion, and deletion branches with probabilities 0.70, 0.15, and 0.15, respectively. Substitution changes one to three randomly selected residues. At the minimum length, substitutions are forced; at the maximum length, insertion is unavailable and the remaining branch outcomes delete a residue. Crossover joins a non-empty prefix from one parent to a non-empty suffix from another, then truncates or extends the child to the allowed length range. The script has a fixed generation count and no fitness-based early-stopping condition.

## Candidate filtering in the original script

After sorting the evaluated cache by scalar fitness, the script applies sequential filters:

1. AMP probability at least 0.90.
2. Worst predicted MIC no greater than `log10(32)`.
3. Modeled selectivity difference `ti` at least 1.0.
4. Maximum 3-mer Jaccard similarity below 0.55.
5. The script exports up to 25 prioritized rows as `designed_leads.csv`.

The separate manuscript-level 20-candidate PACE library is not interchangeable with the intermediate 25-row export. Preserve the original 25-row output and the final 20-candidate research record as distinct artifacts.

## Distinct GA study designs

| Record | Design | Correct interpretation |
|---|---|---|
| Primary archive | Eight configurations × ten shared seeds = 80 configuration–seed exports | Primary eight-configuration experiment in `results/ga_optimization/seed_runs/` |
| S09 | Five configurations × two seeds = 10 runs | Separate focused objective-sensitivity analysis |
| S10 | Ten matched seeds | Separate fixed-weight GA versus NSGA-II comparison |

The primary study record also reports **480 screening assessments** and **42 paired statistical comparisons** for the 8 × 10 design. These are preserved study summaries; exact regeneration of each paired comparison requires its corresponding paired observations and documented test settings. The deposited `GA_run_summary.csv` contains 80 configuration–seed rows: `unique_scored` ranges from 9,257 to 9,338, `feasible_hard_filters` from 9 to 6,313, and `n_diverse_leads` from 7 to 20 across runs. `GA_posthoc_screening_summary.csv` contains 480 rows spanning six named screening profiles for the 80 runs; `GA_exploratory_paired_tests.csv` contains the 42 paired-comparison rows. These are summaries of deposited outputs, not newly executed calculations. The manuscript-level 20 prioritized PACE candidates remain a distinct final collection in S08.

The canonical 10-seed primary experiment execution workflow is embedded in `code/notebooks/PACE_PhaseB_GA_10Seed_Ablation_Colab.ipynb`. It uses shared model-fitting context and checkpointing. A separately maintained standalone runner is not deposited. The 80 compressed seed exports preserve run-level candidate-pool records, but they should not be assumed to include full generation histories or candidate-level prediction caches unless those fields are actually present in the corresponding files.

## Reproducibility boundary

The script-level settings above describe `05_design_ga.py`; they must not be automatically attributed to the separate 8 × 10 notebook experiment, S09, or S10. Use each experiment's own notebook, configuration record, archived output and supplementary documentation. This specification is source-code documentation and does not claim that the 80-run computation has been freshly re-executed.
