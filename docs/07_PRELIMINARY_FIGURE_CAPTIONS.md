# Preliminary Figure Captions and Source Notes

These captions correspond to preliminary summary-metric PNG plots generated for manuscript development. They are not a substitute for checking the full methods, split definitions, and source records before submission.

## Figure 2. AMP classification performance across matched evaluation cohorts
Bars show ROC–AUC for PACE 90D, ESM-2, hybrid, and 21D composition representations on the held-out cohort (n=1,328) and external cohort (n=1,722). Values were taken from the all-eligible rows in `S02/DATA/independently_recomputed_classification_metrics.csv`. This is a matched summary-metric comparison, not a plot of ROC curves. The cohort definitions and exact split protocol should be stated consistently with the S02 methods and data records.

## Figure 3. MIC prediction performance across six pathogen-associated endpoints
Points show reported R² values for PACE 90D, ESM-2, and hybrid representations for the six pathogen-associated MIC endpoints. Endpoint sample sizes are shown alongside the labels. Values were taken from `S04/DATA/quantitative_metrics.csv`; the source table also contains three HC₅₀ rows, which are intentionally excluded because Figure 3 is restricted to the six pathogen-associated MIC endpoints. The summary file does not encode the evaluation split for these rows and does not provide uncertainty intervals; neither is inferred or plotted. Confirm transformed units and evaluation protocol against the full S04 records before final submission.

## Figure 4. HC50 prediction performance across evaluated regression models
Bars show R² and labels provide MAE for five evaluated regression models (n=1,271 per model), using `S05/DATA/hemolysis_all5_model_metrics.csv`. Ridge is retained despite its negative R² to present the complete model comparison. A negative R² indicates that squared prediction error exceeds the mean-value baseline on the evaluation observations underlying this summary; the metrics table does not identify the evaluation split. Confirm the target transformation and units in the methods before final submission.

## General notes
- These are summary-metric figures, not ROC curves, calibration plots, or observed-versus-predicted scatterplots.
- No confidence intervals or significance claims are implied.
- Do not interpret predicted activity or HC50 for designed peptides as measured experimental outcomes.
- For final journal files, provide high-resolution PNG/TIFF as requested by the journal and retain the plotting scripts and exact input tables for reproducibility.
