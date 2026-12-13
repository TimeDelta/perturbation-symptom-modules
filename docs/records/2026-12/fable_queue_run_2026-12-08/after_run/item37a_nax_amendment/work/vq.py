import sys,re,html
P=sys.argv[1]
nol=open(P+'/b0789f1605c116e4.txt',encoding='utf-8').read()
mat=open(P+'/51afbe5f26349de8.txt',encoding='utf-8').read()
sal=open(P+'/69aa8fa3f595fe29.txt',encoding='utf-8').read()
Q=[('nol',"non-selective among monovalent cations"),
('nol',"future studies are required to define the biophysical properties of wild-type channels"),
('nol',"failed to reconstitute Na+-activated currents in cells expressing human NaX"),
('nol',"defining a nonconductive state"),
('mat',"Na+ ≈ Li+ > Rb+ > Cs+"),
('mat',"we could not measure precise reversal potentials because the currents were very small"),
('mat',"No inward currents were observed when [Na+]o was lowered from the control amount of 140 mM to 130 mM"),
('mat',"a threshold of ~150 mM"),
('sal',"a cell-autonomous increase in Na+ conductance"),
('sal',"significantly reduced by shRNA-mediated knockdown of Scn7A expression"),
]
src=dict(nol=nol,mat=mat,sal=sal)
def strip(t): return html.unescape(re.sub(r'<[^>]+>','',t))
for k,q in Q:
    t=src[k]; raw=q in t; s=strip(t); st=q in s
    i=s.find(q)
    print(k,'RAW' if raw else 'raw-no','STRIPPED' if st else 'strip-no',repr(q))
    if not raw:
        # show context raw
        key=q.split()[0] if not st else None
        if st:
            # find raw context
            w=q[:12]
            for m in re.finditer(re.escape(q[:6]),t):
                seg=t[m.start():m.start()+len(q)+200]
                if strip(seg).startswith(q[:20]) or True:
                    if strip(seg)[:len(q)]==q: print('   raw:',repr(seg[:len(q)+120])); break
        else:
            print('   NOT FOUND even stripped')
