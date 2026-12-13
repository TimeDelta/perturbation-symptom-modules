# Recheck of `item21_9151_transmitter_calcium_changes_2026-12-08.md` after its fix (pass P2, decision 9.151 step (3))

## Round 1, 8 December 2026

Run on Fable 5.2 (`claude-fable-5-2`), with no fallback. It checks the record as the fix pass left it (section 19 and
every passage that section names), the two drafted rows and the NEU1 row the fix changed in
`proposed_rows_2026-12-08.csv`, the new `reaches_graph_table.py` and its output, and the licence pages the fix saved.
Nothing but this report and its progress log (`...recheck.progress.md`, beside it) was written. Scratch scripts and
the rerun outputs are in
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P2_recheck_work/`.

**Verdict: sound.** Each of the check's five blocking findings is resolved, and resolved correctly against the
saved source or the model files. The text the fix added holds: every new quotation is verbatim in its saved copy,
every new identifier and count reproduces, and the record still rules nothing. Twelve minor points remain
(section 3); none changes an option or a drafted value.

**Graph the numbers are from.** As in the record: the two releases' model files (v2.0.1, the pin; v2.1.1, the held
copy of 4 December 2026, both read from the main checkout's `data/raw/`, which the worktree does not carry). No graph
on v2.1.1 exists and none was built here. The decision log read is `origin/main` at `5a6cd996`.

**How the changed passages were found.** The record is untracked and no pre-fix copy of it was kept, so the changed
passages were taken from the fix pass's own replacement scripts (`P2_fix_work/apply_edits.py`, 38 replacements;
`apply_edits2.py`, 7 and section 19): each new string is in the record and each old string is gone, except four
that the second script rewrote again. The CSV was compared with `P2_fix_work/proposed_rows_before_fix.csv`: six
cells differ, in the rows for MAR10103, MAR10101 and MAR00826, as the fix says.

### 1. The five blocking findings

| finding | what the record now says | checked against | result |
|---|---|---|---|
| A. ABCC2 and ABCC3 (15.4, R29/R30, two rows) | ABCC3 is given taurocholate, glycocholate and two sulfated taurine conjugates; ABCC2 sulfated bile salts; ABCB11 cholate and taurine and glycine conjugates; hyocholate and taurohyocholate are named for none; option (ii) rests on substrate class; R29 (iii) added | `pages/uniprot/ddfa00f336014698.txt`, rows O95342 (v216), O15438 (v220), Q92887 (v229), read whole | Resolved. All five quotations are verbatim; "hyochol" occurs in none of the three rows; the two rows' `source_2` and note cells say the same and the proposed value is unchanged. See minor 1. |
| B. MAR06815's twin (17.3, R112) | MAR12023 is reversible in both releases, GSTM2 only; 19 genes lost, no direction lost; its product species changed MAM03270 to MAM01136 | `show_reactions.py` rerun on both model directories; both `Human-GEM.yml` | Resolved. Bounds -1000/1000 in each, gene ENSG00000213366, species names as given. |
| C. SPCA's ratio (14.3, 5.2, 8, 19.3) | UniProt's line is withdrawn as a source; the ratio rests on two curated models and one structural paper, no transport measurement | `pages/uniprot/7edc2e0966f4bdda.txt`: O14983, P16615, Q93084, P98194 and O75185 all carry "Ca(2+)(in) + ATP + H2O = Ca(2+)(out) + ADP + phosphate + H(+)", RHEA:18105 | Resolved, and consistently in all three sections. |
| D. Licences (section 1, 9, 11, 14.4, 19.4) | UniProt quoted from the provider's 2021 paper; Reactome named unverified with four routes and the owner's address | the saved full texts and searches (below) | Resolved in the way CLAUDE.md asks. |
| E. Question L1 (2.2, 9, 12, 19.5) | option (b) adds five changed reactions, MAR06793, MAR07634, MAR08441, MAR11142, MAR11188; no new removal or addition; (c) named for the quinones, uncounted | the fix's `check_E.py` rerun with the pass's `read_model` | Resolved. Same eight ids; MAR06813 and MAR06877 hold none of the five names; MAR11142 and MAR11188 each lose one H+ and nothing else. |

**Licence D in detail.**

- *UniProt.* `pages/europepmc_fulltext/3197af7d4dc69ffd.txt` (SHA-256 matches its name; article ids PMID 33237286,
  PMC7778908; title "UniProt: the universal protein knowledgebase in 2021") holds, in abstract and body, "UniProt
  resources are available under a CC-BY (4.0) license via the web at https://www.uniprot.org/." as quoted. According
  to PubMed (connector, read 8 December 2026), the record is Nucleic Acids Res 49(D1):D480-D489, a journal article,
  and its abstract ends with that sentence ([DOI](https://doi.org/10.1093/nar/gkaa1100)). The 2025 paper
  (`218edb5235bda38f.txt`, PMID 39552041, PMC11701636) has no sentence on the data's licence, as the record says.
- *Reactome.* The five saved full texts carry the article ids the record gives (PMC10767911, PMC8689983,
  PMC7145712, PMC5753187, PMC4702931) and read as quoted: "Reactome is open-source and open-access." (2024, 2022),
  "Reactome is open-source." (2020), the icon library "distributed under the terms of the CC-BY license" (2018),
  nothing (2016). None names a licence for the pathway data. The held export's header reads as quoted and no export
  holds a licence statement. The saved GitHub search answer lists 11 repositories, 7 Apache-2.0, none a data licence.
  `origin/main` holds no Reactome licence sentence anywhere (`docs/data_sources.md` row 69 says "CC0" by name;
  `docs/records/2026-11/endosomal_nhe_literature_2026-11-07.md` says of it "neither was read on its licence page").
  So "unverified, routes tried, address for the owner" is the right state, and the routes CLAUDE.md names (file
  header, source repository, the provider's paper) were all tried.
- *Still transient.* `https://rest.uniprot.org/help/license` answered HTTP 500 to this recheck at 06:48:41 and
  06:50:25 UTC (nine such answers on 8 December 2026 in all). It stays outstanding on the same host.

### 2. The other new text

- **Minor findings of the check, as corrected.** 16.3's heading (12) and section 16's count (35 + 15 = 50); 16.4's
  option (iii) withdrawn; 17.6's CYP4F2 line (P78329, v214) and 17.4's NEU1 line (Q99519, v235), both verbatim in
  `pages/uniprot/7a574b6d174e79d4.txt`; 13.10's SLC13A3 quotation (Q8WWT9) verbatim with its PubMed tag; 16.1's
  reaction-by-reaction changes and 17.1's MAR01611 (CYP27A1 in v2.0.1, no gene in v2.1.1), each as
  `show_reactions.py` prints them; the corrections table's nine kinds, as `origin/main` holds them, none removing a
  reaction; the `reactome_import.py` comment at line 189.
- **The fix's own finding on NEU1 is right.** The saved NEU1 row holds no CTSA, GLB1, GALNS, cathepsin or
  galactosidase string in any field, so the complex's membership has no source read; 17.4 and the MAR00826 row now
  say so.
- **`reaches_graph_table.py`.** Its rule is the one `reactome_import.py` codes on `origin/main` (lines 667 to 679).
  Rerun in scratch, its output is byte-identical to `reaches_graph_155.tsv`: 257 rows (155 removals, 102 twins);
  in group 3 only MAR00087 and its twin MAR07736 are deleted and none holds an ion; in groups 1 and 2, seven and
  one removals are deleted. Section 19.11 and the sentences added to sections 16 and 17 say that, and say it is a
  reading of code on model files, not a count on a graph.
- **Counts.** `list_changes.py` rerun: `removed.tsv`, `changed.tsv`, `added.tsv` and `counts.txt` byte-identical.
- **UniProt statements of absence (19.12's caveat).** The fix did not re-read them all, so this recheck searched
  every field of the saved rows: Q05940 and P54219 (no 5-HTP, no metanephrine), Q9NR77 (no glycine), Q16773 (no
  methionine keto acid), Q8WWT9 (no 2-hydroxyglutarate), Q9Y2Z9, Q6ZWL3 and P05181 (no vitamin D substrate or
  sterol), P30838 (no bile-acid aldehyde), P51589 (no retinoate), P28161 (no aminochrome), Q08477, P98187, Q9HBI6
  and Q6NT55 (no tocopherol), P53985 (no acetone). All hold. No quotation of a saved UniProt row still drops an
  evidence tag inside its quotation marks.
- **Peer review.** The seven papers the fix cites (two of UniProt, five of Reactome) are Nucleic Acids Research articles; no preprint is cited.
- **Rulings and brief.** The record still rules nothing: L1 (c) and R29 (iii) are put as options, the weakened basis
  of M2 is flagged for the owner, and whether Reactome's use may stand on row 69 is left to the owner or the
  session. "yes. All 155" and "I don't mean have two nodes in the graph. I meant have one node based on the two
  sources obviously." are as `questions1207/owner_answers_1208.md` (D5, D3) holds them and are not on `origin/main`,
  as the record says; "c13 after" is as `draft_partC_answers_1207.md` holds it; "hold out" as D4; the MAR03138
  ruling ("yes"; "option c with a flag for sourcing it separately (option b) eventually") is in row 9.151 on
  `origin/main`. Every part of the brief's "What to return" is still present; MAR11142 and MAR11188 have no
  section, which the record says, and they fall under the brief only if the owner answers L1 with (b).

### 3. Minor points (none blocking)

1. **15.4 and the rows for MAR10103 and MAR10101 leave out UniProt's evidence level for ABCC3.** In the saved row
   O15438 the sentence quoted ends "to avoid liver damage (By similarity)", and all four bile-salt activity lines
   carry `ECO:0000250|UniProtKB:O88563` (inferred from the rat protein). ABCC2's line and ABCB11's lines are
   `ECO:0000269` (experimental). Option (ii)'s class argument keeps ABCC3 and drops ABCC2, so the owner should see
   that ABCC3's unsulfated taurine conjugates are by similarity. ABCB11 also has a taurolithocholate 3-sulfate
   line, which 15.4's summary of ABCB11 omits.
2. **Section 19 counts "eleven minor findings" and numbers them 1 to 10; the check report beside it lists 14.** All
   14 are in fact handled, but "minor finding 9" is used in 19.4 for the check's 13 and in section 11 for its 12,
   and 19.11's "minor 10" is the check's 14.
3. **16.1's corrected sentence lists six surviving mitochondrial reactions and MAR08006**, then describes MAR02143
   and MAR02145, which the list no longer names (the replacement dropped them).
4. **Stale pointer.** Section 12 and 17.10 say the MAR03138 ruling is in row 9.151 "on the branch
   `records-partD-1207`". `origin/main` at `5a6cd996` now holds that row's Part D addition.
5. **5.2's table gives MAR20214's cross-reference as RHEA:18105.** `reactions.tsv` gives `rxnRheaID` RHEA:18106 and
   master RHEA:18105 (the brief says 18106). MAR20215 has an empty `rxnRheaID` and master RHEA:29671.
6. **No bibliography entry is drafted for UniProt Consortium 2021**, though the UniProt licence now rests on it and
   `docs/references.bib` on `origin/main` does not hold it. (It does hold the Reactome 2024 paper, PMID 37941124.)
7. **19.4: "returned none"** for the Europe PMC search naming CC0. The saved answer holds ten hits; none is
   Reactome's own paper, which is what the fix's log says.
8. **2.3 says each v2.1.1 twin of the eight vesicular removals is deleted by the build.** MAR00052's twin MAR07634
   has no gene in v2.1.1 and is kept, as finding F1 and `reaches_graph_155.tsv` say.
9. **Section 12 and 16.7 say MAR01518 and MAR08922 "are in the neuronal graph on the pin".** That is a reading of
   the deletion rule's code, not a look at a built neuronal graph; it wants the caveat F4 was given.
10. **The 403 from `api.github.com/repos/reactome/reactome.github.io/readme`** was taken as a refusal and has no
    saved answer; the reader's own record of it would say whether it was a rate limit.
11. **Carried over, unchanged:** 16 of 29 bibliography drafts are DRAFT; the Rhea and cell.com refusals have no
    saved answer; Rasola 1995, Wang 2016, Yang 2022 end to end, the four hyocholate papers and pull request 1177's
    diff are unread; SPCA's ratio has no transport measurement.
12. **Reactome's licence is unverified.** This is the record's stated position and not a defect of it, but the
    merged calcium-store steps and finding F4 rest on Reactome, so the owner's read of `https://reactome.org/license`
    is owed before those are filed as relied on.

### 4. Requests

- Unanswered permission requests: none (none was made).
- Transient and outstanding: `https://rest.uniprot.org/help/license`, HTTP 500 at 06:48:41 and 06:50:25 UTC.
- Refused: none met by this recheck.
- Text addressed to an AI assistant: none on a web page. The PubMed connector's result carries a notice to the
  assistant asking for attribution and DOI links; it is reported here and the DOI is given above.
