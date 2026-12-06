# PACE pipeline — execution order and reproducibility

## Scope and data availability

The original PACE scripts are preserved in this directory. Paths are managed by `paths.py` and default to repository-relative locations.

The upstream training datasets are **not bundled** in this repository. Obtain the source datasets from the repositories listed below, record the exact upstream commit/version, and review their licences and terms before running the workflow. Do not treat the repository's existing result tables as a substitute for the raw inputs.

## Configure paths

Defaults:
- Input data root: `data/raw/`
- Intermediate data, fitted models and logs: `work/`
- Figures: `results/figures/`
- Supplementary workbooks: `work/supplementary/`

Optional environment overrides:

```bash
export PACE_DATA_DIR="/absolute/path/to/source-data"
export PACE_WORK_DIR="/absolute/path/to/working-output"
export PACE_FIGURE_DIR="/absolute/path/to/figures"
export PACE_SUPPLEMENTARY_DIR="/absolute/path/to/supplementary-workbooks"
```

The input root must contain these extracted directories with the expected source files:
- `AMPlify-master/`
- `amPEPpy-master/`
- `Antimicrobial-Peptides-master/`

## Environment setup

From the repository root:

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r code/original_PACE/requirements.txt
```

## Ordered workflow

Run commands from the repository root with the environment activated. Review each stage's logs and outputs before starting the next stage.

### 1. Validate and fingerprint raw source files

```bash
python code/original_PACE/check_source_data.py
```

This verifies the required inputs and writes `work/source_input_manifest.csv` containing relative paths, byte sizes and SHA-256 hashes. It does not download source data or identify upstream release versions.

### 2. Curate the source datasets

```bash
python code/original_PACE/01_curate.py
```

Curation writes intermediate curated tables under `work/`. Exact peptide sequences appearing in both AMP and non-AMP classes are treated as contradictory labels, excluded from the binary classifier data and counted in the curation log. Inspect that log and the resulting class counts before proceeding.

### 3. Generate classifier feature matrices

```bash
python code/original_PACE/prepare_features.py
```

This stage reads the curated classifier splits and creates the feature matrices and label arrays expected by the classifier runners. Confirm that the generated arrays and feature manifest exist in `work/`.

### 4. Train and evaluate AMP classifiers

Linux/macOS shell:

```bash
for model in LR SVM RF ET GB MLP; do
  python code/original_PACE/02b_classify_one.py "$model"
done
python code/original_PACE/02c_ensemble.py
```

On Windows PowerShell:

```powershell
$models = "LR", "SVM", "RF", "ET", "GB", "MLP"
foreach ($model in $models) {
  python code/original_PACE/02b_classify_one.py $model
}
python code/original_PACE/02c_ensemble.py
```

### 5. Train pathogen-associated MIC and haemolysis models

Linux/macOS shell:

```bash
for target in 0 1 2 3 4 5 hem; do
  python code/original_PACE/03b_regress_one.py "$target"
done
```

Windows PowerShell:

```powershell
$targets = "0", "1", "2", "3", "4", "5", "hem"
foreach ($target in $targets) {
  python code/original_PACE/03b_regress_one.py $target
}
```

### 6. Run interpretation, candidate design and lead selection

```bash
python code/original_PACE/04_analysis.py
python code/original_PACE/05_design_ga.py
python code/original_PACE/06_leads.py
```

These stages depend on fitted model artefacts and intermediate files produced by the preceding stages. They are not standalone scripts for a clean checkout.

### 7. Generate figures and supplementary workbooks

```bash
python code/original_PACE/07_fig1to3.py
python code/original_PACE/07a_fig1.py
python code/original_PACE/08_fig4to6.py
python code/original_PACE/09_fig7to8.py
python code/original_PACE/10_supplementary.py
```

Figures are written under `PACE_FIGURE_DIR`. Supplementary Excel workbooks default to `work/supplementary/`; set `PACE_SUPPLEMENTARY_DIR` to change that destination.

## Source repositories

- AMPlify: https://github.com/bcgsc/AMPlify
- amPEPpy: https://github.com/tlawrence3/amPEPpy
- GRAMPA / Antimicrobial-Peptides: https://github.com/zswitten/Antimicrobial-Peptides

## Scientific and reproducibility caveats

- The `E. faecium` endpoint includes records for `E. faecalis`; the `E. cloacae` endpoint includes historical `E. aerogenes` records. Interpret these as pooled ESKAPE-associated endpoints, not strictly species-specific datasets.
- The GRAMPA source CSV stores `value` on the log10(MIC in µM) scale, although its README's short field description says MIC and the `unit` column is `uM`. PACE takes the median of the stored `value` field by peptide and target; it does not apply a second logarithm. See `docs/12_DATA_AND_STATISTICAL_PROVENANCE.md`. The exact upstream commit used for the original run is not recorded in this repository, so a byte-identical source replay requires recovering that version.
- Classifier evaluation uses the deposited random stratified split and five-fold cross-validation; this is not a substitute for similarity-aware external validation.
- Regression runners use shuffled random K-fold cross-validation. Sequence-similarity-aware validation should be considered when assessing generalization to novel peptide families.
- Haemolysis predictions and selectivity estimates require independent experimental validation.
- GA fitness values and lead scores are model-derived prioritization outputs, not antimicrobial or toxicity assay measurements.
- Exact historical replay may require fitted model artefacts and upstream source versions that are not included in this repository. A clean checkout plus the raw input datasets is not, by itself, a guarantee that every downstream stage can be reproduced.
