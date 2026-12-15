# PACE computational code

This directory contains the software used to implement the PACE workflow and inspect its supporting analyses. The code is separated by purpose: original_PACE/ holds the primary research pipeline, analysis/ contains phase-specific analytical scripts, notebooks/ preserves interactive work, and audit/ contains focused checks of research outputs. Repository-level integrity utilities support validation of the deposited files and indexes.

The separation is deliberate. A script that generates a model output, a script that evaluates a supplementary comparison, and a utility that checks file integrity answer different questions. Keeping those roles distinct makes it easier to trace a reported result to its implementation without confusing scientific analysis with repository maintenance.

## Directory guide

| Location | Contents | When to use it |
|---|---|---|
| original_PACE/ | Source-data curation, sequence feature generation, AMP classification, MIC and HC₅₀ regression, genetic-algorithm optimization, candidate selection, and reporting. | Inspect the primary PACE workflow and its intended execution order. |
| analysis/ | Phase-specific programs for benchmarks, comparative rescoring, residual analysis, verification, and figure generation. | Trace a supporting analysis to its associated S01–S12 collection. |
| audit/ | Standalone checks of numerical outputs, data structure, and consistency among deposited research records. | Run a focused audit without treating it as model training. |
| notebooks/ | Jupyter and Colab notebooks for exploratory work, model comparisons, and generative-library analyses. | Review interactive analysis records and their documented execution context. |
| Repository-level utilities | Checksum and manifest checks, manifest-coverage validation, supplementary-index validation, notebook validation, and large split-file verification or assembly. | Check the integrity and organization of the deposited repository. |

## Recommended inspection order

1. Read original_PACE/RUN_ORDER.md before attempting to execute the primary pipeline.
2. Check the relevant phase README in analysis/ before running a supporting script.
3. Inspect the corresponding S01–S12 collection to identify the input records and reported outputs associated with that analysis.
4. For notebooks, check the recorded package versions, input paths, and execution notes before assuming that the notebook is self-contained.
5. Run project verification utilities from the repository root, following docs/03_RESEARCH_METHODS_AND_COMPUTATIONAL_CHECKS.md.

## Primary workflow

The primary implementation is modular. Its documented stages include source-data validation and curation; calculation of the 90 sequence-level descriptors; AMP-recognition model development; pathogen-associated MIC and hemolysis regression; integrated candidate scoring; genetic-algorithm optimization; candidate selection; and production of figures and supplementary workbooks.

The intended order, required inputs, expected outputs, and execution examples are recorded in original_PACE/RUN_ORDER.md. Treat that file as the execution entry point rather than inferring script order from filenames.

## Supporting analyses and notebooks

The analysis/ directory contains scripts associated with specific research phases. Use the phase documentation and linked supplementary collection to establish what each script evaluates and which output it is expected to produce. The notebooks/ directory preserves interactive computational records; a notebook's presence should not be taken as proof that it can run without the original data, model artifacts, and software environment.

The audit/ directory is separate from the modeling workflow. Its utilities inspect deposited records and consistency conditions; they do not replace the underlying scientific analysis or establish biological validity.

## Running integrity checks

Run repository-level checks from the root of the cloned repository, not from inside code/. The commands and their scope are documented in docs/03_RESEARCH_METHODS_AND_COMPUTATIONAL_CHECKS.md. Depending on the utility, a successful check may confirm file hashes, manifest coverage, supplementary-index targets, notebook structure, Python syntax, or integrity of large study files.

These checks answer specific software and data-integrity questions. They do not establish that all all earlier model-training stages can be rerun, that every unavailable artifact has been recovered, or that computationally designed peptides have experimental activity.

## Data handling and reuse

Before using a script or output, identify whether its inputs are source measurements, curated records, model predictions, or optimization products. Preserve those distinctions in downstream analyses and manuscript descriptions. Consult the data dictionary, source-provenance table, attribution guidance, and relevant phase README before reusing third-party data or software.

Avoid maintaining duplicate copies of executable scripts. Where a historical copy is retained as part of a supplementary research record, treat it as an historical research record and use the documented canonical implementation for current navigation. Do not overwrite original scientific outputs or supplementary files during routine code cleanup.
