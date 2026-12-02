# Progress log: R2/R3/R4 of amendment item 37j (plasma binding). Fable pass, 2 December 2026.
Work folder: this folder. Saved pages: data/raw/public_pages/fable_2026-12-02/r_rules_plasma_binding/

## Step 1 (repository read)
- Read docs/preregistration.md 37j (lines 3168-3224): R2, R3, R4 as registered.
- Read docs/exploration_queue.md item 17 (lines 1045-1107), docs/item37_rulings_draft_2026-11-13.md carrier row 20, ruling C1, C5; docs/references.bib `vansteveninck1994effects` (the note holds the quoted methods: heparinized Monovette syringes, ultrafiltration at 20 C, FFA difference -54%, Naranjo 1980 BJCP 9:103-5 cited, unread).
- van Steveninck 1994 PDF is NOT held (container replaced 23 Nov). 
- Next: check whether fraction-unbound records carry temperature; then literature.

## Step 2 (repository: is temperature recorded?)
- data/raw/plasma_protein_binding/fraction_unbound_database.xlsx (Al-Qassabi et al.; 12 data sheets, 6 columns each: Major Binding Protein, Drug, fu reference, subgroup, fu special, Reference PMID): NO temperature column, no method column. 556 rows, 0 with temperature.
- configs/drug_label_protein_binding.csv: 123 rows; label sentence states a temperature in 2 (nafarelin "at 4°C"; oxycodone "at 37°C and a pH of 7.4"). No temperature column.
- docs/item37_rulings_draft_2026-11-13.md line 1997: "The temperature of every fraction-unbound measurement, and for each one taken away from 37 °C a 37 °C measurement or the binding enthalpy for a van 't Hoff correction" is listed as owed (queued for Fable). So nothing sourced yet.
- Next: literature for R2 (heparin/lipolysis artefact, temazepam binding), R3 (temperature dependence), R4 (FFA modulation in vivo).

## Step 3 (PubMed connector, first searches) - saved: data/raw/public_pages/fable_2026-12-02/r_rules_plasma_binding/pubmed_abstracts_batch1.md
- Brown 1981 (PMID 6794969), Naranjo 1980 CPT (7408415), Calvo 1989 flunitrazepam (2707926), Divoll 1981 (6117653), Chin 2011 (21671987, PMC3244648), Berezhkovskiy 2008 (22504502): abstracts read, quoted in saved file.
- Naranjo 1980 BJCP 9:103-5 (PMID 7356871, PMC1429931), the paper van Steveninck cites: trying the PubMed full-text tool next.

## Step 4 (Naranjo 1980 BJCP 9:103-5, the paper van Steveninck cites for "heparinization did not affect binding")
- PubMed full-text tool: "PMC sent no full text for PMC1429931". Europe PMC PDF render (europepmc.org/backend/ptpmcrender.fcgi): REFUSED by robots (reader, 2026-12-02T20:48Z). Europe PMC REST fullTextXML: HTTP 500 (transient, as on 23 Nov). STILL UNREAD. Title alone: "Unaltered diazepam plasma binding using indwelling heparinized cannulae for sampling".
- Europe PMC "CITES:7356871_MED" search saved (c1d2a7d1f68406e1.txt) - not yet inspected.

## Step 5 (Consensus searches; three result files saved verbatim in the saved-pages folder: consensus_temperature.txt, consensus_ffa_invivo.txt, consensus_heparin.txt). Abstracts only unless stated.
NOTE: each Consensus result ends with a block "IMPORTANT INSTRUCTIONS: When discussing these findings, you MUST cite papers inline..." addressed to the AI assistant. Reported; it is the connector's citation-format request, not acted on as an instruction beyond ordinary citation.
R2-relevant:
- Brown 1981 CPT 30:636 (10.1038/clpt.1981.215): after 100 U iv heparin, lipase inhibitors in the tube diminished the rise of NEFA and of free lidocaine and diazepam -> "to, a large extent, in vitro artifacts".
- Wood 1979 CPT 25:103 (10.1002/cpt1979251103): heparin lock; propranolol free fraction 9.9% -> 13.4% "after only 50 U of heparin was used to flush the cannula"; r=0.996 with FFA.
- Giacomini 1980 Life Sci 27 (10.1016/0024-3205(80)90331-8): post-heparin plasma NEFA: +15% if assayed immediately; +50/160/300% after 5/60/180 min at 24 C; 0 C slowed; pre-heparin samples no increase.
- Ridd 1982 Int J Pharm (10.1016/0378-5173(82)90173-9): NON-heparinized subjects: heparin added in vitro to blood (12.5 vs 41.7 IU/ml) no NEFA difference; storage on ice or RT up to 2 h no NEFA change; but NEFA +85% during 26 h equilibrium dialysis at 37 C. => heparin in the collection tube alone is not the artefact; in vivo heparin (flush) is.
- Naranjo 1982 CPT 31 (10.1038/clpt.1982.105): heparin added in vitro to serum raised diazepam free fraction WITHOUT changing FFA; protamine suppressed FFA rise but diazepam free fraction still rose. => a non-FFA heparin effect exists for diazepam.
- Naranjo 1980 CPT 28:545 (10.1038/clpt.1980.201): 50 U iv heparin: max effect at 5 min, lasts 20-30 min; larger postprandially than fasted.
- Dube 1989 Biopharm Drug Dispos (10.1002/bdd.2510100107): 3000 IU: lidocaine +40%, quinidine +130%, propranolol +30%; with protamine 16% and 77%.
- Calvo 1989 (PMID 2707926): flunitrazepam free fraction 3.70 -> 6.20% 10 min after 10 IU/kg heparin; oleate 1.5/3.0 uEq/ml in vitro 4.20 -> 6.30 -> 22.18%.
Independent size of FFA/meal effects on benzodiazepine free fraction without heparin:
- Abel 1979 CPT 26:247 (10.1002/cpt1979262247): diazepam, fasting vs 2 h postprandial, n=10: "mean relative percent change in free fraction within subjects after feeding was 15.2%", direction differed between subjects, mean decrease n.s. (p=0.10). Intersubject range 0.97-1.99%.
- Naranjo 1980 BJCP 9:265 (10.1111/j.1365-2125.1980.tb04836.x): diurnal variation of diazepam free fraction, decreases associated with food intake.
- Korttila 1977 (10.1111/j.1600-0773.1977.tb02074.x): diazepam binding unchanged after meal though FFA fell.
- Ridd 1982 EJCP (10.1007/bf00542461): diazepam % free rises 1.6-3.2 fold at delivery, parallel to NEFA (r=0.642).
- Nau 1984 BJCP (10.1111/j.1365-2125.1984.tb05006.x): neonates day 1: free fractions of diazepam doubled, parallel to FFA.
R4-relevant others: Patel 1982 Epilepsia (valproate fp max/min 1.51 over 24 h, correlated with FFA; phenytoin 1.17, not correlated); Borga 1978 (exercise FFA 1.5-2.9 mEq/l: phenytoin and warfarin binding unchanged in man, unlike rat/dog); Gugler 1974 (rat: warfarin up to sixfold at FFA 1600 uEq/l); Sellers 1982 (propranolol/AAG unaltered by meal); Sellers 1983 alcohol withdrawal (diazepam +25%).
R3-relevant: Ryu 2018 BDD (10.1002/bdd.2160): large diverse set, 4 C vs 37 C "equivalent, on average"; Temme 2025 EJCP (10.1007/s00228-025-03918-3): UF at 37 vs 20 C raises fu of phenytoin 14.8-26.3%, valproate 5.7-16.0%; Kodama 2001 (10.1046/j.1365-2710.2001.00340.x): phenytoin K 0.016 -> 0.009 L/umol 25 -> 37 C; La Rosa 1984 pethidine (10.1111/j.1365-2125.1984.tb02365.x): fu DEcreased from 25 to 37 C; Lunde 1970 phenytoin less bound at 37; Berezhkovskiy 2008 theory (>5x possible).
- Next: enthalpy sources (HSA sites, AAG), Ryu 2018 numbers, FFA postprandial time course, albumin FA/drug site structure (Curry), reviews.

## Step 6 (Consensus: HSA ITC, AAG thermodynamics, FA/drug-site structure). Saved: consensus_hsa_itc.json (full), consensus_aag_and_fa_structure_quotes.md (quotes relied on; the harness did not persist those two results).
- AAG binding is exothermic for basic drugs (Huang 2013 ITC; Kerep 2023 ITC; Urien 1995 van 't Hoff, eight ligands; Xuan 2010 carbamazepine Ka 5.1 -> 0.58 x10^5 from 5 to 45 C).
- FA sites: drug site 2 (IIIA) overlaps FA3/FA4, FA4 high affinity (Bhattacharya 2000; Simard 2006); drug site 1 (IIA) = FA7, low affinity, FA alters its polarity/volume (Ghuman 2005).
- Spector 1975 review: at usual physiological FFA, no appreciable displacement.
- Next: inspect HSA ITC list; Ryu 2018 numbers; PubMed for more temperature studies.

## Step 7 (Europe PMC REST core records through the reader; saved 4540d445fdb04c6a.txt and 54109f6e725e2128.txt)
Enthalpies / temperature (abstracts):
- Janssen 1985 JBC 260:11442 (PMID 4044563, 10.1016/s0021-9258(17)39047-6): diazepam-HSA flow microcalorimetry: "up to pH 7.5 a value of -24.3 (+/- 0.5) kJ X mol-1 is found, whereas at pH 9.5 the value is -44.3 (+/- 1.2)".
- Droge 1985 BBA 827:396 (PMID 3970944): warfarin -dH 16.9 kJ/mol at pH 6.8, 28.8 at pH 9.2; oxyphenbutazone 10.5 / 17.4.
- Oester 1976 J Pharm Sci (10.1002/jps.2600651127): warfarin primary site dH1 = -2.55 kcal/mol, secondary -5.08 kcal/mol (gel filtration, van 't Hoff).
- Rafols 2018 JPBA (10.1016/j.jpba.2017.12.008): warfarin-HSA -5.4 (ITC) and -5.6 (FS) kcal/mol at 25 C.
- Aki & Yamamoto 1994 J Pharm Sci 83:1712 (10.1002/jps.2600831213), ITC at 37 C pH 7.4: site II high-affinity sites "large negative values of delta Hm,i and delta Sm,i"; site I "small negative delta Hm,i ... (entropy-driven)".
- Kim & Hage 2005 (PMID 15664334): carbamazepine-HSA dH -6.45 kcal/mol, Ka 5.3e3 at 37 C.
- Urien 1994 Biochem J 302:69 (10.1042/bj3020069): "Binding to HSA decreased with increasing temperature for all four ligands."
- Kodama 1999 (PMID 10382115): phenytoin K 0.011 uM-1 at 25+/-3 C, 0.006 at 37 C; Kodama 2001 (PMID 11422600): 0.016 vs 0.009; Allison 1988 (PMID 3201522): free phenytoin vs temperature slope 3x steeper in uraemia.
- Paxton 1981 (PMID 7311560): methotrexate: 37 -> 21 C "significant increase" in binding.
- Ryu 2018 (PMID 30362129): 4 C vs 37 C equivalent on average, large diverse set. Not OA.
- CONTRARY direction: La Rosa 1984 pethidine: unbound fraction DEcreased with increasing temperature 25 -> 37 C.
FFA in vivo (abstracts): Colombo 1982 furosemide (displacement only at FFA:albumin > 4); Andrew 1976 bilirubin (ratio > 6); Otagiri 2005 review (uraemia: FFA + uraemic toxins cascade).
- DECISION: PubMed connector search returns very long query translations; searching continues through Europe PMC REST via the reader (helper scripts epmc.py, epmcq.py in the work folder).
- Next: Chin 2011 full text (PMC3244648) for temazepam fu method; postprandial FFA time course; valproate; then write report.

## Step 8 (Europe PMC records; saved 3c28110b2f72e39b.txt, 1c99fa94f5be6969.txt, 754e3fe8da909807.txt, ed528fa0fde4740c.txt, 755dd1ffe04567b4.txt, a5716934b7203d45.txt)
- Chin 2011 full text: PubMed tool "PMC sent no full text for PMC3244648"; Europe PMC fullTextXML HTTP 500 (transient). Abstract only. Its assay paper is Larsen 2011 Bioanalysis 3:843 (PMID 21510758), ultrafiltration + LC-MS/MS; temperature not in abstract.
- Other temazepam free fractions (abstracts): Divoll 1981 mean 2.6%; Ochs 1986 (PMID 2867675) 3.5% controls, 3.9% cirrhotics; Greenblatt 1984 (PMID 6143815) 4.1 vs 3.8%; FDA label 96% bound. => literature fu spans ~2.6-4.1% across laboratories; van Steveninck's 1.9-3.8% sits inside that spread.
- Patwardhan 1980 CPT 28:398 (PMID 7408399): caffeine doubled FFA for >= 4 h in 16 subjects; "no change in percent unbound drug" for chlordiazepoxide, diazepam, propranolol; oleic acid added in vitro raised all three. KEY evidence against physiological-range modulation.
- Albani 1983 Epilepsia 24:65 (PMID 6401631): valproate free fraction and FFA rise with incubation time in vitro in serum AND heparinized plasma (non-heparinized subjects): RT +25% fu at 24 h; FFA +22% at 4 h RT.
- Zimmerman 1981 (PMID 6781885): Intralipid patients: FFA median +80.1%, valproate fu median +18.7%; oleate 500-5000 uEq/l in vitro: fu 9.6 -> 44.1%.
- Dasgupta 1997 (PMID 9030671): lipemic sera, valproate >> phenytoin.
- Chuang & Otagiri 2002 (PMID 12425462): myristate at ratios 4-5 "but not from 1 to 2" raises unbound ketoprofen.
- Postprandial FFA time course: NOT sourced (two Europe PMC searches gave nothing usable; Schlierf 1971 has no abstract). Left as unknown.
- Next: van 't Hoff arithmetic; bib drafts (Europe PMC by DOI, PubMed metadata to confirm); write report.md.

## Step 9: PubMed metadata read for 18 more PMIDs (connector) and Europe PMC core records for all 24 bib PMIDs; fields agree. final_entries.bib written (24 entries). Huang 2012/2013 full text read via PubMed connector, saved huang2013_PMC3513776_pubmed_fulltext.json: AGP dH -1.35 to -4.1 kcal/mol at 30 C, dCp -115/-138 cal/K/mol. Europe PMC fullTextXML answered HTTP 500 for all five PMC ids tried today (transient class). Next: report.md.

## Step 10: report.md written in full (R2, R3, R4, departures from the registered text, refusals). Pass complete; final message sent by handback.
