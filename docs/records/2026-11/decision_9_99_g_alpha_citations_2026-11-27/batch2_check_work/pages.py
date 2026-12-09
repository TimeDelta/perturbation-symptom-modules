import re,html,sys,json
def text(f):
    s=open('batch2_pages/'+f,encoding='utf-8',errors='replace').read()
    s=re.sub(r'(?s)<(script|style).*?</\1>',' ',s)
    s=re.sub(r'<[^>]+>','',s); s=html.unescape(s); s=s.replace(' ',' ').replace(' ',' ').replace(' ','')
    return re.sub(r'\s+',' ',s)
def ctx(t,pat,w=220,maxn=12):
    out=[]
    for m in list(re.finditer(pat,t))[:maxn]:
        out.append('   ...'+t[max(0,m.start()-w):m.end()+w]+'...')
    return out
P={'gpr12':'7463129cc987dcf3.html','connor':'651ac953d341517a.html','mitrovic':'0867c505030143dc.html','rhim':'51927be3c83f9c72.html','rios':'c233373fc0686554.txt'}
T={k:text(v) for k,v in P.items()}
for k in T: print(k,len(T[k]))
def has(k,q):
    t=T[k]; n=t.count(q); print(f'[{k}] count={n} :: {q[:90]}')
    return n
has('gpr12','SPC- and S1P-induced GIRK currents were abolished in oocytes pretreated with pertussis toxin, confirming the notion that signal transduction is mediated by Gi or Go')
has('gpr12','GPR12 shares only 24% sequence identity with OGR1 and GPR4, 34% with S1P5, but 57% and 58% with the orphan receptors GPR3 and GPR6, respectively')
print('GPR6 mentions:',len(re.findall('GPR6',T['gpr12'])))
for c in ctx(T['gpr12'],'GPR6',150): print(c)
for c in ctx(T['gpr12'],'pertussis|G[is]\\b|Gαi|Gi or Go',160): print(c)
has('connor','This study indicates that mu-opioid receptors, but not delta- or kappa-opioid receptors, modulate somatic calcium channel currents in mouse PAG neurons.')
for c in ctx(T['connor'],'This study indicates',200): print(c)
print('connor toxin/G:'); 
for c in ctx(T['connor'],'(?i)pertussis|PTX|G[- ]protein|Gα|G(i|o)\\b|GTP',150,20): print(c)
has('mitrovic','Most striking in these mice is the complete disruption of slow inhibitory postsynaptic potentials induced by receptors coupled to Gi/o (18).')
for c in ctx(T['mitrovic'],'Most striking',250): print(c)
print('mitrovic G:')
for c in ctx(T['mitrovic'],'(?i)pertussis|PTX|Gi/o|Gαi|Gq|G[io]\\b|inhibitory G',170,20): print(c)
print('rhim len, has Introduction?', 'Materials and Methods' in T['rhim'], T['rhim'].count('GTP'))
has('rios','We found that pre-treatment with a PAFR antagonist and PTX inhibited the Akt phosphorylation (90% and 86% inhibition respectively) induced by oxLDL')
has('rios','When the agonist PAF was added to the macrophages, it increased the expression of CD36 and this effect was also abrogated by PTX treatment')
for c in ctx(T['rios'],'pre-treatment with a PAFR antagonist and PTX',200): print(c)
for c in ctx(T['rios'],'agonist PAF was added',200): print(c)
print('rios Gq:')
for c in ctx(T['rios'],'(?i)Gq|Gαq|G ?alpha ?q|G11|phospholipase C|PLC|insensitive',150,20): print(c)
