import json,re,sys,html
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/'
P=D+'batch7_pages/'
src={'10364236':'gohla1999.txt','16672224':'gao2006.txt','17595165':'gao2007.txt','15923619':'wang2005.txt','9720796':'hurley1998.txt','18826963':'d9e0be5e4610f852.txt','11459929':'8e9162b91f69e7f6.txt','8227332':'32cc55f247458abe.txt'}
def norm(s): return re.sub(r'\s+','',html.unescape(s)).lower()
texts={k:open(P+v,errors='replace').read() for k,v in src.items()}
for u in json.load(open(D+'batch7_check_work/units.json')):
    if u['pmid'] in src:
        t=norm(texts[u['pmid']]); q=norm(u['quotation'])
        print(u['unit'],u['receptor'],u['pmid'],u['family'],u['verdict'],'FOUND' if q in t else 'NOT FOUND (space-insensitive)')
        # quoted fragments in notes
        for frag in re.findall(r"'([^']{25,})'",u['note']):
            f=norm(frag.replace('...',''))
            parts=[norm(p) for p in frag.split('...')]
            print('    note frag:', 'found' if all(p in t for p in parts if p) else 'NOT FOUND', '|', frag[:90])
