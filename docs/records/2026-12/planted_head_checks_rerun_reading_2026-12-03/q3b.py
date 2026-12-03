import sys,math; sys.path.insert(0,sys.argv[1])
from common import *
print('deterministic objective at the end (nats total = per entry x n x 12), ref price, churn 0; mean over 6 fits, relative to half_open/delay_then_ramp of same form')
for n in (300,1200):
  for f in ('gate','gate_times_strength'):
    base={}
    for st in ('half_open','built_expected_link','mostly_open'):
      for sc in ('none','ramp','delay_then_ramp'):
        runs=[r for r in TR if r['price_arm']==REF and r['start']==st and r['schedule']==sc and r['num_training']==n and r['churn_rate']==0.0 and r['link_form']==f]
        base[(st,sc)]={(r['world_seed'],r['restart']):r['objective_final']*n*12 for r in runs}
    ref=base[('half_open','delay_then_ramp')]
    for k,v in base.items():
        d=[v[w]-ref[w] for w in v]
        print(n,f[:5],f'{k[0]:20s}{k[1]:16s} obj-ref nats: mean {np.mean(d):8.1f} [{min(d):8.1f},{max(d):8.1f}]')
    # gate vs gts
print()
for n in (300,1200):
    a={(r['world_seed'],r['restart']):r['objective_final']*n*12 for r in TR if r['price_arm']==REF and r['start']=='half_open' and r['schedule']=='delay_then_ramp' and r['num_training']==n and r['churn_rate']==0.0 and r['link_form']=='gate'}
    b={(r['world_seed'],r['restart']):r['objective_final']*n*12 for r in TR if r['price_arm']==REF and r['start']=='half_open' and r['schedule']=='delay_then_ramp' and r['num_training']==n and r['churn_rate']==0.0 and r['link_form']=='gate_times_strength'}
    print(n,'gts minus gate objective nats (half_open delay):',[round(b[k]-a[k],1) for k in sorted(a)])
# layer-1 keep set at ref price for worlds 0-2 vs trained set
print('\nlayer-1 keep set under ref price (gain > ln192 + R_uniform) vs trained open sets (half_open, delay_then_ramp, churn 0, ref price)')
for n in (300,1200):
    for w in range(3):
        st=[r for r in ST if r['seed']==w and r['num_training']==n][0]
        g=np.array(st['gains']); Rn=np.array(st['number_cost_uniform']); s=PL[w]
        keep=g>math.log(192)+Rn
        line=f"n={n} world {w}: layer1 keeps strong {int((keep&(s==0.9)).sum())}/{int((s==0.9).sum())} weak {int((keep&(s==0.3)).sum())}/{int((s==0.3).sum())} false {int((keep&(s==0)).sum())}"
        for f in ('gate','gate_times_strength'):
            for r in [r for r in TR if r['price_arm']==REF and r['start']=='half_open' and r['schedule']=='delay_then_ramp' and r['num_training']==n and r['churn_rate']==0.0 and r['link_form']==f and r['world_seed']==w]:
                o=np.array(r['test_time_values'])>0
                line+=f" | {f[:4]} r{r['restart']}: S{int((o&(s==0.9)).sum())} W{int((o&(s==0.3)).sum())} F{int((o&(s==0)).sum())} both {int((o&keep).sum())} trained-only {int((o&~keep).sum())} (planted {int((o&~keep&(s>0)).sum())}) layer1-only {int((keep&~o).sum())} (planted {int((keep&~o&(s>0)).sum())})"
        print(line)
# gains of the false links trained opens
print('\nlayer-1 profile gain of unplanted links the trained head opens (same arm), and of planted strong links it leaves closed')
for n in (300,1200):
  for f in ('gate','gate_times_strength'):
    gf=[];gm=[]
    for r in [r for r in TR if r['price_arm']==REF and r['start']=='half_open' and r['schedule']=='delay_then_ramp' and r['num_training']==n and r['churn_rate']==0.0 and r['link_form']==f]:
        st=[x for x in ST if x['seed']==r['world_seed'] and x['num_training']==n][0]
        g=np.array(st['gains']); s=PL[r['world_seed']]; o=np.array(r['test_time_values'])>0
        gf+=list(g[o&(s==0)]); gm+=list(g[~o&(s==0.9)])
    print(n,f,'false-open gains: n',len(gf),'median',np.round(np.median(gf),2) if gf else None,'share<1 nat',np.round(np.mean(np.array(gf)<1),2) if gf else None,'| missed strong gains: n',len(gm),'median',np.round(np.median(gm),2),'share<1 nat',np.round(np.mean(np.array(gm)<1),2), 'share>7', np.round(np.mean(np.array(gm)>7),2))
