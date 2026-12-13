"""Refute pass checks (9 December 2026). Derived-here mathematics on test values (not physiology), and mechanical
checks of the draft row 9.167 and the 9.81 pointer against the repository's own guards. Run with python -I.

R1  e = H/(1+H) on a node's one saturable edge keeps the node at H only if no other in-edge can rise.
R2  e = H/(1+H) keeps the edge's ceiling at H only if the relation gain and the edge weight act inside the map.
R3  Z10's "(0.875, 0.0)" is a dead edge; "the others stay linear" (e = 1) leaves the node unbounded.
R4  Hill edge maps: f(-1) = -1, but the slope at rest for ceiling H is n H/(1+H), so e = H/(1+H) is Michaelis-Menten only.
R5  ALL-OF over member_of with a curated alternative member (VAMP1 beside VAMP2): the alternative becomes required.
R6  Row 8 with the competitor where the build puts it (on the receptor protein, upstream of member_of): -0.900 at
    any annotation; the SITE value -0.818 needs the competitor as an in-edge of the RCPT_ node.
R7  Row 1 'or' of single genes: the route shares are one number per catalyzed_by edge.
R8  A Reactome entity with member_of, product_of and depletes_substrate in-edges: the table assigns no group to the
    flux in-edges; two candidate assignments give different values.
R9  Draft row 9.167 and the 9.81 pointer: the guards of tests/test_decision_log_integrity.py, the owner's words, and
    every quotation of the row found in docs/open_decisions.md or docs/preregistration.md.
"""
import re
from pathlib import Path

import numpy as np

REPO = Path("/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208")
HERE = Path("/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/aggregators_1209")


def f_mm(x, e):
    """9.81 note (2)'s edge map: f(x) = e x / (1 + (1 - e) x); f(0) = 0, f'(0) = e, f(-1) = -1, ceiling e/(1-e)."""
    return e * x / (1 + (1 - e) * x)


def f_hill(x, n, k):
    """Fractional change of a Hill occupancy S^n/(K^n + S^n) with S = S0 (1 + x), k = (K/S0)^n; f(0) = 0."""
    s = (1 + x) ** n
    return (s / (k + s)) * (k + 1) - 1


def hdr(t):
    print(f"\n== {t}")


hdr("R1 one saturable edge with e = H/(1+H), plus one linear (e = 1) in-edge")
H = 1.0
e = H / (1 + H)
big = 1e9
for x_lin in (0.0, 0.5, 2.0):
    s = f_mm(big, e) + x_lin
    p = (1 + f_mm(big, e)) * (1 + x_lin) - 1
    print(f"H {H}, saturable input -> infinity, linear input {x_lin:+.1f}: SUM node {s:.4f}, product node {p:.4f} (H = {H})")

hdr("R2 the ceiling of w g f(x) against f(g x) with e = H/(1+H)")
for g, w in ((1.0, 1.0), (0.5, 1.0), (2.0, 0.4)):
    outside = w * g * f_mm(big, e)
    inside = f_mm(w * g * big, e)
    print(f"gain {g}, weight {w}: gain and weight outside the map, ceiling {outside:.4f}; inside, ceiling {inside:.4f} (H = {H})")

hdr("R3 two factors: e = (0.875, 0.0) against (0.875, 1.0)")
for e2 in (0.0, 1.0):
    for x in (0.0, 1.0, 10.0, 1e6):
        val = (1 + f_mm(x, 0.875)) * (1 + (f_mm(x, e2) if e2 < 1 else x)) - 1
        print(f"e2 = {e2}: both inputs at {x:g}: node {val:.4f}; second factor's slope at rest {e2}")
print("ceiling of (0.875, 0.0): 1/(0.125 * 1) - 1 = 7.0, the second edge silent at every input; of (0.875, 1.0): unbounded")

hdr("R4 Hill edge with ceiling H: f(-1), slope at rest, and e = H/(1+H)")
for n in (1.0, 2.0, 3.0):
    k = H  # ceiling of f_hill is k
    slope = (f_hill(1e-7, n, k) - f_hill(-1e-7, n, k)) / 2e-7
    print(f"n {n}: f(-1) = {f_hill(-1.0, n, k):+.4f}, ceiling {f_hill(1e6, n, k):.4f}, slope at rest {slope:.4f}, "
          f"n H/(1+H) = {n * H / (1 + H):.4f}, H/(1+H) = {H / (1 + H):.4f}")

hdr("R5 a Complex entity with members A, B (primary VAMP2-like) and B' (curated alternative of B, share s = 0.2)")
s = 0.2
for case, (a, b, b2) in {"alternative lost": (0.0, 0.0, -1.0), "primary lost": (0.0, -1.0, 0.0),
                          "both lost": (0.0, -1.0, -1.0)}.items():
    allof_min = min(1 + a, 1 + b, 1 + b2) - 1
    allof_prod = (1 + a) * (1 + b) * (1 + b2) - 1
    grouped = min(1 + a, (1 - s) * (1 + b) + s * (1 + b2)) - 1   # the pair as one member, a disjunction (4.2's reading)
    shares = (a + (1 - s) * b + s * b2) / 2                         # the decided share sum, w = 1 per primary membership
    print(f"{case}: ALL-OF min {allof_min:+.3f}, ALL-OF product {allof_prod:+.3f}, pair grouped as one member "
          f"{grouped:+.3f}, decided share sum {shares:+.3f}")

hdr("R6 receptor activation node RCPT_ = expression x occupancy; blocker occupancy 0.9, agonist resting occupancy 0.5")
th0, thc = 0.5, 0.9
protein = (1 + 0.0) * (1 - thc) - 1          # row 5: amount x targets FACTOR (the build puts the targets edge here)
rcpt_upstream = (1 + protein) * (1 + f_mm(0.0, 1 - th0)) - 1
a_c = thc / (1 - thc)
rcpt_site = 1 / (1 + (1 - th0) * a_c) - 1     # Z6's SITE value, which needs the competitor as an in-edge of RCPT_
print(f"compound on the receptor protein (as built): protein {protein:+.3f}, RCPT_ {rcpt_upstream:+.3f}; "
      f"compound at the ligand's site on RCPT_ (Z6): {rcpt_site:+.3f}")

hdr("R7 row 1, rule 'A or B or C': ROUTES with shares pi_r, one route per gene")
pi = np.array([0.6, 0.3, 0.1])
print(f"routes {['A', 'B', 'C']}, shares {pi.tolist()}: one share per catalyzed_by edge ({len(pi)} edges, "
      f"{len(pi)} shares); losing A gives {pi[1:].sum() - 1:+.2f}, against equal shares {2 / 3 - 1:+.3f}")

hdr("R8 a Reactome Complex entity with two members and a producing reaction (product_of) and a consumer (depletes)")
m1, m2, prod, cons = -0.5, 0.0, +0.4, +0.2
allof_times_flux = min(1 + m1, 1 + m2) * (1 + 0.5 * prod - 0.5 * cons) - 1
allof_only = min(1 + m1, 1 + m2) - 1
decided = (m1 + m2 + prod - cons) / 4
print(f"members ({m1}, {m2}), production {prod:+.1f}, consumption {cons:+.1f}: ALL-OF x SUM(flux) "
      f"{allof_times_flux:+.3f}; ALL-OF ignoring the flux edges {allof_only:+.3f}; decided share sum {decided:+.3f}")

hdr("R9 draft row 9.167 and the 9.81 pointer")
row = (HERE / "draft_row_9_167.txt").read_text().rstrip("\n")
INLINE_CODE = re.compile(r"`[^`]*`")
EXPONENT_OPERATOR = re.compile(r"\s\*\*\s")
markers = EXPONENT_OPERATOR.sub(" ", INLINE_CODE.sub("x", row)).count("**")
cells = re.split(r"(?<!\\)\|", row.strip().strip("|"))
ROW = re.compile(r"^\|\s*(~~)?(?P<id>\d+\.\d+[a-z]?)(~~)?\s*\|")
print(f"length {len(row)} (ceiling 19000); emphasis markers {markers} (paired: {markers % 2 == 0}); cells {len(cells)}; "
      f"row id parsed {ROW.match(row).group('id') if ROW.match(row) else None}")
owner = "Per edge saturation and no saturation at integrator nodes makes sense. Those are accepted."
owner2 = "It can't be a separate param per edge though obviously"
owner3 = "So what about letting those errant aggregators be non-sum-based (multiply, divide, etc)?"
print(f"owner's acceptance quoted exactly: {owner in row}; constraint quoted exactly: {owner2 in row}; "
      f"the question itself quoted: {owner3 in row}")
od = (REPO / "docs/open_decisions.md").read_text().splitlines()
pr = (REPO / "docs/preregistration.md").read_text()
row981 = od[200]
quotes = re.findall(r'"([^"]{8,})"', row)
norm = lambda t: re.sub(r"\s+", " ", t)
for q in quotes:
    if q in (owner, owner2):
        continue
    where = "OD:201" if q in row981 else ("PR" if q in norm(pr) else "NOT FOUND")
    print(f"  quote {q[:70]!r}: {where}")
for rel in ("encodes", "regulates_transcription_of", "member_of", "product_of", "driving_force"):
    print(f"  note (3)'s linear list holds `{rel}`: {('`' + rel + '`') in row981}")
print(f"  OD:201 writes the map as in the row: {'f(x) = e x / (1 + (1 - e) x)' in row981}")
print(f"  OD:201 also names Hill: {'Hill' in row981}; PR 37e sources Hill coefficients: "
      f"{'Hill coefficient is sourced and not assumed to be 1' in norm(pr)}")
pointer_new = (" **Added 9 December 2026**: saturation on the edge and none at integrator nodes, ruled by the owner; "
               "recorded as 9.167.")
print(f"  9.81 now {len(row981)}; pointer adds {len(pointer_new)}; after {len(row981) + len(pointer_new)}")
added = re.findall(r"\*\*Added \d+ \w+ 2026(:\*\*|\*\*:)", "\n".join(od))
print(f"  dated-addition forms in OD: '**Added <date>:**' {added.count(':**')}, '**Added <date>**:' {added.count('**:')}")
