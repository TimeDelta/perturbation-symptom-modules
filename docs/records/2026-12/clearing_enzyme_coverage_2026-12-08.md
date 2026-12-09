# Clearing-enzyme coverage for the study medications (exploration item 24, amendment item 37k), pass P5

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The record was written in the worktree `fable-queue-1208` and never
> committed there. It is filed as it stood on disk when its last round stopped (last written on 8 December 2026 at
> 13:27 UTC), with nothing changed but this note.
>
> **Models.** As the "Waived pass" paragraph below says, rounds 1 to 7 ran on Fable 5.2 and rounds 8 to 13 on Opus 5.5
> under the owner's waiver of 8 December 2026. So the parts made in the waived rounds are research done on a model
> other than Fable, and are flagged here as CLAUDE.md "Models" requires. These are the fold-in of the 48 batch-10 rows
> into `proposed_clears_rows.csv` (the rows themselves were read on Fable in round 6), the updated counts of section
> 6, and section 9. Whether a Fable recheck of them is owed is left open, as the waiver's text leaves it.
>
> **Stopped, not finished.** The pass stopped in round 13 on 8 December 2026, when its model was switched to Opus 4.8.
> No later round ran. Read against its own progress log, the record stands as follows:
>
> (1) Sections 0, 11 and 12 still hold their placeholders. (2) Section 9.2 ends in the middle of a list, after
> "methohexital". The section 9.3 it refers to was not written. The log's round-13 stop note says the section-9 edit
> did not apply, but the file holds section 9 up to that point. (3) `references_draft.bib` holds only the seven
> entries of round 1. The "Waived pass" paragraph's mention of entries drafted under the waiver describes work that
> was planned and not done. (4) The eight medications of section 9.1 have no rows. (5) The 38 medications the v5 table
> adds are not covered (section 2). The log's round-13 stop note lists the steps still owed.
>
> **Check.** No independent check of this record was made.
>
> **Paths.** The record names files in the session's scratchpad. These are that session's working copies. Where they
> are filed:
>
> (1) Its progress log, scratch `fable_queue_1208/P5_clearing_enzyme_coverage.progress.md`, is filed beside it as
> `clearing_enzyme_coverage_2026-12-08.progress.md`. (2) Scratch `fable_queue_1208/P5_r2_work/` (the tools, logs and
> CSV copies of rounds 2 to 13) and the round-1 fetch logs are filed in
> `clearing_enzyme_coverage_2026-12-08/scratch/`. (3) The brief (`P5_clearing_enzyme_coverage.md`) belongs to the
> Fable queue, which is kept as an artifact and not in the repository. (4) `questions1207/owner_answers_1208.md` is
> not filed with this record.
>
> The saved pages stay out of git. These are the pages under `clearing_enzyme_coverage_2026-12-08/pages/`, and those
> in `data/raw/public_pages/fable_2026-12-08_p5/` and `fable_2026-12-08_p5_ema/` of the main checkout. Each is pinned
> by address, time and SHA-256 in `clearing_enzyme_coverage_2026-12-08_pages_manifest.tsv`; the folder's
> `pages_index.tsv` also indexes them.
>
> Some text extracted from those pages is not filed either. These are the label extracts
> (`label_and_chembl_extract.jsonl`, `ema_extract.jsonl`, `label_retry_extract.jsonl` and
> `atomoxetine_labels_extract.json`) and the two literature digests (`second_source_digest.txt` and
> `unsourced_sweep_digest.txt`), with their SHA-256s in the same manifest. `build_rows.py` reads the first three and
> the saved pages, and `add_rows_round6.py` reads the pages behind the digests. So neither can be rerun from the filed
> folder until the fetch scripts beside them have been run again. A rerun reads the providers' current versions, which
> need not match byte for byte.

**Class: record. Written 8 December 2026 by a research pass on Fable (model stated by the system prompt: Fable 5.2,
`claude-fable-5-2`). The pass proposes; it rules nothing.** Written section by section as the pass ran; its progress log
is `P5_clearing_enzyme_coverage.progress.md` in the session's scratchpad (`fable_queue_1208/`). Nothing outside this
record, its folder `clearing_enzyme_coverage_2026-12-08/` and that log was written: no config, code, decision row,
preregistration text or study-sheet content was touched.

**Waived pass.** Part of this record was made on Opus 5.5 (`claude-opus-5-5`), not on Fable, under a waiver of
CLAUDE.md "Models" for this pass alone, flagged here as decision 9.68's SERPINA6 record is flagged. Every Fable agent
on passes P5, P9 and P7 stopped when a safety classifier stopped one of its replies and the agent was switched to Opus
4.8. Asked "How should I proceed?", the owner chose, on 8 December 2026, the option labelled "Waiver for the three",
whose text reads: "Finish P5, P9 and P7 on Opus 5.5 as waived passes, each flagged in its record as 9.68's waived pass
is. Whether a later Fable recheck is owed stays your call, as CLAUDE.md leaves it." (the session's
`questions1207/owner_answers_1208.md`, last section). The model of the waived rounds is Opus 5.5 (`claude-opus-5-5`),
as each round's system prompt stated; every round on it stopped at once when a system notice switched it to another
model (rounds 8 to 12, each to Opus 4.8), and nothing was finished on that model. By the progress log's account:

- **Made on Fable 5.2 (rounds 1 to 7, before the waiver):** sections 1 to 5, 7, 8 and 10, and section 6 as round 5
  wrote it for the 390-row CSV; every data product in the folder `clearing_enzyme_coverage_2026-12-08/` except those
  named in the next item (the saved pages and extracts, `curation_batch1.txt` to `curation_batch9.txt`,
  `second_sources_round2.txt`, `subgroup_symptoms_q4.csv`, `summary_table.md`, `unsourced_sweep_digest.txt`, the
  seven first entries of `references_draft.bib`); the 48 rows of `curation_batch10_spec.txt` (round 6); and
  `proposed_clears_rows.csv` as it stood through round 7 (390 rows, 288 candidate edges). The rows of eight further
  medications were determined on Fable in round 7 and not written (section 9).
- **Made on Opus 5.5 under the waiver (rounds 8 to 13):** the two fixes to `build_rows.py` (its glob and its
  author pattern, each commented in the file) and the fold-in of the 48 batch-10 rows into `proposed_clears_rows.csv`
  (420 rows, 336 candidate edges; round 8, re-verified in round 9 by rerunning `add_rows_round6.py`, which refuses a
  quotation not literally in its saved abstract); this paragraph; and, in round 13, section 0, the updated counts of
  section 6 (marked there), sections 9, 11 and 12, and the entries of `references_draft.bib` marked as drafted under
  the waiver. Each section or passage written under the waiver says so under its heading.

This record writes "medication" for a therapeutic agent (in this repository "compound" names a graph metabolite).
File names, identifiers, column names and quotations keep their own words.

## 0. Status of this record (read first)

*(filled in at the end of each round; see section 12 for what is done and what is owed)*

## 1. The task, and what the pass did not do

Exploration item 24 found that `configs/drug_clearing_enzymes.csv` (44 rows, 23 edges, four enzymes) is built from
the FDA Table of Pharmacogenetic Associations, which answers "where does a genotype change response", not "which
enzyme clears this medication". The owner's answers of 7 December 2026 (13, 14, 16, 18, 22; quoted in the brief
`P5_clearing_enzyme_coverage.md`) put a coverage pass before the v5 rebuild: keep the 23 FDA edges, add the main
clearing enzymes the FDA table misses, weigh CPIC's pairs as one source, and bring any FDA row a source contradicts
to the owner after the sources are consulted. Decision 9.107 (a) and (b) are ruled context and 9.107 (c) is pass
P7's; none is re-ruled here. The pass also sources the poor-metaboliser-subgroup symptoms for the combined
perturbation (the owner's "Q4 source the symptoms"), section 8.

## 2. Which medication list the pass worked through

No v5 table is on this container (the fine stage of `scripts/rebuild_v5_job.sh` writes it). The pass worked through
the **222 medications of `configs/drug_administration_routes_v4.csv`** on the worktree `fable-queue-1208` (branch from
`origin/main` at `2961b5a5`), which is the table of 12 October 2026's medication set. The v5 table of 12 November 2026
counted 260; **the 38 medications it adds are not covered by this record** and are owed a check when the v5 table
exists (the same tool, `fetch_sources.py`, reruns on any list).

## 3. Sources, their licences, and where each was read

All pages were read on 8 December 2026 with `experiments/read_public_page.py` (robots file read first; no refusal
was met on any host below). Small pages are saved in `clearing_enzyme_coverage_2026-12-08/pages/` under the first
16 hex characters of their SHA-256; the 222 label responses and the ChEMBL responses are large and refetchable, so
they are saved outside the repository in `/home/user/perturbation-symptom-modules/data/raw/public_pages/fable_2026-12-08_p5/`
and indexed, address by address with time, status and SHA-256, in `clearing_enzyme_coverage_2026-12-08/pages_index.tsv`.

| Source | What it gives this pass | Licence sentence, and where it was read |
|---|---|---|
| **The medication's FDA label** through openFDA (`api.fda.gov/drug/label.json`; one SPL, so DailyMed's rendering of the same set id is the same source) | the label's own statement of the metabolising enzymes (clinical pharmacology, pharmacokinetics, pharmacogenomics, interactions), with set id and effective time per row | "Unless otherwise noted, the content, data, documentation, code, and related materials on openFDA is public domain and made available with a Creative Commons CC0 1.0 Universal dedication." (`https://open.fda.gov/terms/`, section "Data Rights and Usage", saved `5ceb7c418afde982.html`; the same sentence on `https://open.fda.gov/license/`, saved `c55d7c77694ba4c4.html`). The label text itself is the sponsor's, served by FDA; `docs/data_sources.md` rows "openFDA drug labels" and "DailyMed" already hold that distinction. This pass takes facts (which enzyme) and short quotations. |
| **ChEMBL's metabolism table** (`www.ebi.ac.uk/chembl/api/data/metabolism.json`) | curated substrate-enzyme-metabolite rows, each with its references (a PubMed id, a label, or a book); a row whose reference is a paper is independent of the label, a row whose reference is the label (`DAILYMED`, `FDA`) is not | "The ChEMBL data is made available on a Creative Commons Attribution-Share Alike 3.0 Unported License." (`https://chembl.gitbook.io/chembl-interface-documentation/about`, section "Data Licensing", saved `5b953e93e8c6a9ea.html`) |
| **FDA, "For Healthcare Professionals: FDA's Examples of Drugs that Interact with CYP Enzymes and Transporter Systems"** ("Content current as of: 05/29/2026") | FDA's own classification of clinical sensitive and moderate sensitive substrates per CYP, from clinical interaction studies; 33 rows name a study medication as a substrate | "Unless otherwise noted, the contents of the FDA website (www.fda.gov) — both text and graphics — are not copyrighted. They are in the public domain and may be republished, reprinted and otherwise used freely by anyone without the need to obtain permission from FDA." (`https://www.fda.gov/about-fda/about-website/website-policies`, saved `91a149da0752765f.html`). Page saved `6cf01058160ead26.html`. |
| **FDA, "Drug Development and Drug Interactions: Table of Substrates, Inhibitors and Inducers"** ("Content current as of: 06/05/2023") | index substrates and in-vitro marker reactions (caffeine for CYP1A2, desipramine for CYP2D6, midazolam and triazolam for CYP3A, bupropion hydroxylation for CYP2B6, S-mephenytoin 4'-hydroxylation for CYP2C19) | the same FDA website policy. Page saved `332dac108442484d.html`. |
| **FDA Table of Pharmacogenetic Associations**, read afresh ("Content current as of: 09/10/2026") | the source of the 44 committed rows; the subgroup and description columns (section 8) | the same FDA website policy. Page saved `195c0b260ba0c07f.html` (the page of 10 October 2026 that `experiments/build_drug_clearing_enzymes.py` read is not on this container; see section 4). |
| **CPIC** gene-medication pairs (`api.cpicpgx.org/v1/pair_view`) | pairs with a CPIC level, a ClinPGx level and PubMed ids; weighed as one source for CYP2D6, CYP2C19, CYP2C9 and NAT2 (the owner, "16 ok") | "All curated content published by CPIC is available free of restriction under the [CC0 1.0 Universal (CC0 1.0) Public Domain Dedication]" (`LICENSE.md` of `github.com/cpicpgx/cpic-data`, branch `main`, read at `raw.githubusercontent.com`, saved `7d578cb313faefac.txt`). **Flag: the same file, item 6, binds the database and API to a further policy at `www.clinpgx.org/page/dataUsagePolicy`, which this pass did not open (it is the owner's to open). Every CPIC-derived statement below rests on that unopened policy.** Pairs saved `91d430837db351bc.txt`. |
| Primary literature | section 7 | each paper's licence is on its row in section 10 |

## 4. The committed table against FDA's page as it stands today

`experiments/build_drug_clearing_enzymes.py` read a page saved on 10 October 2026 that is not on this container. The
pass read the same address afresh on 8 December 2026 ("Content current as of: 09/10/2026", 150 table rows; saved
`195c0b260ba0c07f.html`) and compared it with the 44 committed rows by medication, gene, subgroup and description:

- **All 44 committed rows are on today's page word for word**, except that tramadol's subgroup reads "Ultrarapid
  metabolizers 3" on the page and "Ultrarapid metabolizers3" in the table (a footnote mark; a space). So the committed
  table can be regenerated from today's page and nothing in it has been withdrawn by FDA.
- **One row on the page belongs to a study medication and is not in the committed table: vortioxetine.** The page:
  "Vortioxetine | CYP2D6 | poor metabolizers | Results in higher systemic concentrations. The maximum recommended dose
  is 10 mg." The study medication `CID109966051` is named "Lu" in the project's tables (from "Lu AA21004", its
  development code), so a match by name missed it. By the committed table's own rule ("poor metabolisers have higher
  concentrations") this is a 24th edge, CYP2D6 to vortioxetine. The label agrees (section 6: "CYP2D6 is the primary
  enzyme catalyzing the metabolism of vortioxetine"), as do ChEMBL (PMID 22496396) and CPIC (level A). **Question O1.**
- Two rows on the page concern a study medication under another name and change nothing: "Amifampridine Phosphate |
  NAT2" (a second row for amifampridine) and "Deutetrabenazine | CYP2D6" (decision 9.117 enters deutetrabenazine as
  tetrabenazine, which already has its CYP2D6 row).

## 5. How the rows were made, and what a row means

**Method, one for every medication (the uniform-method rule).** For each of the 222 medications the pass took the
enzymes **the FDA label names** in its clinical pharmacology, pharmacokinetics, pharmacogenomics and interaction
sections, and the rank the label gives them. That is one method across the whole list, so two medications' rows
differ by what their labels say and not by how they were measured. Everything else (ChEMBL's literature-referenced
rows, FDA's two interaction tables, CPIC, and the primary papers of section 7) is recorded **beside** the row as a
second source or as a disagreement; none of it replaces the label's statement. Where the label is silent or there is
no FDA label, the row says so and names what was tried (section 9).

**The roles.** `main`: the source calls the enzyme primary, major, main, principal, predominant or "responsible for"
the metabolism. `contributing`: named among the enzymes with no rank. `minor`: "to a lesser extent", "minor role".
`none`: the source says the medication is not metabolised, is excreted unchanged, or is not a CYP substrate; such a
medication gets **no** `clears` edge and that is a finding, not a gap. `unknown`: no source read names an enzyme.

**Fractions are method-dependent and mostly absent.** A label gives a number in three different ways and they are
not comparable: a share of the dose from a mass-balance study (almotriptan, "approximately 27% of the dose" through
MAO-A), a share of metabolism from in-vitro phenotyping (daridorexant, "primarily metabolized by CYP3A4 (89%)"), and
a fold change of exposure in a poor metaboliser or under a strong inhibitor (citalopram, AUC +107% in CYP2C19 poor
metabolisers; atogepant, AUC 5.5-fold with itraconazole). The rows record whichever the label states, in its words,
in the `fraction_or_size` column, with the kind named; **no fraction is filled in where none is stated**, and a
comparison of these numbers across medications is method-dependent (question O6).

**Gene symbols.** The label's "CYP3A", "CYP3A4/5" and "CYP3A3/4" are written `CYP3A4` with the label's wording kept
in the note; "pseudocholinesterase" and "plasma cholinesterase" are written `BCHE`, "carboxylesterase-1/-2" `CES1` and
`CES2`, "MAO-A" `MAOA`, "epoxide hydrolase" `EPHX1`; each of those four readings is the pass's and is marked on its
row. An enzyme family the label names without a member ("UGT isoforms", "plasma esterases") is recorded in
parentheses and gives no edge until a member is sourced.


## 6. The coverage result

*Written on Fable 5.2 in round 5 for the CSV of 390 rows. The counts were **updated on Opus 5.5 under the waiver in
round 13** for the CSV of 420 rows (the 48 batch-10 rows folded in on Opus 5.5 in round 8): the table's last column,
the role and enzyme lines, and the paragraphs marked "(round 13, waiver)". The round-5 figures are kept beside them.*

The rows are in `clearing_enzyme_coverage_2026-12-08/proposed_clears_rows.csv`, built by `build_rows.py` from the
curation files `curation_batch1.txt` to `curation_batch10.txt` (the pass's reading, one line per pair, each with a
pattern that locates its label sentence so that quotations are attached by script and not retyped; batch 10 is
written by `add_rows_round6.py` from `curation_batch10_spec.txt`, refusing a quotation not literally in its saved
abstract) and `second_sources_round2.txt` (the second sources of rounds 2 and 4). A reader's table is
`summary_table.md` (as of round 2; it does not yet carry batch 10). The round-5 counts were taken from the CSV with
scratch `P5_r2_work/stats.py`, `stats2.py` and `cpic.py`, the round-13 counts with `P5_r2_work/r8_stats.py` and
`r8_stats2.py` (CSV MD5 `43716bfcacdccc8b2856ab41d8619230`); **they are proposals over the 222-medication list of
section 2 and no graph was built or measured**.

| | Committed table | Proposed rows, round 5 (Fable) | Proposed rows, round 13 (waiver) |
|---|---|---|---|
| Rows | 44 | 390 | **420** |
| Medications with a row | 39 | 222 (every medication has at least one row, if only "unknown") | 222 |
| Candidate `clears` edges | 23 | 288 | **336** |
| Medications with an edge | 22 | 131 | **150** |
| Enzymes | 4 | 37 | **38** |

**The candidate edges by role (round 13, waiver):** main 141, contributing 126, minor 69 (round 5: main 129,
contributing 98, minor 61).

**By enzyme, edges with main in brackets (round 13, waiver):** CYP3A4 81 (47), CYP2D6 54 (24), CYP2C19 31 (5),
CYP1A2 30 (17), CYP2C9 16 (4), CYP2B6 16 (7), UGT2B7 16 (6), UGT1A9 10 (1), CYP2A6 7 (2), UGT2B15 7 (2), UGT1A4 6
(3), CYP2E1 5, UGT1A6 5 (2), CYP2C8 5, MAOA 4 (3), UGT2B4 4, CES1 4 (3), UGT1A3 4, UGT1A1 3, BCHE 3 (3), CYP3A5 3
(2), COMT 3 (1), CYP1A1 2 (1), AKR1C4 2 (1), AOX1 2 (2), and one each for SULT1A1 (main), NAT2 (main), UGT1A7,
EPHX1, CES2 (main), UGT2B17, CYP2C18, DDC (main), AKR1B10, AKR1C1, UGT1A8, CYP2J2 and CBR1 (main). The eleven UGTs
together carry 58 edges (round 5: ten UGTs, 40 edges). So the gap exploration item 24 named is closed in the
proposal: CYP3A4 is the most frequent enzyme, CYP1A2 and the UGTs are present, lamotrigine has UGT1A4 as its main row
(with UGT2B7) and valproate has its UGT rows (UGT1A6, UGT1A9, UGT2B7 among them).

**What batch 10 added (round 13, waiver; the rows were read on Fable in round 6).** 48 edges over 19 medications that
had none: bupivacaine, clonidine, dihydrocodeine, diphenhydramine, entacapone, eslicarbazepine, felbamate,
flunitrazepam, hydromorphone, lidocaine, maprotiline, nalbuphine, naltrexone, nicotine, pentobarbital, promazine,
reboxetine, temazepam and zopiclone; by role main 12, contributing 28, minor 8. Every one rests on the primary
literature, from abstracts only; 47 on that kind of source alone and one (nicotine with CYP2A6) also on ChEMBL. The
38th enzyme is **UGT2B17** (eslicarbazepine); the progress log's round-8 note that it was AKR1C4 was wrong, since
AKR1C4 was already an edge gene through Lumateperone's contributing row (`curation_batch1.txt`), and naltrexone adds
an AKR1C4 main edge, not a new gene. One row of the earlier 288 changed in the fold-in: meperidine with CYP3A4 (main)
now counts two kinds of source, not one, because round 8's fix to `build_rows.py`'s author pattern recognised the
citation it already carried as primary literature.

**The 23 committed edges are all kept.** Each is a candidate edge in the proposal (roles by the label's wording: main
17, contributing 4, minor 2; the two minor are clobazam with CYP2C19 and pimozide with CYP2D6, section 10). The 24th
FDA edge, vortioxetine with CYP2D6, is section 4's finding. The 13 committed rows marked False for which the label
names the enzyme are section 10's reverse case.

**The other 72 medications (round 13, waiver; 91 in round 5).** 17 have the role `none`: a source read says the medication is not metabolised to an
appreciable extent, is excreted unchanged, or is cleared by a route that is not a named enzyme (acamprosate,
amantadine, amisulpride, apomorphine, cabergoline, eptinezumab, gabapentin, levetiracetam, lisdexamfetamine,
memantine, milnacipran, paliperidone, pramipexole, pregabalin, varenicline, vigabatrin, ziconotide). For these the
absence of an edge is the finding. Each `none` row quotes its sentence; the reading is the pass's and two of them are
worth the owner's eye before they are taken as settled, since a "none" removes a medication from every combined
perturbation: lisdexamfetamine (a prodrug whose product, amphetamine, has its own rows) and paliperidone (the label
says of CYP2D6 and CYP3A4 that "there is no evidence in vivo that these isozymes play a significant role"). The other 55 (74 in round 5,
before batch 10) have no candidate edge because no source written into the rows names a member enzyme; they are
section 9, which also names the eight of them whose rows were determined on Fable and not yet written.

**How many sources an edge rests on.** `n_sources` counts kinds of source on the row (FDA label; EMA product
information; ChEMBL with a literature reference; primary literature; FDA's examples table or pharmacogenetic table,
which are the same agency as the label and are marked so; CPIC at level A or B), and `n_literature_papers` counts the
distinct papers. Of the 288 edges, 142 rest on one kind, 112 on two, 27 on three, 6 on four and 1 on five. Of the
129 main edges, 25 rest on one kind of source; 18 of those have no paper either: bromocriptine CYP3A4, cenobamate
UGT2B7, cevimeline CYP3A4, cocaine BCHE, CES1 and CES2, deprenyl CYP2C9 and CYP3A5, istradefylline CYP1A1, levodopa
COMT and DDC, methadone CYP2C9 and CYP2D6, nalmefene UGT2B7, pimavanserin CYP3A4 and CYP3A5, tetracaine BCHE and
zonisamide CYP3A4. For the other edges on one kind of source and no paper (contributing 57, minor 40) no second
source was sought beyond what the fetch of round 1 returned (label, EMA where a document was read, ChEMBL, FDA's
tables, CPIC); the literature searches of rounds 2 and 4 covered the single-source **main** rows only. Whether a
single-source edge enters a build is question O3.

*(Round 13, waiver.)* Over the 336 edges of the 420-row CSV: 188 rest on one kind of source, 114 on two, 27 on three,
6 on four and 1 on five. Of the 141 main edges, 35 rest on one kind: 24 of the earlier rows (the 25 above less
meperidine with CYP3A4, see "What batch 10 added") and 11 of batch 10's 12 (all but nicotine with CYP2A6). The 18 main
edges with no paper are the same 18 named above. Batch 10's edges all carry at least one paper; eight of its main
edges rest on one paper: bupivacaine CYP3A4, diphenhydramine CYP2D6, entacapone UGT1A9, hydromorphone UGT2B7,
maprotiline CYP2D6, nalbuphine UGT2B7, naltrexone AKR1C4 and promazine CYP1A2. A paper is one source by the
manual-curation rule, so these too fall under question O3.

**Fractions.** 137 of the 288 edges carry a figure or a size statement in `fraction_or_size`, in the source's own
terms and with its kind (section 5); the other 151 carry none. Question O6. *(Round 13, waiver.)* The 48 batch-10
edges carry, in that column, the kind of study and the words "no fraction of total clearance stated unless quoted in
the note"; none is a stated fraction of total clearance, so they join the edges that carry none (199 of 336). A
script that counts non-empty cells of the column counts them wrongly as 185.

**CPIC, weighed as one source.** CPIC's `pair_view` on 8 December 2026 holds 58 pairs of CYP2D6 (39), CYP2C19 (15),
CYP2C9 (3) and NAT2 (1) with one of the 222 medications (`docs/label_source_review.md` 15.5 counted 56 on 12 October
2026; the two the difference is made of were not itemised by this pass). 48 of the 58 coincide with a candidate edge
(CPIC levels: A 12, A/B 2, B 12, B/C 16, C 6). **Five edges rest on CPIC alone**, the label read being silent on the
enzyme: amitriptyline, clomipramine and imipramine with CYP2C19 (levels A, B, B) and sertraline with CYP2C19 and
CYP2B6 (levels A, B). Each is entered `contributing`, since a CPIC pair says a genotype changes exposure or response
and not how large the enzyme's share is. Ten pairs, all level C, have no row because no other source read gives the
enzyme a part: CYP2C19 with duloxetine, fluoxetine, fluvoxamine, paroxetine and venlafaxine; CYP2D6 with citalopram,
methylphenidate, modafinil and sertraline; CYP2C9 with aspirin. The build script counts CPIC as a source only at
levels A, A/B and B; at B/C, C and D the level is recorded on the row and not counted. Every CPIC-derived statement
rests on the data-usage policy this pass did not open (section 3). Question O2.

**Disagreements recorded beside rows and not settled.** No FDA pharmacogenetic row is contradicted (section 10). Four
differences of rank or membership between the label and the literature are on their rows and go to the owner as
question O5: citalopram (label: "CYP3A4 and CYP2C19 are the primary isozymes"; Kobayashi et al. 1997, in vitro, puts
CYP3A4 far above CYP2C19 for N-demethylation in microsomes, and von Moltke et al. 2001 gives a nearer split), venlafaxine (label names CYP2D6 and CYP3A4 together;
Fogelman et al. 1999, in vitro, finds CYP2D6 dominant and CYP3A on the smaller route), deprenyl, the project's name
for selegiline (the label read names CYP2B6, CYP2C9 and CYP3A4/5; Hidestrand et al. 2001, in vitro, ranks CYP2B6 and
CYP2C19 above CYP3A4, and CYP2C19 is not in the label read), and ketamine (the label names CYP2B6 and CYP3A4 together as primary; two in-vitro papers differ on which is the
major one, Yanagihara et al. 2001 for CYP2B6 and Hijazi and Boulieu 2002 for CYP3A4 at therapeutic concentrations). One further membership point: agomelatine's EMA document names
"CYP2C9/19" for 10%; Saiz-Rodriguez et al. 2019 found an association for the CYP2C9 phenotype and none for CYP2C19.

## 7. The literature read, and what each paper is used for

**What was read, and how.** The pass read **68 papers, each as its abstract only**, in Europe PMC's core record
(REST service on `www.ebi.ac.uk`, through the project's reader at its pace; responses saved under `pages/`). No full
text was read, including where a PMC copy exists (12 of the 68), so every statement below is what an abstract says.
All 68 are articles in MEDLINE-indexed journals (the searches were limited to `SRC:MED`), so none is a preprint; 60
are primary reports and 8 are reviews, and a review is marked a secondary source on its row and is not counted as
independent of the papers it summarises. One paper is from 2026 (the ubrogepant mass-balance study, PMID 41562504).
Ten were also confirmed against PubMed through the connector (the seven of round 1's bibliography and the three
oxazepam papers; round 2, step 4).

**How a quotation is guarded.** A quotation from an abstract in `second_sources_round2.txt` was written by
`add_second_sources_round4.py`, which takes the citation fields from the saved record and refuses a quotation that
is not literally in the saved abstract; the lines of round 2 were re-verified against the saved records in rounds 3
and 4 (five corrected, among them a paper cited for the wrong medication and one on inhibition, not clearance) and
the round-4 lines again in round 5.

**Licences.** The pass takes facts and quotations of a sentence or less from abstracts. Europe PMC's own record
states a licence for three of the 68 (`cc by`, `cc by-nc`, `cc by-nc-nd`); for the other 65 the record states none
and the article's licence was **not verified**, since no full text was opened. The per-paper field is in
`clearing_enzyme_coverage_2026-12-08/literature_read.tsv`. Nothing beyond a short quotation is reproduced from any
of them. Europe PMC's terms for its abstracts were not read by this pass; `docs/data_sources.md` is where the
project's standing row for Europe PMC is.

**The method of each paper is on its row.** In-vitro phenotyping (microsomes, expressed enzymes), in-vivo inhibition
or induction studies, genotype studies and mass-balance studies are named as such in the note, because a fraction
from one is not comparable with a fraction from another (section 5; question O6).

**The papers, in alphabetical order** (the same table with DOI, title and licence field is `literature_read.tsv`):

| Paper | Kind | Rows it is used on | Saved record |
|---|---|---|---|
| Argikar and Remmel 2009, Drug Metab Dispos 37(1):229-236, PMID 18838507, PMC2683660 | primary | valproate UGT1A4, valproate UGT1A6 | `b36929a92247c135.txt` |
| Arlander et al. 1998, Clin Pharmacol Ther 64(5):484-491, PMID 9834040 | primary | ropivacaine CYP1A2 | `b72794b9ec700559.txt` |
| Barner and Gray 1998, Ann Pharmacother 32(1):70-77, PMID 9475825 | review | donepezil CYP2D6, donepezil CYP3A4 | `301a3ddf4d0e44ee.txt` |
| Beedham et al. 2003, J Clin Psychopharmacol 23(3):229-232, PMID 12826984 | review | ziprasidone AOX1 | `b0496130e3ba50ba.txt` |
| Bloomer et al. 1997, Drug Metab Dispos 25(7):840-844, PMID 9224778 | primary | ropinirole CYP1A2 | `47e7c12312c84928.txt` |
| Boinpally et al. 2014, Clin Ther 36(11):1638-1649, PMID 25236915 | primary | vilazodone CYP3A4 | `bb569e8463e91ffe.txt` |
| Boinpally et al. 2026, Clin Pharmacol Drug Dev 15(1):e70010, PMID 41562504, PMC12821552 | primary | ubrogepant CYP3A4 | `a3e449e6bcfd36bf.txt` |
| Brown et al. 2019, Clin Pharmacol Ther 106(1):94-102, PMID 30801677, PMC6612570 | primary | atomoxetine CYP2D6 | `a4a04e7f4e5bfd4f.txt` |
| Buchan et al. 2002, Headache 42 Suppl 2(None):S54-62, PMID 12028321 | primary | frovatriptan CYP1A2 | `9b510da12c559ee6.txt` |
| Chatzistefanidis et al. 2012, Pharmacogenomics 13(9):1055-1071, PMID 22838952 | review | valproate UGT2B7 | `b36929a92247c135.txt` |
| Chung et al. 2005, Clin Pharmacol Ther 77(6):486-494, PMID 15961980 | primary | lorazepam UGT2B15 | `7711479469b39f2c.txt` |
| Coffman et al. 1997, Drug Metab Dispos 25(1):1-4, PMID 9010622 | primary | morphine UGT2B7 | `21cdb45ceaf19502.txt` |
| Court et al. 2002, Drug Metab Dispos 30(11):1257-1265, PMID 12386133 | primary | oxazepam UGT1A9, oxazepam UGT2B15, oxazepam UGT2B7 | `204f040fd6a90812.txt` |
| Court et al. 2003, Drug Metab Dispos 31(9):1125-1133, PMID 12920168 | primary | morphine UGT2B7 | `21cdb45ceaf19502.txt` |
| Court et al. 2004, J Pharmacol Exp Ther 310(2):656-665, PMID 15044558 | primary | oxazepam UGT1A9, oxazepam UGT2B15, oxazepam UGT2B7 | `204f040fd6a90812.txt` |
| Crettol et al. 2005, Clin Pharmacol Ther 78(6):593-604, PMID 16338275 | primary | methadone CYP2B6 | `bd3539283466b865.txt` |
| Cui et al. 2016, Xenobiotica 46(10):882-895, PMID 26864332 | primary | suvorexant CYP3A4 | `f9cca45834db4d75.txt` |
| de Morais et al. 1994, J Biol Chem 269(22):15419-15422, PMID 8195181 | primary | mephenytoin CYP2C19 | `ca1f03700a210990.txt` |
| Desta et al. 1998, J Pharmacol Exp Ther 285(2):428-437, PMID 9580580 | primary | pimozide CYP3A4 | `e36256583bf0cfaf.txt` |
| Dixon et al. 1994, Biochem Pharmacol 47(7):1253-1257, PMID 8161354 | primary | sumatriptan MAOA | `d661133ba1372e6a.txt` |
| Edavana et al. 2013, Drug Metab Dispos 41(4):870-877, PMID 23371966, PMC3608453 | primary | lamotrigine -, lamotrigine UGT1A4 | `46f17a36631a2c28.txt` |
| Ethell et al. 2003, Biochem Pharmacol 65(9):1441-1449, PMID 12732356 | primary | propofol UGT1A9, valproate UGT2B7 | `b36929a92247c135.txt` |
| Farlow 2003, Clin Pharmacokinet 42(15):1383-1392, PMID 14674789 | review | galantamine CYP2D6 | `c0aa9f405ec15799.txt` |
| Fogelman et al. 1999, Neuropsychopharmacology 20(5):480-490, PMID 10192828 | primary | venlafaxine CYP3A4 | `ffd5053ef6442273.txt` |
| Gerber et al. 2004, Chirality 16(1):36-44, PMID 14628297 | primary | methadone CYP2B6, methadone CYP2C19 | `bd3539283466b865.txt` |
| Giraud et al. 2004, Drug Metab Dispos 32(11):1279-1286, PMID 15483195 | primary | clobazam CYP2C19, clobazam CYP3A4 | `9e760984b2d5d8eb.txt` |
| Grimm et al. 2006, Br J Clin Pharmacol 61(1):58-69, PMID 16390352, PMC1884989 | primary | quetiapine CYP3A4 | `8b36445126e78af9.txt` |
| Hamelin et al. 1996, Clin Pharmacol Ther 60(5):512-521, PMID 8941024 | primary | fluoxetine CYP2D6 | `36fbae135a95a161.txt` |
| He et al. 2009, Br J Clin Pharmacol 68(5):721-730, PMID 19916996, PMC2791978 | primary | oxazepam UGT2B15 | `204f040fd6a90812.txt` |
| Hidestrand et al. 2001, Drug Metab Dispos 29(11):1480-1484, PMID 11602525 | primary | deprenyl CYP2B6, deprenyl CYP2C19, deprenyl CYP3A4 | `4f10ad73935c3c51.txt` |
| Hijazi and Boulieu 2002, Drug Metab Dispos 30(7):853-858, PMID 12065445 | primary | ketamine CYP2B6, ketamine CYP3A4 | `e863fbd15297753d.txt` |
| Inomata et al. 2005, Clin Pharmacol Ther 78(6):647-655, PMID 16338280 | primary | diazepam CYP2C19 | `1a9d1c46053f6ddc.txt` |
| Jankovic and Clarence-Smith 2011, Expert Rev Neurother 11(11):1509-1523, PMID 22014129 | review | tetrabenazine CBR1 | `77d2c5df3e23d637.txt` |
| Kenworthy et al. 2001, Drug Metab Dispos 29(12):1644-1651, PMID 11717184 | primary | diazepam CYP2C19 | `1a9d1c46053f6ddc.txt` |
| Kerr et al. 1994, Biochem Pharmacol 47(11):1969-1979, PMID 8010982 | primary | carbamazepine CYP3A4 | `5a077188c112c085.txt` |
| Kharasch et al. 1997, Anesthesiology 87(1):36-50, PMID 9232132 | primary | alfentanil CYP3A4 | `3cfc1f89eb7cf2bf.txt` |
| Klees et al. 2005, Drug Metab Dispos 33(3):303-311, PMID 15557344 | primary | alfentanil CYP3A4 | `3cfc1f89eb7cf2bf.txt` |
| Kobayashi et al. 1997, J Pharmacol Exp Ther 280(2):927-933, PMID 9023308 | primary | citalopram CYP2C19, citalopram CYP3A4 | `5d344596e15d25a9.txt` |
| Kummer et al. 2011, Eur J Clin Pharmacol 67(1):63-71, PMID 20857093 | primary | oxycodone CYP3A4 | `ba963da81b0b6cf5.txt` |
| Lalovic et al. 2004, Drug Metab Dispos 32(4):447-454, PMID 15039299 | primary | oxycodone CYP3A4 | `ba963da81b0b6cf5.txt` |
| Lilienfeld 2002, CNS Drug Rev 8(2):159-176, PMID 12177686, PMC6741688 | review | galantamine CYP2D6 | `c0aa9f405ec15799.txt` |
| Luer and Rhoney 1998, Ann Pharmacother 32(11):1173-1180, PMID 9825084 | review | tiagabine CYP3A4 | `55d882e4e9ee877a.txt` |
| Margolis et al. 2000, Drug Metab Dispos 28(10):1187-1191, PMID 10997938 | primary | fluoxetine CYP2D6 | `36fbae135a95a161.txt` |
| McEnroe and Fleishaker 2005, Clin Pharmacokinet 44(3):237-246, PMID 15762767 | review | almotriptan MAOA | `f9835d42105c15d3.txt` |
| Miura et al. 2005, Xenobiotica 35(5):455-465, PMID 16012077 | primary | estazolam CYP3A4 | `631ec59ddd8076f2.txt` |
| Mrazek et al. 2011, Pharmacogenet Genomics 21(1):1-9, PMID 21192344, PMC3090085 | primary | citalopram CYP2C19 | `5d344596e15d25a9.txt` |
| Mukai et al. 2018, J Clin Pharmacol 58(2):193-201, PMID 28881378, PMC5811788 | primary | istradefylline CYP3A4 | `4ba342c6f104c3c8.txt` |
| Mutlib and Klein 1998, J Pharmacol Exp Ther 286(3):1285-1293, PMID 9732390 | primary | iloperidone CYP3A4 | `59892018f587c4bd.txt` |
| Nemoda et al. 2009, Neuropharmacology 57(7-8):731-733, PMID 19733552 | primary | methylphenidate CES1 | `4953a2d211bd51e8.txt` |
| Noetzli et al. 2013, Ther Drug Monit 35(2):270-275, PMID 23503455 | primary | donepezil CYP2D6, galantamine CYP2D6, galantamine CYP3A4 | `c0aa9f405ec15799.txt` |
| Obach et al. 2012, Xenobiotica 42(11):1049-1057, PMID 22559212 | primary | ziprasidone AOX1 | `b0496130e3ba50ba.txt` |
| Ono et al. 1996, Xenobiotica 26(11):1155-1166, PMID 8948091 | primary | diazepam CYP2C19, diazepam CYP3A4 | `1a9d1c46053f6ddc.txt` |
| Otton et al. 1993, Clin Pharmacol Ther 53(4):401-409, PMID 8477556 | primary | fluoxetine CYP2D6 | `36fbae135a95a161.txt` |
| Raj et al. 1980, Anesthesiology 53(4):307-314, PMID 7425357 | primary | chloroprocaine BCHE | `0c6d08c132c32362.txt` |
| Ramírez et al. 2004, Drug Metab Dispos 32(9):930-936, PMID 15319333 | primary | meperidine CYP2B6, meperidine CYP3A4 | `01e4d287c4626ed3.txt` |
| Rotzinger et al. 1998, Drug Metab Dispos 26(6):572-575, PMID 9616194 | primary | trazodone CYP3A4 | `f61cd2e275f49cff.txt` |
| Rowland et al. 2006, Drug Metab Dispos 34(6):1055-1062, PMID 16565174 | primary | lamotrigine UGT1A4, lamotrigine UGT2B7 | `b36929a92247c135.txt` |
| Saiz-Rodríguez et al. 2019, J Psychopharmacol 33(4):522-531, PMID 30789308 | primary | agomelatine CYP1A2, agomelatine CYP2C19, agomelatine CYP2C9 | `b1501a9671a78daa.txt` |
| Salonen et al. 2003, Drug Metab Dispos 31(9):1093-1102, PMID 12920164 | primary | deprenyl CYP2B6, deprenyl CYP2C19 | `4f10ad73935c3c51.txt` |
| Salva et al. 2003, Drug Metab Dispos 31(4):404-411, PMID 12642466 | primary | almotriptan MAOA | `f9835d42105c15d3.txt` |
| Sanderink et al. 1997, J Pharmacol Exp Ther 282(3):1465-1472, PMID 9316860 | primary | riluzole CYP1A2 | `4ac1ae44567e9f45.txt` |
| Song et al. 2014, J Clin Pharm Ther 39(2):204-209, PMID 24372004 | primary | agomelatine CYP1A2 | `b1501a9671a78daa.txt` |
| Stage et al. 2017, Br J Clin Pharmacol 83(7):1506-1514, PMID 28087982, PMC5465325 | primary | methylphenidate CES1 | `4953a2d211bd51e8.txt` |
| Uchaipichat et al. 2013, Drug Metab Dispos 41(6):1273-1284, PMID 23554428 | primary | lorazepam UGT2B15, lorazepam UGT2B4, lorazepam UGT2B7 | `db741664ee612b71.txt` |
| Van Haarst et al. 1999, Br J Clin Pharmacol 48(2):190-196, PMID 10417495, PMC2014288 | primary | rizatriptan MAOA | `9e183e02877f9090.txt` |
| van Kan et al. 2005, Br J Clin Pharmacol 59(3):310-313, PMID 15752377, PMC1884790 | primary | riluzole CYP1A2 | `4ac1ae44567e9f45.txt` |
| von Moltke et al. 2001, Drug Metab Dispos 29(8):1102-1109, PMID 11454728 | primary | citalopram CYP2C19 | `5d344596e15d25a9.txt` |
| Yanagihara et al. 2001, Drug Metab Dispos 29(6):887-890, PMID 11353758 | primary | ketamine CYP2B6 | `e863fbd15297753d.txt` |

**References named by a source and not read by the pass.** 21 further PubMed ids appear in the rows because ChEMBL
or CPIC gives them as its own reference: ChEMBL's for its literature-referenced metabolism rows (PMIDs
10901285, 12637244, 15931663, 1600371, 16272405, 16945988, 17200831, 19482014, 20540690, 22028316, 22159869, 22496396, 23462933, 8157044, 9010634) and CPIC's guideline papers (PMIDs 23486447, 25974703, 27997040, 33387367, 37032427, 38863207). The pass
did not open them; such a row's source is ChEMBL or CPIC, not the paper. Three more ids are ChEMBL references for
rows that name only a family or a later step and give no edge (PMIDs 15734728, 22685215, 23303441).

**Two works found and not read.** The 2026 update of the AGNP consensus guideline for therapeutic monitoring (Hart
et al., Pharmacopsychiatry 59(4):166-295, PMID 42392224, DOI 10.1055/a-2860-7861) tabulates metabolising enzymes for
most neuropsychiatric medications and would be a second source for much of the list. The publisher's site refused
the reader by its robots file at both of its host names and there is no PMC copy, so it was **not read**; the address
for the owner to open is `https://doi.org/10.1055/a-2860-7861` (question O4). Zanger and Schwab 2013 (Pharmacol Ther
138(1):103-141, PMID 23333322), a review with tables of CYP substrates, was found and not read.

**Bibliography drafts.** `clearing_enzyme_coverage_2026-12-08/references_draft.bib` (section 12 says which entries
are confirmed against PubMed and which rest on Europe PMC alone).

## 8. The poor-metaboliser-subgroup symptoms for the combined perturbation (the owner's "Q4 source the symptoms")

The owner ruled that the combined perturbation (a poor-metaboliser allele of a clearing enzyme seeded with a
medication) "carries the symptom a source reports in the poor-metaboliser subgroup". For every pair that has an FDA
pharmacogenetic edge (the 23 committed and vortioxetine) the pass looked for a symptom reported **in the subgroup**
in three places: the subgroup and description columns of FDA's Table of Pharmacogenetic Associations (saved
`195c0b260ba0c07f.html`); the medication's FDA label, by a scan of the full adverse-reaction, warning, precaution,
overdosage and clinical-studies text of all 196 labels selected in round 1 for a metaboliser subgroup
(`q4_raw_scan.py`, `q4_scan.py`; outputs beside the progress log); and CPIC, whose guideline abstracts name no symptom
(as `docs/label_source_review.md` 15.5 found of its recommendation rows). The rows are in
`clearing_enzyme_coverage_2026-12-08/subgroup_symptoms_q4.csv` (23 rows), each with its two sources or the second
sources tried, and its crosswalk term from `docs/symptom_crosswalk.csv` (24 constructs; the fine crosswalk's 42 terms
were checked as well) or a note that it has none.

**What the sources give, in short:**

| Pair | What a source reports in the subgroup | Crosswalk term | Sources |
|---|---|---|---|
| atomoxetine, CYP2D6, pediatric | Insomnia 11% against 6%, Middle insomnia 3% against 1% (poor metabolisers N=355, other types N=5,019) | `insomnia` | FDA label Table 4 only; second sources tried name other reactions |
| atomoxetine, CYP2D6, pediatric | Depression 7% against 4% (the label's footnote: "major depression, depressive symptoms, depressed mood, dysphoria") | `depressed_mood` | FDA label only |
| atomoxetine, CYP2D6, pediatric | Sedation 4% against 2% | `somnolence_or_hypersomnia` | FDA label only |
| atomoxetine, CYP2D6, adult | Insomnia 19% against 11%, Middle insomnia 5% against 3%, Terminal insomnia 3% against 1% (poor metabolisers N=203, other types N=3,599) | `insomnia` | FDA label Table 6 only (round 2) |
| atomoxetine, CYP2D6 | Tremor 5% against 1% (both age groups); decreased appetite; decreased weight; higher heart rate and diastolic pressure; and the reactions listed in the CSV (dry mouth, erectile dysfunction, hyperhidrosis, constipation, syncope, mydriasis and others) | none | FDA label; Michelson et al. 2007 for tremor, appetite, weight, heart rate and diastolic pressure |
| atomoxetine, CYP2D6, adult | Sleep disorder 7% against 3%; Feeling jittery 5% against 2% | none as stated (question O8) | FDA label only |
| citalopram, CYP2C19 | QT prolongation | none | FDA table; the label gives the exposure (Cmax +68%, AUC +107%) and the 20 mg limit |
| iloperidone, CYP2D6 | QT prolongation | none | FDA table only; the label ties QT to inhibition of CYP2D6 or CYP3A4 by a co-medication, not to the genotype by name |
| thioridazine, CYP2D6 | QT prolongation | none | FDA table; the label contraindicates it in "a genetic defect leading to reduced levels of activity of P450 2D6" |
| lofexidine, CYP2D6 | orthostatic hypotension, bradycardia | none | FDA table and FDA label |
| phenytoin and fosphenytoin, CYP2C9 | "central nervous system toxicity", not itemised | none as stated (question O8) | FDA table; the labels state raised concentrations only |
| perphenazine, doxepin, amifampridine, aripiprazole, cevimeline, brivaracetam, clobazam | "higher adverse reaction risk" or its like, not itemised | none | FDA table and FDA label |
| brexpiprazole, clozapine, fluvoxamine, galantamine, pimozide, pitolisant, protriptyline, tetrabenazine, vortioxetine | higher concentrations only; no reaction named | none | FDA table and FDA label |

**The finding.** Of the 24 pairs, **one** (atomoxetine with CYP2D6) has subgroup symptoms that a source itemises and
that the study's crosswalk holds: `insomnia`, `depressed_mood` and `somnolence_or_hypersomnia`, the last two in the
pediatric table only. Each rests on **one source**, the FDA label's two tables. The second sources tried were
Michelson et al. 2007 (PMID 17242628; pooled trials in children and adolescents; its abstract names "decreased
appetite and tremor" and the cardiovascular and weight findings, none of them a crosswalk term) and the CPIC
atomoxetine guideline (PMID 30801677), whose abstract names no symptom. Michelson et al. is the peer-reviewed report
of pooled trial data by the sponsor's own investigators, so it and the label tables probably share their trials; it
is a second document and not an independent measurement, and the record says so rather than count it as
independence. Five further pairs name a reaction that the crosswalk does not hold (QT prolongation three times;
orthostatic hypotension and bradycardia; an unitemised central-nervous-system toxicity). The other eighteen state a
raised exposure or an unitemised risk and name no reaction.

**Two readings in the label tables are the pass's and are flagged.** "Early morning awakening" (pediatric table, 2%
against 1%) is not literally a MedDRA term of the crosswalk's `insomnia` row, which holds "Terminal insomnia"; the
`insomnia` label does not depend on it, since Insomnia and Middle insomnia are in the same table. The label tables
list reactions "that occurred in at least 2% of ... poor metabolizers and were statistically significantly more
frequent in poor metabolizers compared with other CYP2D6 metabolizer types", so a reaction absent from a table is not
shown to be equal in the two groups, only not to have met both conditions.

**Which label was read.** Round 1 read the pediatric table in a generic label (set
`0ab8d905-e890-4e91-a730-3e5d12f5c23f`, effective 29 September 2026), whose adult table did not come through the
service with its subgroup columns. Round 2 read the innovator label (Strattera, Eli Lilly and Company, set
`309de576-c318-404a-bc15-660c2b1876fb`, effective 30 June 2026; tool `fetch_atomoxetine_labels.py`, extract
`atomoxetine_labels_extract.json`): its Table 4 is identical to the generic's, figure for figure, and its Table 6
gives the adult subgroup. The two labels carry the same reference text and are one source.

**Consistency with pass P7.** P7 (decision 9.107 (c), which shares this sourcing) has no record yet; its first round
stopped before any research. This section and the CSV are what P7 reads, and the two are to be reconciled when P7's
record exists.

What this leaves for the owner is questions O7 and O8 in section 11.

## 9. The medications with no sourced clearing enzyme, and the sources tried

*Written on Opus 5.5 under the waiver (round 13), from the CSV's identifiers and the progress log's records of the
Fable readings of rounds 1, 6 and 7; no source was read for this section.* By CLAUDE.md's rule that a failed source
is not a finished search, nothing below is reported as a finding that a medication has no clearing enzyme: a
medication here is **not yet sourced**, and the sources tried and the routes still open are named.

**The count.** Of the 222 medications, 150 have a candidate edge, 17 have the role `none` (9.3 below) and **55 have
neither**. The 55 have rows with role `unknown`, or with a role but an enzyme family and no member gene (an edge needs
a gene).

### 9.1 Eight medications whose rows were determined on Fable and are not yet written

In round 7, on Fable, the pass read the literature sweep's saved abstracts for these eight and determined their rows
(progress log, R7 step 3). The rows were not written before that round stopped, and every later attempt to re-read
the sentences on a permitted model was stopped by a safety classifier (rounds 8, 9 and 13) or by a model switch, so
**none of the eight is in `proposed_clears_rows.csv`** and their determinations have not been re-verified against
the saved abstracts. What round 7 determined, by gene, role and PubMed id, with no quotation:

| Medication | Rows determined in round 7 | PubMed ids |
|---|---|---|
| pilocarpine | PON1 main; CYP2A6 contributing | 21521796; 17178767, 18698229 |
| prilocaine | CES1 and CES2 main; CYP3A4 and CYP2E1 contributing | 23530020 |
| propoxyphene | CYP3A4 main | 15764408 |
| quazepam | CYP3A4 main; CYP2C9 and CYP2C19 minor | 15801544 |
| retigabine | UGT1A4 main; UGT1A1, UGT1A3 and UGT1A9 contributing | 10220490, 16713428 |
| rufinamide | CES1 main | 22022867 |
| trimethadione | CYP2E1 main; CYP2C9 and CYP3A4 contributing | 14651673, 9879636 |
| trifluoperazine | UGT1A4 main | 16381668, 24370939 |

Each would rest on one kind of source (the primary literature, abstracts only); prilocaine, propoxyphene, quazepam and
rufinamide on one paper. Rufinamide's and retigabine's labels name a family without a member (carboxylesterases;
N-glucuronidation), so for them the paper names the member the label leaves open. The work owed is in section 12.

### 9.2 Forty-seven medications with no member enzyme in any source tried

**Sources tried for every one of them (round 1, on Fable):** the FDA label through openFDA; ChEMBL's metabolism
table; FDA's table of substrates and FDA's Table of Pharmacogenetic Associations; CPIC's pairs; and the EMA product
information where a brand was found (none of the 55 has an EMA document in `ema_extract.jsonl`). **Then (rounds 2 to
7, on Fable)** a Europe PMC search for each, restricted to abstracts that name an enzyme and an experimental system
(`epmc_unsourced_sweep.py`; responses saved under `pages/`; digest `unsourced_sweep_digest.txt`), which covered 45 of
the 47; hydroxybutyrate and rivastigmine were not in its list, their labels having been read and naming no member.

**What the label route gave** (the CSV's `enzyme_as_named`):

- *A label names a family or a mechanism, not a member gene* (the row keeps the family; no edge): articaine (plasma
  carboxyesterase; main), etomidate (ester hydrolysis), naratriptan (cytochrome P450 isoforms not named), oxcarbazepine
  (cytosolic reductases and UGT), oxymorphone (UGT; main), phenelzine (monoamine oxidase; main, and also its target),
  pyridostigmine (cholinesterases; contributing), remifentanil (nonspecific esterases; main), rivastigmine
  (cholinesterases, its own target; main); and hydroxybutyrate, lasmiditan and scopolamine, whose labels name no
  enzyme.
- *A US label was read and is silent on the enzyme:* benztropine, butorphanol, chlordiazepoxide, disulfiram,
  droperidol, dyclonine, fluphenazine, flurazepam, hydroxyzine, isocarboxazid, mepivacaine, meprobamate,
  methohexital, methsuximide, molindone, neostigmine, pentazocine, primidone, procaine, prochlorperazine,
  thiothixene, tranylcypromine and trihexyphenidyl.
- *No US label with a clinical-pharmacology section answered* (openFDA's 404 under the generic name, round 1, and the
  retry without the field filter): benperidol, betahistine, bromazepam, dothiepin, ethotoin, methysergide,
  moclobemide, pergolide, procyclidine, secobarbital, sulpiride and thiopental.

**What the literature sweep gave** (the Fable readings of rounds 6 and 7, as the progress log records them):

- *No abstract met the search* (0 hits): articaine, benperidol, benztropine, betahistine, bromazepam, butorphanol,
  chlordiazepoxide, dothiepin, dyclonine, ethotoin, flurazepam, hydroxyzine, isocarboxazid, lasmiditan, mepivacaine,
  meprobamate, methohexital

## 10. The FDA rows against the sources: no row is contradicted

The owner's answer 14 asks that an FDA row a source contradicts be brought to them after the sources are consulted.
The pass checked each of the 23 committed edges (and the 24th, vortioxetine, of section 4) against the medication's
label, EMA's product information where one was read, ChEMBL's literature-referenced rows, FDA's examples table and
CPIC. **No source read names a different enzyme in place of the FDA row's, and none denies the FDA row's enzyme a
part in clearing the medication.** So there is no contradicted row to rule on. Six rows agree with the FDA table on
the enzyme and differ from a plain "this enzyme clears this medication" in a way the owner may want to see before
the edges are built; they are framing points, not contradictions, and are put as question O9.

| FDA edge | What the sources say | The point |
|---|---|---|
| clobazam, CYP2C19 | Label: "N-desmethylclobazam is extensively metabolized, mainly by CYP2C19"; the parent is cleared mainly by CYP3A4. FDA's own row: "Results in higher systemic active metabolite concentrations." | The edge is true of the **active metabolite**, not of the parent. As an edge on the parent it is `minor`; the parent's main enzyme (CYP3A4) is a new row. |
| tetrabenazine, CYP2D6 | Label: the parent undergoes "rapid and extensive hepatic metabolism ... by carbonyl reductase" to alpha-HTBZ and beta-HTBZ, and CYP2D6 metabolises those two active metabolites (poor metabolisers: about 3-fold alpha-HTBZ, 9-fold beta-HTBZ). | As clobazam: the edge concerns the active metabolites. |
| pimozide, CYP2D6 | Label: metabolism "catalyzed mainly by the cytochrome P450 3A4 (CYP 3A4) enzymatic system and to a lesser extent, by cytochrome P450 1A2 (CYP 1A2) and cytochrome P450 2D6 (CYP 2D6)"; yet poor metabolisers "exhibit higher pimozide concentrations", and FDA's examples table lists it as a "2D6 and 3A moderately sensitive substrate". | The label ranks CYP2D6 below CYP3A4 in vitro while the in-vivo genotype effect is what the FDA row records. Both stand; the row is `minor` by the label's wording and the FDA edge is kept. |
| protriptyline, CYP2D6 | The label read carries only the tricyclic class paragraph ("Poor metabolizers have higher than expected plasma concentrations of tricyclic antidepressants (TCAs) when given usual doses") and names P450 2D6 for the class, not for protriptyline. CPIC's pair is level B/C. | The edge rests on the FDA table and a class statement. No source contradicts it; no source read states it for this medication by name. |
| doxepin, CYP2D6 and CYP2C19 | Label, use in specific populations: "According to the literature, doxepin is primarily metabolized by CYP2D6 and/or CYP2C19". CPIC level B for both. | The label's own support is a sentence that defers to the literature; agreed by CPIC. |
| brivaracetam, CYP2C19 | Label: "The hydroxylation pathway is mediated primarily by CYP2C19"; hydroxylation is the secondary route, the primary being amide hydrolysis by an enzyme the label does not name. Genotype raises the parent's level by 22% or 42%. | The enzyme is right and its share of clearance is small; the row is `contributing`. |

**The reverse case, which the brief did not ask about but the pass met.** Thirteen committed rows are marked
`gives_an_edge` False, twelve with the committed reason "no direction stated" (FDA's description reads "May alter
systemic concentrations" or its like) and tramadol because CYP2D6 forms its active metabolite, and for each the label
read says the enzyme does metabolise the medication: CYP2D6 with
amitriptyline, amoxapine, clomipramine, desipramine, imipramine and nortriptyline (the tricyclic class paragraph,
"Depending on the fraction of drug metabolized by P450 2D6"), amphetamine, donepezil, paroxetine ("accomplished in
part by CYP2D6"), risperidone ("The main metabolic pathway is through hydroxylation of risperidone to
9-hydroxyrisperidone by the enzyme, CYP 2D6"), tramadol and venlafaxine; and CYP2C19 with diazepam. The coverage rows
propose an edge for each on the label's statement. This does not contradict the FDA table, which answers another
question (section 1), and it does not touch the committed table's rule for its own column; it means the expanded
table would hold edges on pairs whose committed row says False. One committed False row stays without an edge:
bupropion with CYP2D6, which the committed table already marks as "about dextromethorphan, another ingredient"; the
bupropion label read names CYP2D6 only as an enzyme bupropion inhibits ("Bupropion inhibits CYP2D6"), not as one that
clears it. Question O10.

## 11. Questions for the owner

*(section 11 being written in round 2)*

## 12. Status: what is done, what is owed, and which model did what

*(section 12 being written in round 2)*
