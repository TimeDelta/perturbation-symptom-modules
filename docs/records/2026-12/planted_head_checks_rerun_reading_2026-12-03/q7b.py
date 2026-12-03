import sys,math; sys.path.insert(0,sys.argv[1])
from common import *
kinds=[]
for m in AT[0]['modules']:
    if m['kind'] not in kinds: kinds.append(m['kind'])
def get(arm,conv,ch,n): return sorted([r for r in AT if r['arm']==arm and r['convention']==conv and r['churn_rate']==ch and r['num_training']==n],key=lambda r:r['seed'])
def mods(arm,conv,ch,n,f='spearman_true_members'):
    return {(r['seed'],m['module']):(m['kind'],m[f]) for r in get(arm,conv,ch,n) for m in r['modules']}
for other in ('attention_contrast','attention_with_type_key_bias'):
    print('\n',other,'minus attention_as_ruled, per-module paired Spearman (true members): mean diff (modules better/worse of 12)')
    for n in (300,1200):
      for ch in (0.0,0.2):
        for conv in ('unflipped','flipped'):
            a=mods('attention_as_ruled',conv,ch,n); b=mods(other,conv,ch,n)
            out=[]
            for k in kinds:
                d=np.array([b[key][1]-a[key][1] for key in a if a[key][0]==k and a[key][1] is not None and b[key][1] is not None])
                out.append(f"{k[:10]}: {d.mean():+.2f} ({int((d>0.05).sum())}/{int((d<-0.05).sum())})")
            alld=np.array([b[key][1]-a[key][1] for key in a]); 
            print(n,ch,conv[:6],'| '.join(out),' || all 132: %+.3f'%alld.mean())
# seed-level: by seed mean diff over all modules
    for n in (300,1200):
        for conv in ('unflipped','flipped'):
            a=mods('attention_as_ruled',conv,0.0,n); b=mods(other,conv,0.0,n)
            print('   churn 0',n,conv,'per-seed mean diff:',[round(float(np.mean([b[k][1]-a[k][1] for k in a if k[0]==s])),3) for s in range(3)])
# query usage
print('\nmean |q1|, |q2| by kind, as_ruled flipped planting churn 0, 1200; and unflipped arm unflipped planting')
for arm,conv in (('attention_as_ruled','flipped'),('attention_unflipped','unflipped')):
    out=[]
    for k in kinds:
        q=np.array([m['query'][0] for r in get(arm,conv,0.0,1200) for m in r['modules'] if m['kind']==k])
        out.append(f"{k[:10]}: {np.abs(q[:,0]).mean():.2f},{np.abs(q[:,1]).mean():.2f}")
    print(arm,conv,' | '.join(out))
# spread and state_weighted, per-seed
print('\nspread & state_weighted & mean: per-seed mean Spearman (true members), churn 0')
for n in (300,1200):
  for k in ('spread','state_weighted','mean','type_contrast','type_conjunction','least_moved'):
    row=[]
    for arm in ('attention_as_ruled','attention_unflipped','attention_contrast','attention_with_type_key_bias'):
        for conv in ('unflipped','flipped'):
            v=[np.mean([m['spearman_true_members'] for m in r['modules'] if m['kind']==k]) for r in get(arm,conv,0.0,n)]
            row.append(f"{arm[10:14]}/{conv[:3]} "+','.join(f'{x:.2f}' for x in v))
    print(n,k,' | '.join(row))
# contrast head scales opposite sign share by kind
print('\ncontrast arm: share of modules whose two head scales have opposite signs and |second| > 0.3, churn 0')
for n in (300,1200):
    for conv in ('unflipped','flipped'):
        out=[]
        for k in kinds:
            s=np.array([m['head_scale'] for r in get('attention_contrast',conv,0.0,n) for m in r['modules'] if m['kind']==k])
            out.append(f"{k[:10]}: {int(((s[:,0]*s[:,1]<0)&(np.abs(s[:,1])>0.3)).sum())}/{len(s)}")
        print(n,conv,' | '.join(out))
