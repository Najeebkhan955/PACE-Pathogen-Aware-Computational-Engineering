# PACE repository quality and reproducibility change report

## Scope

This report records documentation, provenance, test-scaffold, and repository-integrity improvements on the `repository-quality-fixes-2026-12` branch. The branch is based on `main` at commit `f69cf66a60db32103ec66a387b8ea2116f273e99`.

Original S01–S12 supplementary collections, experimental source observations, archived numerical outputs, candidate sequences, fitted-model files, and original notebooks are preserved. No model training, optimization, prediction, or statistical analysis was executed as part of these repository-documentation changes. No scientific numerical output was regenerated or overwritten.

## Implemented changes

### Feature engine

- Corrected the `features.py` module header to describe the 90-descriptor representation.
- Added a specification for the 28 global, 20 AAC, and 42 CTD descriptors and their order.
- Documented that the legacy `net_charge_pH7` identifier is retained while the calculation uses pH 7.4.
- Defined `instability_like` as the mean absolute adjacent-residue Boman-score difference, not the Guruprasad instability index.
- Added contract tests for descriptor counts, ordering, charge compatibility, and the custom instability-like calculation.

### Genetic algorithm

- Corrected the original implementation's module description to identify a fixed-weight scalar-fitness GA.
- Documented the scalar objective, fixed weights, search operators, population/generation settings, and candidate filters.
- Distinguished the primary eight-configuration × ten-seed archive from S09's five-configuration × two-seed analysis and S10's ten-seed GA-versus-NSGA-II comparison.
- Added the primary GA archive as a direct resource entry in `SUPPLEMENTARY_INDEX.csv`.
- Documented that the 80 compressed exports should not be assumed to contain all generation histories or candidate-level prediction caches unless present in the actual files.

### Data and statistical provenance

- Verified from the upstream GRAMPA CSV that the numeric `value` field is already log10(MIC in µM); the PACE curation script takes its median and does not apply a second logarithm.
- Clarified the difference between the upstream README's short description of `value` and the actual stored numeric scale.
- Documented that the MIC paired sign-flip table contains 28 comparisons and nine BH q-values below 0.05, while its original generating script, seed, and Monte Carlo replicate count are not identified in the deposited CSV or indexed code-search results.
- Kept the MIC sign-flip record separate from the 1,271-row, 544-cluster, 2,000-replicate HC₅₀ cluster-bootstrap analysis.

### Environment and repository integrity

- Documented the original pipeline's declared dependency lower bounds and the separate notebook-specific pinned versions.
- Documented the Phase 8 environment record without generalizing it to every historical pipeline stage.
- Added validators for tracked-file manifest coverage, supplementary-index targets, and tracked notebook JSON.
- Added `code/refresh_public_manifest.py` to regenerate or verify the public SHA-256 manifest from every Git-tracked file (excluding only the manifest itself).
- Added `code/analysis/portable_paths.py` and converted the nine canonical Phase 11, Phase 14, Phase 14B, and Phase 15 analysis utilities from hard-coded `/mnt/data` roots to repository-root discovery or the `PACE_DATA_ROOT` override. Existing output-directory names are preserved.
- Added `tests/test_portable_paths.py` to verify environment overrides, repository-root discovery, and actionable errors for invalid data roots.
- Added `.github/workflows/repository-quality.yml` to regenerate and commit the complete public manifest on the quality branch, then run compilation, unit tests, both checksum verifiers, complete manifest coverage, supplementary-index validation, notebook JSON validation, and read-only split-archive verification.
- Regenerated the public manifest from the full Git index. It now contains 365 entries; the master scientific manifest remains at 175 entries.
- Updated the root README, documentation hub, reproducibility guide, source guide, code guide, and execution instructions.

## Files changed or added

The branch changes the following categories of files:

- Source documentation only: `code/original_PACE/features.py`, `code/original_PACE/05_design_ga.py`, and `code/original_PACE/RUN_ORDER.md`.
- Repository guides: root `README.md`, `DATA_SOURCES.md`, `code/README.md`, `docs/03_REPRODUCIBILITY.md`, `docs/08_GA_RUN_ARCHIVE_AND_MANUSCRIPT_ALIGNMENT.md`, `docs/09_REPRODUCIBILITY_AND_AUDIT_ARTIFACT_STATUS.md`, and `docs/README.md`.
- New technical guides: `docs/10_FEATURE_ENGINE_SPECIFICATION.md`, `docs/11_GA_IMPLEMENTATION_SPECIFICATION.md`, `docs/12_DATA_AND_STATISTICAL_PROVENANCE.md`, `docs/13_ENVIRONMENT_AND_EXECUTION.md`, and this report.
- Index and integrity files: `SUPPLEMENTARY_INDEX.csv`, `MASTER_MANIFEST_SHA256.csv`, and `PUBLIC_REPOSITORY_FILE_SHA256.csv`.
- New validation/test utilities: `code/refresh_public_manifest.py`, `code/analysis/portable_paths.py`, `code/validate_manifest_coverage.py`, `code/validate_supplementary_index.py`, `code/validate_notebooks.py`, `tests/test_feature_engine_contract.py`, and `tests/test_portable_paths.py`.

## Verification performed during repository inspection

- Confirmed repository write access, default branch `main`, and the exact starting commit SHA.
- Confirmed the new branch was created from that starting commit; `main` was not changed by these edits.
- Inspected the feature-engine source and GA source directly.
- Inspected 23 Python source/utility files listed in the public manifest for the specified `/mnt/data`, `/home/claude`, and Windows-user-path patterns. No matches were found in those inspected files. The core workflow scripts use the shared `paths.py` abstraction.
- Confirmed `Canidate Pool` is a one-byte file containing only a newline. It has been preserved pending an explicit owner decision.
- Scanned all 73 tracked Python scripts and notebooks for `/mnt/data`, `/home/claude`, Windows-user paths, and Colab `/content` paths. The nine canonical `code/analysis/` scripts with `/mnt/data` assumptions were made portable. The corresponding S12 archival copies were preserved unchanged; Colab `/content` paths were retained as notebook-runtime paths. No `/home/claude` or Windows-user-path matches were found in the scanned code artifacts.
- Confirmed no root-level `LICENSE` file was found in the inspected repository paths. No licence was selected or added.
- Confirmed the canonical 10-seed GA notebook exists and documents its own Colab environment and execution route.
- Confirmed the public manifest now covers all 365 Git-tracked files other than itself; the master manifest retains 175 entries.
- The completed GitHub Actions validation after the portability changes included quality run `47711186974` and original data-integrity run `47711186993`; both passed. Quality validation passed Python compilation, all 8 `unittest` tests, all 11 `pytest` tests (including the three feature-engine contract tests and three portable-path tests), original scientific-file checksums, public-file checksums, exact manifest regeneration, full tracked-file coverage (365 entries; zero errors), supplementary-index validation, notebook JSON validation, and read-only verification of both research archives. The original data-integrity workflow also passed its feature-preparation smoke test, scientific checksums, repository manifest verification, and archive verification.
- The workflow regenerated and committed the public manifest on the quality branch. No scientific data or result file was changed by that operation.

## Validation executed in GitHub Actions

The quality workflow ran on the isolated branch with a full Git checkout. The completed run reported success for all configured steps:

- Python compilation: passed.
- Unit tests and feature-engine contract tests: passed.
- Original scientific-file checksum verification: passed.
- Public repository-file checksum verification: passed.
- Public manifest exactness and full tracked-file coverage: passed (365 entries).
- Supplementary-index target validation: passed.
- Tracked notebook JSON validation: passed.
- Split archive-part verification in read-only mode: passed.

The workflow did not run model training, GA optimization, prediction, or statistical analyses. It therefore validates repository integrity and code/test contracts, not a complete end-to-end reproduction of the scientific study.

```bash
python -m compileall -q code tests
python -m unittest discover -s tests -v
python code/refresh_public_manifest.py --check
python code/validate_notebooks.py
python code/validate_supplementary_index.py
python code/verify_checksums.py
python code/verify_repository_manifest.py
python code/validate_manifest_coverage.py
python code/reassemble_archives.py --verify-only
```

`main` remains unchanged. The pull request remains open and unmerged.

## Outstanding reproducibility items

1. Identify the exact source script, random seed, and Monte Carlo replicate count for `MIC_exploratory_sign_flip_sensitivity.csv`; until then, exact regeneration is not claimed.
2. Independently compare archived feature matrices with regenerated matrices using the exact archived input order and matching Biopython environment; source-level feature counts alone are not a matrix reproduction.
3. Recover the exact upstream GRAMPA and other source-dataset revisions used in the original execution if byte-identical end-to-end replay is required.
4. Inspect the content of each compressed 80-run GA export if manuscript claims require complete per-candidate prediction caches or generation histories.
5. The preserved Phase14C package manifest contains four resources not found in the current tracked repository. A companion audit documents the 15 exact hash matches and four missing names in `docs/15_PHASE14C_PACKAGE_MANIFEST_AUDIT.md`; original S12 material was not overwritten. The GitHub connector did not expose tag/release enumeration, so an exhaustive release search remains unverified.
6. Review the existing `PACE_Repository_Overview.xlsx` separately if a workbook-level update is required; this branch does not rewrite that binary workbook.

## Scientific integrity statement

No original experimental data, S01–S12 supplementary materials, candidate sequences, model predictions, statistical result tables, or archived scientific output files were intentionally modified. Changes to the feature and GA Python modules are limited to module-level documentation strings. The branch is intended for pull-request review and is not merged into `main`.

## Historical status clarification

This report is a snapshot of the earlier `repository-quality-fixes-2026-12` branch and the repository state at the time its checks were recorded. Statements above that the earlier branch's pull request was open and unmerged, or that `main` was unchanged by that earlier work, are historical statements rather than live status indicators. For current branch, pull-request, and workflow status, consult GitHub directly. The present audit is being conducted on a separate branch and does not alter the historical verification record in this report.
