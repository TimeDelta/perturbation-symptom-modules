import json,re,html,glob,sys,unicodedata
def norm(s):
    s=html.unescape(s)
    s=unicodedata.normalize('NFKC',s)
    s=s.replace('–','-').replace('—','-').replace('−','-')
    return re.sub(r'\s+',' ',s)
def text(p):
    t=open(p,encoding='utf-8',errors='replace').read()
    if p.endswith('.html'):
        t=re.sub(r'(?s)<(script|style).*?</\1>',' ',t); t=re.sub(r'<[^>]+>','',t)
    return norm(t)
u=json.load(open('batch3_check_work/units.json'))
meta={}
for f in ('batch3_pages/pubmed_metadata_a.json','batch3_pages/pubmed_metadata_b.json'):
    for a in json.load(open(f))['articles']: meta[a['identifiers']['pmid']]=a
print('saved metadata pmids',len(meta))
pages={'PMC2887579':'batch3_pages/2279a244408f75c9.html','PMC3281683':'batch3_pages/fc10a20484b4bb4e.html','PMC27607':'batch3_pages/78588d1518798374.html'}
T={k:text(v) for k,v in pages.items()}
T['lee']=text('batch3_pages/lee2006_from_consensus.txt'); T['c1']=text('batch3_pages/consensus_fulltext_1.txt')
for i,o in enumerate(u):
    q=norm(o['quotation'])
    if not q: print(i+1,o['pmid'],'no quotation'); continue
    w=o['where']
    if w.startswith('PubMed record'):
        a=meta.get(o['pmid']); src=norm(a['abstract']+' '+a['title']) if a else ''
        print(i+1,o['pmid'],'abstract', src.count(q))
    else:
        hit={k:t.count(q) for k,t in T.items()}
        print(i+1,o['pmid'],w[:40],hit)
