"""Check B per-module numbers from the JSON: Spearman against the number of flipped members."""
import json, numpy as np, collections
J=json.load(open('/home/user/perturbation-symptom-modules/docs/generated/planted_head_checks.json'))
R=J['attention_runs']
def run(arm,ch,P,seed): return next(r for r in R if r['arm']==arm and r['churn_rate']==ch and r['num_training']==P and r['seed']==seed)
sym=('mean','signed_maximum_magnitude','median','signed_standard_deviation','power_mean')
print('--- churn 0: per module, minority = min(flipped, 12 - flipped); Spearman as_ruled vs unflipped (symmetric kinds + type kinds)')
for P in (300,1200):
    rows=[]
    for seed in (0,1,2):
        a=run('attention_as_ruled',0.0,P,seed); u=run('attention_unflipped',0.0,P,seed)
        for ma,mu in zip(a['modules'],u['modules']):
            f=ma['flipped_members']; rows.append((ma['kind'],min(f,12-f),f,ma['spearman_with_planted_value'],mu['spearman_with_planted_value']))
    by=collections.defaultdict(list)
    for kind,mn,f,sa,su in rows:
        if kind in sym: by[mn].append((sa,su,f))
    print('P',P,'five symmetric kinds: minority size -> n, mean Spearman as_ruled (signed), mean |Spearman| as_ruled, mean Spearman unflipped')
    for mn in sorted(by):
        v=by[mn]; print('  ',mn,len(v),round(np.mean([x[0] for x in v]),2),round(np.mean([abs(x[0]) for x in v]),2),round(np.mean([x[1] for x in v]),2))
    neg=[(k,f,round(sa,2)) for k,mn,f,sa,su in rows if sa is not None and sa<-0.1]
    print('  modules with negative Spearman under as_ruled:',len(neg),'of',len(rows), neg[:12])
    # identical runs where no member is flipped
    z=[(k,sa,su) for k,mn,f,sa,su in rows if f==0]; print('  modules with 0 flipped:',[(k,round(a,3),round(b,3)) for k,a,b in z])
    full=[(k,f,round(sa,3),round(su,3)) for k,mn,f,sa,su in rows if mn<=1]; print('  minority<=1:',full)
print('--- sign of spearman: is logit increasing in planted z? scale may be negative; count modules (all kinds, all churn) with Spearman<0 by arm')
for arm in ('attention_as_ruled','attention_unflipped','attention_with_type_key_bias','one_number_pooling'):
    s=[m['spearman_with_planted_value'] for r in R if r['arm']==arm for m in r['modules'] if m['spearman_with_planted_value'] is not None]
    print(arm, 'n',len(s),'share<0',round(np.mean(np.array(s)<0),2),'mean',round(np.mean(s),2),'mean abs',round(np.mean(np.abs(s)),2))
print('--- flipped count distribution at churn 0 (as_ruled runs):', np.bincount([m['flipped_members'] for r in R if r['arm']=='attention_as_ruled' and r['churn_rate']==0.0 and r['num_training']==1200 for m in r['modules']],minlength=13))
print('--- per-type scales, as_ruled vs unflipped, P=1200 churn 0')
for arm in ('attention_as_ruled','attention_unflipped','attention_with_type_key_bias'):
    for seed in (0,1,2):
        r=run(arm,0.0,1200,seed); print(arm,seed,'value scale',r['per_type_value_scale'],'key scale',r['per_type_key_scale'],'key bias',r['per_type_key_bias'],'loss',round(r['final_training_loss'],4))
print('--- unflipped arm by kind: per-module spearman list, P=1200 churn 0')
for kind in ('type_weighted','type_contrast','type_conjunction','least_moved','median'):
    for arm in ('attention_unflipped',):
        v=[(round(m['spearman_with_planted_value'],2), m['query'], round(m['share_on_most_moved_member'],2), round(m['effective_members'],1), round(m['reached_members'],1)) for seed in (0,1,2) for m in run(arm,0.0,1200,seed)['modules'] if m['kind']==kind]
        print(kind,arm,v)
print('--- test perturbations reaching a module:', np.percentile([m['test_perturbations_reaching_it'] for r in R[:3] for m in r['modules']],[0,25,50,75,100]))
