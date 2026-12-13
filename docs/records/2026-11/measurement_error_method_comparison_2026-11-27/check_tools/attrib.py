import re,glob,json,html,unicodedata,sys
sys.path.insert(0,'check_tools')
base='./'
def norm(s):
    s=html.unescape(s); s=unicodedata.normalize('NFKC',s)
    s=re.sub(r'</?[a-zA-Z][a-zA-Z0-9]*(?: [^<>]*)?/?>','',s)
    s=s.replace('–','-').replace('—','-').replace('−','-').replace('’',"'")
    return re.sub(r'\s+','',s).lower()
recs={}
for d in ('method_comparison_pages','method_comparison_check_pages'):
    for f in glob.glob(d+'/*.txt'):
        try: j=json.load(open(f))
        except Exception: continue
        for r in j.get('resultList',{}).get('result',[]):
            if r.get('abstractText'): recs[r.get('pmid') or r.get('doi')]=(r.get('authorString','')[:25],r.get('pubYear'),norm(r['abstractText']))
# consensus files: split into blocks by header
blocks=[]
for f in glob.glob('method_comparison_pages/consensus_*.txt'):
    t=open(f,encoding='utf-8').read()
    parts=re.split(r'\n(?=\[\d+\] |w:[0-9a-f-]{36} |## [A-Z])',t)
    cur=''
    for p in parts:
        head=p[:110].replace('\n',' ')
        if re.match(r'(\[\d+\] |w:[0-9a-f-]{36} )',p): cur=head
        blocks.append((f.split('/')[-1][:40],cur or head,norm(p)))
bib=open('/home/user/perturbation-symptom-modules/docs/references.bib',encoding='utf-8').read()
bibent=[(m.group(1),norm(m.group(0))) for m in re.finditer(r'@\w+\{([^,]+),.*?(?=\n@|\Z)',bib,re.S)]
for line in open('check_tools/qmatch_run2.txt'):
    if not line.startswith('OK'): continue
    pass
rep=open('method_comparison_report.md',encoding='utf-8').read().split('\n')
for i,line in enumerate(rep,1):
    for q in re.findall(r'"([^"]{12,})"',line):
        parts=[p for p in re.split(r'\s*(?:\.\.\.|\[\.\.\.\])\s*',q) if len(p)>=8]
        if not parts: continue
        k=norm(parts[0])
        a=[f'{pm}:{v[0]}{v[1]}' for pm,v in recs.items() if k in v[2]]
        b=sorted({f'{f}>{h[:70]}' for f,h,t in blocks if k in t})
        c=[e for e,t in bibent if k in t]
        if a or b or c: print(f'L{i} "{q[:50]}" EPMC={a} CONS={b[:2]} BIB={c}')
