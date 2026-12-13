import re,html,sys,hashlib
P=sys.argv[1]
def norm(t):
    t=re.sub(r'<[^>]+>','',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t); return t
def ctx(f,pat,w=350):
    t=norm(open(P+'/'+f,encoding='utf-8',errors='replace').read())
    out=[]
    for m in re.finditer(pat,t):
        out.append(t[max(0,m.start()-w):m.end()+w])
    return out
for f,pat in [
 ('51afbe5f26349de8.txt',r'threshold of ~150'),
 ('51afbe5f26349de8.txt',r'gating threshold'),
 ('51afbe5f26349de8.txt',r'A certain level of endothelins'),
 ('51afbe5f26349de8.txt',r'Nax passed certain amounts'),
 ('51afbe5f26349de8.txt',r'relatively larger permeability'),
 ('51afbe5f26349de8.txt',r'We did not detect any Nax signals'),
 ('51afbe5f26349de8.txt',r'Neither rat nor mouse MnPO'),
 ('51afbe5f26349de8.txt',r'we could not measure precise'),
 ('51afbe5f26349de8.txt',r'No inward currents were observed'),
 ('51afbe5f26349de8.txt',r'selectivity sequence of Nax was'),
 ('51afbe5f26349de8.txt',r'half maximums'),
 ('b0789f1605c116e4.txt',r'small and flickery'),
 ('b0789f1605c116e4.txt',r'speculate that'),
 ('b0789f1605c116e4.txt',r'shifted into the physiological range'),
 ('b0789f1605c116e4.txt',r'failed to reconstitute'),
 ('b0789f1605c116e4.txt',r'defining a nonconductive state'),
 ('b0789f1605c116e4.txt',r'future studies are required'),
 ('b0789f1605c116e4.txt',r'non-selective among monovalent cations'),
 ('69aa8fa3f595fe29.txt',r'cell-autonomous increase'),
 ('d10b1df509b2df5f.txt',r'Combination of in situ'),
 ('d10b1df509b2df5f.txt',r'sustained background'),
 ('97acd1be6472e7e9.txt',r'A high correlation'),
 ('54e000722651e6c6.txt',r'opened fully'),
]:
    r=ctx(f,pat)
    print('==',f,pat,len(r))
    for x in r: print('   ',x); print()
