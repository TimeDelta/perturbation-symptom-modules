import json,glob
LOMB="docs/data_sources.md line 95 and docs/label_source_review.md section 13.9 (lines 1058-1100): 'the only licence Crossref records for it is a text-and-data-mining licence' (elsevier.com/tdm/userlicense/1.0); OpenAlex 'bronze', license null; permission required; also docs/records/2026-10/exposure_sources/lombardo2018.md (not in this batch)"
P={
 ("docs/data_sources.md",47,"Cholesterol"):"docs/label_source_review.md section 34 (line 3632): abstract and full text of PMC7619005 read through the PubMed service; no licence recorded there",
 ("docs/data_sources.md",95,"Lombardo"):"docs/label_source_review.md section 13.9 (lines 1058-1100): Crossref records only a text-and-data-mining licence; OpenAlex 'bronze' with license null; the copyright holder is the journal's society (Crossref assertion, PubMed, OpenAlex)",
 ("docs/data_sources.md",96,"Benet"):"docs/label_source_review.md line 954: 'the tables of Lombardo et al. and Benet et al. are not licensed for redistribution'; docs/records/2026-10/exposure_sources/benet2011_bddcs.md (not in this batch)",
 ("docs/data_sources.md",96,"Hosey"):"docs/records/2026-10/exposure_sources/hosey2016_bddcs.md (not in this batch); nothing in docs/label_source_review.md",
 ("docs/data_sources.md",98,"Paixao"):"docs/records/2026-10/exposure_sources/blood_to_plasma.md line 74: 'the licences of the articles themselves were not verified'",
 ("docs/data_sources.md",98,"Uchimura"):"docs/records/2026-10/exposure_sources/blood_to_plasma.md line 74: 'the licences of the articles themselves were not verified'",
 ("docs/data_sources.md",101,"Casey"):"docs/exploration_queue.md line 581: 'Casey et al. 2010 via BioNumbers 115761, licence unverified'",
 ("docs/data_sources.md",107,"Hodgkin"):"docs/membrane_potential_constants.md line 262: 'licence not verified ... the licence stays unverified'",
 ("docs/data_sources.md",112,"Fagerholm"):"docs/open_decisions.md row 9.100: 'its licence needs no verification, because nothing will be quoted from it'",
 ("docs/data_sources.md",117,"Lynn"):"docs/label_source_review.md line 3977: 'Abstract only, and it is NOT open access'; PubMed copyright record 'Published by Elsevier Ltd.'; Europe PMC isOpenAccess N, inPMC Y",
 ("docs/data_sources.md",129,"Blohm"):"docs/open_decisions.md row 9.91 (b): the owner states CC BY 3.0; the article's sentence says 'Non-Commercial' beside a CC BY 3.0 link",
 ("docs/label_source_review.md",954,"Lombardo"):"docs/data_sources.md line 95: 'permission required; checked twice' ... 'the only licence Crossref records for it is a text-and-data-mining licence'",
 ("docs/label_source_review.md",954,"Benet"):"docs/data_sources.md line 96: 'not open access; copyright of the journal's society ... these two were not re-examined and the same reasoning probably applies'",
 ("docs/label_source_review.md",1069,"Lombardo"):"docs/data_sources.md line 95 (same reading: TDM-only Crossref licence; 'permission required')",
 ("docs/label_source_review.md",1413,"Lombardo"):"docs/data_sources.md line 95: request for both permission routes written 12 October 2026 and 'not sent as of this date'",
 ("docs/label_source_review.md",1488,"Lombardo"):"docs/data_sources.md line 95 (TDM-only Crossref licence; permission required)",
 ("docs/label_source_review.md",2778,"Lombardo"):"docs/data_sources.md line 95 (permissions route marketplace.copyright.com, journal 1521009X; request not sent)",
 ("docs/label_source_review.md",3365,"Zou et al. 2025"):"docs/development_sessions.md line 495: 'is not open access ... has not been read'",
 ("docs/label_source_review.md",4240,"Panula"):"docs/development_sessions.md line 272: 'its licence is unverified and Europe PMC does not mark it open access'",
 ("docs/label_source_review.md",4296,"Concise Guide"):"same file line 4171: all 130 pages supplied by the owner in three slices, 2 November 2026; no licence recorded for this edition",
 ("docs/label_source_review.md",4675,"Yamamoto"):"docs/open_decisions.md row 9.123 (line 243) lists yamamoto2017 as 'CC BY' from Europe PMC's licence field under PMID 27864744 - disagrees with this line's CC BY-NC-ND 4.0",
 ("docs/open_decisions.md",243,"Yamamoto"):"docs/label_source_review.md line 4675: 'yamamoto2017 is not PMID 27864744 ... Yamamoto et al. 2017, CPT Pharmacometrics Syst Pharmacol 6:765, doi:10.1002/psp4.12250, PMID 28891201 ... Its licence is CC BY-NC-ND 4.0, not the CC BY the row records' - DISAGREES with this row",
 ("docs/open_decisions.md",243,"Umemori et al. 2022, SAR"):"same row: Umemori 2022 supplements 'Licence unverified: neither file states one, and Europe PMC and PubMed record none'",
 ("docs/open_decisions.md",220,"Fagerholm"):"docs/data_sources.md line 112: 'CC BY-ND, as the provider's machine-readable field states' (bioRxiv API), not read as prose",
}
for f in glob.glob("*.json"):
    if f.startswith("od_") : continue
    L=json.load(open(f))
    for loc in L:
        for (p,ln,w),s in P.items():
            if loc['path']==p and loc['line']==ln and w in loc['work'] and not loc['second_source_recorded']:
                loc['second_source_recorded']=s
    json.dump(L,open(f,"w"),indent=1)
# add Lynn line 3977 to lsr.json
L=json.load(open("lsr.json"))
if not any(x['line']==3977 for x in L):
    L.append(dict(path="docs/label_source_review.md",line=3977,work="Lynn et al. 2025, Toxicol In Vitro 106:106036 (section 38a)",doi="10.1016/j.tiv.2025.106036",pmid="40023338",kind="published_work",current_state="'Abstract only, and it is NOT open access, contrary to what its PMC id suggests' (no licence sentence read)",state_class="unverified",second_source_recorded="docs/data_sources.md line 117: article 'all rights reserved and not open access' (PubMed copyright record 'Published by Elsevier Ltd.'), Crossref registers only Elsevier's text-and-data-mining licences",kind_of_file="dated_record"))
    L.sort(key=lambda x:x['line'])
    json.dump(L,open("lsr.json","w"),indent=1)
print("ok")
