import json,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from chembl_api import get
W=os.path.dirname(__file__)
A=json.load(open(W+'/activities_all.json'))
docs=sorted({a['document_chembl_id'] for v in A.values() for a in v if a.get('document_chembl_id')})
print(len(docs),'documents')
out={}
for i in range(0,len(docs),40):
    r=get('document.json?limit=100&only=document_chembl_id,pubmed_id,doi,journal,year,first_page,volume,title,doc_type,src_id&document_chembl_id__in='+','.join(docs[i:i+40]),'docs_batch_%04d'%(i//40))
    for d in r['documents']: out[d['document_chembl_id']]=d
json.dump(out,open(W+'/documents.json','w'))
print(len(out))
