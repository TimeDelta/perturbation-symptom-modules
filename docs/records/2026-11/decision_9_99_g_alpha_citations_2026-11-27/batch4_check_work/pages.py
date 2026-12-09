import re,html,sys,unicodedata
P='batch4_pages/'
def text(f):
    s=open(P+f,encoding='utf-8',errors='replace').read()
    s=re.sub(r'(?is)<(script|style).*?</\1>',' ',s)
    s=re.sub(r'<[^>]+>','',s)   # drop tags without inserting spaces (sub/sup inside words)
    s=html.unescape(s)
    return re.sub(r'\s+',' ',s)
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    for a,b in (('α','alpha'),('β','beta'),('γ','gamma'),('μ','u'),('µ','u'),('±','+/-'),('−','-'),('–','-'),('’',"'"),('“','"'),('”','"')):
        s=s.replace(a,b)
    return re.sub(r'[\s ]+','',s).lower()
def find(f,q,ctx=160):
    t=text(f); n=norm(t); k=norm(q); c=n.count(k)
    print(f'  [{c}x] {q[:90]}')
    return c
def grep(f,pat,ctx=130,maxn=40):
    t=text(f)
    ms=list(re.finditer(pat,t))
    print(f'  grep {pat!r}: {len(ms)} hits')
    for m in ms[:maxn]:
        print('     ...'+t[max(0,m.start()-ctx):m.end()+ctx]+'...')
if __name__=='__main__':
    print('== 21773766 Buccioni, f3692694d0bdbc17.html')
    f='f3692694d0bdbc17.html'
    find(f,'The P2Y1, P2Y2, P2Y4, P2Y6, and P2Y11 receptors couple to G alpha q, to activate PLC, and the P2Y12, P2Y13, and P2Y14 receptors couple to G alpha i, to inhibit adenylyl cyclase [4].')
    find(f,'Results showed that in the absence of FSK, UDP did not produce the concentration-response curve, but in the presence of it, a good concentration-response curve was obtained, confirming that this receptor is coupled with a G alpha i [10].')
    grep(f,r'(?i)G\s?α\s?q|Gq|G\(q\)|phospholipase C|PLC|calcium|Ca2\+|pertussis|PTX')
    grep(f,r'(?i)HEK|transfect',maxn=8)
    print('== 16990797 Ciana, ef79c0f2bd4dc43d.html')
    f='ef79c0f2bd4dc43d.html'
    find(f,'as P2Y12,13,14 and CysLT1 receptors can also couple to phospholipase C and increase intracellular calcium ([Ca2+]i) likely via Gi-protein beta gamma subunits')
    find(f,'responses of GPR17 were also investigated by single-cell calcium imaging')
    find(f,'GPR17 is coupled to Gi proteins and, in a similar way to many GPCRs (Milligan and Kostenis, 2006), leading to both adenylyl cyclase inhibition and [Ca2+]i increases.')
    find(f,'PTX strongly inhibited [35S]GTPgammaS binding stimulated by UDP, UDP-galactose, UDP-glucose and LTD4, thus establishing an essential role for Gi proteins in GPR17 responses (Figure 4A).')
    grep(f,r'(?i)Gq|G\s?α\s?q|G\(q\)|Gαq|G11|Gq/11|q/11')
    grep(f,r'(?i)phospholipase C|βγ|beta ?gamma|Milligan and Kostenis')
    print('== 17442834 Crozier, 45c2ea3ca839348f.html')
    f='45c2ea3ca839348f.html'
    find(f,'acute blockade of phospholipase C (PLC) with U73122 (1 uM) or edelfosine (10 uM) completely prevented the effect of beta-alanine-induced suppression of KCNQ2/3 currents')
    find(f,'These data suggest that in CHO cells, MrgD modulation of KCNQ2/3 occurs predominantly via Gq and the PLC pathway.')
    find(f,'PTX treatment completely prevented the response (3.9 +/- 1.8% inhibition; n = 6)')
    find(f,'consistent with MrgD-induced modulation of KCNQ/M-channels primarily by G i/o proteins in DRG neurons.')
    find(f,'had a modest but significant effect')
    find(f,'couples predominantly to G i/o proteins')
    find(f,'an incomplete effect')
    find(f,'thus suggesting coupling to G q and G i proteins (Shinohara et al., 2004)')
    grep(f,r'Shinohara')
    grep(f,r'(?i)rat MrgD|human MrgD|rMrgD|hMrgD|mouse MrgD',maxn=6)
    print('== 7472417 Mackie 1995 c392dc9e803cf775.html / 208077 f2129675f872132b.html')
    for f in ('c392dc9e803cf775.html','f2129675f872132b.html'):
        t=text(f); print('  chars',len(t)); 
        grep(f,r'(?i)pertussis|Gs\b|cyclase|phospholipase|calcium',maxn=6)
