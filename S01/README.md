# S01 — Source provenance and curation

## Research overview

S01 establishes the data foundation for the PACE study. It documents public source collections, peptide-sequence records, activity annotations, quantitative MIC observations, erythrocyte hemolysis records, and provenance information connecting source datasets with derived analytical tables. This collection is the principal entry point for understanding the origin and representation of research data.

## Contents and analytical role

- **Source provenance:** dataset identities, upstream repositories, source-file references, and citations.
- **Peptide curation:** canonical sequence records and curated inputs for AMP recognition.
- **Quantitative activity records:** peptide–pathogen MIC observations assembled for the six PACE target-endpoint groups.
- **Hemolysis records:** source HC₅₀ observations prepared for quantitative hemolysis analysis.
- **Cross-reference tables:** sequence-level and source-matched summaries connecting annotation classes with measured activity.
- **Integrity records:** SHA-256 fingerprints supporting file identification and traceable reuse.

The workbook presents navigable scientific summary tables. CSV files provide row-level records for computational analysis, while the provenance table links datasets to their source context. Together, these materials support classification, potency regression, and candidate design.

The Phase14C input-fingerprint CSV is listed in the preserved Phase14C manifest but is not present in the current tracked repository. Its expected hash is retained here as provenance metadata; it must not be treated as a hash verified against a currently deposited file. See [the Phase14C package-manifest audit](../docs/15_PHASE14C_PACKAGE_MANIFEST_AUDIT.md) for the unresolved-file record.

## Recommended use

Begin with the provenance table and workbook index, then inspect the relevant CSV according to the research question. Preserve source identifiers and measurement context when selecting records for downstream analyses.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| mic_eskape_independently_curated.csv | 8778 | pace_phase4_analysis/mic_eskape_independently_curated.csv | `416000ae800f0a4a7d85926cc592c855ed90a45841fe406642cf184662fd3f0f` |
| hemolysis_original_curation.csv | 1271 | pace_phase7_hemolysis/hemolysis_original_curation.csv | `e921c8a35bbf0640a19deca27b45022ee7c1df60e7f801b75965eba57256372b` |
| Phase14A_source_matched_peptide_level_summary.csv | 4 | pace_phase14a_analysis/Phase14A_source_matched_peptide_level_summary.csv | `1018702c7b4dc31cc87d0c219943df844057f746b5eebf8fa7c1968bc6ef5e2a` |
| AMP_annotation_versus_measured_MIC_cross_tab.csv | 3 | pace_phase12b_analysis/AMP_annotation_versus_measured_MIC_cross_tab.csv | `a4e1933bfaac07c4251ce324482afcb68bf4ef2bd473b9822bb6a7514dafa921` |
| Phase14C_seven_original_input_sha256.csv *(manifest-listed; not currently deposited)* | 7 | pace_phase14c_analysis/Phase14C_seven_original_input_sha256.csv | `10839568ad96f72ba696e9ee45a4d55cce1f432efe92fc7d420673d01c066baa` |
| Supplementary_Data_S1(1).xlsx |  | Supplementary_Data_S1(1).xlsx | `cca3dc4404541d512e871b19521b2db67b1e8a7b9bccc340c5862b9dd323abe0` |
| S01_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `78ed4a9a5a0607f207fbb0934006e1cd52fbd51dc2b5ca3ba7907a53ba3bc5a0` |
