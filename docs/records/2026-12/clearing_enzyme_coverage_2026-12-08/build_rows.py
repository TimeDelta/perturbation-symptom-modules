"""P5 pass tool: assemble proposed_clears_rows.csv from the pass's curation files (curation_batch*.txt, read and written by the
pass on Fable) and attach to each row, by script, its quotations and second sources:
  - the FDA label sentence the row's regex locates (label_and_chembl_extract.jsonl, then label_retry_extract.jsonl), with set id and date;
  - EMA product-information sentences naming the enzyme (ema_extract.jsonl);
  - ChEMBL metabolism rows naming the enzyme, split into literature-referenced and label-referenced;
  - FDA's examples table of clinical substrates; CPIC's pair; the committed FDA pharmacogenetic row.
Round 2 (8 Dec 2026) added curation_batch8.txt (new rows) and second_sources_round2.txt (second sources appended to existing rows).
Round 4 (8 Dec 2026) added curation_batch9.txt and the column n_literature_papers: n_sources counts KINDS of source (label, EMA, ChEMBL,
primary literature, ...), so two independent papers count once there; n_literature_papers counts the distinct PMIDs on the row.
Round 6 (8 Dec 2026) added curation_batch10.txt, written by add_rows_round6.py from curation_batch10_spec.txt. Round 8 (8 Dec 2026, Opus 5.5
under the owner's waiver) made the glob skip the *_spec.txt inputs: before that, the spec file matched curation_batch*.txt, was read
as if it were a curation file, and its lines overwrote the batch-10 rows of the same key.
Run from the worktree root: python docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/build_rows.py"""
import csv, glob, html, json, re
from pathlib import Path
HERE = Path(__file__).parent
ex = {json.loads(l)["drug"]: json.loads(l) for l in (HERE / "label_and_chembl_extract.jsonl").open()}
retry = {json.loads(l)["drug"]: json.loads(l) for l in (HERE / "label_retry_extract.jsonl").open()}
ema = {json.loads(l)["drug"]: json.loads(l) for l in (HERE / "ema_extract.jsonl").open()}
ALIAS = {"Lu": "vortioxetine", "deprenyl": "selegiline", "valproate": "valproic acid", "hydroxybutyrate": "sodium oxybate", "retigabine": "ezogabine", "dothiepin": "dosulepin"}
def token(gene):
    m = re.fullmatch(r"CYP(\d[A-Z]\d+)", gene)
    if m:
        fam = m.group(1)
        extra = r"|CYP ?3A\b|P450 ?3A\b|\b3A4\b|IIIA4" if fam == "3A4" else ""
        return re.compile(rf"CYP ?{fam}|P-?450 ?{fam}|\b{fam}\b|{fam[:2]}[0-9/]*/{fam[2:]}\b{extra}", re.I)
    m = re.fullmatch(r"UGT(\d[AB]\d+)", gene)
    if m: return re.compile(rf"UGT ?{m.group(1)}|\b{m.group(1)}\b", re.I)
    return {"MAOA": re.compile(r"MAO-?A|monoamine oxidase[- ]?A|'A' subtype|A isoenzyme", re.I), "NAT2": re.compile(r"NAT2|N-acetyltransferase", re.I),
            "BCHE": re.compile(r"pseudocholinesterase|butyrylcholinesterase|plasma cholinesterase", re.I), "CES1": re.compile(r"CES-?1|carboxylesterase", re.I),
            "CES2": re.compile(r"CES-?2|carboxylesterase-2", re.I), "AOX1": re.compile(r"aldehyde oxidase", re.I), "COMT": re.compile(r"COMT|catechol-O-methyl", re.I),
            "EPHX1": re.compile(r"epoxide hydrolase", re.I), "CBR1": re.compile(r"carbonyl reductase", re.I), "DDC": re.compile(r"decarboxylase", re.I),
            "SULT1A1": re.compile(r"SULT1A1", re.I)}.get(gene) or re.compile(re.escape(gene), re.I)
POS = re.compile(r"metaboli[sz]ed (\\w+ ){0,2}(by|via|through)|metabolism of \\w+ is|(mainly|primarily|is) mediated|mediated by|primarily responsible|responsible for|catalys|major enzyme|main (cytochrome|enzyme)|involved in|capable of|primarily by|mainly via|hydroxylated by|metabolising enzyme|play a role in the metabolism|methylated by", re.I)
NEG = re.compile(r"(drugs|products|substances|medicines|medicinal products|contraceptives) (that are |which are )?(primarily |mainly |known to be |may also be )?metaboli|substrates|may (reduce|increase) exposures|weakly induce|may induce|becomes the major metabolising enzyme for levodopa", re.I)
def ema_sentence(drug, gene):
    """The EMA sentence that says this enzyme metabolises this medication: it must name the enzyme, carry a statement of metabolism
    (POS) and not be a statement about other products or about induction (NEG). The matches were read by the pass after the build."""
    e = ema.get(drug)
    if not e or not e.get("sentences"): return None
    tok = token(gene); best = None
    for s in e["sentences"]:
        if len(s) > 400 or not tok.search(s) or not POS.search(s) or NEG.search(s): continue
        score = 3 * bool(re.search(r"primar|main|major|responsible", s, re.I)) + 1 - len(s) / 2000
        if best is None or score > best[0]: best = (score, s)
    return (best[1], e) if best else None
# CPIC, FDA examples table, FDA PGx committed rows
cpic = {}
for p in json.load(open(HERE / "pages/91d430837db351bc.txt")):
    cpic[(p["drugname"].lower(), p["genesymbol"])] = p
t = open(HERE / "pages/6cf01058160ead26.html").read()
fda_examples = {}
for r in re.findall(r"<tr.*?</tr>", t, flags=re.S):
    cells = [" ".join(html.unescape(re.sub(r"<[^>]+>", " ", c)).split()) for c in re.findall(r"<t[dh].*?</t[dh]>", r, flags=re.S)]
    if cells:
        for c in cells[1:]:
            if "substrate" in c: fda_examples.setdefault(re.sub(r" \d+$", "", cells[0]).lower(), []).append(c)
pgx = {}
for r in csv.DictReader(open("configs/drug_clearing_enzymes.csv")):
    pgx.setdefault((r["drug"], r["fda_table_gene"]), []).append(r)
ids = {r["drug"]: r["perturbation_id"] for r in csv.DictReader(open("configs/drug_administration_routes_v4.csv"))}
rows = {}
for f in sorted(f for f in glob.glob(str(HERE / "curation_batch*.txt")) if not f.endswith("_spec.txt")):
    for line in open(f):
        if line.startswith("#") or not line.strip(): continue
        line = line.rstrip("\n").rstrip()
        if line.endswith(" |"): line += " "
        parts = [p.strip() for p in line.split(" | ")]
        parts += [""] * (6 - len(parts))
        drug, gene, role, frac, rx, note = parts[:6]
        assert drug in ids, drug
        key = (drug, gene if not gene.startswith("(") else "(" )
        if key in rows and gene.startswith("("):
            old = rows[key]
            if old["role"] not in ("unknown",) and role == "unknown": continue
        if gene.startswith("(") and role == "unknown" and any(k[0] == drug and k[1] != "(" for k in rows): continue
        rows[key] = {"drug": drug, "gene": gene, "role": role, "frac": frac, "rx": rx, "note": note, "file": Path(f).name}
for k in [k for k, v in rows.items() if k[1] == "(" and v["role"] == "unknown" and any(j[0] == k[0] and j[1] != "(" for j in rows)]:
    del rows[k]
# Round 2 (8 Dec 2026): second sources found for rows already curated are kept in second_sources_round2.txt
# ("drug | gene | citation and what it says") and appended to the row's note, so the round-1 curation files stay as written.
SECOND = HERE / "second_sources_round2.txt"
if SECOND.exists():
    for line in SECOND.open():
        if line.startswith("#") or not line.strip(): continue
        drug, gene, text = [p.strip() for p in line.rstrip("\n").split(" | ", 2)]
        assert (drug, gene) in rows, (drug, gene)
        rows[(drug, gene)]["note"] = (rows[(drug, gene)]["note"] + "; " if rows[(drug, gene)]["note"] else "") + "round 2 second source: " + text
out = []
for (drug, _), r in sorted(rows.items(), key=lambda kv: (kv[0][0].lower(), kv[1]["gene"])):
    gene = r["gene"]; is_gene = not gene.startswith("(")
    name = ALIAS.get(drug, drug).lower()
    lab_quote = lab_set = lab_date = ""
    if r["rx"] != "-":
        for src in (ex.get(drug), retry.get(drug)):
            if not src or "label" not in src: continue
            sents = [s for _, s in src["label"]["enzyme_sentences"]] + [s for _, s in src["label"].get("pm_sentences", [])]
            hit = next((s for s in sents if re.search(r["rx"], s)), None)
            if hit:
                lab_quote, lab_set, lab_date = hit, src["label"]["set_id"], src["label"]["effective_time"]; break
        if not lab_quote: print("NO QUOTE FOUND:", drug, gene, r["rx"])
    ema_hit = ema_sentence(drug, gene) if is_gene else None
    ch_lit, ch_lab = set(), set()
    if is_gene and drug in ex:
        tok = token(gene)
        for m in ex[drug]["chembl"]["rows"]:
            if m["enzyme"] and (tok.search(m["enzyme"]) or (gene == "UGT1A3" and m["enzyme"] == "P35503")):
                for ref in m["refs"]:
                    (ch_lit if ref.split(":")[0] in ("PMID", "DOI") else ch_lab).add(ref)
    cp = cpic.get((name, gene)) if is_gene else None
    fe = [c for c in fda_examples.get(name, []) + fda_examples.get("r-" + name, []) + fda_examples.get("s-" + name, []) if is_gene and gene.startswith("CYP") and re.search(rf"\b{gene[3:]}\b|\b{gene[3:5]}\b", c)]
    pg = pgx.get((drug, gene), []) if is_gene else []
    # Round 8 (8 Dec 2026, Opus 5.5 under the waiver): the author pattern accepts accented letters, hyphenated surnames and
    # lower-case particles ("von Moltke", "Saiz-Rodríguez", "Wójcikowski"); before it took [A-Z][a-z]+ only and missed
    # such a citation, so a row resting on it alone counted no primary literature.
    NAME = r"(?:[a-z]+ )*[A-Z][^\W\d_]+(?:-[A-Z][^\W\d_]+)?"
    lit = "; ".join(re.findall(rf"{NAME}(?: and {NAME})?(?: et al\.)? \d{{4}}[^;]*?\(PMID \d+[^)]*\)", r["note"]))
    sources = []
    if lab_quote or (r["rx"] == "-" and re.search(r"stated in two other labels|same two labels|label read is a combination product's \(", r["note"])): sources.append("FDA label")
    elif ch_lab and not ch_lit and is_gene: sources.append("an earlier FDA label, through ChEMBL's citation of it (the sentence was not located in the label read)")
    if pg and any(p["gives_an_edge"] == "True" for p in pg) or (drug, gene) == ("Lu", "CYP2D6"): sources.append("FDA Table of Pharmacogenetic Associations (same agency as the label, a different document)")
    if ema_hit or "EMA " in r["note"] and "product information" in r["note"]: sources.append("EMA product information")
    if ch_lit: sources.append("ChEMBL (literature-referenced)")
    if lit: sources.append("primary literature")
    if fe: sources.append("FDA examples table (same agency as the label, a different document)")
    if cp and cp["cpiclevel"] in ("A", "A/B", "B"): sources.append(f"CPIC level {cp['cpiclevel']} (rests on the unopened ClinPGx policy)")
    indep = [s for s in sources]
    out.append({"perturbation_id": ids[drug], "drug": drug, "enzyme_gene": gene if is_gene else "", "enzyme_as_named": "" if is_gene else gene.strip("()"),
        "role": r["role"], "fraction_or_size": r["frac"], "gives_a_candidate_edge": str(is_gene and r["role"] in ("main", "contributing", "minor")),
        "n_sources": len(indep), "sources": "; ".join(indep) or "none read",
        "n_literature_papers": len(set(re.findall(r"PMID:? ?(\d{6,9})", r["note"])) | {x.split(":")[1] for x in ch_lit if x.startswith("PMID:")}),
        "fda_label_set_id": lab_set, "fda_label_effective_time": lab_date, "fda_label_quote": lab_quote,
        "ema_brand": ema_hit[1]["brand"] if ema_hit else "", "ema_quote": ema_hit[0] if ema_hit else "", "ema_address": ema_hit[1]["address"] if ema_hit else "",
        "chembl_literature_refs": "; ".join(sorted(ch_lit)), "chembl_label_refs": "; ".join(sorted(ch_lab)),
        "fda_examples_table": "; ".join(fe),
        "cpic_level": (cp or {}).get("cpiclevel", ""), "cpic_used_for_recommendation": (cp or {}).get("usedforrecommendation", ""), "cpic_pmids": ",".join((cp or {}).get("pmids") or []),
        "committed_fda_pgx_row": "; ".join(f"gives_an_edge {p['gives_an_edge']} ({p['fda_table_subgroup']})" for p in pg) or ("row on FDA's page, missing from the committed table" if (drug, gene) == ("Lu", "CYP2D6") else ""),
        "curation_note": r["note"], "curation_file": r["file"]})
with open(HERE / "proposed_clears_rows.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
covered = {o["drug"] for o in out}
missing = [d for d in ids if d not in covered]
print("rows", len(out), "medications with a row", len(covered), "without any row", len(missing), missing)
