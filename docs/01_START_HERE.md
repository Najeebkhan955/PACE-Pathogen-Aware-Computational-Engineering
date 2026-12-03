# PACE | Research repository guide and navigation

The PACE repository is organized as a structured research resource for the computational identification, quantitative characterization, and evolutionary design of antimicrobial peptides targeting ESKAPE-associated bacterial pathogens. It brings together source-data provenance, curated peptide records, predictive-model evaluations, candidate sequences, supplementary workbooks, executable analysis scripts, figures, and supporting computational reports.

This guide introduces the repository architecture and provides direct routes to the principal research materials. The numbered S01–S12 collections organize the scientific evidence by analytical topic, while the code, data, results, and documentation directories provide role-based access to the computational resources.

## Recommended entry points

For the fastest route, read the root [README](../README.md) for the study overview, then use this guide to locate the detailed records. The S01–S12 folders are the topic-based scientific collections; `code/`, `data/`, `results/`, `docs/`, and `supplementary/` are the role-based repository areas. These two views are complementary and should be retained.

1. **Research overview:** read the repository README for the PACE framework, principal datasets, modeling strategy, and candidate-design results.
2. **Supplementary workbooks:** browse the supplementary directory for consolidated, reader-friendly tables covering all twelve research collections.
3. **Research figures:** use the [figure inventory](05_FIGURE_INDEX.md) to locate the current S08 candidate-characterization figures and their supporting CSV records.
4. **Detailed research data:** use the numbered S01–S12 folders for the associated CSV files, FASTA sequences, figures, manifests, and phase-specific materials.
5. **Primary computational implementation:** explore code/original_PACE/ and its RUN_ORDER.md guide for the ordered PACE modeling and design workflow.
6. **Supporting analyses:** browse code/analysis/, code/audit/, and code/notebooks/ for phase-specific numerical analyses, verification utilities, and interactive research notebooks.
7. **Derived outputs:** use results/ to locate optimization exports, model metrics, uncertainty analyses, generated-library comparisons, reports, and figures.
8. **Data and reproducibility documentation:** consult [DATA_SOURCES.md](../DATA_SOURCES.md), the [data dictionary](02_DATA_DICTIONARY.md), [source-provenance table](../data/provenance/DATA_SOURCE_PROVENANCE.csv), [attribution guidance](04_ATTRIBUTION_AND_LICENSES.md), and [reproducibility instructions](03_REPRODUCIBILITY.md).

## Navigate by research question

| Research question | Primary collections | Main materials |
|---|---|---|
| Which source datasets and peptide records support PACE? | S01 | Provenance tables, curated MIC and hemolysis records, sequence curation |
| How are antimicrobial peptides recognized computationally? | S02 | Classification predictions, model metrics, external benchmarks |
| How does AMP recognition relate to measured antimicrobial activity? | S03 | Measured activity controls, sequence-grouped predictions, paired comparisons |
| How is quantitative antimicrobial potency modeled? | S04 | Six MIC endpoint regressors, out-of-fold predictions, model metrics |
| How is erythrocyte hemolysis characterized? | S05 | HC₅₀ records, predictions, residual and uncertainty analyses |
| How are sequence representations and external models compared? | S06 | ESM-2, hybrid, composition–length, and QMAP benchmarks |
| How are multi-target and cross-pathogen activity patterns examined? | S07 | Multi-task outputs, pooled/separate endpoint comparisons, measured-spectrum records |
| What are the final PACE-designed peptide candidates? | S08 | Twenty candidate sequences, descriptors, predicted properties, applicability-domain tables |
| How does the evolutionary objective influence candidate search? | S09 | Fitness components, seed runs, objective ablations |
| How do optimization algorithms compare? | S10 | Fixed-weight GA and NSGA-II matched-run records |
| How are generated peptide libraries evaluated? | S11 | HydrAMP and AMPGAN v2 libraries, common-surrogate rescoring |
| Where are the computational scripts and verification records? | S12 and code/ | Analysis scripts, run records, manifests, and research reports |

## Repository structure

- **S01–S12/** — topic-organized supplementary research collections.
- **supplementary/** — consolidated Excel workbooks and the supplementary collection index.
- **data/** — source-provenance records and preserved archives.
- **code/** — primary pipeline, phase-specific analyses, notebooks, audit tools, and integrity utilities.
- **results/** — derived numerical outputs, optimization records, model metrics, figures, and reports.
- **docs/** — data dictionary, reproducibility guidance, attribution information, and scientific interpretation.

Each collection README describes its scientific scope, constituent files, and recommended use. Use the S-series folders when following a research question, and use the role-based directories when locating software, source archives, generated results, or documentation. Avoid moving files out of their collection-specific `DATA/` folders unless a replacement path and all dependent links are updated together. For consistent interpretation, retain the distinction between measured source observations and model-predicted characteristics of newly designed peptides.