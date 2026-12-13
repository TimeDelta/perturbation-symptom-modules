import sys, re
# usage: qcheck.py specfile ; each line: path|start|end|quote
root = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
cache = {}
def norm(s):
    return re.sub(r"\s+", " ", s.replace("*", "")).strip().lower()
for raw in open(sys.argv[1]):
    raw = raw.rstrip("\n")
    if not raw or raw.startswith("#"):
        continue
    path, a, b, q = raw.split("|", 3)
    if path not in cache:
        cache[path] = open(root + path, encoding="utf-8").read().split("\n")
    lines = cache[path]
    a, b = int(a), int(b)
    nq = norm(q)
    window = norm(" ".join(lines[a-1:b]))
    if nq in window:
        print(f"OK   {path}:{a}-{b} :: {q[:70]}")
        continue
    hits = [i+1 for i in range(len(lines)) if nq in norm(" ".join(lines[i:i+3]))]
    print(f"MISS {path}:{a}-{b} :: {q[:70]} -> found at {hits[:6]}")
