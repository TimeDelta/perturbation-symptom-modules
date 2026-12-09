import json,sys,re
f=sys.argv[1]; nums=set(sys.argv[2:])
t=json.load(open(f))[0]['text']
parts=re.split(r'\n(?=\[\d+\] \[)',t)
for p in parts:
    m=re.match(r'\[(\d+)\]',p)
    if m and m.group(1) in nums: print(p[:4200]); print('-----')
