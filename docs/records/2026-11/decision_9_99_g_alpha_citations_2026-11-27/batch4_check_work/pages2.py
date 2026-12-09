import sys,re,json,glob,csv,collections,hashlib
sys.path.insert(0,'batch4_check_work')
from pages import text,norm,grep
def sect(f,q,heads):
    t=text(f); i=norm(t).find(norm(q))
    # locate in un-normalised text approx by searching first 25 chars
    j=t.find(q[:25]) if q[:25] in t else -1
    prev=[(t.rfind(h,0,j),h) for h in heads] if j>=0 else []
    print('  section of',repr(q[:40]),'->',max(prev)[1] if prev else '?', 'pos',j,'of',len(t))
f='f3692694d0bdbc17.html'
sect(f,'The P2Y1, P2Y2, P2Y4, P2Y6, and P2Y11',['Introduction','Materials and methods','Results','Discussion','Conclusion'])
sect(f,'Results showed that in the absence of FSK',['Introduction','Materials and methods','Results','Discussion','Conclusion'])
f='ef79c0f2bd4dc43d.html'
for q in ('PTX strongly inhibited','GPR17 is coupled to Gi proteins and','Finally, as P2Y12,13,14'):
    sect(f,q,['Introduction','Results','Discussion','Materials and methods'])
grep(f,r'(?i)calcium imaging',ctx=400,maxn=3)
f='45c2ea3ca839348f.html'
for q in ('PTX treatment completely prevented','These data suggest that in CHO cells','had a modest but significant effect','couples predominantly to','an incomplete effect'):
    sect(f,q,['Introduction','Materials and Methods','Results','Discussion'])
grep(f,r'modest but significant effect|couples predominantly|an incomplete effect',ctx=350)
print('== consensus file')
t=open('batch4_pages/consensus_fukusumi2003_jiang2003.txt',encoding='utf-8').read()
print(len(t), hashlib.sha256(t.encode()).hexdigest())
for m in re.finditer(r'(?m)^.*chars \d.*$|^## .*$',t): print('   ',m.start(),m.group(0)[:110])
n=norm(t)
for q in ['we detected a rapid rise of intracellular Ca2+ concentrations in CHO-hAQ27 after the stimulation. We also detected the suppression of cAMP production in these cells (Fig. 4B and Table I). These results suggest that AQ27 couples to G proteins, that is Gi/o and Gq, in CHO cells.',
 'Moreover, the ability of P518 to mobilize intracellular Ca2+ via SP9155 was not affected by pertussis toxin treatment (data not shown).','probably couples to Gq','0.51 pmol mg-1 of protein','0.51 pmol']:
    print('  [%dx] %s'%(n.count(norm(q)),q[:80]))
for pat in (r'(?i)pertussis',r'(?i)cAMP|forskolin|cyclase',r'(?i)G ?q|G ?i/o|G ?α',r'0\.51',r'(?i)HEK ?293'):
    ms=list(re.finditer(pat,t)); print('  grep',pat,len(ms))
    for m in ms[:14]: print('      @%d ...%s...'%(m.start(),t[max(0,m.start()-170):m.end()+170].replace('\n',' ')))
