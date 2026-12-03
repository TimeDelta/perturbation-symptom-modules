import sys; sys.path.insert(0,sys.argv[1])
from common import *
from sklearn.metrics import roc_auc_score
for f in ('gate','gate_times_strength'):
    runs=[r for r in TR if r['link_form']==f]
    nd=0; tot_a=0; tot_b=0; frac=0; closed_mass=[]; rk={300:[],1200:[]}; dA={300:[],1200:[]}
    exvals_open=[]; 
    for r in runs:
        s=PL[r['world_seed']]; tt=np.array(r['test_time_values']); ex=np.array(r['expected_values'])
        a=tt>0; b=ex>0.5
        if (a!=b).any(): nd+=1
        tot_a+=(a&~b).sum(); tot_b+=(b&~a).sum()
        frac+=((tt>0)&(tt<1)).sum() if f=='gate' else 0
        c=~a
        closed_mass.append(ex[c].max() if c.any() else 0)
        if c.any() and (s[c]>0).any() and (ex[c]>0).any():
            rk[r['num_training']].append(roc_auc_score(s[c]>0, ex[c]))
        dA[r['num_training']].append(r['auroc_expected']-r['auroc_test_time'])
    print(f, 'fits',len(runs),'fits where test>0 set != exp>0.5 set:',nd,' links test-open not exp>0.5:',tot_a,' reverse:',tot_b, ' fractional test-time gate links:',frac)
    print('   max expected value among test-time-closed links: mean %.3f max %.3f'%(np.mean(closed_mass),np.max(closed_mass)))
    for n in (300,1200):
        print('   n',n,'AUROC of expected value ranking planted vs unplanted among test-closed links:',ms(rk[n]),' AUROC gain exp-test:',ms(dA[n]))
# per-arm AUROC gain where expected>0 set is large
print()
for n in (300,1200):
  for ch in (0.0,0.2):
    for f in ('gate','gate_times_strength'):
      for st in ('half_open','built_expected_link','mostly_open'):
        for sc in ('none','ramp','delay_then_ramp'):
            runs=[r for r in TR if r['price_arm']==REF and r['start']==st and r['schedule']==sc and r['num_training']==n and r['churn_rate']==ch and r['link_form']==f]
            d=[r['auroc_expected']-r['auroc_test_time'] for r in runs]
            if abs(np.mean(d))>=0.01: print(n,ch,f,st,sc,'AUROC exp-test %.3f [%.3f, %.3f]'%(np.mean(d),min(d),max(d)),' test-time open',np.mean([r['open_test_time']['open'] for r in runs]),' exp>0 open',np.mean([r['open_expected_above_0']['open'] for r in runs]))
