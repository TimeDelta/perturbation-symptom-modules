K="dated_record"
W={
 "bord":("Bordbar et al. 2011, BMC Syst Biol, iAB-RBC-283","10.1186/1752-0509-5-110","21749716"),
 "kunk":("Kunert-Keil et al. 2006, BMC Genomics, tissue distribution","10.1186/1471-2164-7-159","16787531"),
 "par25":("Park et al. 2025, Glia, suppression","10.1002/glia.70068","40708193"),
 "zhe":("Zheng et al. 2015, Neuron, time-resolved","10.1016/j.neuron.2015.09.043","26494277"),
 "mcg":("McGoldrick et al. 2018, Nature, opening of TRPV6 (author manuscript PMC5854407)","10.1038/nature25182","29258289"),
 "cat11":("Catterall 2011, Cold Spring Harb Perspect Biol 3:a003947 (review)","10.1101/cshperspect.a003947","21746798"),
 "lis":("Lis et al. 2007, Curr Biol, CRACM","10.1016/j.cub.2007.03.065","17442569"),
 "na":("Na et al. 2009, Am J Physiol Renal, A563T","10.1152/ajprenal.90771.2008","19261737"),
 "pra":("Prakriya et al. 2006, Nature, Orai1","10.1038/nature05122","16921383"),
 "peng00":("Peng et al. 2000, BBRC, human CaT1","10.1006/bbrc.2000.3716","11097838"),
 "hal":("Hallam et al. 1984, Biochem J","10.1042/bj2210897","6433890"),
 "par20":("Park et al. 2020, J Chem Neuroanat","10.1016/j.jchemneu.2020.101767","32061997"),
 "jang":("Jang et al. 2012, Arch Pharm Res, quantitative","10.1007/s12272-012-1016-8","23139135"),
 "raim":("Raimondo et al. 2015, Front Cell Neurosci, ion dynamics","10.3389/fncel.2015.00419","26539081"),
 "silv":("Silver and Erecinska 1990, J Gen Physiol, intracellular Ca2+ in hypoxia","10.1085/jgp.95.5.837","2163431"),
}
def p(F,line,w,state,cls,second=""):
    t,d,pm=W[w]
    return dict(path=F,line=line,work=t,doi=d,pmid=pm,kind="published_work",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
def d(F,line,work,state,cls,second=""):
    return dict(path=F,line=line,work=work,doi="",pmid="",kind="dataset_or_database",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
HG="Human-GEM (SysBioChalmers) v2.0.1/v2.1.1"; UNI="UniProtKB reviewed entries (flat files)"
F="docs/records/2026-12/mar11311_calcium_channels_2026-12-08.md"
L=[d(F,81,HG,'"CC BY 4.0, verified." LICENSE.md at tag v2.1.1; data_sources.md gives "open" with no sentence',"verified_already","data_sources.md Human-GEM row: 'open'"),
   p(F,84,"bord",'"CC BY 2.0, as PubMed Central records it" (connector) + licence sentence in Europe PMC XML permissions',"verified_already","PubMed connector copyright tool: CC BY 2.0 URL"),
   p(F,85,"kunk",'"CC BY 2.0" (connector) + licence sentence in Europe PMC XML permissions',"verified_already","PubMed connector copyright tool: CC BY 2.0 URL"),
   p(F,86,"par25",'"CC BY 4.0, verified (corrected 8 December 2026 after the check; the first pass had left it unverified ...)"',"verified_already","connector copyright tool: '(c) 2025 The Author(s). GLIA published by Wiley' (no licence type)"),
   p(F,87,"zhe",'"CC BY 4.0, verified (corrected 8 December 2026 after the check ...)"',"verified_already","connector copyright tool: 'Copyright (c) 2015 The Authors. Published by Elsevier Inc. All rights reserved.'"),
   p(F,88,"mcg",'Licence not returned ("not_available"); an author manuscript in PubMed Central. "Unverified"; Europe PMC fullTextXML HTTP 500/timeouts, "to repeat"; address for the owner doi.org/10.1038/nature25182',"unverified","Europe PMC isOpenAccess Y (not a licence sentence)"),
   p(F,89,"cat11",'abstract only; "Copyright (c) 2011 Cold Spring Harbor Laboratory Press; all rights reserved" (rights line from connector; no licence)',"unverified",""),
   p(F,89,"na",'abstract only; "Copyright (c) 2009, American Physiological Society" (rights line; no licence)',"unverified",""),
   p(F,89,"lis",'abstract only; Lis 2007: "not available"',"unverified",""),
   p(F,90,"pra",'abstract only; "Others: not available from the tool."',"unverified",""),
   p(F,90,"peng00",'abstract only; "Others: not available from the tool."',"unverified",""),
   p(F,90,"hal",'abstract only (PMC1144121 not requested); "Others: not available from the tool."',"unverified",""),
   p(F,90,"par20",'abstract only; "Copyright (c) 2020 Elsevier B.V. All rights reserved." (rights line)',"unverified",""),
   p(F,90,"jang",'abstract only; "Others: not available from the tool."',"unverified",""),
   d(F,91,UNI,'"CC BY 4.0, verified, from the footer of each file"',"verified_already","data_sources.md UniProt rows"),
   p(F,92,"raim",'"as those notes record: CC BY" (references.bib note: "CC BY, verified from the article\'s permissions block")',"verified_already","references.bib raimondo2015ion note: CC BY verified from permissions block"),
   p(F,92,"silv",'"as those notes record: ... CC BY-NC-SA 4.0 by the publisher\'s retrospective licence"',"verified_already","references.bib silver1990intracellular note: PMC2216343 JATS permissions, CC BY-NC-SA 4.0 after six months"),
   p(F,558,"mcg",'fullTextXML for PMC5854407 (McGoldrick 2018) answered HTTP 500 and timed out, "so that address is still to repeat"',"pending_or_owed",""),
   p(F,577,"mcg",'"Licence left unverified, with the address for the owner: McGoldrick et al. 2018 ... isOpenAccess: Y, which is not a licence sentence"',"unverified",""),
   p(F,580,"par25",'"Park et al. 2025 and Zheng et al. 2015, unverified in the first version, are verified (CC BY 4.0 each; section 1)."',"verified_already",""),
   p(F,580,"zhe",'"Park et al. 2025 and Zheng et al. 2015, unverified in the first version, are verified (CC BY 4.0 each; section 1)."',"verified_already",""),
   d(F,601,HG,'"docs/data_sources.md, Human-GEM row: the licence cell reads \\"open\\"; the sentence is in section 1 above."',"verified_already","data_sources.md: 'open'"),
   p(F,665,"zhe",'"Zheng et al. 2015 and Park et al. 2025 are CC BY 4.0"',"verified_already",""),
   p(F,665,"par25",'"Zheng et al. 2015 and Park et al. 2025 are CC BY 4.0"',"verified_already",""),
   p(F,665,"bord",'"Bordbar et al. 2011 and Kunert-Keil et al. 2006 have their CC BY 2.0 sentence and a second source"',"verified_already",""),
   p(F,665,"kunk",'"Bordbar et al. 2011 and Kunert-Keil et al. 2006 have their CC BY 2.0 sentence and a second source"',"verified_already",""),
   p(F,667,"mcg",'"McGoldrick et al. 2018 stays unverified (transient failures only)."',"unverified",""),
   p(F,690,"mcg",'"Still open after the correction: the licence of McGoldrick et al. 2018 (Europe PMC fullTextXML for PMC5854407 to repeat)"',"pending_or_owed",""),
   dict(path=F,line=501,work="antibody specificity (CACNA/TRPV rows)",doi="",pmid="",kind="web_page_or_other",current_state='"antibody specificity unverified" (about content)',state_class="not_about_this_work",second_source_recorded="",kind_of_file=K),
]
FC="docs/records/2026-12/mar11311_calcium_channels_2026-12-08.check.md"
L+=[p(FC,89,"zhe",'"Two licences the record leaves unverified can now be verified" -> Zheng 2015 sentence quoted, CC BY 4.0',"verified_already","connector copyright tool: Elsevier 'All rights reserved' (PubMed)"),
    p(FC,89,"par25",'"Two licences the record leaves unverified can now be verified" -> Park 2025 sentence quoted, CC BY 4.0',"verified_already","connector: '(c) 2025 The Author(s). GLIA published by Wiley' (no licence type)"),
    p(FC,97,"bord",'CC BY 2.0 licence sentence "the record did not have, and a second source beside the connector\'s copyright tool"',"verified_already","connector: CC BY 2.0 URL"),
    p(FC,97,"kunk",'CC BY 2.0 licence sentence "the record did not have, and a second source beside the connector\'s copyright tool"',"verified_already","connector: CC BY 2.0 URL"),
    p(FC,102,"mcg",'"McGoldrick et al. 2018 (PMC5854407): HTTP 500 at 03:18 UTC, transient; still unverified, to repeat."',"unverified",""),
    d(FC,103,HG,'"The record\'s Human-GEM and UniProt licence sentences are confirmed where it says they were read"',"verified_already",""),
    d(FC,103,UNI,'"The record\'s Human-GEM and UniProt licence sentences are confirmed where it says they were read"',"verified_already",""),
    p(FC,104,"cat11",'"The copyright-tool statements it quotes for the other papers are as the tool returns them." (rights line only)',"unverified",""),
    p(FC,104,"na",'"The copyright-tool statements it quotes for the other papers are as the tool returns them." (rights line only)',"unverified",""),
    p(FC,104,"par20",'"The copyright-tool statements it quotes for the other papers are as the tool returns them." (rights line only)',"unverified",""),
    p(FC,104,"lis",'"... as the tool returns them." (tool: not available)',"unverified",""),
    p(FC,225,"mcg",'"PMC5854407\'s fullTextXML again answered HTTP 500 ... so McGoldrick et al. 2018\'s licence is still unverified"',"unverified",""),
]
FCP="docs/records/2026-12/mar11311_calcium_channels_2026-12-08.check.progress.md"
L+=[d(FCP,5,HG,'"LICENSE.md heading confirmed."',"verified_already",""),
    d(FCP,9,UNI,'"CC BY 4.0 footer ... confirmed"',"verified_already",""),
]
for w,s in [("mcg","not_available"),("cat11","rights line"),("na","rights line"),("lis","not available"),("par20","rights line")]:
    L.append(p(FCP,11,w,f'"PubMed copyright tool re-run: statements for ... are as the record gives them" ({s}; no licence)',"unverified",""))
for w in ["zhe","par25","bord","kunk"]:
    L.append(p(FCP,11,w,'"PubMed copyright tool re-run ... Next: try Europe PMC fullTextXML for the licence sentences" (owed at that step)',"pending_or_owed",""))
L+=[p(FCP,13,"kunk",'licence-p "This is an Open Access article distributed under the terms of the Creative Commons Attribution License (.../by/2.0)..."',"verified_already",""),
    p(FCP,14,"zhe",'"So the record\'s \\"Licence unverified\\" for Zheng 2015 can now be verified: CC BY 4.0."',"verified_already",""),
    p(FCP,15,"bord",'"same BMC CC BY 2.0 sentence"',"verified_already",""),
    p(FCP,16,"par25",'"So CC BY 4.0, verifiable."',"verified_already",""),
    p(FCP,17,"mcg",'"PMC5854407 (McGoldrick 2018) HTTP 500 at 03:18:14Z, transient, to repeat; licence still unverified."',"unverified",""),
]
FP="docs/records/2026-12/mar11311_calcium_channels_2026-12-08.progress.md"
L+=[d(FP,19,HG,'LICENSE.md at v2.1.1: "Creative Commons Attribution 4.0 International Public License"',"verified_already",""),
    dict(path=FP,line=85,work="all sources of the MAR11311 pass (licences not yet looked up at this step)",doi="",pmid="",kind="published_work",current_state='"Next: licences (copyright tool), ..."',state_class="pending_or_owed",second_source_recorded="",kind_of_file=K),
    d(FP,103,UNI,'Licence in file: "Distributed under the Creative Commons Attribution (CC BY 4.0) License"',"verified_already",""),
    p(FP,105,"kunk",'"Copyright tool: Kunert-Keil 2006 and Bordbar 2011 CC BY 2.0 (PMC)" (index field at this step)',"unverified","record line 85: licence sentence later read in Europe PMC XML"),
    p(FP,105,"bord",'"Copyright tool: Kunert-Keil 2006 and Bordbar 2011 CC BY 2.0 (PMC)" (index field at this step)',"unverified","record line 84: licence sentence later read in Europe PMC XML"),
    p(FP,105,"par25",'Park 2025 "(c) 2025 The Author(s). GLIA published by Wiley" no licence type returned (unverified)',"unverified","record line 86: later verified CC BY 4.0 from XML permissions"),
    p(FP,106,"cat11",'Catterall 2011 "all rights reserved" (copyright tool)',"unverified",""),
    p(FP,106,"na",'Na 2009 "(c) APS" (copyright tool)',"unverified",""),
]
for w in ["mcg","lis","pra","peng00","hal","jang"]:
    L.append(p(FP,106,w,'Copyright tool: "... others not available."',"unverified",""))
L+=[p(FP,183,"zhe",'"Licence elements (JATS permissions): Zheng 2015 CC BY 4.0"',"verified_already",""),
    p(FP,183,"par25",'"Park 2025 CC BY 4.0 (after one repeat of a timeout)"',"verified_already",""),
    p(FP,183,"bord",'"Bordbar 2011 and Kunert-Keil 2006 CC BY 2.0 with the BMC sentence"',"verified_already",""),
    p(FP,183,"kunk",'"Bordbar 2011 and Kunert-Keil 2006 CC BY 2.0 with the BMC sentence"',"verified_already",""),
    p(FP,184,"mcg",'"PMC5854407 HTTP 500 at 03:42 and timed out at 03:45 UTC: transient, still unverified."',"unverified",""),
    p(FP,231,"mcg",'"Still open: McGoldrick 2018 licence (PMC5854407 fullTextXML HTTP 500 ...; to repeat)"',"pending_or_owed",""),
]
FR2="docs/records/2026-12/mar11311_calcium_channels_2026-12-08.recheck.md"
for w in ["bord","kunk","par25","zhe"]:
    L.append(p(FR2,90,w,'"Licences: the four sentences are in the permissions element of the saved XML ..., word for word"',"verified_already",""))
L+=[p(FR2,92,"mcg",'"McGoldrick stays unverified with its routes and address named. Correct."',"unverified",""),
    p(FR2,159,"mcg",'"Still to repeat, from earlier rounds: .../PMC5854407/fullTextXML (transient failures; McGoldrick 2018\'s licence)"',"pending_or_owed",""),
    p(FR2,277,"mcg",'"Carried from round 1 and still open, as the record says: McGoldrick 2018\'s licence unverified"',"unverified",""),
]
