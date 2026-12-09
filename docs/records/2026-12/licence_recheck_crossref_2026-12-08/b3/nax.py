K="dated_record"
W={"nol":("Noland et al. 2022, Nat Commun, Nax structure","10.1038/s41467-022-28984-4","35301303"),
   "mat":("Matsumoto et al. 2015, PLoS One, Nax channel","10.1371/journal.pone.0126109","25961826"),
   "sal":("Salgado-Mozo et al. 2023, J Neurosci, Nax in supraoptic neurons","10.1523/jneurosci.1203-23.2023","37783507"),
   "hiy24":("Hiyama 2024, Physiol Rep, brain sodium sensing (review)","10.14814/phy2.15970","38479999"),
   "grob":("Grob et al. 2004, J Neurosci, MnPO background Na+ permeability","10.1523/jneurosci.3720-03.2004","15102913"),
   "trem":("Tremblay et al. 2011, J Neurophysiol","10.1152/jn.00417.2010","21084682"),
   "hiy13":("Hiyama et al. 2013, Cell Metab, endothelin-3","10.1016/j.cmet.2013.02.018","23541371"),
   "gaut":("Gautron et al. 2001, Glia, Na-G","10.1002/1098-1136(200103)33:3<230::aid-glia1022>3.0.co;2-8","11241741"),
}
CR="Crossref record (saved c5a8fe3673543275.txt): one licence, version of record, from 6 June 2024, https://creativecommons.org/licenses/by-nc-sa/4.0/; Europe PMC core record: 'cc by-nc-sa', isOpenAccess N; PDF prints 'Copyright (c) 2023 the authors'"
def p(F,line,w,state,cls,second=""):
    t,d,pm=W[w]
    return dict(path=F,line=line,work=t,doi=d,pmid=pm,kind="published_work",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
def d(F,line,work,state,cls,second=""):
    return dict(path=F,line=line,work=work,doi="",pmid="",kind="dataset_or_database",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
F="docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md"
HPAF="Human Protein Atlas single-nucleus cluster-type file (rna_single_nuclei_cluster_type.tsv.zip) and the per-cluster file"
L=[p(F,29,"nol",'"Licence, verified on the article itself": CC BY 4.0 sentence; PubMed copyright tool returned no licence',"verified_already","PubMed copyright tool: no licence"),
   p(F,125,"mat",'"Licence, verified on the article" (saved XML): Creative Commons Attribution License, CC BY 4.0',"verified_already","PubMed copyright tool: CC BY 4.0"),
   p(F,195,"hiy24",'"Licence on the article: This is an open access article under the terms of the .../by/4.0/ License"',"verified_already",""),
   p(F,249,"sal",'"the licence is recorded from Europe PMC\'s metadata and not verified on a licence sentence" ... Crossref lists one licence for the version of record from 6 June 2024, by-nc-sa 4.0; "It is still metadata and not a licence sentence on the article, so \\"not verified on a licence sentence\\" stays."',"unverified",CR),
   d(F,356,HPAF,'"The licence row for this atlas file is in docs/data_sources.md; the README lists the per-cluster file\'s licence row as still owed a Fable verification, and this pass did not verify either"',"pending_or_owed","data_sources.md HPA row; hpa_cluster_type_classes_2026-12-03.md: HPA licence page CC BY 4.0"),
   p(F,582,"nol",'bib note: "Licence, on the article: This article is licensed under a Creative Commons Attribution 4.0 International License"',"verified_already",""),
   p(F,596,"mat",'bib note: "Licence, on the article: ... Creative Commons Attribution License" (CC BY 4.0)',"verified_already",""),
   p(F,610,"sal",'bib note: "LICENCE NOT VERIFIED on a licence sentence: the PDF prints \\"Copyright (c) 2023 the authors\\"; Europe PMC ... \\"cc by-nc-sa\\" ...; Crossref\'s record gives one licence for the version of record from 6 June 2024, .../by-nc-sa/4.0"',"unverified",CR),
   p(F,624,"hiy24",'bib note: "Licence, on the article: This is an open access article under the terms of the .../by/4.0/ License"',"verified_already",""),
   p(F,651,"grob",'bib note: ABSTRACT ONLY; Europe PMC core record license "cc by-nc-sa", isOpenAccess N (index field only; full text not read)',"unverified",""),
   p(F,697,"sal",'"Not read: ... the journal\'s licence page for Salgado-Mozo et al. 2023."',"unverified",CR),
   p(F,756,"sal",'Correction 3.6: Crossref record copied into pages folder; "\\"not verified on a licence sentence\\" stays"',"unverified",CR),
]
FC="docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.check.md"
L+=[p(FC,8,"nol",'"every licence relied on is on its article"',"verified_already",""),
    p(FC,34,"nol",'Licences row: "Noland 2022, Matsumoto 2015 and Hiyama 2024 each carry the CC BY 4.0 sentence quoted; the tool returns no licence for PMIDs 35301303 and 37783507"',"verified_already",""),
    p(FC,34,"mat",'Licences row: CC BY 4.0 sentence quoted; tool returns CC BY 4.0 for 25961826',"verified_already",""),
    p(FC,34,"hiy24",'Licences row: CC BY 4.0 sentence quoted',"verified_already",""),
    p(FC,34,"sal",'"Salgado-Mozo 2023 is named unverified with the routes tried (see 3.6)"; tool returns no licence for 37783507',"unverified",CR),
    p(FC,115,"sal",'"3.6 ... licence of Salgado-Mozo et al. 2023: a second metadata source was available" - Crossref vor by-nc-sa 4.0 from 6 June 2024; "It is still metadata and not a licence sentence on the article, so \\"not verified on a licence sentence\\" stays"',"unverified",CR),
]
FF="docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.fix.progress.md"
L+=[p(FF,27,"sal",'"Next: ... the Crossref page (3.6)" (owed at that step)',"pending_or_owed",CR),
    p(FF,35,"sal",'"Finding 3.6: the check\'s saved Crossref page ... re-read ... Its license list has one entry: content-version \\"vor\\", start 2024-06-06, delay-in-days 248, URL .../by-nc-sa/4.0/"',"unverified","Europe PMC 'cc by-nc-sa'; record keeps 'not verified on a licence sentence'"),
    p(FF,70,"sal",'"Still open ...: the licence of Salgado-Mozo 2023 stays unverified on a licence sentence"',"unverified",CR),
]
FP="docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.progress.md"
L+=[p(FP,8,"nol",'"Next: save Europe PMC fullTextXML of PMC8931054 (licence sentence)" (owed at that step)',"pending_or_owed",""),
    p(FP,9,"nol",'"for Noland it returned no licence -> verify on Europe PMC XML" (owed at that step)',"pending_or_owed",""),
    p(FP,9,"mat",'"connector copyright tool says CC BY 4.0 from PMC" (index field at that step)',"unverified","record line 125: sentence later verified in XML"),
    p(FP,12,"nol",'"Next: save Europe PMC XML copies of both (licence sentences ...)" (owed at that step)',"pending_or_owed",""),
    p(FP,12,"mat",'"Next: save Europe PMC XML copies of both (licence sentences ...)" (owed at that step)',"pending_or_owed",""),
    p(FP,13,"nol",'"Licence sentences present in both XMLs (CC BY 4.0 each)."',"verified_already",""),
    p(FP,13,"mat",'"Licence sentences present in both XMLs (CC BY 4.0 each)."',"verified_already",""),
    p(FP,19,"hiy24",'"Read Hiyama 2024 review in saved XML (CC BY 4.0, licence sentence in XML)."',"verified_already",""),
    p(FP,20,"sal",'"Europe PMC core record saved ...: isOpenAccess N, license \\"cc by-nc-sa\\"" (index field only)',"unverified",CR),
    p(FP,22,"sal",'"\\"Copyright (c) 2023 the authors\\" is the only rights line in the PDF; Europe PMC core record gives license \\"cc by-nc-sa\\", isOpenAccess N"',"unverified",CR),
]
FR="docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.recheck.md"
L+=[p(FR,29,"sal",'3.6 Crossref: "one licence entry, content-version \\"vor\\", start 2024-06-06, ... by-nc-sa/4.0/. \\"Not verified on a licence sentence\\" stays, correctly"',"unverified",CR),
    p(FR,49,"nol",'"both named sources with licence and place read" (still present)',"verified_already",""),
]
