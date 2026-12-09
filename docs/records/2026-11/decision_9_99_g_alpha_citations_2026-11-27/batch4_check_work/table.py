import json
u=json.load(open('batch4_check_work/units.json'))
lim={('ADRA2B','2840317','Gs'):'L1',('VIPR1','8074647','Gq/11'):'L2',('VIPR1','8074647','Gi/o'):'L2',('CNR1','1902257','Gi/o'):'L3',('CNR1','1902257','Gs'):'L3',('CNR1','7777206','Gi/o'):'L4',('SUCNR1','26386312','Gq/11'):'L5',('GNRHR','8058044','Gi/o'):'L6',('GPR17','16990797','Gq/11'):'L7',('QRFPR','12960173','Gq/11'):'L8',('QRFPR','12960173','Gi/o'):'L8'}
src=lambda w:('PMC page' if w.startswith('PMC full') else 'Consensus text' if w.startswith('Consensus') else 'PubMed abstract')
out=['| # | receptor | PMID | family | batch verdict | csv lines | quotation found in | mark |','| --- | --- | --- | --- | --- | --- | --- | --- |']
n=0
for i,x in enumerate(u,1):
    v=x['verdict']; v=v if len(v)<45 else v.split(' (')[0]
    l=lim.get((x['receptor'],x['pmid'],x['family']))
    out.append(f"| {i} | {x['receptor']} | {x['pmid']} | {x['family']} | {v} | {', '.join(map(str,x['lines']))} | {src(x['where'])} | confirmed{' ('+l+')' if l else ''} |")
    n+=len(x['lines'])
open('batch4_check_work/table.md','w').write('\n'.join(out)+'\n'); print(n,len(u))
import collections
print(collections.Counter(src(x['where']) for x in u))
print(sum(len(x['lines']) for x in u if lim.get((x['receptor'],x['pmid'],x['family']))))
print(sum(len(x['lines']) for x in u if x['verdict'] in('does not support','not about this receptor')), sum(len(x['lines']) for x in u if x['verdict']=='does not support'))
