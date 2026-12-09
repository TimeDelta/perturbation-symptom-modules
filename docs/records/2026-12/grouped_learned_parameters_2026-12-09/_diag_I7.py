import numpy as np
p='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/grouped_params_1209/identifiability_checks.py'
g={'__name__':'dev'}
exec(compile(open(p).read(),p,'exec'),g)
src=open(p).read()
a=src.index('    def setup(node_groups'); b=src.index('    print("-- a node whose in-routes all share')
body='\n'.join(l[4:] for l in src[a:b].splitlines())
r=np.random.default_rng(7); g['r']=r
exec(body,g)
for regime in ['losses','small','moderate']:
    d=g['setup']([[0,0,1,1]]*20+[[0,0,0,0]]*20,5,regime)
    t0=np.concatenate([[0.0,0.5],g['head_default']()])
    pp,J=g['jac'](lambda t: g['probs'](t,d,2),t0)
    I=g['fisher_binary'](pp,J)[1:,1:]
    ev,V=np.linalg.eigh(I)
    print(regime,'ev ratios', np.round(ev[:4]/ev.max(),14), 'Delta loading on 4 smallest', np.round(V[0,:4],4))
    # head-only Fisher
    Ih=I[1:,1:]; evh=np.linalg.eigvalsh(Ih); print('   head-only smallest ratio', evh[:3]/evh.max())
    # SE of Delta with head known
    print('   SE Delta head known', 1/np.sqrt(I[0,0]))
d=g['setup']([[0,0,1,1]]*20+[[0,0,0,0]]*20,5,'losses')
t0=np.concatenate([[0.0,0.5],g['head_default']()])
pp,J=g['jac'](lambda t: g['probs'](t,d,2),t0)
names=['Delta','c0','c1','b0','b1']+[f'L{k}{s}' for k in range(2) for s in range(4)]+[f'leak{s}' for s in range(4)]
I=g['fisher_binary'](pp,J)[1:,1:]
ev,V=np.linalg.eigh(I)
print('null vec:', {n: round(v,4) for n,v in zip(names,V[:,0]) if abs(v)>1e-3})
print('distinct module values:', np.unique(np.round(-np.array([1/(2+2*np.exp(.5)), np.exp(.5)/(2+2*np.exp(.5)), .25]),4)))
print('rank of J (distinct rows):', np.linalg.matrix_rank(np.unique(np.round(J[:,1:],12),axis=0)), 'of', J.shape[1]-1)
