import re,sys,glob,json,html,unicodedata
base='/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/measurement_error_pass/'
def norm(s,tags=False):
    s=html.unescape(s)
    s=unicodedata.normalize('NFKC',s)
    if tags: s=re.sub(r'</?[a-zA-Z][a-zA-Z0-9]*(?: [^<>]*)?/?>','',s)
    s=s.replace('\\n',' ').replace('\\"','"')
    s=s.replace('–','-').replace('—','-').replace('−','-').replace('’',"'").replace('“','"').replace('”','"')
    s=re.sub(r'\s+','',s).lower()
    return s
files=glob.glob(base+'method_comparison_pages/*.txt')+glob.glob(base+'tools/*.txt')+glob.glob(base+'method_comparison_check_pages/*')+['/home/user/perturbation-symptom-modules/docs/references.bib']
corp={}
for f in files:
    if f.endswith('.json') and not f.endswith('.txt.json'): pass
    try: t=open(f,encoding='utf-8',errors='replace').read()
    except Exception as e: continue
    # json unicode escapes
    try: t2=re.sub(r'\\\\u([0-9a-fA-F]{4})',lambda m:chr(int(m.group(1),16)),t)
    except Exception: t2=t
    corp[f]=norm(t,True)+norm(t2,True)+norm(t)
rep=open(base+'method_comparison_report.md',encoding='utf-8').read().split('\n')
n=0;miss=0
for i,line in enumerate(rep,1):
    for q in re.findall(r'"([^"]{12,})"',line):
        n+=1
        parts=[p for p in re.split(r'\s*(?:\.\.\.|\[\.\.\.\])\s*',q) if len(p)>=8]
        ok=[]
        for p in parts:
            k=norm(p)
            hit=[f.split('/')[-1] for f,c in corp.items() if k in c]
            ok.append(hit)
        if all(ok) and ok:
            print(f'OK   L{i}: {q[:70]} <- {ok[0][0]}')
        else:
            miss+=1; print(f'MISS L{i}: {q}')
print(n,miss)
