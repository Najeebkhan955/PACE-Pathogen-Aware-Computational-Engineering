# PACE independent audit and data-verification utilities

The audit directory contains standalone programs designed to inspect deposited research outputs, review numerical structure, and support independent examination of selected PACE analyses. Keeping these utilities separate from the primary modeling scripts provides a clear distinction between model execution and post-analysis verification.

## Scope of the audit collection

The programs are intended for structured checks of research tables, model-output consistency, data organization, and reproducibility records. Their outputs can be used alongside the corresponding supplementary CSV files, phase reports, and repository manifests to follow the provenance of reported numerical results.

## How to use

Run each audit program from the repository root unless its own documentation specifies a different working directory. Review the script header and input/output definitions before execution, retain the original input files, and record the generated output paths. For repository-wide file verification, use the dedicated checksum and repository-manifest utilities in the code directory.

## Relationship to the main workflow

Audit utilities complement the primary implementation in code/original_PACE/ and the phase-specific scripts in code/analysis/. They are intended for inspection and verification of research records, rather than as substitutes for the original sequence curation, model training, or evolutionary-design stages.