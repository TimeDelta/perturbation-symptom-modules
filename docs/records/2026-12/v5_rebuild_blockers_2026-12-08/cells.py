import sys,re
ids=sys.argv[2:]
for n,line in enumerate(open(sys.argv[1]),1):
    m=re.match(r'^\| (~~)?([0-9]+\.[0-9]+[a-z]?)(~~)? \|',line)
    if m and m.group(2) in ids:
        cells=line.rstrip('\n').rstrip().rstrip('|').split(' | ')
        print(f"=== {m.group(2)} L{n} struck={bool(m.group(1))} len={len(line)}")
        print(cells[-1])
