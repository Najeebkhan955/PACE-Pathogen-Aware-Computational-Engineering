# PACE | Data dictionary and scientific reporting conventions

This data dictionary provides a common reference for the variables, model outputs, evaluation metrics, and computational concepts used across the PACE research collections. It is intended to support consistent reading of the supplementary workbooks, CSV tables, FASTA files, and analysis outputs.

The exact column names and preprocessing definitions are retained in the relevant source tables and analysis scripts. Where a variable is specific to an individual model or analysis phase, the associated collection README and workbook provide the closest contextual reference.

## Core sequence and activity variables

| Variable or concept | Interpretation and reporting use |
|---|---|
| Peptide sequence | Canonical amino-acid sequence used as a molecular record and sequence-level identifier. |
| Length | Number of amino-acid residues in a peptide sequence. |
| Estimated net charge | Sequence-derived charge under the stated pH and pKₐ assumptions. |
| Amino-acid composition | Fraction or count of each residue type in a peptide sequence. |
| MIC (µM) | Minimum inhibitory concentration reported from a source experiment or generated as a model prediction, as identified in the record. |
| log₁₀ MIC (µM) | Base-10 transformed MIC concentration; the original concentration scale is recovered by exponentiation. |
| HC₅₀ (µM) | Concentration associated with 50% erythrocyte hemolysis, measured or predicted as labeled. |
| log₁₀ HC₅₀ (µM) | Base-10 logarithm of HC₅₀ concentration. |
| Computational selectivity ratio (cSI) | Predicted HC₅₀ divided by the geometric mean of the six predicted MIC values. |

## Classification and regression metrics

| Metric | Interpretation |
|---|---|
| ROC–AUC | Area under the receiver operating characteristic curve for a specified classification cohort. |
| PR–AUC | Area under the precision–recall curve, interpreted in relation to evaluation-cohort prevalence. |
| Accuracy | Fraction of evaluated records assigned the correct class at the stated decision threshold. |
| Precision | Fraction of positive predictions that are positive according to the reference labels. |
| Recall / sensitivity | Fraction of reference-positive records identified by the classifier. |
| Specificity | Fraction of reference-negative records identified as negative. |
| F1-score | Harmonic mean of precision and recall. |
| R² | Coefficient of determination for quantitative prediction. |
| RMSE | Root-mean-square prediction error, expressed in the endpoint's units. |
| MAE | Mean absolute prediction error, expressed in the endpoint's units. |
| OOF | Out-of-fold prediction generated for records held out from the corresponding model fit during cross-validation. |
| BH-FDR | Benjamini–Hochberg false-discovery-rate adjustment applied to a family of statistical tests. |

## Sequence design and model-comparison terminology

| Term | Interpretation |
|---|---|
| GA | Weighted genetic-algorithm sequence optimization. |
| NSGA-II | Nondominated sorting genetic algorithm II, used for multi-objective optimization comparisons. |
| Fitness function | Numerical objective used to rank or select sequences during evolutionary search. |
| Objective ablation | Comparative optimization configuration in which a selected fitness component is omitted. |
| Applicability domain | Descriptor-space proximity to the model's training data, evaluated using a defined distance or threshold procedure. |
| 3-mer Jaccard similarity | Similarity between sets of contiguous amino-acid triplets. |
| ESM-2 | Protein language model used to derive contextual sequence representations. |
| Hybrid representation | Feature set combining sequence-derived descriptors with pretrained model representations. |
| QMAP | Quantitative antimicrobial-peptide prediction framework included in the comparative benchmark collection. |

## Data-record structure and evidence labels

A row may represent a peptide sequence, a peptide–pathogen observation, a measurement replicate, a model prediction, a resampled evaluation record, or an evolutionary candidate. Row counts therefore describe the record unit of the corresponding table and should be interpreted using its dataset definition.

When presenting results, identify whether a value is an experimental source measurement, a curated analytical label, a model prediction, or an optimization score. This distinction is especially important for MIC, HC₅₀, and selectivity values reported for the 20 computationally designed PACE candidates.

## Related references

Use DATA_SOURCES.md for dataset origin and endpoint definitions, the S01–S12 README files for collection-specific context, and the relevant code documentation for feature calculation and model-specific variable definitions.