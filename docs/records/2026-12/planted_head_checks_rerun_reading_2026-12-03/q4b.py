import sys,math; sys.path.insert(0,sys.argv[1])
from common import *
for n in (300,1200):
    G=np.concatenate([np.array(r['gains']).ravel() for r in ST if r['num_training']==n]); P=np.concatenate([np.array(r['planted_strength']).ravel() for r in ST if r['num_training']==n])
    ch=np.sort(G[P==0])[::-1]
    def frontier(c):  # flat threshold admitting exactly c chance links pooled
        t=ch[c] if c<len(ch) else -1
        return int(((G>t)&(P==0.9)).sum()),int(((G>t)&(P==0.3)).sum()),t
    print('n',n,'flat-threshold frontier (pooled over 10 worlds): chance in -> strong kept, weak kept, threshold')
    for c in (0,3,6,13,22,37,63,132): print('   ',c,frontier(c))
    print('  arm: strong kept, weak kept, chance in | flat threshold at same chance: strong, weak')
    for a in ST[0]['arms']:
        so=sum(r['arms'][a]['planted_out_strong'] for r in ST if r['num_training']==n); wo=sum(r['arms'][a]['planted_out_weak'] for r in ST if r['num_training']==n); ci=sum(r['arms'][a]['chance_in'] for r in ST if r['num_training']==n)
        f=frontier(ci)
        print(f"   {a:48s} {178-so:3d} {155-wo:3d} {ci:3d} | {f[0]:3d} {f[1]:3d}  (diff total {178-so+155-wo-f[0]-f[1]:+d})")
    # R statistics
    Rn=np.concatenate([np.array(r['number_cost_uniform']).ravel() for r in ST if r['num_training']==n])
    for p in (0.9,0.3,0.0): print('  R uniform planted',p,'q10/50/90',np.round(np.percentile(Rn[P==p],[10,50,90]),2))
    print('  corr(R, gain) over all links: %.2f'%np.corrcoef(Rn,G)[0,1], ' Spearman-like: R for gain>5:',np.round(np.median(Rn[G>5]),2),' R for gain<1:',np.round(np.median(Rn[G<1]),2))
print(ST[0]['arms']['a: (1/2) ln P'])
print({k:v for k,v in ST[0]['arms']['c: data-chosen rate, uniform'].items()})
