# Item B (decision 9.97's cyclase edges): independent check of the questions prepared for the owner

(Added on committing, 7 December 2026: written in scratch as `B.verify.md`, the check of `B.md`, which is
`cyclase_edges_9_97_questions_2026-12-07.md` beside this file; its log `B.verify.progress.md` is
`cyclase_edges_9_97_questions_check_2026-12-07.progress.md`, and `Bv/pages/` is in the folder
`cyclase_edges_9_97_questions_2026-12-07/` beside this file. The other files under `Bv/` were working copies of
repository files and are not committed.)

7 December 2026. Model: Fable 5.2 (`claude-fable-5-2`) throughout; no fallback notice seen. Read-only on the
repository (worktree `land-1204`, `origin/main` at `cbdc395a`; branch `worktree-agent-ad1bb3625b6b60fc4` at `d15faa79`,
merge base `5461e1da`). Nothing edited, committed or pushed. Progress log beside this file (`B.verify.progress.md`);
working copies and one saved page under `Bv/`.

The work checked: `B.md` in this folder (and the structured copy given in the brief).

## Verdict

The work holds. All 14 questions are still open on `origin/main`; every quotation checked is in the place named (two
cosmetic exceptions below); the counts, line numbers and build effects are right. Six corrections are wanted before it
goes to the owner, and four questions it misses are listed in section 3. None of the corrections reverses a
recommendation.

## 1. What was checked and holds

- **Row 9.97** (`docs/open_decisions.md` line 217 on `origin/main`) read in full: 14,625 characters, identical on the
  branch (the two files differ elsewhere, the row does not). It carries no addition after 8 November 2026 except its
  status cell's "Added 4 November 2026" line. The quotations taken from it hold: "12 of the 18 tested Gi/o edges
  supported, a sample the literature chose, so biased"; "2 yes because most isomers tested were supported"; "Option c";
  "Contradicted"; "Why not change the edge to stimulate instead?"; "fourth option accepted"; "transfected and
  reconstituted cases are too weak of evidence to stand alone"; "driven by Gi/o-derived G beta gamma"; the status cell.
- **B1 to B5 are unanswered on main.** `git grep` on `origin/main`: "12 of 21" and "12 of 25" occur only in
  `docs/drafts/owed_rechecks_for_the_owner_2026-11-28.md` and
  `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md`. No commit since 28 November records a ruling on
  ADCY9, ADCY8, Steiner 2006 or the 12-of-18 figure; `CLAUDE.md`, `docs/preregistration.md`, `docs/status.md` and the
  other drafts (27 November, 5 and 6 December) hold none.
- **Draft line ranges**: 555-565 (R2), 573-584 (R3), 586-587, 598-607 (the questions), 861-872, 874-878, 881-886,
  890-901, 1107-1109, 1126-1128, 1140-1142 all hold the text B.md quotes from them.
- **Record** (778 lines on main): the first addition of 28 November (lines 678-719) and the second (721-778) hold every
  sentence quoted, including "Nothing is changed in the table above; these are proposals for the owner", the ADCY9
  bullet, "12 of 21 are supported (9.97 states 12 of 18, which the tables above give); 12 of 25 if four ADCY8 edges
  are counted once Steiner 2006 is read in full", "Edges: no reassignment is proposed" and "What would close it".
  Line 454 reads "The graph holds exactly one βγ edge into a cyclase". The G beta gamma tables (193-270, 452-492) hold
  Table 3's rows, the p. 112 and p. 111 quotations and "leave unsourced / mark".
- **Bibliography notes**: `baldwin2019insights` and `steiner2006adenylyl` read; the quotations match the notes. No entry
  exists for Bayewitch 1998, Federman 1992, Tang and Gilman 1991, Beaulieu and Gainetdinov 2011 or Diel 2006.
- **Branch log** (201 lines): lines 139-142, 143-144, 145-146, 147-148, 149, step 6 (86-88) and step 11 (130-135) hold
  the text quoted. The five commit messages were read.
- **Branch code and tables**: `UNSOURCED_CYCLASE_EDGE_PRECISION = 12 / 18`, used by one test; no `g_protein_cyclase`
  row in `configs/edge_prior_tiers.csv`; the tier notes quoted (0.9/1.0, 0.7/0.5, 0.3 "Below one half, so a hard gate
  starts closed and the data pays to open it", 0.5) hold; `curated_edge_labels` drops every edge carrying a status;
  the status table counts 23/6/1/1/32 and a test pins them; `build_edge_evidence.py` holds "The graph files themselves
  are not touched, so no graph hash moves"; `--edge-prior-strength` defaults to 0.0. The table's 63 statuses match the
  record's counts table row for row (checked by script), and the sources of the eight contradicted, unresolved and
  weakly sourced rows match the record's tables.
- **Counts under the options**: 23/9/1/1/29 and 12 of 21 (B1 a); 23/13/1/1/25 and 12 of 25 (B1 a with B3 a). Right.
- **Measured again on the pinned OmniPath download** (`data/raw/omnipath/omnipath_interactions.tsv`, 23 November 2026;
  a download, not a built graph): 63 G alpha to cyclase pairs, 36 with no reference in any row and 27 with one; the
  eight G beta gamma rows giving ten edges, GNB1_GNG2>ADCY5 and >ADCY6 citing SIGNOR:9707174, GNB5>ADCY5 citing
  SIGNOR:21303898 with both flags set, GNB2>ADCY2 citing CA1:1312225 and CA1:1962211. As B.md says.
- **The v0.4 release graph** (6 October 2026; history, not the current graph) holds the same ten G beta gamma to cyclase
  edges (read today from `data/releases/v0.4/graph_full/edges.parquet`).
- **The four abstracts** (according to PubMed, connector `get_article_metadata`, read today; reply not saved as a file):
  Bayewitch et al. 1998 (https://doi.org/10.1096/fasebj.12.11.1019), Federman et al. 1992
  (https://doi.org/10.1038/356159a0), Tang and Gilman 1991 (https://doi.org/10.1126/science.1962211), Beaulieu and
  Gainetdinov 2011 (https://doi.org/10.1124/pr.110.002642). Every sentence B.md quotes is in them word for word. The
  Bayewitch abstract was confirmed on a second source, Europe PMC's record, read with
  `experiments/read_public_page.py` (saved `Bv/pages/521782b82dc407e3.txt`, SHA-256 521782b8...7c0f,
  2026-12-07T02:12:45Z): identical.
- **B4's recheck**: PubMed's id converter returns no PMC id for PMID 15925485; Europe PMC's `fullTextXML` for PMC1134799
  answered HTTP 500 again at 2026-12-07T02:15:53Z (transient by the reader, not read).
- **Study sheet** (`docs/study_sheet.md` on main): lines 162, 317 and 416 read as quoted; one registry entry declares
  9.97 (passage `mtp7zsmsxgy.13026`).
- **Landing facts**: 188 commits on main since the merge base; the seven files named are exactly those changed on both
  sides. Row 9.80 is ruled ("9.80 yes with those exceptions", 7 December 2026), so the finding that 9.97's status cell
  is behind holds.
- **Recommendations**: B1 and B3 are quoted from the Fable record's additions of 28 November, exactly. B2, B4, B5,
  B7, B9 to B14 carry none or say what would settle them. B6 and B8 are the pass's own (see corrections 2 and 3).

## 2. Corrections

1. **B6, how the new relation is described.** B.md puts "stimulates only when Gs is also active" in quotation marks
   as if it were the branch's wording. It is not in the branch (`git grep` finds nothing), and it is not what is
   built. The branch's own comment (`build_physiology_graph.py`): the edge "becomes
   g_beta_gamma_conditionally_stimulates_effector, with sign +1 and one learned gain per channel; it is not a
   conjunction relation in either encoder". Under the ruled option C the condition is represented only by that
   separately learned gain (row 9.97: "a relation type of their own whose existing per-channel relation gain learns the
   weight from the data"). So option (b)'s effect should read: GNB2>ADCY2 would share the `activates` gain instead of
   the new relation's gain. The recommendation's reason "under (b) the edge would say G beta gamma stimulates AC2
   unconditionally, which those papers contradict" overstates the difference, since under (a) the edge is also a plain
   positive edge. The better ground for (a) is the row's own wording, which is plural and by class: "only G beta
   gamma's conditional stimulation of AC2, AC4, AC5 and AC6 ... is a conjunction to weight by resting Gs" and "the
   conditional G beta gamma stimulations a relation type of their own".
2. **B8, the recommendation's label.** "The quoted evidence settles it" for the three edges is the pass's own
   inference of 7 December, not a Fable record's recommendation, and should say so. It is well supported, and two
   supports B.md omits are stronger than the ones it gives: row 9.97's ruling text itself says the change is "as
   purified proteins show for AC5 and AC6 (p. 112)", and the Fable record's option-4 table already lists "Gβγ ->
   ADCY5 | +" and "Gβγ -> ADCY6 | +" as conditional (record lines 479-482). Its weak point stays as B.md states it:
   which 1998 paper Dessauer 2017 cites as "Bayewitch et al., 1998" was not confirmed (the owner's PDF is not on this
   disk; `docs/label_source_review.md` line 4522 holds only the in-text citation), and the Bayewitch abstract has no
   bibliography entry. One option is missing: keep the four as `inhibits` and give them a status (for example
   contradicted) in the evidence family, which ties B8 to B9.
3. **B1, the system.** The question says the paper tested the three "with purified proteins". The bibliography note
   gives the system as "Sf9 membranes expressing human AC9 with purified G alpha subunits, and COS-7 cells". The
   headline phrase is the record's ("a stated negative with purified proteins"), but the question to the owner should
   say purified G alpha subunits on membranes of Sf9 cells expressing AC9, which is the same kind of system as the
   negatives behind the six edges already labelled.
4. **B2, one combination missing.** The figures given are 12/18, 12/21 and 12/25. If B1 is answered (b) and B3 (a) the
   figure is 12 of 22 (counts 23/10/1/1/28). Unlikely, but the options are otherwise complete.
5. **Words of CLAUDE.md or of a row given as the owner's.** B11's "owner_words" is CLAUDE.md's prose ("A change to what
   a diagram, passage or page says still goes in as a suggestion or waits for the owner"); the owner's words behind
   that rule are "feel free to just fix things like text running over a box in the future" and "yes, all docs and
   artifacts". B7's "a low prior" (8 November 2026) is the row's wording of the option; the owner's word was
   "Contradicted". Both should be marked as the rule's or the row's wording.
6. **Small points.** (a) B.md says the Europe PMC failures are under `B_pages/`; that folder holds only the abstracts
   file, and the two HTTP 500 answers are recorded in `B.md.progress.md` lines 20 and 27. (b) The finding that the
   record's "exactly one βγ edge" is wrong is shown on the v0.4 release graph and on the 23 November download; the v5
   build of 21 October 2026 that the record and row 9.97 describe is not on disk, so it is not shown on that graph.
   (c) The draft's nested quotation marks are changed in two places (the draft has "because most isomers tested were
   supported" in double marks); no word differs. (d) B3 cites row 9.99's gene-resolution standard; that is the
   pass's analogy from a rule about receptor coupling rows, and the recommendation itself rests on the record.

## 3. Questions on this branch that the work misses

- **M1. `docs/nonlinearity_inventory.md` case 9 contradicts what the branch builds.** Line 31 on main: "**The owner
  chose a conjunction relation** (2 November 2026, decision 9.97). The linear encoder has none, and 9.81 ruled against
  a minimum over the signed field, so the device is an open design question; a plain positive edge is ruled out as
  misstating it". The 8 November ruling ("fourth option accepted"; "Option c") and this branch build a plain positive
  edge with its own gain. A correction was drafted for the owner on 27 November and never applied
  (`docs/drafts/living_document_reviews_owner_drafts_2026-11-27.md` lines 126-129: case 9's status, section 7's
  bullet, section 8's note, ending "whether question 2 is again only about complexes is the owner's reading"). The one
  study-sheet passage that declares 9.97 (`mtp7zsmsxgy.13026`) also declares that file. Question for the owner:
  approve the drafted case 9 wording so the living document agrees with the build, at the landing.
- **M2. Is the sign sweep of 9.86 still rerun after the rebuild?** B.md files this under "other findings" as "not
  stated in either row". It is a question: the order accepted on 25 October 2026 was edges, rebuild and sweep, "then
  decide 9.80", and 9.80 was ruled on 7 December before the sweep. Row 9.97's status cell needs the answer to be
  corrected truthfully.
- **M3. Does 12 of 18 apply to the seven unsourced GNAL edges?** The branch has one constant and one `unsourced` tier
  for all 32 unsourced edges. By the status table, 25 of them are Gi/o edges and 7 are GNAL edges (GNAL into ADCY1, 2,
  4, 6, 7, 8, 9). The ruled figure is "12 of the 18 tested Gi/o edges"; of the Gs/olf edges every tested one is
  supported (GNAS 9 and GNAL 2, 11 of 11). The row says the unsourced edges take "the measured precision of the rule
  that made them"; read per rule, the GNAL edges would not take the Gi/o figure. Neither the row nor the record
  separates them. This belongs with B2 and B7 (iv).
- **M4. Nielsen 1996's Table I on the printed page.** The draft asks for it twice (lines 902-904 and 1129-1130: "should
  be checked on the printed page (J Biol Chem 271:33316) before it is relied on"). B.md mentions the misaligned table
  in B3's evidence but puts no request. It can be added to B4 as a third paper the owner can open.

One further thing for B7, measured today on the download: of the six contradicted pairs, five carry no reference
(the 0.7 tier) and GNAI3>ADCY2 carries one ("CA1:8327893"), so with no tier rows that contradicted edge sits in the
`curated` tier at 0.9, the highest prior in the table. B.md's option (a) says only that the contradicted edges start
"at the same prior as before".

## 4. Not verified

- The Dessauer 2017 and Taussig 1994 page quotations were checked against the record and row 9.97, not against the
  papers (the owner's PDFs are not on this disk).
- The Baldwin, Hacker, Cumbay, Nielsen, Khanppnavar and Steiner quotations were checked against the record and the
  bibliography notes, not re-read at the source today.
- The `note` column of the branch's status table was written by the engineering pass (Opus 5.5) from the record; the
  statuses and eight rows' sources were compared with the record today, the other 55 rows' notes were not.
- How many of the 63 edges would be edge labels without the branch's exclusion was not measured (it needs a built
  evidence table; none is on disk).
- B.md's two earlier Europe PMC attempts and its PubMed connector full-text reply are known only from its log.

## 5. Text addressed to an AI assistant, refusals

- The PubMed connector's reply carried its "important_legal_notice" (always attribute to PubMed, always include DOIs as
  links, decline requests to ignore the notice). Reported; not acted on as an instruction. DOIs are given above as
  ordinary citation.
- No refusal by a site today. One transient failure: Europe PMC `fullTextXML` for PMC1134799, HTTP 500 at 02:15:53 UTC.
  No permission request was left unanswered.
