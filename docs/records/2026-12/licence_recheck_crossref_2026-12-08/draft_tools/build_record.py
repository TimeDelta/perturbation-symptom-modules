"""Write the draft record section by section: python3 build_record.py <section> (head|table|collective|dis|nodoi|prop|unsettled)."""
import os, sys, json, re, collections
sys.path.insert(0, os.environ["LRD"] + "/draft_tools")
from model import *

OUT = f"{D}/licence_recheck_crossref_2026-12-08.md"
sec = sys.argv[1]


def esc(s, n=None):
    s = (s or "").replace("\n", " ").replace("|", "\\|").strip()
    s = re.sub(r"\s+", " ", s)
    if n and len(s) > n:
        cut = s[:n].rsplit(" ", 1)[0]
        s = cut + " ..."
    return s


def lines_txt(p):
    return ",".join(str(x) for x in p["lines"])


def sort_key(p):
    return (p["path"], p["lines"][0])


PS = sorted(P, key=sort_key)
for i, p in enumerate(PS, 1):
    p["n"] = i

ins = [p for p in P if IN_SCOPE(p)]
doif = [p for p in ins if p["members"] is None and p["dois"]]


def w(text, mode="a"):
    with open(OUT, mode, encoding="utf-8") as f:
        f.write(text)


if sec == "head":
    vc = collections.Counter(x["verdict"] for x in CRJ["dois"])
    pv = collections.Counter(CR[p["dois"][0]]["verdict"] for p in doif)
    ch = [p for p in P if new_state(p)[0] in ("verified", "partly")]
    chk = collections.Counter(p["kind_of_file"] for p in ch)
    other_sub = collections.Counter(new_state(p)[0] for p in P if new_state(p)[0] in ("am", "supp", "ident"))
    vd = [x for x in CRJ["dois"] if x["verdict"] == "verified_by_crossref"]
    vvor = sum(1 for x in vd if x["entry_used"]["content-version"] == "vor")
    fam = collections.Counter()
    for x in vd:
        n = name_url(x["entry_used"]["URL"])
        fam["CC" if n[0] == "CC" else n[1]] += 1
    mem = {m["doi"] for p in P if p["members"] for m in p["members"]}
    memv = collections.Counter((CR[d]["verdict"] if d in CR else "not fetched") for d in mem)
    nod_mem = sum(len(p.get("collective_nodoi_rows") or []) for p in P if p["members"])
    t = f"""# Crossref licence re-check of 8 December 2026 (draft record)

**Status: draft, written in scratch by an Opus pass on 8 December 2026; not committed.** It proposes text for other
files and changes none of them.

**What was re-checked.** Every place in the repository that states or implies that a published work's licence is
unverified, owed, held only as a text-and-data-mining entry or absent from Crossref, as five read-only sort passes of 8
December 2026 found them in the worktree `record-answers-1208` at commit `666599cc1b70ba21699546660dcc9b3ddf17af4d`:
{len(P)} places in {len({p['path'] for p in P})} files (the sort passes' returns: batch 1, 194; batch 2, 411; batch 3,
153 grouped rows; batch 4, 198; the nine `.bib` files, 569). Of these, {len(ins)} name a published work whose licence
is not yet verified; {len(doif)} of them carry a DOI, {len({p['dois'][0] for p in doif})} distinct DOIs, and Crossref's
record of each of those DOIs was read. Eight of the {len(ins)} are collective passages naming several works each
({len(mem)} distinct DOIs, of which {len(mem) - memv['not fetched']} were among the DOIs read and {memv['not fetched']}
were not; section 2.1 and section 6). The brief that started this pass counted 1526 places; the five returns hold
{len(P)} rows, and the one more is not identified here (`sort_batch2.second_source_hits.json` holds one item, a
second-source hit and not a place, which a count over `sort_*.json` would add).

**The rule applied.** CLAUDE.md, "Reading sources", "A licence is verified", as the owner ruled it on 8 December 2026
(committed at `666599cc`): "For a published work, the licence entry Crossref's record holds for the version of record,
or one whose version is unspecified, once its start date has passed, verifies the work's licence alone, whatever
licence it names; the entry's licence address and start date and the Crossref record's address stand in place of the
quoted sentence (the owner, 8 December 2026: "Crossref field alone is enough"; asked whether for the Consensus route
only or for any source, "any source"; on the proposal that only the version-of-record entry counts and that a second
source already at hand is still recorded, "accept your suggestion"; and, shown the wording, "include unspecified
too"). An entry for text and data mining does not verify it, and a work whose record holds neither kind of entry is
verified by the routes above. A second source already at hand (the publisher's page, a PubMed Central licence
statement, the article's PDF) is recorded beside the entry, and a disagreement between them is recorded, not settled
silently." Applied as follows: an entry of content-version "vor" or "unspecified" whose start date is on or before 8
December 2026 verifies; "vor" is preferred over "unspecified" where both are in force, and among entries of one kind
the latest start already passed is used; "tdm" does not verify; "am" does not verify the version of record; any other
kind (here "stm-asf", the STM Article Sharing Framework policies) does not verify. No content of any work was
appraised.

**Model.** Run on Opus by the owner's instruction of 8 December 2026: "actually, run the license re-check on opus";
"change license verification in general to opus", for the reason "i want to reduce my unnecessary fable usage"
(CLAUDE.md, "Models", "Verifying a licence runs on Opus").

**Date.** Crossref's records were read on 8 December 2026 between 21:51 and 22:14 UTC; this record was drafted the
same evening.

**How the records were read.** `experiments/read_public_page.py` from the worktree root with `PYTHONPATH=.` (commit
`666599cc`), one request at a time to `api.crossref.org/works/` + the DOI percent-encoded with
`urllib.parse.quote(doi, safe="/")`. Every one of the {len(CRJ['dois'])} DOIs answered HTTP 200 with its record; the
first request for 12 DOIs was answered HTTP 429 (transient, not a refusal) and each returned its record on the same
address after a 5-second wait. No 404, no robots refusal, no check that the visitor is human, no timeout. The SHA-256
of every saved page matches the reader's own record.

**Where the Crossref records are.** In scratch at
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/crossref_pages/`
({len(CRJ['dois'])} pages, each `<first 16 hex of its SHA-256>.txt` with the reader's `.json` sidecar of address, time
and SHA-256), with the per-DOI extraction in `crossref_licences.json` beside it. They are to be committed beside this
record under `{PAGES}`; every saved file named below is a file of that folder.

## 1. Summary

**Places.** {len(P)} places: {collections.Counter(p['kind'] for p in P)['published_work']} about published works,
{collections.Counter(p['kind'] for p in P)['dataset_or_database']} about datasets or databases and
{collections.Counter(p['kind'] for p in P)['web_page_or_other']} about web pages or other sources (these two kinds are
outside this route and unchanged). By what each says now: unverified {collections.Counter(p['state_class'] for p in P)['unverified']},
pending or owed {collections.Counter(p['state_class'] for p in P)['pending_or_owed']}, text-and-data-mining entry only
{collections.Counter(p['state_class'] for p in P)['tdm_only_recorded']}, no Crossref licence
{collections.Counter(p['state_class'] for p in P)['no_crossref_licence_recorded']}, already verified
{collections.Counter(p['state_class'] for p in P)['verified_already']} and not about a work's licence
{collections.Counter(p['state_class'] for p in P)['not_about_this_work']} (the last two kept so that no later pass
re-reads them). By kind of file: dated records {collections.Counter(p['kind_of_file'] for p in P)['dated_record']},
bibliography notes {collections.Counter(p['kind_of_file'] for p in P)['bibliography']}, living documents
{collections.Counter(p['kind_of_file'] for p in P)['living_document']}, decision rows
{collections.Counter(p['kind_of_file'] for p in P)['decision_log']}, other {collections.Counter(p['kind_of_file'] for p in P)['other']}.

**Crossref's records, by DOI ({len(CRJ['dois'])}).** Verified by Crossref {vc['verified_by_crossref']} ({vvor} on a
"vor" entry, {vc['verified_by_crossref'] - vvor} on an "unspecified" entry); text-and-data-mining entries only
{vc['tdm_only']}; no licence entry {vc['no_licence_entry']}; other kinds only {vc['other_versions_only']} (six ACS
records holding only "stm-asf" entries, and one Elsevier record holding "stm-asf" and "tdm" entries); entry not yet in
force 0; "am" only 0 (three eLife records hold "vor", "am" and "tdm" together, and their "vor" entry was used); no
record 0; refused 0. Of the {vc['verified_by_crossref']} verifying entries, {fam['CC']} name a Creative Commons licence or
CC0 and {vc['verified_by_crossref'] - fam['CC']} name a publisher's page: Wiley's terms and conditions
{fam['Wiley terms and conditions']}, Elsevier's open-archive user licence {fam['Elsevier open-archive user licence']},
a Springer or Springer Nature text-and-data-mining page {fam['Springer text-and-data-mining page'] + fam['Springer Nature text-and-data-mining page']},
Oxford University Press pages {fam['OUP standard publication reuse rights'] + fam['OUP standard publication model (CHORUS)'] + fam['OUP legal notices']},
ACS AuthorChoice terms {fam['ACS AuthorChoice terms of use']}, PNAS's licences page {fam['PNAS licences page']}, and one
each for Cambridge Core, ACM, Karger and the Company of Biologists. Under the rule as written each of these verifies the
work's licence as the page it names; it does not make the work openly licensed.

**Places with a DOI ({len(doif)}).** Crossref verifies the licence at {pv['verified_by_crossref']} of them; the
text-and-data-mining entry stands alone at {pv['tdm_only']}; there is no licence entry at {pv['no_licence_entry']};
only "stm-asf" entries at {pv['other_versions_only']}. Those {pv['tdm_only'] + pv['no_licence_entry'] + pv['other_versions_only']}
stay as they are and are left to the other routes (the provider's licence page, the PDF, PubMed Central's licence
statement).

**Places whose state changes ({len(ch)}).** {collections.Counter(new_state(p)[0] for p in ch)['verified']} places now
verified, and {collections.Counter(new_state(p)[0] for p in ch)['partly']} collective passages in which some works are
now verified ({memv['verified_by_crossref']} of the {len(mem)} works they name with a DOI; the rest stay as they are or
were not read). By kind of file: dated records {chk['dated_record']}, bibliography notes {chk['bibliography']}
(`docs/references.bib` {sum(1 for p in ch if p['path'] == 'docs/references.bib')}, `.bib` drafts beside records
{sum(1 for p in ch if p['path'].endswith('.bib') and p['path'] != 'docs/references.bib')}), decision rows
{chk['decision_log']}, living documents {chk['living_document']}; {len({p['path'] for p in ch})} files in all. A further
{sum(other_sub.values())} places carry a DOI whose licence Crossref verifies but are about something its entry does not
reach, and are unchanged: a supplement or appendix {other_sub['supp']}, an accepted manuscript {other_sub['am']}, and
one decision row whose paper is itself in question {other_sub['ident']}. Section 5 gives the text proposed for every
changed place.

**No DOI.** {sum(1 for p in ins if not p['dois'] and p['members'] is None)} places name a published work with no DOI
found, and {nod_mem} more works are named without a DOI inside the collective passages; the brief's 125 counts the 117
and the 8 collective rows. They are listed in section 4 and left to the other routes.

**Disagreements (section 3).** Nine works where Crossref's entry and a licence already recorded in the repository name
different licences, or where Crossref's record holds two verifying entries that differ (3.1), and six further kinds of
difference reported without being counted as licence disagreements (3.2): a publisher's or society's copyright line
beside an open licence, "All rights reserved" beside Elsevier's open-archive user licence, and earlier Crossref readings
that today's record no longer matches. Access flags ("isOpenAccess N", "not open access") beside an open licence are
listed in 3.3 and not counted as disagreements: they describe where a copy is held, not the licence. None is settled
here.

**Not settled (section 6).** {memv['not fetched']} DOIs named only inside two collective passages were not read; 18
verifying entries name a text-and-data-mining page as the licence; 33 verifying entries start before the Creative
Commons version they name was published (21 J Neurosci, 9 PLOS, 3 others), recorded as Crossref holds them; whether a
text-and-data-mining page or a publisher's terms page should count is for the owner; the 125 works without a DOI and
the {pv['tdm_only'] + pv['no_licence_entry'] + pv['other_versions_only']} places Crossref cannot verify are left to the
other routes.

"""
    w(t, "w")
    print("head written")

if sec == "table":
    out = ["## 2. The places, one row per place\n",
           "Sorted by file and line. Line numbers are those of the worktree at `666599cc`; a row of batch 3 that names "
           "several lines is one place stated on each of them. Column \"Crossref\": the entry used (licence address, "
           "content-version, start date) where one verifies, or the verdict where none does; the saved record of each "
           "DOI is listed in section 7. Column \"New state\": VERIFIED where the entry verifies the licence the place "
           "is about; \"unchanged\" otherwise, with the reason. Column \"Second source; agrees?\": the second source "
           "the sort pass found already recorded in the repository, then whether it, and the place's own licence "
           "wording, agree with Crossref's entry (\"names no licence\": the source states none; \"none recorded\": "
           "the sort pass found no second source). Cells quoting the repository are shortened with \"...\".\n",
           "| # | Place | Work | DOI | What the place says now | Crossref | New state | Second source; agrees? |",
           "|---|---|---|---|---|---|---|---|"]
    for p in PS:
        code, st = new_state(p)
        if p["members"] is not None:
            doi = f"collective: {len(p['dois'])} DOIs"
            crc = "per work, section 2.1"
            agr = "per work, section 2.1"
        elif p["dois"]:
            d = p["dois"][0]
            doi = d
            crc = entry_cell(d)
            agr = agreement(p, d)
        else:
            doi = "-"
            crc = "-"
            agr = "-"
        sec_txt = esc(p["second_short"] if p["members"] is not None else p["second"], 150) or "-"
        if agr not in ("-",):
            cell = f"{sec_txt}; **{agr}**" if sec_txt != "-" else f"**{agr}**"
        else:
            cell = sec_txt
        now = esc(p["cur"] if p["src"] != "batch3" else (p["cur_short"] if p["members"] is not None else p["cur"]), 220)
        wk = p["work_short"] if p["members"] is not None else p["work"]
        out.append(f"| {p['n']} | `{p['path']}:{lines_txt(p)}` | {esc(wk, 100)} | {esc(doi)} | {now} | "
                   f"{esc(crc, 200)} | {esc(st)} | {cell} |")
    w("\n".join(out) + "\n\n")
    print("table rows", len(PS))

if sec == "collective":
    out = ["### 2.1 The works of the eight collective passages\n",
           "Each passage names several works in one statement (for example \"Licence not verified for any of them\"). "
           "The works and their DOIs are those the batch 3 sort pass listed for the passage (`sort_batch3.json`). "
           "\"not fetched\": the DOI was not among those read on 8 December 2026 (section 6.1).\n"]
    for p in PS:
        if p["members"] is None:
            continue
        out.append(f"**Row {p['n']}: `{p['path']}:{lines_txt(p)}`** ({esc(p.get('collective_count_text',''))}). "
                   f"Now says: {esc(p['cur'], 300)}\n")
        out.append("| Work | DOI | Crossref | New state | Second source; agrees? |")
        out.append("|---|---|---|---|---|")
        for m in p["members"]:
            d = m["doi"]
            r = CR.get(d)
            if r is None:
                st = "not re-checked: DOI not fetched"
            elif r["verdict"] == "verified_by_crossref":
                st = f"VERIFIED ({r['entry_used']['content-version']})"
            else:
                st = "unchanged: " + {"tdm_only": "tdm entry only", "no_licence_entry": "no licence entry",
                                      "other_versions_only": "stm-asf entries only"}[r["verdict"]]
            sec_txt = esc(m["second"], 120) or "-"
            agr = agreement(p, d, m["cur"], m["second"])
            out.append(f"| {esc(m['work'], 90)} | {d} | {esc(entry_cell(d), 160)} | {st} | {sec_txt}; **{agr}** |")
        for y in p.get("collective_nodoi_rows") or []:
            out.append(f"| {esc(y['work'], 90)} | no DOI found{(' (PMID ' + y['pmid'] + ')') if y.get('pmid') else ''} | - | unchanged: no DOI (section 4) | - |")
        out.append("")
    w("\n".join(out) + "\n")
    print("collective written")

def places_of(doi):
    rows = []
    for p in PS:
        if doi in p["dois"]:
            rows.append(f"row {p['n']} (`{p['path']}:{lines_txt(p)}`)")
    return "; ".join(rows)


def saved(doi):
    return CR[doi]["saved_file"].split("/")[-1]


if sec == "dis":
    T = {}
    T["3.1.1"] = ("10.1093/nar/gkt1079", "Blohm et al. 2014, Negatome 2.0, Nucleic Acids Res 42:D396-D400",
        "Crossref: version-of-record entry http://creativecommons.org/licenses/by/3.0/, in force from 4 October 2016 "
        "(saved `{s}`). Recorded: the article's own licence sentence, \"This is an Open Access article distributed under "
        "the terms of the Creative Commons Attribution Non-Commercial License (http://creativecommons.org/licenses/by/3.0/), "
        "which permits non-commercial reuse\" (JATS `<permissions>` of PMC3965096 through Europe PMC's REST service, read 22 "
        "October 2026, `docs/data_sources.md` row 129), and \"The owner states CC BY 3.0 (relayed 22 October 2026)\" in the "
        "same row; decision row 9.91 (b) states both. Crossref's entry agrees with the sentence's link and with the "
        "owner's statement and disagrees with the sentence's words (\"Non-Commercial\"). The row's \"licence unverified\" "
        "is about Negatome's data files, which an entry for the article does not reach.")
    T["3.1.2"] = ("10.1002/psp4.12250", "yamamoto2017, the Kp,uu corpus file of decision 9.123",
        "Crossref, for doi:10.1002/psp4.12250 (Yamamoto et al. 2017, CPT Pharmacometrics Syst Pharmacol 6:765): "
        "version-of-record entry http://creativecommons.org/licenses/by-nc-nd/4.0/, in force from 13 October 2017 (saved "
        "`{s}`). Recorded: `docs/label_source_review.md` line 4675 says yamamoto2017 is this paper (PMID 28891201) and "
        "not PMID 27864744, and \"Its licence is CC BY-NC-ND 4.0, not the CC BY the row records\" (no route or quotation "
        "given): Crossref agrees with it. Decision row 9.123 (`docs/open_decisions.md` line 243) lists \"yamamoto2017 "
        "(Pharm Res, PMID 27864744, CC BY; its match to two other PMIDs to confirm)\", licences \"from Europe PMC's "
        "licence field\": it names another paper and another licence. Which paper the corpus file is, is not settled "
        "here, so the row's place is left unchanged and only line 4675's is changed.")
    T["3.1.3"] = ("10.1523/jneurosci.1244-20.2021", "Pescosolido et al. 2021, J Neurosci (pescosolido2021nhe6lyso)",
        "Crossref: version-of-record entry https://creativecommons.org/licenses/by-nc-sa/4.0/, in force from 3 May 2022 "
        "(saved `{s}`). Recorded: \"Open access, licence CC BY by Europe PMC's metadata, not read on the page\". CC BY "
        "against CC BY-NC-SA 4.0. Whether Europe PMC's field reads \"cc by\" or the record shortened it is not checked "
        "here.")
    T["3.1.4"] = ("10.1093/nar/gku1267", "Hornbeck et al. 2015, PhosphoSitePlus 2014, Nucleic Acids Res (hornbeck2015phosphositeplus)",
        "Crossref: version-of-record entry http://creativecommons.org/licenses/by-nc/4.0/, in force from 9 November 2016 "
        "(saved `{s}`). Recorded: \"The full text carries no licence sentence; the licence (CC BY-NC-SA 3.0) is known to "
        "the project only from OmniPath's resources listing, read 7 November 2026.\" Whether that listing's CC BY-NC-SA "
        "3.0 is the article's licence or PhosphoSitePlus's data licence is not stated where it was read (the sort pass "
        "read it as the data's); read as the article's, it differs from Crossref's CC BY-NC 4.0.")
    T["3.1.5"] = ("10.1016/s0140-6736(19)31135-3", "Huhn et al. 2019, Lancet 394:939-951 (huhn2019comparative)",
        "Crossref: version-of-record entry http://creativecommons.org/licenses/by/4.0/, in force from 19 August 2019, "
        "beside two Elsevier text-and-data-mining entries (saved `{s}`). It agrees with PMC6891890's XML (\"This is an "
        "open access article under the CC BY license\", recorded by `docs/records/2026-12/ternary_labels_design_2026-12-04.md` "
        "and the G3 recheck record) and with the `huhn2019comparative` note (\"CC BY 4.0, verified by three routes on 8 "
        "December 2026\"). It differs from PubMed's copyright tool, whose `license.type` reads \"All rights reserved\" "
        "while its statement names CC BY 4.0 (\"One source, self-contradictory\", `G3_check_opus_precedent.md` line 188). "
        "The places that call the article's licence unverified are changed; the places about the supplementary appendix "
        "(mmc1.pdf) are not, since the article's entry does not say whether its licence extends to the appendix.")
    T["3.1.6"] = ("10.1016/j.biopsych.2023.04.004", "McCutcheon et al. 2023, Biol Psychiatry",
        "Crossref: version-of-record entry http://creativecommons.org/licenses/by/4.0/, in force from 12 April 2023, "
        "beside two Elsevier text-and-data-mining entries (saved `{s}`). It agrees with PMC10914668's XML (\"This is an "
        "open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)\", G3 recheck record "
        "lines 457-466, correction R-6). It differs from PubMed's copyright record, \"Copyright (c) 2023 Society of "
        "Biological Psychiatry. ... All rights reserved.\", which several places quote as the only route read. The "
        "supplement's own terms are not reached.")
    T["3.1.7"] = ("10.1016/j.neuron.2015.09.043", "Zheng et al. 2015, Neuron (zheng2015timeresolved)",
        "Already verified on 8 December 2026 from the permissions element of Europe PMC's full-text XML (\"This is an "
        "open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)\"). Crossref: "
        "version-of-record entry http://creativecommons.org/licenses/by/4.0/, in force from 28 September 2015 (saved "
        "`{s}`): agrees. PubMed's record, \"Copyright (c) 2015 The Authors. ... All rights reserved.\", differs, as the "
        "note already says; listed so that the PubMed disagreements of 3.1.5 to 3.1.7 read together.")
    T["3.1.8"] = ("10.1186/1745-6215-13-120", "Ivers et al. 2012, Trials (ivers2012allocation)",
        "Crossref: the record's only verifying entry is of unspecified version, in force from 1 August 2012, and names "
        "http://www.springer.com/tdm, Springer's text-and-data-mining page; the record holds no Creative Commons entry "
        "(saved `{s}`). Recorded: \"Open access, CC BY per Europe PMC's licence field.\" Under the rule as written the "
        "entry verifies the licence as that page (section 6.2); Europe PMC's field names CC BY.")
    T["3.1.9"] = ("10.1085/jgp.201812297", "Lynagh et al. 2020, J Gen Physiol (lynagh2020asicselectivity)",
        "Crossref's record holds two version-of-record entries in force that name different licences: "
        "http://www.rupress.org/terms/ from 17 January 2020 and https://creativecommons.org/licenses/by-nc-sa/4.0/ from "
        "3 August 2020 (delay 199 days) (saved `{s}`). The later was used, CC BY-NC-SA 4.0, which agrees with the "
        "place's \"Open access, Europe PMC isOpenAccess Y, licence CC BY-NC-SA\". The two entries are recorded here as a "
        "difference within Crossref's record, not settled.")
    T2 = {}
    T2["3.2.1"] = (["10.1007/s00213-016-4382-y"], "Girgis et al. 2016, Psychopharmacology (girgis2016cariprazine)",
        "Crossref: version-of-record entry https://creativecommons.org/licenses/by/4.0/, in force from 15 August 2016 "
        "(saved `851a3300faf5a049.txt`); Europe PMC's field \"cc by\" agrees. The note records that \"The XML's only "
        "<permissions> element reads \"© Springer-Verlag Berlin Heidelberg 2016\"\": a publisher's copyright line beside "
        "an open licence.")
    T2["3.2.2"] = (["10.1159/000335208"], "Olianas, Dedoni and Onali 2013, Neurosignals (olianas2013coincidence)",
        "Crossref: version-of-record entry https://creativecommons.org/licenses/by-nc/3.0/, in force from 28 March 2012 "
        "(saved `9e86b66187335096.txt`). The records already call the sources in disagreement: PubMed's copyright tool "
        "gives \"Copyright © 2012 S. Karger AG, Basel.\" and not open access.")
    T2["3.2.3"] = (["10.1523/jneurosci.2014-09.2009"], "Sepulveda et al. 2009, J Neurosci",
        "Crossref: version-of-record entry https://creativecommons.org/licenses/by-nc-sa/4.0/, in force from 30 March "
        "2010 (saved `ce3fc7e6bdc9a3fd.txt`); Europe PMC's \"cc by-nc-sa\" agrees. The rights line read in the full text, "
        "\"Copyright © 2009 Society for Neuroscience\", names no licence.")
    T2["3.2.4"] = (["10.1016/j.ajhg.2008.01.013", "10.1016/j.cell.2013.07.037", "10.1016/j.cell.2016.04.051",
                    "10.1016/j.cell.2021.04.021", "10.1016/j.neuron.2010.09.014", "10.1016/j.neuron.2013.07.043"],
        "Six Elsevier articles: Gilfillan et al. 2008, Am J Hum Genet; Toyama et al. 2013, Cell; Wang et al. 2016, Cell "
        "(TMCO1); Yao et al. 2021, Cell; Lu et al. 2010, Neuron; Ouyang et al. 2013, Neuron",
        "Crossref: a version-of-record entry naming Elsevier's open-archive user licence "
        "(www.elsevier.com/open-access/userlicense/1.0/), in force from 2013-07-19, 2014-08-29, 2017-06-02, "
        "2022-06-10, 2013-07-17 and 2014-10-02 in that order, each later than the article's year. Recorded: PubMed's "
        "or PMC's copyright record, \"Copyright (c) <year> Elsevier Inc. All rights reserved.\", and \"Not open\" or "
        "\"not open access\". Both name the publisher's rights; the user licence grants rights the copyright line does "
        "not mention. Reported, not settled.")
    T2["3.2.5"] = (["10.1038/s41594-024-01263-0"], "Yen et al. 2024, Nat Struct Mol Biol",
        "Recorded as \"Yen 2024 Springer TDM only\" (`cyclase_gnb5_and_ac3478_2026-12-08.progress.md` line 115) from a "
        "saved Crossref record named `cb7a7baa0df311f9.txt`; the record read on 8 December 2026 has the same name, so "
        "the same content. It holds two entries naming https://www.springernature.com/gp/researchers/text-and-data-mining "
        "from 8 April 2024, one of content-version \"tdm\" and one of \"vor\". The earlier reading counted both as "
        "text-and-data-mining; under the rule as written the \"vor\" entry verifies the licence as that page (section "
        "6.2). PubMed's copyright tool: \"© 2024. The Author(s), under exclusive licence to Springer Nature America, Inc.\"")
    T2["3.2.6"] = (["10.1016/j.tins.2019.09.003"], "Peng and Petersen 2019, Trends Neurosci (commentary)",
        "Recorded as \"Crossref none\" (`answers_item21_sheet_24_to_36_2026-12-08.md` lines 113 and 333). The record "
        "read on 8 December 2026 (saved `b97b9b8bd0dd2873.txt`) holds two Elsevier text-and-data-mining entries from 1 "
        "November 2019 and nothing else. The state is unchanged (a text-and-data-mining entry does not verify); the "
        "earlier reading differs from today's record.")
    out = ["## 3. Disagreements between Crossref and a second source\n",
           "Each is stated and not settled. Where Crossref's entry verifies, the place's state still changes, as the "
           "rule says (\"verifies the work's licence alone, whatever licence it names\"), and the proposed text in "
           "section 5 names the disagreement beside the entry.\n",
           "### 3.1 Different licences named\n"]
    for k, (doi, work, txt) in T.items():
        out.append(f"**{k}. {work}** (doi:{doi}). " + txt.format(s=saved(doi)) + f" Places: {places_of(doi)}.\n")
    out.append("### 3.2 Other differences, reported and not counted as licence disagreements\n")
    for k, (dois, work, txt) in T2.items():
        pl = "; ".join(places_of(d) for d in dois)
        out.append(f"**{k}. {work}** (" + ", ".join("doi:" + d for d in dois) + "). " + txt + f" Places: {pl}.\n")
    # 3.3 access flags and copyright lines beside an open licence
    out.append("### 3.3 Access flags and copyright lines beside an open licence (listed, not counted)\n")
    out.append("Works whose Crossref entry names a Creative Commons licence while a place or its second source records "
               "only an access flag (Europe PMC's \"isOpenAccess N\", \"not open access\", \"Not open\") or a copyright "
               "line naming no licence (\"Copyright (c) 1995 ASBMB\", \"Copyright 2013 the authors\"). An access flag "
               "says where a copy is held, not the licence, and a copyright line names who holds the copyright; neither "
               "names another licence, so neither is counted as a disagreement. Most are Journal of Biological "
               "Chemistry articles (Crossref entries starting in 2020) and Journal of Neuroscience articles (entries "
               "starting some months after publication).\n")
    out.append("| DOI | Crossref licence (start) | What is recorded beside it | Places |")
    out.append("|---|---|---|---|")
    W2 = collections.defaultdict(lambda: [set(), []])
    for p in PS:
        for d, m in place_units(p):
            c = p["cmp"].get(d)
            if not c or d in DIS or d in DIFF2:
                continue
            if c["cr_family"] != "CC":
                continue
            for which in ("place", "second"):
                r = c[which]
                if r[0] in ("tension", "agree_with_tension"):
                    for x in r[1]:
                        if x != "same CC terms named":
                            W2[d][0].add(x.replace("copyright line, no licence", "copyright line").replace("access flag: not open", "access flag (not open)"))
                    if p["n"] not in W2[d][1]:
                        W2[d][1].append(p["n"])
    for d in sorted(W2):
        e = CR[d]["entry_used"]
        out.append(f"| {d} | {label(name_url(e['URL']))} ({e['start']}) | {', '.join(sorted(W2[d][0]))} | rows "
                   + ", ".join(str(n) for n in sorted(W2[d][1])) + " |")
    out.append("")
    w("\n".join(out) + "\n")
    print("dis written; 3.3 works", len(W2))

if sec == "nodoi":
    rows = [p for p in PS if IN_SCOPE(p) and not p["dois"] and p["members"] is None]
    coll = [p for p in PS if IN_SCOPE(p) and p["members"] is not None]
    out = ["## 4. Published works with no DOI found, left to the other routes\n",
           f"{len(rows)} places name a published work, or a group of works, with no DOI found by the sort passes; "
           f"the brief's 125 also counts the {len(coll)} collective rows, whose works are in section 2.1 (their works "
           "without a DOI are listed at the end of this section). None of them is changed by this pass: each is left "
           "to the provider's licence page, the PDF or PubMed Central's licence statement. Many are group statements "
           "(\"all sources of the pass\", \"works held as abstracts\") whose works carry DOIs elsewhere in this table.\n",
           "| Row | Place | Work | PMID | What the place says now |", "|---|---|---|---|---|"]
    for p in rows:
        out.append(f"| {p['n']} | `{p['path']}:{lines_txt(p)}` | {esc(p['work'], 120)} | {esc(p.get('pmid') or '-')} | {esc(p['cur'], 200)} |")
    out.append("")
    out.append("Works named without a DOI inside the collective passages:\n")
    out.append("| Row | Place | Work | PMID |")
    out.append("|---|---|---|---|")
    for p in coll:
        for y in p.get("collective_nodoi_rows") or []:
            out.append(f"| {p['n']} | `{p['path']}:{lines_txt(p)}` | {esc(y['work'], 120)} | {esc(y.get('pmid') or '-')} |")
    out.append("")
    w("\n".join(out) + "\n")
    print("nodoi rows", len(rows), "collective", len(coll))

NOTE = {
    "3.1.1": "It disagrees with the article's own sentence, which says \"Non-Commercial\" beside this link (section 3.1.1 of the re-check, not settled); the licence of Negatome's data files is not reached by it.",
    "3.1.2": "It agrees with the CC BY-NC-ND 4.0 recorded here; decision row 9.123 names another paper (PMID 27864744) and CC BY for yamamoto2017 (section 3.1.2 of the re-check, not settled).",
    "3.1.3": "It differs from the CC BY recorded from Europe PMC's metadata (section 3.1.3 of the re-check, not settled).",
    "3.1.4": "It differs from the CC BY-NC-SA 3.0 known from OmniPath's resources listing, if that listing's licence is the article's (section 3.1.4 of the re-check, not settled).",
    "3.1.5": "It agrees with PMC6891890's XML; PubMed's copyright tool reads \"All rights reserved\" (section 3.1.5 of the re-check, not settled). The supplementary appendix is not reached by it.",
    "3.1.6": "It agrees with PMC10914668's XML; PubMed's copyright record reads \"All rights reserved\" (section 3.1.6 of the re-check, not settled). The supplement is not reached by it.",
    "3.1.7": "PubMed's record reads \"All rights reserved\" (section 3.1.7 of the re-check).",
    "3.1.8": "Europe PMC's licence field names CC BY (section 3.1.8 of the re-check, not settled).",
    "3.1.9": "Crossref's record also holds an earlier version-of-record entry in force, http://www.rupress.org/terms/ from 17 January 2020 (section 3.1.9 of the re-check, not settled).",
    "3.2.1": "The article XML's only permissions element is a Springer-Verlag copyright line (section 3.2.1 of the re-check).",
    "3.2.2": "PubMed's copyright tool gives a Karger copyright line (section 3.2.2 of the re-check, not settled).",
    "3.2.3": "The rights line in the full text is a Society for Neuroscience copyright line (section 3.2.3 of the re-check).",
    "3.2.4": "PubMed's or PMC's copyright record reads \"All rights reserved\" (section 3.2.4 of the re-check, not settled).",
    "3.2.5": "An earlier reading of the same Crossref record counted this entry as text-and-data-mining only (section 3.2.5 of the re-check).",
}
EARLY = set()
for x in CRJ["dois"]:
    if x["verdict"] != "verified_by_crossref":
        continue
    e = x["entry_used"]
    u = e["URL"]
    for ver, first in (("/4.0", "2013-11-25"), ("/3.0", "2007-02-23"), ("/2.5", "2005-06-01"), ("/2.0", "2004-05-25")):
        if "creativecommons.org/licenses/" in u and ver in u and e["start"] < first:
            EARLY.add(x["doi"])


def notes_for(doi):
    n = []
    k = DIS.get(doi) or DIFF2.get(doi)
    if k and k in NOTE:
        n.append(NOTE[k])
    r = CR[doi]
    if r.get("note_entry_used_names_a_text_and_data_mining_page"):
        n.append("The entry names a text-and-data-mining page, not a reuse licence (section 6.2 of the re-check).")
    if doi in EARLY:
        n.append("The entry's start date is earlier than the publication of the licence version it names (section 6.3 of the re-check).")
    return (" " + " ".join(n)) if n else ""


def work_label(w):
    return re.sub(r"\s+", " ", w).strip()


if sec == "prop":
    ch = [p for p in PS if new_state(p)[0] in ("verified", "partly")]
    out = ["## 5. Text proposed for each place whose state changes\n",
           "Nothing below has been applied. Each block names the file, the rows of section 2 it covers, and the text. "
           "Saved Crossref records are named by file in `" + PAGES + "`.\n"]
    # 5.1 dated records
    recs = collections.OrderedDict()
    for p in ch:
        if p["kind_of_file"] == "dated_record" and not p["path"].endswith(".bib"):
            recs.setdefault(p["path"], []).append(p)
    out.append(f"### 5.1 Dated records ({len(recs)} files, {sum(len(v) for v in recs.values())} places): a dated addition to append\n")
    out.append("Each record keeps what it says; the addition is appended at the end of the file (for "
               "`docs/label_source_review.md` and `docs/development_sessions.md`, at the end of the section or "
               "entry that holds the place).\n")
    for path, ps in recs.items():
        per = collections.OrderedDict()
        coll_lines = []
        for p in ps:
            if p["members"] is not None:
                vm = [m for m in p["members"] if CR.get(m["doi"]) and CR[m["doi"]]["verdict"] == "verified_by_crossref"]
                coll_lines.append((p, vm))
                for m in vm:
                    per.setdefault(m["doi"], [m["work"], []])[1].extend(p["lines"])
            else:
                d = p["dois"][0]
                per.setdefault(d, [p["work"], []])[1].extend(p["lines"])
        out.append(f"**`{path}`** (rows {', '.join(str(p['n']) for p in ps)}). Append:\n")
        txt = ["> Added 8 December 2026: under CLAUDE.md's \"A licence is verified\" as the owner ruled it on 8 December "
               "2026 (\"Crossref field alone is enough\"), a Crossref licence entry for the version of record, or of "
               "unspecified version, once in force, verifies a published work's licence alone. The licences this "
               "record leaves unverified or owed for the works below are verified that way (the re-check is "
               f"`{RECORD}`; the Crossref records are saved under `{PAGES}`):", ">"]
        for d, (wk, lns) in per.items():
            lns = sorted(set(lns))
            lt = ("line " if len(lns) == 1 else "lines ") + ", ".join(str(x) for x in lns)
            txt.append(f"> - {work_label(wk)}, doi:{d} ({lt}): {entry_sentence(d)}; saved `{saved(d)}`.{notes_for(d)}")
        for p, vm in coll_lines:
            n_all = len(p["members"]) + len(p.get("collective_nodoi_rows") or [])
            txt.append(f"> - The passage at {('line ' if len(p['lines']) == 1 else 'lines ') + lines_txt(p)} names {n_all} works; "
                       f"{len(vm)} of them are verified above, and the licences of the others stay as the passage says.")
        txt.append(">")
        txt.append("> What this record says above stands as written for its date.")
        out.extend(txt)
        out.append("")
    # 5.2 references.bib and 5.3 bib drafts
    rx = re.compile(r"\(([a-z][a-z0-9]+\d{4}[a-z0-9]*)\)\s*$")
    for title, pred, prefix in (("5.2 `docs/references.bib`: the sentence to add to each note", lambda p: p["path"] == "docs/references.bib", ""),
                                ("5.3 `.bib` drafts beside dated records: the sentence to add to each note, as a dated addition",
                                 lambda p: p["path"].endswith(".bib") and p["path"] != "docs/references.bib", "Added 8 December 2026: ")):
        bp = [p for p in ch if pred(p)]
        out.append(f"### {title} ({len(bp)} entries)\n")
        if prefix == "":
            out.append("Appended at the end of the entry's `note`, after what it says now, which stays.\n")
        out.append("| Row | File:line | Key | Sentence to add |")
        out.append("|---|---|---|---|")
        for p in bp:
            d = p["dois"][0]
            r = CR[d]
            e = r["entry_used"]
            kind = "version-of-record" if e["content-version"] == "vor" else "unspecified-version"
            s = (f"{prefix}Licence verified on 8 December 2026 by Crossref's record ({r['crossref_record_address']}): "
                 f"{lic_desc(e['URL'])}, {kind} entry {e['URL']}, in force from {fdate(e['start'])} "
                 f"({RECORD}; saved {saved(d)}).{notes_for(d)}")
            out.append(f"| {p['n']} | `{p['path']}:{lines_txt(p)}` | `{rx.search(p['work']).group(1)}` | {esc(s)} |")
        out.append("")
    w("\n".join(out) + "\n")
    print("prop part 1 written", len(recs), "record files")

if sec == "prop2":
    def es(d):
        return entry_sentence(d)
    A = lambda d: CR[d]["crossref_record_address"]
    out = ["### 5.4 Living documents (8 places): the replacement, quoting the anchor exactly\n",
           "Each anchor occurs once in its file at `666599cc` (checked). A living document says what is current, so "
           "the wording that called the licence unverified is replaced; where the old wording carried something else, "
           "that part is kept.\n"]
    L = []
    L.append(("docs/data_sources.md", 47, [6], "10.1016/s0140-6736(25)01578-8",
              "| quotes and figures only, with the citation; nothing redistributed |",
              "| quotes and figures only, with the citation; nothing redistributed. The article's licence is CC BY 4.0, "
              f"verified on 8 December 2026 by Crossref's record ({A('10.1016/s0140-6736(25)01578-8')}): version-of-record "
              "entry http://creativecommons.org/licenses/by/4.0/, in force from 24 September 2025 "
              f"({RECORD}); the web appendix's own terms are not reached by it |"))
    L.append(("docs/data_sources.md", 98, [13, 14], "10.1002/bdd.711",
              "the two typed tables were not checked against their articles, which are not open access (docs/records/2026-10/exposure_sources/blood_to_plasma.md).",
              "the two typed tables were not checked against their articles, which are not open access (docs/records/2026-10/exposure_sources/blood_to_plasma.md). "
              "The licence of Uchimura et al. 2010 is Wiley's terms and conditions, the publisher's own terms and not a "
              f"Creative Commons licence, verified on 8 December 2026 by Crossref's record ({A('10.1002/bdd.711')}): "
              "version-of-record entry http://onlinelibrary.wiley.com/termsAndConditions#vor, in force from 15 June 2010; "
              "Crossref's record of Paixão et al. 2012 holds text-and-data-mining entries only, so its licence stays "
              f"unverified ({RECORD})."))
    L.append(("docs/data_sources.md", 101, [16, 17], "10.1021/cr400695p",
              "the primary review is behind a publisher paywall.",
              "the primary review is behind a publisher paywall, and Crossref's record of it holds a "
              "text-and-data-mining entry only, so its licence stays unverified. The licence of Theillet et al. 2014 is "
              "the ACS AuthorChoice terms of use, the publisher's own terms and not a Creative Commons licence, verified "
              f"on 8 December 2026 by Crossref's record ({A('10.1021/cr400695p')}): version-of-record entry "
              f"https://pubs.acs.org/page/policy/authorchoice_termsofuse.html, in force from 5 June 2015 ({RECORD})."))
    L.append(("docs/data_sources.md", 107, [18], "10.1113/jphysiol.1949.sp004310",
              "**licence unverified**, and no longer for the reason this row gave until 13 October 2026",
              "**licence verified on 8 December 2026 by Crossref's record**: Wiley's terms and conditions, the "
              "publisher's own terms and not a Creative Commons licence (" + A('10.1113/jphysiol.1949.sp004310') +
              ": version-of-record entry http://onlinelibrary.wiley.com/termsAndConditions#vor, in force from 1 March "
              f"1949; {RECORD}). Until 8 December 2026 the licence was unverified, and no longer for the reason this row "
              "gave until 13 October 2026"))
    L.append(("docs/data_sources.md", 129, [30], "10.1093/nar/gkt1079",
              "**licence unverified.** The owner states CC BY 3.0 (relayed 22 October 2026).",
              "**licence unverified** for the data files. The article's licence is CC BY 3.0, verified on 8 December 2026 "
              f"by Crossref's record ({A('10.1093/nar/gkt1079')}): version-of-record entry "
              "http://creativecommons.org/licenses/by/3.0/, in force from 4 October 2016; it disagrees with the words of "
              f"the article's own sentence quoted below, a disagreement recorded in {RECORD}, section 3.1.1, and not "
              "settled. The owner states CC BY 3.0 (relayed 22 October 2026)."))
    L.append(("docs/exploration_queue.md", 506, [45], "10.1016/j.ajhg.2008.01.013",
              "Gilfillan 2008's licence is still read",
              "Gilfillan 2008's licence is Elsevier's open-archive user licence, the publisher's own terms and not a "
              f"Creative Commons licence, verified on 8 December 2026 by Crossref's record ({A('10.1016/j.ajhg.2008.01.013')}): "
              "version-of-record entry https://www.elsevier.com/open-access/userlicense/1.0/, in force from 19 July 2013; "
              "PMC's copyright record reads \"All right reserved\", a difference recorded in "
              f"{RECORD}, section 3.2.4, and not settled.",
              "from PMC's copyright record only.", ""))
    L.append(("docs/membrane_potential_constants.md", 262, [55], "10.1113/jphysiol.1949.sp004310",
              "- **Hodgkin & Katz 1949 (J. Physiol.): licence not verified.**",
              "- **Hodgkin & Katz 1949 (J. Physiol.): licence verified on 8 December 2026 by Crossref's record**, as "
              "Wiley's terms and conditions, the publisher's own terms and not a Creative Commons licence ("
              + A('10.1113/jphysiol.1949.sp004310') + ": version-of-record entry "
              f"http://onlinelibrary.wiley.com/termsAndConditions#vor, in force from 1 March 1949; {RECORD}).",
              "no licence statement was read in it, so the licence stays unverified, and",
              "no licence statement was read in it, so the licence stayed unverified until Crossref's entry was read on "
              "8 December 2026, and"))
    L.append(("docs/preregistration.md", 2938, [58], "10.1523/jneurosci.1203-23.2023",
              "nothing in this text rests on it.",
              "nothing in this text rests on it. (Added 8 December 2026: the article's licence is CC BY-NC-SA 4.0, "
              f"verified by Crossref's record ({A('10.1523/jneurosci.1203-23.2023')}): version-of-record entry "
              "https://creativecommons.org/licenses/by-nc-sa/4.0/, in force from 6 June 2024; whether the copy on the "
              f"author's site may be read stays with the owner as No. 70; {RECORD}.)"))
    rowmap = {}
    for p in PS:
        rowmap.setdefault((p["path"], p["lines"][0]), []).append(p["n"])
    for item in L:
        path, line, _rows, doi = item[:4]
        pairs = list(zip(item[4::2], item[5::2]))
        rows = rowmap.get((path, line), _rows)
        out.append(f"**`{path}`**, line {line} (rows {', '.join(str(r) for r in rows)}; doi:{doi}).\n")
        for i, (anchor, new) in enumerate(pairs):
            out.append(f"Replace `{anchor}` with:\n")
            out.append("> " + (new if new else "(nothing: the sentence above replaces both lines)") + "\n")
    out.append("`docs/preregistration.md` is a registered document; the addition above changes no registered "
               "hypothesis, model or analysis, but whether it goes in as a dated addition or through the amendment "
               "process is for the session that applies it to confirm. The exploration queue and constants anchors span "
               "two lines each; the replacement keeps the line breaks where they fall.\n")
    # 5.5 decision rows
    out.append("### 5.5 Decision rows (14 places in three rows): a dated addition, inserted after an anchor quoted exactly\n")
    out.append("Each anchor occurs once in `docs/open_decisions.md` at `666599cc` (checked). The rows are edited by "
               "uniquely-anchored replacement, as CLAUDE.md asks for long rows.\n")
    out.append(f"**Row 9.91 (line 211; rows {', '.join(str(r) for r in rowmap.get(('docs/open_decisions.md', 211), []))}).** After "
               "`(b) Negatome's files and licence: the owner states CC BY 3.0, the one sentence read is the article's and "
               "says \"Non-Commercial\" beside a CC BY 3.0 link;` insert:\n")
    out.append(f"> (added 8 December 2026: Crossref's record of the article, doi:10.1093/nar/gkt1079 ({A('10.1093/nar/gkt1079')}), "
               "holds a version-of-record entry http://creativecommons.org/licenses/by/3.0/ in force from 4 October 2016, "
               "which verifies the article's licence as CC BY 3.0 under CLAUDE.md's \"A licence is verified\"; it "
               f"disagrees with the sentence's \"Non-Commercial\", a disagreement recorded in {RECORD}, section 3.1.1, "
               "and not settled; the licence of Negatome's data files is not reached by it)\n")
    j = [("Diel et al. 2006", "10.1074/jbc.m511045200"), ("Gao et al. 2007", "10.1074/jbc.m607522200"),
         ("Zimmermann and Taussig 1996", "10.1074/jbc.271.43.27161")]
    out.append(f"**Row 9.97 (line 217; rows {', '.join(str(r) for r in rowmap.get(('docs/open_decisions.md', 217), []))}).** After "
               "`and what was read that way of Diel et al. 2006, Gao et al. 2007 and Zimmermann and Taussig 1996 "
               "stands only once each article's licence is verified.` insert:\n")
    out.append("> Added 8 December 2026: all three licences are verified by Crossref's version-of-record entries, "
               "http://creativecommons.org/licenses/by/4.0/ for each: " + "; ".join(
                   f"{a}, doi:{d}, from {fdate(CR[d]['entry_used']['start'])} ({A(d)})" for a, d in j) +
               f" ({RECORD}). The isOpenAccess N that Europe PMC gives for them, recorded elsewhere in the repository, is an access flag and not a licence (section 3.3).\n")
    k9123 = [("morales2024", "10.3389/fddsv.2024.1360732"), ("gulave2025", "10.1007/s11095-025-03828-0"),
             ("sato2021", "10.1208/s12248-021-00609-6"), ("friden2011", "10.1124/dmd.110.035998"),
             ("ma2024", "10.1016/j.heliyon.2024.e24304"), ("hu2025", "10.1080/10717544.2025.2585612"),
             ("culot2013", "10.1371/journal.pone.0080634"), ("friden2009", "10.1021/jm901036q"),
             ("vallianatou2022", "10.3390/molecules27123668"), ("kern2026", "10.1136/bmjopen-2025-100282"),
             ("kosugi2021", "10.1208/s12248-021-00604-x"), ("langthaler2024", "10.1186/s12987-023-00495-4"),
             ("bundgaard2012", "10.1124/dmd.111.043083"), ("umemori2022", "10.1080/1062936x.2022.2149619"),
             ("sadiq2011", "10.1124/dmd.110.036434"), ("orozco2020", "10.1016/j.ejmech.2019.111813")]
    ver, tdm, none = [], [], []
    for k, d in k9123:
        r = CR[d]
        if r["verdict"] == "verified_by_crossref":
            e = r["entry_used"]
            ver.append(f"{k} {label(name_url(e['URL']))} ({e['content-version']}, from {fdate(e['start'])})")
        elif r["verdict"] == "tdm_only":
            tdm.append(k)
        else:
            none.append(k)
    out.append(f"**Row 9.123 (line 243; rows {', '.join(str(r) for r in rowmap.get(('docs/open_decisions.md', 243), []))}).** After "
               "`orozco2020 (doi:10.1016/j.ejmech.2019.111813).` insert:\n")
    out.append("> Added 8 December 2026: Crossref's records of these papers were read under CLAUDE.md's \"A licence is "
               f"verified\" ({RECORD}). Verified by a version-of-record or unspecified-version entry in force: "
               + "; ".join(ver) + ". Each agrees in its terms with the Europe PMC field named above. Text-and-data-mining "
               "entries only, so unverified: " + ", ".join(tdm) + " (friden2011 by doi:10.1124/dmd.110.035998, as the "
               "re-check identified it). No licence entry: " + ", ".join(none) + ". yamamoto2017 is not changed: "
               "`docs/label_source_review.md` (\"Two corrections to row 9.123 as it was committed\") identifies it as "
               "doi:10.1002/psp4.12250, PMID 28891201, whose Crossref entry is CC BY-NC-ND 4.0, against the CC BY and "
               "PMID 27864744 above (section 3.1.2, not settled). The kern2026 supplement's own licence is not reached "
               "by the article's entry.\n")
    w("\n".join(out) + "\n")
    print("prop2 written")

if sec == "unsettled":
    mem_unf = []
    for p in PS:
        if p["members"] is None:
            continue
        for m in p["members"]:
            if m["doi"] not in CR:
                mem_unf.append((p, m))
    by_passage = collections.OrderedDict()
    for p, m in mem_unf:
        by_passage.setdefault((p["path"], lines_txt(p)), {})[m["doi"]] = m["work"]
    tdmpage = [x for x in CRJ["dois"] if x.get("note_entry_used_names_a_text_and_data_mining_page")]
    pubterms = [x for x in CRJ["dois"] if x["verdict"] == "verified_by_crossref" and name_url(x["entry_used"]["URL"])[0] != "CC"
                and not x.get("note_entry_used_names_a_text_and_data_mining_page")]
    tdmcc = [x for x in CRJ["dois"] if x["verdict"] == "tdm_only" and any("creativecommons" in l["URL"] for l in x["licences"])]
    oth = [x for x in CRJ["dois"] if x["verdict"] == "other_versions_only"]
    types = collections.Counter(x["crossref_type"] for x in CRJ["dois"])
    nontypes = [x for x in CRJ["dois"] if x["crossref_type"] != "journal-article"]
    al = [p for p in PS if p["state_class"] == "verified_already" and p["dois"] and CR.get(p["dois"][0])
          and CR[p["dois"][0]]["verdict"] == "verified_by_crossref"]
    al_nf = [p for p in PS if p["state_class"] == "verified_already" and p["dois"] and not CR.get(p["dois"][0])]
    subj = [p for p in PS if new_state(p)[0] in ("am", "supp", "ident")]
    doif_un = [p for p in PS if IN_SCOPE(p) and p["members"] is None and p["dois"] and CR[p["dois"][0]]["verdict"] != "verified_by_crossref"]
    def places_n(doi):
        return ", ".join(str(p["n"]) for p in PS if doi in p["dois"])
    out = ["## 6. What this pass could not settle\n"]
    n_unf = len({m['doi'] for p, m in mem_unf})
    out.append(f"**6.1 DOIs named in collective passages and not read ({n_unf}).** The fetch stage read the DOI field "
               "of each place, and batch 3's grouped rows carry the works of their collective passages in the work "
               "field, so the DOIs below, named only there, were not requested. Their licences are not re-checked; a "
               "follow-up fetch of these addresses under the same rule would settle them. Already-verified places whose "
               f"DOI was not read ({len(al_nf)}) need nothing.\n")
    for (path, lt), ds in by_passage.items():
        out.append(f"- `{path}:{lt}` ({len(ds)}): " + "; ".join(f"{esc(wk, 60)} doi:{d}" for d, wk in ds.items()))
    out.append("")
    out.append(f"**6.2 Entries that name a text-and-data-mining page as the licence ({len(tdmpage)} DOIs).** Each record's "
               "entry used is of content-version \"vor\" (or \"unspecified\") and in force, so under the rule as written "
               "(\"whatever licence it names\") it verifies the licence, which is the page it names: Springer's or "
               "Springer Nature's text-and-data-mining page, which states no reuse licence for the article. Whether such "
               "an entry should count as verifying, or be read like a \"tdm\" entry, is for the owner; until then this "
               "record treats them as the rule's words say and flags each in section 5. DOIs (rows): "
               + "; ".join(f"{x['doi']} ({places_n(x['doi'])})" for x in tdmpage) + ".\n")
    out.append(f"**6.3 Start dates earlier than the licence version named ({len(EARLY)} DOIs).** Crossref gives a start "
               "date for these entries that falls before the Creative Commons licence version they name was published "
               "(version 4.0 on 25 November 2013, 3.0 on 23 February 2007): 21 Journal of Neuroscience articles from "
               "1990 to 2013, nine PLOS articles of 2007 to 2013, and three others. The entries are recorded as Crossref "
               "holds them; whether the article carried that version, or an earlier one, at the start date is not "
               "settled here. DOIs: " + ", ".join(sorted(EARLY)) + ".\n")
    out.append(f"**6.4 Publisher's terms named as the licence ({len(pubterms)} DOIs).** Wiley's terms and conditions, "
               "Elsevier's open-archive user licence, Oxford University Press, ACS AuthorChoice, PNAS, Cambridge Core, "
               "ACM, Karger and Company of Biologists pages. Under the rule the entry verifies the licence as that page; "
               "the pages themselves were not read, and what each permits (quotation, figures, redistribution) is not "
               "stated in this record.\n")
    out.append(f"**6.5 Places the article's entry does not reach ({len(subj)}).** The Huhn et al. 2019 appendix, the "
               "McCutcheon et al. 2023 supplement and the Kern et al. 2026 supplement, whose own terms Crossref's entry "
               "for the article does not state; the OSTI accepted manuscript of Gado et al. 2025, for which Crossref holds "
               "no \"am\" entry; and row 9.123's yamamoto2017, whose identity is in question (3.1.2). Rows: "
               + ", ".join(str(p["n"]) for p in subj) + ".\n")
    out.append(f"**6.6 Records holding a Creative Commons address as their text-and-data-mining entry ({len(tdmcc)}).** "
               + "; ".join(f"{x['doi']} (" + ", ".join(f"{l['URL']} {l['content-version']} {l['start']}" for l in x["licences"]) + f"; rows {places_n(x['doi'])})" for x in tdmcc)
               + ". A \"tdm\" entry does not verify, whatever address it carries, so these stay unverified and are left to "
               "the other routes.\n")
    out.append(f"**6.7 Records holding only other kinds of entry ({len(oth)}).** "
               + "; ".join(f"{x['doi']} (" + ", ".join(sorted({l['content-version'] for l in x['licences']})) + f"; rows {places_n(x['doi'])})" for x in oth)
               + ". STM Article Sharing Framework policy entries are neither a version-of-record nor an unspecified "
               "licence entry, so these stay unverified.\n")
    out.append(f"**6.8 Records that are not journal articles ({len(nontypes)}).** "
               + "; ".join(f"{x['doi']} ({x['crossref_type']}, {x['verdict'].replace('_', ' ')})" for x in nontypes)
               + ". The rule was applied to them as to any published work; the preprints' peer-review status is a "
               "separate rule and not touched here.\n")
    out.append(f"**6.9 PubMed's \"All rights reserved\" beside Crossref's open licence** (3.1.5 to 3.1.7, and 3.2.4 for "
               "Elsevier's open-archive licence). The disagreement is recorded at each place; which source governs is not "
               "settled here.\n")
    out.append(f"**6.10 Places left to the other routes.** {len(doif_un)} places whose DOI has no verifying entry "
               "(text-and-data-mining only, no licence entry, or other kinds only), 125 without a DOI (section 4), and "
               "the collective works of 6.1. Their state is unchanged.\n")
    out.append(f"**6.11 Already-verified places compared with Crossref ({len(al)}).** Crossref's entry agrees with the "
               "licence recorded at every one of them; the only differences are PubMed's \"All rights reserved\" lines "
               "already noted at Huhn et al. 2019 and Zheng et al. 2015 (3.1.5, 3.1.7). Rows: "
               + ", ".join(str(p["n"]) for p in al) + ".\n")
    out.append("**6.12 Inputs taken as given.** The places, their classes and their second sources are the sort passes' "
               "(read-only, 8 December 2026); this pass re-read in the worktree only the lines it quotes as anchors in "
               "section 5.4 and 5.5, the Yamamoto passage of `docs/label_source_review.md`, one `docs/references.bib` "
               "note (Dreyfus et al. 2010) and CLAUDE.md. The brief's count of 1526 places against the 1525 rows held is "
               "not reconciled (head of this record).\n")
    w("\n".join(out) + "\n")
    print("unsettled written; unfetched collective dois", n_unf)

if sec == "saved":
    out = ["## 7. Saved Crossref records, by DOI\n",
           f"All {len(CRJ['dois'])} were read on 8 December 2026 with HTTP 200. File names are those in `{PAGES}` "
           "(each with its `.json` sidecar).\n",
           "| DOI | Crossref record | Saved file | SHA-256 | Verdict |", "|---|---|---|---|---|"]
    for x in sorted(CRJ["dois"], key=lambda x: x["doi"]):
        out.append(f"| {x['doi']} | {x['crossref_record_address']} | `{x['saved_file'].split('/')[-1]}` | `{x['sha256']}` | {x['verdict'].replace('_', ' ')} |")
    w("\n".join(out) + "\n")
    print("saved written")
