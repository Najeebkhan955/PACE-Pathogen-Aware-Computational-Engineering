# Scientific interpretation and claim boundaries

This document summarizes how the deposited PACE results should be interpreted. It is intended to prevent computational outputs from being described as experimentally established antimicrobial efficacy.

## 1. AMP recognition is not pathogen-specific activity

The AMP classifier estimates similarity to the AMP annotation/training class. It does not directly estimate the probability that a peptide inhibits a particular ESKAPE-associated pathogen. In the direct overlap analysis, the 90-descriptor classifier showed weak discrimination of measured strong versus weak MIC outcomes (held-out ROC-AUC 0.587; external ROC-AUC 0.446; combined ROC-AUC 0.504). Therefore, report this output as AMP-likeness or AMP-class probability, not as a probability of pathogen inhibition. See [S03 direct classifier/MIC overlap metrics](../S03/DATA/direct_AMP_classifier_measuredMIC_overlap_metrics.csv) and [S01 annotation/MIC cross-tabulation](../S01/DATA/AMP_annotation_versus_measured_MIC_cross_tab.csv).

## 2. Classification benchmarks are cohort-dependent

The external classifier benchmark and the direct measured-activity control analysis answer different questions and use different eligible cohorts. Overall external classification performance should not be generalized to all peptide lengths or to pathogen-specific antimicrobial activity. The 10–30 amino-acid stratum and composition-matched diagnostics are important context for the 28–30 amino-acid designed candidates. Consult the cohort definitions and stratified metrics in [S02](../S02/README.md) and [S03](../S03/README.md).

## 3. MIC endpoints are ESKAPE-associated, not uniformly species-specific

The deposited quantitative endpoints include pooled species definitions: the *E. faecium*-associated endpoint includes *E. faecium* and *E. faecalis*, while the *E. cloacae*-associated endpoint includes records historically labelled *E. aerogenes* (now *Klebsiella aerogenes*). These should be described using the deposited endpoint names rather than as pure strain-specific susceptibility estimates. MIC regressors show moderate, endpoint-dependent predictive performance, leaving substantial unexplained variation. See [source definitions](../DATA_SOURCES.md) and [S04](../S04/README.md).

## 4. Measured spectrum coverage is sparse

The measured-spectrum collection is uneven across pathogens; only a small subset of sequences has measurements across all six endpoint groups. Broad-spectrum activity therefore cannot be inferred from one or two target measurements or from a multitask model alone. Claims of broad-spectrum activity require prospective, standardized, multi-pathogen MIC testing. See [S07 measured-spectrum summary](../S07/DATA/Phase14A_measured_spectrum_summary.csv).

## 5. Candidate properties are model-derived hypotheses

The 20 designed sequences are computationally prioritized candidates. Their predicted MIC, HC50 and selectivity ratios are not measured outcomes. Residual-based stress analyses show that prediction error can materially change candidate rankings and conservative estimates; these diagnostics are not calibrated individual prediction intervals or probabilities of success. A candidate passing a descriptor applicability-domain screen is not thereby experimentally validated or guaranteed to be safe. See [S08 candidate and applicability-domain records](../S08/README.md), [S05 uncertainty records](../S05/README.md), and [S08 lead stress diagnostics](../S08/DATA/Phase14C_original_leads_uncertainty_envelope.csv).

## 6. Optimization and generative-model comparisons are conditional

Genetic-algorithm outputs depend on the selected fitness terms, predictor family, constraints and random seed. The deposited objective-ablation and matched-budget comparisons do not establish a universal optimizer winner. Generative-library comparisons are exploratory when candidates are generated and rescored using related surrogate models; this creates evaluator circularity and cannot substitute for prospective assays. See [S09](../S09/README.md), [S10](../S10/README.md), and [S11](../S11/README.md).

## 7. Minimum validation before biological claims

Before describing a designed sequence as an antimicrobial hit, obtain independent synthesis and identity confirmation, standardized MIC measurements against each claimed organism/strain, replicate testing, hemolysis/cytotoxicity measurements, and suitable positive/negative controls. Report assay conditions, peptide modifications, solubility and aggregation observations, and uncertainty. The repository supports computational prioritization and audit; it does not itself provide prospective experimental validation of the 20 leads.
