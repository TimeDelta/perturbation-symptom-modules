# Sweep pass H: progress log (24 December 2026)

Model check: the system prompt of this pass names Fable 5.2 (claude-fable-5-2). Research may proceed.
Scope: scopolamine, then benztropine, of the wide Europe PMC digest
(data/raw/public_pages/fable_2026-12-23_p5resume/epmc_wide_digest.txt). Files of this pass only.

## Step 1 (context)
Read the row format in _rows.csv and _rows_b.csv. Next: sibling record form, tools, then the scopolamine hits.

## Step 2 (digest, scopolamine) 
Digest SHA-256 checked: 8bede96690fb199d01534ce29fe3bffbfaa4093b94c13308133db1db74387207, matches.
Read digest part A (saved 4a503ffe54da7bbd.txt, hitCount 214, 25 kept) and part B (saved c39efaa4cb36f0b6.txt,
hitCount 100, 25 kept). Finding: NOTHING names an enzyme clearing scopolamine. Every hit uses the medication as the
amnesia-inducing agent of an animal model; the enzyme words (acetylcholinesterase, butyrylcholinesterase, MAO-A/B,
Cyp40/CypD cyclophilins) are assay read-outs or targets of the tested compound, not enzymes acting on scopolamine.
Next: targeted Europe PMC follow-up searches for scopolamine's own metabolism (CYP3A, glucuronidation, grapefruit).

## Step 3 (digest, benztropine; read early because it is 14 lines)
Digest part A (saved 0ab8238a2430b9ca.txt, 3 hits) and part B (saved 19223c51fd564306.txt, 9 hits). Finding: NOTHING on
benztropine itself. PMID 17003230 (Othman 2007, JPET) and PMID 18425847 (Othman 2008, J Pharm Sci) name human CYP2D6
and CYP2C19 (and CYP2E1 for GA2-50) for ANALOGUES (4',4''-diCl BZT; GA2-50), not for benztropine; putting those on
benztropine would be a gene by analogy, which CLAUDE.md forbids. Part B's enzyme sentences are on other medications
(quetiapine-CYP3A4, dopamine-MAO, CES1 docking). Benztropine follow-up searches come after scopolamine's.

## Step 4 (scopolamine follow-ups, Europe PMC, all 200, wrapper /tmp/fu_h.py writing pages_index_h.tsv)
- Search 1 (TITLE:scopolamine AND CYP3A4/CYP3A/P450/glucuronid*/grapefruit/UGT*; saved a1a2cdfeb4831332.txt, 27 hits):
  one hit bears on clearance, the review PMID 16175141 (Renner, Oertel, Kirch 2005, Ther Drug Monit,
  DOI 10.1097/01.ftd.0000168293.48226.57, pubType Review). Abstract sentences, word for word from the saved copy:
  "Scopolamine has been shown to undergo an oxidative demethylation during incubation with CYP3A (cytochrome P-450
  subfamily)." ; "To inhibit the CYP3A located in the intestinal mucosa, components of grapefruit juice are very
  suitable." ; "The AUC0-24h values of scopolamine were higher during the grapefruit juice period." ; "According to
  these results from enzymatic hydrolysis of scopolamine metabolites, the glucuronide conjugation of scopolamine
  could be the relevant pathway in healthy volunteers." ; "However, scopolamine metabolism in man has not been
  verified stringently." ; "Because only 2.6% of nonmetabolized L-(-)-scopolamine is excreted in urine, a first-pass
  metabolism is suggested to occur after oral administration of scopolamine." ; urinary recovery rose "from 3% to
  approximately 30% of the drug dose" after beta-glucuronidase and sulfatase. So: the review names the SUBFAMILY CYP3A
  (no member, no UGT member), states no fraction for CYP3A, and itself says the metabolism is not verified stringently.
- Search 2 (N-demethylation / norscopolamine; saved 5f9b02bbf8ad81f5.txt, 59 hits): top 15 hold no human phenotyping
  paper (plant biosynthesis, food-contaminant reviews). Nothing.
- Search 3 ("scopolamine AND grapefruit"; saved 50a1babed69d7ee6.txt, 123 hits): top 10 are amnesia-model noise.
Next: TITLE search for the primary grapefruit-juice study the review rests on, and for a CYP3A incubation paper.

## Step 5 (scopolamine, the primary study behind the review)
- Search 4 (TITLE:scopolamine AND TITLE:grapefruit; saved 2138c598d45f8919.txt, SHA-256 2138c598d45f8919f0568e658eb602440188bbd4d306db82b6511e881d0eddbc, 1 hit):
  PMID 11097144, Ebert, Oertel, Kirch 2000, Int J Clin Pharmacol Ther, DOI 10.5414/cpp38523, randomized crossover,
  14 healthy subjects, 0.5 mg intravenous and oral with and without grapefruit juice. Abstract, word for word:
  "pretreatment with grapefruit juice led to a 30% increase in systemic bioavailability of scopolamine (p = 0.005)";
  "Pretreatment with grapefruit juice delayed the absorption and increased the bioavailability of scopolamine, whereas
  elimination was not significantly affected." The ABSTRACT NAMES NO ENZYME: the attribution of the grapefruit effect
  to intestinal CYP3A is the review's (PMID 16175141), same group. No retraction notice on either record.
- Search 5 (TITLE:scopolamine AND authors Oertel/Kirch/Ebert; saved 560867d41168bf99.txt, 8 hits): no incubation
  paper with CYP3A; the "has been shown to undergo an oxidative demethylation during incubation with CYP3A" of the
  review has no primary paper found in Europe PMC by these searches.
- Standing so far for scopolamine: ONE source (a review, same group as the one clinical study) names CYP3A, a
  SUBFAMILY and not a member; size 30% rise in oral bioavailability under grapefruit juice (an interaction size, not a
  fraction metabolised). Next: agency documents (US label, then a second agency) for the second source.

## Step 6 (scopolamine, US label, openFDA; 200)
Address https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22scopolamine%22+AND+openfda.route:%22TRANSDERMAL%22&limit=3
saved 4eed79de5075cb02.txt (SHA-256 in the line the next step appends). Three transdermal-system labels returned; two
carry a pharmacokinetics section (Mylan, set id 163accb7-45e6-4d97-844d-72b606677008, effective 20250708; Ingenus,
set id 2a6f9aaf-a70a-481f-a82b-1dcaaadc185b, effective 20260909), with the same sentences, word for word:
"Scopolamine is metabolized and conjugated with less than 5% of the total dose appearing unchanged in the urine."
"The enzymes responsible for metabolizing scopolamine are unknown."
"In an in vitro study using human liver microsomes which evaluated the inhibition of CYP1A2, 2C8, 2C9, 2C19, 2D6 and
3A4, scopolamine did not inhibit these cytochrome P450 isoenzymes at the concentrations up to 1 micromolar." (inhibition,
not clearance). The Zydus label (016df9f3-...) printed no matching sentence.
JUDGEMENT for scopolamine: CANDIDATE, NOT A ROW. The label does more than stay silent: it states the enzymes are
unknown. Against it, one review (Renner 2005, PMID 16175141) names the subfamily CYP3A, on an incubation it does not
cite in the abstract and a grapefruit-juice study (Ebert 2000, PMID 11097144; +30% oral bioavailability) whose own
abstract names no enzyme; the review itself says the metabolism "has not been verified stringently". DISAGREEMENT
RECORDED, not settled. Owner question QH1: does a subfamily named by one review (same group as its only clinical
evidence), against a US label saying the enzymes are unknown, give a candidate edge, and if so to which gene (CYP3A4
by the section 5 convention for 'CYP3A4/5' would be the pass's reading of 'CYP3A', not the source's word)? Glucuronide
conjugation: no UGT member named anywhere read; no row and no candidate gene.
Owed for scopolamine: a second agency's document (Health Canada, EMA/HPRA, Medsafe) and the review's full text for the
primary citation of the CYP3A incubation. Next: benztropine follow-ups.
Step 6 saved-copy SHA-256: 4eed79de5075cb025fcbbbf167fb6aca11e57038bb5022ef6df85ffa8354789c  data/raw/public_pages/fable_2026-12-23_p5resume/4eed79de5075cb02.txt

## Step 7 (benztropine follow-ups, Europe PMC, both 200)
- Search 1 (TITLE benztropine/benzatropine AND metabolism/microsomes/CYP; saved 9a8580eff0823b0d.txt, SHA-256
  9a8580eff0823b0d0540e3b8216f33a253f567912ba4b8312b779be4a4b6ca5f, 16 hits, 12 listed): the only paper on its own
  metabolism is PMID 8779226 (He, McKay, Midha 1995, Xenobiotica, DOI 10.3109/00498259509061899): RAT urine and bile,
  metabolites identified (N-oxide, N-desmethyl, 4'-hydroxy, glucuronides), NO enzyme named, no human material.
  The two Othman papers are on analogues (step 3). The rest are repurposing and clinical papers.
- Search 2 (benztropine/benzatropine AND CYP2D6/CYP3A4/CYP2C19/CYP1A2 AND substrate/metabolized by/phenotyping; saved
  dde7f031e1512e40.txt, SHA-256 dde7f031e1512e40e6de4461313eb3d6557277ff27242cd18ccb4ccd59ad914c, 128 hits, 12 listed):
  no abstract among the 12 has a sentence joining the medication to an enzyme or metabolism word (scanned by script);
  hits are case reports and cohort papers where the CYP words belong to antipsychotics or SSRIs.
JUDGEMENT for benztropine: NOTHING, no row, no candidate. No source read names an enzyme clearing benztropine in
humans; the CYP2D6/CYP2C19 findings are on chloro and N-substituted analogues only (gene by analogy, forbidden).
Next: one second-agency attempt each (Health Canada product monographs) if the model holds; then the record.

## Step 8 (record and rows written)
_sweep_h.md written in full (sections 1 to 3); _rows_h.csv holds the header and a comment line, no rows.
Next: one Health Canada attempt for each medication (second agency).

## Step 9 (Health Canada DPD, all 200)
- scopolamine: ingredient lookup (saved 0c0e5d86e9882318.txt) lists 22 products of scopolamine hydrobromide and
  methscopolamine; the first 12 product pages read carry NO product monograph link (injections, combination and
  homeopathic products). Next for it: ingredient name 'hyoscine' (the transdermal product).
- benztropine: ingredient lookup (saved a746878fe8bc9e81.txt) lists 13 products; monograph links found:
  https://pdf.hres.ca/dpd_pm/00075055.PDF (BENZTROPINE, code 97699), 00029138.PDF and 00056705.PDF (PDP-BENZTROPINE).
  Next: read 00075055 and 00056705.

## Step 10 (benztropine, Health Canada prescribing information, both 200 on pdf.hres.ca)
- pdp-BENZTROPINE tablets (PENDOPHARM, revised 4 June 2020, control no. 232951), https://pdf.hres.ca/dpd_pm/00056705.PDF,
  saved 9fffd7f26ca5d114.pdf, SHA-256 9fffd7f26ca5d114dbec89cca32fc2cf55d68760456cb3102b9bcc58c846eb9c. NAMES NO
  ENZYME. Word for word: "Benztropine is highly protein bounded (95%), has a hepatic metabolism in animals, and is
  excreted primarily through the urine and bile unchanged."
- BENZTROPINE injection (prepared 19 March 2024), https://pdf.hres.ca/dpd_pm/00075055.PDF, saved 0086910a95f81462.pdf,
  SHA-256 0086910a95f814628ee7f7d7aea5f19cedb37d8546e2d33d374a529e2fac3c6e. No metabolism sentence, no enzyme.
- 00029138.PDF (an earlier PDP-BENZTROPINE) not read.
So benztropine's second agency is also silent on the enzyme: judgement of step 7 stands (nothing).
Next: scopolamine under 'hyoscine' at Health Canada.

## Step 11 (scopolamine, second agency attempts)
- Health Canada, ingredient 'hyoscine' (saved 1ca38490e58fa676.txt): only HYOSCINE BUTYLBROMIDE products, a different
  (quaternary) compound; their monographs were NOT read, since using them would be a gene by analogy. Under
  'scopolamine' the first 12 of 22 product pages carry no monograph link (step 9); the other 10 codes were not opened.
- Medsafe: the address https://www.medsafe.govt.nz/profs/datasheet/s/scopodermttspatch.pdf was the pass's guess at the
  data sheet's name; it answered 200 with an HTML page, not a data sheet (saved 9a0d9658be160b18.html, SHA-256
  9a0d9658be160b182f03479a3e030815643665f2478e5f20a1349f96c0039c9b). NOT a refusal and NOT a finding of absence: the
  data sheet's real address was not found. Owed: Medsafe's data sheet index, an EU national agency's SmPC.
So scopolamine has no second agency read. Judgement of step 6 stands: candidate, question QH1.

## Step 12 (end)
Model at the last step: still Fable 5.2 as far as the pass can see; no fallback notice was received.
All requests answered 200; no robots refusal, no human check, no permission request made or timed out; no text
addressed to an AI assistant met. No classifier stop. Files written: this log, _sweep_h.md, _rows_h.csv (no rows),
pages_index_h.tsv. Scratch helpers in /tmp (fu_h.py, sent_h.py, lab_h.py, dpd_h.py) are not part of the record.
- Addendum to step 11: the Medsafe page's title is "Page not found" (the site answers 200 for a missing page). pages_index_h.tsv given its header line; 36 answers, all read True, status 200.
