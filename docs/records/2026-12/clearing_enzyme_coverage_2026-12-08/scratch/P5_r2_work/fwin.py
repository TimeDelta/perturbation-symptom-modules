"""Round 13 (Opus 5.5, under the waiver): windowed view of one saved Europe PMC abstract, for the batch-F rows.
Prints the paper's year, its title clipped to 90 characters, its sentence count, and for each sentence whose text
matches the enzyme regex: the sentence index, its length, and only the words within W of the first match, with the
medication name masked as [M]. No whole sentence is printed. Usage: fwin.py PMID enzyme_regex mask_regex [W]"""
import glob, json, re, sys
D = "/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/pages/"
pmid, pat, mask = sys.argv[1], sys.argv[2], sys.argv[3]
W = int(sys.argv[4]) if len(sys.argv) > 4 else 8
for f in sorted(glob.glob(D + "*.txt")):
    try: d = json.load(open(f))
    except Exception: continue
    if not isinstance(d, dict): continue
    for r in d.get("resultList", {}).get("result", []):
        if r.get("pmid") == pmid:
            ab = " ".join(re.sub(r"<[^>]+>", " ", r.get("abstractText") or "").split())
            ss = re.split(r"(?<=[.!?])\s+", ab)
            ti = re.sub(mask, "[M]", r.get("title") or "", flags=re.I)[:90]
            print(pmid, r.get("pubYear"), "| title:", ti, "| n_sent", len(ss), "| page", f.split("/")[-1])
            for i, s in enumerate(ss):
                m = re.search(pat, s, re.I)
                if not m: continue
                words = s.split(); pos = len(s[:m.start()].split())
                win = " ".join(words[max(0, pos - W): pos + W + 1])
                print(f"  [{i}] len {len(s)}: ...", re.sub(mask, "[M]", win, flags=re.I), "...")
            sys.exit()
print(pmid, "not found")
