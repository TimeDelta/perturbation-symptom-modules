import json, numpy as np, collections
D=json.load(open('diag_b.json'))
J=json.load(open('/home/user/perturbation-symptom-modules/docs/generated/planted_head_checks.json'))['attention_runs']
kinds=['mean','signed_maximum_magnitude','median','signed_standard_deviation','power_mean','type_weighted','type_contrast','type_conjunction','least_moved']
def table(runs,label,measure='spearman_with_planted_value'):
    by=collections.defaultdict(list)
    for r in runs:
        for k in kinds:
            v=[m[measure] for m in r['modules'] if m['kind']==k and m[measure] is not None]
            by[k].append(np.mean(v))
    print(f"{label:70s} n={len(runs)} "+' '.join(f"{k[:9]}={np.mean(by[k]):.2f}[{' '.join(f'{x:.2f}' for x in by[k])}]" for k in kinds))
def sel(src,**kw): return sorted([r for r in src if all(r.get(k)==v for k,v in kw.items())], key=lambda r:r['seed'])
for meas in ('spearman_with_planted_value','auroc'):
    print('=====',meas)
    for churn in (0.0,0.2):
        for arm in ('attention_as_ruled','attention_unflipped','attention_with_type_key_bias','one_number_pooling'):
            table(sel(J,arm=arm,churn_rate=churn,num_training=1200),f'AS BUILT original world {arm} churn {churn}',meas)
            table(sel(D,world='flipped_planted',arm=arm,churn_rate=churn,epochs=300),f'flipped-planted world {arm} churn {churn}',meas)
    table(sel(D,world='original',arm='attention_with_type_key_bias',force_unflipped=True),'original world, key bias arm with signs forced +1 (unflipped+bias) churn 0',meas)
    table(sel(D,world='original',arm='attention_unflipped',epochs=1200),'original world unflipped 1200 epochs churn 0',meas)
    table(sel(D,world='flipped_planted',arm='attention_as_ruled',epochs=1200),'flipped-planted as_ruled 1200 epochs churn 0',meas)
    table(sel(D,world='flipped_planted',arm='attention_with_type_key_bias',epochs=1200),'flipped-planted key bias 1200 epochs churn 0',meas)
table(sel(D,world='flipped_planted',arm='attention_as_ruled',churn_rate=0.0,epochs=300),'planted auroc flipped world','planted_auroc')
