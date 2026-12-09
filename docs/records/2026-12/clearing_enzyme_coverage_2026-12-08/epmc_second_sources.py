"""P5 pass tool (round 2): look for a second, independent source (a peer-reviewed paper) for the main rows that rest on one
source. One Europe PMC REST query per medication (through the project's reader: robots read first, paced, 429/500/503 and
timeouts retried after a wait), the responses saved under pages/, and a digest of the abstract sentences that name the enzyme
written to second_source_digest.txt for the pass to read. The pass, not this script, decides what a paper supports.
Run with PYTHONPATH=. from the worktree root."""
import json, re, sys, time, urllib.parse
from pathlib import Path
from experiments.read_public_page import PublicPageReader
HERE = Path(__file__).parent
Q = {  # medication: (title word, [enzyme words as they appear in abstracts])
 "agomelatine": ("agomelatine", ["CYP1A2"]), "alfentanil": ("alfentanil", ["CYP3A4", "P450 3A4"]), "almotriptan": ("almotriptan", ["monoamine oxidase", "MAO-A"]),
 "bromocriptine": ("bromocriptine", ["CYP3A4", "CYP3A"]), "carbamazepine": ("carbamazepine", ["CYP3A4"]), "cenobamate": ("cenobamate", ["UGT2B7"]),
 "cevimeline": ("cevimeline", ["CYP3A4", "CYP2D6"]), "chloroprocaine": ("chloroprocaine", ["cholinesterase"]), "citalopram": ("citalopram", ["CYP3A4"]),
 "clobazam": ("clobazam", ["CYP3A4"]), "cocaine": ("cocaine", ["butyrylcholinesterase", "carboxylesterase"]), "deprenyl": ("selegiline", ["CYP2B6"]),
 "diazepam": ("diazepam", ["CYP3A4"]), "donepezil": ("donepezil", ["CYP2D6", "CYP3A4"]), "estazolam": ("estazolam", ["CYP3A4"]),
 "fluoxetine": ("fluoxetine", ["CYP2D6"]), "frovatriptan": ("frovatriptan", ["CYP1A2"]), "galantamine": ("galantamine", ["CYP3A4"]),
 "iloperidone": ("iloperidone", ["CYP3A4"]), "istradefylline": ("istradefylline", ["CYP1A1", "CYP3A4"]), "ketamine": ("ketamine", ["CYP2B6"]),
 "lorazepam": ("lorazepam", ["UGT2B15"]), "meperidine": ("meperidine", ["CYP2B6"]), "mephenytoin": ("mephenytoin", ["CYP2C19"]),
 "methadone": ("methadone", ["CYP2B6"]), "methylphenidate": ("methylphenidate", ["CES1", "carboxylesterase"]), "morphine": ("morphine", ["UGT2B7"]),
 "nalmefene": ("nalmefene", ["UGT2B7", "glucuronosyltransferase"]), "oxycodone": ("oxycodone", ["CYP3A4"]), "pimavanserin": ("pimavanserin", ["CYP3A4"]),
 "riluzole": ("riluzole", ["CYP1A2"]), "rizatriptan": ("rizatriptan", ["monoamine oxidase"]), "ropinirole": ("ropinirole", ["CYP1A2"]),
 "ropivacaine": ("ropivacaine", ["CYP1A2", "P450 1A2", "P4501A2"]), "sumatriptan": ("sumatriptan", ["monoamine oxidase"]), "suvorexant": ("suvorexant", ["CYP3A"]),
 "tetrabenazine": ("tetrabenazine", ["carbonyl reductase"]), "tetracaine": ("tetracaine", ["cholinesterase"]), "tiagabine": ("tiagabine", ["CYP3A"]),
 "trazodone": ("trazodone", ["CYP3A4"]), "ubrogepant": ("ubrogepant", ["CYP3A4"]), "venlafaxine": ("venlafaxine", ["CYP3A4"]),
 "vilazodone": ("vilazodone", ["CYP3A4"]), "ziprasidone": ("ziprasidone", ["aldehyde oxidase"]), "zonisamide": ("zonisamide", ["CYP3A"]),
 "levodopa": ("levodopa", ["aromatic L-amino acid decarboxylase"]), "lamotrigine": ("lamotrigine", ["UGT1A4"]), "valproate": ("valproic acid", ["UGT1A6"]),
 "pimozide": ("pimozide", ["CYP3A"]), "quetiapine": ("quetiapine", ["CYP3A4"]),
}
only = set(sys.argv[1:])
reader = PublicPageReader(HERE / "pages")
out = (HERE / "second_source_digest.txt").open("a")
for drug, (title, enz) in Q.items():
    if only and drug not in only: continue
    q = f'TITLE:"{title}" AND (' + " OR ".join(f'ABSTRACT:"{e}"' for e in enz) + ") AND SRC:MED"
    address = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(q) + "&resultType=core&format=json&pageSize=6&sort=" + urllib.parse.quote("CITED desc")
    rec = None
    for attempt in range(4):
        rec = reader.read(address); rec.pop("text", None)
        if rec.get("read"): break
        if rec.get("status_code") in (429, 500, 503) or "timed out" in str(rec.get("reason", "")).lower() or rec.get("status_code") is None:
            time.sleep(15 * (attempt + 1)); continue
        break
    head = f"### {drug} | query: {q} | read {rec.get('read')} status {rec.get('status_code')} reason {rec.get('reason')} | saved {Path(rec['saved_as']).name if rec.get('saved_as') else None}"
    print(head, flush=True); out.write(head + "\n")
    if not rec.get("read"): continue
    data = json.loads(Path(rec["saved_as"]).read_text())
    out.write(f"  hitCount {data.get('hitCount')}\n")
    tok = re.compile("|".join(re.escape(e) for e in enz) + r"|CYP ?\d[A-Z]\d+|UGT ?\d[AB]\d+", re.I)
    for r in data.get("resultList", {}).get("result", []):
        j = r.get("journalInfo", {})
        out.write(f"  PMID {r.get('pmid')} | PMCID {r.get('pmcid')} | DOI {r.get('doi')} | {r.get('authorString','')[:90]} | {r.get('title')} | {j.get('journal',{}).get('isoabbreviation')} {j.get('yearOfPublication')};{j.get('volume')}({j.get('issue')}):{r.get('pageInfo')} | types {r.get('pubTypeList',{}).get('pubType')} | cited {r.get('citedByCount')}\n")
        ab = re.sub(r"<[^>]+>", " ", r.get("abstractText") or "")
        for s in re.split(r"(?<=[.!?])\s+", ab):
            if tok.search(s): out.write("      - " + s.strip()[:420] + "\n")
    out.flush()
