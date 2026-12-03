import json,sys
J=json.load(open(sys.argv[1]))
def show(o,ind=0,depth=0,maxd=int(sys.argv[2]) if len(sys.argv)>2 else 4):
    p=' '*ind
    if isinstance(o,dict):
        ks=list(o.keys())
        for k in ks[:60]:
            v=o[k]
            if isinstance(v,(dict,list)) and depth<maxd:
                print(p+str(k)+': '+type(v).__name__+f'[{len(v)}]'); show(v,ind+2,depth+1,maxd)
            else:
                s=json.dumps(v)
                print(p+str(k)+': '+s[:90])
        if len(ks)>60: print(p+'...',len(ks))
    elif isinstance(o,list):
        if o and isinstance(o[0],(dict,list)) and depth<maxd:
            print(p+'[0]:'); show(o[0],ind+2,depth+1,maxd)
        else: print(p+json.dumps(o)[:90])
show(J)
