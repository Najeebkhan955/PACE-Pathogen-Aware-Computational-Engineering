# PACE computational code and research software

The code directory is the central location for executable computational resources supporting the PACE research framework. Use `original_PACE/` for the primary ordered workflow, `analysis/` for phase-specific analyses, and the dedicated audit and notebook folders for their respective supporting tasks. Its structure separates the primary end-to-end peptide-design workflow from phase-specific analysis programs, interactive research notebooks, independent audit utilities, and repository-integrity tools. This role-based organization makes it easier to identify the appropriate program for each research stage and to trace scripts to their associated data and results.

## Directory architecture

| Location | Purpose and contents | Typical use |
|---|---|---|
| original_PACE/ | Main PACE implementation, including source-data curation, sequence feature generation, AMP classification, MIC and HC₅₀ regression, genetic-algorithm optimization, candidate selection, figure generation, and supplementary workbook production. | Execute and inspect the principal computational workflow. |
| analysis/ | Phase-organized analytical scripts supporting benchmarking, comparative rescoring, residual analysis, independent verification, and figure generation. | Reproduce or extend supplementary analyses. |
| audit/ | Standalone programs for checking numerical outputs, data structure, and consistency of deposited research records. | Run focused analytical and repository audits. |
| notebooks/ | Jupyter and Colab notebooks for exploratory analyses, model comparisons, generative-library work, and interactive research. | Review the documented computational experiments. |
| Repository utilities | Checksum verification, repository-manifest verification, tracked-file manifest coverage, supplementary-index target checks, notebook JSON validation, and multipart archive reconstruction. | Verify deposited files, index links, notebook structure, and packaged numerical archives. |

## Recommended navigation order

1. Start with `original_PACE/RUN_ORDER.md` before executing the primary pipeline.
2. Use the phase-specific README files in `analysis/` to locate supporting analyses.
3. Use `audit/` for independent checks and `notebooks/` for interactive exploration.
4. Run repository integrity utilities from the repository root, as described in `docs/03_REPRODUCIBILITY.md`.

Keep original workflow scripts, phase-specific analysis scripts, notebooks, and integrity utilities in their existing role-based locations. Avoid duplicating executable scripts across folders; link to the canonical implementation instead.

## Primary computational workflow

The original PACE implementation follows a modular sequence: source-data validation and curation; 90-feature sequence representation; AMP-recognition model development; pathogen-associated MIC and hemolysis regression; integrated candidate scoring; evolutionary sequence optimization; lead selection; and generation of research figures and supplementary workbooks. Detailed command order, input locations, output locations, and execution examples are provided in original_PACE/RUN_ORDER.md.

## Analysis and research records

The analysis directory groups supporting programs by research phase, making it straightforward to connect a benchmark or verification script with the corresponding S01–S12 collection. The notebooks directory preserves interactive computational records, while the audit directory keeps independent inspection tools separate from the main model-development code.

## Integrity and reuse

Run repository-level verification utilities from the repository root. Consult the data dictionary, source-provenance table, attribution guidance, and relevant phase README before reusing a script or derived table. Keep source measurements, model predictions, and optimization outputs clearly identified in downstream analyses.