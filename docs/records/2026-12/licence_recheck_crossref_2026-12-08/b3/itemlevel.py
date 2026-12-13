F="docs/records/2026-12/item_level_trial_effects_2026-12-05.progress.md"
K="dated_record"
W=[ # line, pmid, work, doi, licence as stated, source
 (173,"25917369","Hieronymus et al. 2016, Mol Psychiatry","10.1038/mp.2015.53","CC BY-NC-ND 4.0 (connector, from PMC). One source."),
 (174,"31521062","Lisinski et al. 2020, Neuropsychopharmacology","10.1038/s41386-019-0523-4","CC BY 4.0 (connector, from PMC). One source."),
 (175,"39568633","Hieronymus, Lisinski, Eriksson 2024, eClinicalMedicine","10.1016/j.eclinm.2024.102904","CC BY (Europe PMC); connector had none. One source."),
 (176,"34453057","Hieronymus et al. 2021, npj Schizophrenia","10.1038/s41537-021-00168-x","CC BY (Europe PMC)"),
 (176,"36681669","Boschloo et al. 2023, Transl Psychiatry","10.1038/s41398-022-02285-2","CC BY (Europe PMC)"),
 (177,"34124858","Peters et al. 2021, Brain Behav (lamotrigine)","10.1002/brb3.2222","CC BY-NC-ND (Europe PMC)"),
 (177,"23569381","Cazorla et al. 2013, Neuropsychiatr Dis Treat (asenapine)","10.2147/ndt.s38390","CC BY-NC (Europe PMC)"),
 (178,"42344568","Thase et al. 2026, Neuropsychiatr Dis Treat (lumateperone)","10.2147/ndt.s594893","CC BY-NC (Europe PMC)"),
 (178,"41948533","Papakostas et al. 2026, Neuropsychiatr Dis Treat (cariprazine)","","CC BY-NC (Europe PMC)"),
 (179,"41369302","Miura et al. 2026, Int Clin Psychopharmacol (lurasidone)","","CC BY-NC-ND (Europe PMC)"),
 (179,"35441931","Floden et al. 2022, CNS Drugs (esketamine)","","CC BY-NC (Europe PMC)"),
 (180,"24247740","Khan et al. 2014, Int Clin Psychopharmacol (vilazodone)","","CC BY-NC-ND 3.0 (connector)"),
 (180,"24172160","Montgomery et al. 2014, Int Clin Psychopharmacol (levomilnacipran)","","CC BY-NC-ND 3.0 (connector)"),
 (180,"28981857","Hopkins et al. 2018, Schizophr Bull","","CC BY-NC 4.0"),
 (181,"36073711","Hieronymus et al. 2022, World Psychiatry (letter)","10.1002/wps.21029",'no licence in either source; "(c) World Psychiatric Association"; free to read in PMC'),
 (181,"31059603","Boschloo et al. 2019, World Psychiatry","",'no licence in either source; "(c) World Psychiatric Association"; free to read in PMC'),
 (182,"32677051","Park et al. 2020, Acta Psychiatr Scand (ketamine)","",'"a U.S. Government work ... in the public domain in the USA" (connector)'),
 (183,"31303567","Hieronymus et al. 2019, Lancet Psychiatry","10.1016/s2215-0366(19)30216-0","all rights reserved, Elsevier"),
]
REC="item_level_trial_effects_2026-12-05.md section 9: 'Each licence in the tables is one index's field ... not the sentence on the article's own page'"
L=[]
for ln,pm,w,doi,lic in W:
    L.append(dict(path=F,line=ln,work=w,doi=doi,pmid=pm,kind="published_work",current_state=lic+" (index field only)",state_class="unverified",second_source_recorded=REC,kind_of_file=K))
    L.append(dict(path=F,line=184,work=w,doi=doi,pmid=pm,kind="published_work",current_state='"Each licence above is from one index\'s field, not read on the article page: to verify on the page before a table is copied into the repository."',state_class="pending_or_owed",second_source_recorded=f"line {ln}: {lic}",kind_of_file=K))
L.append(dict(path=F,line=170,work="the 18 PMIDs of the licence step (all works listed lines 173-183)",doi="",pmid="",kind="published_work",current_state='"Licences. PubMed connector\'s copyright tool (18 PMIDs) and, as second source, Europe PMC\'s REST search"',state_class="unverified",second_source_recorded="",kind_of_file=K))
L.append(dict(path=F,line=243,work="all sources of the item-level trial effects pass",doi="",pmid="",kind="published_work",current_state='Open for a later pass: "(4) read each licence sentence on its article page"',state_class="pending_or_owed",second_source_recorded=REC,kind_of_file=K))
