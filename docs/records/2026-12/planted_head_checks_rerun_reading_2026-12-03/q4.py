import sys,math; sys.path.insert(0,sys.argv[1])
from common import *
for n in (300,1200):
    g=[];s=[];sh=[]
    for r in ST:
        if r['num_training']!=n: continue
        G=np.array(r['gains']); P=np.array(r['planted_strength'])
        g.append(G); s.append(P)
    G=np.concatenate([x.ravel() for x in g]); P=np.concatenate([x.ravel() for x in s])
    for p in (0.9,0.3,0.0):
        x=G[P==p]
        print(n,'planted',p,'n',len(x),'gain <0.1:',int((x<0.1).sum()),'<1:',int((x<1).sum()),'<ln192=5.26:',int((x<math.log(192)).sum()),'median %.2f'%np.median(x),'q25-75',np.round(np.percentile(x,[25,75]),2), 'max %.2f'%x.max())
    # sharing for strong links with gain<1
    cnt=collections.Counter()
    for G_,P_ in zip(g,s):
        others=(P_>0).sum(0)[None,:]-(P_>0)
        for k,j in zip(*np.nonzero((P_==0.9)&(G_<1))): cnt[int(others[k,j])]+=1
    print('  strong links with gain<1 by number of other planted modules on the symptom:',dict(sorted(cnt.items())))
    cnt=collections.Counter()
    for G_,P_ in zip(g,s):
        others=(P_>0).sum(0)[None,:]-(P_>0)
        for k,j in zip(*np.nonzero((P_==0.9))): cnt[int(others[k,j])]+=1
    print('  all strong links by sharing:',dict(sorted(cnt.items())))
print()
arms=list(ST[0]['arms'].keys())
def vec(a,n,f): return np.array([r['arms'][a][f] for r in sorted(ST,key=lambda r:r['seed']) if r['num_training']==n])
for n in (300,1200):
    print('n',n,'per-arm totals and range over 10 worlds: strong out | weak out | chance in')
    for a in arms:
        so,wo,ci=vec(a,n,'planted_out_strong'),vec(a,n,'planted_out_weak'),vec(a,n,'chance_in')
        print(f"  {a:48s} {so.sum():3d} [{so.min()}-{so.max()}] | {wo.sum():3d} [{wo.min()}-{wo.max()}] | {ci.sum():3d} [{ci.min()}-{ci.max()}]")
def cmp(a,b,n):
    out=[]
    for f in ('planted_out_strong','planted_out_weak','chance_in'):
        d=vec(a,n,f)-vec(b,n,f); out.append(f"{f.split('_')[-1] if f!='chance_in' else 'chance'}: sum {d.sum():+d}, worlds +{int((d>0).sum())}/-{int((d<0).sum())}/={int((d==0).sum())}")
    print(f"  n={n} [{a}] minus [{b}]: "+'; '.join(out))
print('\npaired comparisons over the 10 worlds (differences in planted out / chance in)')
for n in (300,1200):
    cmp('b: log_candidates, uniform, P_kept (min)','b: log_candidates, uniform, P_cancels',n)
    cmp('b: log_candidates, uniform, P_kept (harmonic)','b: log_candidates, uniform, P_kept (min)',n)
    cmp('b: log_candidates, arcsine, P_cancels','b: log_candidates, uniform, P_cancels',n)
    cmp('b: log_symptoms, arcsine, P_cancels','b: log_symptoms, uniform, P_cancels',n)
    cmp('b: log_symptoms, uniform, P_cancels','b: log_candidates, uniform, P_cancels',n)
    cmp('b: subset_code, uniform, P_cancels','b: log_symptoms, uniform, P_cancels',n)
    cmp('a: (1/2) ln P','b: log_candidates, uniform, P_cancels',n)
    cmp('a: (1/2) ln P','b: log_symptoms, uniform, P_cancels',n)
    cmp('c: data-chosen rate, uniform','a: (1/2) ln P',n)
    cmp('c: data-chosen rate, uniform','b: subset_code, uniform, P_cancels',n)
    cmp('b: log_candidates, no number cost','b: log_candidates, uniform, P_cancels',n)
