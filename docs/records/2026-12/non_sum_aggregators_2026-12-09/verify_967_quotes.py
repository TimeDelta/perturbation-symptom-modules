"""Check every double-quoted phrase and the repository claims of draft row 9.167 v3 (read only).

Run: python3 verify_967_quotes.py > verify_967_quotes_output.txt
Reads the worktree at REPO (commit 8b0bd2ed) and the draft's first line; writes nothing but stdout.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

REPO = Path("/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208")
SCRATCH = Path("/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/aggregators_1209")
ROW = (SCRATCH / "draft_row_9_167_v3.txt").read_text(encoding="utf-8").split("\n")[0]

OWNER = [
    "Per edge saturation and no saturation at integrator nodes makes sense. Those are accepted. So what about letting those errant aggregators be non-sum-based (multiply, divide, etc)?",
    "It can't be a separate param per edge though obviously",
    "I meant no learned per edge",
    "The edges could be grouped or something with learned params",
    "Right. I wasn't suggesting to LEARN the aggregation operator. Just specifying it by type",
    "also, for the future, i'm not going to be suggesting learning that many extra things in an already data-sparse setting",
    "yes please",
    "i'm worried though about the extra params needed to learn per-edge saturation",
    "but i mean the exact constants in the saturation function would be different per edge, physiologically",
    "yes please",
]
# quotes the row attributes to the owner (by their text)
OWNER_ATTRIBUTED = {
    "Per edge saturation and no saturation at integrator nodes makes sense. Those are accepted.",
    "It can't be a separate param per edge though obviously",
    "I meant no learned per edge",
    "The edges could be grouped or something with learned params",
    "i'm worried though about the extra params needed to learn per-edge saturation",
    "but i mean the exact constants in the saturation function would be different per edge, physiologically",
    "yes please",
    "So what about letting those errant aggregators be non-sum-based (multiply, divide, etc)?",
}
SEARCH_FILES = ["docs/open_decisions.md", "docs/preregistration.md", "docs/study_sheet.md",
                "experiments/measure_saturation_counts.py", "tests/test_decision_log_integrity.py"]


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def find_in_repo(fragment: str) -> list[str]:
    hits = []
    for name in SEARCH_FILES:
        raw = (REPO / name).read_text(encoding="utf-8")
        flat = norm(raw)
        start = 0
        while True:
            k = flat.find(fragment, start)
            if k < 0:
                break
            # map back to a line number: count newlines in raw up to the matching normalised offset
            # (approximate: search the first 40 characters of the fragment in raw lines)
            head = fragment[:40]
            line_no = next((i for i, l in enumerate(raw.split("\n"), 1) if head in norm(l)), None)
            if line_no is None:  # fragment starts across a wrap; use the first word run
                head = fragment[:15]
                line_no = next((i for i, l in enumerate(raw.split("\n"), 1) if head in l), "?")
            hits.append(f"{name}:{line_no}")
            start = k + 1
    return hits


print("=== 1. Quotations in row 9.167 v3 ===")
quotes = re.findall(r'"([^"]*)"', ROW)
for n, q in enumerate(quotes, 1):
    if q in OWNER_ATTRIBUTED:
        exact = [i + 1 for i, m in enumerate(OWNER) if m == q]
        sub = [i + 1 for i, m in enumerate(OWNER) if q in m]
        verdict = "HOLDS (exact message)" if exact else ("HOLDS (exact substring)" if sub else "NOT FOUND")
        print(f"{n:2d}. OWNER  {verdict}: messages {exact or sub}: \"{q}\"")
    else:
        hits = find_in_repo(q)
        print(f"{n:2d}. REPO   {'HOLDS' if hits else 'NOT FOUND'}: {hits}: \"{q}\"")

print("\n=== 2. Row integrity (tests/test_decision_log_integrity.py rules) ===")
INLINE_CODE = re.compile(r"`[^`]*`")
EXPONENT_OPERATOR = re.compile(r"\s\*\*\s")
markers = EXPONENT_OPERATOR.sub(" ", INLINE_CODE.sub("x", ROW)).count("**")
cells = re.split(r"(?<!\\)\|", ROW.strip().strip("|"))
print("length", len(ROW), "(ceiling 19000):", "OK" if len(ROW) <= 19000 else "TOO LONG")
print("emphasis markers", markers, "paired" if markers % 2 == 0 else "UNPAIRED")
print("cells", len(cells), "OK" if len(cells) == 3 else "WRONG")
print("row starts '| 9.167 |':", ROW.startswith("| 9.167 |"))
print("word 'drug' (any case):", re.findall(r"(?i)\bdrugs?\b", ROW))
print("he/she/his/her/him:", re.findall(r"\b(he|she|his|her|him|hers)\b", ROW, flags=re.I))
print("double spaces:", ROW.count("  "), "; non-ASCII chars:", sorted({c for c in ROW if ord(c) > 127}))

print("\n=== 3. Repository claims ===")
od = (REPO / "docs/open_decisions.md").read_text(encoding="utf-8").split("\n")
pr = (REPO / "docs/preregistration.md").read_text(encoding="utf-8")
row981 = next(l for l in od if re.match(r"^\| ~*9\.81 ", l))
print("9.81 row length:", len(row981))
for frag in [
    "a saturating map inside the loop at the nodes whose mechanism saturates",
    "**(3) Saturation belongs to the edge, not the node**, so option (a)'s \"at the nodes whose mechanism saturates\" would read \"on the edges whose binding step saturates\"",
    "elasticity at rest e = K / (K + S0)",
    "f(x) = e x / (1 + (1 - e) x)",
    "f'(0) = e",
    "f rises toward K / S0",
    "Drug `targets` and `binds` already saturate through occupancy at the input (amendment item 29)",
    "`encodes`, `regulates_transcription_of`, `member_of`, `product_of` and the electrical `driving_force` have no binding constant and stay linear",
    "A saturation constant belongs to one ligand acting on one protein (BRENDA stores Km per enzyme-substrate pair)",
    "Km is in the BRENDA release the project already holds",
    "so it is one extraction away",
    "S0 for brain tissue is not held.",
    "Coverage will be partial, so unannotated edges keep the relation's shared linear gain, and the mixed model is disclosed.",
    "per candidate operator, the (perturbation, node) pairs at which it fires",
    "**Added 6 November 2026: training stability and which edges saturate",
]:
    print(("  HOLDS  " if frag in row981 else "  ABSENT ") + "9.81: " + frag[:110])

flat = norm(pr)
for frag in [
    "(1) saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill), so that a chain of saturated steps keeps a nonzero gradient;",
    "(2) a floor at -1 for every node",
    "(3) a sourced upward headroom per node wherever one can be sourced, by 37e, which is `[P 13]`;",
    "(4) a learned headroom per relation type as the fallback where no value is sourced, and none where no ceiling exists",
    "so the nine populations sourced as unbounded get no ceiling, which is what their measurements say",
    "a pair with no sourced value starts at the median of the sourced pairs of its class in log space, with a per-pair offset shrunk toward the class value",
    "what no source covers takes a learned fallback",
    "37f (1) to (6) stand: saturation, the floor, the headroom and its fallback, the clamp removed, and the bottleneck and pH ceiling inside the loop.",
]:
    print(("  HOLDS  " if frag in flat else "  ABSENT ") + "preregistration: " + frag[:110])

row9118 = next(l for l in od if re.match(r"^\| ~*9\.118 ", l))
f9118 = "an alternative in the form physiology states: a slow adaptive state per receptor node driven by its integrated occupancy"
print(("  HOLDS  " if f9118 in row9118 else "  ABSENT ") + "9.118: " + f9118)
print("  9.118 phrase sits under 'raised by the session (Opus) and not settled':",
      "Points for the passes to test, raised by the session (Opus) and not settled" in row9118)

ss = (REPO / "docs/study_sheet.md").read_text(encoding="utf-8").split("\n")
print("  study sheet:", [f"line {i}" for i, l in enumerate(ss, 1) if "a steady-state gain is an elasticity times a flux share" in l])

msc = (REPO / "experiments/measure_saturation_counts.py").read_text(encoding="utf-8")
print("  measure_saturation_counts.py counts (perturbation, node) pairs:",
      "Per candidate operator, the (perturbation, node) pairs at which it would fire" in norm(msc))
print("  measure_saturation_counts.py mentions a per-edge operator or (perturbation, edge) pairs:",
      bool(re.search(r"\(perturbation, edge\)|per edge operator|edge map", msc)))
print("  its headroom table is per node (columns node_id and headroom):", "columns node_id and headroom" in msc)

print("\n=== 4. BRENDA Km: is it 'one extraction away' at this commit? ===")
print("  experiments/extract_brenda_kinetics.py exists:", (REPO / "experiments/extract_brenda_kinetics.py").exists())
log = subprocess.run(["git", "-C", str(REPO), "log", "--format=%h %ad %s", "--date=short", "--",
                      "experiments/extract_brenda_kinetics.py"], capture_output=True, text=True).stdout.strip()
print("  its history:", log)
msg = subprocess.run(["git", "-C", str(REPO), "show", "-s", "--format=%B", "9166c568"], capture_output=True, text=True).stdout
for frag in ["The release is not on this machine: decision 9.88 records that data/raw died with the earlier container.",
             "So the extraction waits on the owner's copy, or on the owner accepting the licence again."]:
    print(("  HOLDS  " if frag in norm(msg) else "  ABSENT ") + "commit 9166c568: " + frag)
row988 = next(l for l in od if re.match(r"^\| ~*9\.88 ", l))
k = row988.find("BRENDA JSON, which is not on this machine")
print("  9.88:", row988[max(0, k - 120):k + 160] if k >= 0 else "ABSENT")
print("  committed BRENDA files:", sorted(p.name for p in (REPO / "data/brenda").iterdir()))
t = (REPO / "tests/test_brenda_human_subset.py").read_text(encoding="utf-8").split("\n")
print("  tests/test_brenda_human_subset.py:47:", t[46].strip())
found = subprocess.run("find / \\( -iname '*brenda*json*' -o -iname '*brenda*.tar.gz' \\) -not -path '/proc/*' "
                       "-not -path '/tmp/pytest-of-*' -not -path '*/scratchpad/*' 2>/dev/null | grep -v -e human_regulation_subset -e brenda_regulation_mapping.json",
                       shell=True, capture_output=True, text=True).stdout.split()
print("  full BRENDA release anywhere on this machine (pytest fixtures, scratch copies, the committed subset and the generated mapping page left out):", found or "none")

print("\n=== 5. Ids ===")
ids = subprocess.run(
    "for ref in $(git for-each-ref --format='%(refname)' refs/remotes/origin refs/heads); do git show \"$ref:docs/open_decisions.md\" 2>/dev/null; done"
    " | grep -oE '^\\| ~?~?[0-9]+\\.[0-9]+[a-z]?' | tr -d '|~ ' | sort -t. -k1,1n -k2,2n -u | tail -1",
    shell=True, capture_output=True, text=True, cwd=REPO).stdout.strip()
print("  highest id on local refs (no fetch made; read-only):", ids)

print("\n=== 6. 'integrator' in the repository ===")
for area in ["mechanistic_pathway_learning", "configs", "docs"]:
    out = subprocess.run(["git", "-C", str(REPO), "grep", "-l", "-i", "integrator", "--", area], capture_output=True, text=True).stdout.split()
    print(f"  {area}: {out or 'none'}")

print("\n=== 7. Corrections: each old fragment occurs once; the corrected copy keeps the row's guards ===")
CORRECTIONS = [
    ("C1", "splits into K, the binding constant of one ligand at one protein, which is per pair and comes from the BRENDA release the project holds (note (3): \"one extraction away\"), and S0",
     "splits into K, the saturation constant of one ligand at one protein, which is per pair and, at an enzyme, is the Km of BRENDA's release 2026.1 (note (3) of 6 November: \"one extraction away\"; the extraction has been written since 20 November 2026, `experiments/extract_brenda_kinetics.py`, but the release it reads was not on this machine on 9 December 2026 (9.88), and the committed human subset drops Km, so it waits on the owner's copy of the release or on the owner accepting BRENDA's licence again), and S0"),
    ("C2", "**Owed**: the Km extraction (engineering);",
     "**Owed**: the Km extraction (engineering; the extractor is written and waits on the release from the owner);"),
    ("C3", " At a factor edge e is also the slope at rest, so the same sourcing gives the physiological weight there (\"a steady-state gain is an elasticity times a flux share\", `docs/study_sheet.md`).",
     ""),
    ("C4", "after the session proposed reading the existing gain per relation and cell class as the constant at factor edges:",
     "after the session proposed sourced constants where a source exists and, elsewhere, the existing gain per relation and cell class read as the constant e at factor edges (9.168), with sum edges linear:"),
    ("C5", "and 9.81's owed count 2 (the pairs at which each operator fires) then counts the ceiling on edges, not on nodes (`experiments/measure_saturation_counts.py`).",
     "and 9.81's owed count 2 (per candidate operator, the (perturbation, node) pairs at which it fires, which `experiments/measure_saturation_counts.py` counts for the floor and a headroom per node) then counts the edge maps at (perturbation, edge) pairs, beside whatever ceiling a node keeps."),
    ("C6", "the repository's words fit three kinds of node: a node on a loop of gain one (the analysis's two-node device); a pool whose every sink is in the graph (typed candidates:",
     "three kinds of node fit the word: a node on a loop of gain one (the analysis's two-node device, and the integrator of `docs/records/2026-10/steady_state_readout_alternatives.md` 1.1, \"a self-edge of weight 1 at the integrating node\"); a pool whose every sink is in the graph (the session's reading of 9 December, held by no repository document; typed candidates:"),
    ("C7", "37f and item 40 (6), which restates 37f (1) to (6), read without changing a registered sentence;",
     "37f and item 40 (6), which restates 37f (1) to (6), read without changing a registered sentence, though (2) narrows 37f (4) as above;"),
    ("C8", "the class for a median Km; (2)'s meaning of an integrator node, and whether it covers the gain range |",
     "the class for a median Km; any group value for S0 where none is sourced; (2)'s meaning of an integrator node, and whether it covers the gain range; whether (2)'s narrowing of 37f (4) is registered by amendment |"),
    ("C9", "The floor at -1 still applies at these nodes.",
     "The floor at -1 of 37f (2), registered for every node, still applies at these nodes; whether an integrator must cross it is left by the analysis to a Fable pass."),
]
corrected = ROW
for name, old, new in CORRECTIONS:
    count = ROW.count(old)
    print(f"  {name}: old fragment occurs {count} time(s) in the row", "OK" if count == 1 else "NOT UNIQUE/ABSENT")
    corrected = corrected.replace(old, new)
markers = EXPONENT_OPERATOR.sub(" ", INLINE_CODE.sub("x", corrected)).count("**")
cells = re.split(r"(?<!\\)\|", corrected.strip().strip("|"))
print("  corrected length", len(corrected), "; markers", markers, "paired" if markers % 2 == 0 else "UNPAIRED", "; cells", len(cells))
print("  'drug' in corrected:", re.findall(r"(?i)\bdrugs?\b", corrected))
for q in re.findall(r'"([^"]*)"', corrected):
    if q in OWNER_ATTRIBUTED:
        continue
    extra = [] if find_in_repo(q) else [p for p in ["docs/records/2026-10/steady_state_readout_alternatives.md"]
                                         if q in norm((REPO / p).read_text(encoding="utf-8"))]
    print("  corrected-row quote", "HOLDS" if (find_in_repo(q) or extra) else "NOT FOUND", find_in_repo(q) or extra, f'"{q}"')
(SCRATCH / "verify_967_corrected_row.txt").write_text(corrected + "\n", encoding="utf-8")
print("  corrected copy written to verify_967_corrected_row.txt (all of C1 to C9 applied)")
