"""Read-only audit of archived S05, S08 and S11 numerical results.
Usage: python audit.py repository.zip output_directory
Dependencies: pandas, numpy. No models fitted or new sequences generated.
"""
import sys, zipfile
from pathlib import Path
import numpy as np
import pandas as pd

source, output = sys.argv[1:3]
out = Path(output); out.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(source) as z:
    def read(filename):
        names = [n for n in z.namelist() if n.endswith('/'+filename)]
        assert len(names) == 1, (filename, names)
        return pd.read_csv(z.open(names[0]))
    def save(name, d):
        d.to_csv(out/name, index=False)
    d = read('Phase14C_all7_aligned_out_of_fold_residuals.csv')
    assert len(d)==10049 and not d.duplicated(['target','sequence']).any()
    rows=[]
    for target,g in d.groupby('target'):
        for method,col in [('random_oof','ordinary_cv_pred_log10'),('similarity_group_oof','similarity_group_cv_pred_log10')]:
            e=g.observed_log10-g[col]
            rows.append(dict(target=target,source=method,n=len(e),rmse_log10=np.sqrt(np.mean(e**2)),mae_log10=np.mean(abs(e)),abs_error_q90_log10=np.quantile(abs(e),.9,method='higher')))
    calc=pd.DataFrame(rows)
    ref=read('Phase14C_heldout_residual_quantiles.csv')
    check=calc.merge(ref,on=['target','source','n'],validate='one_to_one',suffixes=('_calculated','_archived'))
    for m in ['rmse_log10','mae_log10','abs_error_q90_log10']:
        check[m+'_difference']=check[m+'_calculated']-check[m+'_archived']
        assert np.max(abs(check[m+'_difference']))<1e-10
    save('residual_metrics_verified.csv',check)
    p=calc.pivot(index='target',columns='source',values=['rmse_log10','mae_log10'])
    delta=pd.DataFrame({'target':p.index,'RMSE_increase_pct':100*(p['rmse_log10']['similarity_group_oof'].values/p['rmse_log10']['random_oof'].values-1),'MAE_increase_pct':100*(p['mae_log10']['similarity_group_oof'].values/p['mae_log10']['random_oof'].values-1)})
    save('similarity_group_error_increase.csv',delta)
    c=read('hemolysis_split_conformal_oof.csv'); rows=[]
    for k in ['80','90']:
        covered=c.observed.between(c['lower'+k],c['upper'+k]); width=c['upper'+k]-c['lower'+k]
        rows.append(dict(n=len(c),nominal_coverage=int(k)/100,covered_n=int(covered.sum()),observed_coverage=covered.mean(),median_width_log10=width.median()))
    save('HC50_conformal_coverage.csv',pd.DataFrame(rows))
    a=read('Phase14C_all7_endpoint_applicability_domain.csv'); assert len(a)==140 and not a.duplicated(['peptide_id','target']).any()
    a['above_p95_recalculated']=a.lead_mean5NN_distance>a.reference_p95
    save('applicability_summary.csv',a.groupby('target').agg(n=('peptide_id','size'),min_percentile=('reference_percentile','min'),median_percentile=('reference_percentile','median'),max_percentile=('reference_percentile','max'),n_above_p95=('above_p95_recalculated','sum')).reset_index())
    s=read('Phase14C_original_leads_rank_and_filter_stress.csv'); cols=[c for c in s if 'frequency' in c]
    save('rank_stress_summary.csv',s[cols].agg(['min','mean','max']).T.reset_index(names='metric'))
    r=read('Phase14C_original_vs_reconstructed_model_predictions.csv'); r['abs_difference']=abs(r.independent_refit_log10-r.original_log10)
    save('refit_difference_summary.csv',r.groupby('endpoint').abs_difference.agg(['size','mean','max']).reset_index())
    e=read('Phase14C_original_leads_uncertainty_envelope.csv')
    save('uncertainty_envelope_summary.csv',pd.DataFrame([dict(n=len(e),worst_MIC_upper_stress_min=e.worst_MIC_upper_stress_uM.min(),worst_MIC_upper_stress_max=e.worst_MIC_upper_stress_uM.max(),SI_lower_stress_min=e.SI_lower_stress.min(),SI_lower_stress_max=e.SI_lower_stress.max(),n_upper_stress_at_most_32=int((e.worst_MIC_upper_stress_uM<=32).sum()),n_lower_stress_at_least_10=int((e.SI_lower_stress>=10).sum()))]))
    g=read('phase11f_all_sequence_model_rescoring.csv'); g['passes_both']=(g.pred_worst_MIC_uM<=32)&(g.pred_SI_fold>=10)
    def summary(x):
        return x.groupby('library').agg(n=('sequence','size'),unique_n=('sequence','nunique'),mean_length=('length','mean'),min_length=('length','min'),max_length=('length','max'),mean_pred_geomMIC_uM=('pred_geom_mean_MIC_uM','mean'),mean_pred_worstMIC_uM=('pred_worst_MIC_uM','mean'),mean_pred_SI_fold=('pred_SI_fold','mean'),n_satisfying_model_cutoffs=('passes_both','sum')).reset_index()
    save('generative_library_summary.csv',summary(g))
    names=['PACE_posthoc12to25_10seed200','HydrAMP_released100','AMPGANv2_reconstructed_positive1000']
    common=g[g.library.isin(names)&g.length.between(22,25)]
    save('generative_common_length_summary.csv',summary(common))
    save('generative_common_length_counts.csv',common.groupby(['library','length']).size().reset_index(name='n'))
print('Audit completed. Outputs:',out)
