# S11 — External generated libraries and comparative rescoring

## Research overview

S11 presents comparative peptide-library analyses involving HydrAMP and AMPGAN v2 alongside PACE-generated sequences. It brings together generated sequence libraries, common-surrogate rescoring outputs, sequence-property summaries, novelty and diversity descriptors, and length-stratified comparative tables.

## Contents and analytical role

- **HydrAMP library:** FASTA sequences and comparative records for the selected released library.
- **AMPGAN v2 library:** reconstructed AMP-positive-conditioned sequences and associated generation metadata.
- **Per-sequence rescoring:** common PACE-model predictions for evaluated peptide libraries.
- **Sequence properties:** peptide length, net charge, and other sequence-derived descriptors.
- **Novelty and diversity:** reference-sequence similarity and within-library sequence comparisons.
- **Library summaries:** aggregate statistics for each generated or selected sequence collection.
- **Length-band sensitivity:** comparisons within the defined common peptide-length interval.
- **Generator records:** source inventories, run metadata, FASTA/CSV alignment information, and analysis outputs.

The S11 workbook offers an overview of the comparative library analysis. FASTA, CSV, and JSON files preserve individual sequences, prediction values, generation metadata, and descriptor calculations for independent inspection.

## Interpretation and provenance

The AMPGAN v2 collection contains 1,000 unique, canonical AMP-positive-conditioned sequences reconstructed using the reported v2.0 architecture and restored checkpoint weights. The archived reconstruction checks support sequence and tensor-shape consistency; however, exact forward-pass equivalence with the historical native TensorFlow implementation has not been established. These records should therefore be described as **AMPGAN v2 reconstructed candidates**, not confirmed native-generation outputs or experimentally validated antimicrobial peptides. The additional 1,024 non-AMP-conditioned generated records are not part of the AMP-positive comparison.

All MIC, HC50, and selectivity values in the cross-library rescoring tables are **predictions from the common PACE quantitative-model family**, not experimental measurements. Because PACE candidates were optimized using related reward models, this evaluator is not an independent or unbiased test of comparative efficacy and may favor PACE-selected sequences. The common 22–25 aa analysis is a length-band sensitivity analysis, not a fully matched experimental comparison; it does not remove differences in generation objectives, selection procedures, or candidate sampling. HydrAMP represents the released starter-kit top-100 collection, rather than a verified reproduction of every peptide tested in the original publication. No biological superiority or wet-lab activity should be inferred from these computational comparisons alone.

## Recommended use

Use per-sequence tables to connect each library member with its descriptor and model-score records. Identify the generation source and scoring model when reporting cross-library comparisons, and describe surrogate scores as computational estimates. Keep reconstruction status, model-evaluator provenance, and library-selection differences explicit in manuscripts and presentations.

## Complete files

| File | Rows (where applicable) | Source archive | SHA256 |
|---|---:|---|---|
| phase11_external_comparison_per_sequence.csv | 120 | pace_phase11_analysis/phase11_external_comparison_per_sequence.csv | `cb8d29e29acd062c89d03b6e111fc5098ec5183dddcdb390d50da141d05f0f40` |
| phase11_external_comparison_summary.csv | 2 | pace_phase11_analysis/phase11_external_comparison_summary.csv | `676a7b9007ab46eadc50355e531ae66f517393027b9612d70894fdd2ca1a5a4b` |
| phase11_external_model_rescoring.csv | 320 | pace_phase11_analysis/phase11_external_model_rescoring.csv | `a3b5ce8cc80c41ef0515e19c62d72f2ef2ce842fdc3123624310ee49a6ed0a3c` |
| phase11f_all_sequence_model_rescoring.csv | 2762 | pace_phase11f_analysis/phase11f_all_sequence_model_rescoring.csv | `795c5b6e61ab38d9d5f4b4446d5211fd0710949dd508284ffd172e8b9813a239` |
| phase11f_sequence_properties_and_novelty.csv | 2762 | pace_phase11f_analysis/phase11f_sequence_properties_and_novelty.csv | `3d60eafc47e5966ad0aaecfceaa98d676e61b69126a2a944fcf9fe0b8330e0e1` |
| phase11f_library_summary.csv | 6 | pace_phase11f_analysis/phase11f_library_summary.csv | `ce5d59270d18a47f1fffd0e74c1bb0b2b90939e3bb2bde79d00c1bae5faef5db` |
| phase11f_common_length_22to25_sensitivity.csv | 3 | pace_phase11f_analysis/phase11f_common_length_22to25_sensitivity.csv | `9231915dbc329f37a176c6205fa95d611015565384c256f171f98cedf326afe9` |
| phase11_PACE_12to25_posthoc_selections.csv | 200 | pace_phase11_analysis/phase11_PACE_12to25_posthoc_selections.csv | `7a6602abe6361024b2f045cde699e4a9184bd9e5d8f8fad67cd0b3509e59ab3b` |
| phase11_PACE_12to25_10seed_summary.csv | 10 | pace_phase11_analysis/phase11_PACE_12to25_10seed_summary.csv | `c48cc5dd7068ad04f0c1e351af386ddda39cc6e6cc5afe6c5bba997286fed103` |
| HydrAMP_official_style_1.fasta |  | PACE_Phase11_Analysis_Only_Package.zip::HydrAMP_official_style_1.fasta | `146663dfdaa4635b779cfc83d942420520d51bc0877bea6271b7100cbe638dc5` |
| ampganv2_positive_conditioned_canonical.fasta |  | PACE_Phase11E5_Results.zip::ampganv2_positive_conditioned_canonical.fasta | `08eb87b0badc7b144e9701182a0be7d4e6ba856d0ab0163724f254bdf28b0cda` |
| ampganv2_positive_conditioned_raw.csv | 1000 | PACE_Phase11E5_Results.zip::ampganv2_positive_conditioned_raw.csv | `32b5007c683bb9ee41964d512e671da5099627cb9ba2d3f3a8c532f587a74e27` |
| generator_restored_variable_inventory.json |  | PACE_Phase11E5_Results.zip::generator_restored_variable_inventory.json | `66941b81bc8bd57ab0af8eea75f9071313ea2bdaec0a8dd04e6b621cd1a95c37` |
| status.json |  | PACE_Phase11E5_Results.zip::status.json | `8f42aac02d04a94a83283066fb784f14f58a80f354979fc20763459fea049a23` |
| S11_Supplementary_Tables.xlsx |  | Generated with artifact_tool from original verified CSV files | `731dcd0069dad9dde1b1b8fb84732e6c9312a1767aa8c66624c014117930bbcb` |
