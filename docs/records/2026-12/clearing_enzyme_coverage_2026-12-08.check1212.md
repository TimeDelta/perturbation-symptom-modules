# Independent check of the block "Added 12 December 2026 (rounds 14 and 15, on Fable 5.2)" of the clearing-enzyme coverage record

**Written 12 December 2026 by a checking pass on Fable 5.2 (`claude-fable-5-2`, as the system prompt names it).** The
check tried to refute each conclusion of the block at the end of `clearing_enzyme_coverage_2026-12-08.md` (lines 571
to 1106: the head correction, sections 0, 3's last row, 9, 11 and 12). It changed nothing but this report and its
log, `clearing_enzyme_coverage_2026-12-08.check1212.progress.md`. No commit was made.

**What was read.** The record's head and the block in full; the body's sections 2, 6, 8 and 10 where the block cites
them; the progress log's rounds 1 to 15 (model lines of rounds 1 to 6, rounds 7, 8, 13, 14 and 15 in full); the
restructure log. The data products were read by script, printing counts and identifiers: `proposed_clears_rows.csv`
(MD5 `43716bfcacdccc8b2856ab41d8619230`), `subgroup_symptoms_q4.csv`, `unsourced_sweep_digest.txt` (headers, hit
counts and PubMed ids only), `ema_extract.jsonl`, `label_and_chembl_extract.jsonl`, `label_retry_extract.jsonl`,
`literature_read.tsv`, `references_draft.bib`, `curation_batch10_spec.txt`, `add_second_sources_round4.py`, the 54
saved Europe PMC responses of section 12.4, `configs/drug_clearing_enzymes.csv`, and the saved full label responses
in `data/raw/public_pages/fable_2026-12-08_p5/` for the medications of sections 9.2 and 9.3 (keyword counts, and four
short windows). `owner_question_sheet_2026-12-08.md` Nos. 166 and 167 and decision rows 9.34, 9.107 and 9.117 were
read.

**What was not checked.** The batch-F abstracts were not read, by instruction. So the gene and role cells of section
9.1's table are unchecked against their sources; only the presence of its thirteen PubMed ids in the saved sweep
responses was checked. No page was fetched.

## 1. What held

Every count in the block that the data products can answer was recounted and agrees, with the exceptions in sections
2 and 3 below.

- **The CSV.** 420 rows, 336 candidate edges, 150 medications, 38 enzymes; roles 141, 126 and 69; kinds of source
  188, 114 and 34 (27, 6 and 1); 17 with the role `none`; 55 with neither. Single-kind edges: 103 label, 58 primary
  literature, 14 ChEMBL, 7 EMA, 5 CPIC, 1 earlier label through ChEMBL. Main edges on one kind: 35, of which 18 have
  no paper; eight of batch 10's main edges rest on one paper. Non-empty `fraction_or_size` cells among edges: 185.
- **The committed table.** 44 rows, 23 edges, 22 medications, 4 enzymes. The thirteen committed rows marked False that
  carry a proposed edge are O10's thirteen. The five edges on CPIC alone and their levels are O2's.
- **Section 9.2's groups.** By the CSV's `enzyme_as_named`, the 47 split 9, 3, 23 and 12 as the section says. By the
  saved sweep responses, 30 of the 47 have a hit count of 0 (the same thirty names), 15 have hits (the PubMed ids
  cited are the ones in the responses), and hydroxybutyrate and rivastigmine are not in the sweep's list. Five of the
  55 have an EMA entry read (the five named).
- **Section 9.2's judgements of the fifteen, at the level of tokens.** The two quoted phrases (PMIDs 8880082 and
  9447478) are literally in the saved abstracts. PMID 42855170 exists in the saved response (a 2026 article; its
  abstract has "rat" and no "human"). PMID 11021358 has "rat" six times and no "human"; PMID 31183987 is typed a
  review; PMID 8209384 has toxicity words and no enzyme-system word.
- **The eMC sentence** is literally in `pages/a466b32d730ab876.html`, and no CSV row cites the eMC.
- **Section 12.4.** All 54 works check: the PubMed ids are those of the round-4 specification (27; an extra id there,
  8477556, stands only in a note as the citation that was replaced) and of the batch-10 specification (27 over 48
  rows); each id is in the saved page named for it; DOI, PMCID, year and first author agree with the saved record;
  all 54 are cited in the CSV on the rows listed; round 4's 27 are in `literature_read.tsv` and round 6's 27 are not;
  none is among the seven entries of `references_draft.bib`; the five without a DOI, the nine with a PMCID and the
  three reviews are as stated.
- **Model attributions by round.** The log opens every round with the model: rounds 1 to 7 on Fable 5.2, each ending
  in a switch to Opus 4.8; rounds 8 to 13 on Opus 5.5 under the waiver, each ending in a switch to Opus 4.8; rounds 14
  and 15 on Fable 5.2. The head correction is right by the log: round 13's stop note says it wrote the head paragraph
  and section 6's counts and that its section-9 edit failed, and it wrote no section 0, 11 or 12 and no
  bibliography entry. The classifier stops named in 12.2 item 1 (rounds 7, 8, 13 and 14) are the log's.
- **The block is a verbatim slice** of the copy rounds 14 and 15 edited, by the restructure log's own check.
- **CLAUDE.md's source rules.** Nothing in the block reports a medication as having no clearing enzyme because a
  source failed; the 47 are stated as not yet sourced and the routes still open are named. No gene is put on an edge
  by analogy (O11, O12). No paper's licence is claimed as verified. The block uses "medication" throughout.

## 2. Blocking findings

**B1. Hydroxybutyrate's label names an enzyme; section 9.2 says it names none.** Section 9.2 lists hydroxybutyrate
under "The label sentences read name no enzyme" (the CSV: `none named`, sources "none read"). The saved label
response (`f882392ec581fbf9.txt`, the Lumryz label) reads: "The primary pathway involves a cytosolic NADP + -linked
enzyme, GHB dehydrogenase, which catalyzes the conversion of GHB to succinic semialdehyde, which is then
biotransformed to succinic acid by the enzyme succinic semialdehyde dehydrogenase". The pass's extract kept only
sentences that match its enzyme pattern (`ENZ` in `fetch_sources.py`), which has no word for a dehydrogenase, so the
sentence never reached the curation. In substance the label names the enzyme and no gene, which is the case of the
"family or mechanism, not a member gene" group. The consequences: that group is ten and not nine, the next is two
and not three; O11's list is ten; the CSV row's `enzyme_as_named` and `sources` are wrong. Hydroxybutyrate was also
left out of the literature sweep on the ground that its label and EMA document "had been read", so no search for
the gene was made. The same blind spot of the pattern was looked for in the 23 "label silent" medications: see N2.

**B2. Section 9.3 and 12.2 item 5 count ten EMA documents among the seventeen `none` rows; there are nine.**
`ema_extract.jsonl` holds an entry for apomorphine (brand guess "kynmobi") with `read` false and status 404. That is
a brand guess that did not answer, not a document "that was not read against the label's sentence". The nine read
are eptinezumab, levetiracetam, memantine, paliperidone, pramipexole, pregabalin, varenicline, vigabatrin and
ziconotide (ziconotide's read document gave the extract no sentence). For apomorphine the EMA route failed and is
to be said so, with the second source still owed, as "A failed source is not a finished search" asks. This matters
the more because apomorphine is one of O12's four.

**B3. O10 misstates the committed table's rule for tramadol and leaves out that the table already excludes it for
the reason O10 raises.** O10 says of all thirteen: "The committed table marks them False by its own rule (FDA's
description states no direction)". In `configs/drug_clearing_enzymes.csv` twelve of the thirteen carry the reason
"no direction stated". Tramadol's two rows carry another: "the enzyme forms the active compound, or the row is
about more enzyme: the sign of a clearance edge would be w[rong]". So the committed builder has already made, by
rule, the call that O10's tramadol bullet puts to the owner as new, and option (a) for tramadol ("Edge as for the
others") would reverse that reason. The owner should see that before choosing. The lean to (c) is not affected.

**B4. Batch F's reading is model-uncertain by the pass's own convention and was never re-verified; the block states
it as the Fable reading without that caveat.** In rounds 2, 4, 5 and 6 the pass treated work logged in the minutes
before a fallback notice as "model-uncertain" and re-verified it in the next round. R7 step 3 (the batch-F
determination) was logged just before round 7's switch to Opus 4.8, and its details were restated in a stop note
written after the switch. Round 8's log says so ("logged in the minutes before the round-7 stop: each batch-F row is
re-verified against its saved abstract before it is built on") and ends "not written, not re-verified". No round
since has re-verified it. Section 9.1 ("In round 7, on Fable, the pass read ... and determined their rows"), 12.2
item 1 ("the Fable reading of round 7") and 12.3 carry the attribution and not the caveat. One sentence in each
place fixes it: the reading is unverified and, by the pass's convention, model-uncertain, so section 9.1's table is
a pointer to thirteen papers and not a set of rows. This check could not test the table's content.

## 3. Non-blocking findings

**N1. O7's counts of pairs do not add up by the pass's own table.** O7 (and the body's section 8, where the slip
starts) says five pairs name a reaction the crosswalk does not hold and eighteen name none. By section 8's table
and `subgroup_symptoms_q4.csv` the pairs naming a reaction are six (citalopram, iloperidone, thioridazine,
lofexidine, phenytoin and fosphenytoin, the last two being separate committed edges) and those naming none are
seventeen (eight and nine). One, six and seventeen make the 24.

**N2. Three of the 23 "a US label was read and is silent" need a caveat.** Neostigmine's label reads "Neostigmine
methylsulfate is metabolized by microsomal enzymes in the liver": a mechanism without a member, not silence. For
procaine the only label read is a penicillin G procaine combination (BICILLIN CR), and for chlordiazepoxide a
combination product's; the CSV's notes say so and section 9.2 does not. For procaine in particular the label of
the medication itself was not read, so its place is nearer the "no US label answered" group, with the route open.

**N3. "Sheet Nos. 166 and 167" do not put this record's question.** Both are questions of the G3 record. No. 166
asks the general rule (does waived research need a Fable recheck) and tells the owner "nothing here waits on the
answer; the rule does". No. 167 asks whether a waiver covers a turn or a session, which is not a recheck question
and does not bear on this pass, whose waiver named it. For this record something does wait: the two script fixes,
the fold-in and section 6's round-13 text. Section 11 declines to ask on the ground that the question is already
with the owner; the owner answering No. 166 would not learn from it that this record depends on the answer. A line
in section 0 or 12.2 item 9 saying what waits here would make it fair. It would also be fair to say that the waived
parts are mechanical (script fixes, a script run, counts), which CLAUDE.md classes as engineering, and that round
15's recount agrees with them.

**N4. O4 leaves out an option on the eMC.** CLAUDE.md names the UK eMC as a second-agency source. O4 offers only
"stays unused" or "the owner asks for permission". A third reading is open and is the owner's: that taking a fact
(which enzyme) from a page to check a row is not populating a database with "material downloaded", so the standing
rule stands. The block does flag that its reading is its own; the option should be on the list, since the answer
changes a standing rule.

**N5. O9 (a) cites answer 14 for more than section 10 says it holds.** Section 10: "The owner's answer 14 asks that
an FDA row a source contradicts be brought to them". O9 (a) says keeping the six "is what answer 14 says of FDA rows
no source contradicts". By the record's own account answer 14 is silent on those; the lean should stand on its own
reason.

**N6. Small mismatches inside the block.**
- O1 (b) says vortioxetine's row rests on "three kinds of source"; the CSV row has `n_sources` 5.
- O3 (c) says the batch-10 papers "were not checked for a PMC copy"; section 12.4 (round 15) lists five of them with
  a PMCID.
- 12.2 item 4 says reading the ClinPGx policy is "Opus work"; section 3 and O2 say it is the owner's to open, and
  `docs/data_sources.md` (the CPIC row) gives the reason, that `www.clinpgx.org`'s robots file does not admit
  automated readers. Both are true in sequence; item 4 should say the owner opens it first.
- Section 9.1 names the classifier stops of rounds 8 and 13 and omits round 14's; 12.2 item 1 has all of them.

**N7. The CSV does not record what section 9.2 says of five rows.** Retigabine's and oxcarbazepine's rows carry a
family in `enzyme_as_named` with sources "none read" and `n_sources` 0, and none of the five medications with an EMA
document read has an `ema_brand`. Section 9.2 says retigabine's family is taken from Trobalt. The rows should name
the source when `build_rows.py` is next run.

**N8. Routes not yet taken: three more belong on the list.** (a) Hydroxybutyrate and rivastigmine had no literature
search at all. (b) The sweep kept five results a medication; for disulfiram (13 hits) and moclobemide (11) the
others were never judged, so "none attributes the medication's clearance to a member gene" holds for the five kept
only. For moclobemide one kept abstract (PMID 11531003) reports a correlation of N-oxidation with CYP2C19 activity
while attributing the reaction to a flavin-containing monooxygenase; the record's reading of it is defensible, and
the unread hits are where a CYP2C19 paper would be. (c) Several of the twelve with no US label answering were
approved in the United States and are discontinued (secobarbital, thiopental, methysergide, pergolide, ethotoin);
their archived labels at FDA are a route the section does not name.

**N9. O12, lisdexamfetamine (b).** "Entered as the active species is, with amphetamine's enzymes" is sound as a
metabolite relation and not an analogy. To stay clear of the rule against a gene by analogy, the rows should take
their enzymes from a source that names them for the active species; lisdexamfetamine's own label has eight
enzyme sentences in the extract and is the first place to look.

**N10. The filing note at the head is now out of date in three places** ("No later round ran"; "Sections 0, 11 and
12 still hold their placeholders"; "No independent check of this record was made"). The block's first paragraph
says it stands in place of "the placeholders and notes the record above carries for them", which covers them in
general terms; the session may want the filing step to say so by name.

## 4. On the owner questions as a set

O1, O2, O3, O5, O6, O8, O11 and O12 state their options fairly against the body and the data: each option is one
the rows can support, the leans are marked as leans, and where CLAUDE.md's modelling rule bites (O6 (a), the less
physiological choice) the justification is named. O6 (b) is offered as set by rule and not learned, as the owner's
rule of 9 December asks. The findings that touch fairness are B3 (O10), B1 (O11's list), B2 (O12's apomorphine), N1
(O7's counts), N3 (the waiver question), N4 (O4) and N5 (O9).
