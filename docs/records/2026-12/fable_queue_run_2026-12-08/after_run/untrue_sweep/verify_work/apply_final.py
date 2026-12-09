import hashlib, json, re, sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
R = json.load(open(sys.argv[3], encoding="utf-8"))
for r in R:
    n = t.count(r["old"])
    assert n == 1, (r["decision_id"], n, r["old"][:60])
    t = t.replace(r["old"], r["new"])
    assert t.count(r["new"]) == 1, ("new not unique", r["decision_id"])
open(dst, "w", encoding="utf-8").write(t)
def row(i):
    pat = re.compile(rf"^\| (?:~~)?{re.escape(i)}(?:~~)? \|")
    rows = [l for l in t.splitlines() if pat.match(l)]
    assert len(rows) == 1
    return rows[0]
for i in ["9.97", "9.131", "9.135", "9.162", "9.166"]:
    l = row(i)
    print(i, len(l), "bold markers:", l.count("**"), "sha256:", hashlib.sha256(l.encode()).hexdigest())
