# Mechanical check, round 1: the R9151-ROWS record (corrections rows for MAR07634, MAR09886, MAR09873)

**Written 12 December 2026 on Opus 5.5 (`claude-opus-5-5`)**, as CLAUDE.md "Models" item (3) allows: the mechanical
part of a check after a Fable pass. Checked: `item21_9151_corrections_rows_2026-12-12.md` (the record, 401 lines), its
log `item21_9151_corrections_rows_2026-12-12.progress.md` and the rows file `item21_9151_corrections_rows_2026-12-12_rows.csv`
that the record names. Three questions only: (a) does each cited work exist, (b) is each quotation word for word in the
saved source it is cited from, or in a second rendering of it, (c) does each line, section, file or table reference
point where it says. **Whether a source supports what it is cited for was not judged**; that is the substance check,
on Fable. Nothing was edited but this report and its log, `item21_9151_corrections_rows_2026-12-12.mech.progress.md`.

**Verdict: no blocking finding.** Every PMID, DOI and PMCID resolves to the work named. Every quotation taken from a
source is in the saved copy it is cited from, and every abstract quotation is also in an independent rendering
(Europe PMC). Two quotations match only once typographic markup is set aside (point N1). Every file, hash, commit, code
symbol, section and line reference checked points where it says. Six non-blocking points follow.

## Findings

**Blocking:** none.

**Non-blocking:**

- **N1. Two quotations match only after typographic normalisation.** Kempson, Zhou and Danbolt 2014's body sentence
  ("At the molecular level, ... are not understood.", record lines 180-182, rows file row 3 `note`, log lines 82-83)
  is in the saved full text (`pubmed_connector_fulltext_PMC4006062_kempson2014.json`), which writes the ions with
  superscript markup (`Na^+^`, `Cl^-^`); the record writes `Na+` and `Cl-`. Eskandari, Willford and Anderson 2017's
  first quotation (record lines 241-243, row 2 `note`, log lines 87-88) is in both renderings once the connector
  copy's `^+^` markup and Europe PMC's space before each comma in "(SLC6A1 , SLC6A11 , ...)" are set aside; its second
  quotation (record lines 242-243) is word for word in Europe PMC and matches the connector copy only without the
  markup. No word differs. The log's step 18 ("each word for word in a saved copy") holds in this sense only.
- **N2. The connector reply quoted in section 12 was not saved.** "PMC sent no full text for PMC125871" (record lines
  391-392, log line 63) is the PubMed connector's answer and is in no saved file, so it could not be checked against a
  copy. The three HTTP 500 answers from Europe PMC (record lines 392-394) likewise left no saved record.
- **N3. Section 9, question 4, "four separate points."** The four matters it lists (the form, leucine as partner, the
  reversible arrow, a reaction with no gene) are put to the owner in the answer to No. 14, part 6
  (`answers_item21_sheet_10_to_23_2026-12-08.md` lines 437-443) as numbered points (1), (2) and (4), with leucine and
  the arrow together in (2). The matters are all there; the count of points is not.
- **N4. The log, step 3, quotes the earlier rows' ruling cell as "PROPOSED, not ruled".** The cell in
  `item21_9151_transmitter_calcium_changes_2026-12-08/proposed_rows_2026-12-08.csv` reads "PROPOSED 2026-12-08, not
  ruled". The log only; the record does not quote it.
- **N5. Pull request 1177 was not resolved here.** GitHub access to the upstream repository is not enabled for this
  session (`gh api` answered 403). The pull request is named, with its title, in the 8 December record
  `item21_9151_transmitter_calcium_changes_2026-12-08.md` line 1748, and the answer to No. 14 (line 316) cites it.
- **N6. Where the `data/raw/` paths resolve.** Every `data/raw/...` path the record and log give exists in the main
  checkout, `/home/user/perturbation-symptom-modules/data/raw/...`, and not in this worktree, which does not hold
  `data/raw/` (not in git). The record's elided paths (`.../item21_9151_transmitter_calcium_changes_2026-12-08/pages/uniprot/7edc2e0966f4bdda.txt`,
  `.../pass/pubmed_connector_fulltext_PMC4006062_kempson2014.json`) resolve under
  `data/raw/public_pages/fable_queue_2026-12-08/`, as the log spells them out.

A detail, not a finding: section 8's "status cell 1,733" counts the space on each side of the cell (as an awk field
count gives); the cell's text is 1,731 characters. The arithmetic of section 8 holds either way.

## (a) Cited works

Resolved through Europe PMC's REST service (`experiments/read_public_page.py`, one request at 15:48:42Z on 12 December
2026, saved in the scratch folder `mech_r9151_epmc/fe267259b13fa84e.txt`, sha256 `fe267259...`). Each PMID returns the
work named, and its DOI, PMCID, journal, volume, pages and year agree with section 11 of the record.

| work (record section 11) | PMID | DOI | PMCID | result |
|---|---|---|---|---|
| Gomes and Soares-da-Silva 1999, Brain Res 829:143-150 | 10350540 | 10.1016/s0006-8993(99)01387-6 | none | pass |
| Neels et al. 2008, Cancer Res 68:7183-7190 | 18757434 | 10.1158/0008-5472.CAN-08-0095 | none | pass |
| Meier et al. 2002, EMBO J 21:580-589 | 11847106 | 10.1093/emboj/21.4.580 | PMC125871 | pass |
| Simmons-Willis et al. 2002, Biochem J 367:239-246 | 12117417 | 10.1042/BJ20020841 | PMC1222880 | pass |
| Babu et al. 2003, J Biol Chem 278:43838-43845 | 12930836 | 10.1074/jbc.M305221200 | none | pass |
| Yamamoto and Newsholme 2000, Brain Res Bull 52:35-38 | 10779700 | 10.1016/s0361-9230(99)00276-2 | none | pass |
| Rasola et al. 1995, FEBS Lett 373:229-233 | 7589472 | 10.1016/0014-5793(95)01052-g | none (as the record says) | pass |
| Matskevitch et al. 1999, J Biol Chem 274:16709-16716 | 10358010 | 10.1074/jbc.274.24.16709 | none | pass |
| Kempson, Zhou and Danbolt 2014, Front Physiol 5:159 | 24795654 | 10.3389/fphys.2014.00159 | PMC4006062 | pass |
| Eskandari, Willford and Anderson 2017, Adv Neurobiol 16:85-116 | 28828607 | 10.1007/978-3-319-55769-4_5 | none | pass (indexed as a review) |
| Willford, Anderson, Spencer and Eskandari 2015, J Membr Biol 248:795-810 | 25824654 | 10.1007/s00232-015-9797-6 | none | pass |
| Gadea and López-Colomé 2001, J Neurosci Res 63:461-468 | 11241581 | 10.1002/jnr.1040 | none | pass |
| the three further PMIDs inside the quoted UniProt sentence | 11557028, 12225859, 17896864 | - | - | each resolves |

Other identifiers:

| identifier | checked against | result |
|---|---|---|
| UniProt Q01650 (SLC7A5) v233, P48065 (SLC6A12) v197, Q05940 (SLC18A2) v213, P54219 (SLC18A1) v203 | the saved TSVs, field "Entry version" | pass |
| UniProt P27799, "the dog protein" | `rest.uniprot.org` through `read_public_page.py`, 15:58:00Z (scratch `mech_r9151_uniprot/`) | pass: Canis lupus familiaris, SLC6A12 |
| RHEA:70731 and :70732 (GABA line), RHEA:71175 (betaine line); ECO:0000269\|PubMed:7589472; ECO:0000250\|UniProtKB:P27799 | P48065's catalytic-activity field in the saved TSV, block by block | pass: each in its own line's block; :70732 follows the PhysiologicalDirection token, as row 2's `source_2` cites it |
| Reactome R-HSA-352029 | held export `R-HSA-112316.sbml` | pass: `reaction_352029`, `reversible="false"`, ligands 1, Cl- 2, Na+ 3 from the extracellular region to the cytosol, modifier SLC6A12, cites PubMed 10358010 and 7589472 only |
| Human-GEM v2.1.1 | `PINNED_HUMAN_GEM_SHA256` on `humangem-v211-ready` | pass: all five held files equal |
| Human-GEM pull request 1177 | GitHub (not reachable) | not resolved (N5) |

## (b) Quotations

Compared by `quote_check.py` and `loose2_check.py` (scratch folder `mech_r9151_tools/`): whitespace normalised (strict),
then, for what strict missed, superscript markup, a space before a comma and the minus sign's code point set aside
(loose). The scripts print places and source labels, not source text. 144 quoted strings were extracted from the
record, the log and the rows file; the ones that are not quotations of a source (the placeholder "DD December 2026",
the proposed name at line 339, single words such as "equation", "inward", "name", "human") are left out below.

Source labels: *conn* the pass's saved PubMed-connector copies (`R9151-ROWS_pages/`); *EPMC* the Europe PMC rendering
above; *UniProt* the saved TSVs `7c25bffaffd62ca4.txt` and `7edc2e0966f4bdda.txt`; *Kempson* the saved full text;
*Reactome* the held export; *answers* `answers_item21_sheet_10_to_23_2026-12-08.md`; *round 3* its `check_round3.md`.

| place in the record | quoted from | in the cited copy | second rendering | result |
|---|---|---|---|---|
| line 17 | the owner, as row 9.151 quotes them | row 9.151; also the owner question sheet, lines 3719-3720 | - | pass |
| line 55 | the reader's refusal message | branch `human_gem_corrections.py` line 340 | - | pass |
| lines 92-95 (three) | Gomes 1999 | conn | EPMC | pass |
| lines 97-98 | Neels 2008 | conn | EPMC | pass |
| lines 101-103 (two) | Meier 2002 | conn | EPMC | pass |
| lines 105-106 | Simmons-Willis 2002 | conn | EPMC | pass |
| lines 109-111 | UniProt Q01650 | UniProt `7c25...` | - | pass |
| lines 122-125 (two) | Babu 2003 | conn | EPMC | pass |
| lines 130-133 (three) | Yamamoto 2000 | conn | EPMC | pass |
| line 135 | CLAUDE.md | CLAUDE.md | - | pass |
| lines 157-159 | Rasola 1995 | conn | EPMC | pass |
| lines 163-167 (four) | Matskevitch 1999 | conn | EPMC | pass |
| lines 169-172 (GABA line, betaine line, PhysiologicalDirection, ECO) | UniProt P48065 | UniProt `7edc...` | - | pass |
| lines 174-176 (`reversible`, "ligands of ...", the note) | Reactome 352029 | Reactome | - | pass |
| line 180 | Kempson 2014, abstract | Kempson | EPMC | pass |
| lines 180-182 | Kempson 2014, body | Kempson | none held | pass, loose (N1) |
| line 234 | the answer to No. 15 | answers | - | pass |
| lines 235-236 | the search query | equals the saved search's first query, with its four PMIDs in order | - | pass |
| lines 241-243 (first) | Eskandari 2017 | conn, loose | EPMC, loose | pass, loose (N1) |
| lines 242-243 (second) | Eskandari 2017 | conn, loose | EPMC, strict | pass |
| lines 245-246 (two) | Willford 2015 | conn | EPMC | pass |
| line 252 | the answer to No. 15 | answers | - | pass |
| line 256 | CLAUDE.md | CLAUDE.md | - | pass |
| lines 265, 284 | Reactome, GAT1-3 reaction | Reactome | - | pass |
| line 274 | the answer to No. 14 | answers | - | pass |
| line 275 | Simmons-Willis 2002 | conn (`..._12117417_further_sentence.json`) | EPMC | pass |
| lines 303, 305, 312-313, 320, 324 | row 9.151 | row 9.151 | - | pass |
| line 310 (the proposed status cell) | row 9.151 after the three replacements | equal, character for character | - | pass |
| lines 337, 340 | Human-GEM names | pinned yml | - | pass |
| lines 342, 350 | row 9.151; CLAUDE.md "Pushing" | each | - | pass |
| line 352 | the branch docstring | branch `human_gem_corrections.py` line 69 | - | pass |
| lines 383, 386 | answers ("Sources and licences"); round 3 ("not checked here") | each | - | pass |
| lines 391-392 | the connector's reply | not saved | - | not checkable (N2) |

The rows file: 40 quoted strings in the three rows, every one in the cited copy. 38 match strictly, the count the
log's step 18 gives. Two match only after loose normalisation: row 2 `note` (Eskandari 2017) and row 3 `note` (Kempson 2014, body), both N1. Every abstract
quotation in the rows is also in Europe PMC. The ruling cells' quotation of the owner is in row 9.151 and in the owner
question sheet.

The log: its quotations match their sources. The elided ones (UniProt lines 47 and 49-50, Gomes lines 60-61, row
9.151 line 75) match piece by piece. "PMC sent no full text" (line 63) is N2, and "PROPOSED, not ruled" (line 21) is N4.

## (c) References

| reference | checked | result |
|---|---|---|
| `humangem-v211-ready` at commit `68ef14da` | `git log` | pass: the branch tip is 68ef14dad21b |
| the table's nine columns and 54 rows; no row for the three reactions | `git show` of the branch's table | pass |
| `parse_corrections`, `_correct_sbml_reaction`, `_correct_cobra_reaction`, `corrections_without_their_row`; `cobra_0_bound`, `cobra_default_lb`; "either ... not both" | branch module, lines 315, 575, 728, 831, 211, 137-138 | pass |
| `tests/test_human_gem_identifier_guards.py::test_the_corrected_reactions_are_what_the_rulings_say` | branch, line 510 | pass |
| no code on the branch names the seven MAR ids | `git grep` over `*.py`, `*.csv`, `*.json` | pass: empty |
| `Human-GEM.yml` daee00ca...a904, `metabolites.tsv` 0b7509a3...1a96, main checkout's yml another hash (3b944902...) | sha256 | pass |
| the second copy in `.claude/worktrees/agent-aaffac2c214589bc6/` (log step 4) | sha256 of the yml | pass |
| section 2's table: four equations, bounds, gene rules, rxnFrom, names | the pinned yml, parsed | pass |
| MAM01107e only in MAR07634 and MAR09094; BiGG ids; Ensembl ids to SLC6A12, SLC7A5, SLC3A2 | yml, `metabolites.tsv`, `genes.tsv` | pass |
| MAR09613: GABA with 2 Na+ : 1 Cl-, SLC6A1, SLC6A11 or SLC6A13, one-way inward, named "(cytosol to extracellular)" | yml, `genes.tsv` | pass |
| section 5's dry-run table | `dry_run.py` and `dry_run_cobra.py` re-run read-only from the pass's folder, with the module and table byte-equal to the branch (cobra 0.32.1) | pass: every line reproduced, including 12,749 reactions (12,748 in the yml plus the branch's one added reaction) |
| saved pages: three connector files 79bb8396...eda3, bf3da82f...923c, b7ee7c64...; UniProt 7c25bffa...2611, 7edc2e09...6fbf; Kempson ebce2232...d0da; Reactome 9f6c17cf...b66e, fetched 2026-12-04T21:04:13Z | sha256; the pin record `R-HSA-112316.sbml.pin.json` | pass |
| row 9.151: 18,992 characters, 8 under `LINE_LENGTH_CEILING = 19_000` | `docs/open_decisions.md` line 261; `tests/test_decision_log_integrity.py` line 28 | pass |
| section 8: each fragment once; 18,992 characters after the replacements with a 16-character date | computed | pass |
| the answers to Nos. 14 to 17: No. 14 part 3 and part 6; MAR09094 (line 355); No. 15's arithmetic (lines 473-475, 12^3 x 12^2 x 12, about three million), Rasola's full text (line 493), part 6 point (2), the brain flag and item 37b (lines 502-506); No. 16's "inference" (line 527); No. 17's GAT1-3 beside MAR09613 and MAR04691 (lines 585-587) | the answers file | pass, except the count in section 9 question 4 (N3) |
| check round 3: minor points 1 (Babu) and 2 (Yamamoto); its remark on Gomes's own Km (line 70); Babu's licence "not checked here" | `check_round3.md` | pass |
| `answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib` holds Gomes, Neels, Yamamoto, Meier, Simmons-Willis | the bib file | pass; Babu, Eskandari and Willford are in no bib file and not in `docs/references.bib`, as section 11 says |
| `proposed_rows_2026-12-08.csv`: MAR09886 in the 3:1 form, option R9 (iii); MAR03848's row | the CSV | pass |
| `final.json` lines 80-135 (log step 3) | `scratchpad/record_answers_1208/final.json`, line 103 | pass |
| `docs/records/2026-12/owner_question_sheet_2026-12-08.md`, sheet Nos. 14 to 17 (rows' `ruling` cells) | the sheet | pass |
| internal sections: 1, 2, 5, 6.1, 9 question 1, 10 point 3, 12 | the record | pass |
| record line 117: VMAT rows name serotonin, dopamine, histamine and noradrenaline, no 5-HTP; Q01650 names tryptophan and leucine, no 5-HTP, all exchanges | the saved TSVs | pass: the four names are read across the two rows together (Q05940 has the first three, P54219 serotonin, dopamine and noradrenaline) |
| section 6.2: Gomes's two Km values (102, 118) and clones; Meier's abstract names no species; Simmons-Willis's does | conn and EPMC | pass |
| record line 400: the word the owner asked not to be used | the record, the rows and the log | pass: absent |

## Not done here

- No source was judged for whether it supports what it is cited for; the licence of no work was read; no request the
  pass owes (Meier 2002 in full) was made again.
- The PubMed connector was not called. Europe PMC served as the index for (a) and as the second rendering for (b), so
  that no abstract text passed through the transcript.
