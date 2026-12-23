# Clearing-enzyme coverage, resumed pass: the routes not yet taken (23 December 2026)

**Class: record. The pass proposes; it rules nothing. Nothing here is built, committed to a config or ruled.**
It resumes pass P5 of `clearing_enzyme_coverage_2026-12-08.md`, working section 12.2 items 6, 3 and 5 of that record,
in that order. Its working log is `clearing_enzyme_coverage_resume_2026-12-23.progress.md`, written from the first
step; its rows file is `clearing_enzyme_coverage_resume_2026-12-23_rows.csv`, which holds the five rows the restarted
pass wrote (the block at the end of this record; the first pass left it with its header alone).
The 8 December record and every other committed document are untouched.

## Status: the pass stopped when the model fell back from Fable

**Steps 1 to 5 ran on Fable 5.2 (`claude-fable-5-2`), as the system prompt stated and the log records.** During step 6
a system notice changed this session's model to **Opus 5** (`claude-opus-5`). CLAUDE.md, "Models": research runs on
Fable, and "A research step whose model falls back from Fable is stopped and reported, not finished on the fallback
model." So the pass stopped there.

What that leaves:

- **Finished on Fable:** item 6 (a) (a second agency for the twelve with no US label answering), item 6 (c) (Zanger
  and Schwab 2013) and item 6 (b) (the literature for hydroxybutyrate). Sections 1 to 3 below are their findings,
  each reading made before the switch.
- **Fetched but unread:** item 6 (d), the wider literature search. The sweep's 97 Europe PMC responses are saved and
  digested (section 4); only hydroxybutyrate's part of the digest was read. The other 46 medications are unread.
- **Not begun:** item 3 (second sources for the single-source main edges) and item 5 (the nine `none` rows with an
  unread EMA document).
- **No row was written by this first pass.** Writing a row turns a source into a claim, which is research, so the
  rows file carried only its header when the pass stopped. Sections 1 to 3 state what each proposed row would rest on,
  in enough detail for a Fable pass to write it from the saved copies without reading a page again. *(23 December
  2026: the restarted Fable pass wrote five of them from those copies; the block at the end of this record says which.)*

## Sources, and what each page said

Every page was read with `experiments/read_public_page.py` through `clearing_enzyme_coverage_resume_2026-12-23/fetch.py`,
which keeps the reader's limits (robots file first; a human check reported as a refusal; 429, 500, 503 and timeouts
retried after a wait, never a cache or a mirror) and appends each answer to `pages_index.tsv` beside this record.
Saved copies are in `data/raw/public_pages/fable_2026-12-23_p5resume/`, named by the first 16 characters of the
SHA-256, and stay out of git as every third-party page does. **No fetch was refused by a robots rule and no human
check was met**, except as section 3 notes. No page carried text addressed to an AI assistant. No licence verdict is
written here and no bibliography entry is drafted: both run on Opus, by CLAUDE.md.

*Filing note, 23 December 2026 (written by the session on Opus at filing, not by either pass).* The digest of the
wider search, `epmc_wide_digest.txt`, is text extracted from third-party pages, so it stays out of git as the pass of
8 December kept its own two digests: it is in `data/raw/public_pages/fable_2026-12-23_p5resume/` beside the saved
responses, SHA-256 `8bede96690fb199d01534ce29fe3bffbfaa4093b94c13308133db1db74387207`. Where this record and the log name it in
`clearing_enzyme_coverage_resume_2026-12-23/`, that is where the pass wrote it before filing. The Python bytecode
cache of that folder is not filed either.

## 1. Item 6 (a): a second agency for the twelve with no US label answering

The twelve of section 9.2 of the 8 December record: benperidol, betahistine, bromazepam, dothiepin, ethotoin,
methysergide, moclobemide, pergolide, procyclidine, secobarbital, sulpiride, thiopental.

### 1.1 A US label does exist for six of the twelve

Round 1 searched openFDA on `openfda.generic_name` with a clinical-pharmacology filter. Commit `458c476b` of
14 December 2026 found that some labels carry an empty harmonised `openfda` block, which makes that search miss them.
Searching `spl_product_data_elements` instead (one request each, all saved) **answered for six**: ethotoin,
methysergide, pergolide, procyclidine, secobarbital and thiopental. Set ids, effective times and saved copies are in
the log, step 3. None names a member enzyme:

- ethotoin (set id afcb9d60-3668-3890-5fed-f0794a12509d, 20221212): names its metabolites, not an enzyme.
- methysergide (3fae28ee-700e-4d4f-a040-02ef01a2aeb4, 20171001): no clinical-pharmacology section.
- pergolide (992af0bf-b527-4d65-91df-6baecaa6ffdd, 20091216): at least ten metabolites, the kidney as the major
  route of excretion; no enzyme.
- procyclidine (4cfdbdbe-1126-4566-6aba-4813c074d2f5, 20110829): no metabolism sentence.
- secobarbital (19647025-6c7b-4079-8040-51e26347b014, 20160831): "Barbiturates are metabolized primarily by the
  hepatic microsomal enzyme system, and the metabolic products are excreted in the urine and, less commonly, in the
  feces." A family, and a statement about barbiturates as a class rather than about this one.
- thiopental (f9e3d9fc-59fe-453c-a799-6f4d3eacaf36, 20110207): "Pentothal is largely degraded in the liver and to a
  smaller extent in other tissues, especially the kidney and brain." No enzyme.

**Proposed change to the 8 December record's grouping** (for the owner or a later pass, not made here): these six move
out of "no US label with a clinical-pharmacology section answered" into "a US label was read and is silent on the
enzyme", secobarbital into the family group. That leaves six of the twelve with no US label: benperidol, betahistine,
bromazepam, dothiepin, moclobemide, sulpiride.

### 1.2 Health Canada, by the route of decision 9.34

The product database answered for eight of the twelve (betahistine, bromazepam, moclobemide, pergolide, procyclidine,
secobarbital, thiopental, methysergide) and held no product for benperidol, dothiepin, dosulepin, ethotoin or
sulpiride. Reading every product page for a monograph link gave the "per-drug lottery" decision 9.34 predicted:

- **No monograph link**: methysergide (one product, cancelled), procyclidine (ten products, nine cancelled, one
  approved with no link), secobarbital (four, all cancelled), thiopental (nine, all cancelled), and pergolide's three
  human products (all cancelled). Pergolide's two linked monographs are veterinary: Prascend is "Pergolide (as
  pergolide mesylate) 1 mg tablets for horses / Veterinary Use Only", so nothing is taken from it.
- **Monographs read**: betahistine (two), bromazepam (two), moclobemide (two). Addresses, dates and SHA-256 values are
  in the log, step 2.

### 1.3 What the second-agency documents say, medication by medication

Besides Health Canada, the Irish (HPRA) and New Zealand (Medsafe) documents of decision 9.176's admitted set were read
where an address was already recorded in `configs/second_agency_binding_sentences.csv`. Sentences are quoted word for
word, as the owner's ruling of 14 December 2026 asks ("All label sentences"), each with its document, address, saved
copy and SHA-256 (the log's steps 2 and 3 carry those; they are not repeated per sentence here).

**moclobemide — two candidate edges, CYP2C19 and CYP2D6, on three agencies.**

- Health Canada, MANERIX (`https://pdf.hres.ca/dpd_pm/00061932.PDF`, saved `978c37ff1c966eb6.pdf`): "Because MANERIX
  is partly metabolized by polymorphic isozymes (CYP2C19 and CYP2D6), blood levels of the drug can be affected in
  patients with genetically or drug-induced poor metabolism." The same sentence, with the generic name, in
  TEVA-MOCLOBEMIDE (`00035158.PDF`, saved `2cd63ca1bb278a43.pdf`).
- HPRA, Manerix 150 mg Film-coated Tablets, PA23355/043/001 (saved `ddab95b843589753.pdf`) and Medsafe, Aurorix
  (saved `07837132a2699b74.pdf`), both section 5.2: "Moclobemide has been shown to be metabolised in part by the
  polymorphic isoenzymes CYP2C19 and CYP2D6."
- A fractional contribution: none stated. The Canadian monographs give the area under the curve in slow metabolisers
  as about 1.5 times that in extensive metabolisers, and the European texts add "due to the presence of multiple
  alternative metabolic pathways, in general they are of no clinical significance".
- **Independence.** Three agencies, but Manerix and Aurorix are one holder's product under two names, so the texts are
  probably one source reproduced. The Teva monograph is a second holder's document with the same sentence. This is to
  be recorded beside the row, not settled here.
- **A disagreement to record beside the row**: the earlier sweep's PMID 8880082 found CYP2D6 "does not play a major
  role" (8 December record, section 9.2). Three agencies name it as one of two polymorphic isoenzymes; the paper
  limits its share. A role of `contributing` or `minor` for CYP2D6, with the disagreement on the row, is what the
  evidence read supports; the pass proposes nothing further.

**bromazepam — one candidate edge, CYP1A2.**

- Health Canada, Teva-Bromazepam (`00062288.PDF`, saved `6dce31a55e0bbcae.pdf`), LECTOPAM (`00047246.PDF`, saved
  `b8bc9640ce5ce12c.pdf`) and HPRA's Lexotan 1.5mg Tablets, PA2239/008/001 (saved `ae8a61021def7a1f.pdf`), all in the
  metabolism paragraph: "Bromazepam is metabolized, at least in part, through cytochrome P450 (CYP450). However, the
  specific CYP isozymes involved have not been identified. Nevertheless, the observations that a strong CYP3A4
  inhibitor (itraconazole) and a moderate CYP2C9 inhibitor (fluconazole) had no effect on the pharmacokinetics of
  bromazepam suggest that these isozymes are not involved to a major extent. The pronounced interaction with
  fluvoxamine points to co-involvement of CYP1A2." (LECTOPAM's copy reads "LECTOPAM" for "bromazepam"; Lexotan's adds
  the cross-reference "(see section 4.5 ...)" before "points to".)
- The size of the interaction, for `fraction_or_size`: "Combined administration with fluvoxamine, an inhibitor of
  CYP1A2, results in significantly increased bromazepam exposure (2.4-fold increase in AUC) and elimination half-life
  (1.9-fold)."
- So the proposed row is bromazepam-CYP1A2, role `contributing` ("co-involvement", inferred from an inhibitor
  interaction and not from a reaction phenotype), three documents of two agencies and two holders, with the
  explicit statement that CYP3A4 and CYP2C9 are not involved to a major extent recorded beside it.
- **A disagreement inside one document**, to record beside the row: Lexotan's section 4.5 says "Pharmacokinetic
  interactions can occur when bromazepam is administered along with drugs that inhibit the hepatic enzyme CYP3A4 by
  increasing the plasma levels of bromazepam" and asks for caution with strong CYP3A4 inhibitors, while its own
  section 5.2 says itraconazole had no effect. No CYP3A4 row is proposed.

**sulpiride — a `none` row.** HPRA's Dolmatil 400mg Film-Coated Tablets, PA0540/147/002 (saved `542bec61011bd8e3.pdf`)
and Sulpiride Grindeks 200 mg tablets, PA22992/009/003 (saved `ba95ed9179a5c1db.pdf`), section 5.2: "95% of the
compound is excreted in the urine and faeces as unchanged sulpiride." (The Grindeks copy prints "95 %".) One agency,
two holders. This would be an eighteenth `none` row, and it rests on a second agency rather than on the FDA label, so
it does not share the limit section 9.3 of the 8 December record records for the other seventeen.

**betahistine — a family-level attribution, no gene, and a question.** Health Canada's SERC monograph
(`00083994.PDF`, saved `28c587310384b528.pdf`) names no enzyme in its metabolism paragraph (the medication is
"rapidly and almost completely metabolized into 2-pyridylacetic acid"), but its drug-interaction table, Table 3 of
section 9.4, with "In vitro" as the source of evidence, lists "Drugs that inhibit monoamino-oxidase (MAO) including
MAO subtype B (e.g. selegiline)" with the effect "Inhibition of betahistine dihydrochloride metabolism". HPRA's
Betahistine dihydrochloride 16mg tablets (saved `ee77dab4a4d137f1.pdf`) and Medsafe's SERC (saved
`62253942b229a2c4.pdf`) put it as a sentence: "In vitro data indicate an inhibition of betahistine metabolism by drugs
that inhibit monoamino-oxidase (MAO) including MAO subtype B (e.g. selegiline)." (Medsafe spells it
"monoamine-oxidase"; APO-BETAHISTINE, saved `e7952c28cdcc0591.pdf`, carries the table form.)
**Question for the owner (new, Q1 below):** does "MAO including MAO subtype B" name MAOB for the edge, or is it the
family case of question O11, taking no edge? The pass does not decide it: naming MAOB would be reading a subtype into
a gene, and CLAUDE.md bars choosing a gene by analogy, while the document does name the subtype.

**dothiepin — routes, no enzyme.** HPRA's Prothiaden 75mg Coated Tablets, PA1235/005/002 (saved
`7ef96bb701d48f0d.pdf`): "Dosulepin is readily absorbed from the gastrointestinal tract and extensively metabolised in
the liver. Metabolites include northiaden, dosulepin-S-oxide and northiaden-S-oxide." Medsafe's DOSULEPIN VIATRIS
(saved `96c791663112daac.pdf`): "Paths of metabolism are thought to include N-demethylation, S-oxidation and glucuronic
acid conjugation." Two agencies, routes named, no gene, so no edge.

**benperidol — still no document.** No US label, no Health Canada product, and the UK route is the one this pass was
told to leave alone (eMC is closed by its terms for populating rows; `medicines.api.mhra.gov.uk` answered 503 on its
robots file on 14 and again on 23 December, per `second_agency_carriers_uk_smpc_2026-12-23.md`, so it is a busy
service and not a refusal). Owed, and named in the closing section.

**ethotoin, methysergide, pergolide, procyclidine, secobarbital, thiopental** take no edge from any document read:
their US labels (1.1) name no member and Health Canada serves no monograph for them (1.2).

## 2. Item 6 (c): Zanger and Schwab 2013 (PMID 23333322), found and now read in part

Europe PMC's record (saved `0e18e7d9456f2638.txt`) gives the DOI 10.1016/j.pharmthera.2012.12.007, no PMCID and no
Europe PMC full text. The publisher's own page
(`https://www.sciencedirect.com/science/article/pii/S0163725813000065`) **answered HTTP 403, a refusal or a human
check**, which the reader respected; the DOI resolves to a script stub on linkinghub.elsevier.com. The Crossref record
(saved under SHA-256 c30bad8a2bffdad...) carries a version-of-record licence entry
`http://creativecommons.org/licenses/by-nc-nd/4.0/` starting 16 July 2013, beside two text-and-data-mining entries;
that is recorded, not verified, since licence work runs on Opus.

So the article was read through the **Consensus full-text tool**, which CLAUDE.md admits where the publisher's site
refused the reader and the article's own licence is an open one. It was read **by passages, not whole**: three queries
returning the role-in-metabolism paragraph of each CYP family and four fragments of its Table 3.

- **For the 47 unsourced medications it gives nothing in what was read.** None appears in the fragments returned.
- **It is a usable second source for item 3**, within the fragments actually read: Table 3's note says
  "Substrates/pathways are grouped by the major metabolizing P450 enzyme in liver with other contributing enzymes
  given in parentheses", so an entry gives a main enzyme and contributors for one pathway. Entries seen that touch
  study medications include hydromorphone N-demethylation (CYP3A column, with 2C9), diphenhydramine N-demethylation
  (CYP2D6 column, with 1A2, 2C9, 2C19), dihydrocodeine O-demethylation (2D6) and amphetamine 4-hydroxylation (2D6).
- **Limits.** The parts of Table 3 not returned are unread, so absence from what was read is not absence from the
  table. It is a review, so it is a second source of the kind "a review citing primary work", not an independent
  measurement. A Consensus rendering is not the version of record, so a quotation from it needs a second rendering
  before it is committed.

## 3. Item 6 (b): the literature for hydroxybutyrate, which the earlier sweep left out

Five Europe PMC queries, one request a second (hit counts 88, 74, 66, 53 and 5; saved responses named in the log,
step 5). The medication's US label names two activities and no gene (8 December record, section 9.2, as the fix pass
of 12 December corrected it): a cytosolic NADP+-linked "GHB dehydrogenase" in the primary pathway, and a mitochondrial
"transhydrogenase". The literature names a gene for each:

- **AKR1A1, for the label's cytosolic NADP-linked activity.** PMID 25256836 (Alzeer and Ellis, *Biochemical
  Pharmacology* 2014, DOI 10.1016/j.bcp.2014.09.004), read as its abstract: knocking the gene down in **human HepG2
  cells** cut the NADP-dependent oxidising activity on this medication by 82% at 10 mM and doubled the intracellular
  level at 50 microM. A human preparation, the medication itself, a member gene, and a figure for
  `fraction_or_size` ("82% decrease ... at high concentration (10mM)"). PMID 19013439 (Lyon et al., *Chemico-Biological
  Interactions* 2009) detects the AKR1A1 transcript in human SH-SY5Y cells among the enzymes of this medication's
  metabolism, which is a weaker second mention rather than a second measurement.
- **ADHFE1, for the label's mitochondrial transhydrogenase.** PMID 16616524 (Kardon et al., *FEBS Letters* 2006, DOI
  10.1016/j.febslet.2006.02.082) identifies the gene of hydroxyacid-oxoacid transhydrogenase as the iron-dependent
  alcohol dehydrogenase gene on human chromosome 8q13.1, having purified the enzyme from **rat** liver and
  overexpressed the **mouse** homologue in HEK cells. PMID 19013439 reports the transcript present in the human cell
  line. So the gene is named for the activity, but by a non-human enzyme with a human gene assignment; whether that
  meets "a source names it for that medication" is the owner's to say (Q2 below).
- **Not this medication's clearance**: PMID 10518801 and PMID 12604212 concern succinic semialdehyde reductase, which
  *makes* the compound rather than clears it, and PMID 28300620 and PMID 25515097 describe the transhydrogenase
  reaction in mitochondria without attributing a share.
- **Also owed and not done**, as the 8 December record's item 6 says: a rerun of the label and EMA extraction with a
  pattern that catches dehydrogenases, which is engineering and was not reached.

**No row was written** for either gene: see "Status". A Fable pass can write them from the saved responses, which hold
the abstracts the sentences above come from.

## 4. Item 6 (d): the wider search ran; only hydroxybutyrate's results were read

`clearing_enzyme_coverage_resume_2026-12-23/epmc_wide.py` asks Europe PMC, for each of the 47 medications, two
questions wider than the single query of the earlier sweep: (A) the name in the title and an enzyme word in the
abstract, with no experimental-system condition and 25 results kept by relevance, against the earlier sweep's five;
(B) the name anywhere in the abstract, with a phrase of attribution ("metabolized by", "catalyzed by", "substrate
of", "mediated by", "responsible for", "hydrolysed by") and an enzyme word. Its enzyme vocabulary adds the words the
earlier pattern lacked, dehydrogenase and transhydrogenase among them. It ran complete: **97 requests, every one
answered 200**, paced at one a second, with the responses saved and `epmc_wide_digest.txt` written.

The digest is the pass's reading material and nothing more: it prints, per paper, the abstract sentences naming an
enzyme token, marked `-` where the sentence also names the medication and `~` where it does not. **46 medications'
digests are unread.** Hit counts are far above the earlier sweep's for several medications that it reported as zero,
so this route has material in it; what it shows is not known until a Fable pass reads it.

## 5. Items 3 and 5: not begun

Item 3 (second sources for the 35 single-source main edges, 18 with no paper) and item 5 (the nine `none` rows whose
EMA document was never read against the US label's sentence) were to follow item 6. The model fell back before item 6
was finished, so neither was begun and nothing in this record bears on them. Section 2 notes that Zanger and Schwab
is a candidate second source for some of item 3's rows.

## 6. What this pass sourced, what it owes, and what is the owner's to answer

### What was sourced, on Fable, with a saved document behind every sentence

| Medication | Enzyme | Role the documents support | What it rests on |
|---|---|---|---|
| moclobemide | CYP2C19 | main or contributing (the documents say "in part", with multiple alternative pathways) | Health Canada MANERIX and TEVA-MOCLOBEMIDE monographs; HPRA Manerix SmPC; Medsafe Aurorix data sheet. Three agencies, two holders, probably one holder's core text twice |
| moclobemide | CYP2D6 | contributing or minor, with a recorded disagreement | the same four documents; against PMID 8880082, which finds CYP2D6 "does not play a major role" |
| bromazepam | CYP1A2 | contributing ("co-involvement", from an inhibitor interaction, 2.4-fold on exposure) | Health Canada Teva-Bromazepam and LECTOPAM monographs; HPRA Lexotan SmPC. Two agencies, two holders. The same documents say CYP3A4 and CYP2C9 are not involved to a major extent |
| sulpiride | — (`none`) | `none`: "95% of the compound is excreted in the urine and faeces as unchanged sulpiride" | two HPRA SmPCs (Dolmatil, Sulpiride Grindeks), one agency, two holders |
| hydroxybutyrate | AKR1A1 | main or contributing, for the label's cytosolic NADP-linked activity | PMID 25256836, human HepG2 knock-down, 82% of the activity at 10 mM; PMID 19013439 as a second mention, not a second measurement |
| hydroxybutyrate | ADHFE1 | the gene of the label's mitochondrial transhydrogenase | PMID 16616524 (rat enzyme, mouse homologue, human gene assignment); PMID 19013439 for the transcript in a human line. See Q2 |
| betahistine | MAOB? | undecided; see Q1 | Health Canada SERC Table 3; HPRA SmPC; Medsafe SERC data sheet, all "MAO including MAO subtype B" |

Six medications' groupings change without any new edge: ethotoin, methysergide, pergolide, procyclidine, secobarbital
and thiopental have a US label after all (section 1.1), each silent on the member enzyme.

### Still owed

1. **The rows themselves.** Nothing in the table above is in a CSV. A Fable pass can write each from the saved copies
   named here and in the log without refetching.
2. **Item 6 (d)'s reading**: 46 medications' digests, already fetched, unread.
3. **Items 3 and 5**, not begun.
4. **benperidol**: no document from any agency this pass may read. The routes left are the UK ones the owner holds
   (eMC's terms; the MHRA service's 503, to retry).
5. **The extraction rerun** with an enzyme pattern that catches dehydrogenases, over every label and EMA text
   (engineering).
6. Everything the 8 December record's section 12.2 lists that is out of this pass's scope: batch F, the 38 v5
   medications, the AGNP guideline, CPIC's policy, the bibliography entries and licence checks (Opus work), the full
   texts, the reconciliation with pass P7, the recheck of the waived parts, and hydroxybutyrate's wrong CSV row
   (item 12), which this pass did not correct either.

### Questions for the owner

These are new; O1 to O12 of the 8 December record are all still open and none is touched here.

- **Q1. betahistine: does "MAO including MAO subtype B (e.g. selegiline)" name MAOB for an edge?** Three agencies say
  so in the same words, from in-vitro data, and the statement is about inhibition of this medication's metabolism.
  Against: the sentence names a family with a subtype, not a gene, and reading MAOB out of "MAO subtype B" is close to
  the analogy CLAUDE.md forbids; the medication's metabolism paragraphs name no enzyme at all. The pass's lean is
  that MAOB is named closely enough for a `contributing` row carrying the sentence, with the family limit recorded,
  but it did not take it. This is a case of question O11 and may be answered with it.
- **Q2. hydroxybutyrate and ADHFE1: does a gene identified in rat and mouse enzyme, with a human gene assignment,
  count as a source naming the gene for this medication?** The US label names the activity ("a transhydrogenase") and
  no gene; PMID 16616524 names the gene of that activity but measured it in rat and mouse. Under the physiology-first
  rule a human measurement would be preferred, and none was found. The pass's lean is to propose the row with the
  species limit on it and leave it to the owner; AKR1A1 is not affected, resting on a human cell line.
- **Q3. moclobemide's three agencies: are they one source or three?** Manerix (Canada, Ireland) and Aurorix (New
  Zealand) are one holder's product; TEVA-MOCLOBEMIDE is a second holder's monograph with the same sentence. The same
  question arises for bromazepam (LECTOPAM and Lexotan are both Roche products; Teva-Bromazepam is not). How these
  count against the manual-curation rule's "two renderings of one document are one source" decides whether these rows
  are single-source.

### Model record

| Steps | Model | What it did |
|---|---|---|
| 1 to 5 (23 December 2026) | Fable 5.2 (`claude-fable-5-2`), as the system prompt stated | Every page read and every reading above: the Health Canada route, the openFDA retry, the second agencies' documents, Zanger and Schwab, hydroxybutyrate's literature. The scripts `fetch.py` and `epmc_wide.py`. |
| 6 onwards (23 December 2026) | Opus 5 (`claude-opus-5`), after a system notice changed the model | Nothing of substance. The fetch sweep was allowed to finish saving its pages so the work would not be lost, and this record and the log were written to say what Fable read. No source was judged, no row written and no claim made after the switch. |

## Added 23 December 2026 by the restarted pass (a second Fable 5.2 pass, stopped the same way)

*The restart's log is the block headed "Restart (second Fable pass)" in
`clearing_enzyme_coverage_resume_2026-12-23.progress.md`. The sections above are left as the first pass wrote them;
this block says what the restart did and where it stopped.*

- **Model.** The restart ran on Fable 5.2 (`claude-fable-5-2`), as its system prompt stated, through R-steps 0 to 3.
  A system notice then changed this session's model to **Opus 5** (`claude-opus-5`), so the restart stopped where its
  predecessor did, by CLAUDE.md "Models". Only this note and the stop note in the log were written after the switch;
  no source was judged and no row written or changed on the fallback model.
- **The rows now exist.** `clearing_enzyme_coverage_resume_2026-12-23_rows.csv` holds **five rows** (MD5
  `a19fa27283f0b74713f06badb5b47c01`), in the column order of `proposed_clears_rows.csv`: moclobemide-CYP2C19
  (contributing), moclobemide-CYP2D6 (minor, with PMID 8880082 recorded as a disagreement), bromazepam-CYP1A2
  (contributing), sulpiride (`none`) and hydroxybutyrate-AKR1A1 (main). Four give a candidate edge; sulpiride's does
  not. Each row's `curation_note` carries every sentence it rests on with that document's address, saved copy and
  SHA-256, written by `clearing_enzyme_coverage_resume_2026-12-23/rows_build.py`, which refuses a quotation that is
  not literally in the saved copy. Every quotation was also checked by hand with `check_quotes.py` (R-step 1): all
  were found word for word except the two cells of betahistine's Health Canada interaction table, whose text layer
  interleaves the columns and which were read down the columns instead.
- **Two candidates were deliberately not written as rows**, because an owner question decides them: betahistine-MAOB
  (Q1) and hydroxybutyrate-ADHFE1 (Q2). On Q1 the restart adds one piece of independent evidence, PMID 37920833
  (a phase 1 trial in which the MAO-B inhibitor selegiline raised betahistine bioavailability about 80- to 100-fold),
  and one source it will not use: PMID 29532287 is marked "Retracted Publication" in Europe PMC's record.
- **Two rows gained an independent second source** from four follow-up Europe PMC searches (all answered 200, paced
  at one request a second): moclobemide-CYP2C19 (PMID 7781267, Gram et al. 1995, a genotyped panel study, beside
  PMID 11309556) and sulpiride's `none` row (PMID 7418717, 6491918, 1815069, three human pharmacokinetic studies,
  with a difference in size recorded rather than settled). **bromazepam-CYP1A2 gained none**: no primary paper
  attributes this medication's clearance to CYP1A2, so that row rests on agency documents alone.
- **Hydroxybutyrate's US label was read again today** (one openFDA request, answered 200, saved
  `938d4fa7867b3b74.txt`), because the copy the 8 December record cites is not on this container. Four current set
  ids carry the same two sentences. The AKR1A1 row therefore rests on the label for the activity and on PMID 25256836
  for the gene, measured in human cells on the medication itself, which is why it is not a gene chosen by analogy.
- **Still owed after this restart**: 42 of the 46 unread medications in `epmc_wide_digest.txt` (the restart read
  betahistine, bromazepam, moclobemide and sulpiride); the grouping correction of the brief's scope item 3, which
  stands in section 1.1 above and was not restated in a section of the restart's own; and everything the first pass
  listed as owed, items 3 and 5 of section 12.2 included.

## Added 23 December 2026 by the third Fable pass (stopped by a classifier, then by a model switch)

*Its log is the block headed "Second restart (third Fable pass)" in
`clearing_enzyme_coverage_resume_2026-12-23.progress.md`. Its scope was the 42 digest parts no pass had read. The
sections above are left as their passes wrote them.*

- **Model.** The pass ran on Fable 5.2 (`claude-fable-5-2`), as its system prompt stated. Two things ended it: a
  safety classifier stopped one reply mid-way through the oxymorphone step (the content was not reproduced; the
  findings were rewritten more briefly into the log), and a system notice then changed the model to **Opus 5**
  (`claude-opus-5`), so the pass stopped by CLAUDE.md "Models". Only this block and the log's stop note were written
  after the switch; no source was judged and no row written or changed.
- **Six of the 42 were read**: articaine, etomidate, naratriptan, lasmiditan, oxcarbazepine, oxymorphone, with two
  follow-up Europe PMC searches (one request a second, both answered 200). **No row was written** - the pass stopped
  before it reached `rows_build.py` - so the rows file still holds the restart's five rows.
- **Two candidate rows stand ready to be written, for oxcarbazepine.** Its US label names "cytosolic reductases" with
  no member; two human in-vitro studies name the members. **PMID 25063510** (Malatkova, Havlikova and Wsol,
  *Chemico-Biological Interactions* 2014, DOI 10.1016/j.cbi.2014.07.005; Europe PMC response saved
  `a79d6c8fcec4abdf.txt`, read today) worked in human liver subcellular fractions and with recombinant carbonyl
  reducing enzymes: the reduction "was shown to occur largely in the liver cytosol rather than liver microsomes", and
  of eight enzymes tested "six reductases were identified to contribute", with "The highest activities ... demonstrated
  by AKR1C1, AKR1C2, AKR1C3, and AKR1C4" and the contribution of CBR1 and CBR3 "also significant, although their role
  in oxcarbazepine metabolism in vivo is unclear". **PMID 36310032** (Ichida et al., *Drug Metabolism and Disposition*
  2023, DOI 10.1124/dmd.122.001037; saved in the wide sweep, `7d024aa9976f5d1d.txt`, and again today) quantified each
  isoform's contribution in human liver and puts this medication among those whose reductase activities "were
  predominantly catalyzed by cytosolic isoforms, and the sum of the contributions of individual cytosolic reductases
  was almost 100%". Two independent human in-vitro sources, so the rows would not be single-source. A later Fable pass
  can write them from those two saved responses without refetching; the pass names the candidates and wrote no row.
- **The other four gave nothing** (no hit names a member enzyme clearing the medication; not a finding that none
  does): articaine (one paper, an esterase activity with no member), etomidate (hits concern enzymes it inhibits and
  an association study of anaesthetic depth), naratriptan (receptor pharmacology), lasmiditan (one review, which
  attributes nothing). For oxymorphone every hit treats it as another opioid's metabolite, so the enzymes named form
  it rather than clear it, and a follow-up search found no reaction-phenotyping study of its own glucuronidation.
- **Still owed after this pass**: **36 of the 42** digest parts, listed in the log's stop note; oxcarbazepine's two
  rows; and everything the earlier passes list as owed.
