import sys; sys.path.insert(0,sys.argv[1])
from common import *
def jac(a,b):
    a=set(map(tuple,a)); b=set(map(tuple,b))
    if not a and not b: return 0.0
    return len(a&b)/len(a|b)
print('open count trace (epoch: open), mean over 6 fits; ref price')
for n in (300,1200):
  for ch in (0.0,0.2):
    for f in ('gate','gate_times_strength'):
      for st in ('half_open','built_expected_link','mostly_open'):
        for sc in ('none','ramp','delay_then_ramp'):
            runs=[r for r in TR if r['price_arm']==REF and r['start']==st and r['schedule']==sc and r['num_training']==n and r['churn_rate']==ch and r['link_form']==f]
            tr=np.array([[p[2] for p in r['price_trace']] for r in runs]).mean(0)
            ep=[p[0] for p in runs[0]['price_trace']]
            pick=[0,100,200,240,300,360,399]
            s=' '.join(f"{e}:{tr[ep.index(e)]:.0f}" for e in pick if e in ep)
            # restarts
            J_=[]
            for w in range(3):
                a=[r for r in runs if r['world_seed']==w]
                J_.append(jac(a[0]['open_links'],a[1]['open_links']))
            sw=[r['switches_per_epoch_after_burn_in'] for r in runs]; el=[r['epochs_since_last_change'] for r in runs]
            emp=sum(r['open_test_time']['open']==0 for r in runs)
            ch_ep=[r['epochs_with_a_change_after_burn_in'] for r in runs]
            if st=='half_open' or sc=='delay_then_ramp':
                print(f"{n} {ch} {f[:4]} {st[:6]:6s} {sc[:5]:5s} | {s} | empty {emp}/6 | J worlds {[round(x,2) for x in J_]} | switches/ep {np.mean(sw):.3f} [{min(sw):.3f}-{max(sw):.3f}] | epochs w/ change of 160: {np.mean(ch_ep):.1f} [{min(ch_ep)}-{max(ch_ep)}] | since last {np.mean(el):.0f} [{min(el)}-{max(el)}]")
