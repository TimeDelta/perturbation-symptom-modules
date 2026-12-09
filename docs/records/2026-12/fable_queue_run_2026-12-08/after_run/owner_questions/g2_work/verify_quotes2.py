import importlib.util, re, sys
D = "/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208/docs/records/2026-12/"
R = "item21_9151_transmitter_calcium_changes_2026-12-08"
def norm(s):
    return re.sub(r"\s+", " ", s.replace("**", "").replace("`", ""))
alltext = " ".join(norm(open(D + R + k).read()) for k in [".md", ".check.md", ".recheck.md"])
skip = re.compile(r"^\W*(Section|section|line|heading|with|and)\b|^[\s.;:,]*$")
n = 0
for path in sys.argv[1:]:
    spec = importlib.util.spec_from_file_location("c", path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for e in m.ENTRIES:
        for field in ["question_verbatim", "context", "record_recommendation", "superseded_or_answered", "blocks"]:
            for frag in e[field].split('"')[1::2] if field != "question_verbatim" else e[field].split('"'):
                for piece in frag.split(" ... "):
                    p = norm(piece).strip()
                    if len(p) < 18 or skip.match(p):
                        continue
                    n += 1
                    if p not in alltext:
                        print("MISS", e["label"], field, "|", p[:200])
print("checked", n)
