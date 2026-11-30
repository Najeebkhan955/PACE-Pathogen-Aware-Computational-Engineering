# PACE computational code

The executable research code is organized by role:

- `original_PACE/` — primary sequence curation, descriptor generation, AMP classification, quantitative MIC/HC50 regression, genetic-algorithm design, lead selection and figure scripts. See `original_PACE/RUN_ORDER.md`.
- `notebooks/` — interactive Colab/Jupyter experiments, benchmarking and model/generator audits.
- `analysis/` — canonical copies of supplementary phase-specific analysis scripts retained in `S12/DATA/`.
- `audit/` — standalone repository-output audit programs.
- `verify_checksums.py`, `verify_repository_manifest.py`, `reassemble_archives.py` — repository-level integrity and archive utilities.

Run verification from the repository root. The presence of scripts and output files does not guarantee a turnkey rerun: fitted model artifacts, upstream datasets, external checkpoints and compatible runtimes may be required. Consult `../docs/03_REPRODUCIBILITY.md` and each script's provenance notes. Predicted peptide activity is not experimental validation.
