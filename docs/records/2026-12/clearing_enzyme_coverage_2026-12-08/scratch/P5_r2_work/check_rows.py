import csv, re, sys, collections
R = sys.argv[1]
rows = list(csv.DictReader(open(R + "/proposed_clears_rows.csv")))
print(len(rows), "rows;", len({r["drug"] for r in rows}), "medications")
edge = [r for r in rows if r["gives_a_candidate_edge"] == "True"]
print("edges", len(edge), "meds", len({r["drug"] for r in edge}), "enzymes", len({r["enzyme_gene"] for r in edge}))
print(collections.Counter(r["role"] for r in rows))
print(collections.Counter(r["role"] for r in edge))
print(collections.Counter(r["n_sources"] for r in edge))
print(collections.Counter(r["sources"] for r in edge if r["n_sources"] == "1").most_common())
print(collections.Counter(r["enzyme_gene"] for r in edge).most_common())
def token(gene):
    m = re.fullmatch(r"CYP(\d[A-Z]\d+)", gene)
    if m:
        fam = m.group(1)
        return re.compile(rf"CYP ?{fam}|P-?450 ?{fam}|\b{fam}\b|{fam[:2]}[0-9/, andA-Z]*{fam[2:]}\b|CYP ?{fam[:2]}\b|P-?450 ?{fam[:2]}\b|P450 ?II?I?[A-E]\d", re.I)
    m = re.fullmatch(r"UGT(\d[AB]\d+)", gene)
    if m: return re.compile(rf"UGT ?{m.group(1)}|\b{m.group(1)}\b", re.I)
    return None
nolab = []; mism = []
for r in edge:
    q = r["fda_label_quote"]
    if not q: nolab.append(r); continue
    t = token(r["enzyme_gene"])
    if t and not t.search(q): mism.append(r)
print("\nEDGES WITH LABEL QUOTE NOT NAMING THE ENZYME TOKEN:", len(mism))
for r in mism: print(" ", r["drug"], r["enzyme_gene"], r["role"], "|", q if False else r["fda_label_quote"][:300], "| NOTE:", r["curation_note"][:200])
print("\nEDGES WITH NO LABEL QUOTE:", len(nolab))
for r in nolab: print(" ", r["drug"], r["enzyme_gene"], r["role"], "| src:", r["sources"], "| EMA:", r["ema_quote"][:200], "| NOTE:", r["curation_note"][:250])
