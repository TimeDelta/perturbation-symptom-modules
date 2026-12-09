"""Check that each question_verbatim's quoted spans occur in the record (whitespace and ** markers normalised)."""
import importlib.util, re, sys
D = "/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208/docs/records/2026-12/"
R = "item21_9151_transmitter_calcium_changes_2026-12-08"
def norm(s):
    s = s.replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", s)
texts = {k: norm(open(D + R + k).read()) for k in [".md", ".check.md", ".recheck.md"]}
alltext = " ".join(texts.values())
for path in sys.argv[1:]:
    spec = importlib.util.spec_from_file_location("c", path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for e in m.ENTRIES:
        for field in ["question_verbatim", "context", "record_recommendation", "superseded_or_answered", "blocks"]:
            txt = e[field]
            # top-level quoted spans: split on '"' between a label colon and the end; take spans >= 25 chars
            for span in re.findall(r'"((?:[^"]|"(?=[^"]{0,60}"))+?)"(?=[ .,;:)]|$)', txt):
                pass
            # simpler: test every maximal chunk between ' ... ' ellipses inside spans of the verbatim field
        q = e["question_verbatim"]
        # take segments between label prefixes: anything after '): "' up to the last '"'
        segs = re.findall(r'\): "(.*?)"\s*(?=Section|\Z)', q.strip() + " ", flags=re.S)
        if not segs:
            segs = [q.strip().strip('"')]
        for s in segs:
            for piece in s.split(" ... "):
                p = norm(piece).strip().strip('"').strip()
                if len(p) < 8:
                    continue
                ok = p in alltext
                if not ok:
                    print("MISS", e["label"], "|", p[:160])
print("done")
