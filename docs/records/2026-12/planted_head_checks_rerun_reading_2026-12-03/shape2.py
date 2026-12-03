import json,sys,collections
J=json.load(open(sys.argv[1]))
R=J['runs']
print(collections.Counter(r.get('layer',r.get('check','?')) for r in R))
seen=set()
for r in R:
    L=r.get('layer')
    if L in seen: continue
    seen.add(L)
    if L=='static': continue
    print('=====',L)
    for k,v in r.items():
        s=json.dumps(v)
        print(' ',k,':',type(v).__name__,len(v) if hasattr(v,'__len__') else '', s[:300])
