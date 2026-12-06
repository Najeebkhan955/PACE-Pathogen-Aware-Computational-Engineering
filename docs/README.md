# PACE documentation hub

This directory contains the core documentation for navigating, interpreting, and reproducing the PACE computational research repository. Use this page as the entry point when you need a specific technical guide.

## Documentation map

| Guide | Purpose | Recommended use |
|---|---|---|
| [01 — Start here](01_START_HERE.md) | Repository architecture and research-navigation map | Begin here to locate collections, code, data, and results |
| [02 — Data dictionary](02_DATA_DICTIONARY.md) | Variable definitions, metrics, and evidence conventions | Interpret tables, model outputs, and candidate properties consistently |
| [03 — Reproducibility](03_REPRODUCIBILITY.md) | Verification commands, workflow order, archive restoration, and computational records | Check repository integrity and identify the resources needed for reproducibility |
| [04 — Attribution and licenses](04_ATTRIBUTION_AND_LICENSES.md) | Upstream datasets, software references, and reuse guidance | Cite source resources and review applicable redistribution conditions |
| [05 — Figure inventory](05_FIGURE_INDEX.md) | Figure files, supporting data, and interpretation notes | Locate candidate-characterization figures and their source tables |
| [08 — GA run archive and manuscript alignment](08_GA_RUN_ARCHIVE_AND_MANUSCRIPT_ALIGNMENT.md) | Eight configurations × ten seeds, archive inventory, and scope distinctions | Verify the 80-run manuscript description and distinguish S09/S10 analyses |
| [09 — Reproducibility and audit-artifact status](09_REPRODUCIBILITY_AND_AUDIT_ARTIFACT_STATUS.md) | Cluster-aware sensitivity, GA execution, Phase 8 provenance, uncertainty, and generative-library evidence | Locate canonical records and report the evidence with the correct scope |
| [10 — Feature-engine specification](10_FEATURE_ENGINE_SPECIFICATION.md) | 90-descriptor feature families, order, charge convention, and instability-like definition | Interpret the original feature matrix without changing model inputs |
| [11 — GA implementation specification](11_GA_IMPLEMENTATION_SPECIFICATION.md) | Fixed-weight scalar objective, genetic operators, and experiment distinctions | Interpret the original GA source and archived run records |
| [12 — Data and statistical provenance](12_DATA_AND_STATISTICAL_PROVENANCE.md) | GRAMPA log-MIC scale and MIC/HC50 sensitivity provenance | Trace labels and distinguish statistical analyses |
| [13 — Environment and execution](13_ENVIRONMENT_AND_EXECUTION.md) | Declared dependencies, notebook environments, workflow commands, and validation boundaries | Prepare a reproducible execution environment |
| [09 — Reproducibility and audit-artifact status](09_REPRODUCIBILITY_AND_AUDIT_ARTIFACT_STATUS.md) | Cluster-aware sensitivity, GA execution, Phase 8 provenance, uncertainty, and generative-library evidence | Locate canonical records and report the evidence with the correct scope |

## Related research resources

- [Root research overview](../README.md) — study scope, principal computational results, repository architecture, and citation guidance.
- [Source dataset guide](../DATA_SOURCES.md) — dataset origins, endpoint definitions, and source context.
- [Supplementary index](../SUPPLEMENTARY_INDEX.csv) — machine-readable navigation across S01–S12.
- [Figure inventory](05_FIGURE_INDEX.md) — current figure assets and their supporting numerical records.
- [Supplementary collection guide](../supplementary/README.md) — overview of the twelve scientific collections and their workbooks.
- [Primary PACE implementation](../code/original_PACE/) — core pipeline scripts and execution order.
- [Code directory guide](../code/README.md) — recommended route through the computational codebase.

## Evidence and reporting convention

PACE combines experimental source observations with curated labels, model evaluations, and computationally designed peptide candidates. When reporting MIC, HC₅₀, selectivity, or candidate-ranking values, preserve the evidence type indicated by the relevant dataset and collection documentation. Predictions for the designed candidates should be described as computational estimates unless supported by prospective experimental measurements.
