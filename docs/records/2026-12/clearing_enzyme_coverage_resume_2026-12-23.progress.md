# Progress log: clearing-enzyme coverage, resumed pass (23 December 2026)

Report: `clearing_enzyme_coverage_resume_2026-12-23.md`. Rows: `clearing_enzyme_coverage_resume_2026-12-23_rows.csv`.

- **Model.** The system prompt names the model Fable 5.2 (`claude-fable-5-2`). The work is research; it runs on Fable.
- **Scope.** Section 12.2 items 6, 3 and 5 of `clearing_enzyme_coverage_2026-12-08.md`, in that order. Out of scope:
  batch F, the 38 v5 medications, the AGNP guideline, licence verification and bibliography entries, the UK eMC.
- Checkout: origin/main at e8a53410, working tree clean at start.

## Step 0. Read the predecessor's record

Read the head note, the block added 12 December 2026 (sections 0, 3, 9, 12) of the 8 December record. Next: the
tools, the CSV, decision 9.34, the check and recheck of 12 December.

## Step 1. Item 6 (a): Health Canada's product database for the twelve (23 December 2026, 19:19 to 19:25 UTC)

Tools: `clearing_enzyme_coverage_resume_2026-12-23/fetch.py` (wraps `experiments/read_public_page.py`, retries
transient answers, appends to `pages_index.tsv` in that folder). Saved pages: `data/raw/public_pages/fable_2026-12-23_p5resume/`
(out of git), named by the first 16 hex characters of the SHA-256.

- Read `https://health-products.canada.ca/api/drug/activeingredient/?lang=en&type=json&ingredientname=<name>` for
  benperidol, betahistine, bromazepam, dothiepin, dosulepin, ethotoin, methysergide, moclobemide, pergolide,
  procyclidine, secobarbital, sulpiride, thiopental. All answered 200; robots file admitted the reader.
  Products listed: betahistine 33, bromazepam 24, moclobemide 21, procyclidine 10, thiopental 9, pergolide 5,
  secobarbital 4, methysergide 1. **No product under the name:** benperidol, dothiepin, dosulepin, ethotoin, sulpiride.
- Read the product page `https://health-products.canada.ca/dpd-bdpp/info?lang=eng&code=<code>` for every code of
  methysergide (422), pergolide (61735, 61736, 61737, 89678, 107615), procyclidine (ten codes), secobarbital (7, 8, 10,
  582), thiopental (nine codes). **Monograph links:** none for methysergide (SANSERT, cancelled post market), none for
  procyclidine (nine cancelled; PENDO-PROCYCLIDINE 91233 "Approved", no monograph link), none for secobarbital (all
  four cancelled), none for thiopental (all nine cancelled). Pergolide: the three PERMAX codes are cancelled with no
  link; PRASCEND (89678, `pdf.hres.ca/dpd_pm/00063896.PDF`) and ZYGOLIDE (107615, `00086877.PDF`) carry links, to be
  checked whether they are veterinary products (Prascend is a horse product elsewhere).
- So decision 9.34's "per-drug lottery" gives: a monograph on Health Canada's host for betahistine, bromazepam and
  moclobemide (addresses already in `configs/second_agency_binding_sentences.csv`, from the passes of 14 December
  2026), possibly pergolide; none for the other eight.
- Next: fetch the monographs (betahistine 00083994 and 00045254; bromazepam 00062288 and 00047246; moclobemide
  00061932 and 00035158; pergolide 00063896), extract the metabolism sentences.

## Step 2. Health Canada monographs read (19:27 to 19:35 UTC)

All on `pdf.hres.ca` (robots admitted), saved as PDF with `pdftotext -layout` text beside (`<name>.pdf.txt`):

| Medication | Monograph | Address | Saved copy (SHA-256 is the reader's, full value in `pages_index.tsv`) |
|---|---|---|---|
| betahistine | SERC (control no. 299757) | https://pdf.hres.ca/dpd_pm/00083994.PDF | `28c587310384b528.pdf`, SHA-256 28c587310384b52856b43bb7866f660c1338fa6d55e5221cf931749b0f6ecd58 |
| betahistine | APO-BETAHISTINE, revised 4 May 2018 | https://pdf.hres.ca/dpd_pm/00045254.PDF | `e7952c28cdcc0591.pdf`, e7952c28cdcc0591318d5519a5f2283921a9fdc8765767b5a50e502ce97918cc |
| bromazepam | Teva-Bromazepam, revised 27 July 2021 | https://pdf.hres.ca/dpd_pm/00062288.PDF | `6dce31a55e0bbcae.pdf`, 6dce31a55e0bbcaefcba235019c1077704008a26a8bfc4b50142905deb5a15bf |
| bromazepam | LECTOPAM (Hoffmann-La Roche), revised 6 September 2018 | https://pdf.hres.ca/dpd_pm/00047246.PDF | `b8bc9640ce5ce12c.pdf`, b8bc9640ce5ce12c6dc2259739c0b0adccab030bba411333063cde75ff3359ed |
| moclobemide | MANERIX (Bausch Health) | https://pdf.hres.ca/dpd_pm/00061932.PDF | `978c37ff1c966eb6.pdf`, 978c37ff1c966eb66a425e0405cde3d52ba8be494fe13f1ccba56766df887aec |
| moclobemide | TEVA-MOCLOBEMIDE | https://pdf.hres.ca/dpd_pm/00035158.PDF | `2cd63ca1bb278a43.pdf`, 2cd63ca1bb278a43fb89e39abc503777733e3b99ff9576f41bb4f1451c7d63c4 |
| pergolide | Prascend | https://pdf.hres.ca/dpd_pm/00063896.PDF | `0d15ad712d8bf546.pdf`, 0d15ad712d8bf546927ff2b159004c645892466142e0c4614eb4b8fd1f32b902 |

What they showed:

- **pergolide**: Prascend's document is a veterinary label ("Pergolide (as pergolide mesylate) 1 mg tablets for horses
  Veterinary Use Only"). Not a human product monograph; nothing taken from it. ZYGOLIDE (00086877) not fetched: same
  ingredient list entry type, checked next only if needed. The three human PERMAX products are cancelled with no
  monograph link. So Health Canada gives nothing for pergolide.
- **bromazepam** (both monographs, same wording apart from the product name): "Bromazepam is metabolized, at least in
  part, through cytochrome P450 (CYP450). However, the specific CYP isozymes involved have not been identified.
  Nevertheless, the observations that a strong CYP3A4 inhibitor (itraconazole) and a moderate CYP2C9 inhibitor
  (fluconazole) had no effect on the pharmacokinetics of bromazepam suggest that these isozymes are not involved to a
  major extent. The pronounced interaction with fluvoxamine points to co-involvement of CYP1A2" (Teva, lines 630 to
  636 of the text; LECTOPAM lines 568 to 574 with "LECTOPAM" for "bromazepam"). Also "Combined administration with
  fluvoxamine, an inhibitor of CYP1A2, results in significantly increased bromazepam exposure (2.4-fold increase in
  AUC) and elimination half-life (1.9-fold)." and "The specific enzymes involved in the metabolism of bromazepam have
  not been fully elucidated." => CYP1A2 named for the medication (co-involvement); CYP3A4 and CYP2C9 named as not
  involved to a major extent.
- **moclobemide** (both): "Because MANERIX is partly metabolized by polymorphic isozymes (CYP2C19 and CYP2D6), blood
  levels of the drug can be affected in patients with genetically or drug-induced poor metabolism." (MANERIX lines 773
  to 775; Teva lines 107 to 109 with "moclobemide"). AUC in slow metabolisers about 1.5 times that in extensive
  metabolisers. => CYP2C19 and CYP2D6 named. To set against the earlier sweep's PMID 8880082 (CYP2D6 "does not play a
  major role"): a disagreement of degree to record beside the row.
- **betahistine** (both): metabolised "rapidly and almost completely" into 2-pyridylacetic acid; no enzyme in the
  metabolism paragraph. The interaction table (SERC section 9.4, Table 3; source of evidence "In vitro") reads: "Drugs
  that inhibit monoamino-oxidase (MAO) including MAO subtype B (e.g. selegiline)", effect "Inhibition of betahistine
  dihydrochloride metabolism". => MAO named as a family, subtype B named inside it. Whether that names MAOB for the
  edge is a question for the owner; literature to be searched in (d).

Next: openFDA retry for the twelve by `spl_product_data_elements` (commit 458c476b of 14 December 2026 found
secobarbital's US label has an empty harmonised block, which explains round 1's 404 under the generic name); then the
other agencies whose documents decision 9.176 admitted (HPRA, Medsafe) for those Health Canada lacks.

## Step 3. openFDA retry by product data elements, and other agencies (19:36 to 19:50 UTC)

**openFDA** (`https://api.fda.gov/drug/label.json?search=spl_product_data_elements:"<name>"&limit=5`, one request per
name; saved under the folder above, see `pages_index.tsv`). 404 for benperidol, betahistine, bromazepam, dosulepin,
dothiepin, moclobemide, sulpiride. **A US label answered for six of the twelve**, each with an empty harmonised
`openfda` block, which is why round 1's search on `openfda.generic_name` met 404:

| Medication | Set id, effective time | Saved response | What the label says of clearance |
|---|---|---|---|
| ethotoin | afcb9d60-3668-3890-5fed-f0794a12509d, 20221212 (also a9ad9c6e-..., 20100625) | `be5c903e211f4c5b.txt` | "The drug exhibits saturable metabolism with respect to the formation of N-deethyl and p-hydroxyl-ethotoin, the major metabolites."; "the drug is apparently biotransformed by the liver" (mice). No enzyme. |
| methysergide | 3fae28ee-700e-4d4f-a040-02ef01a2aeb4, 20171001 | `be1bd71b2b2c905b.txt` | no clinical pharmacology section; no metabolism sentence |
| pergolide | 992af0bf-b527-4d65-91df-6baecaa6ffdd, 20091216 (also 18ecff0f-..., 20120709) | `020cbac8b4a729f6.txt` | "At least 10 metabolites have been detected, including N-despropylpergolide, pergolide sulfoxide, and pergolide sulfone."; "The major route of excretion is the kidney." No enzyme. |
| procyclidine | 4cfdbdbe-1126-4566-6aba-4813c074d2f5, 20110829 | `2cefd789d096221d.txt` | no metabolism sentence |
| secobarbital | 19647025-6c7b-4079-8040-51e26347b014, 20160831 (also d892a312-..., 20151101) | `cb25eafd50a64200.txt` | "Barbiturates are metabolized primarily by the hepatic microsomal enzyme system, and the metabolic products are excreted in the urine and, less commonly, in the feces." Family (microsomal enzymes), class statement, no member. |
| thiopental | f9e3d9fc-59fe-453c-a799-6f4d3eacaf36, 20110207 | `3b17a810633ce168.txt` | "Pentothal is largely degraded in the liver and to a smaller extent in other tissues, especially the kidney and brain." No enzyme. |

So for these six the 8 December record's "no US label answered" is corrected: a label exists and names no member
enzyme. They move to the group "a US label was read and is silent on the enzyme" (secobarbital: family named).

**Other agencies, for the medications Health Canada or the US do not answer** (addresses from
`configs/second_agency_binding_sentences.csv`; agencies admitted by decision 9.176; CLAUDE.md "A failed source is not
a finished search"). All read 200, PDF saved with text beside:

| Medication | Document | Address | Saved, SHA-256 |
|---|---|---|---|
| dothiepin | HPRA SmPC, Prothiaden 75mg Coated Tablets, PA1235/005/002 | https://assets.hpra.ie/products/Human/13809/Licence_PA1235-005-002_27032024184406.pdf | `7ef96bb701d48f0d.pdf`, 7ef96bb701d48f0d4dd89435044e9583ee0e88af6aaaec514f41f19eb2608afd |
| dothiepin | Medsafe data sheet, DOSULEPIN VIATRIS | https://www.medsafe.govt.nz/profs/datasheet/d/Dopresscap.pdf | `96c791663112daac.pdf`, 96c791663112daac5c2f6ce10ab1a6be6886859dd7c1d54ec0bcab8fc615a314 |
| sulpiride | HPRA SmPC, Dolmatil 400mg Film-Coated Tablets, PA0540/147/002 | https://assets.hpra.ie/products/Human/18113/Licence_PA0540-147-002_20012020104515.pdf | `542bec61011bd8e3.pdf`, 542bec61011bd8e328c58d806903e83d07964d5e81a56fe5f8842b9f30e5c5b9 |
| sulpiride | HPRA SmPC, Sulpiride Grindeks 200 mg tablets, PA22992/009/003 | https://assets.hpra.ie/products/Human/37356/Licence_PA22992-009-003_27092022115110.pdf | `ba95ed9179a5c1db.pdf`, ba95ed9179a5c1db75c9e0d3218b3e1a5fc87d704687cbdfb3d21286524cc440 |
| moclobemide | HPRA SmPC, Manerix 150 mg Film-coated Tablets, PA23355/043/001 | https://assets.hpra.ie/products/Human/26280/Licence_PA23355-043-001_30012026105236.pdf | `ddab95b843589753.pdf`, ddab95b8435897537763127985a9838a4ea1009bead18403904b870d9a934398 |
| moclobemide | Medsafe data sheet, Aurorix | https://www.medsafe.govt.nz/profs/datasheet/a/aurorixtab.pdf | `07837132a2699b74.pdf`, 07837132a2699b7427be0d0b2874219f4c9ffa75ed70730a73d4354bcc613d4b |
| betahistine | HPRA SmPC, Betahistine dihydrochloride 16mg tablets, PA2315/078/002 | https://assets.hpra.ie/products/Human/27591/Licence_PA2315-078-002_26062025122057.pdf | `ee77dab4a4d137f1.pdf`, ee77dab4a4d137f1d0233c78f2b8505c15f0bb09764f496455c9189650c5be10 |
| betahistine | Medsafe data sheet, SERC | https://www.medsafe.govt.nz/profs/datasheet/s/serctab.pdf | `62253942b229a2c4.pdf`, 62253942b229a2c40a156ffb6e20f4df7b8e65d465345a389d227f777a881703 |
| bromazepam | HPRA SmPC, Lexotan 1.5mg Tablets, PA2239/008/001 | https://assets.hpra.ie/products/Human/30761/Licence_PA2239-008-001_03072025152535.pdf | `ae8a61021def7a1f.pdf`, ae8a61021def7a1fa0925d25610d27650c8f56dabd735590103fd9585422dcfd |

What they showed:

- **sulpiride** (both Irish SmPCs, section 5.2): "95% of the compound is excreted in the urine and faeces as unchanged
  sulpiride." => a `none` row (excreted unchanged), one agency, two holders.
- **dothiepin**: HPRA: "extensively metabolised in the liver. Metabolites include northiaden, dosulepin-S-oxide and
  northiaden-S-oxide." Medsafe: "Paths of metabolism are thought to include N-demethylation, S-oxidation and glucuronic
  acid conjugation." Routes, no enzyme. No edge.
- **moclobemide** (HPRA and Medsafe, same sentence): "Moclobemide has been shown to be metabolised in part by the
  polymorphic isoenzymes CYP2C19 and CYP2D6." and "Two studies conducted to investigate the magnitude of these effects
  suggested that, due to the presence of multiple alternative metabolic pathways, in general they are of no clinical
  significance". Agrees with Health Canada; three agencies, one holder's core text (Roche's Manerix/Aurorix), so the
  agencies' texts are likely not independent of each other.
- **betahistine** (HPRA and Medsafe): "In vitro data indicate an inhibition of betahistine metabolism by drugs that
  inhibit monoamino-oxidase (MAO) including MAO subtype B (e.g. selegiline)." (Medsafe spells "monoamine-oxidase").
  Same statement as Health Canada's table.
- **bromazepam** (HPRA Lexotan, section 5.2): same CYP1A2 sentence as Health Canada. Section 4.5 of the same SmPC adds
  "Pharmacokinetic interactions can occur when bromazepam is administered along with drugs that inhibit the hepatic
  enzyme CYP3A4 by increasing the plasma levels of bromazepam." and asks for caution with strong CYP3A4 inhibitors,
  which sits against its own 5.2 ("these isozymes are not involved to a major extent"). Recorded beside the row: no
  CYP3A4 row proposed, since the document's metabolism section says itraconazole had no effect.

Still no document for **benperidol** (no US label, no Health Canada product; the UK label is on eMC, out of this
pass's scope; MHRA's service answered 503 on 14 and 23 December per the carrier records) and nothing naming an enzyme
for ethotoin, methysergide, pergolide, procyclidine, secobarbital, thiopental, dothiepin.

Next: start the report (section 1, item 6 (a)) and the rows CSV; then (b) hydroxybutyrate literature.

## Step 4. Item 6 (c): Zanger and Schwab 2013 (PMID 23333322) (19:26 to 19:40 UTC)

- Europe PMC record (`EXT_ID:23333322 AND SRC:MED`, saved `0e18e7d9456f2638.txt`): DOI 10.1016/j.pharmthera.2012.12.007,
  Pharmacology & Therapeutics 2013; no PMCID, not in Europe PMC's full text; the record's licence field reads
  "cc by-nc-nd".
- Publisher: `https://doi.org/10.1016/j.pharmthera.2012.12.007` redirects to linkinghub.elsevier.com (a script stub,
  saved `4af81b9d9ee2413a.html`); `https://www.sciencedirect.com/science/article/pii/S0163725813000065` answered
  **HTTP 403, a refusal or a human check** (19:27:07 UTC). Respected; no cache or mirror.
- Crossref record (`https://api.crossref.org/works/10.1016/j.pharmthera.2012.12.007`, saved under SHA-256
  c30bad8a2bffdad44dbfe6bed7c9f8ad5c033f3a96d3be75b17f7796594f83ac): licence entries: two `tdm` entries (Elsevier
  user licence and tdmrep), and one `vor` entry `http://creativecommons.org/licenses/by-nc-nd/4.0/` starting
  2013-07-16. Recorded as read; the licence row is the session's, on Opus.
- Read through the **Consensus full-text tool** by DOI (CLAUDE.md admits it where the publisher refused the reader and
  the article's licence is an open one; precedent for a non-commercial Creative Commons licence: Sepulveda 2009 in
  `licence_recheck_crossref_2026-12-08.md`). **Read by passages, not whole**: three queries (20, 12 and 3 passages)
  aimed at Table 3 (substrates by major metabolising P450) and at the medications still unsourced. The tool keeps no
  file; the passages returned were positions 5, 7, 28, 29, 30, 44, 62, 81, 83, 106, 122, 127, 139, 141, 167, 168, 171,
  172 and reference-list positions. Table 3 arrives in fragments (positions 167, 168, 171, 172 and probably others not
  returned).
- **What it showed.** In the fragments returned, none of the 47 medications is listed. Of the study medications that
  already have rows, the fragments list among others hydromorphone N-demethylation (3A4 column, with 2C9), diphenhydramine
  N-demethylation (2D6 column, with 1A2, 2C9, 2C19), dihydrocodeine O-demethylation (2D6), amphetamine 4-hydroxylation
  (2D6), atomoxetine, duloxetine, mirtazapine, quetiapine, ziprasidone, zolpidem. The table's note: "Substrates/pathways
  are grouped by the major metabolizing P450 enzyme in liver with other contributing enzymes given in parentheses."
  So it is a candidate second source (a review, citing primary work) for item 3's single-source rows, to be used
  only for a row whose table entry was actually returned and read.
- **Not done:** the whole text was not read (about 40 pages; the passages cover the role-in-metabolism paragraph of
  each family and four fragments of Table 3). The parts of Table 3 not returned are unread. A Consensus rendering is
  not the version of record; a quotation from it needs a second rendering.

Next: (b) hydroxybutyrate literature and (d) the wider sweep, by Europe PMC's REST service at one request a second.

## Step 5. Item 6 (b): hydroxybutyrate's literature (on Fable 5.2, before the model switch)

Europe PMC REST, one request a second, through `epmc_wide.py` (the script is beside this log; it writes
`epmc_wide_digest.txt` and decides nothing). Five queries for this medication (A, B and three extra ones aimed at the
enzyme activities its US label names): hit counts 88, 74, 66, 53 and 5; saved responses `6787387bf8dcc919.txt`,
`549c5d2c0a7171ff.txt`, `6d9123a3e94ead3a.txt`, `568320778c1a0378.txt`, `7ab4b23364c8ee34.txt`.

Papers that name this medication together with a gene, read as abstracts (the digest holds the sentences):

- **PMID 25256836** (Alzeer and Ellis, Biochem Pharmacol 2014, DOI 10.1016/j.bcp.2014.09.004): knock-down of
  **AKR1A1** in human HepG2 cells, with the NADP-dependent oxidising activity on this medication falling by 82% at 10 mM
  and the intracellular level doubling at 50 microM. Human cells, the medication itself, a member gene: this is the
  candidate the label's unnamed "cytosolic NADP+-linked enzyme" leaves open.
- **PMID 19013439** (Lyon et al., Chem Biol Interact 2009, DOI 10.1016/j.cbi.2008.10.025): human SH-SY5Y cells;
  transcripts for AKR1A1, AKR7A2, ALDH5A1 and GABA-T detected, and the **ADHFE1** transcript present. Activities
  reported for the enzymes of this medication's metabolism; the abstract does not attribute a share to one of them.
- **PMID 16616524** (Kardon et al., FEBS Lett 2006, DOI 10.1016/j.febslet.2006.02.082): identifies the gene of
  hydroxyacid-oxoacid transhydrogenase as the iron-dependent alcohol dehydrogenase gene (**ADHFE1**, chromosome
  8q13.1); the enzyme was purified from rat liver and the mouse homologue overexpressed in HEK cells. So the gene of
  the label's mitochondrial "transhydrogenase" is named, but by a rat and mouse enzyme with a human gene assignment,
  not by a human measurement.
- Also returned, bearing on the metabolite and not on the medication's clearance: PMID 10518801 and PMID 12604212
  (succinic semialdehyde reductase, which makes this medication rather than clears it) and PMID 28300620 and PMID
  25515097 (the transhydrogenase reaction, in mitochondria).

**Reading of these for the rows is NOT completed**: see the stop note below.

## Step 6. Item 6 (d): the wider sweep ran; its results are unread

`epmc_wide.py` was run for all 47 medications (plus the ten family-or-mechanism ones already in its list). It made
**97 Europe PMC requests, every one answered 200**, at one request a second, and wrote `epmc_wide_digest.txt`
(47 medications; queries A, B and, for hydroxybutyrate, C1 to C3). Saved responses are in
`data/raw/public_pages/fable_2026-12-23_p5resume/` (16 MB) and indexed in `pages_index.tsv` beside this log. The
digest holds, per paper, the abstract sentences naming an enzyme token, marked `-` where the sentence also names the
medication and `~` where it does not.

**Only hydroxybutyrate's digest was read** (step 5). The other 46 medications' digests are unread and no row rests on
them.

## STOP. The model fell back from Fable 5.2 to Opus 5 (23 December 2026, during step 6)

A system notice in this session changed the model to Opus 5 (`claude-opus-5`) while the sweep of step 6 was running.
CLAUDE.md, "Models": research is done on Fable, and "A research step whose model falls back from Fable is stopped and
reported, not finished on the fallback model." So this pass stops here.

- **Done on Fable 5.2** (steps 1 to 5): the Health Canada route, the openFDA retry, the other agencies' documents,
  Zanger and Schwab, and hydroxybutyrate's literature, with every reading recorded above.
- **Not done**: the rows CSV (no row was written; writing a row is turning a source into a claim, which is research),
  item 6 (d)'s reading of the 46 digests, and items 3 and 5 of section 12.2, which were not begun.
- **Done after the switch, as engineering only**: letting the fetch sweep of step 6 finish saving its pages, so the
  work is not lost, and writing this log and the report's record of what Fable read. No source was judged and no row
  or claim was made after the switch.

---

# Restart (second Fable pass), 23 December 2026

- **Model.** The system prompt of this pass names the model Fable 5.2 (`claude-fable-5-2`). The work is research and
  runs on Fable. If a notice changes the model, the pass stops and says so here.
- **Scope of the restart**, as its brief sets it: (1) write the candidate rows the record states into the rows CSV,
  each quotation first checked word for word against its saved copy; rows that Q1, Q2 or Q3 would decide are recorded
  as candidates with the question named, not as rows; (2) read the 46 unread parts of `epmc_wide_digest.txt` and
  follow promising hits; (3) correct, in this pass's own record, the grouping of the six medications that have a US
  label after all. Out of scope: batch F, the 38 v5 medications, AGNP, CPIC's policy, licences and bibliography
  entries, the UK eMC. No commit, no push, no committed document edited.

## R-step 0. Read the predecessor's work (no source re-read)

Read: the log above and the record; the 8 December record's head, its block of 12 December (sections 0, 3, 9, 12) and
sections 2, 5 and 6; exploration item 24; the column order and conventions of `proposed_clears_rows.csv` (its present
rows for betahistine, bromazepam, moclobemide, sulpiride: role `unknown`, "none read"; hydroxybutyrate: line 186,
the row item 12 says is wrong). Next: R-step 1, check each quoted sentence against its saved copy.

## R-step 1. Quotations checked against their saved copies (no page fetched)

Tool: `clearing_enzyme_coverage_resume_2026-12-23/check_quotes.py` (collapses white space, tests for a literal
substring, recomputes the saved file's SHA-256 against its name). Results, saved copies in
`data/raw/public_pages/fable_2026-12-23_p5resume/`:

- **Found word for word, SHA-256 matching**: moclobemide's sentence in MANERIX (`978c37ff1c966eb6`, text lines 773 to
  775), TEVA-MOCLOBEMIDE (`2cd63ca1bb278a43`, with "moclobemide" for "MANERIX"), HPRA Manerix (`ddab95b843589753`,
  lines 361 to 366) and Medsafe Aurorix (`07837132a2699b74`); bromazepam's four-sentence metabolism passage in
  Teva-Bromazepam (`6dce31a55e0bbcae`) and the fluvoxamine sentence with its 2.4-fold figure; LECTOPAM
  (`b8bc9640ce5ce12c`, lines 568 to 574, "LECTOPAM" for "bromazepam", and a cross-reference after "CYP1A2");
  Lexotan (`ae8a61021def7a1f`, lines 389 to 393, with the cross-reference "(see section 4.5 Interaction with other
  medicinal products and other forms of interaction)" between "fluvoxamine" and "points to") and its section 4.5
  CYP3A4 sentence; sulpiride's sentence in Dolmatil (`542bec61011bd8e3`, lines 382 to 383) and Sulpiride Grindeks
  (`ba95ed9179a5c1db`, "95 %"); betahistine's sentence in the HPRA SmPC (`ee77dab4a4d137f1`) and Medsafe's SERC
  (`62253942b229a2c4`, "monoamine-oxidase"); dothiepin's in Prothiaden (`7ef96bb701d48f0d`) and DOSULEPIN VIATRIS
  (`96c791663112daac`).
- **Not a literal substring, checked by eye**: the two cells of betahistine's Health Canada table
  (`28c587310384b528`, text lines 315 to 319). The table's columns are interleaved in the text layer; read down the
  columns, the cells are as the record quotes them ("Drugs that inhibit monoamino-oxidase (MAO) including MAO subtype
  B (e.g. selegiline)" | "In vitro" | "Inhibition of betahistine dihydrochloride metabolism" | "Caution is recommended
  when using betahistine dihydrochloride and MAO inhibitors (including MAO-B selective) concomitantly.").
- **One wording corrected**: the record's sulpiride sentence in Dolmatil reads "95% ..." as quoted; the Canadian
  moclobemide figure ("approximately 1.5 times greater") is at MANERIX lines 777 to 780, as the record paraphrases.
- **Hydroxybutyrate's three abstracts** printed from the saved Europe PMC responses (`568320778c1a0378`,
  `6d9123a3e94ead3a`, `6787387bf8dcc919`): PMID 25256836's sentence is "Demolishing AKR1A1 expression in HepG2 cells
  leads to significant 82% decrease in NADP-dependent GHB-dehydrogenase activity at high concentration (10mM) of
  GHB." The record's paraphrase holds. The abstract also says "A high Km aldehyde reductase has previously been
  reported to catalyse the NADP-dependent oxidation of GHB at high concentrations. It is assumed that this enzyme is
  identical to the aldo-keto reductase AKR1A1, but its role in GHB oxidation has not been fully evaluated."
  PMID 16616524 and PMID 19013439 read as the record states them.

Next: R-step 2 for the four medications with candidate rows (their parts of the wide digest), so a row's second
source is known before the row is written.

## R-step 2a. Wide digest read for betahistine, bromazepam, moclobemide, sulpiride

Read with `digest_view.py` (beside this log): every paper's title, every sentence naming the medication, and the
other sentences carrying a member-level enzyme name.

- **betahistine** (2 + 0 hits): PMID 37920833 (Strupp et al., Front Neurol 2023): "This phase 1 trial shows that the
  MAO-B inhibitor selegiline increases betahistine bioavailability by a factor of about 80 to 100." A clinical
  measurement, independent of the agencies' in-vitro statement, and still MAO-B named through an inhibitor: it bears
  on Q1 and does not answer it. PMID 400421 is not about clearance.
- **bromazepam** (2 + 3): PMID 14517708 (Oda et al., Eur J Clin Pharmacol 2003): "The pharmacokinetics and
  pharmacodynamics of bromazepam were not affected by itraconazole, suggesting that CYP3A4 is not involved in the
  metabolism of bromazepam to a major extent." Independent support for the labels' negative statement on CYP3A4, and
  it sits against Lexotan's section 4.5. PMID 9435993 (Sproule et al., Clin Pharmacokinet 1997, review): fluvoxamine
  inhibits "via CYP3A. CYP2C19 and CYP1A2, the metabolism of several benzodiazepines, including alprazolam,
  bromazepam and diazepam": three enzymes and three medications in one list, so it attributes none to bromazepam.
  Follow-up owed in this pass: the clinical fluvoxamine study itself.
- **moclobemide** (185 + 48, 25 kept each): PMID 11309556 (Yu et al., Clin Pharmacol Ther 2001): "Our results show
  that CYP2C19 is an important enzyme in the elimination of moclobemide and that it is extensively inhibited by
  omeprazole in extensive metabolizers, but not in poor metabolizers." A genotyped clinical study: an independent
  second source for CYP2C19. PMID 12595913 (Bonnet, CNS Drug Rev 2003, review): "Moclobemide is a substrate of
  CYP2C19." PMID 38956296 (DPWG guideline 2024): a CYP2C19 gene interaction for moclobemide, no therapy adjustment.
  PMID 8880082 (Härtter et al. 1996): "These results indicate that the cytochromal isoenzyme CYP2D6 does not play a
  major role in the metabolic degradation of moclobemide." PMID 11531003 (Hoskins et al. 2001): N-oxidation
  "predominantly catalysed by FMOs with a potentially small contribution from cytochrome P450 isoforms" (no FMO
  member named in the abstract sentences). The other hits concern moclobemide as an inhibitor of MAO-A.
- **sulpiride** (29 + 54): no hit names an enzyme clearing it. PMID 15635191 (Niwa et al. 2005) shows it does not
  inhibit CYP activities, which is not about its own clearance. Nothing against the `none` row; no second source for
  it either. A targeted query is the follow-up.

## R-step 2b. Follow-up searches for the four (Europe PMC REST, one request a second, `followup.py`)

Four requests, each answered 200 (indexed in `pages_index.tsv`):

- `ABSTRACT:"bromazepam" AND ABSTRACT:"fluvoxamine"` (saved `5439be263acfc873.txt`, 10 hits). No primary report of
  the fluvoxamine interaction is among them. Two reviews list bromazepam among the medications "whose metabolic
  elimination is impaired by fluvoxamine" (PMID 7988100, Perucca et al., Clin Pharmacokinet 1994; PMID 8846617, van
  Harten, Clin Pharmacokinet 1995, which also says fluvoxamine inhibits "particularly CYP1A2"). Neither attributes
  bromazepam's clearance to CYP1A2 in a sentence of its own. So **bromazepam-CYP1A2 has no literature source**; it
  rests on the agencies' documents.
- `TITLE:"moclobemide" AND (ABSTRACT:"CYP2C19" OR ABSTRACT:"mephenytoin")` (saved `b8605daee0d8d4bd.txt`, 7 hits).
  **PMID 7781267** (Gram et al., Clin Pharmacol Ther 1995, DOI 10.1016/0009-9236(95)90230-9): "Poor metabolizers of
  S-mephenytoin had lower moclobemide clearance values (median, single dose: 16.1 versus 43.2 L.hr-1; steady state:
  13.4 versus 22.1 L.hr-1) ..." and "Moclobemide thus partially undergoes oxidative metabolism by way of the
  polymorphic CYP2C19." All subjects were extensive metabolisers of sparteine. With PMID 11309556 this gives
  **moclobemide-CYP2C19 two independent clinical papers**, so that row has a second kind of source whichever way Q3
  is answered. A size is stated (clearance in poor against extensive metabolisers).
- `TITLE:"sulpiride" AND ABSTRACT:"unchanged" AND (urine OR urinary OR renal)` (saved `60ee3f5a2430bf07.txt`, 13
  hits). Human studies: PMID 6491918 (Bressolle et al., J Pharm Sci 1984): "sulpiride is mainly excreted unchanged by
  the renal route, 93.1 +/- 6.6% of the administered dose being recovered unchanged in urine" (intramuscular);
  PMID 1815069 (Brès and Bressolle, J Pharm Sci 1991): "the mean +/- SD recovery in form of the unchanged drug was
  90.0 +/- 9.68% of the administered dose" (intravenous and intramuscular); PMID 7418717 (Wiesel et al., Eur J Clin
  Pharmacol 1980): "Following intravenous administration, 70 +/- 9% of the dose was recovered unchanged in urine
  within 36 h". **An independent second source for sulpiride's `none` row**, with a difference in size to record
  (70% against 90 to 93%, and the SmPCs' 95% in urine and faeces together). A rat study (PMID 538089) has about one
  third metabolised; not human, recorded only.
- `ABSTRACT:"betahistine" AND (monoamine oxidase OR MAO) AND (metabolism ...)` (saved `fb6897dcf689f350.txt`, 2
  hits). PMID 29532287 (Strupp et al., J Neurol 2018) is marked **"Retracted Publication"** in Europe PMC's record:
  nothing is taken from it. PMID 37538257 is a rat study that speaks of "a major first-pass metabolism by monoamine
  oxidases (MAOs)", the family. So for Q1 the independent evidence is PMID 37920833 alone.

Next: write the rows (R-step 3).

## R-step 3. The rows were written (on Fable 5.2)

Tools beside this log: `rows_spec.json` (the pass's reading, one object a row, each evidence item naming its saved
copy and its quotation), `rows_build.py` (refuses to write any row unless every quotation is literally in the saved
copy named and that file's SHA-256 begins with its stem; it composes `curation_note` from the evidence so no
quotation is retyped) and `check_quotes.py` (R-step 1). `clearing_enzyme_coverage_resume_2026-12-23_rows.csv` now
holds **five rows** in the column order of `proposed_clears_rows.csv` (MD5 `a19fa27283f0b74713f06badb5b47c01`):

| Medication | Enzyme | Role | Edge | Sources |
|---|---|---|---|---|
| moclobemide | CYP2C19 | contributing | yes | four agency documents (Health Canada MANERIX and TEVA-MOCLOBEMIDE, HPRA Manerix, Medsafe Aurorix) + PMID 11309556 and PMID 7781267 |
| moclobemide | CYP2D6 | minor | yes | the same agency documents, with PMID 8880082's "does not play a major role" recorded as a disagreement |
| bromazepam | CYP1A2 | contributing | yes | Health Canada Teva-Bromazepam and LECTOPAM, HPRA Lexotan; no paper (PMID 14517708 recorded, on CYP3A4 only) |
| sulpiride | — | none | no | two HPRA SmPCs + PMID 7418717, 6491918, 1815069 (a difference in size recorded) |
| hydroxybutyrate | AKR1A1 | main | yes | the US label (LUMRYZ, set id 10e5e40c-52f3-4c73-8a34-2c29c690a934, effective 20260908, read again today, saved `938d4fa7867b3b74.txt`) for the activity + PMID 25256836 for the gene in human cells, PMID 19013439 as a second mention |

**Left as candidates, not rows, because an owner question decides them** (brief's instruction): betahistine-MAOB
(Q1; the only independent evidence is PMID 37920833, and PMID 29532287 is marked a retracted publication in Europe
PMC and is not used) and hydroxybutyrate-ADHFE1 (Q2). Q3 (whether one holder's two brand names count as one source)
changes no row's existence; each affected row carries the counting question in its note.

The label of hydroxybutyrate was re-read today because the 8 December saved copy (`fable_2026-12-08_p5/
f882392ec581fbf9.txt`) is not on this container: one openFDA request, answered 200, four current set ids, all four
carrying the same two sentences (three with "that catalyzes" for "which catalyzes").

## STOP. The model fell back from Fable 5.2 to Opus 5 (23 December 2026, after R-step 3)

A system notice in this session changed the model to Opus 5 (`claude-opus-5`) immediately after the rows were built.
CLAUDE.md, "Models": "A research step whose model falls back from Fable is stopped and reported, not finished on the
fallback model." So this restart stops here, as its predecessor did.

- **Done on Fable 5.2**: R-step 0 (reading the predecessor's work), R-step 1 (every quotation checked against its
  saved copy), R-step 2a and 2b (the four medications' wide-digest parts and four follow-up searches), R-step 3 (the
  five rows, with the one openFDA re-read).
- **Not done**: the brief's scope item 2 beyond those four medications - **42 of the 46 unread digest parts are still
  unread** (betahistine, bromazepam, moclobemide and sulpiride were read here); and scope item 3, the grouping
  correction, which stands written in the predecessor's record (section 1.1 and the table of section 6) and was not
  restated in a section of this restart's own.
- **Done after the switch, as clerical work only**: this stop note and the status note in the record. No source was
  judged, no row written or changed and no claim made after the switch.

---

# Second restart (third Fable pass), 23 December 2026

- **Model.** The system prompt of this pass names the model Fable 5.2 (`claude-fable-5-2`). The work is research and
  runs on Fable. If a notice changes the model, the pass stops and says so here.
- **Scope**, as its brief sets it and nothing else: read the 42 medications of `epmc_wide_digest.txt` whose parts no
  pass has read (all but betahistine, bromazepam, moclobemide, sulpiride and hydroxybutyrate); follow a promising hit
  to its abstract through Europe PMC; add a row through `rows_build.py` where the evidence supports one; candidates
  that an owner question decides are named, not written as rows. Out of scope: batch F (the eight of section 9.1,
  not retried), the 38 v5 medications, AGNP, CPIC's policy, licences and bibliography entries, the UK eMC, items 3
  and 5 of section 12.2. No commit, no push.
- The digest is read at `data/raw/public_pages/fable_2026-12-23_p5resume/epmc_wide_digest.txt` (moved out of git at
  filing).

## S-step 0. Read the predecessors' work (no source re-read)

Read: both blocks of this log with their stop notes, the record, the rows file, the tools. Next: check the digest's
SHA-256, list its medications, read them in the digest's order.

## S-step 1. The 42 unread digest parts, read in the digest's order

Digest SHA-256 checked: 8bede96690fb199d01534ce29fe3bffbfaa4093b94c13308133db1db74387207, as the filing note gives it.
Read with a copy of `digest_view.py` whose path points at the moved digest (the tool beside this log is unchanged),
and, where a part is long or a hit promising, the abstract itself from the saved Europe PMC response. "Nothing"
below means: no hit names a member enzyme as clearing the medication; it is not a finding that none clears it.

- **articaine** (A 1, B 1; one paper): PMID 9241093 (Vree et al., Br J Clin Pharmacol 1997): "55% of articaine was
  hydrolysed by plasma (20%) and tissue (35%) esterase activity to the metabolite articainic acid". An activity,
  no member. Nothing; the family row stands. Next: etomidate.
- **etomidate** (A 32, B 20): the hits concern its effects (steroidogenic P450s it inhibits, pseudocholinesterase it
  does not inhibit, PMID 7377532, 7377533, 493334), a pharmacogenetic association study of anaesthetic depth
  (PMID 36246646: CYP2C9 and UGT1A9 variants associated with depth scores, no clearance measured), and analogues
  (ET-26, methoxycarbonyl etomidate). None names the esterase that hydrolyses it. Nothing. Next: naratriptan.
- **naratriptan** (A 1, B 3): receptor pharmacology only. Nothing. Next: lasmiditan.
- **lasmiditan** (A 1, B 0): PMID 33287305, a review of interactions; its one sentence lists CYP3A4 inhibitors among
  the interactions discussed and attributes nothing. Nothing. Next: oxcarbazepine.
- **oxcarbazepine** (A 48, B 44): most hits are about what it induces or inhibits in other medications, or about
  variant associations with the active metabolite's concentration (UGT2B7, UGT1A9, ABCC2; association studies, no
  reaction phenotype). Two hits do name members for the reduction that clears the parent: PMID 36310032 (Ichida et
  al., Drug Metab Dispos 2023) measures the contribution of each cytosolic reductase in human liver and puts this
  medication among those "predominantly catalyzed by cytosolic isoforms"; a follow-up search found
  **PMID 25063510** (Malatkova et al., Chem Biol Interact 2014), human liver subcellular fractions and recombinant
  enzymes, naming AKR1C1, AKR1C2, AKR1C3, AKR1C4 as the highest activities with CBR1 and CBR3 significant. The US
  label names "cytosolic reductases" with no member, so these papers name the members the label leaves open.
  **Candidate rows**, two human in-vitro sources. Next: oxymorphone.
- **oxymorphone** (A 10, B 45): nearly every hit treats this medication as the metabolite of another opioid, so the
  enzymes named (CYP2D6, CYP3A) are those forming it, not clearing it. For its own clearance the label names UGT with
  no member. A follow-up search (`ABSTRACT:"oxymorphone" AND (UGT2B7 OR glucuronosyltransferase)`, saved
  `b707718426bd4b24.txt`, 3 hits) returned no reaction-phenotyping study of this medication's own glucuronidation:
  PMID 27692933 phenotypes the parent opioid's glucuronidation (UGT2B7, UGT2B4), not this one's, and PMID 38171419 is
  a simulation whose UGT2B7 phenotype is applied to this medication without measuring it. **Nothing** that names a
  member for this medication's own clearance; the family row stands. Next: phenelzine.

## STOP (twice over). A safety classifier stopped one reply, and the model then fell back from Fable 5.2 to Opus 5

Two things ended this third pass, in this order, both on 23 December 2026:

1. **A safety classifier stopped a reply** mid-way through the oxymorphone step (the reply that was about to log
   oxcarbazepine's and oxymorphone's findings and to read the next medications). The pass did not reproduce that
   reply's content; it wrote the two findings to this log in a fresh, shorter reply instead, which is why the
   oxcarbazepine and oxymorphone entries above are compressed. The same classifier has stopped the batch-F step of the
   8 December record on every model that tried it (section 12.2, item 1); this is the second kind of step it has
   stopped in this line of work.
2. **A system notice then changed this session's model to Opus 5** (`claude-opus-5`). CLAUDE.md, "Models": research
   runs on Fable and "A research step whose model falls back from Fable is stopped and reported, not finished on the
   fallback model." So the pass stops here, as both of its predecessors did.

- **Done on Fable 5.2 (S-step 0 and S-step 1 as far as it got): 6 of the 42** digest parts read - articaine,
  etomidate, naratriptan, lasmiditan, oxcarbazepine, oxymorphone - with two follow-up Europe PMC searches
  (oxcarbazepine's reductases, saved `a79d6c8fcec4abdf.txt`; oxymorphone's glucuronidation, saved
  `b707718426bd4b24.txt`), both answered 200 at one request a second. Every reading is logged above.
- **Not done**: the remaining **36** digest parts (phenelzine onward in the digest's order: phenelzine,
  pyridostigmine, remifentanil, rivastigmine, scopolamine, benztropine, butorphanol, chlordiazepoxide, disulfiram,
  droperidol, dyclonine, fluphenazine, flurazepam, hydroxyzine, isocarboxazid, mepivacaine, meprobamate,
  methohexital, methsuximide, molindone, neostigmine, pentazocine, primidone, procaine, prochlorperazine,
  thiothixene, tranylcypromine, trihexyphenidyl, benperidol, dothiepin, ethotoin, methysergide, pergolide,
  procyclidine, secobarbital, thiopental); and **the two oxcarbazepine rows were not written** - the reading that
  supports them is above, and a later Fable pass can write them from the two saved responses without refetching.
- **No row was written or changed by this pass**, so the rows file still holds the restart's five rows. **Nothing was
  judged after the switch**: this stop note and the record's closing block are the only text written on Opus 5.
