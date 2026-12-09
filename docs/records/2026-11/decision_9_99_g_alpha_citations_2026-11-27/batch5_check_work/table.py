import json
u=json.load(open('batch5_check_work/units.json'))
found={0:'Jockers full text, Introduction (Consensus re-read)',2:'Jockers full text, Results (Consensus re-read)',4:'PubMed abstract',
1:'saved PMC page, abstract',3:'saved PMC page, Results',31:'saved Consensus text, Results',34:'Briscoe Discussion (Consensus re-read)',36:'Briscoe Discussion (Consensus re-read)',
54:'saved Consensus text, Experimental Procedures',59:'Amar 1986 Discussion (Consensus re-read)',64:'Amar 1986 section 3.2 (Consensus re-read)',70:'Amar 1986 section 3.2 (Consensus re-read)',
52:'table field and saved GtoPdb JSON (no quotation)'}
lim={0:'L1',20:'L2',61:'L3',64:'L4',70:'L4',7:'L5',8:'L5',69:'L6',80:'L7',22:'L8'}
def short(v):
    return {'does not support':'does not support','supports the family but not the gene':'family','supports':'supports'}.get(v,'unread')
out=['| Unit | csv lines | Receptor | PMID | Family, role | Batch verdict | Quotation found in | Result |','|---|---|---|---|---|---|---|---|']
tot=0
for i,x in enumerate(u):
    L=x['lines']; tot+=len(L)
    ls=','.join(map(str,L))
    f=found.get(i, 'PubMed abstract' if x['quotation'] else 'no quotation held; PubMed record read')
    res='confirmed'+(' ('+lim[i]+')' if i in lim else '')
    out.append(f"| {i+1} | {ls} | {x['receptor']} | {x['pmid']} | {x['family']}, {x['role']} | {short(x['verdict'])} | {f} | {res} |")
open('batch5_check_work/table.md','w').write('\n'.join(out)+'\n')
print(tot,len(u)); print('\n'.join(out[:6]))
import collections
print(collections.Counter(short(x['verdict']) for x in u for _ in x['lines']))
print(sum(len(x['lines']) for i,x in enumerate(u) if i in lim), len(lim))
