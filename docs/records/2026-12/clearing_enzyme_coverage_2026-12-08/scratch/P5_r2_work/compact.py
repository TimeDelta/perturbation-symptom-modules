import re,sys
f,start=sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None
V=re.compile(r"metaboli|cataly|responsible|mediat|clearance|substrate|formation|formed|hydroly|glucuronid|involved|contribut|isoform|isozyme|isoenzyme|genotype",re.I)
on=start is None; hits=0; sent=0
for line in open(f):
    if line.startswith("###"):
        name=line.split()[1]
        if start and name==start: on=True
        if on: print(line.split("|")[0].strip(), "|", line.split("|")[-1].strip() if "read True" in line else line.strip()[-120:])
        hits=0
    elif on and line.startswith("  hitCount"): print("  ",line.strip())
    elif on and line.startswith("  PMID"):
        hits+=1; sent=0
        if hits<=3:
            p=line.split(" | ")
            print("  ",p[0].strip(),"|",p[3][:22],"|",p[4][:110],"|",p[5][:34])
    elif on and line.startswith("      -") and hits<=3 and sent<2 and V.search(line):
        sent+=1; print("      -",line.strip()[2:260])
