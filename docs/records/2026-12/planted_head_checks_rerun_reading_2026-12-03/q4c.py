import sys,math; sys.path.insert(0,sys.argv[1])
from common import *
print('median price over the 192 links at the last epoch (nats), half_open delay_then_ramp churn 0; mean over fits [range]')
for n in (300,1200):
  for a in sorted(set(r['price_arm'] for r in TR)):
    for f in ('gate','gate_times_strength'):
        runs=[r for r in TR if r['price_arm']==a and r['start']=='half_open' and r['schedule']=='delay_then_ramp' and r['num_training']==n and r['churn_rate']==0.0 and r['link_form']==f]
        if not runs: continue
        p=[r['price_trace'][-1][1] for r in runs]; p0=[r['price_trace'][0][1] for r in runs]; pm=[r['price_trace'][10][1] for r in runs]
        print(n,f'{a:52s}',f[:4],'end %.2f [%.2f-%.2f]'%(np.mean(p),min(p),max(p)),' epoch0 %.2f'%np.mean(p0),' epoch200 %.2f'%np.mean(pm))
# monotone?
rise=0;tot=0
for r in TR:
    c=[p[2] for p in r['price_trace']]
    m=c.index(max(c)); 
    tot+=1
    if any(c[i+1]>c[i] for i in range(m,len(c)-1)): rise+=1
print('fits whose open count (sampled every 20 epochs) rises again after its peak:',rise,'of',tot)
# fractional links: planted strength
fr=collections.Counter()
for r in TR:
    if r['link_form']!='gate': continue
    s=PL[r['world_seed']]; t=np.array(r['test_time_values'])
    for p in s[(t>0)&(t<1)]: fr[float(p)]+=1
print('fractional test-time gate links by planted strength:',dict(fr))
# weak links opened by gate form: all gate fits
w=collections.Counter()
for r in TR:
    if r['link_form']!='gate': continue
    s=PL[r['world_seed']]; t=np.array(r['test_time_values'])
    w['weak open at 1']+=int(((t==1)&(s==0.3)).sum()); w['weak open fractional']+=int(((t>0)&(t<1)&(s==0.3)).sum())
print(dict(w))
