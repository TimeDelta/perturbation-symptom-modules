import json,re,difflib,sys,unicodedata
D='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/g_alpha_9_99/'
u=json.load(open(D+'batch6_check_work/units.json'))
src={'11416224':'50afe6f6cd06ebb3.txt','12711604':'consensus_lepoul2003_brown2003.txt','12496283':'consensus_lepoul2003_brown2003.txt','17876302':'f828c30d78fdba2c.txt','23554393':'cd0d8985db8e5e8d.txt'}
def norm(s,loose=False):
    s=unicodedata.normalize('NFKC',s)
    s=s.replace('−','-').replace('–','-').replace('—','-').replace('’',"'").replace('α','alpha').replace('γ','gamma').replace('β','beta')
    s=re.sub(r'\s+',' ',s)
    if loose: s=re.sub(r'[^a-z0-9]','',s.lower())
    return s
seen=set()
for o in u:
    if o['pmid'] not in src or (o['pmid'],o['quotation']) in seen: continue
    seen.add((o['pmid'],o['quotation']))
    raw=open(D+'batch6_pages/'+src[o['pmid']],encoding='utf-8',errors='replace').read()
    print('==',o['unit'],o['pmid'],src[o['pmid']])
    for frag in re.split(r'\s*\.\.\.\s*|\[neutrophils\]',o['quotation']):
        frag=frag.strip()
        if not frag: continue
        ex=norm(frag) in norm(raw)
        lo=norm(frag,True) in norm(raw,True)
        print('  exact' if ex else ('  LOOSE' if lo else '  MISSING'),'|',frag[:90])
        if not ex:
            t=norm(raw); f=norm(frag)
            # locate by first 25 loose chars
            key=f[:30]
            i=t.find(key)
            if i<0:
                m=difflib.SequenceMatcher(None,t,f,autojunk=False).find_longest_match(0,len(t),0,len(f)); i=max(0,m.a-m.b)
            print('     page:',t[max(0,i-10):i+len(f)+40])
