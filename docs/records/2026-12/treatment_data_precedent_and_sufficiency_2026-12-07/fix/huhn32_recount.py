import re, sys, csv, collections
xml, cad = sys.argv[1], sys.argv[2]
t = re.sub(r"<[^>]+>", "", open(xml, encoding="utf-8", errors="replace").read())
# the paper's own sentence listing the compounds it included
for m in re.finditer(r"thiot?h?ixene", t):
    print("CONTEXT:", repr(t[max(0, m.start()-700):m.end()+300])); print()
names = ["amisulpride","aripiprazole","asenapine","brexpiprazole","cariprazine","chlorpromazine","clopenthixol",
 "clozapine","flupentixol","fluphenazine","haloperidol","iloperidone","levomepromazine","loxapine","lurasidone",
 "molindone","olanzapine","paliperidone","penfluridol","perazine","perphenazine","pimozide","quetiapine",
 "risperidone","sertindole","sulpiride","thioridazine","thiotixene","trifluoperazine","ziprasidone","zotepine",
 "zuclopenthixol"]
print(len(names), "names; each in the article text:", [(n, n in t.lower()) for n in names if n not in t.lower()] or "all present")
rows = collections.defaultdict(list)
for r in csv.DictReader(open(cad, encoding="utf-8")):
    rows[r["drug"].strip().lower()].append(r)
alias = {"thiotixene": "thiothixene"}
listed = admitted = alt = 0
for n in names:
    rs = rows.get(n, [])
    a = rows.get(alias.get(n, "\0"), [])
    if rs: listed += 1
    elif a: alt += 1
    use = rs or a
    if use and any(r["already_admitted"] == "True" for r in use): admitted += 1
    print(f"{n:16s}", "ABSENT" if not use else "; ".join(f'{r["perturbation_id"]} {r["drug"]} already_admitted={r["already_admitted"]} verdict={r["verdict"]}' for r in use))
print("listed under the paper's spelling:", listed, "| under another spelling:", alt, "| with a row already_admitted True:", admitted)
# near-spellings of the absent ones
for n in names:
    if n not in rows and alias.get(n) not in rows:
        print("absent:", n, "near:", [k for k in rows if k[:6] == n[:6] or n[:7] in k])
