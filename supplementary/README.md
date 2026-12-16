# PACE supplementary research materials | S01–S12

The PACE supplementary collection provides a structured, twelve-part record of the datasets, analytical outputs, model evaluations, peptide-design results, and computational resources supporting the Pathogen-Aware Computational Engineering study. Each numbered collection focuses on a defined research theme and is accompanied by an Excel workbook that organizes its principal scientific tables for efficient navigation.

## Collection design and contents

Each S-series folder contains its own README, a DATA directory with the associated detailed research records, and a supplementary workbook distributed through this directory. Depending on the research phase, the supporting files include CSV tables, FASTA sequence libraries, figures, scripts, JSON manifests, and compressed numerical archives.

| Collection | Research focus | Principal contents |
|---|---|---|
| S01 | Source provenance and peptide curation | Dataset provenance, curated sequence records, measured MIC and hemolysis data, cross-reference tables |
| S02 | AMP recognition and external classification | Classification predictions, evaluation metrics, independent external benchmarks, comparator analyses |
| S03 | Measured activity controls | Peptide–pathogen MIC controls, grouped predictions, sequence-matched comparisons, activity-threshold analyses |
| S04 | Quantitative antimicrobial potency | Six MIC endpoint models, out-of-fold predictions, regression metrics, endpoint comparisons |
| S05 | Hemolysis and selectivity modeling | HC₅₀ source records, prediction outputs, model metrics, residual and uncertainty analyses |
| S06 | Sequence representations and quantitative benchmarks | 90-descriptor, composition–length, ESM-2, hybrid, and QMAP evaluation records |
| S07 | Multi-task and cross-pathogen analyses | Masked multi-task predictions, pooled/separate endpoint comparisons, measured activity-spectrum summaries |
| S08 | PACE-designed candidate peptides | Twenty candidate sequences, predicted properties, diversity measures, applicability-domain tables, candidate figures |
| S09 | Evolutionary objective analysis | Genetic-algorithm fitness components, seed-level histories, ablation configurations, candidate summaries |
| S10 | Optimization algorithm comparison | Matched-budget GA and NSGA-II runs, paired comparisons, consistency records, lead metrics |
| S11 | Generative-library comparisons | HydrAMP and AMPGAN v2 sequence libraries, common-surrogate rescoring, sequence properties, novelty and diversity |
| S12 | Computational methods and reproducibility | Phase-specific scripts, independent verification, analysis reports, run logs, file manifests, code archives |

## Workbook directory

The Excel workbooks are intended as the reader-friendly entry point to each collection. They consolidate key tables, organize results by research topic, and provide a practical route to the underlying numerical records.

- [S01_Supplementary_Tables.xlsx](S01_Supplementary_Tables.xlsx)
- [S02_Supplementary_Tables.xlsx](S02_Supplementary_Tables.xlsx)
- [S03_Supplementary_Tables.xlsx](S03_Supplementary_Tables.xlsx)
- [S04_Supplementary_Tables.xlsx](S04_Supplementary_Tables.xlsx)
- [S05_Supplementary_Tables.xlsx](S05_Supplementary_Tables.xlsx)
- [S06_Supplementary_Tables.xlsx](S06_Supplementary_Tables.xlsx)
- [S07_Supplementary_Tables.xlsx](S07_Supplementary_Tables.xlsx)
- [S08_Supplementary_Tables.xlsx](S08_Supplementary_Tables.xlsx)
- [S09_Supplementary_Tables.xlsx](S09_Supplementary_Tables.xlsx)
- [S10_Supplementary_Tables.xlsx](S10_Supplementary_Tables.xlsx)
- [S11_Supplementary_Tables.xlsx](S11_Supplementary_Tables.xlsx)
- [S12_Supplementary_Tables.xlsx](S12_Supplementary_Tables.xlsx)

## How the collections connect

The S01 source and curation records establish the input data context. S02 and S03 document AMP recognition and measured activity controls. S04 and S05 describe the quantitative potency and hemolysis models. S06 and S07 extend the analysis through representation benchmarking and multi-target modeling. S08 presents the selected PACE peptide candidates. S09 and S10 document the evolutionary objective and optimization-method comparisons, while S11 provides comparative generated-library analyses. S12 consolidates the computational scripts, verification records, and phase-specific research resources.

## Navigation and data access

Use the [SUPPLEMENTARY_INDEX.csv](../SUPPLEMENTARY_INDEX.csv) for a machine-readable overview of collection titles and workbook locations. Each collection README lists its detailed files and provides a topic-specific description. The corresponding DATA directories contain the numerical records and supporting materials for research reuse.

For dataset origin and source context, consult [DATA_SOURCES.md](../DATA_SOURCES.md) and [the provenance table](../data/provenance/DATA_SOURCE_PROVENANCE.csv). For file verification and archive restoration, follow the [reproducibility guide](../docs/13_ENVIRONMENT_AND_EXECUTION.md). For source attribution and reuse, see [the attribution guide](../docs/04_ATTRIBUTION_AND_LICENSES.md).

**Evidence convention:** experimental source measurements and model-derived properties of the 20 computationally designed PACE peptides are identified as separate evidence types throughout the collection.