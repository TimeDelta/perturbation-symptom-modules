# Progress log: AGNP guideline enzymes pass, 29 December 2026

Report: `docs/records/2026-12/agnp_guideline_enzymes_2026-12-29.md`. Model: Fable 5.2 (claude-fable-5-2).
Repository at commit 859a8efd on `main`. Nothing is committed, pushed or edited by this pass but the report and this log.

## Step 1 (29 December 2026). Read the question
- Read `clearing_enzyme_coverage_2026-12-08.md` section 9.2 (lines 712 to 810). The 47, in its order:
  family only (10): articaine, etomidate, hydroxybutyrate, naratriptan, oxcarbazepine, oxymorphone, phenelzine,
  pyridostigmine, remifentanil, rivastigmine; label sentences name no enzyme (2): lasmiditan, scopolamine; US label
  silent (23): benztropine, butorphanol, chlordiazepoxide, disulfiram, droperidol, dyclonine, fluphenazine, flurazepam,
  hydroxyzine, isocarboxazid, mepivacaine, meprobamate, methohexital, methsuximide, molindone, neostigmine,
  pentazocine, primidone, procaine, prochlorperazine, thiothixene, tranylcypromine, trihexyphenidyl; no US label
  answered (12): benperidol, betahistine, bromazepam, dothiepin, ethotoin, methysergide, moclobemide, pergolide,
  procyclidine, secobarbital, sulpiride, thiopental.
- Next: extract the PDF text page by page with pdfplumber into $TMPDIR (scratch, never committed), find the enzyme table.

## Step 2. PDF extracted and searched
- PDF SHA-256 d99ccf0a22a79128644d41442be5e10ee2ba53c2e03221419d0e4118ca89e2b7, 130 pages; text per page in /tmp/agnp_text
  (scratch). Table 1 "Enzymes and efflux transporters involved in the metabolism and distribution of
  neuropsychopharmacological compounds" is on PDF pages 7 to 11 (journal pages 172 to 176).
- Name search over all 130 pages (with synonyms and stems). In Table 1 (16): hydroxybutyrate (as "Gammahydroxybutyric
  acid (GHB)", PDF p8), oxcarbazepine (p10), rivastigmine (p10), chlordiazepoxide (p7), disulfiram (p8), fluphenazine
  (p8), flurazepam (p8), hydroxyzine (p9), primidone (p10), tranylcypromine (p11), benperidol (p7), bromazepam (p7),
  dothiepin (p8), moclobemide (p9), pergolide (p10), sulpiride (p11).
- In the guideline but with no Table 1 row (2): phenelzine (p4, p66, references), methsuximide (Table 6 p64; Table 4
  p17 as an inducer "Mesuximide UGT").
- Not named anywhere in the 130 pages (29): articaine, etomidate, naratriptan, oxymorphone, pyridostigmine,
  remifentanil, lasmiditan, scopolamine, benztropine, butorphanol, droperidol, dyclonine, isocarboxazid, mepivacaine,
  meprobamate, methohexital, molindone, neostigmine, pentazocine, procaine, prochlorperazine, thiothixene,
  trihexyphenidyl, betahistine, ethotoin, methysergide, procyclidine, secobarbital, thiopental.
- Raw Table 1 cells as extracted (bold not yet checked):
  GHB "GHB-hydrogenase, succinic semialdehyde/ aldehyde dehydrogenase" ref 236; Oxcarbazepine "AKR, UGT2B15, P-gp
  (ABCB1)" refs 100, 152, 238, 305; Rivastigmine "Cholinesterase" no ref; Chlordiazepoxide "CYP3A4, UGT" 159;
  Disulfiram "CYP1A2, CYP2A6, CYP2B6, CYP2E1, CYP3A4" 197; Fluphenazine "CYP2D6, P-gp (ABCB1)" 84, 85; Flurazepam
  "CYP2C19, CYP3A4" 229; Hydroxyzine "CYP3A4, alcohol dehydrogenase" 123, 243; Primidone "CYP2C9, CYP2C19, CYP2E1"
  221, 322-324; Tranylcypromine "MAO, unclear" 369; Benperidol "Unknown" 115; Bromazepam "CYP2C19, CYP3A4" 123, 124;
  Dothiepin (dosulepin) "CYP2C19, CYP2D6" 200; Moclobemide "CYP2C19, CYP2D6" 285; Pergolide "CYP3A4" 318; Sulpiride
  "Renal clearance, P-gp (ABCB1)" 255.
- Next: bold marking per row (font), the cited references, the CSV rows, then the report medication by medication.

## Step 3. Bold marks, cited works, existing rows (all 18 looked up)
- Journal page = PDF page + 165 (footers: PDF p8 prints 173, p11 prints 176).
- Bold in Table 1 (font ThiemeArgo2011-Bold, read per word with pdfplumber): bromazepam CYP2C19 and CYP3A4 both bold;
  dothiepin CYP2C19 bold, CYP2D6 not; fluphenazine CYP2D6 bold; moclobemide CYP2C19 bold, CYP2D6 not. No bold in the
  rows of GHB, oxcarbazepine, rivastigmine, chlordiazepoxide, disulfiram, flurazepam, hydroxyzine, primidone,
  tranylcypromine, benperidol, pergolide, sulpiride. Footnote (PDF p11): bold = a representative perpetrator changed
  the victim's plasma concentration in vivo by at least 50 %. Table 1 carries no fraction for any compound.
- Cited works resolved from the reference list (PDF pp. 93 to 112): 84, 85 Zhou 2009 (fluphenazine); 100 Oda 2015,
  152 Phillips 2018, 238 Barski 2008, 305 Wang 2015 (oxcarbazepine); 115 Seiler 1994 (benperidol); 123 Altamura 2013,
  124 Ochs 1987 (bromazepam); 159 Skov 2016 (chlordiazepoxide); 197 Madan 1998 (disulfiram; title is about a
  metabolite, diethyldithiocarbamate methyl ester); 200 Yu 1986 (dothiepin); 221 Johannessen Landmark 2020, 322
  Anderson 2004, 323 Kapetanovic 1981, 324 Zaccara 2014 (primidone; same refs as the phenobarbital row); 229 Schwartz
  1970 (flurazepam); 236 Liechti 2016 (GHB); 123 and 243 Di 2021 (hydroxyzine); 255 Cho 2010, on levosulpiride
  (sulpiride); 285 Gram 1995 (moclobemide); 318 Wynalda 1997, an inhibition screen (pergolide); 369 Baker 1999
  (tranylcypromine); rivastigmine's row cites nothing. Table 7 (PDF p73): dothiepin to N-desmethyldothiepin, CYP2C19,
  ref 867, which in the list is Zhong 2013 on donepezil (looks like a citation slip in the guideline); moclobemide
  N-oxide ratio, no enzyme, ref 469 Hartter 1996.
- Existing CSV rows: all 18 have no gene; phenelzine and rivastigmine hold a family from the FDA label, oxcarbazepine
  "cytosolic reductases and UGT, not named", the rest "label silent" or "no source read". So nothing to contradict in
  the CSV; tensions with the record's prose noted in the report (moclobemide CYP2D6).
- Tables 5 and 6 rows for the 18 carry no enzyme statement.
- Next: write the report (all sections), then the final check of quotations against the page text.

## Step 4. Report written (all sections), 29 December 2026
- `agnp_guideline_enzymes_2026-12-29.md` is complete: summary, how to read Table 1, the table of all 47, detail for
  the 18 named, the 29 absent, works to read next, what was not checked. About 340 lines.
- Result: 18 of 47 named; 16 with a Table 1 row; 11 with a member named outright (bromazepam, chlordiazepoxide,
  disulfiram, dothiepin, fluphenazine, flurazepam, hydroxyzine, moclobemide, oxcarbazepine, pergolide, primidone);
  2 with a closed family (rivastigmine, tranylcypromine); 3 with no gene (benperidol, hydroxybutyrate, sulpiride).
  Firm (bold, in vivo): bromazepam CYP2C19 and CYP3A4, dothiepin CYP2C19, fluphenazine CYP2D6, moclobemide CYP2C19.
  No fraction anywhere. No contradiction of a CSV row.
- Model: Fable 5.2 throughout; no notice of a model change was seen. Nothing committed. Pass finished.
