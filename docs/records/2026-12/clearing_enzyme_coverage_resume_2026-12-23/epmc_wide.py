"""Wider literature sweep of the resumed pass (23 December 2026), for section 12.2 item 6 (d) of the 8 December record.

For each medication it asks Europe PMC's REST service two or three questions, wider than the one query of
`epmc_unsourced_sweep.py` (title AND enzyme AND experimental system, five kept):
  A  the name in the title, an enzyme word in the abstract, no experimental-system condition, 25 kept by relevance;
  B  the name in the abstract (not only the title), a phrase of attribution in the abstract ("metabolized by",
     "catalyzed by", "substrate of", "mediated by", "responsible for"), an enzyme word, 25 kept;
  C  (only where given) free extra queries, for example a gene symbol with the medication.
Pace: one request a second through `fetch.py` (the reader, robots file first; 429, 500 and 503 retried after a wait).
It writes a digest, `epmc_wide_digest.txt`, of the abstract sentences that name both an enzyme token and the
medication (or, flagged with "~", an enzyme token only), for the pass to read and judge. It decides nothing.

Run from the checkout root: PYTHONPATH=. python <this file> [medication ...]
"""
import json, re, sys, time, urllib.parse
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from fetch import fetch

NAMES = {"benztropine": ["benztropine", "benzatropine"], "dothiepin": ["dothiepin", "dosulepin"],
         "hydroxybutyrate": ["gamma-hydroxybutyrate", "gamma-hydroxybutyric acid", "sodium oxybate", "4-hydroxybutyrate"],
         "scopolamine": ["scopolamine", "hyoscine"], "thiothixene": ["thiothixene", "tiotixene"],
         "methsuximide": ["methsuximide", "mesuximide"], "trihexyphenidyl": ["trihexyphenidyl", "benzhexol"],
         "thiopental": ["thiopental", "thiopentone"], "secobarbital": ["secobarbital", "quinalbarbitone"],
         "methohexital": ["methohexital", "methohexitone"], "procaine": ["procaine"], "apomorphine": ["apomorphine"]}
MEDS = """articaine etomidate hydroxybutyrate naratriptan oxcarbazepine oxymorphone phenelzine pyridostigmine remifentanil
rivastigmine lasmiditan scopolamine benztropine butorphanol chlordiazepoxide disulfiram droperidol dyclonine fluphenazine
flurazepam hydroxyzine isocarboxazid mepivacaine meprobamate methohexital methsuximide molindone neostigmine pentazocine
primidone procaine prochlorperazine thiothixene tranylcypromine trihexyphenidyl benperidol betahistine bromazepam dothiepin
ethotoin methysergide moclobemide pergolide procyclidine secobarbital sulpiride thiopental""".split()
ENZW = ["CYP*", '"P450"', '"P-450"', "UGT*", '"glucuronosyltransferase"', '"carboxylesterase"', '"carboxylesterases"',
        '"cholinesterase"', '"butyrylcholinesterase"', '"pseudocholinesterase"', '"paraoxonase"', '"esterase"',
        '"reductase"', '"dehydrogenase"', '"transhydrogenase"', '"monoamine oxidase"', '"aldehyde oxidase"',
        '"flavin-containing monooxygenase"', "FMO*", '"sulfotransferase"', "SULT*", '"N-acetyltransferase"',
        '"hydrolase"', '"amidase"']
ENZ = "(" + " OR ".join("ABSTRACT:" + w for w in ENZW) + ")"
ATTR = '(ABSTRACT:"metabolized by" OR ABSTRACT:"metabolised by" OR ABSTRACT:"catalyzed by" OR ABSTRACT:"catalysed by" OR ' \
       'ABSTRACT:"substrate of" OR ABSTRACT:"substrate for" OR ABSTRACT:"mediated by" OR ABSTRACT:"responsible for" OR ' \
       'ABSTRACT:"hydrolyzed by" OR ABSTRACT:"hydrolysed by")'
EXTRA = {"hydroxybutyrate": ['(ABSTRACT:"ADHFE1" OR ABSTRACT:"hydroxyacid-oxoacid transhydrogenase")',
                             '(ABSTRACT:"GHB dehydrogenase" OR (ABSTRACT:"AKR1A1" AND ABSTRACT:"hydroxybutyrate") OR ABSTRACT:"succinic semialdehyde reductase")',
                             '(ABSTRACT:"gamma-hydroxybutyrate" AND ABSTRACT:"aldehyde reductase" AND ABSTRACT:"human")']}
TOK = re.compile(r"CYP ?\d[A-Z]\d*|P-?450 ?\d[A-Z]\d*|P450 ?II?I?[A-E]\d*|UGT ?\d[AB]\d+|CES-?\d|hCE-?\d|carboxylesterase|"
                 r"cholinesterase|paraoxonase|PON\d|AKR\d[A-Z]\d+|aldo-keto|aldehyde reductase|carbonyl reductase|CBR\d|"
                 r"aldehyde oxidase|AOX1|monoamine oxidase|MAO-?[AB]|FMO\d?|flavin-containing|SULT\d[A-Z]\d+|sulfotransferase|"
                 r"NAT[12]\b|dehydrogenase|transhydrogenase|ADHFE1|HOT\b|esterase|amidase|hydrolase|isoenzyme|isozyme|isoform", re.I)
OUT = HERE / "epmc_wide_digest.txt"


def run(drug, tag, q, out, size=25):
    address = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(q) +
               "&resultType=core&format=json&pageSize=%d" % size)
    rec = fetch(address)
    head = f"### {drug} | {tag} | read {rec.get('read')} status {rec.get('status_code')} | saved {Path(rec['saved_as']).name if rec.get('saved_as') else None}"
    out.write(head + "\n")
    if not rec.get("read"):
        print(head, rec.get("reason"), flush=True); return
    data = json.loads(Path(rec["saved_as"]).read_text())
    res = data.get("resultList", {}).get("result", [])
    out.write(f"  hitCount {data.get('hitCount')} kept {len(res)}\n")
    print(head, "hits", data.get("hitCount"), flush=True)
    names = [n.lower() for n in NAMES.get(drug, [drug])] + (["ghb"] if drug == "hydroxybutyrate" else [])
    for r in res:
        ab = re.sub(r"<[^>]+>", " ", r.get("abstractText") or "")
        lines = []
        for s in re.split(r"(?<=[.!?])\s+", ab):
            if TOK.search(s):
                both = any(n in s.lower() for n in names)
                lines.append(("      - " if both else "      ~ ") + s.strip()[:420])
        if lines:
            j = r.get("journalInfo", {})
            out.write(f"  PMID {r.get('pmid')} | PMCID {r.get('pmcid')} | DOI {r.get('doi')} | {(r.get('authorString') or '')[:60]} | "
                      f"{r.get('title')} | {j.get('journal', {}).get('isoabbreviation')} {j.get('yearOfPublication')} | "
                      f"{(r.get('pubTypeList') or {}).get('pubType')}\n")
            out.write("\n".join(lines[:6]) + "\n")
    out.flush()


def main():
    only = sys.argv[1:]
    done = set(re.findall(r"^### (\S+) \| B \| read True", OUT.read_text(), flags=re.M)) if OUT.exists() else set()
    with OUT.open("a") as out:
        for drug in (only or MEDS):
            if drug in done and not only:
                continue
            ns = NAMES.get(drug, [drug])
            title = "(" + " OR ".join(f'TITLE:"{n}"' for n in ns) + ")"
            abst = "(" + " OR ".join(f'ABSTRACT:"{n}"' for n in ns) + ")"
            for i, q in enumerate(EXTRA.get(drug, [])):
                run(drug, f"C{i+1}", q + " AND SRC:MED", out); time.sleep(1)
            run(drug, "A", f"{title} AND {ENZ} AND SRC:MED", out); time.sleep(1)
            run(drug, "B", f"{abst} AND {ATTR} AND {ENZ} AND SRC:MED", out); time.sleep(1)


if __name__ == "__main__":
    main()
