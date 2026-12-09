import sys,re
t=open(sys.argv[1]).read().replace('\n',' ')
s=re.split(r'(?<=[.!?])\s+(?=[A-Z(])',t)
for a in sys.argv[2:]:
    lo,hi=(a.split('-')+[a])[:2] if '-' in a else (a,a)
    for n in range(int(lo),int(hi)+1): print(f"[{n}] {s[n].strip()[:900]}")
