# PACE pipeline — execution order and reproducibility

## Scope and data availability

The original PACE scripts are preserved in this directory. Their paths have been made portable through `paths.py`; the pipeline now uses repository-relative defaults and supports environment overrides.

The upstream training datasets are **not bundled** in this repository. Obtain the source datasets from the repositories listed below, record their commit/version and comply with their licences/terms before running curation.

## Configure paths

Defaults:
- Input data root: `<repository>/data/raw/`
- Intermediate and model outputs: `<repository>/work/`
- Figures: `<repository>/results/figures/`

Override defaults when needed:

```bash
export PACE_DATA_DIR="/absolute/path/to/source-data"
export PACE_WORK_DIR="/absolute/path/to/working-output"
export PACE_FIGURE_DIR="/absolute/path/to/figures"
export PACE_SUPPLEMENTARY_DIR="/absolute/path/to/supplementary-workbooks"
```

The data root must contain these extracted source folders with the expected filenames:
- `AMPlify-master/`
- `amPEPpy-master/`
- `Antimicrobial-Peptides-master/`

## Environment setup

From the repository root:

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r code/original_PACE/requirements.txt
```

## Ordered workflow

Run each command from the repository root, with the environment activated:

1. Validate all expected source inputs and record their exact SHA-256 fingerprints:\n\n   ```bash\n   python code/original_PACE/check_source_data.py\n   ```\n\n   This writes `work/source_input_manifest.csv`. It records file paths, byte sizes and hashes; it does not download data or infer upstream release versions.\n\n2. Curate the source datasets:

   ```bash
   python code/original_PACE/01_curate.py
   ```

Curation now removes exact sequences that occur in both AMP and non-AMP classes and records the number of contradictory-label sequences excluded in `curation_log.json`. This avoids assigning a label based only on source concatenation order. Review these counts before model training.\n\n3. Generate classifier feature matrices and labels. This is the explicit preprocessing stage required by the classifier runners:

   ```bash
   python code/original_PACE/prepare_features.py
   ```

   It reads `cls_train.csv`, `cls_test.csv`, and `cls_external.csv`, then writes `Xtr.npy/ytr.npy`, `Xte.npy/yte.npy`, and `Xex.npy/yex.npy`, plus `feature_matrix_manifest.json`.

3. Train/evaluate each classifier:

   ```bash
   for model in LR SVM RF ET GB MLP; do
     python code/original_PACE/02b_classify_one.py "$model"
   done
   python code/original_PACE/02c_ensemble.py
   ```

4. Train each pathogen-associated MIC regression model and the haemolysis model:

   ```bash
   for target in 0 1 2 3 4 5 hem; do
     python code/original_PACE/03b_regress_one.py "$target"
   done
   ```

5. Run interpretation and robustness analyses:

   ```bash
   python code/original_PACE/04_analysis.py
   ```

6. Run candidate design and lead selection:

   ```bash
   python code/original_PACE/05_design_ga.py
   python code/original_PACE/06_leads.py
   ```

7. Generate figures and supplementary workbooks. Figures are written under `PACE_FIGURE_DIR`; supplementary Excel workbooks default to `work/supplementary/` and can be redirected with `PACE_SUPPLEMENTARY_DIR`:

   ```bash
   python code/original_PACE/07_fig1to3.py
   python code/original_PACE/07a_fig1.py
   python code/original_PACE/08_fig4to6.py
   python code/original_PACE/09_fig7to8.py
   python code/original_PACE/10_supplementary.py
   ```

## Source repositories

- AMPlify: https://github.com/bcgsc/AMPlify
- amPEPpy: https://github.com/tlawrence3/amPEPpy
- GRAMPA / Antimicrobial-Peptides: https://github.com/zswitten/Antimicrobial-Peptides

## Important scientific and execution caveats

- The `E. faecium` endpoint includes records for `E. faecalis`; the `E. cloacae` endpoint includes historical `E. aerogenes` records. Interpret these as pooled ESKAPE-associated endpoints, not strictly species-specific datasets.
- The current MIC aggregation uses the GRAMPA `value` field as `log10_MIC_uM`. Confirm its upstream unit and transformation for the exact source version before independently reproducing quantitative results.
- Classifier evaluation uses the deposited random stratified split and five-fold CV; this is not a substitute for similarity-aware external validation.
- Regression runners use shuffled random K-fold CV. Sequence-similarity-aware validation should be used when evaluating generalization to novel peptide families.
- The haemolysis model and selectivity estimates require independent experimental validation.
- The GA fitness values and lead scores are model-derived prioritization outputs, not antimicrobial or toxicity assay results.
- Exact historical replay may require source versions, model artefacts, and environment details not fully captured in the repository. The presence of a run command does not establish successful end-to-end reproduction.

## Integrity checks

From the repository root:

```bash
python code/verify_checksums.py
python code/verify_repository_manifest.py
python code/reassemble_archives.py --verify-only
```

These commands verify deposited file/archive integrity. They do not validate model accuracy or prove that the full scientific workflow can be reproduced.
