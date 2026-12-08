"""Draft BibTeX entries from the saved Europe PMC core records (P2 pass, 8 Dec 2026). Fields are Europe PMC's; the note
says whether the PubMed record was also read (the convention of commit 8ad304c needs both).
Usage: python draft_bib.py <pages/europepmc dir> <pmid>=<key>=<pubmed read yes|no>=<note text> ..."""
import glob, json, sys
recs = {}
for f in glob.glob(sys.argv[1] + "/*.txt"):
    try:
        for r in json.load(open(f))["resultList"]["result"]:
            recs[r["pmid"]] = r
    except Exception:
        pass
for spec in sys.argv[2:]:
    pmid, key, pubmed, note = spec.split("=", 3)
    r = recs[pmid]; j = r.get("journalInfo", {})
    authors = " and ".join(f"{a.get('lastName','')}, {a.get('firstName', a.get('initials',''))}" for a in r["authorList"]["author"])
    conf = ("Fields read from the PubMed record (PubMed connector, 8 December 2026) and confirmed against Europe PMC (read with experiments/read_public_page.py the same day)"
            if pubmed == "yes" else
            "DRAFT: fields are from the Europe PMC record alone (read with experiments/read_public_page.py, 8 December 2026); the PubMed record is still to be read before this entry is filed, as commit 8ad304c's convention requires")
    print(f"@article{{{key},\n  author  = {{{authors}}},\n  title   = {{{r['title'].rstrip('.')}}},\n  journal = {{{j.get('journal',{}).get('title','')}}},\n  year    = {{{j.get('yearOfPublication','')}}},\n  volume  = {{{j.get('volume','')}}},\n  number  = {{{j.get('issue','')}}},\n  pages   = {{{r.get('pageInfo','')}}},\n  doi     = {{{r.get('doi','')}}},\n  pmid    = {{{pmid}}}," + (f"\n  pmcid   = {{{r['pmcid']}}}," if r.get("pmcid") else "") + f"\n  note    = {{{conf}. {note} Europe PMC licence field: {r.get('license') or 'none given'}; isOpenAccess {r.get('isOpenAccess')}}}\n}}\n")
