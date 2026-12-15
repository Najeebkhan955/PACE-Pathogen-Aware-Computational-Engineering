# PACE research repository: start here

PACE is a computational study of antimicrobial-peptide (AMP) recognition, activity modeling, and sequence design for ESKAPE-associated bacterial pathogens. This repository brings together source-data records, curated peptide and activity tables, model evaluations, optimization outputs, candidate sequences, figures, notebooks, and supplementary workbooks.

The repository is organized in two complementary ways. The S01–S12 collections group materials by scientific question; the code/, data/, results/, docs/, and supplementary/ directories group them by function. Use the numbered collections to follow the evidence for a research topic and the role-based directories to locate software, inputs, outputs, and guidance.

## A practical reading route

1. **Study overview:** Read the [main README](../README.md) for the research question, computational design, headline evaluations, and candidate output.
2. **Data origins and definitions:** Consult [DATA_SOURCES.md](../DATA_SOURCES.md), the [data dictionary](02_DATA_DICTIONARY.md), and the [source-provenance table](../data/provenance/DATA_SOURCE_PROVENANCE.csv). These documents explain where input records originated and how endpoints are represented.
3. **Scientific evidence:** Browse S01–S12 for the datasets, tables, figures, and phase-specific records supporting each research component.
4. **Implementation:** Read [RUN_ORDER.md](../code/original_PACE/RUN_ORDER.md) before attempting the primary pipeline. Supporting analyses, notebooks, and audit utilities are grouped under code/analysis/, code/notebooks/, and code/audit/.
5. **Reported outputs:** Use results/ and the [figure inventory](05_FIGURE_INDEX.md) to locate numerical exports, optimization records, figures, and supporting tables.
6. **Study execution and computational checks:** Read the [study methods and computational checks guide](03_RESEARCH_METHODS_AND_COMPUTATIONAL_CHECKS.md) before running scripts. It describes available environments, verification commands, stored research files, and dependencies or artifacts that may not be included.

## Find material by research question

| Research question | Collection | Principal contents |
|---|---|---|
| Which peptide and activity records were assembled? | S01 | Dataset provenance, curation decisions, sequence records, MIC and hemolysis tables |
| How well does the classifier recognize AMP sequences? | S02 | Held-out and external predictions, metrics, and benchmark records |
| How does AMP recognition relate to measured activity? | S03 | Measured peptide–pathogen controls and prediction comparisons |
| How is antimicrobial potency estimated? | S04 | Six pathogen-associated MIC endpoints, out-of-fold predictions, and model metrics |
| How is erythrocyte hemolysis modeled? | S05 | HC₅₀ records, predictions, residual summaries, and uncertainty analyses |
| How are sequence representations compared? | S06 | ESM-2, hybrid, composition–length, and QMAP benchmarks |
| How are cross-target activity patterns examined? | S07 | Multi-task, pooled-species, species-associated, and measured-spectrum analyses |
| Which sequences did PACE prioritize? | S08 | Twenty designed sequences, predicted properties, ranking, diversity, and applicability-domain records |
| How does the GA objective affect search? | S09 | Fitness-component analyses, objective ablations, and seed-level sensitivity records |
| How do optimization approaches compare? | S10 | Fixed-weight genetic algorithm and NSGA-II comparison records |
| How were external generated libraries assessed? | S11 | HydrAMP and AMPGAN v2 libraries and common-surrogate rescoring |
| Where are scripts and integrity records? | S12 and code/ | Research scripts, run records, manifests, and verification utilities |

## Directory map

- **S01/–S12/** — twelve topic-based collections of scientific data, results, figures, and phase materials.
- **supplementary/** — consolidated Excel workbooks and the supplementary index.
- **data/** — source-provenance records and source-data packages.
- **code/** — the primary PACE implementation, supporting analyses, notebooks, audit utilities, and repository checks.
- **results/** — derived tables, model metrics, optimization exports, uncertainty analyses, figures, and reports.
- **docs/** — study navigation, data definitions, study execution and computational check instructions, attribution information, and interpretation notes.

Each collection README describes its scope and constituent files. Keep the numbered collections intact when navigating or citing the research record. Avoid moving files out of collection-specific DATA/ folders unless all references, manifests, and dependent scripts are updated together.

## How the computational workflow fits together

PACE proceeds from source-data curation to sequence representation, model evaluation, and candidate search:

1. **Curation:** peptide sequences and activity records are assembled from documented resources, with provenance and eligibility information retained.
2. **Sequence representation:** the primary feature engine calculates the documented 90 sequence-level descriptors.
3. **AMP recognition:** a classifier estimates whether a sequence resembles an antimicrobial peptide.
4. **Activity and hemolysis estimation:** separate models estimate pathogen-associated MIC endpoints and HC₅₀.
5. **Evolutionary search:** the genetic algorithm combines modeled properties and sequence constraints to explore candidate sequences.
6. **Candidate characterization:** selected sequences are described using predicted properties, similarity, diversity, and applicability-domain records.
7. **Comparative analyses:** supplementary work evaluates alternative representations, modeling strategies, optimization settings, and generated peptide libraries.

This describes the analysis workflow developed for this study. Execution of individual stages depends on the input datasets, software packages, and model files specified in the project instructions. Consult RUN_ORDER.md and the methods guide for information about inputs, fitted models, and environment requirements.

## Interpreting the evidence

Three kinds of records appear in this repository and must not be treated as interchangeable:

- **Source measurements** are values reported in the underlying experimental datasets, such as observed MIC or hemolysis records.
- **Model outputs** are estimates generated by trained classifiers or regression models. Their performance must be interpreted in light of the relevant held-out, cross-validation, or external evaluation design.
- **Designed candidates** are sequences proposed by computational search. Their predicted MIC, HC₅₀, and selectivity values are hypotheses for experimental testing, not evidence of measured antimicrobial activity.

The six MIC model endpoints are pathogen-associated groupings defined by the study's curation and modeling protocol. Interpret them using the endpoint definitions in the data dictionary and provenance documentation; do not assume that they represent six identical or fully independent biological assays.

## Computational checks and file integrity

Run repository-level verification commands from the repository root, following [docs/03_RESEARCH_METHODS_AND_COMPUTATIONAL_CHECKS.md](03_RESEARCH_METHODS_AND_COMPUTATIONAL_CHECKS.md). Depending on the check, these utilities can establish whether deposited files match recorded checksums, whether manifests and supplementary indexes are internally consistent, and whether notebooks and Python files pass specified structural checks.

A passing integrity or continuous-integration workflow does **not**, by itself, demonstrate that every model can be retrained or that all scientific results have been independently regenerated. The repository distinguishes verified files from unresolved or unavailable historical artifacts. Do not reconstruct missing outputs from summaries or replace original records with newly generated substitutes; consult the relevant audit report for the scope of each verification.

## Data reuse and citation

Before reusing a dataset, script, or result, check its source, license, endpoint definition, and processing history. The [attribution and licensing guide](04_ATTRIBUTION_AND_LICENSES.md), [source-provenance table](../data/provenance/DATA_SOURCE_PROVENANCE.csv), and [citation guidance](../CITATION.md) provide the relevant starting points. When citing the repository, identify the exact commit or release used so readers can locate the same version of the research record.
