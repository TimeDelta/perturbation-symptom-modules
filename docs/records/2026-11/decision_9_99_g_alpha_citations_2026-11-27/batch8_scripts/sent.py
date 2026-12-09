"""Print sentences of a text file matching a regex. argv[1]=txt, argv[2]=regex, argv[3]=max chars per sentence."""
import sys,re
s=open(sys.argv[1],encoding='utf-8',errors='replace').read()
mx=int(sys.argv[3]) if len(sys.argv)>3 else 500
seen=set()
for m in re.split(r'(?<=[.!?])\s+(?=[A-Z\[(])|\n',s):
    if re.search(sys.argv[2],m) and m not in seen:
        seen.add(m); print('-',m.strip()[:mx])
