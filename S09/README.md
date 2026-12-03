# S09 — Evolutionary design and objective ablation

## Research overview

S09 documents the genetic-algorithm optimization strategy and the contribution of individual fitness-function components. The collection brings together objective-sensitivity summaries, search trajectories, multi-seed ablation outputs, selected candidate records, and model-provenance information.

## Contents and analytical role

- **Objective sensitivity:** comparative contributions of the defined optimization terms.
- **Search trajectories:** generation-level records describing candidate-population evolution and objective values.
- **Multi-seed ablations:** run histories and summary tables for the full objective and alternative component configurations.
- **Candidate-level outputs:** peptide records retained from evaluated optimization runs.
- **Configuration summaries:** machine-readable definitions and metadata describing evaluated objective settings.
- **Model provenance:** records connecting optimization outputs with prediction models used to calculate fitness.

The workbook presents central objective-ablation comparisons, while CSV and JSON records provide seed-level, generation-level, and candidate-level detail. S09 is the main reference for understanding how PACE combines AMP recognition, predicted potency, modeled selectivity, sequence novelty, and charge-related criteria during evolutionary search.

## Recommended use

Interpret each ablation together with its named configuration and seed. Use run summaries for aggregate comparisons and history files for detailed examination of optimization behavior.

## Interpretation notes

The archived Phase 9 ablation contains five objective configurations evaluated with seeds 7 and 29. In the supplied sensitivity table, both the novelty-hinge and charge-hinge terms have zero non-zero contributions. Consistent with this, the full-objective and no-novelty runs retain identical selected-lead sequences for both seeds, and their generation-level records agree apart from the arm label. These results indicate that the novelty hinge was inactive under the tested settings; they do not demonstrate an independent benefit from that term. The current ablation set also does not include a separate no-charge arm, so the charge contribution has not been isolated by a dedicated ablation.

When reporting these results, identify the two-seed scope and describe the measured contributions rather than implying that every configured fitness term was active.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| phase1_objective_sensitivity.csv | 6 | pace_reanalysis/phase1_objective_sensitivity.csv | `7c55faa06c4e86930d88299eccd94f29f197465218438450e9fe0117d753a182` |
| phase3_neutral_ga_length_trajectories.csv | 4500 | pace_reanalysis/phase3_neutral_ga_length_trajectories.csv | `28d194cd5547a9cff7ca352a9b4b3658a72bc9a9314c68d9e4fb3bed5020a923` |
| phase9_ablation_history.csv | 450 | PACE_Phase9_Full_GA_Colab_Results (1).zip::phase9_ablation_history.csv | `583fc5497b28a14429f8751cea4534cf42ea1f10b0c43508f83e51de72aa95ad` |
| phase9_ablation_run_summary.csv | 10 | PACE_Phase9_Full_GA_Colab_Results (1).zip::phase9_ablation_run_summary.csv | `6ffc8ffd2bef9a41e74686c8a8fa63bb115bc80fc7890bce11853e265967cc79` |
| phase9_ablation_leads.csv | 200 | PACE_Phase9_Full_GA_Colab_Results (1).zip::phase9_ablation_leads.csv | `ec7654c337ff3edd82b0b79234d0785b67adfa54a729ea4abb891856d997bee5` |
| phase9_ablation_summary.json |  | PACE_Phase9_Full_GA_Colab_Results (1).zip::phase9_ablation_summary.json | `8d6cebb914f0ec6c87e273e1448acf0f23c03d3de6278cabe07c4c83be24c9e4` |
| full_protocol_model_provenance.json |  | PACE_Phase9_Full_GA_Colab_Results (1).zip::full_protocol_model_provenance.json | `de1d25e2393104b2bc9c9fe405592a218e89e64f1891403a7a89ca5e36291380` |
| S09_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `2b91a34bcbd7b671b7dd510e93966d78edf2dffc5bb88088a6f5ede58441339c` |
