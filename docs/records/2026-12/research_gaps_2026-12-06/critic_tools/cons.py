import json,sys,re
d=json.load(open(sys.argv[1]))
t=d[0]['text'] if isinstance(d,list) else d
kw=sys.argv[2] if len(sys.argv)>2 else None
for blk in re.split(r'\n\n(?=\[\d+\] \[)',t):
    head=blk.split('\n')[0][:330]
    print(head)
    if kw:
        for s in re.split(r'(?<=[.!?])\s+',blk):
            if re.search(kw,s,re.I): print('    >>',s.strip()[:420])
