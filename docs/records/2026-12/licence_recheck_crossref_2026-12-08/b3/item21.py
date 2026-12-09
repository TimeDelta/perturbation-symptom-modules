import csv,os
K="dated_record"
D="/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/b3"
B={}
for r in csv.reader(open(os.path.join(D,"item21_bib.tsv")),delimiter="\t"):
    k,au,yr,jn,doi,pmid,lf,ft=r
    B[k]=dict(work=f"{au} {yr}, {jn}",doi=doi,pmid=pmid,lf=lf,ft=ft)
B["chen2023cryo"]["ft"]="FULL"
B["dode2005"]=dict(work="Dode 2005, J Biol Chem, SPCA1 kinetics vs SERCA1a",doi="10.1074/jbc.m506181200",pmid="16192278",lf="(no entry drafted)",ft="ABS")
B["burns1998"]=dict(work="Burns 1998, BBA 1406(3):274-82, choline oxidation in MADD (abstract; no entry drafted)",doi="",pmid="9630673",lf="(no entry drafted)",ft="ABS")
ABS=[k for k in B if B[k]["ft"]=="ABS"]
FULL=["bong2024tmco1","mcgilvray2020er","yang2022ca2","chen2023cryo"]
FR="docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.md"
FC="docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.check.md"
def p(F,line,k,state,cls,second=""):
    b=B[k]
    return dict(path=F,line=line,work=b["work"],doi=b["doi"],pmid=b["pmid"],kind="published_work",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
def d(F,line,work,state,cls,second=""):
    return dict(path=F,line=line,work=work,doi="",pmid="",kind="dataset_or_database",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
UNI="UniProtKB (UniProt data licence)"; REA="Reactome v98 SBML exports (pathway data licence)"; HG="Human-GEM v2.0.1/v2.1.1 (model files)"
L=[]
# check.md
L+= [d(FC,13,UNI,'"two licences relied on with no sentence quoted" (blocking finding D)',"unverified","data_sources.md rows 59-62 name CC BY 4.0 (name only)"),
     d(FC,13,REA,'"two licences relied on with no sentence quoted" (blocking finding D)',"unverified","data_sources.md row 69 names CC0 (name only)"),
     d(FC,66,UNI,'Section 1 gives "CC BY 4.0, as docs/data_sources.md rows 59-62 record" ... "not re-read"; rows hold the licence name only, no sentence',"unverified","data_sources.md rows 59-62: CC BY 4.0 by name"),
     d(FC,66,REA,'"CC0, as docs/data_sources.md row 69 records" ... "not re-read"; no sentence in data_sources.md or label_source_review.md',"unverified","data_sources.md row 69: CC0 by name"),
     d(FC,72,UNI,"rest.uniprot.org/help/license: HTTP 500 three times; \"Transient, not a refusal; still to be repeated on the same host\"","pending_or_owed",""),
     d(FC,78,UNI,'"To fix: read and quote each sentence ... or name each licence as unverified with the routes tried."',"pending_or_owed",""),
     d(FC,78,REA,'"To fix: read and quote each sentence (... Reactome from its publications ...), or name each licence as unverified"',"pending_or_owed",""),
     d(FC,79,HG,'"Human-GEM\'s licence is confirmed (section 3 below)"',"verified_already",""),
     d(FC,166,HG,'Licences confirmed: Human-GEM LICENSE.md at tag v2.1.1 headed "Attribution 4.0 International"',"verified_already",""),
     d(FC,186,UNI,'Transient and outstanding: rest.uniprot.org/help/license (HTTP 500 three times)',"pending_or_owed",""),
     d(FC,187,UNI,'Refused and respected: ftp.uniprot.org/pub/databases/uniprot/LICENSE (robots)',"unverified",""),
]
for k in FULL:
    L.append(p(FC,80,k,'"as are the four article licence sentences" (confirmed)',"verified_already",f"Europe PMC licence field: {B[k]['lf']}"))
    L.append(p(FC,167,k,'"The licence sentences of Bong 2024, McGilvray 2020, Yang 2022 and Chen 2023 are in their saved full texts as quoted."',"verified_already",f"Europe PMC licence field: {B[k]['lf']}"))
for k in ABS:
    L.append(p(FC,131,k,'Minor finding 13: "Papers read as abstracts carry no licence sentence in the record, only Europe PMC\'s licence field in the bibliography notes."',"unverified",f"bib draft note: Europe PMC licence field {B[k]['lf']}"))
# record
L+= [d(FR,42,HG,'LICENSE.md at tag v2.1.1 headed "Attribution 4.0 International"; data_sources.md gives "open" with no sentence; "this is the sentence"',"verified_already","data_sources.md: 'open' (no sentence)"),
     d(FR,43,UNI,'"Verified from the provider\'s own paper" (UniProt 2021 NAR sentence); provider\'s licence page not read, HTTP 500 seven times, "transient, still to be repeated"',"verified_already","data_sources.md rows 59-62: CC BY 4.0 by name"),
     d(FR,44,REA,'"Unverified by this record" ... "every use of Reactome in this record ... rests on a licence named and not verified"; address for the owner https://reactome.org/license',"unverified","data_sources.md row 69: CC0 by name, no sentence"),
     dict(path=FR,line=45,work="all papers of the item 21 record (abstract-only ones carry the Europe PMC licence field only; listed one by one at line 1848)",doi="",pmid="",kind="published_work",kind_of_file=K,**dict(zip(("current_state","state_class","second_source_recorded"),('Papers row: "PubMed connector ..., Europe PMC REST for confirmation and licence field | per paper, in section 10" (applies to every paper of the record; licence by Europe PMC field only for abstracts)',"unverified","see bib draft notes (Europe PMC licence field)")))),
     d(FR,758,REA,'"Reactome\'s licence sentence, which is unverified (section 1 lists the four routes tried; the owner\'s address is https://reactome.org/license)" (owed)',"pending_or_owed","data_sources.md row 69: CC0"),
     d(FR,759,UNI,'"and UniProt\'s licence page, whose sentence is so far read only in the provider\'s 2021 paper" (owed)',"pending_or_owed","UniProt 2021 NAR sentence (CC BY 4.0)"),
     d(FR,821,UNI,'rest.uniprot.org/help/license HTTP 500 x7, help/search HTTP 500; "to be repeated on the same host"',"pending_or_owed",""),
     d(FR,824,REA,'Refused by robots (respected): https://reactome.org/license; GitHub readme 403',"unverified",""),
     p(FR,967,"rokka2009pxmp2",'"Rokka et al. 2009 (PMID 19352492, abstract; CC BY, PMC2662417)" (licence named from Europe PMC field; abstract only)',"unverified","bib draft note: Europe PMC licence field 'cc by'; isOpenAccess Y"),
     p(FR,518,"bong2024tmco1",'licence sentence in the article: "This article is licensed under a Creative Commons Attribution 4.0 International License"',"verified_already","Europe PMC licence field cc by"),
     p(FR,529,"mcgilvray2020er",'licence sentence: "This article is distributed under the terms of the Creative Commons Attribution License ..."',"verified_already","Europe PMC licence field cc by"),
     p(FR,538,"yang2022ca2",'licence sentence: "This article is licensed under a Creative Commons Attribution 4.0 International License"',"verified_already","Europe PMC licence field cc by"),
     p(FR,1117,"chen2023cryo",'licence sentence in the article: "distributed under the terms of the Creative Commons Attribution-NonCommercial license"',"verified_already","Europe PMC licence field cc by-nc"),
     d(FR,1137,UNI,'"The licences (corrected 8 December 2026): UniProt\'s sentence is now quoted from the provider\'s 2021 paper"',"verified_already",""),
     d(FR,1138,REA,'"and Reactome\'s is unverified, with the routes tried (section 1)"',"unverified","data_sources.md row 69: CC0"),
     d(FR,1828,UNI,'"UniProt: verified from the provider\'s own paper"; licence page HTTP 500, "stays outstanding; it is to be asked again on the same host"',"verified_already",""),
     dict(path=FR,line=1832,work="UniProt Consortium 2021, Nucleic Acids Res 49(D1), UniProt: the universal protein knowledgebase in 2021",doi="10.1093/nar/gkaa1100",pmid="33237286",kind="published_work",current_state='"(the article is itself CC BY 4.0)" (licence of the paper stated without a quoted sentence)',state_class="unverified",second_source_recorded="",kind_of_file=K),
     d(FR,1837,REA,'"Reactome: unverified, every route open to the reader closed." ... "Whether the record\'s use of Reactome may stand on row 69 until then is the owner\'s or the session\'s to say"',"unverified","data_sources.md row 69: CC0, 'not contradicted ... not confirmed by a sentence'"),
     d(FR,1847,HG,'"Human-GEM\'s licence stands as section 1 quotes it (the check confirmed it)."',"verified_already",""),
]
for k in ABS:
    L.append(p(FR,1848,k,'"Papers read as abstracts ...: for these the record holds Europe PMC\'s licence field and no licence sentence."',"unverified",f"bib draft note: Europe PMC licence field {B[k]['lf']}"))
for k in FULL:
    L.append(p(FR,1850,k,'"the four full texts read carry their article\'s licence sentence (section 10 and 5.6)"',"verified_already",f"Europe PMC licence field {B[k]['lf']}"))
L.append(d(FC,76,UNI,'ftp.uniprot.org/pub/databases/uniprot/LICENSE: refused by the site\'s robots file; respected',"unverified",""))
FP="docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.progress.md"
L+= [p(FP,38,"bong2024tmco1",'Europe PMC: "licence field \\"cc by\\"" (field only at this step)',"unverified","record line 518: article sentence CC BY 4.0 (verified later)"),
     p(FP,39,"mcgilvray2020er",'Europe PMC: "cc by" (field only at this step)',"unverified","record line 529: article licence sentence (CC BY)"),
     p(FP,40,"yang2022ca2",'Europe PMC: "cc by" (field only at this step)',"unverified","record line 538: article sentence CC BY 4.0"),
     dict(path=FP,line=41,work="Li J et al. 2019, Nat Commun 10:1589, TMCO1-mediated Ca2+ leak in osteoblasts",doi="",pmid="30962442",kind="published_work",current_state='"(cc by; overlapping authors with Wang 2016)" (Europe PMC licence field only)',state_class="unverified",second_source_recorded="",kind_of_file=K),
     dict(path=FP,line=41,work="Wang J 2025, Biomolecules, TMCO1 review",doi="",pmid="40867644",kind="published_work",current_state='"Biomolecules review (cc by)" (Europe PMC licence field only)',state_class="unverified",second_source_recorded="",kind_of_file=K),
     p(FP,49,"bong2024tmco1",'"CC BY 4.0 sentence in the article"',"verified_already","Europe PMC field cc by"),
     p(FP,52,"mcgilvray2020er",'full text read, "(CC BY; ...)"',"verified_already","Europe PMC field cc by"),
     p(FP,52,"yang2022ca2",'full text read, "(CC BY 4.0; ...)"',"verified_already","Europe PMC field cc by"),
     d(FP,54,UNI,'NEXT ROUND owed reads: "UniProt and Reactome licence sentences at a provider page"',"pending_or_owed",""),
     d(FP,54,REA,'NEXT ROUND owed reads: "UniProt and Reactome licence sentences at a provider page"',"pending_or_owed",""),
     p(FP,84,"timney2016simple",'"(cc by-nc-sa, PMC5057280)" (Europe PMC licence field only)',"unverified","answers_item21_sheet_24_to_36_2026-12-08.md line 97 quotes the article's licence sentence (Attribution-Noncommercial-Share Alike 3.0 after six months)"),
     p(FP,89,"chen2023cryo",'licence sentence in article: "Creative Commons Attribution-NonCommercial license"',"verified_already","Europe PMC field cc by-nc"),
     d(FP,106,UNI,'ROUND 2 END STATE, still owed: "provider licence pages for UniProt/Reactome"',"pending_or_owed",""),
     d(FP,106,REA,'ROUND 2 END STATE, still owed: "provider licence pages for UniProt/Reactome"',"pending_or_owed",""),
     d(FP,112,UNI,'rest.uniprot.org/help/license HTTP 500 both (transient, outstanding); export header holds no licence statement',"pending_or_owed",""),
     d(FP,112,REA,'Held Reactome export header "holds no licence statement"',"unverified","data_sources.md row 69: CC0"),
     dict(path=FP,line=113,work="UniProt Consortium 2021, Nucleic Acids Res 49(D1), UniProt: the universal protein knowledgebase in 2021",doi="10.1093/nar/gkaa1100",pmid="33237286",kind="published_work",current_state='"(article itself CC BY 4.0)" (paper\'s own licence stated, no sentence quoted)',state_class="unverified",second_source_recorded="",kind_of_file=K),
     d(FP,113,UNI,"abstract sentence 'UniProt resources are available under a CC-BY (4.0) license' (provider's paper)","verified_already",""),
     d(FP,115,REA,'"So Reactome\'s licence is UNVERIFIED by this record: routes tried = ..."',"unverified","data_sources.md row 69: CC0"),
     d(FP,118,REA,'F END STATE Open: "Reactome licence unverified (owner to open https://reactome.org/license)"',"unverified","data_sources.md row 69: CC0"),
     d(FP,118,UNI,'F END STATE Open: "rest.uniprot.org/help/license transient, to be repeated"',"pending_or_owed",""),
]
FX="docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.recheck.md"
L+= [d(FX,34,REA,'"Reactome named unverified with four routes and the owner\'s address" ... "Resolved in the way CLAUDE.md asks."',"unverified","data_sources.md row 69: CC0 by name"),
     d(FX,34,UNI,'"UniProt quoted from the provider\'s 2021 paper"',"verified_already",""),
     d(FX,41,UNI,'UniProt 2021 paper holds "UniProt resources are available under a CC-BY (4.0) license" as quoted',"verified_already",""),
     d(FX,50,REA,'"origin/main holds no Reactome licence sentence anywhere (data_sources.md row 69 says \\"CC0\\" by name ...). So \\"unverified, routes tried, address for the owner\\" is the right state"',"unverified","data_sources.md row 69: CC0 by name; endosomal_nhe_literature_2026-11-07.md: 'neither was read on its licence page'"),
     d(FX,54,UNI,'"Still transient. rest.uniprot.org/help/license answered HTTP 500 ... It stays outstanding on the same host."',"pending_or_owed",""),
     dict(path=FX,line=107,work="UniProt Consortium 2021, Nucleic Acids Res 49(D1):D480-D489",doi="10.1093/nar/gkaa1100",pmid="33237286",kind="published_work",current_state='"No bibliography entry is drafted for UniProt Consortium 2021, though the UniProt licence now rests on it" (about the database licence and a missing bib entry, not the paper\'s licence)',state_class="not_about_this_work",second_source_recorded="",kind_of_file=K),
     d(FX,120,REA,'"Reactome\'s licence is unverified ... the owner\'s read of https://reactome.org/license is owed before those are filed as relied on."',"pending_or_owed","data_sources.md row 69: CC0 by name"),
     d(FX,127,UNI,'"Transient and outstanding: https://rest.uniprot.org/help/license, HTTP 500"',"pending_or_owed",""),
]
