# PACE genetic-algorithm optimization results

This directory contains the derived computational outputs from the PACE genetic-algorithm search, including run-level summaries, selected candidate records, objective-component analyses, paired comparisons, novelty and sequence-similarity summaries, and ranking assessments. It is the central results location for reviewing the behavior and outputs of the evolutionary peptide-design workflow.

## Directory structure

- **Run and lead summaries:** CSV tables describing optimization runs, selected candidate sets, recalculated lead metrics, and summary statistics across seeds and selection policies.
- **Objective-ablation results:** comparisons of the full optimization objective with configurations in which selected fitness components are evaluated separately.
- **Paired statistical comparisons:** seed-matched numerical comparisons and associated statistical summaries.
- **Sequence novelty and overlap:** tables describing sequence-level similarity, reference overlap, and candidate diversity.
- **Ranking and stress diagnostics:** candidate ordering and complementary analyses of ranking behavior under specified evaluation conditions.
- **seed_runs/:** compressed seed-level CSV exports from the full objective and named ablation configurations.

## Scientific role

The PACE genetic algorithm integrates AMP-recognition scores, quantitative MIC estimates, modeled hemolysis/selectivity, and sequence-related design criteria into an evolutionary candidate-search process. The files in this directory retain both aggregate summaries and detailed run-level records, enabling the optimization process to be examined at multiple levels.

## Related collections

S09 contains the objective-component and ablation analyses; S10 contains the matched-budget GA and NSGA-II comparison; S08 contains the final 20-candidate collection. The separate results/generative_benchmarks/ directory is reserved for generated-library comparisons and is maintained independently from GA seed-run outputs.

## Recommended workflow

Start with the summary tables, then use seed-level exports and the S09/S10 supplementary collections to examine individual configurations and repeated runs. Preserve the original seed identifiers and filenames when loading compressed CSV records.