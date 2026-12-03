import sys; sys.path.insert(0,sys.argv[1])
from common import *
def cnt(r):
    s=PL[r['world_seed']]; tt=np.array(r['test_time_values']); o=tt>0
    return dict(strong=int((o&(s==0.9)).sum()),weak=int((o&(s==0.3)).sum()),false=int((o&(s==0)).sum()),open=int(o.sum()))
key=lambda r:(r['price_arm'],r['start'],r['schedule'],r['churn_rate'],r['num_training'],r['world_seed'],r['restart'])
G={key(r):r for r in TR if r['link_form']=='gate'}; T={key(r):r for r in TR if r['link_form']=='gate_times_strength'}
print('paired fits',len(set(G)&set(T)), 'gate only', len(set(G)-set(T)))
# totals over 6 fits per cell: weak of 82 (=41*2), strong of 112
def tot(sel):
    out=[]
    for k in sorted(set(G)&set(T)):
        if sel(k): out.append((cnt(G[k]),cnt(T[k]),k))
    return out
print('\nref price, half_open, delay_then_ramp: totals over 6 fits (strong of 112, weak of 82, false) gate | gts')
for n in (300,1200):
  for ch in (0.0,0.2):
    o=tot(lambda k:k[0]==REF and k[1]=='half_open' and k[2]=='delay_then_ramp' and k[3]==ch and k[4]==n)
    g={f:sum(a[f] for a,b,k in o) for f in ('strong','weak','false')}; t={f:sum(b[f] for a,b,k in o) for f in ('strong','weak','false')}
    wins=sum(b['weak']>a['weak'] for a,b,k in o); ties=sum(b['weak']==a['weak'] for a,b,k in o)
    print(n,ch,g,'|',t,' fits with gts weak>gate weak:',wins,'ties',ties,'of',len(o), ' per-world weak gate/gts:',[(k[5],k[6],a['weak'],b['weak'],a['false'],b['false']) for a,b,k in o])
print('\nall starts x schedules, ref price: weak-link totals gate vs gts')
for n in (300,1200):
  for ch in (0.0,0.2):
    for st in ('half_open','built_expected_link','mostly_open'):
      for sc in ('none','ramp','delay_then_ramp'):
        o=tot(lambda k:k[0]==REF and k[1]==st and k[2]==sc and k[3]==ch and k[4]==n)
        g={f:sum(a[f] for a,b,k in o) for f in ('strong','weak','false')}; t={f:sum(b[f] for a,b,k in o) for f in ('strong','weak','false')}
        print(n,ch,f'{st:20s}{sc:16s}', 'gate S/W/F %3d %3d %3d'%(g['strong'],g['weak'],g['false']),'| gts %3d %3d %3d'%(t['strong'],t['weak'],t['false']))
print('\nprice arms (half_open, delay_then_ramp, churn 0)')
arms=sorted(set(k[0] for k in G))
for n in (300,1200):
  for a_ in arms:
    o=tot(lambda k:k[0]==a_ and k[1]=='half_open' and k[2]=='delay_then_ramp' and k[3]==0.0 and k[4]==n)
    if not o:
        gg=[cnt(G[k]) for k in G if k[0]==a_ and k[4]==n]; print(n,f'{a_:52s}','gate S/W/F %3d %3d %3d'%tuple(sum(x[f] for x in gg) for f in ('strong','weak','false')),'| gts not run'); continue
    g={f:sum(a[f] for a,b,k in o) for f in ('strong','weak','false')}; t={f:sum(b[f] for a,b,k in o) for f in ('strong','weak','false')}
    print(n,f'{a_:52s}','gate S/W/F %3d %3d %3d'%(g['strong'],g['weak'],g['false']),'| gts %3d %3d %3d'%(t['strong'],t['weak'],t['false']))
# learned strengths in gts
print('\nlearned values of open links, gts, ref price half_open delay_then_ramp')
for n in (300,1200):
  for ch in (0.0,0.2):
    v={0.9:[],0.3:[],0.0:[]}
    for k,r in T.items():
        if k[0]==REF and k[1]=='half_open' and k[2]=='delay_then_ramp' and k[3]==ch and k[4]==n:
            s=PL[r['world_seed']]; tt=np.array(r['test_time_values'])
            for p in v: v[p]+=list(tt[(tt>0)&(s==p)])
    print(n,ch,{p:(len(x),round(float(np.median(x)),2) if x else None, (round(float(np.min(x)),2),round(float(np.max(x)),2)) if x else None) for p,x in v.items()})
print('\nall gts fits: learned value of open links by planted strength (median, IQR)')
for n in (300,1200):
    v={0.9:[],0.3:[],0.0:[]}
    for k,r in T.items():
        if k[4]==n:
            s=PL[r['world_seed']]; tt=np.array(r['test_time_values'])
            for p in v: v[p]+=list(tt[(tt>0)&(s==p)])
    print(n,{p:(len(x),np.round(np.percentile(x,[25,50,75]),2).tolist()) for p,x in v.items()})
