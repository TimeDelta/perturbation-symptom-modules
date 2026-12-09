import sys,json
path="report_v2.md"
def apply(pairs):
    t=open(path,encoding="utf-8").read()
    for old,new in pairs:
        n=t.count(old)
        if n!=1: sys.exit("anchor count %d for: %r"%(n,old[:80]))
        t=t.replace(old,new)
    open(path,"w",encoding="utf-8").write(t)
