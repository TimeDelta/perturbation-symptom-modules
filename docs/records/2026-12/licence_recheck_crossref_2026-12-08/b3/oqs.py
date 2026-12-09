K="dated_record"
F="docs/records/2026-12/owner_question_sheet_2026-12-08.md"
def p(line,work,doi,pmid,state,cls,second=""):
    return dict(path=F,line=line,work=work,doi=doi,pmid=pmid,kind="published_work",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
def d(line,work,state,cls,second=""):
    return dict(path=F,line=line,work=work,doi="",pmid="",kind="dataset_or_database",current_state=state,state_class=cls,second_source_recorded=second,kind_of_file=K)
REA="Reactome v98 SBML exports (pathway data licence)"
L=[p(1106,"Diel et al. 2006, J Biol Chem (read through Consensus)","","",'No. 65: "withdrawn to what the abstracts and Crossref records hold" (about the Consensus full-text route, not a licence)',"not_about_this_work"),
   d(1221,REA,'Heading "3.2 Row 9.151 step (3): the Golgi pair, the nine proposed rows of sheet question 32 and Reactome\'s licence"',"pending_or_owed","data_sources.md row 69: CC0 by name"),
   d(1411,REA,'No. 83: "For the owner to open: https://reactome.org/license. Whether the record\'s use of Reactome may stand on row 69 until then is the owner\'s or the session\'s to say"',"unverified","data_sources.md row 69: CC0 by name"),
   d(1413,REA,'"Reactome\'s licence is \\"Unverified by this record\\" ... \\"Until it is read, every use of Reactome in this record ... rests on a licence named and not verified.\\""',"unverified","data_sources.md row 69: CC0 by name"),
   d(1416,REA,'What waits on it: "the owner\'s read of https://reactome.org/license is owed before those are filed as relied on"',"pending_or_owed","data_sources.md row 69: CC0 by name"),
   d(1519,"BRENDA release 2026.1 (full release, owner-supplied)",'"That is an engineering and record step, not a new licence question."',"not_about_this_work"),
   d(1750,"pH-optimum predictor software and data (EpHod, OphPred, CatOpt, pHoptNN, Seq2pHopt)",'No. 102 context and options: "MIT code, CC BY data and weights" (EpHod); OphPred "non-commercial" (PolyForm Noncommercial 1.0.0); CatOpt and Seq2pHopt GPL-3.0; pHoptNN deposit CC BY 4.0, Apache 2.0, MIT, CC BY-NC-SA 4.0 for AlphaFold3 models (licences as named by the record)',"verified_already","ph_optimum_predictors_2026-12-07.md section 1.1 and correction C-2"),
   d(1760,"pH-optimum predictor software (licence wording)",'"Its licence wording was corrected on 8 December 2026 (C-2; section 9 line 824)."',"verified_already"),
   d(1806,"pH-optimum predictor models (licences marked unverified, OpHReda among them)",'Option: "read the full text of zhang2025advancing and the licences marked unverified before any choice among models"',"pending_or_owed","ph_optimum_predictors_2026-12-07.md line 599: OpHReda's is unverified"),
   d(1809,"OpHReda (zhang2025advancing, J Chem Inf Model 2025, PMID 40418030) code licence",'"Seq2pHopt\'s and Venus-DREAM\'s licences were read on 8 December 2026; OpHReda\'s is still unverified."',"unverified","ph_optimum_predictors_2026-12-07.md line 711: no repository address read"),
   d(1809,"Seq2pHopt and Venus-DREAM code licences",'"Seq2pHopt\'s and Venus-DREAM\'s licences were read on 8 December 2026"',"verified_already"),
]
HU=("Huhn et al. 2019, Lancet 394:939-951, 32 oral antipsychotics (article and its appendix mmc1)","10.1016/s0140-6736(19)31135-3","31303314")
HUV="treatment_data_g3_check_recheck_2026-12-08.md section 7: article CC BY 4.0 by two independent routes; verified on Fable 4 Dec 2026 (ternary_labels_design_2026-12-04.md); appendix 'states no licence or copyright terms of its own'"
def hu(line,state,cls): return p(line,HU[0],HU[1],HU[2],state,cls,HUV)
L+=[p(2531,"no-derivatives articles (figures to digitise, G3 record question 6)","","",'No. 149: "Whether figures under no-derivatives licences may be digitised." (a question of permitted use under a licence, not of verifying one)',"not_about_this_work"),
    hu(2545,'No. 150: "the licence question is closed for the article (CC BY 4.0) and open for the appendix"',"unverified"),
    hu(2547,'"The appendix that holds the per-compound values \\"states no licence of its own\\""',"unverified"),
    hu(2564,'"Huhn et al. 2019\'s article is CC BY 4.0 by two independent routes ...; its appendix \\"states no licence or copyright terms of its own\\""',"unverified"),
    hu(2798,'No. 166: "one licence it called unverified was verified" (Huhn 2019 article, per the G3 check-recheck record)',"verified_already"),
    p(2840,"the works of section 4 whose licences are left unverified (Nos. 171, 172, 204, 208, 209 and others)","","",'Section 4 intro: "pages or copies for the owner to open, licences left unverified, ..."',"unverified"),
    p(2877,"McGoldrick et al. 2018, Nature, opening of TRPV6 (author manuscript PMC5854407)","10.1038/nature25182","29258289",'No. 171: "Licence left unverified, with the address for the owner"; context l.88 "Unverified"; Europe PMC fullTextXML to repeat',"unverified","Europe PMC isOpenAccess Y 'is not a licence sentence'"),
]
G=[("Lissandron 2010, PNAS","10.1073/pnas.1004702107","20439740","\"the terms of the PNAS open access option in 2010\""),
   ("Pinton 1998, EMBO J","10.1093/emboj/17.18.5298","9736609",""),
   ("Sepulveda 2009, J Neurosci","10.1523/jneurosci.2014-09.2009","19793975","\"which of the rights line and the \\\"cc by-nc-sa\\\" field holds\""),
   ("Van Baelen 2004, BBA","10.1016/j.bbamcr.2004.08.018","15590060",""),
   ("Cifuentes 2001, Cell Signal","10.1016/s0898-6568(01)00132-2","11369517",""),
   ("Aulestia 2015, Biochem J","10.1042/bj20141358","25511127",""),
   ("Greotti 2019, Cell Calcium","10.1016/j.ceca.2019.02.005","30822648","\"cc by-nc-nd\" field"),
   ("Li 2013, Neurosignals","10.1159/000350471","23796968","\"cc by-nc\" field"),
   ("Zatti 2006, Cell Calcium","10.1016/j.ceca.2006.03.002","16620965",""),
   ("Brunello 2009, J Cell Mol Med","10.1111/j.1582-4934.2009.00755.x","19382908","")]
for w,doi,pm,extra in G:
    L.append(p(2891,w,doi,pm,'No. 172: "Addresses for the owner to open, for each licence named unverified above" '+(extra and "("+extra+")"),"unverified","golgi_calcium_pair_2026-12-08.md section 8 licence table"))
SAL=("Salgado-Mozo et al. 2023, J Neurosci 43(49):8306-8316","10.1523/jneurosci.1203-23.2023","37783507")
CRS="Crossref record: one licence, version of record, from 6 June 2024, by-nc-sa 4.0; Europe PMC 'cc by-nc-sa'; PDF 'Copyright (c) 2023 the authors'"
L+=[p(2978,*SAL,'No. 204: "So the licence is recorded from Europe PMC\'s metadata and not verified on a licence sentence"',"unverified",CRS),
    p(2980,*SAL,'Context: Crossref lists one licence for the version of record from 6 June 2024 ...: "It is still metadata and not a licence sentence on the article, so \\"not verified on a licence sentence\\" stays."',"unverified",CRS),
    p(2984,*SAL,'"The Crossref record was added after the independent check ...; the licence stays \\"not verified on a licence sentence\\". Not answered."',"unverified",CRS),
    p(3066,"Bayewitch et al. 1998, FASEB J 12(11):1019-25","","",'No. 180: closed by every route tried (... OpenAlex, Crossref, the publisher\'s page 403) (full-text access, not licence)',"not_about_this_work"),
    d(3081,"UniProt live service (release headers)",'No. 181: "The licence answer\'s headers read x-uniprot-release ... Those headers were not saved" (about the release number, not the licence)',"not_about_this_work"),
    d(3147,"Venus-DREAM code (github.com/zhangliang-sys/Venus-DREAM, commit 6ca05cf3)",'No. 185: "whether Venus-DREAM\'s README statement, with no licence text in the repository, counts as a verified licence"; recorded as "MIT by the README\'s statement only", not as verified',"unverified"),
]
TAL=("Talley and Alexov 2010, Proteins (talley2010ph)","10.1002/prot.22786","20589630")
GAR=("Garcia-Moreno 2009, J Biol (garciamoreno2009adaptations)","10.1186/jbiol199","20017887")
JEN=("Jenkins 2009, Cell Signal (jenkins2009roles; author manuscript)","10.1016/j.cellsig.2009.01.026","19385042")
for line in (3194,3196,3677):
    L.append(p(line,*TAL,'No. 188: talley2010ph "not an open licence" (Crossref\'s licence entry is Wiley\'s terms and conditions); saved quotations "carry no open licence that was read"',"unverified","Crossref licence entry: Wiley terms and conditions (as the record states)"))
    L.append(p(line,*GAR,'No. 188: garciamoreno2009adaptations "Copyright (c)2009 BioMed Central Ltd" and no licence element; "carry no open licence that was read"',"unverified",""))
    L.append(p(line,*JEN,'No. 188: jenkins2009roles "no licence stated" (author manuscript); "carry no open licence that was read"',"unverified",""))
GAD=("Gado et al. 2025, Nat Mach Intell 7(5):716-729, EpHod (gado2025machine); OSTI accepted manuscript","10.1038/s42256-025-01026-6","")
L+=[p(3211,*GAD,'No. 189: "the accepted manuscript saved from OSTI states no reuse licence"; whether the copy is committed "is not decided here"',"unverified","OSTI record journal_type AM; US Government licence wording only"),
    p(3213,*GAD,'"The manuscript states no reuse licence: its only licence wording is that the US Government retains a licence ..."',"unverified",""),
    p(3276,*GAD,'No. 210: "it is not the typeset article, and it states no reuse licence (section 1.1)"; publisher\'s page closed by robots',"unverified",""),
    p(3678,*GAD,'Section 6.25 repeat of No. 189: "the accepted manuscript saved from OSTI states no reuse licence"',"unverified",""),
]
WIE=("Wieland et al. 2021, Curr Opin Syst Biol, On structural and practical identifiability (arXiv:2102.05100v2)","10.1016/j.coisb.2021.03.005","")
LIJ=("Li and Janson 2024, NeurIPS 37, Optimal ablation for interpretability (arXiv abstract page)","10.52202/079017-3468","")
WIES="references.bib note: arXiv v2 abstract page links CC BY 4.0; 'Crossref's licence link is CC BY 4.0; the licence was not verified on the article'; version of record not read"
for line in (3228,3233,3679):
    L.append(p(line,*WIE,'No. 190: "the 4.4 MB arXiv PDF of Wieland et al. (CC BY 4.0)" (arXiv version\'s licence)',"verified_already",WIES))
L+=[p(3230,*LIJ,'Li and Janson\'s arXiv PDF left out "because arXiv\'s non-exclusive licence grants a right to distribute it to arXiv alone"; "the arXiv abstract page of Li and Janson, whose licences were not read"',"unverified",""),
    p(3234,*LIJ,'Option: "commit it without the files whose licences were not read (the not-open-access abstracts and Li and Janson\'s abstract page ...)"',"unverified",""),
    p(3230,"works held as abstracts in the pH identifiability record (Europe PMC not-open-access index records)","","",'"The works held as abstracts were not checked" for licence; "index records that carry abstracts of works Europe PMC marks as not open access ... whose licences were not read"',"unverified"),
]
LU=("Lu et al. 2008, Arch Biochem Biophys (lu2008dual)","10.1016/j.abb.2008.01.025","18275837")
L+=[p(3246,*LU,'No. 208: "lu2008dual: unverified. Routes tried: ... For the owner to open: https://doi.org/10.1016/j.abb.2008.01.025 and PMC2295207"',"unverified",""),
    p(3248,*LU,'Context: "A licence field of an index is not the article\'s own statement, and nothing in this record relies on one." recheck: "The licence of lu2008dual is unverified"',"unverified",""),
    p(3252,*LU,'"The licence of lu2008dual is unverified; for the owner to open ..." Not answered.',"unverified",""),
]
KOR=("Kornhuber et al. 2015, Biol Chem (kornhuber2015secretory)","10.1515/hsz-2015-0109","25803076")
L+=[p(3260,*JEN,'No. 209: "jenkins2009roles and kornhuber2015secretory: no statement through PubMed or PMC; unverified."',"unverified",""),
    p(3260,*KOR,'No. 209: "... unverified." address for the owner https://doi.org/10.1515/hsz-2015-0109',"unverified",""),
    p(3262,*KOR,'Section 7.3 lists among what stays unconfirmed "the licences of jenkins2009roles and kornhuber2015secretory"; recheck: "the two works named unverified stay so"',"unverified",""),
    p(3262,*JEN,'Section 7.3 lists among what stays unconfirmed "the licences of jenkins2009roles and kornhuber2015secretory"; recheck: "the two works named unverified stay so"',"unverified",""),
    p(3293,"G1 growth-check record (\"does not license\")","","",'"What \'does not license\' point 1 now rests on" (a claim\'s warrant, not a licence)',"not_about_this_work"),
    d(3335,"ClinicalTrials.gov posted results tables entered by sponsors",'No. 194: "the terms of sponsor-entered results are not verified; the owner can open the registry\'s terms page"',"unverified","NLM policy page read: covers government works, contributed content may be protected"),
    d(3353,"NIH NDA standard operating procedure 4a and permissions dashboard",'"what stays unverified until the pages are opened: the current review time and prerequisites" (not a licence)',"not_about_this_work"),
    hu(3364,'No. 196: "it is distributed inside a record whose article is CC BY 4.0; whether that licence extends to the appendix is not stated where it was read"',"unverified"),
    hu(3367,'"until the page is read, whether the article\'s licence extends to the appendix that holds the per-compound values stays unstated"',"pending_or_owed"),
    hu(3368,'"the licence question is closed for the article (CC BY 4.0) and open for the appendix"',"unverified"),
    hu(3393,'No. 198: appendix "states no licence of its own; whether the article\'s licence extends to it is not stated where it was read"; commit or not is for the owner',"unverified"),
    d(3404,"UniProt licence page (rest.uniprot.org/help/license)",'Notice 4.5: "the licence page read outside the reader ... the UniProt licence does not rest on it" (flat-file footer carries the sentence)',"verified_already"),
    hu(3546,'Section 6.9: "the appendix\'s licence and copy" (open)',"unverified"),
    hu(3548,'No. 150 repeated: "the licence question is closed for the article (CC BY 4.0) and open for the appendix"',"unverified"),
]
CY=[("Diel et al. 2006, J Biol Chem","10.1074/jbc.m511045200","16275644"),("Gao et al. 2007, J Biol Chem","10.1074/jbc.m607522200","17110384"),
    ("Zimmermann and Taussig 1996, J Biol Chem","10.1074/jbc.271.43.27161","8900209"),("Jiang et al. 2008, J Biol Chem","10.1074/jbc.m803281200","18541530"),
    ("Jiang et al. 2007, J Biol Chem","10.1074/jbc.m609695200","17283075"),("Gao and Gilman 1991, PNAS","10.1073/pnas.88.22.10178","1946437")]
for w,doi,pm in CY:
    L.append(p(3734,w,doi,pm,'"option (b) of No. 65 is read by the article\'s licence (\\"B4 licence\\")": whether the Consensus full-text route stands for this paper rests on its article licence',"pending_or_owed","answers_cyclase_sheet_2_58_to_65_2026-12-08.md (not read in this batch)"))
L+=[p(3736,"the rule (Crossref's licence field)","","",'"Whether Crossref\'s licence field alone verifies a licence is not ruled" (state of the rule at that time; superseded by the addition below)',"not_about_this_work"),
    p(3743,"the rule (Crossref's licence field, No. 65)","","",'Addition: owner "Crossref field alone is enough"; "accept your suggestion"; "include unspecified too" (the rule itself, no work)',"not_about_this_work"),
]
