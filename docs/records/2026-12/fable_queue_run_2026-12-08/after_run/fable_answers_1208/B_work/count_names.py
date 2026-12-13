import sys,re
sys.path.insert(0,sys.argv[1]); import show
old=show.load('data/raw/Human-GEM/model/Human-GEM.yml'); new=show.load('data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/Human-GEM.yml')
def key(blk):
    eq=tuple(sorted(re.findall(r'- (MAM\d+[a-z]): (-?[\d.]+)',blk)))
    g=re.search(r'gene_reaction_rule: (.*)',blk); lb=re.search(r'lower_bound: (.*)',blk); ub=re.search(r'upper_bound: (.*)',blk)
    return eq,(g.group(1) if g else ''),lb.group(1),ub.group(1)
def names(blk,mets): return {mets.get(m,'?').lower() for m,_ in re.findall(r'- (MAM\d+[a-z]): (-?[\d.]+)',blk)}
for target in sys.argv[2:]:
    t=target.lower()
    rem=[r for r in old[1] if r not in new[1] and t in names(old[1][r],old[0])]
    add=[r for r in new[1] if r not in old[1] and t in names(new[1][r],new[0])]
    chg=[r for r in old[1] if r in new[1] and key(old[1][r])!=key(new[1][r]) and (t in names(old[1][r],old[0]) or t in names(new[1][r],new[0]))]
    print(target,'| removed',rem,'| changed',chg,'| added',add)
