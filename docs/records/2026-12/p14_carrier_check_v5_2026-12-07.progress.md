> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The working log of the pass that wrote
> `p14_carrier_check_v5_2026-12-07.md` (Fable 5.2 throughout, as its transcript shows). That record's filing note
> gives the state, what was checked and where each scratch path named here is filed.

Model: Fable 5.2 (claude-fable-5-2). Pass started 2026-12-07. Task: P14 second-source check of 7 new v5 carrier rows.

## Step 1 (primary, database): data/raw/plasma_protein_binding/fraction_unbound_database.xlsx (sha256 9fe90e80..., pinned 2026-11-27)
Column "Major Binding Protein" / "Drug" (excel rows = pandas index + 2):
- Mianserin: AAG — sheet 6_Elderly_AAG row 17, sheet 10_InflamDisease_AAG row 14 (ref PMID 3931147). -> orosomucoid OK
- Nitrazepam: HSA — sheet 5_Elderly_HSA rows 46-48 (PMID 4064471, 6849765). -> albumin OK
- Phenobarbital: HSA — sheet 5_Elderly_HSA row 50 (PMID 1185544), sheet 7_Paediatric_HSA rows 35-36 (PMID 5151301, 891592). -> albumin OK
- Prazosin: Both — sheets 1 (rows 68,123), 2 (rows 10,30), 5 (row 54), 6 (row 20) (PMID 7379445, 3392889, 8739810). -> both OK
- Sertindole: Both — sheets 1 (rows 30,73), 2 (rows 5,15) (PMID 9218930). -> both OK
- Brexanolone: HSA — sheet 3_Hepatic impairment_HSA rows 7,48,96 (ref: FDA multidiscipline review NDA 211371). -> albumin OK
- Rotigotine: not in database (label-only row), as expected.
Note: the binder cell is the database authors' classification; the PMID in the row is the fu measurement's reference.
Next: cached SPL for rotigotine, and the three effective-time rows.

## Step 2 (primary, label cache): wt/data/raw/fda_labels/ (cache holds extracted sentences per label, not the whole SPL)
- CID100057537.json rotigotine: set 939e28c5-f3a9-42c0-9a2d-8d471d82a6e0, effective 20261111, sentences[0] = "Protein Displacement, Warfarin In vitro , no potential for displacement of warfarin by rotigotine (and vice versa) from their respective human serum albumin binding sites was detected." PRESENT. Reading: the sentence presupposes rotigotine has an HSA binding site (so "binds albumin" is sound) but it does not say albumin is the main or only carrier and says nothing about AGP. Needs a second source.
- CID100004236.json modafinil set 0391f182..., effective 20260916: "In human plasma, in vitro, modafinil is moderately bound to plasma protein (approximately 60%), mainly to albumin." -> albumin, unchanged.
- CID100156326.json asenapine set 16e1cc9f..., effective 20261022: "Asenapine is highly bound (95%) to plasma proteins, including albumin and α 1 -acid glycoprotein." -> both, unchanged.
- RXCUI:1658314.json brexpiprazole set 2d301358..., effective 20261124: "Brexpiprazole is highly protein bound in plasma (greater than 99%) to serum albumin and α1-acid glycoprotein, and its protein binding is not affected by renal or hepatic impairment." -> both, unchanged.
Next: second sources, row by row (mianserin first).

## Step 3: PubMed connector searches and records (read 2026-12-07; abstracts only unless said; no saved copy, PMIDs are the handle)
MIANSERIN (claim orosomucoid):
- PMID 6141257 Shami, Skellern, Whiting 1984 J Pharm Pharmacol 36:16-20, doi 10.1111/j.2042-7158.1984.tb02979.x. Abstract: binding of [3H]mianserin to BSA, HSA, defatted HSA and AGP by equilibrium dialysis; "alpha 1-AGP had the highest binding affinity (K) and binding capacity (nK)." -> names AGP; also shows HSA binds.
- PMID 8582434 Torres et al. 1995 Eur J Drug Metab Pharmacokinet 20:107-11, doi 10.1007/BF03226363. Abstract: "A multiple regression analysis revealed a significant contribution of plasma AAG (r2 = 0.56, P < 0.01), but not of albumin to the overall variability in mianserin binding." -> AGP.
- PMID 3931147 Kristensen 1985 (the database's own reference, doi 10.1007/BF00431808): binding "positively correlated to the concentration of alpha 1-acid-glycoprotein", weak negative correlation to albumin, with the authors' caveat that correlation "may not necessarily represent binding".
  => mianserin orosomucoid: CONFIRMED by 2 independent papers beyond the database. Nuance to record: HSA also binds mianserin in vitro (Shami 1984), with lower affinity and capacity.
PRAZOSIN (claim both):
- PMID 7356906 Rubin & Blaschke 1980 Br J Clin Pharmacol 9:177-82 (PMC1429856), doi 10.1111/j.1365-2125.1980.tb05830.x: "Both albumin and the acute phase reactant α1-acid glycoprotein bind prazosin in vitro." Kd albumin 3e-5 M, AGP 1.9e-6 M. (the database's row cites 7379445, a different paper)
- PMID 6732841 Dale & Nilsen 1984 Biochem Pharmacol 33:1719-24, doi 10.1016/0006-2952(84)90339-3: "HSA was the major binding protein in human serum at therapeutic concentrations, with ca. 60% of the total binding, the remaining 40% being bound to alpha 1-AGP."
- PMID 2748545 Sager 1989 Pharmacol Toxicol 64:365-8, doi 10.1111/j.1600-0773.1989.tb00666.x: "Both alpha 1-acid glycoprotein (AAG) and albumin (HSA) are established as transport proteins for prazosin".
- PMID 2862237 Brunner & Mueller 1985, doi 10.1111/j.2042-7158.1985.tb05071.x; PMID 6994981 Jaillon 1980 review, doi 10.2165/00003088-198005040-00004: "highly (92 to 97%) bound to human plasma proteins (albumin and alpha 1-acid glycoprotein)".
  => prazosin both: CONFIRMED (several independent).
ROTIGOTINE (claim albumin):
- PMID 19691049 Chu et al. 2009 Electrophoresis 30:2845-52, doi 10.1002/elps.200800521: binding of rotigotine to HSA measured, K(b,HSA,S)=8884 M-1; "Rotigotine had weaker affinity for the two serum albumins"; site II preferred on HSA. -> independent evidence that rotigotine binds HSA; does not address AGP or which carrier dominates.
SERTINDOLE: PMID 9284851 Wong 1997 abstract mentions only albumin concentration, not a binder statement. Need SmPC/other.
NITRAZEPAM: PMID 4273058 Mueller & Wollert 1973 "Characterization of the binding of benzodiazepines to human serum albumin" (MeSH nitrazepam; no abstract), PMID 3954791 t'Hart 1986 (nitrazepam as HSA-bound CD probe). Need a quotable sentence.
BREXANOLONE: PubMed search gave nothing relevant. PHENOBARBITAL: 76 hits, to read.
Next: phenobarbital/nitrazepam abstracts, sertindole SmPC (eMC/EMA), brexanolone FDA review + literature, rotigotine EMA EPAR.

## Step 4: phenobarbital abstracts (PubMed connector, 2026-12-07)
- PMID 7066170 Chen, Perucca, Lee, Richens 1982 Br J Clin Pharmacol 13:547-52 (PMC1402062), doi 10.1111/j.1365-2125.1982.tb01420.x: "The binding of both drugs [phenytoin and phenobarbitone] was reduced during pregnancy. The reduction correlated positively with the gestational age and negatively with the serum albumin concentration."
- PMID 29095046 Cui, Li, Zhou 2018 Am J Drug Alcohol Abuse 44:321-8, doi 10.1080/00952990.2017.1387265: "Experimental results revealed that phenobarbital can be stored and carried by HSA."
- PMID 3569025 Pugh 1987, doi 10.1177/106002808702100306 (case report; hypoalbuminemia and uremia doubled free fraction).
  => phenobarbital albumin: CONFIRMED (2 independent papers beyond the database). No source names AGP.

## Step 5: regulator documents read with experiments/read_public_page.py (addresses from web search results), saved in carriers_v5/p14_pages/
- SERTINDOLE: HPRA (Ireland) Serdolect 4 mg SmPC, https://assets.hpra.ie/products/Human/21511/LicenseSPC_PA0805-001-001_22102015115122.pdf, read 2026-12-07T01:03:17Z, sha256 a5d7a54b..., robots: none served. Section 5.2 Distribution: "Sertindole is about 99.5% bound to plasma proteins, primarily to albumin and [α]1-acid glycoprotein." (the alpha glyph is dropped by the PDF text layer.) => both CONFIRMED (database + SmPC).
- ROTIGOTINE: EMA Neupro EPAR scientific discussion, https://www.ema.europa.eu/en/documents/scientific-discussion/neupro-epar-scientific-discussion_en.pdf, read 2026-12-07T01:03:22Z, sha256 5e2f42ad... Clinical pharmacology, Distribution: "In vitro, rotigotine binds to plasma proteins to an extent of 91.6±1.1%, mainly mediated by serum albumin (81%)." Also non-clinical: "No potential for displacement of rotigotine by warfarin and vice versa was detected with human serum albumin in vitro." => albumin CONFIRMED and the EPAR supplies what the SPL sentence lacks (albumin is the main carrier). Plus Chu 2009 (PMID 19691049) as an independent laboratory.
- BREXANOLONE: FDA NDA 211371 multi-disciplinary review, https://www.accessdata.fda.gov/drugsatfda_docs/nda/2019/211371Orig1s000MultidisciplineR.pdf (THE DATABASE'S OWN CITED REFERENCE, so not independent), read 2026-12-07T01:03:27Z, sha256 e271aa08..., 40 MB. Nonclinical table: "Brexanolone has a higher affinity for human serum albumin (HSA) than α-acid glycoprotein (AAG; 99.75% bound vs. 54.02% bound)." (the words "albumin (HSA) than α" are garbled in the text layer; reading from context and study SSN-01423 title "In Vitro Protein Binding of SAGE-547 in Human Plasma, Isolated Human Serum Albumin, and Isolated Human α1-Acid Glycoprotein"). Sponsor: "SAGE-547 was highly protein bound to human plasma and HSA (fraction unbound of 0.2% for both matrices)"; "SAGE-547 was poorly bound to AAG (fraction unbound of 46.0%)". REVIEWER CAVEAT: AAG recovery 28.3-33.7%, "Thus, it is inconclusive to say SAGE-547 was poorly bound to AAG." => albumin supported; AAG contribution not excluded per FDA reviewer. Need an independent second source.
Next: brexanolone independent source (Europe PMC full text, Clin Pharmacokinet 2022 paper), nitrazepam quote, sertindole third source optional, GtoPdb.

## Step 6: remaining second sources (2026-12-07)
- NITRAZEPAM: PMC7307925 / PMID 31995375, Dargo et al. 2020 J Med Chem, doi 10.1021/acs.jmedchem.0c00046, full text via PubMed connector. Table 2: nitrazepam HSA% (HPLC) literature 82.3, measured 76.7; UV-pH shift ΔpKa2 0.98 on adding HSA; text: "pKa shifts (from free to HSA-bound form) around or greater than 0.4 units were observed for ... nitrazepam (NZP; ΔpKa2, 0.98)". HSA-bound fraction (77-82%) matches the plasma bound fraction in the database's own references (81-87%), so albumin accounts for the plasma binding. Also PMID 3954791 t'Hart 1986 (doi 10.1016/0006-2952(86)90091-2): HSA studied "using nitrazepam as the non-covalently bound circular dichroic probe"; PMID 4273058 Mueller & Wollert 1973 (doi 10.1007/BF00501348), title only. => albumin CONFIRMED. No source found on AGP for nitrazepam (not tested in what was read).
- SERTINDOLE third: PMC2939763 / PMID 20856845 (doi 10.2147/DDDT.S6591) review: "its plasma protein binding, mainly to albumin and α1-acid glycoprotein, is 99.5%.[38]" — a review citing a reference, most likely the product information, so NOT counted as independent of the SmPC.
- BREXANOLONE independent second source: NOT FOUND. Tried: openFDA SPL cache CID100092786.json (query returned no label rows on 2026-12-07); the label text quoted in the FDA review says only "Plasma protein binding is greater than 99%" (no protein named); PubMed connector 3 queries (0 relevant); Europe PMC full-text 5 queries (hits name albumin only for sex hormones, e.g. PMC7841732); PMC9439988 Wald 2022 Clin Pharmacokinet full text (no binder statement); configs/ema_assessment_reports.csv (no brexanolone row); GtoPdb REST (ligand record holds no plasma-binding field). => SINGLE-SOURCE (database, whose reference is the FDA review; review read and it supports HSA, with the reviewer's caveat on AAG).
- GtoPdb REST API answered 200 for ligands?name=sertindole and prazosin; ligand records carry no plasma protein binding field, so GtoPdb gives no second source for any row.
- Cached SPLs for the database rows: prazosin labels say only "highly bound to plasma protein"; phenobarbital labels name no protein. No conflict.
- No page text addressed to an AI assistant met, other than the PubMed connector's forced-attribution notice (exempt).
DONE. Finished on Fable 5.2; no fallback notice seen. Report: p14_carrier_check.md beside this log.
