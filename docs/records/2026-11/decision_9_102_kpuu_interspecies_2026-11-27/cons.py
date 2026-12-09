import re,sys
t=open(sys.argv[1]).read(); n=int(sys.argv[2]); want=set(sys.argv[3:])
parts=re.split(r'\n(?=\[\d+\] \[)',t)
for p in parts:
    m=re.match(r'\[(\d+)\]',p)
    if m and m.group(1) in want:
        p=re.sub(r'\(https://consensus[^)]*\)','',p)
        print(p[:n]); print('-----')
