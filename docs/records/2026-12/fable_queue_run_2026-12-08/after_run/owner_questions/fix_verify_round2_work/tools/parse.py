import re,sys
def parse(path):
    t=open(path).read().split('\n')
    ents={}; cur=None; sec=None; sub=None
    for i,l in enumerate(t,1):
        m=re.match(r'^## (\d+)\.',l)
        if m: sec=m.group(1); cur=None
        m=re.match(r'^### (\S+)',l)
        if m: sub=m.group(1); cur=None
        m=re.match(r'^#### (\d+)\. (.*)$',l)
        if m:
            cur={'n':int(m.group(1)),'head':m.group(2),'sec':sec,'sub':sub,'line':i,'q':[],'body':[]}
            ents[cur['n']]=cur; continue
        if cur is None: continue
        if l.startswith('> '): cur['q'].append(l[2:])
        else: cur['body'].append(l)
    return ents
