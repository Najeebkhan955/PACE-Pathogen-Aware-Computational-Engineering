# PACE | Pathogen-Aware Computational Engineering Evolutionary Framework

> **Repository guide:** Start with [docs/01_START_HERE.md](docs/01_START_HERE.md) for a guided map of the research collections, code, data, results, and supplementary workbooks. The [documentation hub](docs/README.md) provides a direct index of all technical guides.

### Computational discovery and *de novo* design of antimicrobial peptides against ESKAPE-associated pathogens

PACE combines machine-learning prediction with evolutionary sequence design to prioritize antimicrobial peptide (AMP) candidates across multiple bacterial targets. The study integrates AMP recognition, quantitative minimum inhibitory concentration (MIC) modeling, erythrocyte hemolysis prediction, and sequence optimization within a research workflow designed and implemented by the PACE study team.

**Research contribution:** an interpretable design objective combining overall and worst-target predicted antimicrobial potency, modeled hemolytic selectivity, reference-sequence similarity, and sequence diversity to generate a focused library of **20 candidate peptides**.

## Study highlights

| Research component | Main finding |
|---|---|
| Curated AMP classification dataset | **7,839** AMPlify sequences |
| Independent external AMP evaluation | **1,848** amPEPpy sequences after overlap filtering |
| Quantitative antimicrobial activity | **44,151** curated GRAMPA MIC observations |
| Hemolysis dataset | **1,271** unique peptide records |
| AMP recognition | **0.972 ROC–AUC** on the held-out AMPlify set |
| External classification | **0.915 ROC–AUC** for the soft-voting ensemble |
| Six pathogen-associated MIC models | Cross-validated **R² = 0.248–0.584** |
| Hemolysis modeling | Reported **HC₅₀ R² = 0.432** |
| Final computational design output | **20 peptides, 28–30 amino acids** |

These results describe specified predictive evaluations; activity and selectivity values for the 20 designed peptides are **computational predictions**, not measurements from prospective laboratory tests.

## Original PACE methods and code developed for this study

The PACE-specific analytical workflow was designed and implemented by the study team. This work includes peptide-data curation and preprocessing, the 90-descriptor feature engine, AMP-recognition model development, six pathogen-associated MIC regression models, HC₅₀ modeling, comparative and sensitivity analyses, the fixed-weight genetic-algorithm implementation, and the analysis code used to evaluate and prioritize the 20 candidate sequences.

Public datasets and established external tools are acknowledged as source material, pretrained methods, or comparison methods where they were used. They are not presented as PACE-developed resources. The scientific contribution described here is the team's own integration, implementation, evaluation, and interpretation of these components in the PACE framework.

## PACE computational architecture

1. **AMP recognition.** Ninety sequence-level descriptors (28 physicochemical, 20 amino-acid composition, and 42 composition–transition descriptors) support a soft-voting AMP classifier.
2. **Quantitative antimicrobial activity.** Six separate MIC regressors model *Enterococcus faecium*-associated, *Staphylococcus aureus*, *Klebsiella pneumoniae*, *Acinetobacter baumannii*, *Pseudomonas aeruginosa*, and *Enterobacter cloacae*-associated endpoints. The first and last endpoint groupings incorporate specified additional species.
3. **Hemolytic selectivity.** An HC₅₀ model estimates erythrocyte hemolysis. The computational selectivity ratio is the predicted HC₅₀ divided by the geometric mean of six predicted MIC values.
4. **Evolutionary sequence selection.** A weighted genetic algorithm balances AMP probability, mean and worst-target predicted MIC, modeled selectivity, novelty/similarity penalties, and charge deviation, followed by eligibility screening and diversity-constrained selection.

### Computational evaluation

The research evaluates pretrained ESM-2 representations, AMPScanner v2, composition–length baselines, measured target-specific activity controls, multitask, pooled-species, and species-aware MIC sensitivity analyses, GA objective ablations, matched-budget NSGA-II comparisons, generative peptide libraries (HydrAMP and AMPGAN v2), descriptor applicability domains, and prediction uncertainty. Feature-family comparisons evaluate the 28 global, 20 amino-acid-composition, and 42 composition–transition descriptor groups alongside the complete 90-descriptor representation. The original genetic algorithm uses fixed-weight scalar fitness; NSGA-II is retained as a separate multi-objective comparator.

The matched external representation benchmark reported ROC–AUC **0.912** (90D Extra-Trees), **0.932** (ESM-2), **0.932** (hybrid), and **0.803** (pretrained AMPScanner). These results use a different eligibility-filtered cohort from the full external soft-voting ensemble.

## Research materials and downloads

| Resource | Description |
|---|---|
| [Supplementary collections S01–S12](supplementary/) | Downloadable scientific workbooks with summary tables and results |
| [S01 source-curation collection](S01/) | Source-data provenance, peptide curation, and supporting `DATA/` records |
| [Dataset index](SUPPLEMENTARY_INDEX.csv) | Collection titles, counts, and workbook locations |
| [Figure inventory](docs/05_FIGURE_INDEX.md) | Figure assets, supporting numerical records, and interpretation notes |
| [GA run records and manuscript alignment](docs/08_GA_RUN_RECORDS_AND_MANUSCRIPT_ALIGNMENT.md) | Eight-configuration, ten-seed run records and distinction from S09/S10 analyses |
| [GA implementation specification](docs/11_GA_IMPLEMENTATION_SPECIFICATION.md) | Fixed-weight scalar-fitness objective, operators, constraints, and execution settings |
| [90-descriptor feature specification](docs/10_FEATURE_ENGINE_SPECIFICATION.md) | Descriptor counts, ordering, pH 7.4 charge implementation, and custom Boman-difference descriptor |
| [Data and statistical provenance](docs/12_DATA_AND_STATISTICAL_PROVENANCE.md) | GRAMPA label scale, MIC sign-flip provenance, and distinct HC50 cluster-bootstrap records |
| [Environment and execution guide](docs/13_ENVIRONMENT_AND_EXECUTION.md) | Declared dependency ranges, notebook-specific versions, execution sequence, and validation commands |
| [Repository quality change report](docs/14_REPOSITORY_QUALITY_CHANGE_REPORT.md) | Implemented corrections, preserved research materials, validation boundaries, and unresolved provenance items |
| [Source data and provenance](DATA_SOURCES.md) | Dataset origins, biological endpoint definitions, and interpretation |
| [PACE Python pipeline](code/original_PACE/) | Curation, model development, evolutionary search and figure scripts |
| [Canonical analysis scripts](code/analysis/) | Phase-specific benchmarks, numerical analysis and verification scripts; historical supplementary copies remain in [S12/DATA](S12/DATA/) |
| [Repository navigation](docs/01_START_HERE.md) | Guided entry point and directory map |
| [Research methods and computational checks guide](docs/03_RESEARCH_METHODS_AND_COMPUTATIONAL_CHECKS.md) | Study execution, computational checks, and large-file handling |
| [Citation guidance](CITATION.md) | Study identity, version-specific referencing and attribution |

### Supplementary collections at a glance

| Collection | Research focus |
|---|---|
| [S01](S01/) | Data sources and peptide curation |
| [S02](S02/) | AMP recognition and external classification |
| [S03](S03/) | Measured peptide–pathogen activity controls |
| [S04](S04/) | Six MIC regression endpoints |
| [S05](S05/) | Hemolysis prediction and uncertainty |
| [S06](S06/) | ESM-2, hybrid and QMAP benchmarks |
| [S07](S07/) | Multitask and species-associated MIC analyses |
| [S08](S08/) | Designed peptides, diversity and applicability domains |
| [S09](S09/) | GA objective-component analyses |
| [S10](S10/) | GA versus NSGA-II comparison |
| [S11](S11/) | HydrAMP and AMPGAN v2 comparisons |
| [S12](S12/) | Computational scripts and data-integrity resources |

## Research workflow and data architecture

PACE is organized as a connected computational research workflow. Source peptide resources and experimental activity records are curated into analysis-ready datasets, represented through sequence-derived descriptors, evaluated using classification and quantitative regression models, and integrated into an evolutionary candidate-search strategy.

### Integrated research stages

| Stage | Computational activity | Main research output |
|---|---|---|
| Source data and curation | Source tracking, sequence harmonization, peptide eligibility, and activity-record organization | Curated peptide datasets and source-provenance records |
| AMP recognition | 90 sequence descriptors and ensemble classification | AMP-class probabilities and classification benchmarks |
| Quantitative potency | Six pathogen-associated MIC regression models | Endpoint-level MIC predictions and performance summaries |
| Hemolysis characterization | HC₅₀ regression and residual-based evaluation | Hemolysis predictions and model-based selectivity descriptors |
| Representation benchmarking | ESM-2, hybrid, composition–length, and QMAP comparisons | Comparative representation and model-evaluation tables |
| Multi-target analysis | Masked multi-task modeling and pooled/separate endpoint comparisons | Cross-target predictions and measured-spectrum summaries |
| Evolutionary design | Weighted genetic-algorithm search and objective ablations | Seed-level optimization records and selected peptide sequences |
| Candidate characterization | Sequence descriptors, similarity, applicability-domain, and ranking analyses | Twenty computationally prioritized candidate peptides |
| Comparative generation | HydrAMP and AMPGAN v2 sequence-library analysis | Generated-library descriptors and common-surrogate rescoring |

### Genetic-algorithm run records

The study team generated and retained **80 seed-level GA result files**, representing **eight optimization configurations evaluated across the same ten random seeds** (7, 29, 41, 73, 101, 131, 173, 211, 257, and 307). The primary design also records **480 screening assessments** and **42 paired statistical comparisons**. These records belong to the primary 8 × 10 experiment and must not be conflated with S09's five-configuration/two-seed sensitivity analysis or S10's ten-seed GA-versus-NSGA-II comparison. The complete inventory and interpretation are documented in the [GA run records and manuscript alignment guide](docs/08_GA_RUN_RECORDS_AND_MANUSCRIPT_ALIGNMENT.md); the original compressed files are preserved under [`results/ga_optimization/seed_runs/`](results/ga_optimization/seed_runs/).

### Repository directory guide

| Directory or file | Description |
|---|---|
| S01–S12/ | Twelve topic-specific research collections containing detailed data, results, figures, and phase materials. |
| supplementary/ | Consolidated Excel workbooks and the supplementary collection index. |
| data/provenance/ | Canonical source-provenance table and dataset references. |
| data/archives/ | Large source-data packages used in the study. |
| code/original_PACE/ | Primary implementation of curation, feature generation, classification, regression, evolutionary design, and reporting. |
| code/analysis/ | Phase-specific benchmark, rescoring, residual, verification, and figure-generation scripts. |
| code/audit/ | Standalone research-output inspection utilities. |
| code/notebooks/ | Interactive Jupyter and Colab research notebooks. |
| results/ | Derived numerical outputs, optimization exports, model metrics, uncertainty analyses, figures, and reports. |
| docs/ | Research navigation, data dictionary, study methods, attribution, and scientific interpretation guides. |

### Principal computational outputs

The PACE workflow brings together four connected evidence layers: AMP-recognition scores, quantitative MIC estimates across six pathogen-associated endpoint groups, HC₅₀-based hemolysis estimates, and sequence-level design descriptors. These outputs are integrated during evolutionary search to prioritize a focused set of candidate sequences. The resulting candidate library contains 20 peptides of 28–30 amino acids, accompanied by prediction tables, diversity measures, applicability-domain records, and ranking analyses.

The supplementary collections extend the core workflow with measured activity controls, representation-learning benchmarks, multi-task comparisons, objective ablations, matched-budget optimization comparisons, and generated-library analyses. This organization enables readers to move from source data and modeling methods to individual candidate records and comparative research outputs.

## Computational checks and study execution

Use Python 3 from a local clone of this repository:

```bash
python code/verify_checksums.py
python code/verify_repository_manifest.py
python code/validate_manifest_coverage.py
python code/validate_supplementary_index.py
python code/validate_notebooks.py
python -m compileall -q code tests
python -m unittest discover -s tests -v
python code/reassemble_archives.py --verify-only
```

Large numerical files in S06 and S10 are stored in ordered parts. To reassemble the original files for analysis, run `python code/reassemble_archives.py`. The repository provides documented model configurations, retained results, and analysis scripts. Some historical workflow stages depend on fitted-model artifacts and upstream source versions that are not included in the deposit; consult the study methods and computational checks guide before running the complete analysis.

## Citation and data use

**Research repository:** https://github.com/Najeebkhan955/PACE-Pathogen-Aware-Computational-Engineering

Cite the exact Git commit or tagged release alongside the study publication when available. A permanent archival DOI is not listed. The research uses third-party datasets and software with source-specific reuse terms; please consult the [citation guidance](CITATION.md), [provenance](DATA_SOURCES.md) and [licensing notes](docs/04_ATTRIBUTION_AND_LICENSES.md).

*The 20 PACE-designed peptides are computational research candidates. Their predicted MIC, HC₅₀, and selectivity have not been prospectively confirmed by laboratory testing.*
