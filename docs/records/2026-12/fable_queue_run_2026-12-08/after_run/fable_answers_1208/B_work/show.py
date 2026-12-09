import sys, re
def load(path):
    txt=open(path).read()
    mets={}
    m=re.search(r'\n- metabolites:\n(.*?)\n- reactions:\n(.*?)\n- genes:',txt,re.S)
    for blk in re.split(r'\n  - !!omap\n', '\n'+m.group(1)):
        i=re.search(r'- id: "?([^"\n]+)"?',blk); n=re.search(r'- name: "?(.*?)"?\n',blk+'\n')
        if i: mets[i.group(1)]=n.group(1) if n else ''
    rx={}
    for blk in re.split(r'\n  - !!omap\n', '\n'+m.group(2)):
        i=re.search(r'- id: "?([^"\n]+)"?',blk)
        if i: rx[i.group(1)]=blk
    return mets,rx
def fmt(blk,mets):
    return re.sub(r'(MAM\d+[a-z])', lambda g: g.group(1)+'{'+mets.get(g.group(1),'?')+'}', blk)
if __name__=='__main__':
    mets,rx=load(sys.argv[1])
    mode=sys.argv[2]
    if mode=='id':
        for r in sys.argv[3:]:
            print(fmt(rx.get(r,'ABSENT '+r),mets)); print('---')
    else:
        pat=sys.argv[3].lower()
        ids={k for k,v in mets.items() if pat in v.lower()}
        print(sorted((k,mets[k]) for k in ids))
        for r,b in rx.items():
            if any(i in b for i in ids):
                print(fmt(b,mets)); print('---')
