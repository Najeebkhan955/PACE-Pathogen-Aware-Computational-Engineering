# Documentation editorial review: clarity, completeness, and evidence boundaries

## Scope of this review

This review evaluates the public-facing research documentation for clarity, consistency, scientific precision, navigation, and reproducibility language. It is an editorial review of existing project records. It does not generate new scientific results, modify experimental observations, retrain models, rerun the genetic algorithm, or validate biological activity.

## Editorial improvements made on this branch

- Reworked the repository entry guide so a reader can move from the study overview to source provenance, supplementary evidence, implementation, outputs, and reproducibility requirements in a logical order.
- Added an explicit distinction among source measurements, curated analytical labels, model predictions, and computationally designed candidates.
- Clarified that repository-integrity checks and successful CI runs do not establish full scientific reproduction.
- Reorganized the code guide around the different roles of the primary pipeline, supporting analyses, notebooks, audit utilities, and repository checks.
- Reduced repeated promotional or generic phrasing and replaced it with descriptions of what a reader can inspect and what each record can establish.

## Does the writing appear AI-generated?

No reliable determination of authorship can be made from prose style alone, and AI-detection tools cannot establish whether a document was written by a person or a model. The previous documentation did contain some stylistic features that can make technical writing feel generic or machine-assisted:

1. Repeated descriptions of the same directory structure in multiple sections.
2. Frequent use of broad phrases such as “reproducible, data-driven workflow” without immediately identifying the actual files or checks.
3. Repeated statements that the repository “brings together” data, code, results, and documentation.
4. Long lists of analytical components without explaining their evidentiary status.
5. Repetition of the distinction between predictions and laboratory measurements in several places without a single clear interpretation guide.

The revised guides use more direct language, name the relevant files and research records, and state the limits of what each validation step demonstrates. This improves authorship quality and scientific readability; it does not promise a particular AI-detector score.

## Items that still require project-owner or source-artifact confirmation

| Item | Current documented position | What would resolve it |
|---|---|---|
| Phase14C package completeness | The audit reports 15 of 19 manifest entries verified by exact byte count and SHA-256; four named files were not found in inspected tracked paths. | Recover the original files from the execution workspace or an archived release and verify their original hashes. Do not recreate them from summaries. |
| MIC paired sign-flip provenance | The result table exists, but its original generating script, random seed, and Monte Carlo replicate count are not identified in the deposited record. | Locate the original analysis script, paired inputs, test specification, seed, and replicate count. |
| ESM-2 representation provenance | Existing records document representation benchmarking, but the repository audit does not claim independent regeneration of all original embeddings. | Recover exact model identifier, tokenizer/model revision, pooling method, sequence preprocessing, software versions, and source sequences; then compare against archived outputs. |
| GA run archive | The repository inventory documents eight configurations across ten shared seeds (80 exports). Filename inventory alone does not verify all per-run content or regenerate every manuscript summary. | Inspect each compressed export and link it to the exact runner, configuration, seed, and summary-generation script. |
| Full end-to-end reproduction | Repository checks and CI validate defined integrity, syntax, test, index, and archive conditions. They do not demonstrate a complete rerun of all historical model-training and design stages. | Establish a clean environment, recover all original inputs and fitted artifacts, execute the documented pipeline, and compare outputs under predeclared tolerances. |
| Licensing | The existing attribution guide should be checked against the actual licenses of every upstream dataset, model, and software dependency. A root-level license was not found in the previously inspected paths. | Confirm ownership and third-party terms before adding a repository-wide license. Do not choose one by assumption. |
| Publication citation | The citation guide does not currently identify a permanent archival DOI or final journal citation. | Add the DOI and full bibliographic details only after they are formally assigned. |

## Recommended writing rules for future edits

- Prefer concrete nouns and file paths over broad claims about innovation, robustness, or reproducibility.
- State the cohort, endpoint, evaluation design, and metric together whenever reporting model performance.
- Label every candidate-level activity or selectivity value as predicted unless a corresponding laboratory measurement exists.
- Do not describe a successful checksum, syntax, or CI check as proof of scientific reproducibility.
- Keep the primary eight-by-ten GA archive distinct from S09 and S10.
- Define specialist abbreviations at first use in each standalone guide.
- Avoid adding new performance claims, citations, or biological interpretations unless the underlying record supports them.
- Preserve S01–S12, source measurements, candidate sequences, model predictions, and archived result files.

## Overall editorial assessment

The repository already contains substantial technical detail and several useful provenance and reproducibility notes. Its main documentation weakness was not a lack of technical content; it was repetition and the need to make the evidence boundaries easier to understand. The revised entry and code guides address those issues. The unresolved items listed above are provenance or artifact-recovery questions, not problems that can responsibly be solved by expanding prose alone.
