Model self-report: claude-opus-4-8 (Opus 4.8)

# Mechanical check, round 2: `clearance_narrowing_dispersion_2026-12-12.md` (12 December 2026)

Opus work under CLAUDE.md, "Models", item (3). This round re-checks the record **as corrected by the fix pass**
(480 lines; the fix pass of 12 December applied the substance check's B1-B3). It checks three things and nothing else:

- (a) each cited work exists;
- (b) each quotation is word for word in the saved source it is cited from, or in a second rendering of it;
- (c) each line, section, page, table or file reference points where it says. That covers references into this
  worktree (`fable-queue-1212`, HEAD `4a0b3c72`, and the commit `f586855e` the record names), the pass's saved pages
  in `<scratchpad>/fable_queue_1212/DISP_pages/`, and the script beside the record together with its saved output.

Whether a source supports what it is cited for is the substance check. That check runs on Fable (its report is
`.check.md`, its re-check `.recheck.md`) and is not judged here. There is no separate table file beside the record;
"the table beside it" in the brief is the works table of the record's own section 8, which is checked here.

**Files written.** This report and its progress log (`clearance_narrowing_dispersion_2026-12-12.mech2.progress.md`)
are the only files written in the repository. Scratch scripts and the rerun are in `<scratchpad>/mechcheck_disp2/`.
Quotations were compared by script; no source text was printed to the transcript, only match results.

**Result: nothing blocking, and twelve non-blocking findings** (eleven carried from round 1, which the fix pass did
not touch, plus one new one in text the fix pass added).

- (a) All 32 PMIDs exist, as does Calvier et al. 2017, which the record cites without an identifier. The four works
  the fix pass added (PMIDs 6747843, 2328552, 2722116, 1602383) and the two it cites connector-only (10702884,
  10497145) all resolve. Every DOI and PMCID the record pairs with a PMID is the one PubMed holds, and the Europe PMC
  index agrees.
- (b) Every quotation of a third-party source is word for word in the saved source the record names, including all
  of the fix pass's new quotations. Of the quotations of repository files, two are paraphrases inside quotation marks
  (N1, new N12) and one quotes the brief, which is saved nowhere (N4).
- (c) Every reference points where it says, apart from the locator/date/label slips below. The two elasticity tables
  and the inline numbers equal the rerun of the pass's script byte for byte.

## 1. Summary of the fix (B1-B3) as it bears on this round

The fix pass left the earlier material untouched and added sourced sentences for the three substance findings. All of
the added quotations check out:

- **B1 (the contrary flow experiment).** Section 4's new bullet for Keiding and Steiness 1984 (PMID 6747843) and the
  reworded Smallwood 1988 bullet (PMID 3379592) are word for word in the saved abstracts (`58d82a6c62bc186d.txt`,
  `3f07c4721480b6bb.txt`): quotations Q45-Q51. "9 to 14 ml/min", "13 of 14", "eight livers", "16 and 32 mL/min" are
  all in the abstracts. Smallwood's bullet says it is "from the laboratory of the Jones experiment"; Europe PMC's
  author lists share Smallwood, Mihaly and Morgan between PMID 6716274 and PMID 3379592, so the two share authors.
- **B2 (two quotations restated to what their sentences say).** Section 0 row 1 now reads "algebra" alone; section 3
  restates the PMID 36195337 sentence (Q20, Q21) as about the fitted intrinsic clearance and partition coefficient
  between the three models, and section 4 introduces the PMID 36732075 quotation (Q39, now quoted in full) as about
  the number of sub-compartments of a series-compartment model. All three match their abstracts after markup is
  normalised (subscript tags only).
- **B3 (the human search).** Section 6 reports four PubMed queries; repeated here through the PubMed connector, they
  return the counts and PMIDs the record gives (query 1 → 2328552, 1602383; queries 2, 3 → 0; query 4 → 10702884,
  10497145). The Lalonde (Q52, Q53) and Belpaire (Q79, Q80) and Gilmore (Q77) quotations match their saved abstracts.
  The Lalonde caution's arithmetic reproduces: 1.2^-0.498 = 0.913 ("about 9%") at E 0.7 and 1.2^-1.042 = 0.827
  ("about 17%") at E 0.9, D_N 0.17 (section 3's elasticities). The fix pass's own note (the progress log's "For the
  session") that the PMID 10702884 quotation rested on the connector text with no saved copy is now closable: a
  second rendering (Europe PMC core record, saved here as `<scratchpad>/mechcheck_disp2/epmc/2df6b1c3b3731b0c.txt`)
  holds "Protein binding did not differ between the groups" word for word (Q78).

## 2. Non-blocking findings

**Blocking (0).**

**Non-blocking (12).** N1-N11 are round 1's, re-verified and still standing (the fix pass changed none of the lines
they are on, except that line numbers have moved); N12 is new, in text the fix pass added or in a phrase it carried.

- **N1 (line 394). "most permissive label route" is in quotation marks, but no file has those words.** The rule's own
  words, in the docstring of `experiments/tabulate_drug_routes.py` line 146, are "most permissive route any of its
  labels names". (Round 1 N1; the phrase moved from line 321 to 394.) Fix: quote the file's words or drop the marks.
- **N2 (lines 290-291). The date for `docs/generated/drug_exposure_table.md` is the date of a rename.** The record
  says "committed 27 November 2026"; `12b05b04` on that date is a rename into `docs/generated/`. The content was
  committed 11 October 2026 (`351f2351`) and last changed 12 October 2026 (`b87313c0`). Every count the record takes
  (222, 62 carriers, 45 with E, the route-by-class cells 8/4/4, 2/1/0, 8/7/2, 3/4/2, the 6 "high past the first
  pass", 48 B:P missing, 15 above 1) matches the table. Under "A measurement carries the graph it was taken on" the
  date of the numbers is 12 October 2026.
- **N3 (line 38). "of high hepatic extraction given past the first pass" is in a file the sentence does not name.**
  The sentence names the docstring of `experiments/tabulate_drug_routes.py` and `docs/records/2026-10/drug_entry_nodes.md`;
  the quotation is word for word in the docstring of `experiments/build_drug_exposure_table.py`, lines 5-6, instead.
- **N4 (lines 57-58). The quotation of the brief cannot be checked.** The brief is saved in no file in this worktree
  or scratchpad. The finding it supports holds: at `f586855e` and at HEAD the P5 record
  (`docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md`) returns no case-insensitive hit for "dispersion",
  "narrow", "stirred" or "extraction ratio", and only its title holds "37k".
- **N5 (lines 273-274 and 384). "already beside 37k since 28 November" overstates where the Sodhi, Wang and Benet
  abstract sits.** It is in the 28 November check (its question 5) and in the note of its `docs/references.bib`
  entry. It is not in item 37k of `docs/preregistration.md` (lines 3360-3402) or in decision 9.133.
- **N6 (lines 71-72). "closed boundaries" is not in what the record cites for it.** The record cites "the form of
  item 37k as the check of 28 November 2026 verified it in Calvier et al. 2017, Eqs. 1-6". Neither the check nor its
  saved Calvier copy contains "closed" or "boundary"; the label is the pass's own, as it is in the script's docstring.
  The record's dispersion equation was not compared symbol by symbol with Calvier's LaTeX here either. The script's
  own limit check reproduces the well-stirred value (0.25) at large D_N and the parallel-tube value (0.04983) at
  small D_N, as line 76 says.
- **N7 (lines 226-231). The Jones inference has no saved computation.** The figures (R near 1.1; falls of 7.4-fold,
  4.0-fold, 1.3-fold; none well-stirred) are not in the script or `elasticities_output.txt`. They reproduce here
  **only with the record's oral exposure formula of section 2** (R = 1.105; 7.42-, 3.97-, 1.33-fold); with the
  single-pass outflow concentration f_u · C_in · F they would read R = 1.178 and 5.41-, 2.70-, 0.82-fold, so which
  quantity was used is not stated. Fix: add the computation to the script so the numbers have a saved source.
- **N8 (lines 7-8). One third-party page has no sidecar.** `consensus_search_1_2026-12-12.txt` has no `.json`
  sidecar. Every other page file (31 of 31) has one and every `sha256` matches its file when recomputed.
- **N9 (lines 449-451). The Consensus search found four works, but only two are in the works table.** The progress
  log names Berezhkovskiy 2010, Mehvar 2018, Dong and Park 2018 and Nagar 2024 as the four found; the record's
  section 8 holds Berezhkovskiy and Mehvar, not Dong and Park 2018 or Nagar 2024. (The log also attributes
  Berezhkovskiy to a PubMed search.)
- **N10 (line 358). Mehvar 2018's robots refusal is not saved.** The pages folder holds no copy of the refusal of
  the publisher's page (`journals.library.ualberta.ca`); only the progress log states it.
- **N11 (line 424, 436). Europe PMC holds DOIs that PubMed does not.** "PubMed gives no DOI" is true for PMIDs
  6716274 and 7902258; Europe PMC holds `10.1016/s0022-3565(25)21990-5` and `10.1016/s0090-9556(25)08184-x` for them.
  The fix pass added the same kind of two-index note for its new rows (6747843, 1602383), but the two original rows
  state only PubMed's absence. The two DOI strings the record gives for the new works
  (`10.1016/s0022-3565(25)21564-6`, `10.1016/s0022-3565(25)11136-1`) are exactly what Europe PMC holds, and PubMed
  holds neither (confirmed: a DOI search for each returns nothing, `get_article_metadata` returns no DOI).
- **N12 (line 408, new). "carry the range as bounds" is in quotation marks, but no file has those words.** The
  ruling the record attributes it to (`[R 3]`, item 37) reads "carried with its range as bounds"
  (`docs/preregistration.md` line 3354; `docs/records/2026-12/r_rules_37j_plasma_binding_2026-12-02.md` line 292 has
  "range as bounds" in a longer sentence). The quoted phrase is the pass's shorthand, not the ruling's words. This is
  the same kind of paraphrase-in-quotes as N1 and sits in a sentence (option **D** of section 7, echoed in question 3)
  the fix pass left as the first pass wrote it.

**Noted, not findings.**
- Line 289 quotes the table's "High extraction and a route past the first pass" with a lower-case first letter.
- Section 8 (line 447) says "Benet and Sodhi 2024 is typed a review by PubMed"; Europe PMC also types Benet 2018
  (29663413) and Hochman 2015 (25557998) as reviews. The record's statement about 2024 is true and claims nothing
  about the others; this is a completeness point, not a reference error.
- Two saved files are not cited by the record: `afc1f9860fb7efc1.txt` (PMID 38522769) and `71e7da3e657e937d.txt`
  (a Europe PMC search).
- Section 6 (lines 365-367) names three full texts (PMC7042717, PMC7289046, PMC12164722) as owed a retry after
  HTTP 500 / "no full text"; that is the record's own flag, not a mechanical defect. The progress log records the
  500s and the connector's message, consistent with the record.
- The record's abstract-truncation note for Belpaire (PMID 2722116) and Gilmore (PMID 1602383) is right: the saved
  Europe PMC abstracts end at the 250-word marker (250 and 232 words).

## 3. (a) Cited works

Each of the 32 PMIDs was resolved through the PubMed connector (`convert_article_ids`, 12 December 2026; the two new
DOI-only works also by `search_articles` and `get_article_metadata`) and confirmed against a single Europe PMC lite
search for all 32 plus Calvier 2017 (saved as `<scratchpad>/mechcheck_disp2/epmc/2ee47b34c2b3b73e.txt`, hitCount 33).
Script `scripts/ids.py` compared each row of the record's section 8:

- first author and year: every row agrees (Díaz-García differs from the record's "Diaz-Garcia" only by its accents);
- DOI: every DOI the record pairs with a PMID is the one both indexes hold, except that PubMed holds no DOI for
  6716274, 7902258, 6747843 or 1602383, as the record says; Europe PMC supplies all four (N11);
- PMCID: PMC7042717, PMC7289046, PMC11574206, PMC12164722, PMC10158499 each match the paired PMID;
- journal, volume, issue and pages agree for every row where the record gives them (e.g. Jones 1984 = J Pharmacol Exp
  Ther 229(2):522-6; Keiding 1984 = 230(2):474-7; Lalonde 1990 = Clin Pharmacol Ther 47(4):447-55).

The four works the fix pass added are all journal articles: Keiding and Steiness 1984 (6747843), Lalonde et al. 1990
(2328552), Belpaire et al. 1989 (2722116), Gilmore et al. 1992 (1602383); the two connector-only works are Bramer
et al. 1999 (10702884, Clin Pharmacokinet) and Takahashi et al. 1999 (10497145, Drug Metab Dispos). Calvier et al.
2017 resolves to PMID 27510367, PMC5315734, Clin Pharmacokinet 56(3):273-285. The erratum to 39013583 is PMID
40245582. Every file named in section 8 and the fix-pass rows holds the PMID the record assigns it (saved-page check
below).

## 4. (b) Quotations

**Method.** Script `scripts/quotes.py` extracts every double-quoted string of the record (86 in all), records its
line, and searches it in every saved page, the two new Europe PMC records and 14 repository files, at three
normalisation levels: level 1 whitespace only; level 2 also markup (`<sub>` and the like), underscores, the kind of
quotation mark and en/em dashes; level 3 also case. `scripts/diag.py` reports which single normalisation suffices
for the level-2 matches and counts the elided words. The scripts print only line, index, length and source id.

**Third-party sources: all match in the saved source the record names.**
- Whitespace alone: the bulk, including every new fix-pass quotation of Keiding (Q45-Q47), Smallwood (Q48-Q51; Q48's
  elision removes one word), Lalonde (Q52-Q53), Belpaire (Q79-Q80), Gilmore (Q77) and the Bramer sentence (Q78, in
  the second rendering fetched here). Q43 (Jones) and Q48 (Smallwood) each elide one word.
- After level-2 normalisation only: Q17 and Q55 (single vs double inner quotation marks); Q20, Q21 (PMID 36195337),
  Q36 (PMID 31398312), Q38 (PMID 39013583) and Q39 (PMID 36732075) differ only in subscript/italic markup rendered
  as plain text or an underscore. Q38's elided word is "differences", as the record says.
- Numbers (`scripts/numbers.py`): every number and term the record attributes to an abstract is in it — the D_N
  values and spreads, n = 8 and n = 21, 0.1-0.65 / 7-fold / 100-fold (Jones), E = 0.69, E 0.01-0.995, 4-24 h, and the
  fix pass's "9 to 14 ml/min", "13 of 14", "eight livers", "16 and 32", "10 young and 10 older", "6 days", "20-fold",
  "4-fold". (Lalonde's group is "older", not "elderly"; the record writes "older".)

**Repository files.** As round 1: the Benet rows, the fourth row, the section title, item 37k's words, the product
sentence, "missing and taken as 1", CLAUDE.md's rule and "37k" are each word for word in the file named. The two
paraphrases in quotation marks are N1 (line 394) and N12 (line 408); line 289 matches apart from the first letter's
case; the brief quotation (N4) is uncheckable. The pass's own phrasings in quotation marks ("under the dispersion
form the oral row reverses", "in the liver the oral row reverses", "high only") are not quotations of a source and
are correctly found nowhere.

## 5. (c) References

- **Item 37k:** `docs/preregistration.md` lines 3360-3402, registered 23 November 2026 (`a0582b97`). Its dated note
  of 7 December 2026 gives the clearing edge as enzyme → medication with sign −1 and the universal clearance node
  (`[P 15]`) as registered and not built; the record's wording matches.
- **`[R 3]`'s ladder:** item 37, ruled 3 December 2026, option (iii), "carried with its range as bounds"
  (line 3354) — see N12.
- **The 28 November check** holds Calvier Eqs. 1-6, 0.17 adopted by citation and most likely a rat-liver fit,
  0.12-0.35 as the range read, no human dispersion number, and part 2 on its library list, as the record says
  (exceptions N5, N6).
- **The P5 record** is unchanged between `f586855e` and HEAD; its section 5 is at line 142, its 12 December block at
  line 571, and `fraction_or_size`/question O6 are present (N4).
- **`drug_entry_nodes.md`** lines 242-277 hold the section (added 10 October 2026), the four Benet rows, Hochman
  Table 2 with its oral-nonhepatic cell, the "my inference" sentence and the product sentence.
- **`drug_exposure_table.md`:** every count matches; the date is N2. The cut-offs 0.3 and 0.7 and the E formula are
  in the table and its generator; the two exposure formulas' basis (intravenous clearance from Lombardo 2018) is in
  `experiments/build_drug_exposure_table.py`.
- **The script and output.** `..._elasticities.py` (standard library only; `import math`) was rerun; its output is
  byte-identical to the saved `elasticities_output.txt`. The two tables of section 3 equal the output cell for cell
  (72 of 72). The inline numbers (limit check 0.25/0.04983; finite changes 0.87/0.76/0.61/0.37; thresholds; "near
  E 0.83" = 0.831; the CLint elasticities) are in the output. The Jones figures are N7.
- **Saved pages.** 31 page files, each with a sidecar whose `sha256` matches and whose status is 200; the four
  fix-pass pages (`58d82a6c62bc186d.txt`, `a0ed7c8009eb0613.txt`, `4d505b113e796c25.txt`, `17fc29e00199f866.txt`)
  carry the PMIDs section 8 assigns them. `consensus_search_1_2026-12-12.txt` still has no sidecar (N8).
- **Internal cross-references** to sections 1-7 and options A-D point where they say; the record has sections 0-9.

Check finished, 12 December 2026. Nothing blocking.
