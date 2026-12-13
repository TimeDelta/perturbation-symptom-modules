import sys, numpy as np
sys.argv=['x']
src=open('/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/grouped_params_1209/identifiability_checks.py').read()
cut=src.index('# =====================================================================================================================\nhdr("I1')
exec(src[:cut])
# depth-1 definitions
s2=src[src.index('# Depth-1 design'):src.index('hdr("I2')]
exec(s2)
r=np.random.default_rng(5)
d=depth1_setup(100,10,'moderate',r=r)
for h in [1e-5,1e-6,1e-7]:
    p,J=jac(lambda t: depth1_probs(t,d), d['theta'], h=h)
    I=fisher_binary(p,J)
    Ig=group_fisher(I,100,[np.array([i]) for i in range(100)],False,True)
    ev=np.linalg.eigvalsh(Ig)
    v=np.zeros(Ig.shape[0]); v[0],v[1]=2,-2
    Ig5=group_fisher(I,100,[np.arange(i,i+5) for i in range(0,100,5)],False,True)
    v5=np.zeros(Ig5.shape[0]); v5[0],v5[1]=2,-2
    print(h, 'k1 ev ratios', ev[:3]/ev.max(), 'SE e0', se_of(Ig,[0])[0], 'SE logratio', se_lin(Ig,v), '| k5 SE logratio', se_lin(Ig5,v5), 'ev', (np.linalg.eigvalsh(Ig5)[:2]/np.linalg.eigvalsh(Ig5).max()))
