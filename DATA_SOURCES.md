# PACE data sources, scientific datasets, and provenance

The PACE research framework integrates public antimicrobial-peptide sequence resources, measured antimicrobial activity records, erythrocyte hemolysis observations, and computational benchmark outputs. These resources support peptide curation, AMP recognition, quantitative MIC and HC₅₀ modeling, comparative model evaluation, and evolutionary candidate design.

The structured [source-provenance table](data/provenance/DATA_SOURCE_PROVENANCE.csv) provides dataset-level source references and associated citations. Detailed research records are organized in the numbered [S01–S12 collections](SUPPLEMENTARY_INDEX.csv).

## Principal research datasets and methods

| Dataset or method | Research role | Main PACE use |
|---|---|---|
| AMPlify | AMP sequence classification resource | Classifier development, curated AMP records, and held-out evaluation |
| amPEPpy M-model corpus | Independent peptide-classification resource | External classification assessment and model comparison |
| GRAMPA / Antimicrobial-Peptides | Experimental antimicrobial activity compilation | Quantitative MIC modeling and measured activity-control analyses |
| Hemolytik-derived dataset | Erythrocyte hemolysis source records | HC₅₀ regression and computational selectivity characterization |
| AMPScanner v2 | Established AMP-recognition method | Comparative classification benchmark |
| ESM-2 | Protein language model for sequence representation | Contextual sequence embeddings and representation benchmarking |
| QMAP | Quantitative antimicrobial-peptide prediction framework | Comparative MIC and activity-prediction evaluation |
| HydrAMP | Generative antimicrobial-peptide resource | Comparative generated-library analysis |
| AMPGAN v2 | Generative antimicrobial-peptide resource | Reconstructed sequence-library analysis and comparative rescoring |

## GRAMPA value scale and PACE preprocessing\n\nThe upstream `Antimicrobial-Peptides/data/grampa.csv` source contains a `value` field that is already represented as log10(MIC in µM), although the upstream README's brief field description calls it MIC and separately identifies `unit` as µM. The numeric values in the source CSV (including negative values and values such as 0.30103) confirm that the stored `value` is logarithmic rather than an untransformed concentration. PACE's `01_curate.py` takes the median of these values by normalized sequence and target group; it does not apply another logarithm. The PACE output label `log10_MIC_uM` therefore describes the stored scale. Do not transform these labels a second time. The original source and the field-level interpretation are documented in [the data and statistical provenance note](docs/12_DATA_AND_STATISTICAL_PROVENANCE.md).\n\n## Quantitative endpoint definitions

PACE uses six pathogen-associated MIC endpoint groups: Enterococcus faecium-associated, Staphylococcus aureus, Klebsiella pneumoniae, Acinetobacter baumannii, Pseudomonas aeruginosa, and Enterobacter cloacae-associated. The Enterococcus faecium-associated group includes source records for E. faecium and E. faecalis. The Enterobacter cloacae-associated group includes records historically labelled E. aerogenes, now Klebsiella aerogenes. These endpoint names preserve the definitions used in the assembled research tables.

The hemolysis collection provides source HC₅₀ observations for modeling erythrocyte response. Candidate-level computational selectivity integrates predicted HC₅₀ with the geometric mean of the six predicted MIC endpoints, as defined in the data dictionary.

## Data organization across the repository

- **S01:** source dataset provenance, peptide curation, measured MIC and hemolysis records.
- **S02:** AMP recognition cohorts, predictions, and external classification benchmarks.
- **S03:** measured peptide–pathogen activity controls and classifier/MIC comparisons.
- **S04:** quantitative MIC predictions and six-endpoint regression results.
- **S05:** HC₅₀ predictions, model metrics, and residual analyses.
- **S06:** sequence representation and external quantitative-model benchmarks.
- **S07:** multi-task modeling, endpoint comparisons, and measured pathogen-spectrum records.
- **S08:** designed peptide sequences, predicted properties, and candidate characterization.
- **S09–S10:** evolutionary objective analyses and optimization-method comparisons.
- **S11:** comparative generated peptide libraries and common-surrogate rescoring.
- **S12:** phase-specific analysis scripts, verification records, and computational documentation.

## Evidence and reporting conventions

Experimental MIC and hemolysis source observations, curated analytical labels, model predictions, and evolutionary optimization scores represent distinct record types. The 20 PACE-designed candidate sequences are computationally prioritized outputs; their predicted MIC, HC₅₀, and selectivity values should be identified as model-derived estimates.

For variable definitions, consult [the data dictionary](docs/02_DATA_DICTIONARY.md). For upstream software and dataset attribution, see [the attribution and licensing guide](docs/04_ATTRIBUTION_AND_LICENSES.md). For a complete collection map, use [SUPPLEMENTARY_INDEX.csv](SUPPLEMENTARY_INDEX.csv).