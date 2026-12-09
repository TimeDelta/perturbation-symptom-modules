"""P5 pass tool (round 2): a literature look for the medications that round 1 left without a named clearing enzyme (label
silent, no label, or an enzyme family named without a member). One Europe PMC REST query per medication through the project's
reader (robots read first, paced; 429/500/503 and timeouts retried after a wait); responses saved under pages/; a digest of
the abstract sentences naming an enzyme written to unsourced_sweep_digest.txt for the pass to read and judge.
Run with PYTHONPATH=. from the worktree root."""
import json, re, sys, time, urllib.parse
from pathlib import Path
from experiments.read_public_page import PublicPageReader
HERE = Path(__file__).parent
NAMES = {"benztropine": ["benztropine", "benzatropine"], "dothiepin": ["dothiepin", "dosulepin"], "propoxyphene": ["propoxyphene", "dextropropoxyphene"],
         "retigabine": ["retigabine", "ezogabine"], "lidocaine": ["lidocaine", "lignocaine"], "meperidine": ["meperidine", "pethidine"]}
MEDS = """lidocaine nicotine temazepam zopiclone moclobemide bupivacaine flunitrazepam maprotiline reboxetine diphenhydramine hydroxyzine clonidine
disulfiram eslicarbazepine entacapone naltrexone oxcarbazepine primidone promazine fluphenazine prochlorperazine hydromorphone oxymorphone
sulpiride methohexital bromazepam benperidol benztropine betahistine butorphanol chlordiazepoxide dihydrocodeine dothiepin droperidol dyclonine
ethotoin etomidate felbamate flurazepam isocarboxazid lasmiditan mepivacaine meprobamate methsuximide methysergide molindone nalbuphine
naratriptan neostigmine pentazocine pentobarbital pergolide phenelzine pilocarpine prilocaine procaine procyclidine propoxyphene pyridostigmine
quazepam remifentanil retigabine rufinamide scopolamine secobarbital thiopental thiothixene tranylcypromine trifluoperazine trihexyphenidyl
trimethadione articaine apomorphine tapentadol cabergoline""".split()
ENZ = '(ABSTRACT:CYP* OR ABSTRACT:"P450" OR ABSTRACT:UGT* OR ABSTRACT:"glucuronosyltransferase" OR ABSTRACT:"carboxylesterase" OR ABSTRACT:"cholinesterase" OR ABSTRACT:"reductase" OR ABSTRACT:"monoamine oxidase" OR ABSTRACT:"aldehyde oxidase")'
SYS = '(ABSTRACT:"microsomes" OR ABSTRACT:"recombinant" OR ABSTRACT:"expressed" OR ABSTRACT:"isoform" OR ABSTRACT:"isoforms" OR ABSTRACT:"isozyme" OR ABSTRACT:"isoenzyme" OR ABSTRACT:"isoenzymes" OR ABSTRACT:"genotype")'
TOK = re.compile(r"CYP ?\d[A-Z]\d*|P-?450 ?\d[A-Z]\d*|P450 ?II?I?[A-E]\d*|UGT ?\d[AB]\d+|CES-?\d|carboxylesterase|cholinesterase|AKR\d[A-Z]\d+|aldo-keto|carbonyl reductase|aldehyde oxidase|monoamine oxidase|MAO-?[AB]|\b[1-3][A-E]\d{1,2}\b", re.I)
only = set(sys.argv[1:]); done = set()
OUT = HERE / "unsourced_sweep_digest.txt"
if OUT.exists(): done = set(re.findall(r"^### (\S+) \|.*read True", OUT.read_text(), flags=re.M))
reader = PublicPageReader(HERE / "pages")
out = OUT.open("a")
for drug in MEDS:
    if (only and drug not in only) or drug in done: continue
    title = "(" + " OR ".join(f'TITLE:"{n}"' for n in NAMES.get(drug, [drug])) + ")"
    q = f"{title} AND {ENZ} AND {SYS} AND SRC:MED"
    address = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(q) + "&resultType=core&format=json&pageSize=5&sort=" + urllib.parse.quote("CITED desc")
    rec = None
    for attempt in range(4):
        rec = reader.read(address); rec.pop("text", None)
        if rec.get("read"): break
        if rec.get("status_code") in (429, 500, 503, None) or "timed out" in str(rec.get("reason", "")).lower():
            time.sleep(15 * (attempt + 1)); continue
        break
    head = f"### {drug} | read {rec.get('read')} status {rec.get('status_code')} reason {rec.get('reason')} | saved {Path(rec['saved_as']).name if rec.get('saved_as') else None}"
    print(head, flush=True); out.write(head + "\n")
    if not rec.get("read"): continue
    data = json.loads(Path(rec["saved_as"]).read_text())
    out.write(f"  hitCount {data.get('hitCount')}\n")
    for r in data.get("resultList", {}).get("result", []):
        j = r.get("journalInfo", {})
        out.write(f"  PMID {r.get('pmid')} | PMCID {r.get('pmcid')} | DOI {r.get('doi')} | {r.get('authorString','')[:70]} | {r.get('title')} | {j.get('journal',{}).get('isoabbreviation')} {j.get('yearOfPublication')};{j.get('volume')}({j.get('issue')}):{r.get('pageInfo')} | types {r.get('pubTypeList',{}).get('pubType')} | cited {r.get('citedByCount')}\n")
        ab = re.sub(r"<[^>]+>", " ", r.get("abstractText") or "")
        n = 0
        for s in re.split(r"(?<=[.!?])\s+", ab):
            if TOK.search(s) and n < 5: out.write("      - " + s.strip()[:380] + "\n"); n += 1
    out.flush()
