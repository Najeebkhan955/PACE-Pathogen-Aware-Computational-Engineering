# PACE | Research methods and computational checks

This guide explains how the PACE analysis code is organized, how the study's main computational stages are run, and how the project team checks the integrity of its code and research files. The PACE-specific feature engineering, classification and regression workflows, genetic-algorithm implementation, candidate selection, and supporting analyses were developed for this study. External datasets and third-party software are credited separately in the source documentation.

## 1. PACE analysis workflow

The primary implementation is in code/original_PACE/. Follow RUN_ORDER.md for the intended sequence, required inputs, and command examples. The main stages are:

1. Validate source files and prepare the input data.
2. Curate peptide sequences and organize activity measurements.
3. Generate the 90-descriptor sequence feature matrices.
4. Train and evaluate the AMP-recognition models.
5. Develop and evaluate six pathogen-associated MIC regressors and the hemolysis model.
6. Integrate the model outputs into the PACE genetic-algorithm objective.
7. Rank and characterize the selected candidate sequences and generate study figures and tables.

The analysis scripts, model settings, input locations, and expected outputs are documented in the primary pipeline guide and the phase-specific instructions.

## 2. Study analyses by research collection

| Analysis | Collection | Main study outputs |
|---|---|---|
| AMP recognition and external predictor comparison | S02/DATA | Classification predictions, cohort metrics, and benchmark tables |
| Measured target-specific activity controls | S03/DATA | Measured MIC controls, sequence-grouped predictions, and paired comparisons |
| Six quantitative MIC endpoints | S04/DATA | Endpoint predictions, regression metrics, and evaluation tables |
| Hemolysis prediction | S05/DATA | HC₅₀ predictions, model metrics, and residual records |
| ESM-2 and QMAP benchmarking | S06/DATA | Representation benchmarks, split-level predictions, and comparison metrics |
| Multi-task and species-associated MIC analyses | S07/DATA | Multi-task predictions, pooled/separate comparisons, and measured-spectrum records |
| Candidate characterization | S08/DATA | FASTA sequences, predicted properties, diversity, and applicability-domain tables |
| Genetic-algorithm objective analysis | S09/DATA | Fitness ablations, seed histories, and candidate summaries |
| Optimization-method comparison | S10/DATA | Matched-run GA and NSGA-II comparisons |
| Generated-library comparison | S11/DATA | HydrAMP and AMPGAN v2 sequences and comparative rescoring |
| Supporting scripts and project checks | S12/DATA | Phase-specific scripts, reports, run logs, and project checks |

## 3. Technical specifications

- [90-descriptor feature-engine specification](10_FEATURE_ENGINE_SPECIFICATION.md) defines the 28 + 20 + 42 feature-family layout and compatibility-sensitive field definitions.
- [GA implementation specification](11_GA_IMPLEMENTATION_SPECIFICATION.md) documents the fixed-weight scalar objective, search operators, and settings.
- [Data and statistical provenance](12_DATA_AND_STATISTICAL_PROVENANCE.md) explains the GRAMPA label scale and the distinct provenance of the MIC sign-flip and HC50 cluster-bootstrap tables.

## 4. Code organization

- code/original_PACE/ contains the main PACE implementation.
- code/analysis/ contains phase-specific benchmark, comparison, and figure-generation scripts.
- code/audit/ contains utilities for inspecting study outputs and data structure.
- code/notebooks/ contains interactive Jupyter and Colab research materials.
- code/ contains project-level checks for source files, manifests, supplementary indexes, notebooks, and large data parts.

## 5. Project checks

Run the following commands from the repository root using the environment described in [the environment and execution guide](13_ENVIRONMENT_AND_EXECUTION.md). The dependency declarations are minimum versions rather than a complete lockfile; install `pytest` as described there before running the pytest suite.

```bash
python code/verify_checksums.py
python code/verify_repository_manifest.py
python code/validate_manifest_coverage.py
python code/validate_supplementary_index.py
python code/validate_notebooks.py
python -m compileall -q code tests
python -m unittest discover -s tests -v
python -m pytest -q tests
python code/reassemble_archives.py --verify-only
```

These commands check specific properties such as file hashes, index targets, Python syntax, notebook structure, tests, and the integrity of large split data files. A successful check confirms only the condition tested by that command. It does not establish experimental activity of the designed peptides or replace biological validation.

## 6. Large input files

Some large data files are stored in ordered parts under S06/DATA/ and S10/DATA/. To assemble the original files for analysis, run:

```bash
python code/reassemble_archives.py
```

The utility checks the parts and writes the assembled file according to its documented behavior. Keep the original parts unchanged when using this process.

## 7. Source data and interpretation

External datasets and software are listed in DATA_SOURCES.md and docs/04_ATTRIBUTION_AND_LICENSES.md. The PACE source-input manifest records relative paths, file sizes, and SHA-256 fingerprints for the required inputs. Consult the data dictionary and the relevant phase instructions for variable definitions, model settings, and output interpretation.

The study contains both experimental source observations and computationally derived outputs. Candidate MIC, HC₅₀, and selectivity values for the 20 designed sequences must be reported as model predictions unless laboratory measurements are available.
