"""Read-only: which forms of candidate conserved moieties the pinned Human-GEM holds, and how many reactions touch each.
Usage: python -I moiety_presence.py <Human-GEM.yml>"""
import sys, re, collections
path = sys.argv[1]
# light parser: metabolites block has "- id: MAMxxxxxc" then "- name: ..."; reactions block has "- id: MARxxxxx", "- metabolites: !!omap" then "- MAMxxxx: coef"
mets, rx, section, cur, in_mets = {}, {}, None, None, False
for line in open(path, encoding="utf-8"):
    s = line.rstrip("\n")
    if s.startswith("- metabolites:"): section = "m"; continue
    if s.startswith("- reactions:"): section = "r"; continue
    if s.startswith("- genes:") or s.startswith("- compartments:"): section = None; continue
    t = s.strip()
    if section == "m":
        m = re.match(r"- id: (\S+)", t)
        if m: cur = m.group(1); mets[cur] = {"name": None}; continue
        m = re.match(r"- name: (.*)", t)
        if m and cur and mets[cur]["name"] is None: mets[cur]["name"] = m.group(1).strip().strip('"\''); continue
    elif section == "r":
        m = re.match(r"- id: (\S+)", t)
        if m: cur = m.group(1); rx[cur] = {}; in_mets = False; continue
        if t.startswith("- metabolites:"): in_mets = True; continue
        if in_mets:
            m = re.match(r"- (MAM\S+): (-?[\d.eE+-]+)", t)
            if m: rx[cur][m.group(1)] = float(m.group(2)); continue
            if t.startswith("- ") and not t.startswith("- MAM"): in_mets = False
print("metabolites", len(mets), "reactions", len(rx))
families = {
 "biopterin": ["tetrahydrobiopterin","dihydrobiopterin","quinonoid dihydrobiopterin","4alpha-hydroxytetrahydrobiopterin","O2-4a-cyclic-tetrahydrobiopterin","biopterin"],
 "ubiquinone": ["ubiquinone","ubiquinol"],
 "cytochrome c": ["ferricytochrome C","ferrocytochrome C"],
 "cytochrome b5": ["ferricytochrome B5","ferrocytochrome B5"],
 "thioredoxin": ["thioredoxin","oxidized thioredoxin","mitothioredoxin","mitooxidized thioredoxin"],
 "ferredoxin": ["oxidized ferredoxin","reduced ferredoxin","oxidized adrenal ferredoxin","reduced adrenal ferredoxin"],
 "ascorbate": ["ascorbate","monodehydroascorbate","dehydroascorbic acid"],
 "lipoamide": ["lipoamide","dihydrolipoamide"],
 "B6": ["pyridoxal-phosphate","pyridoxamine-phosphate","pyridoxal","pyridoxine","pyridoxamine","pyridoxine-phosphate"],
 "folate": ["THF","5,10-methylene-THF","5-methyl-THF","10-formyl-THF","5,10-methenyl-THF","5-formyl-THF","5-formiminotetrahydrofolate","dihydrofolate","folate"],
 "adenylate (currency)": ["ATP","ADP","AMP"],
 "NAD (currency)": ["NAD+","NADH"],
 "NADP (currency)": ["NADP+","NADPH"],
 "glutathione (currency)": ["GSH","GSSG"],
 "CoA (currency: CoA, acetyl-CoA)": ["CoA","acetyl-CoA","succinyl-CoA","malonyl-CoA"],
 "FAD (currency)": ["FAD","FADH2"],
 "creatine": ["creatine","creatine-phosphate","phosphocreatine","creatinine"],
 "carnitine": ["L-carnitine","O-acetylcarnitine","L-palmitoylcarnitine"],
 "SAM cycle (currency: SAM, SAH)": ["SAM","SAH","homocysteine","methionine"],
 "cobalamin": ["cobamide-coenzyme","methylcobalamin","cob(I)alamin","aquacob(III)alamin","cob(II)alamin","adenosylcobalamin"],
 "glutamate-glutamine-GABA": ["glutamate","glutamine","GABA"],
}
byname = collections.defaultdict(list)
for mid, d in mets.items(): byname[(d["name"] or "").lower()].append(mid)
deg = collections.Counter()
for r, st in rx.items():
    for mid in st: deg[mid] += 1
for fam, names in families.items():
    print(f"\n[{fam}]")
    for n in names:
        ids = byname.get(n.lower(), [])
        print(f"  {n!r}: " + (", ".join(f"{i}({deg[i]})" for i in sorted(ids)) if ids else "ABSENT under this name"))
