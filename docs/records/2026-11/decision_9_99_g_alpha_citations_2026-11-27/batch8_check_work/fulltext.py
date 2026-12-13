import re,html,json,sys
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/'
def text(f):
    s=open(D+'batch8_pages/'+f,encoding='utf-8',errors='replace').read()
    s=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',s)
    s=html.unescape(re.sub(r'<[^>]+>','',s))
    return re.sub(r'\s+',' ',s)
u=json.load(open(D+'batch8_check_work/units.json'))
T={'21378163':text('119e141d7b83e2e1.html'),'19386608':text('51c91ff08d29af59.html')}
for p,t in T.items(): open(D+'batch8_check_work/fulltext_%s.txt'%p,'w').write(t); print(p,len(t),'head:',t[:300])
for i,x in enumerate(u):
    if x['pmid'] in T and x['where'].startswith('full text'):
        t=T[x['pmid']]
        for part in x['quotation'].split(' ... '):
            k=t.find(part.strip())
            print(i,x['receptor'],x['family'],'FOUND at %d'%k if k>=0 else 'MISSING', '|', part[:70])
            if k>=0: print('     CONTEXT:',t[max(0,k-500):k+len(part)+500])
