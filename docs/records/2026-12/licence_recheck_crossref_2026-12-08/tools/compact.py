import json, sys
d = json.load(open(sys.argv[1]))
S = {
 "none in docs/data_sources.md": "none in docs/data_sources.md or docs/label_source_review.md",
 "docs/records/2026-12/ternary_labels_design_2026-12-04.md (Fable, 4 December 2026)": "PMC6891890 XML CC BY (ternary_labels_design_2026-12-04.md); Crossref vor CC BY 4.0 from 2019-08-19 + 2 Elsevier tdm entries (G3 recheck s.7); PubMed field 'All rights reserved'; none in data_sources/label_source_review",
 "G3 recheck record L457-466 (R-6)": "PMC10914668 XML CC BY; Crossref vor CC BY 4.0 from 2023-04-12 + 2 Elsevier tdm entries (G3 recheck L462-465); PubMed 'All rights reserved' (disagrees); none in data_sources/label_source_review",
 "the article: CC BY 4.0 (PMC XML; Crossref vor entry": "article CC BY 4.0 (PMC XML; Crossref vor from 2019-08-19); appendix states no terms; none in data_sources/label_source_review",
 "Crossref vor entry, URL http://onlinelibrary.wiley.com/termsAndConditions#vor": "Crossref vor entry http://onlinelibrary.wiley.com/termsAndConditions#vor, start 2010-06-01 (compartment record item 10); PubMed 'Copyright 2010 Wiley-Liss, Inc.'; Europe PMC field empty; none in data_sources/label_source_review",
 "compartment record item 10: unverified": "compartment record item 10: unverified, connector gives no statement; none in data_sources/label_source_review",
 "PMC page of PMC3488588 (author manuscript)": "PMC3488588 author manuscript, no licence; PubMed no statement; Europe PMC field empty; none in data_sources/label_source_review",
 "compartment record item 10: 'Copyright ©2009 BioMed Central Ltd'": "compartment record item 10: 'Copyright ©2009 BioMed Central Ltd', no licence element; none in data_sources/label_source_review",
 "Crossref licence link CC BY 4.0 for the version of record (identifiability progress L88": "Crossref licence link CC BY 4.0 for the VoR (identifiability progress L88; start not recorded); arXiv v2 CC BY 4.0; none in data_sources/label_source_review",
 "identifiability record section 9: MDPI page": "MDPI page CC BY 4.0 sentence (identifiability record s.9); Crossref CC BY 4.0 (progress L88); none in data_sources/label_source_review",
 "arXiv version 2409.09951v1 links": "arXiv version: arXiv non-exclusive licence 1.0 (identifiability record s.9); none in data_sources/label_source_review",
 "PubMed copyright record: no statement (isozymes recheck": "PubMed no statement; publisher page not served (HTTP 202); none in data_sources/label_source_review",
 "PubMed copyright record PMID 27771292": "PubMed 'Copyright © 2016 Elsevier Ltd. All rights reserved.'; PMC5330250 author manuscript; none in data_sources/label_source_review",
 "isozymes record item 12: licence element of Europe PMC XML of PMC11421216": "isozymes record item 12: PMC11421216 licence element CC BY 4.0 (read 8 Dec 2026)",
 "isozymes record item 12: licence element of Europe PMC XML of PMC13450424": "isozymes record item 12: PMC13450424 licence element CC BY 4.0 (read 8 Dec 2026)",
 "isozymes record L983 and compartment record item 10": "isozymes record L983 / compartment item 10: PMC2770037 licence sentence CC BY 2.0",
 "isozymes record L991 and compartment record item 10": "isozymes record L991 / compartment item 10: PMC9454093 licence sentence CC BY 4.0",
 "OSTI accepted manuscript (OSTI ID 2566783)": "OSTI accepted manuscript states no reuse licence (US Government retained licence only); publisher page refused by robots; no Crossref licence recorded; none in data_sources/label_source_review",
 "docs/data_sources.md row 'ClinicalTrials.gov API v2": "docs/data_sources.md ClinicalTrials.gov OutcomeMeasuresModule row: U.S. Government work per NLM web policies (read 15 Oct 2026)",
 "docs/data_sources.md L95 (Lombardo row)": "docs/data_sources.md L95: permission required; only Crossref licence is TDM (elsevier.com/tdm/userlicense/1.0), forbids redistribution; OpenAlex bronze, licence null; docs/label_source_review.md 13.9 (L1060-1095), L954-955",
 "docs/data_sources.md L96 (Benet 2011": "docs/data_sources.md L96: not open access, society copyright, not re-examined; label_source_review L954-955",
 "docs/data_sources.md L103": "docs/data_sources.md L103: CC BY 4.0 verified (JATS permissions, PMC6200395, 12 Oct 2026)",
 "identifiability record section 9 (L673-695)": "identifiability record s.9 (L673-695): licence sentence read 8 Dec 2026",
 "identifiability record section 9 quotes the licence element": "identifiability record s.9: licence element read 8 Dec 2026",
 "Europe PMC licence field 'cc by' (identifiability progress L86": "Europe PMC licence field 'cc by' only (identifiability progress L86); none in data_sources/label_source_review",
 "predictors check C-3": "predictors check C-3: PMC13619333 licence element CC BY 4.0 (8 Dec 2026)",
 "docs/label_source_review.md L2495": "docs/label_source_review.md L2495: licence unverified (PyPI none for 0.8.1)",
}
n=0
for x in d:
    s = x['second_source_recorded']
    for k,v in S.items():
        if s.startswith(k): x['second_source_recorded'] = v; n+=1; break
    if len(x['current_state']) > 260: x['current_state'] = x['current_state'][:257] + '...'
json.dump(d, open(sys.argv[2],'w'), indent=0, ensure_ascii=False)
print('replaced', n, 'of', len(d))
left = set(x['second_source_recorded'] for x in d if len(x['second_source_recorded'])>170)
for l in left: print('LONG', l[:120])
