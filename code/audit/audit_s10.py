"""Read-only audit of archived S10 benchmark. No model fitting or sequence generation."""
import argparse, hashlib, io, itertools, json, zipfile
from pathlib import Path
import numpy as np
import pandas as pd

p=argparse.ArgumentParser(); p.add_argument('repository',type=Path); p.add_argument('--out',type=Path,default=Path('phase_c_audit')); args=p.parse_args()
args.out.mkdir(exist_ok=True,parents=True)
with zipfile.ZipFile(args.repository) as repo:
    names=sorted(n for n in repo.namelist() if '/S10/DATA/' in n and '.zip.part' in n)
    blob=b''.join(repo.read(n) for n in names)
    assert hashlib.sha256(blob).hexdigest()=='54f5e7472bbd0b638813d4415aabbb68134177500a4ea996ad0ee6cb314517cd'
    reported=pd.read_csv(repo.open(next(n for n in repo.namelist() if n.endswith('/S10/DATA/paired_comparisons_independent.csv'))))
with zipfile.ZipFile(io.BytesIO(blob)) as arc:
    meta=json.loads(arc.read('protocol_metadata.json'))
    seeds=meta['seeds']; algs=['Fixed-weight GA','NSGA-II']; checks=[]; leads=[]
    summaries=pd.concat([pd.read_csv(arc.open(f'seed_{s}_summary.csv')) for s in seeds],ignore_index=True)
    for seed in seeds:
        for alg in algs:
            short=alg.replace(' ','_')
            d=pd.read_csv(arc.open(f'{short}_{seed}_full_archive.csv'))
            feasible=(d.p_amp>=.9)&(d.mic_worst<=np.log10(32))&(d.ti>=1)&(d.sim<.55)
            checks.append({'seed':seed,'algorithm':alg,'rows':len(d),'unique_sequences':d.sequence.nunique(),'feasible':int(feasible.sum()),'min_length':int(d.length.min()),'max_length':int(d.length.max())})
            for policy in ['scalar','pareto']:
                l=pd.read_csv(arc.open(f'{short}_{policy}_{seed}_leads.csv'))
                pairs=[]
                # Only summarize archived diversity, not output any sequences.
                km=[set(s[i:i+3] for i in range(len(s)-2)) for s in l.sequence]
                for x,y in itertools.combinations(km,2): pairs.append(len(x&y)/len(x|y))
                leads.append({'seed':seed,'algorithm':alg,'selection_policy':policy,'n_leads':len(l),'all_leads_in_archive':bool(l.sequence.isin(d.sequence).all()),'all_leads_feasible':bool(l.sequence.isin(d.loc[feasible,'sequence']).all()),'max_pairwise_3mer_similarity':max(pairs),'mean_predicted_mic_um':float((10**l.mic_mean).mean()),'mean_predicted_worst_mic_um':float((10**l.mic_worst).mean()),'mean_predicted_selectivity':float((10**l.ti).mean()),'mean_amp_probability':l.p_amp.mean(),'mean_known_3mer_similarity':l.sim.mean(),'median_pairwise_3mer_similarity':np.median(pairs),'mean_length':l.length.mean()})
checks=pd.DataFrame(checks); leads=pd.DataFrame(leads)
assert len(checks)==20 and (checks.unique_sequences==9000).all() and (checks.rows==9000).all()
assert len(leads)==40 and (leads.n_leads==20).all() and leads.all_leads_in_archive.all() and leads.all_leads_feasible.all()
metrics=['mean_predicted_mic_um','mean_predicted_worst_mic_um','mean_predicted_selectivity','mean_amp_probability','mean_known_3mer_similarity','median_pairwise_3mer_similarity']
merged=leads.merge(summaries[['seed','algorithm','selection_policy','hypervolume_3d']+metrics],on=['seed','algorithm','selection_policy'],suffixes=('','_reported'),validate='one_to_one')
assert max(float((merged[m]-merged[m+'_reported']).abs().max()) for m in metrics)<1e-9

def bh(vals):
    vals=np.asarray(vals); order=np.argsort(vals); sorted_q=np.minimum.accumulate((vals[order]*len(vals)/np.arange(1,len(vals)+1))[::-1])[::-1]; out=np.empty_like(vals); out[order]=np.minimum(sorted_q,1); return out

def signflip(d):
    a=np.asarray(d); s=np.array(list(itertools.product([-1,1],repeat=len(a))))
    return float(np.mean(np.abs(s@a)>=abs(a.sum())-1e-12))
rows=[]; rng=np.random.default_rng(20261129)
for policy in ['scalar','pareto']:
    sub=merged[merged.selection_policy==policy]
    for m in ['hypervolume_3d']+metrics:
        w=sub.pivot(index='seed',columns='algorithm',values=m).reindex(seeds)
        d=(w['NSGA-II']-w['Fixed-weight GA']).to_numpy()
        boot=d[rng.integers(0,len(d),size=(20000,len(d)))].mean(axis=1)
        rows.append(dict(selection_policy=policy,metric=m,n=len(d),fixed_mean=w['Fixed-weight GA'].mean(),nsga_mean=w['NSGA-II'].mean(),mean_nsga_minus_fixed=d.mean(),CI95_low=np.quantile(boot,.025),CI95_high=np.quantile(boot,.975),exact_p=signflip(d),n_positive=int((d>0).sum()),n_negative=int((d<0).sum())))
res=pd.DataFrame(rows); res['BH_q_14']=bh(res.exact_p)
res=res.merge(reported[['selection_policy','metric','exact_two_sided_sign_flip_p','BH_FDR_q_all14']],on=['selection_policy','metric'],validate='one_to_one')
assert np.allclose(res.exact_p,res.exact_two_sided_sign_flip_p) and np.allclose(res.BH_q_14,res.BH_FDR_q_all14)
# Hypervolume is archive-level and repeated identically across both selection policies.
assert np.allclose(merged[merged.selection_policy=='scalar'].sort_values(['seed','algorithm']).hypervolume_3d,merged[merged.selection_policy=='pareto'].sort_values(['seed','algorithm']).hypervolume_3d)
sens=res[~((res.selection_policy=='pareto')&(res.metric=='hypervolume_3d'))].copy(); sens['BH_q_13_sensitivity']=bh(sens.exact_p)
for name,df in [('archive_audit',checks),('lead_summary_recalculated',leads),('paired_tests_14',res),('paired_tests_13_sensitivity',sens)]: df.to_csv(args.out/f'{name}.csv',index=False)
(args.out/'protocol_metadata.json').write_text(json.dumps(meta,indent=2))
print('Archive rows',checks.rows.sum(),'Lead rows',leads.n_leads.sum(),'minimum q14',res.BH_q_14.min(),'min q13',sens.BH_q_13_sensitivity.min())
print(res[['selection_policy','metric','fixed_mean','nsga_mean','mean_nsga_minus_fixed','exact_p','BH_q_14']].to_string(index=False))
