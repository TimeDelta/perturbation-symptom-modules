import sys,math; sys.path.insert(0,sys.argv[1])
from common import *
print('attention runs:',collections.Counter((r['arm'],r['churn_rate']) for r in AT))
kinds=[]
for m in AT[0]['modules']:
    if m['kind'] not in kinds: kinds.append(m['kind'])
def get(arm,conv,ch,n): return sorted([r for r in AT if r['arm']==arm and r['convention']==conv and r['churn_rate']==ch and r['num_training']==n],key=lambda r:r['seed'])
# 1. reversal by kind
print('\nreversal share carried / 1 Dec rule by kind (as_ruled, both conventions pooled; mean over modules and seeds), and per-module max')
for n in (300,1200):
  for ch in (0.2,0.4):
    rows=[]
    for k in kinds:
        c=[m['reversal_share_carried'] for conv in ('unflipped','flipped') for r in get('attention_as_ruled',conv,ch,n) for m in r['modules'] if m['kind']==k]
        d=[m['reversal_share_1_december_rule'] for conv in ('unflipped','flipped') for r in get('attention_as_ruled',conv,ch,n) for m in r['modules'] if m['kind']==k]
        rows.append(f"{k}: {np.mean(c):.3f}/{np.mean(d):.3f} (max {max(c):.3f})")
    print(n,ch,' | '.join(rows))
    allc=[m['reversal_share_carried'] for r in get('attention_as_ruled','flipped',ch,n) for m in r['modules']]
    print('    modules with zero carried reversals:',sum(x==0 for x in allc),'of',len(allc),'; expected reversal events per module over 599 epochs: mean %.1f max %.1f'%(np.mean(allc)*599,max(allc)*599))
# by minority_flipped
print('\ncarried reversal share by minority_flipped (as_ruled flipped, 1200):')
for ch in (0.2,0.4):
    d=collections.defaultdict(list)
    for r in get('attention_as_ruled','flipped',ch,1200):
        for m in r['modules']: d[m['minority_flipped']].append(m['reversal_share_carried'])
    print(ch,{k:(len(v),round(float(np.mean(v)),3)) for k,v in sorted(d.items())})
# test reversed
print('reversed_at_test true count:',sum(m['reversed_at_test'] for r in AT for m in r['modules']))
# 2. distribution of per-module spearman under churn for as_ruled, flipped planting, recoverable kinds
rec=['mean','signed_maximum_magnitude','median','signed_standard_deviation','power_mean','state_weighted']
print('\nper-module Spearman (true members) for as_ruled on flipped planting, kinds',rec)
for n in (300,1200):
  for ch in (0.0,0.2,0.4):
    v=[m['spearman_true_members'] for r in get('attention_as_ruled','flipped',ch,n) for m in r['modules'] if m['kind'] in rec]
    v=np.array(v); h=np.histogram(v,bins=[-1,-0.6,-0.2,0.2,0.6,1.0001])[0]
    print(n,ch,'n',len(v),'mean %.2f'%v.mean(),'mean|rho| %.2f'%np.abs(v).mean(),'hist [-1,-.6,-.2,.2,.6,1]:',h.tolist(),' negative:',int((v<-0.2).sum()))
print('same for attention_unflipped on unflipped planting')
for n in (300,1200):
  for ch in (0.0,0.2,0.4):
    v=np.array([m['spearman_true_members'] for r in get('attention_unflipped','unflipped',ch,n) for m in r['modules'] if m['kind'] in rec])
    h=np.histogram(v,bins=[-1,-0.6,-0.2,0.2,0.6,1.0001])[0]
    print(n,ch,'n',len(v),'mean %.2f'%v.mean(),'mean|rho| %.2f'%np.abs(v).mean(),'hist:',h.tolist())
# relation of |rho| sign to reversal share
for n in (1200,):
  for ch in (0.2,0.4):
    x=[];y=[]
    for r in get('attention_as_ruled','flipped',ch,n):
        for m in r['modules']:
            if m['kind'] in rec: x.append(m['reversal_share_carried']); y.append(m['spearman_true_members'])
    x=np.array(x);y=np.array(y)
    print('as_ruled flipped n',n,'churn',ch,': modules with zero reversals: mean rho %.2f (n %d); with any: mean rho %.2f, mean|rho| %.2f (n %d)'%(y[x==0].mean() if (x==0).any() else float('nan'),(x==0).sum(),y[x>0].mean(),np.abs(y[x>0]).mean(),(x>0).sum()))
