"""Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable;
whether a Fable recheck follows is the owner's to say.

HAM-D-17 item profiles of the registry rows (G1's ctgov/item_values.csv) beside the two tabulated HDRS rows of the
5 December record (SSRIs pooled, duloxetine week 6: effect sizes, appendix), and their pairwise Spearman correlations,
over all 17 items, over the 12 items the record maps to constructs, and over the 9 construct values (items of one
construct averaged). Effect per item: standardised mean difference, (change placebo - change active) / pooled SD,
positive = improvement; SD from SE * sqrt(n) for LS means (approximate), as G1 section 5 says. Also the raw point
difference. Arm sizes from G1's section 2 table. Nothing here is measured on any graph or model.
Usage: python -I hamd_profiles.py <path to ctgov/item_values.csv>"""
import csv, sys, re, math, itertools
import numpy as np
from scipy.stats import spearmanr

ITEMS = {1: "depressed mood", 2: "guilt", 3: "suicide", 4: "insomnia early", 5: "insomnia middle", 6: "insomnia late",
         7: "work and activities", 8: "retardation", 9: "agitation", 10: "anxiety psychic", 11: "anxiety somatic",
         12: "gastrointestinal", 13: "general somatic", 14: "genital", 15: "hypochondriasis", 16: "loss of weight", 17: "insight"}
PATTERNS = [(1, r"depressed mood"), (2, r"guilt"), (3, r"suicide"), (4, r"insomnia.{0,3}early|early insomnia"),
            (5, r"insomnia.{0,3}middle|middle insomnia"), (6, r"insomnia.{0,3}late|late insomnia"), (7, r"work and activit"),
            (8, r"retardation"), (9, r"agitation"), (10, r"anxiety.{0,3}psychic|psychic anxiety"),
            (11, r"anxiety.{0,3}somatic|somatic anxiety"), (12, r"gastro"), (13, r"som\w*\.? symptoms? gen|general somatic|somatic general|somatic symptoms.{0,3}general"),
            (14, r"genital"), (15, r"hypochondr"), (16, r"weight"), (17, r"insight")]
# construct of each mapped item (record section 7); 2, 12, 15, 16, 17 unmapped
CONSTRUCT = {1: "depressed_mood", 3: "suicidality", 4: "insomnia", 5: "insomnia", 6: "insomnia", 7: "anhedonia;apathy",
             8: "psychomotor_retardation", 9: "psychomotor_agitation", 10: "anxiety", 11: "anxiety", 13: "fatigue", 14: "decreased_libido"}

def item_of(label):
    s = label.lower()
    for i, p in PATTERNS:
        if re.search(p, s):
            return i
    return None

def profile(rows, nct, arm, pbo, timefilter, n_act, n_pbo, outcome=None):
    sel = [r for r in rows if r["nct"] == nct and timefilter(r["row"]) and (outcome is None or r["outcome_index"] == outcome)]
    out = {}
    for r in sel:
        i = item_of(r["row"])
        if i is None:
            continue
        out.setdefault(i, {})[r["arm"]] = (float(r["value"]), float(r["spread"]), r["dispersion"])
    smd, pts = {}, {}
    for i, d in out.items():
        if arm not in d or pbo not in d:
            continue
        (ma, sa, ka), (mp, sp, kp) = d[arm], d[pbo]
        sda = sa * math.sqrt(n_act) if "Error" in ka else sa
        sdp = sp * math.sqrt(n_pbo) if "Error" in kp else sp
        pooled = math.sqrt(((n_act - 1) * sda ** 2 + (n_pbo - 1) * sdp ** 2) / (n_act + n_pbo - 2))
        pts[i] = mp - ma
        smd[i] = (mp - ma) / pooled if pooled > 0 else float("nan")
    return smd, pts

rows = list(csv.DictReader(open(sys.argv[1])))
P = {}
P["SSRIs pooled (Hieronymus 2016)"] = dict(zip(range(1, 18), [0.40, 0.26, 0.22, 0.08, 0.07, 0.13, 0.23, 0.21, 0.08, 0.30, 0.06, -0.02, 0.16, -0.01, 0.12, -0.06, 0.07]))
P["duloxetine wk6 (Lisinski 2020)"] = dict(zip(range(1, 18), [0.46, 0.27, 0.22, 0.06, 0.03, 0.18, 0.30, 0.29, 0.11, 0.42, 0.09, 0.08, 0.25, 0.05, 0.22, -0.03, 0.04]))
specs = [
    ("brexanolone 90 NCT02942004 h60", "NCT02942004", "SAGE-547 90 μg/kg/h", "Placebo", lambda s: "Hour 60" in s, 41, 43, None),
    ("brexanolone 90 NCT02942017 h60", "NCT02942017", "SAGE-547 90 μg/kg/h", "Placebo", lambda s: "Hour 60" in s, 51, 53, None),
    ("brexanolone NCT02614547 h60", "NCT02614547", "SAGE-547", "Placebo", lambda s: "60 Hours" in s, 10, 11, None),
    ("zuranolone 30 NCT03672175 d15", "NCT03672175", "SAGE-217 30 mg", "SAGE-217 Matched Placebo", lambda s: "Day 15" in s, 153, 141, None),
    ("zuranolone NCT02978326 d15", "NCT02978326", "Part B: SAGE 217 30 mg Capsules", "Part B: Placebo", lambda s: "Day 15" in s, 76, 74, None),
    ("zuranolone NCT03000530 d15", "NCT03000530", "Part B: SAGE-217", "Part B: Placebo", lambda s: re.search(r"CFB at Day 15$", s) is not None, 45, 44, "123"),
    ("bupropion NCT00296517 wk8", "NCT00296517", "Bupropion SR", "Placebo", lambda s: "Week 8" in s and "n=" not in s, 157, 165, "6"),
    ("duloxetine NCT00406848 wk13", "NCT00406848", "Duloxetine", "Placebo", lambda s: s.startswith("Item") and "Week 13" in s, 201, 95, None),
]
for name, *a in specs:
    smd, pts = profile(rows, *a)
    P[name] = smd
    print(f"{name}: {len(smd)} items; SMD " + ", ".join(f"{i}:{smd[i]:+.2f}" for i in sorted(smd)))
names = list(P)
def corr(a, b, items):
    it = [i for i in items if i in P[a] and i in P[b] and np.isfinite(P[a][i]) and np.isfinite(P[b][i])]
    return spearmanr([P[a][i] for i in it], [P[b][i] for i in it])[0], len(it)
def construct_vec(p):
    by = {}
    for i, c in CONSTRUCT.items():
        if i in p: by.setdefault(c, []).append(p[i])
    return {c: float(np.mean(v)) for c, v in by.items()}
print("\nSpearman over all 17 items | over the 12 mapped items | over the 9 construct values")
M = np.zeros((len(names), len(names)))
for (x, a), (y, b) in itertools.combinations(enumerate(names), 2):
    r17, n17 = corr(a, b, range(1, 18)); r12, n12 = corr(a, b, CONSTRUCT)
    ca, cb = construct_vec(P[a]), construct_vec(P[b]); cs = sorted(set(ca) & set(cb))
    r9 = spearmanr([ca[c] for c in cs], [cb[c] for c in cs])[0]
    M[x, y] = M[y, x] = r12
    print(f"{a:34s} ~ {b:34s} {r17:+.2f} (n {n17}) | {r12:+.2f} (n {n12}) | {r9:+.2f} (n {len(cs)})")

# Replicability: same compound in two trials against different compounds (12 mapped items), and the expected ceiling
print("\nReplicability over the 12 mapped items")
comp = lambda n: n.split()[0].lower().replace("ssris", "ssri")
same, diff = [], []
for (x, a), (y, b) in itertools.combinations(enumerate(names), 2):
    (same if comp(a) == comp(b) else diff).append((M[x, y], a, b))
print("same-compound pairs:", [(round(v, 2), a.split()[0], a.split()[-2] if len(a.split())>2 else '', b.split()[-2]) for v, a, b in same])
print(f"mean same-compound rho {np.mean([v for v,_,_ in same]):+.2f} (n {len(same)}); mean different-compound rho {np.mean([v for v,_,_ in diff]):+.2f} (n {len(diff)})")
ssri = np.array([P['SSRIs pooled (Hieronymus 2016)'][i] for i in CONSTRUCT])
dul = np.array([P['duloxetine wk6 (Lisinski 2020)'][i] for i in CONSTRUCT])
sd_true = (ssri.std(ddof=1) + dul.std(ddof=1)) / 2
print(f"between-item SD of the true-ish profile (SSRI, duloxetine pooled analyses, 12 mapped items): {ssri.std(ddof=1):.3f}, {dul.std(ddof=1):.3f}")
for n1, n2, label in [(41, 43, "brexanolone NCT02942004"), (51, 53, "NCT02942017"), (153, 141, "zuranolone NCT03672175"), (76, 74, "NCT02978326"), (45, 44, "NCT03000530"), (157, 165, "bupropion"), (201, 95, "duloxetine NCT00406848"), (250, 250, "a 500-person trial")]:
    se = math.sqrt(1 / n1 + 1 / n2)
    rel = sd_true ** 2 / (sd_true ** 2 + se ** 2)
    print(f"  {label}: SE of an item SMD ~ {se:.3f}; reliability of its item profile ~ {rel:.2f}; expected correlation of two such trials' profiles ~ {rel:.2f}, of one with the true profile ~ {math.sqrt(rel):.2f}")
