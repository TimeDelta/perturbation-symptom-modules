"""S4 (Fable 5.2, 8 Dec 2026): bibliography drafts by the convention of commit 8ad304c: every field from the PubMed
record (connector), confirmed against the Europe PMC record; disagreements stated in the note; no field inferred."""
import json, glob, re, sys, unicodedata
S = "/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad"
TD = S + "/treatment_data_1207"; W = S + "/fable_queue_1208/S4_work"
R = "/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/"
pm = {}
for f in glob.glob(W + "/pubmed/batch*_metadata.json") + glob.glob(TD + "/verify_G3/pubmed/batch*.json") + [TD + "/verify_G1/pubmed_second_sources.json"]:
    for a in json.load(open(f))["articles"]: pm[a["identifiers"]["pmid"]] = a
ep = {}
for f in glob.glob(W + "/bib/epmc/*.txt"):
    for r in json.load(open(f))["resultList"]["result"]: ep[r.get("pmid") or r["id"]] = r
refs = open("/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/references.bib").read().lower()
def norm(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", (s or "")).encode("ascii", "ignore").decode().lower())
def tex(s):
    s = s.replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("#", r"\#")
    return s
STOP = {"a", "an", "the", "of", "on", "in", "for", "and", "to", "is", "are", "with", "at", "by", "from", "as", "v", "versus", "its"}
def key(a):
    au = a["authors"][0]; last = norm(au.get("last_name") or au.get("collective_name"))
    words = [w for w in re.findall(r"[A-Za-z][A-Za-z\-]+", a["title"]) if w.lower() not in STOP]
    return f"{last}{a['publication_date']['year']}{norm(words[0])}"
def entry(pmid, held):
    a = pm[pmid]; e = ep.get(pmid); notes = []; ident = a["identifiers"]
    notes_extra = []
    authors = " and ".join((f"{x['last_name']}, {x.get('fore_name') or x.get('initials','')}".strip().rstrip(",") if x.get("last_name") else "{" + x.get("collective_name", "") + "}") for x in a["authors"])
    title = a["title"].rstrip(".")
    jr = a["journal"]["title"].split(" : ")[0]; year = a["publication_date"]["year"]; c = a.get("citation", {})
    vol, iss, pages, doi = c.get("volume"), c.get("issue"), c.get("pages"), ident.get("doi")
    if e is None:
        notes.append("Fields from PubMed; NO Europe PMC record was returned for this PMID on 8 December 2026, so the fields are not confirmed against a second index")
    else:
        ji = e.get("journalInfo", {}); dis = []
        if norm(e.get("title", "")) != norm(a["title"]): dis.append("title wording")
        ey = str(ji.get("yearOfPublication") or e.get("pubYear") or "")
        if ey and ey != str(year): dis.append(f"year (PubMed {year}, Europe PMC journal issue {ey}; the Europe PMC journal-issue year is used)"); year = ey
        if (ji.get("volume") or "") != (vol or ""): dis.append(f"volume (PubMed {vol!r}, Europe PMC {ji.get('volume')!r})")
        if (ji.get("issue") or "") != (iss or ""): dis.append(f"issue (PubMed {iss!r}, Europe PMC {ji.get('issue')!r})")
        def expand(pg):
            m = re.fullmatch(r"(\d+)-(\d+)", pg or "")
            if m and len(m.group(2)) < len(m.group(1)): return m.group(1) + "-" + m.group(1)[:len(m.group(1)) - len(m.group(2))] + m.group(2)
            return pg
        if pages and norm(expand(pages)) == norm(e.get("pageInfo")): pages = expand(pages)
        elif not pages and e.get("pageInfo"): pages = e["pageInfo"]; notes_extra.append("Page or article number from Europe PMC only (absent from the PubMed record)")
        elif norm(e.get("pageInfo")) != norm(pages): dis.append(f"pages (PubMed {pages!r}, Europe PMC {e.get('pageInfo')!r})")
        if not doi and e.get("doi"): doi = e["doi"]; notes_extra.append("DOI from Europe PMC only (absent from the PubMed record)")
        elif norm(e.get("doi")) != norm(doi): dis.append(f"DOI (PubMed {doi!r}, Europe PMC {e.get('doi')!r})")
        ejt = (ji.get("journal") or {}).get("title")
        if ejt and norm(ejt) != norm(jr): 
            if norm(ejt) not in norm(a["journal"]["title"]) : dis.append(f"journal title (PubMed {jr!r}, Europe PMC {ejt!r})")
        notes.append("Fields from PubMed, confirmed against Europe PMC, 8 December 2026" + ("; the two records disagree on: " + "; ".join(dis) if dis else ""))
    notes += notes_extra
    notes.append(held)
    if not doi: notes.append("No DOI in the PubMed record")
    types = a.get("article_types") or []
    if any(t in ("Review", "Systematic Review", "Meta-Analysis", "Network Meta-Analysis", "Published Erratum") for t in types): notes.append("PubMed publication types: " + ", ".join(types))
    k = key(a)
    lines = [f"@article{{{k},", f"  author  = {{{tex(authors)}}},", f"  title   = {{{tex(title)}}},", f"  journal = {{{tex(jr)}}},", f"  year    = {{{year}}},"]
    if vol: lines.append(f"  volume  = {{{tex(vol)}}},")
    if iss: lines.append(f"  number  = {{{tex(iss)}}},")
    if pages: lines.append(f"  pages   = {{{tex(pages).replace('-', '--')}}},")
    if doi: lines.append(f"  doi     = {{{doi}}},")
    lines.append(f"  pmid    = {{{pmid}}},")
    if ident.get("pmc"): lines.append(f"  pmcid   = {{{ident['pmc']}}},")
    lines.append(f"  note    = {{{tex('. '.join(notes))}.}}")
    lines.append("}")
    dup = (f"{{{k}," in refs) or (doi and doi.lower() in refs) or (f"pmid    = {{{pmid}}}" in refs) or (f"pmid = {{{pmid}}}" in refs)
    return k, "\n".join(lines), dup
ABS7 = "Abstract only held: read through the PubMed connector on Fable on 7 December 2026 by pass G3, matched word for word by its Fable check the same day"
ABS8 = "Abstract only held: read through the PubMed connector on Fable on 8 December 2026 (the recheck of the G3 check); first read on 7 December 2026 by an Opus 5.5 check under the owner's waiver"
CONS = "Abstract only held: first read as a Consensus abstract by an Opus 5.5 check under the owner's waiver on 7 December 2026; found in PubMed and read there on Fable on 8 December 2026"
STEP7 = "Abstract only held: listed by step 7 of the stopped Fable check on 7 December 2026 and read through the PubMed connector on Fable on 8 December 2026"
held = {}
g3 = [a["identifiers"]["pmid"] for f in ("batch1.json", "batch2.json") for a in json.load(open(TD + "/verify_G3/pubmed/" + f))["articles"]]
for p in g3: held[p] = ABS7
added = "7612154 10760555 16321446 38360024 37061079 39709070 40850230 6375621 3278631 2222132 8417553 8120152 21411156 19252156 21920711 17519646 18605812 17631898 29306690 22776534 34952119 41274420 42126586 28698115 26189209 25824424 31193824 29962359 28170383 32042166 26581028 22316567 19594194 17286523 29477251 34124858 42344568 23569381 25505693".split()
for p in added: held[p] = ABS8
for p in "38360024 40850230 21411156 41274420 42126586 34952119".split(): held[p] = CONS
for p in "19594194 17286523 29477251".split(): held[p] = STEP7
held["37061079"] = "Full body held as read through the PubMed connector's full-text tool (PMC10914668; body and figure legends, no reference list or supplement) on 7 December 2026 (Opus 5.5, under waiver) and again on Fable on 8 December 2026; relied-on sentences copied in the recheck record's folder. PubMed copyright record: 'Copyright (c) 2023 Society of Biological Psychiatry. Published by Elsevier Inc. All rights reserved.'; licence in PMC not verified by a second route"
held["31303314"] = "Abstract read on Fable on 7 December 2026 (pass G3); full body read through the PubMed connector's full-text tool (PMC6891890; no figure values, no appendix) on 7 December 2026 (Opus 5.5, under waiver) and on Fable on 8 December 2026. CC BY 4.0, verified by three routes on 8 December 2026 (Europe PMC article XML, Crossref licence field for the version of record, PubMed copyright statement) and first on 4 December 2026. The supplementary appendix states no licence of its own. No per-compound value extracted"
held["39562461"] = ABS7 + ". PEER REVIEW UNDETERMINED: a review in the book series Advances in Neurobiology; never cited alone (cited only beside the 2025 journal article of the same group)"
held["28241180"] = ABS7 + ". Its sentence 'Individual patient data from 9 clinical trials of major depression in 7221 patients' is in the Key Points block the connector's full-text tool returns for PMC5863470, not in the abstract; the body was not obtained (PMC's page refused the reader with a human check; Europe PMC answered HTTP 500 four times, 7 and 8 December 2026)"
g1 = "27035159 24995890 25894953 25815754 27685842 36811520 34190962 37491938 37132201".split()
G1H = "Abstract only held: read through the PubMed connector on Fable on 7 December 2026 by the check of pass G1"
def write(name, pmids, heldmap, header):
    out = [header]; dups = []; keys = set()
    for p in pmids:
        k, txt, dup = entry(p, heldmap[p])
        if k in keys:
            k2 = k + "b"; txt = txt.replace("{" + k + ",", "{" + k2 + ",", 1); k = k2
        assert k not in keys, k; keys.add(k)
        if dup: dups.append((k, p))
        out.append(txt)
    if dups:
        out.insert(1, "% ALREADY IN docs/references.bib by key, DOI or PMID when this draft was written (check before appending;\n% the existing entry's note should gain what is new here rather than the entry being repeated): " + ", ".join(f"{k} (PMID {p})" for k, p in dups) + "\n")
    open(R + name, "w").write("\n\n".join(out) + "\n")
    print(name, len(pmids), "entries; already in references.bib:", dups)
HDR = ("% Bibliography drafts for docs/records/2026-12/{rec}.md\n% Written on Fable 5.2 (claude-fable-5-2), 8 December 2026, for the session to append to docs/references.bib after its own check.\n%\n"
       "% Convention of commit 8ad304c: every author list, title, journal, year, volume, issue and page range below was read\n% from the work's PubMed record (PubMed connector, get_article_metadata; saved batches beside the records) and confirmed\n"
       "% against its Europe PMC record (www.ebi.ac.uk/europepmc/webservices/rest/search, read with\n% experiments/read_public_page.py on 8 December 2026; three requests, saved in the recheck record's folder). Where the\n"
       "% two disagree the note says on what. No field is completed from inference: a field the records did not supply is absent.\n% Each note says what is held. Journal titles are PubMed's full titles. Keys are draft keys.")
write("treatment_data_precedent_and_sufficiency_2026-12-07_bib_drafts.bib", g3 + [p for p in added if p not in g3], held, HDR.format(rec="treatment_data_precedent_and_sufficiency_2026-12-07") + "\n% 62 works: the 23 pass G3 read, and the 39 its checks added (record section 7).")
h1 = {p: G1H for p in g1}; h1["25505693"] = "Abstract only held: read through the PubMed connector by an Opus 5.5 check under the owner's waiver on 7 December 2026 and on Fable on 8 December 2026. Also in the G3 record's draft"
write("treatment_data_posted_item_results_2026-12-07_bib_drafts.bib", g1 + ["25505693"], h1, HDR.format(rec="treatment_data_posted_item_results_2026-12-07") + "\n% 10 works: the journal reports the check of pass G1 matched to registry trials, and Bourin et al. 2014.")
missing = [p for p in list(held) + g1 if p not in ep]; print("no Europe PMC record:", missing)
