import re
R="/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208/"
K="dated_record"
FR="docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.md"
# parse section 8 list for key -> (pmid, doi)
txt=open(R+FR).read()
W={}
for m in re.finditer(r'`([a-z0-9]+)`, (?:PMID (\d+), )?\s*\[doi:([^\]]+)\]',txt):
    W.setdefault(m.group(1),(m.group(2) or "",m.group(3).lower()))
def nm(k):
    a=re.match(r'([a-z]+)(\d{4})([a-z]+)',k)
    return f"{a.group(1).capitalize()} {a.group(2)} ({k})"
def p(F,line,k,state,cls,second=""):
    pm,doi=W.get(k,("",""))
    return dict(path=F,line=line,work=nm(k),doi=doi,pmid=pm,kind="published_work",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
def g(F,line,work,state,cls,second=""):
    return dict(path=F,line=line,work=work,doi="",pmid="",kind="published_work",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
ABS=["chan2006subcellular","brett2006does","loell2018marginal","butor1995colocalization","yoon2021selective","lieberman2009effects","bright2016endolysosomes","simcikova2019identification","golyshina2006ph","luzia2022ph","ishikawa1990substrate","ishikawa1991ph","fernley1965kinetic","qiu2026response","zaretckii2024approaching","gonzalezvillasenor1986multilocus","bolivar2019microenvironment","schissel1998secretory","ross1951alkaline","irie1970distribution","rogers1966mevalonate","gado2025machine"]
BIBN={"bolivar2019microenvironment":"bib note: 'CC BY per Europe PMC's licence field (not read as prose)'",
      "zaretckii2024approaching":"bib note: licence read 8 Dec 2026 in the licence element of Europe PMC's full-text XML (CC BY 4.0); code PolyForm Noncommercial",
      "gado2025machine":"bib note: 'The manuscript states no reuse licence' (OSTI accepted manuscript); code MIT"}
TALCR="Crossref: one licence entry for the version of record, URL http://onlinelibrary.wiley.com/termsAndConditions#vor (read 8 Dec 2026, saved 8ea9181c0d5d184f.txt); PubMed 'Copyright 2010 Wiley-Liss, Inc.'"
L=[g(FR,918,"all works of the pH compartment record (sentence of 7 December, kept as history)",'"10. The licences of the works were not verified; ... Where a bibliography note names a licence it is Europe PMC\'s licence field" (replaced on 8 Dec 2026 by what follows)',"unverified"),
   p(FR,923,"chan2009evidence",'licence element quoted: CC BY 2.0 (Europe PMC XML of PMC2770037)',"verified_already"),
   p(FR,927,"persi2018systems",'licence sentence quoted: CC BY 4.0 (Europe PMC XML of PMC6068141)',"verified_already","bib note: 'CC BY per Europe PMC's licence field (not read as prose)'"),
   p(FR,932,"yoon2022cathepsin",'licence quoted: CC BY 4.0 (Europe PMC XML of PMC9454093)',"verified_already"),
   p(FR,935,"lowe2022human",'licence quoted: CC BY-NC-ND 4.0 (Europe PMC XML of PMC9418908); PubMed\'s copyright record "All rights reserved"; "the two disagree ... The disagreement is recorded, not settled."',"verified_already","PubMed copyright record: 'Copyright (c) 2022 The Authors. Published by Elsevier Inc. All rights reserved.' (disagrees)"),
   p(FR,940,"talley2010ph",'"not an open licence. ... Crossref\'s record of the DOI gives one licence entry for the version of record, ... termsAndConditions#vor ..., which is the publisher\'s terms and conditions; that terms page was not read."',"unverified",TALCR),
   p(FR,946,"garciamoreno2009adaptations",'"Copyright (c)2009 BioMed Central Ltd" and no licence element',"unverified","PMC record through connector says the same"),
   p(FR,948,"jenkins2009roles",'"no licence stated." PMC author manuscript page; connector gives no copyright or licence statement',"unverified",""),
   p(FR,952,"lu2008dual",'"lu2008dual: unverified. Routes tried: ... For the owner to open: https://doi.org/10.1016/j.abb.2008.01.025 and PMC2295207"',"unverified",""),
]
for k in ABS:
    L.append(p(FR,956,k,'"The works held as abstracts were not checked as prose; Europe PMC\'s licence field, where a record has one, is in the saved Europe PMC records ... A licence field of an index is not the article\'s own statement, and nothing in this record relies on one."',"unverified",BIBN.get(k,"")))
L+=[p(FR,963,"talley2010ph",'Proposal: saved quotations "carry no open licence that was read", so not committed',"unverified",TALCR),
    p(FR,963,"garciamoreno2009adaptations",'Proposal: saved full text "carry no open licence that was read", so not committed',"unverified",""),
    p(FR,963,"jenkins2009roles",'Proposal: saved full text "carry no open licence that was read", so not committed',"unverified",""),
    p(FR,988,"talley2010ph",'F6 row: "talley2010ph is now \\"not an open licence\\" on Crossref\'s record where the check had \\"unverified beyond that\\""',"unverified",TALCR),
    p(FR,988,"lu2008dual",'F6 row: "lu2008dual is unverified, with the routes tried and the addresses for the owner"',"unverified",""),
    p(FR,988,"jenkins2009roles",'F6 row: "PMC\'s page for jenkins2009roles (author manuscript, no licence stated)"',"unverified",""),
    p(FR,1003,"lu2008dual",'Still open 2: "The licence of lu2008dual is unverified"',"unverified",""),
    p(FR,1003,"jenkins2009roles",'"jenkins2009roles and garciamoreno2009adaptations state none where they were read"',"unverified",""),
    p(FR,1003,"garciamoreno2009adaptations",'"jenkins2009roles and garciamoreno2009adaptations state none where they were read"',"unverified",""),
    p(FR,1004,"talley2010ph",'"the publisher\'s terms page for talley2010ph was not read (section 9, item 10)"',"unverified",TALCR),
    g(FR,1023,"works held as abstracts in the pH compartment record (29 Europe PMC records)",'R3: "a license field on 14 (11 \\"cc by\\", 1 \\"cc by-nc\\", 2 \\"cc by-nc-nd\\"), none on 15" (index fields only)',"unverified"),
]
for ln in (53,111,200,395,868,1039):
    L.append(p(FR,ln,"gado2025machine",'Crossref record used as a bibliographic source (existence, fields), not as a licence statement',"not_about_this_work"))
TALCR="Crossref: one licence entry, content-version vor, URL http://onlinelibrary.wiley.com/termsAndConditions#vor, start 2010-06-01 (fix log step 5; saved 8ea9181c0d5d184f.txt); PubMed 'Copyright 2010 Wiley-Liss, Inc.'"
FC="docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.check.md"
L+=[g(FC,159,"works of the pH compartment record (F6)",'F6: "Section 9, item 10, \\"The licences of the works were not verified\\". Verified on 8 December 2026 for the works the record quotes at length or takes numbers from"',"unverified"),
    p(FC,164,"chan2009evidence",'proposed replacement quotes CC BY 2.0 licence element',"verified_already"),
    p(FC,168,"persi2018systems",'proposed replacement quotes CC BY 4.0 sentence',"verified_already"),
    p(FC,173,"yoon2022cathepsin",'proposed replacement quotes CC BY 4.0',"verified_already"),
    p(FC,176,"lowe2022human",'CC BY-NC-ND 4.0 sentence; PubMed "All rights reserved"; "the two disagree"',"verified_already","PubMed copyright record: All rights reserved (disagrees)"),
    p(FC,180,"talley2010ph",'"no open licence found ... Europe PMC\'s XML ... answered HTTP 500 on both days. Unverified beyond that; the publisher\'s page was not opened."',"unverified",TALCR),
    p(FC,183,"garciamoreno2009adaptations",'"Copyright (c)2009 BioMed Central Ltd" (PMC\'s record through the connector), no licence stated',"unverified",""),
    p(FC,184,"jenkins2009roles",'"neither PubMed nor PMC gives a copyright or licence statement through the connector (author manuscripts); unverified"',"unverified",""),
    p(FC,184,"lu2008dual",'"neither PubMed nor PMC gives a copyright or licence statement through the connector (author manuscripts); unverified"',"unverified",""),
    g(FC,186,"works held as abstracts in the pH compartment record",'"The works held as abstracts were not checked as prose; Europe PMC\'s licence field for each is in the check\'s log."',"unverified"),
    p(FC,188,"talley2010ph",'"So the saved full texts of talley2010ph, garciamoreno2009adaptations and jenkins2009roles ... are not to be committed with this record" (no open licence)',"unverified",TALCR),
    p(FC,188,"garciamoreno2009adaptations",'saved full text "not to be committed with this record" (no licence)',"unverified",""),
    p(FC,188,"jenkins2009roles",'saved full text "not to be committed with this record" (no licence)',"unverified",""),
    p(FC,222,"talley2010ph",'Not checked: "4. The licences marked unverified in F6."',"unverified",TALCR),
    p(FC,222,"jenkins2009roles",'Not checked: "4. The licences marked unverified in F6."',"unverified",""),
    p(FC,222,"lu2008dual",'Not checked: "4. The licences marked unverified in F6."',"unverified",""),
    p(FC,76,"gado2025machine",'"the saved Crossref and OpenAlex records agree with the entry" (bibliographic fields, not licence)',"not_about_this_work"),
]
FF="docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.fix.progress.md"
L+=[p(FF,24,"chan2009evidence",'"Next: ... licence sentences in the saved XML (F6)" (owed at that step)',"pending_or_owed",""),
    p(FF,37,"talley2010ph",'PubMed copyright tool: "Copyright 2010 Wiley-Liss, Inc.", no licence',"unverified",TALCR),
    p(FF,37,"garciamoreno2009adaptations",'PubMed copyright tool: "Copyright (c)2009 BioMed Central Ltd" (source PMC), no licence',"unverified",""),
    p(FF,38,"jenkins2009roles",'PubMed copyright tool: no statement (source not available)',"unverified",""),
    p(FF,38,"lu2008dual",'PubMed copyright tool: no statement (source not available)',"unverified",""),
    p(FF,39,"lowe2022human",'PubMed copyright tool: "Copyright (c) 2022 The Authors. Published by Elsevier Inc. All rights reserved."',"verified_already","Europe PMC XML: CC BY-NC-ND 4.0 sentence (line 48)"),
    p(FF,44,"chan2009evidence",'"F6 licence sentences searched in saved Europe PMC XML ...: Chan and Warwicker\'s sentence is in ... (PMC2770037, inside <license>)"',"verified_already"),
    p(FF,45,"yoon2022cathepsin",'licence sentence found in PMC9454093 XML (ccbylicense, by/4.0)',"verified_already"),
    p(FF,47,"persi2018systems",'licence sentence found in PMC6068141 XML',"verified_already"),
    p(FF,48,"lowe2022human",'licence sentence found in PMC9418908 XML; "All four word for word"',"verified_already"),
    p(FF,50,"garciamoreno2009adaptations",'XML of PMC2804283 has <permissions> with "Copyright (c)2009 BioMed Central Ltd" and no <license> element',"unverified",""),
    p(FF,69,"talley2010ph",'"Next: other routes for the licences named unverified (Crossref record of talley2010ph; PMC article pages)"',"pending_or_owed",TALCR),
    p(FF,74,"talley2010ph",'Crossref: one licence entry, "content-version": "vor", URL Wiley termsAndConditions#vor, start 2010-06-01; "So the version of record is under Wiley\'s terms and conditions, not an open licence; the terms page itself was not opened."',"unverified",TALCR),
    p(FF,82,"jenkins2009roles",'PMC page: "Author manuscript; available in PMC: 2012 Nov 4." and links "PMC Copyright notice"; it states no licence',"unverified",""),
    p(FF,87,"talley2010ph",'"talley2010ph moves from \\"unverified\\" to \\"Wiley\'s terms, not open, per Crossref; terms page not read\\""',"unverified",TALCR),
    p(FF,88,"jenkins2009roles",'"jenkins2009roles stays without a licence statement (author manuscript)"',"unverified",""),
    p(FF,88,"lu2008dual",'"lu2008dual unverified, routes tried: PubMed copyright tool (none), PMC page (human check), Europe PMC XML (HTTP 500 ...)"',"unverified",""),
    p(FF,118,"lu2008dual",'Done. Still open: "licence of lu2008dual unverified (addresses given for the owner)"',"unverified",""),
    p(FF,118,"talley2010ph",'Done. Still open: "Wiley\'s terms page for talley2010ph not read"',"pending_or_owed",TALCR),
    g(FF,157,"works held as abstracts in the pH compartment record (29 Europe PMC records)",'R3: "license present on 14 results (11 \\"cc by\\", 1 \\"cc by-nc\\", 2 \\"cc by-nc-nd\\"), absent on 15. Right." (index fields only)',"unverified"),
    p(FF,192,"lu2008dual",'Still open (record, section 10): "licence of lu2008dual unverified"',"unverified",""),
    p(FF,192,"talley2010ph",'Still open: "Wiley\'s terms page for talley2010ph not read"',"pending_or_owed",TALCR),
    p(FF,217,"gado2025machine",'"the saved Crossref and OpenAlex records agree" (bibliographic fields, not licence)',"not_about_this_work"),
    p(FF,263,"lu2008dual",'Still open (record, sections 10, 10.1): "licence of lu2008dual unverified"',"unverified",""),
    p(FF,264,"talley2010ph",'Still open: "Wiley\'s terms page for talley2010ph not read"',"pending_or_owed",TALCR),
]
