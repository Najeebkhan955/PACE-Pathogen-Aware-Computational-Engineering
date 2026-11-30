# PACE | Research provenance, source attribution, and licensing guidance

PACE combines research code, curated peptide datasets, derived scientific tables, computational model outputs, and comparative sequence libraries. This guide identifies the principal upstream projects referenced by the study and provides a consistent approach to acknowledging their scientific and software contributions.

## Referenced source projects

| Project | Upstream resource | Role in the PACE research workflow |
|---|---|---|
| AMPlify | https://github.com/bcgsc/AMPlify | Source resource for AMP recognition and peptide-classification data. |
| GRAMPA / Antimicrobial-Peptides | https://github.com/zswitten/Antimicrobial-Peptides | Compilation of measured antimicrobial-peptide activity records used for quantitative MIC analyses. |
| amPEPpy | https://github.com/tlawrence3/amPEPpy | Independent peptide-classification corpus used in external model evaluation. |
| AMPScanner v2 | https://github.com/dan-veltri/amp-scanner-v2 | Established AMP-recognition comparator included in classification benchmarking. |
| HydrAMP | https://github.com/szczurek-lab/hydramp-starter-kit | Generative peptide-design resource included in comparative library analyses. |
| AMPGAN v2 | https://gitlab.com/vail-uvm/amp-gan | Generative-model resource represented in the comparative peptide-library collection. |
| QMAP | https://github.com/anthol42/QMAP | Quantitative prediction framework included in model benchmarking. |

## Attribution principles

- Cite the original scientific publication and upstream repository for each source dataset, model, or generated sequence library used.
- Retain dataset accession identifiers, source-file names, and relevant release or version information in derived research records.
- Acknowledge third-party software and model architectures according to their published citation guidance.
- Preserve source provenance and file-integrity information when sharing derived data.
- Identify experimental source observations separately from model-generated predictions and computational candidate scores.

## Reuse and redistribution

The reuse conditions of the upstream data and software projects apply to their respective materials. Dataset access, software licensing, and permission to redistribute derived or source materials are distinct considerations. Review the current upstream license and data-use statements before redistribution, and retain the corresponding citations and provenance identifiers in any derivative research package.

## Related repository references

- DATA_SOURCES.md — dataset descriptions, source definitions, and endpoint context.
- data/provenance/DATA_SOURCE_PROVENANCE.csv — structured source-provenance table.
- SUPPLEMENTARY_INDEX.csv — machine-readable index of the S01–S12 research collections.
- CITATION.md — citation guidance for the PACE repository and computational research materials.