import re,sys
s=open('batch2_check_pages/consensus_12724320_10488065.txt',encoding='utf-8').read()
print(len(s)); print(s[:600].replace('\n',' | '))
for m in re.finditer(r'(?m)^(#+ .*|Continue:.*|.*credit.*)$',s): print(m.start(),m.group(0)[:150])
t=re.sub(r'\s+',' ',s)
def n(x): 
    x=x.replace('α','alpha').replace('β','beta').replace('γ','gamma')
    return re.sub(r'[\s_*^\\]+','',x).lower().replace('~','').replace('∼','')
tn=n(t)
Q=["Several experiments have demonstrated that they can mediate adenylyl cyclase inhibition, mitogen-activated protein kinase activation, phospholipase C activation, and Ca2+ mobilization through pertussis toxin-sensitive (Gi/o) and -insensitive G proteins (G12/13 and Gq/11/14) (2, 3).",
"Conversely, at lower concentrations of LPA, p2y9/GPR23 might inhibit the production of cAMP via Gi, like Edg-2/LPA1, Edg-4/LPA2, and Edg-7/LPA3 (2,3).",
"enhanced ~2-fold by the stable expression of p2y9/GPR23",
"suggesting the existence of endogenous LPA receptors coupling with pertussis toxin-sensitive G protein (Gi/o)",
"further increased the cAMP levels",
"It is, therefore, possible that p2y9/GPR23 is coupled with Gs",
"a maximum binding capacity (Bmax) of 37.2 pmol/mg of protein",
"clones highly expressing p2y9/GPR23",
"It is quite clear that although Edg-1 couples strictly to Gi, Edg-3 and Edg-5 couple to Gi, Gq, and G13.",
"Gq was additionally activated by Edg-3 and Edg-5 but only in the presence of S1P",
"both Edg-3 and Edg-5 activated Gi2 in response to S1P","both Edg-3 and Edg-5 activated G13 with S1P",
"Expression of Edg-3 and Edg-5 was not quantified","other members of the Gi family (Gi1, Gi3, Go, and Gz; not shown)","650 fmol/10"]
for q in Q:
    c=tn.count(n(q)); print(c,'::',q[:80])
def ctx(pat,w=260,mx=40):
    for m in list(re.finditer(pat,t))[:mx]: print('  @',m.start(),'...'+t[max(0,m.start()-w):m.end()+w]+'...')
for p in sys.argv[1:]: print('==',p); ctx(p)
