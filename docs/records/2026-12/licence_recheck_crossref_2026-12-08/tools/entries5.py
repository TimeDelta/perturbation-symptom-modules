from entries1 import add, NONE, TALLEY2, LU2, JEN2, GAR2, WIE2, P, DS, WEB
from entries3 import KOR2, COA2, ZAR2, ESC2, CHAN2, YOON22
from entries4 import GADO2, OPH, VEN, PHD, SEQ
ZHOU26b = "predictors check C-3: licence element of Europe PMC XML of PMC13619333, CC BY 4.0, read 8 December 2026"
# predictors progress
add('PRP',"- Step 7: OphPred (Zaretckii et al. 2024","zaretckii",P,'unverified','Step 7: "(Zaretckii et al. 2024, ..., PMC11421216, CC BY; full text read at Europe PMC ...)" - a label with no sentence read',ZAR2)
add('PRP',"- Step 8: Seq2pHopt (Qiu et al. 2025 Brief Bioinform","seq2",P,'unverified','Step 8: "(Qiu et al. 2025 Brief Bioinform 26:bbaf114, PMID 40079266, PMC11904407, CC BY; ...)" - a label with no sentence read')
add('PRP',"- Step 9: CatOpt (Qiu et al. 2025 ACS Synth Biol","catopt",P,'unverified','Step 9: "(Qiu et al. 2025 ACS Synth Biol, ..., PMC12723737, CC BY; ...)" - a label with no sentence read')
add('PRP',"- Step 10: pHoptNN (SinhaRoy et al. 2026","sinharoy",P,'unverified','Step 10: "(SinhaRoy et al. 2026 J Chem Inf Model ..., PMC13508779, CC BY; ...)" - a label with no sentence read')
add('PRP',"Seq2Topt repo clone timed out (licence unverified)",SEQ,DS,'unverified','Step 14: "Seq2Topt repo clone timed out (licence unverified)" (read later as GPL-3.0, predictors check C-2)')
add('PRP',"licence of 14252615 not read by the report.",('EpHod data and weights, Zenodo 10.5281/zenodo.14252615 (dataset)','',''),DS,'unverified','Verify step 6: "licence of 14252615 not read by the report" (read at step 14 of the same log: CC BY 4.0)')
for wk,fld,sec in (('zaretckii','cc by ... (pending)',ZAR2),('venus','cc by-nc-nd',NONE),('graphec','cc by-nc-nd',NONE),('catopt','cc by',NONE),('sinharoy','cc by',NONE),('seq2','cc by',NONE),('zhou26','cc by',ZHOU26b),('qiuyang','cc by-nc',NONE)):
    add('PRP',"licences per its licence field (not read as prose)",wk,P,'unverified','Bibliography step 6: Europe PMC "licences per its licence field (not read as prose)": %s'%fld,sec)
add('PRP',"- Step 7: bioRxiv connector (get_preprint) for the two preprints.","enzoracle",P,'unverified','Bibliography step 7: bioRxiv connector field "licence cc_by_nc_nd" (preprint; no licence sentence read)')
add('PRP',"- Step 7: bioRxiv connector (get_preprint) for the two preprints.","acenet",P,'unverified','Bibliography step 7: bioRxiv connector field "licence cc_by" (preprint; no licence sentence read)')
add('PRP',"EpHod's preprint is PPR679815 (22 June 2023, licence field cc by-nc)","ephodpre",P,'unverified','"EpHod\'s preprint is PPR679815 (22 June 2023, licence field cc by-nc)" - Europe PMC field only; the preprint is not cited')
add('PRP',"AS-pHopt: Crossref bfb794c7aa6544b0.txt journal-article","asphopt",P,'unverified','Crossref record read: "licence CC BY 4.0 URL" (content-version and start date not recorded in the log)')
add('PRP',"Yan and Wu: Crossref 5882ab8dbe32cde0.txt journal-article","yan",P,'unverified','Crossref record read: "CC BY 4.0 URL" (content-version and start date not recorded in the log)')
add('PRP',"the licences of Seq2Topt, Venus-DREAM, OpHReda and the pHoptNN data deposit",OPH,DS,'unverified','Unresolved list: "the licences of Seq2Topt, Venus-DREAM, OpHReda and the pHoptNN data deposit"')
# predictors recheck
add('PRR',"saved pages into the record's pages folder. The manuscript states no reuse licence","gado",P,'unverified','B1: "The manuscript states no reuse licence (only the US Government\'s retained licence), which the record should say."',GADO2)
add('PRR',"- C-2 and C-3 were never carried into the notes: `sinharoy2026predicting` (\"the licence of its data deposit",PHD,DS,'unverified','Notes not updated: `sinharoy2026predicting` ("the licence of its data deposit ... was not read")')
add('PRR',"  not read\"), `qiu2025seq2topt` (\"Code licence NOT verified",SEQ,DS,'verified_already','Notes not updated: `qiu2025seq2topt` ("Code licence NOT verified (the clone ... timed out)") - read since as GPL-3.0 (C-2)')
add('PRR',"  not read\"), `qiu2025seq2topt` (\"Code licence NOT verified",VEN,DS,'unverified','Notes not updated: `zhang2025deep` ("Code licence not read.") - since read as MIT by README only')
add('PRR',"   [10.1021/acs.jcim.5c00526](https://doi.org/10.1021/acs.jcim.5c00526)) names no repository, so \"unverified\"",OPH,DS,'unverified','Item 4: OpHReda "names no repository, so \\"unverified\\" stands"')
add('PRR',"whether Venus-DREAM's README statement counts as a verified licence. Added by B1",VEN,DS,'unverified','Questions: "whether Venus-DREAM\'s README statement counts as a verified licence"')
add('PRR',"text and files is wrong, as the authors' statement; OpHReda's licence; which Zenodo licence covers which file",OPH,DS,'unverified','Still unconfirmed: "OpHReda\'s licence; which Zenodo licence covers which file"')
add('PRR',"  is the US Government's retained licence, with \"to publish or reproduce","gado",P,'unverified','Round 2: in the OSTI accepted manuscript "the only occurrence of \\"license\\" is the US Government\'s retained licence"; the record says the manuscript "states no reuse licence"',GADO2)
add('PRR',"- The pages folder now holds the full text of the accepted manuscript, which states no reuse licence.","gado",P,'unverified','"The pages folder now holds the full text of the accepted manuscript, which states no reuse licence. Whether that file ... goes into the public repository is left to the session and the owner"',GADO2)
add('PRR',"place beside the ruled fallbacks of row 9.135; whether Venus-DREAM's README statement counts as a verified licence.",VEN,DS,'unverified','Round 2 questions: "whether Venus-DREAM\'s README statement counts as a verified licence"')
add('PRR',"https://doi.org/10.1038/s42256-025-01026-6); which of CatOpt's text and files is mislabelled; OpHReda's licence and",OPH,DS,'unverified','Round 2 still unconfirmed: "OpHReda\'s licence ...; which Zenodo licence covers which file of the pHoptNN deposit"')
