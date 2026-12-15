# PACE documentation and original research ownership review

## Purpose

This note records editorial changes made to explain the PACE study more directly and to distinguish the research team's own computational work from the external datasets and software acknowledged as inputs or comparators.

## PACE is the study team's own computational research

The PACE-specific research design, data preparation, sequence-feature engineering, model development and evaluation, pathogen-associated MIC analyses, hemolysis modeling, genetic-algorithm implementation, candidate prioritization, and supporting analysis scripts form the computational work carried out for this study.

External resources such as AMPlify, GRAMPA, Hemolytik-derived records, ESM-2, AMPScanner, QMAP, HydrAMP, and AMPGAN v2 are identified as source datasets, pretrained methods, or comparison resources where applicable. Their use does not change the authorship of the PACE-specific analyses and implementation. The relevant original sources must remain credited, and the documentation must not imply that third-party datasets or pretrained models were created by the PACE team.

## Editorial changes

- Reframed the start guide around the study's research questions, analysis stages, original implementation, and findings.
- Replaced generic project language with descriptions of the actual feature engine, models, endpoints, genetic algorithm, candidate outputs, and analysis scripts.
- Clarified the distinction between experimental source observations, curated analytical labels, model-derived estimates, and designed peptide candidates.
- Removed wording that made the project sound primarily like a collection of externally produced materials.
- Kept technical checks in their proper role: they test code structure, file integrity, and project organization; they are not the scientific contribution itself.

## Remaining factual checks

| Topic | Current record | Required action |
|---|---|---|
| Phase14C materials | The existing audit reports 15 of 19 listed items verified; four named items were not found in the inspected tracked paths. | Locate the original files if they are required. Do not recreate them from summaries. |
| MIC paired sign-flip analysis | The result table is present, but its original script, random seed, and Monte Carlo replicate count are not identified in the deposited record. | Find the original inputs and analysis settings before describing the test as independently repeated. |
| ESM-2 representations | The project includes representation benchmarking; full independent regeneration of all original embeddings has not been established in the inspected records. | State the exact model revision, tokenization, pooling, preprocessing, and software versions if these details are available. |
| Genetic-algorithm runs | The project documents eight objective configurations across ten shared seeds, giving 80 run files. | Ensure manuscript summaries are linked to the corresponding run files and analysis code. |
| Full analysis execution | The repository contains the primary pipeline, analysis scripts, input definitions, and computational checks. Some historical stages may depend on fitted-model files or source versions not included in the current project. | Describe which stages were run by the team and which inputs or fitted objects are required to execute them again. |
| Third-party terms | The study uses external datasets and software. | Retain source citations and check the reuse terms of each upstream resource. |
| Publication details | A permanent DOI or final journal citation is not specified in the current citation guide. | Add formal publication metadata when assigned. |

## Writing principles

- Describe the PACE methods as methods developed and implemented for this study where the source code supports that statement.
- Attribute public datasets, pretrained models, and third-party tools to their original creators.
- Report the cohort, endpoint, evaluation design, and metric together.
- Label candidate MIC, HC₅₀, and selectivity values as predictions unless supported by laboratory measurements.
- Avoid calling a software check proof of biological validity or complete rerunning of the study.
- Preserve the original S01–S12 research materials, source measurements, candidate sequences, model outputs, and analysis records.

## Overall assessment

The project should be presented first as the PACE team's computational research: the team defined the analysis workflow, implemented the PACE-specific code, evaluated the models, carried out the comparative analyses, and used the genetic algorithm to prioritize candidate sequences. External resources should be described accurately as data sources, pretrained methods, or comparators. This is a more faithful description of the project's intellectual and technical contribution than language that foregrounds file storage or repository maintenance.
