# PACE pipeline — execution status and reproduction order

## Important execution limitation

The original pipeline scripts are preserved as deposited research code, but they are **not currently turnkey on a standard local clone**. In particular, the scripts contain fixed environment paths such as `/home/claude/data/` and `/home/claude/work/`. These paths are not automatically mapped to this repository's `data/` directory.

There is also a documented pipeline dependency gap: `02b_classify_one.py` loads `Xtr.npy`, `Xte.npy`, `Xex.npy` and their label arrays, while `01_curate.py` writes curated CSV files and does not generate those feature/split arrays. The feature-generation and split-export stage must therefore be located or reconstructed and validated before the full model workflow can be run.

Do not interpret the sequence below as a verified one-command reproduction until these issues are resolved.

## Recorded software environment

The original run notes specify Python 3.12 and the following packages:

- numpy
- pandas
- scikit-learn
- scipy
- biopython
- shap
- matplotlib
- openpyxl
- Pillow

Exact package versions and platform lockfiles are not included in this run note.

## Upstream input datasets

The original run notes identify these upstream sources:

- AMPlify: https://github.com/bcgsc/AMPlify
- amPEPpy: https://github.com/tlawrence3/amPEPpy
- GRAMPA / Antimicrobial-Peptides: https://github.com/zswitten/Antimicrobial-Peptides

The historical scripts expect these extracted folder names under the configured data root:

- `AMPlify-master/`
- `amPEPpy-master/`
- `Antimicrobial-Peptides-master/`

The upstream repositories, versions/commits, and data-use conditions should be recorded before a new execution.

## Original stage order (historical)

The deposited workflow records the following logical sequence:

1. `01_curate.py` — source curation and audit log.
2. `02b_classify_one.py` — run one classifier per algorithm key: LR, SVM, RF, ET, GB, MLP.
3. `02c_ensemble.py` — soft-voting ensemble and production refit.
4. `03b_regress_one.py` — run target keys 0–5 and the `hem` hemolysis model.
5. `04_analysis.py` — model interpretation and diagnostic analyses.
6. `05_design_ga.py` — genetic-algorithm search.
7. `06_leads.py` — diversity-constrained lead selection.
8. Figure scripts and `10_supplementary.py` — figure and workbook generation.

Run from the repository root only after a path-configuration refactor and the missing feature/split-generation stage have been implemented and tested. The source files are under `code/original_PACE/`.

## Reproducibility status

Repository integrity checks are separately executable from the repository root:

```bash
python code/verify_checksums.py
python code/verify_repository_manifest.py
python code/reassemble_archives.py --verify-only
```

Passing these checks verifies deposited file integrity; it does **not** prove that model training, candidate generation, or the complete original pipeline can be replayed. See [the reproducibility guide](../../docs/03_REPRODUCIBILITY.md) and [the code overview](../README.md).

## What must be completed for a turnkey release

- Replace hard-coded absolute paths with a configurable project/data/output root.
- Identify or implement the missing feature-matrix and train/test/external split export.
- Add pinned dependencies and a supported Python environment.
- Add a small end-to-end smoke test using a documented subset of the source data.
- Verify outputs against retained reference metrics before claiming full reproduction.
