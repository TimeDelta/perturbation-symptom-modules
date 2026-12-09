import sys,re
sys.path.insert(0,sys.argv[1]); import show
R='/home/user/perturbation-symptom-modules/'
old=show.load(R+'data/raw/Human-GEM/model/Human-GEM.yml'); new=show.load(R+'data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/Human-GEM.yml')
def parts(blk):
    m=re.search(r'- metabolites: !!omap\n(.*?)\n    - lower_bound',blk,re.S)
    return dict(re.findall(r'- (MAM\d+[a-z]): (-?[\d.eE+-]+)',m.group(1))) if m else {}
def key(blk):
    g=re.search(r'gene_reaction_rule: (.*)',blk)
    return (tuple(sorted((k,float(v)) for k,v in parts(blk).items())), (g.group(1).strip('"') if g else ''), re.search(r'lower_bound: (.*)',blk).group(1), re.search(r'upper_bound: (.*)',blk).group(1))
def names(blk,mets): return {mets.get(m,'?').lower() for m in parts(blk)}
print(len(old[1]),len(new[1]), 'removed',len([r for r in old[1] if r not in new[1]]))
for t in ['5-hydroxy-l-tryptophan','l-dopa','choline','tyrosine','tryptophan','beta-alanine']:
    rem=[r for r in old[1] if r not in new[1] and t in names(old[1][r],old[0])]
    add=[r for r in new[1] if r not in old[1] and t in names(new[1][r],new[0])]
    chg=[r for r in old[1] if r in new[1] and key(old[1][r])!=key(new[1][r]) and (t in names(old[1][r],old[0]) or t in names(new[1][r],new[0]))]
    print(t,'| removed',rem,'| changed',chg,'| added',add)
print(sorted(n for n in set(old[0].values())|set(new[0].values()) if 'dopa' in n.lower() and len(n)<12))
