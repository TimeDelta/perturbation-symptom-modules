import json,collections
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/'
u=json.load(open(D+'batch8_check_work/units.json'))
found={33:'saved PMC page, Results',37:'saved PMC page, Results',41:'saved PMC page, Results',55:'saved PMC page, Discussion',58:'saved PMC page, Results (two places)',
75:'Consensus re-read, Results',3:'no quotation; table cell and saved GtoPdb JSON',5:'no quotation; table cell and saved GtoPdb JSON',71:'no quotation; table cell and saved GtoPdb JSON'}
lim={31:'L1',20:'L2',62:'L3',68:'L4',50:'L5',51:'L5',32:'L6',45:'L6',47:'L6',48:'L6',76:'L7',79:'L7',8:'L8',10:'L8',30:'L2'}
cor={55:'C1',54:'C2',56:'C2',3:'C3',5:'C3'}
def short(v):
    return {'does not support':'does not support','supports the family but not the gene':'family','supports':'supports','not about this receptor':'not about this receptor'}.get(v,'unread')
out=['| Unit | csv lines | Receptor | Citation | Family, role | Batch verdict | Quotation found in | Result |','|---|---|---|---|---|---|---|---|']
tal=collections.Counter(); vt=collections.Counter()
for i,x in enumerate(u):
    L=x['lines']; ls=','.join(map(str,L))
    f=found.get(i,'PubMed abstract (connector) and Europe PMC abstract')
    if i in cor: res='corrected, note only ('+cor[i]+'); verdict stands'; tal['corrected']+=len(L)
    else: res='confirmed'+(' ('+lim[i]+')' if i in lim else ''); tal['confirmed']+=len(L)
    if i in lim: tal['with limit']+=len(L)
    vt[short(x['verdict'])]+=len(L)
    pm=x['pmid'] if x['pmid'].isdigit() else ('title (Skeberdis 1999)' if x['pmid']!='nan' else 'nan')
    out.append(f"| {i+1} | {ls} | {x['receptor']} | {pm} | {x['family']}, {x['role']} | {short(x['verdict'])} | {f} | {res} |")
open(D+'batch8_check_work/table.md','w').write('\n'.join(out)+'\n')
print(tal,vt,len(u))
