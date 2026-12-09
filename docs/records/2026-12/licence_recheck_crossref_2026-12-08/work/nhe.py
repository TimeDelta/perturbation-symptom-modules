import json
P="docs/records/2026-11/endosomal_nhe_literature_2026-11-07.md"
L=[]
def a(line, work, doi, kind, cur, cls, second="", pmid=""):
    L.append(dict(path=P,line=line,work=work,doi=doi.lower(),pmid=pmid,kind=kind,current_state=cur,state_class=cls,second_source_recorded=second,kind_of_file="dated_record"))
a(290,"All seventeen BibTeX entries of this record (licence summary)","", "published_work","'Licences. Verified where a route existed; named as unverified where not. Europe PMC's license field and PMC's copyright record were the two routes ...; neither is a licence sentence read on the publisher's page'","unverified")
a(294,"Nakamura 2005, Deane 2013, Ohgaki 2008 and Gao 2025 (licence summary)","", "published_work","'Europe PMC reports a licence but isOpenAccess: N for Nakamura 2005 (cc by), Deane 2013 (cc by-nc-sa), Ohgaki 2008 (cc by) and Gao 2025 (cc by-nc) ... none of those four should be reproduced beyond quotation until a licence sentence is read on the publisher's page'","unverified")
E=[(403,"Nakamura et al. 2005, J Biol Chem (nakamura2005fournhe)","10.1074/jbc.M410041200","15522866","'Licence \"cc by\" by Europe PMC's metadata but isOpenAccess N, a combination not reconciled, so treat the licence as unverified until read on the publisher's page'"),
(416,"Ohgaki et al. 2008, J Biol Chem (ohgaki2008rack1)","10.1074/jbc.M705146200","18057008","'Licence \"cc by\" by Europe PMC's metadata but isOpenAccess N, so unverified'"),
(430,"Morrow et al. 2008, Science (morrow2008autismloci)","10.1126/science.1157657","18621663","'No licence metadata in PubMed or PMC'"),
(444,"Garbern et al. 2010, Brain (garbern2010slc9a6tau)","10.1093/brain/awq071","20395263","'Not open: \"All rights reserved\" by PMC's copyright record (Oxford University Press ...)' (copyright record only; the record's summary says no licence sentence was read)"),
(458,"Deane et al. 2013, J Neurosci (deane2013nhe6spines)","10.1523/JNEUROSCI.2583-12.2013","23303939","'Licence \"cc by-nc-sa\" by Europe PMC's metadata but isOpenAccess N, and PMC records only \"Copyright (c) 2013 the authors\", so unverified'"),
(472,"Ouyang et al. 2013, Neuron (ouyang2013nhe6trkb)","10.1016/j.neuron.2013.07.043","24035762","'Not open: \"Copyright (c) 2013 Elsevier Inc. All rights reserved.\" by PMC's copyright record' (copyright record only)"),
(485,"Kondapalli et al. 2013, Nat Commun (kondapalli2013nhe9)","10.1038/ncomms3510","24065030","'Open access by Europe PMC's isOpenAccess flag; no licence type in the metadata, so the licence itself is unverified'"),
(499,"Kucharava et al. 2020, Sci Rep (kucharava2020nhe6hearing)","10.1038/s41598-020-60262-5","32107410","'Open access, licence CC BY by Europe PMC's metadata, not read on the page'"),
(513,"Lizarraga et al. 2021, Sci Transl Med (lizarraga2021csipscneurons)","10.1126/scitranslmed.aaw0682","33568516","'No licence metadata in Europe PMC and isOpenAccess N'"),
(527,"Pescosolido et al. 2021, J Neurosci (pescosolido2021nhe6lysosome)","10.1523/JNEUROSCI.1244-20.2021","34526390","'Open access, licence CC BY by Europe PMC's metadata, not read on the page'"),
(541,"Lee et al. 2022, Brain (lee2022nhe6ratlysosome)","10.1093/brain/awab467","34928329","'Not open: \"All rights reserved\" by PubMed's copyright record (Oxford University Press ...)' (copyright record only)"),
(553,"Ilie et al. 2019, Neurobiol Dis (ilie2019slc9a6gain)","10.1016/j.nbd.2018.10.002","30296617","'Not open: \"Copyright (c) 2018 Elsevier Inc. All rights reserved.\"' (copyright record only)"),
(566,"Gao et al. 2025, Biochim Biophys Acta Mol Basis Dis (gao2025nhe6trkbagonist)","10.1016/j.bbadis.2024.167529","39341363","'Licence \"cc by-nc\" by Europe PMC's metadata but isOpenAccess N, so unverified'"),
(579,"Lasky-Su et al. 2008, Am J Med Genet B (laskysu2008adhdgwas)","10.1002/ajmg.b.30867","18821565","'No licence metadata; \"Copyright 2008 Wiley-Liss, Inc.\" by PubMed's copyright record'"),
(593,"Markunas et al. 2010, Psychiatr Genet (markunas2010slc9a9adhd)","10.1097/YPG.0b013e3283351209","20032819","'No licence metadata; \"(c) 2010 Wolters Kluwer Health | Lippincott Williams & Wilkins.\" by PMC's copyright record'"),
(606,"Zhang-James et al. 2019, Atten Defic Hyperact Disord (zhangjames2019slc9a9network)","10.1007/s12402-018-0281-x","30927234","'No licence metadata in PubMed or Europe PMC'")]
for ln,w,d,pm,cur in E:
    a(ln,w,d,"published_work",cur,"unverified",pmid=pm)
a(617,"UniProt Q92581 and Q8IVB4","", "dataset_or_database","'the licence of each still needs verifying ... (UniProt's terms are CC BY 4.0 and Reactome's CC0 by their own statements, but neither was read on its licence page in this pass, so both are unverified here)'","unverified",second="docs/data_sources.md line 59 (UniProtKB 'CC BY 4.0', bare)")
a(617,"Reactome R-HSA-425986","", "dataset_or_database","'Reactome's CC0 by their own statements, but neither was read on its licence page in this pass, so both are unverified here'","unverified",second="docs/data_sources.md line 69 (Reactome 'CC0', bare)")
json.dump(L,open("nhe.json","w"),indent=1)
print(len(L))
