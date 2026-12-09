import json,re
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/'
U=json.load(open(D+'batch7_check_work/units.json'))
ab='PubMed abstract'
src={'10364236':'gohla1999.txt','16672224':'gao2006.txt','17595165':'gao2007.txt','15923619':'wang2005.txt and PubMed abstract','9720796':'hurley1998.txt and PubMed abstract','18826963':'d9e0be5e4610f852.txt','11459929':'8e9162b91f69e7f6.txt','8227332':'Consensus full text, read again (excerpts saved)','7931552':'PubMed abstract (the full-text part was not saved)'}
mark={7:'corrected (C1): "supports the family but not the gene"',93:'verdict confirmed; note corrected (R1)'}
lim={32:'L1',33:'L2',41:'L2',87:'L2',91:'L2',88:'L2',89:'L2',59:'L3',80:'L4',81:'L4',84:'L4',76:'L5',26:'L5',16:'L5',51:'L5',52:'L5',56:'L5',50:'L6',55:'L6',57:'L6',31:'L7',43:'L7',47:'L7',86:'L7',44:'L7'}
out=['| Unit | Receptor | PMID | Family | Batch verdict | Lines | Quotation found in | Mark |','| --- | --- | --- | --- | --- | --- | --- | --- |']
n=0;c=0;k=0
for u in U:
    s=src.get(u['pmid'],ab)
    if u['pmid']=='8227332' and u['unit']==30: s='PubMed abstract'
    m=mark.get(u['unit'],'confirmed'+(' ('+lim[u['unit']]+')' if u['unit'] in lim else ''))
    n+=len(u['lines'])
    if u['unit'] in mark: k+=len(u['lines'])
    else: c+=len(u['lines'])
    out.append(f"| {u['unit']} | {u['receptor']} | {u['pmid']} | {u['family']} | {u['verdict']} | {', '.join(map(str,u['lines']))} | {s} | {m} |")
open(D+'batch7_check_work/table.md','w').write('\n'.join(out)+'\n')
print(n,c,k)
# doi list
import csv
r=list(csv.DictReader(open(D+'batch7.csv'))); seen={}
for x in r:
    m=re.search(r'doi (10\.\S+?)[,. ]*(?:\s|\(|$)',x['note']); 
    seen.setdefault(x['pubmed_id'], (x['note'].split(',')[0], m.group(1).rstrip('.,') if m else None))
for p,(a,d) in seen.items(): print(p,a,d)
