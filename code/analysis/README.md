# PACE phase-specific analysis and verification scripts

This directory contains the organized working collection of phase-specific computational analyses that support the PACE study. Scripts are grouped by research phase so that benchmark reconstruction, comparative modeling, sequence rescoring, residual analysis, independent verification, and figure production can be located and followed consistently.

## Organization

- **phase11/** — comparative quantitative rescoring, descriptive benchmarking, and length-matched library diagnostics.
- **phase14/** — candidate-level residual exports, independent verification, audit reconstruction, and analytical figure generation.
- **phase15/** — integrated phase-specific data and report construction.
- **support/** — shared feature definitions and independent verification utilities used across analysis stages.

## Research role

The scripts in this directory complement, rather than replace, the primary pipeline in code/original_PACE/. They provide focused tools for examining specific supplementary analyses and connecting their outputs to the corresponding S06–S12 research collections. Each program should be used with its documented input files, output conventions, and phase-specific report.

## Working practice

Run scripts from the repository root unless a script specifies otherwise. Preserve original filenames and output provenance, and use the relevant S-series README to identify the associated datasets, figures, and reported numerical results.