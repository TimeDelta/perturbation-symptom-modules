import sys; sys.path.insert(0,sys.argv[1])
from common import *
# check worlds agree
bad=0
for r in TR:
    s=PL[r['world_seed']]; t=np.array(r['test_time_values'])
    q=((t>0)&(s==0.9)).sum()/max((s==0.9).sum(),1)
    if abs(q-r['open_test_time']['recall_strong'])>1e-9: bad+=1
print('recall mismatches vs static planted_strength:',bad,'of',len(TR))
print('planted per world seeds0-2:',[(int((PL[s]==0.9).sum()),int((PL[s]==0.3).sum())) for s in range(3)])
def pr(o,s):
    n=o.sum(); tp=(o&(s>0)).sum()
    return (tp/n if n else None, (o&(s==0.9)).sum()/(s==0.9).sum(), (o&(s==0.3)).sum()/(s==0.3).sum(), int(n), int(n-tp))
TH=[0.5,0.2,0.1,0.05,0.01,0.0]
def cell(runs,label):
    print('##',label,'fits',len(runs))
    rows={'test>0':[]}
    for t in TH: rows[f'exp>{t}']=[]
    diff=[]
    for r in runs:
        s=PL[r['world_seed']]; tt=np.array(r['test_time_values']); ex=np.array(r['expected_values'])
        rows['test>0'].append(pr(tt>0,s))
        for t in TH: rows[f'exp>{t}'].append(pr(ex>t,s))
        a=tt>0; b=ex>0.5
        diff.append((int((a&~b).sum()),int((a&~b&(s>0)).sum()),int((a&~b&(s==0.3)).sum()),int((b&~a).sum())))
    for k,v in rows.items():
        P=[x[0] for x in v if x[0] is not None]
        print(f"  {k:9s} open {np.mean([x[3] for x in v]):6.1f}  false {np.mean([x[4] for x in v]):6.1f} (max {max(x[4] for x in v)})  prec {np.mean(P) if P else float('nan'):.2f} [{min(P) if P else 0:.2f}-{max(P) if P else 0:.2f}]  rec0.9 {np.mean([x[1] for x in v]):.2f} [{min(x[1] for x in v):.2f}-{max(x[1] for x in v):.2f}]  rec0.3 {np.mean([x[2] for x in v]):.2f} [{min(x[2] for x in v):.2f}-{max(x[2] for x in v):.2f}]")
    d=np.array(diff); print('  in test>0 not in exp>0.5: mean',d[:,0].mean(),'of which planted',d[:,1].mean(),'weak',d[:,2].mean(),'; in exp>0.5 not test>0:',d[:,3].mean())
    print('  AUROC test/expected:',ms([r['auroc_test_time'] for r in runs]),'|',ms([r['auroc_expected'] for r in runs]), ' diff exp-test:',ms([r['auroc_expected']-r['auroc_test_time'] for r in runs]))
for n in (300,1200):
  for ch in (0.0,0.2):
    for f in ('gate','gate_times_strength'):
        runs=[r for r in TR if r['price_arm']==REF and r['start']=='half_open' and r['schedule']=='delay_then_ramp' and r['num_training']==n and r['churn_rate']==ch and r['link_form']==f]
        cell(runs,f'{f} half_open delay_then_ramp n={n} churn={ch} ref price')
