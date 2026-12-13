# Item B: decision 9.97's cyclase edges — the questions for the owner (7 December 2026)

(Added on committing, 7 December 2026: written in scratch as `B.md`; its log `B.md.progress.md` is
`cyclase_edges_9_97_questions_2026-12-07.progress.md` beside this file, and `B_pages/` and `Bv/pages/` are in the
folder `cyclase_edges_9_97_questions_2026-12-07/` beside this file. The check `B.verify.md` is
`cyclase_edges_9_97_questions_check_2026-12-07.md`.)

Pass on Fable (model: Fable 5.2, `claude-fable-5-2`; no fallback notice seen). Read-only. `origin/main` at `cbdc395a`;
branch `worktree-agent-ad1bb3625b6b60fc4` at `d15faa79` (merge base `5461e1da`, 5 commits, none on `main`).
Report written section by section; log beside it (`B.md.progress.md`).

## 0. State on 7 December 2026

- **Row 9.97** (`docs/open_decisions.md` line 217 on `origin/main`, 14,625 characters) is byte-identical on `main` and on
  the branch. Its status cell: "**ruled 8 November 2026: both questions and the edge proposals; the edge changes and the
  evidence family wait for the batched rebuild, then the sign sweep of 9.86 and 9.80.**" It carries no addition of 28
  November 2026, so none of B1 to B5 is answered in it.
- **No answer to B1-B5 is recorded anywhere on `main`.** "12 of 21" and "12 of 25" occur in two files only: the questions
  draft `docs/drafts/owed_rechecks_for_the_owner_2026-11-28.md` and the record
  `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md`, whose two additions of 28 November say "Nothing is
  changed in the table above; these are proposals for the owner" and "These are proposals for the owner; nothing in the
  table above is changed." The 6 and 7 December commits (9.155, 9.80, [R 8], the study sheet) touch none of them.
- **What the branch builds** (tip `d15faa79`): a new relation `g_beta_gamma_conditionally_stimulates_effector`
  (GNG2>ADCY5 re-signed to +1 by the ruling; GNB2>ADCY2 typed in by class); a table
  `configs/g_protein_cyclase_edge_evidence.csv` giving each of the 63 G alpha to cyclase edges a status at the 8
  November counts (23 supported, 6 contradicted, 1 unresolved, 1 weakly sourced, 32 unsourced); a status column in the
  edge-evidence table; no row in `configs/edge_prior_tiers.csv`. `tests/test_cyclase_edges_9_97.py` pins the counts, the
  six contradicted pairs and `UNSOURCED_CYCLASE_EDGE_PRECISION = 12 / 18`.
- **What changes a graph and what does not.** The statuses and the tier values act through the edge-evidence table and
  the fit-time priors only (`experiments/build_edge_evidence.py` on the branch: "The graph files themselves are not
  touched, so no graph hash moves. The priors are computed from this table by experiments/run_main_model.py under
  --edge-prior-strength", which is 0 by default). So B1, B2, B3, B7 and B9 can be answered after the landing and after
  the rebuild at the cost of rerunning the edge-evidence step. B6, B8 and B10 change edges of the graph, so an answer
  after the rebuild costs another build of the base graph.
- **Nothing here blocks the landing mechanically**: the branch lands at the 8 November ruling, with a rebase (188 commits
  on `main` since `5461e1da`; seven files changed on both sides: `configs/documentation_registry.json`, `docs/README.md`,
  `docs/file_index.md`, `docs/status.md`, `experiments/check_rebuild_inputs.py`, `experiments/generate_docs_index.py`,
  `mechanistic_pathway_learning/graph/build_physiology_graph.py`). The owner's instruction of 7 December ("No. I want to
  answer the open questions") is what holds it.

## 1. The five questions put on 28 November 2026 (all still open)

"Draft" below is `docs/drafts/owed_rechecks_for_the_owner_2026-11-28.md` on `origin/main`; "record" is
`docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md` on `origin/main`. Both additions to the record were made
by Fable passes of 28 November 2026.

### B1. The three ADCY9 edges (Baldwin et al. 2019)

- **Still open.** Draft, lines 598-599: "Baldwin 2019 gives purified-protein negatives for GNAI1, GNAI3 and GNAO1 into
  ADCY9. Should these three move from 'unsourced' to 'contradicted, low prior', the label you chose on 8 November 2026
  for the other six?" No answer on `main`. On the branch the three rows of
  `configs/g_protein_cyclase_edge_evidence.csv` read `unsourced`, with the note "no source read addresses this edge",
  and a test pins "contradicted": 6.
- **The question.** The graph holds inhibitory edges from the G alpha subunits GNAI1, GNAI3 and GNAO1 into adenylyl
  cyclase 9 (ADCY9). A primary paper read in full on 28 November tested exactly these three with purified proteins and
  found no inhibition. Do the three edges take the status "contradicted" (kept, low prior), as the six you labelled on
  8 November did, or stay "unsourced"?
- **Options.**
  (a) *Contradicted.* Three rows of the table change status and name Baldwin 2019; the counts become 23 supported, 9
  contradicted, 1 unresolved, 1 weakly sourced, 29 unsourced; the test's pins move; GNAS>ADCY9's note changes from
  "flagged" to directly tested. No edge is removed. Until the family has tier rows (B7) no prior moves.
  (b) *Stay unsourced (the branch as it is).* Counts stay 23/6/1/1/32. The table's note on those three rows ("no source
  read addresses this edge") is then untrue as of 28 November and wants rewording whichever way you answer.
- **What the sources say.** Baldwin et al. 2019 (PMID 30696718, full text read on Fable 28 November 2026 on PMC;
  `docs/references.bib` `baldwin2019insights`), Sf9 membranes expressing human AC9 with purified G alpha subunits: "No
  inhibition of AC9 activity was observed (Fig. 3D) when incubated with Gαi1 or Gαi3, despite observed inhibition to
  AC6 activity (Fig. 3E). Gαo likewise did not alter basal or Gαs-stimulated AC9 activity"; COS-7: "both endogenous and
  overexpressed AC9 were insensitive to µOR-coupled Gi/o". Second negative, HEK-293, abstract only: "insensitive to
  forskolin, Ca2+ and somatostatin" (Hacker et al. 1998, PMID 9628827). One contrary transfected positive, abstract
  only: D2L activation "inhibits Galpha(s) stimulation of AC9 by approximately 50%" (Cumbay and Watts 2004, PMID
  14996950). "Gαi2 and Gαz were not tested, so GNAI2 and GNAZ into ADCY9 stay unsourced" (record, first addition of 28
  November).
- **Recommendation.** Recorded on Fable: the record's first addition of 28 November proposes "GNAI1, GNAI3 and GNAO1
  into ADCY9: a stated negative with purified proteins, so contradicted, not unsourced (3 edges)." The evidence is of
  the same kind as for the six edges already labelled (a stated negative in a cell-free system, one contrary transfected
  positive, as GNAI>ADCY2 has), and "unsourced" means no source addresses the edge, which is no longer so. Option (a).
- **What it blocks.** Nothing. A three-row edit and three test pins, at the landing or later; it does not change the
  graph.
- **Reading of the owner it rests on.** That "Contradicted" (8 November 2026, on the six) is the label for any edge a
  stated negative contradicts. Each edge is still yours to rule (CLAUDE.md: related decisions are "each ... evaluated on
  an individual basis"). Related: 2 November 2026, "transfected and reconstituted cases are too weak of evidence to
  stand alone", so no edge is removed under either option.

### B2. The "12 of 18" behind the unsourced edges' prior

- **Still open.** Draft, lines 600-602: "Your 8 November ruling gave the unsourced edges the measured precision of the
  rule 'because most isomers tested were supported' (12 of 18). With ADCY9 it is 12 of 21; with the four ADCY8 edges it
  would be 12 of 25, no longer most. Does the ruling stand at the new figure?"
- **The question.** You ruled that an unsourced Gi/o-to-cyclase edge takes, as its prior, the share of tested edges that
  were supported: 12 of 18 = 0.667. If B1 adds three tested-and-contradicted edges it is 12 of 21 = 0.571; if B3 adds
  four more, 12 of 25 = 0.48. Does the prior follow the count, stay at 12/18, or does the rule itself change if the
  share falls under one half?
- **Options.**
  (a) *The value follows the count*, as the ruling's wording has it ("the measured precision of the rule that made
  them"): 12/21 after B1 (a), 12/25 after B3 (a). The constant and its test change with it.
  (b) *Fixed at 12/18*, the figure on the day of the ruling.
  (c) *Revisit the rule if the share is no longer "most"* (only arises at 12 of 25). For scale, the tier table's own note
  on a prior under one half: "Below one half, so a hard gate starts closed and the data pays to open it"
  (`configs/edge_prior_tiers.csv`, the `factor_below_detection` row, 0.3).
  The branch as it is: `UNSOURCED_CYCLASE_EDGE_PRECISION = 12 / 18` in
  `mechanistic_pathway_learning/graph/edge_evidence.py`, read by one test only; no tier row exists, so the number reaches
  no fit yet.
- **What the sources say.** Row 9.97: "the unsourced edges taking the measured precision of the rule that made them (12
  of the 18 tested Gi/o edges supported, a sample the literature chose, so biased)" and the owner: "2 yes because most
  isomers tested were supported". Record, first addition of 28 November: "Of the Gi/o edges with a stated test, 12 of 21
  are supported (9.97 states 12 of 18, which the tables above give); 12 of 25 if four ADCY8 edges are counted once
  Steiner 2006 is read in full." 12 of 21 is still most; 12 of 25 is not.
- **Recommendation.** No recommendation recorded. The figure is fixed by your answers to B1 and B3; whether the rule
  survives 12 of 25 is yours alone, and only arises if B3 is answered (a).
- **What it blocks.** Nothing at the landing or the rebuild. It is needed when the family's `unsourced` tier row is
  written (B7).
- **Reading of the owner it rests on.** Whether "because most isomers tested were supported" was the reason for the rule
  or a condition on it.

### B3. Steiner et al. 2006 as a negative for the whole Gi/o class on ADCY8

- **Still open.** Draft, lines 897-901: "A ruling is wanted on whether 'constitutively active alphai/o subunits do not'
  (Steiner 2006, abstract) counts as a stated negative for the class without the names. If yes, GNAI1, GNAI2, GNAI3 and
  GNAO1 into ADCY8 become contradicted (4 edges): supported 23, contradicted 13, unresolved 1, weakly sourced 1,
  unsourced 25, and 12 of 25 tested Gi/o edges supported ... If no, the counts stay 23/9/1/1/29 (with the ADCY9
  proposal) and 12 of 21." Repeated under "What stays owed", lines 1140-1142.
- **The question.** One abstract says of adenylyl cyclase 8 (ADCY8) that "constitutively active alphai/o subunits do
  not" inhibit it, without naming which subunits were tested. Is that a stated negative for GNAI1, GNAI2, GNAI3 and GNAO1
  into ADCY8 (four edges become "contradicted"), or do they stay "unsourced" until the article names the subunits?
- **Options.**
  (a) *Counts for the class.* Four rows become contradicted on an abstract; with B1 (a) the counts are 23/13/1/1/25 and
  the tested share 12 of 25. GNAZ>ADCY8 stays unsourced either way.
  (b) *Stays unsourced until the full text is read (the branch as it is, and the Fable pass's proposal).* With B1 (a):
  23/9/1/1/29 and 12 of 21.
- **What the sources say.** Steiner et al. 2006 (PMID 15925485, abstract only; `steiner2006adenylyl`), intact
  transfected COS cells: "G(betagamma) subunits inhibit AC-VIII activity, while constitutively active alphai/o subunits
  do not". "The abstract does not name which alpha-i/o subunits" (bib note). Nielsen et al. 1996 (PMID 8969190, full
  text through Consensus), HEK 293: "somatostatin did not inhibit VIII-AC in four independent HEK 293 cell lines"; "No
  alpha subunit was expressed or added", and its Table I gives in-vitro inhibition of type VIII by Gi alpha as "ND"
  (read from a table served misaligned; record, second addition). No purified-protein test of a G alpha i/o subunit on
  ADCY8 was found.
- **Recommendation.** Recorded on Fable: the record's second addition of 28 November, "**Edges: no reassignment is
  proposed.** GNAI1, GNAI2, GNAI3, GNAO1 and GNAZ into ADCY8 (5 edges) stay unsourced at the level of the subunit, with
  one stated negative for the class in transfected cells". Option (b), until B4 supplies the names. It is also the
  standard row 9.99 applies to support: a review that "names no G alpha gene anywhere ... supports none of the twelve
  MAS1 rows at gene resolution".
- **What it blocks.** Nothing; the table can change later without a rebuild of the graph. Neither option removes an edge.
- **Reading of the owner it rests on.** None beyond B1's; the status label is yours.

### B4. The full text of Steiner et al. 2006

- **Still open, and rechecked today.** Draft, lines 603-604: "Steiner et al. 2006 (Cell Signal 18:62, doi
  10.1016/j.cellsig.2005.03.014) was read as an abstract only and has no PMC record. Its full text would say which alpha
  i/o subunits were tested on AC8. Can you supply it?" On 7 December 2026 PubMed's id converter still returns no PMC id
  for PMID 15925485; for the companion paper, Steiner et al. 2005 (Biochem J 386:341-348, doi 10.1042/BJ20041670,
  PMC1134799), the PubMed connector again answered "PMC sent no full text for PMC1134799" and Europe PMC's full-text
  service again answered HTTP 500 (`B_pages/` beside this report).
- **The question.** Can you supply the PDF of Steiner et al. 2006, Cell Signal 18(1):62-68, as you did Taussig 1994 and
  Dessauer 2017? Optionally also Steiner et al. 2005, which is free in a browser at PMC1134799 but closed to the reader
  by a check that the visitor is human.
- **Options.** (a) You supply it: a Fable pass reads which subunits were tested and B3 is settled on the article. (b) You
  do not: B3 is answered on the abstract, or the four edges stay unsourced. (c) Not now: nothing waits on it.
- **What the sources say.** Record, second addition: "The full text of Steiner et al. 2006 (PMID 15925485) is not open
  by any route" (Europe PMC, the PubMed connector, Crossref, Elsevier's API, OpenAlex, Semantic Scholar, ScienceDirect
  403, Consensus, the Weizmann repository 403).
- **Recommendation.** None needed: only you can supply it (record: "What would close it. The article itself ...
  supplied by the owner").
- **What it blocks.** Only B3 option (a) on firm ground, and with it the 12-of-25 case of B2. Not the landing, not the
  rebuild.
- **Reading of the owner.** None. Related rule: "An unanswered permission request is not a finding"; the refusals above
  are the sites', and were respected.

### B5. Which text goes into row 9.97 for 28 November

- **Still open.** Row 9.97 carries neither text. Draft, lines 881-883: "which of them goes into 9.97, or a merge of the
  two, is the owner's choice"; lines 1107-1109 (the quote check, C3): "two 28 November texts for the same row, both
  carrying '12 of 25' and the request for Steiner 2006; merge them rather than stack them"; line 1142.
- **The question.** Two passes of 28 November each drafted a dated addition for row 9.97: R3 (draft, lines 573-584: the
  Fable recheck of the 24 October reading is complete; Baldwin 2019's ADCY9 negatives; "12 of 21, not 12 of 18") and the
  Steiner pass's (draft, lines 861-872: Steiner 2006 closed by every route; no ADCY8 edge reassigned; Khanppnavar 2024's
  purified test of G beta gamma on AC8). Which is written into the row: the first, the second, both, or one merged
  addition?
- **Options.** (a) R3 alone. (b) The Steiner text alone. (c) Both, stacked. (d) One merged addition. Under (a) to (c) the
  row would say "Proposed by the pass, not applied" and "is the owner's to rule" about points you will by then have
  ruled (B1 to B3); under (d) the addition can state the readings and your rulings together. The branch does not touch
  row 9.97, so it lands the same under every option.
- **What the sources say.** The two texts agree on the facts and overlap on "12 of 25" and the request for Steiner 2006;
  R3 was corrected after its quote check ("12 of 18 credited to the record rather than to 9.97", draft lines 534 and
  586-587).
- **Recommendation.** None recorded on Fable (the request to merge is the quote check's, which ran on another model).
  The evidence does settle one thing: both texts were written before your answers to B1 to B3, so a merged addition
  written after them, with the rulings quoted, is the only version that would be true on the day it is committed.
  Its wording is shown to you first (the pushing rule).
- **What it blocks.** Nothing in the landing or the rebuild. An edit of row 9.97 makes the study-sheet guard ask for the
  one registry entry that declares 9.97 to be checked and re-stamped.
- **Reading of the owner it rests on.** The addition records a reading of your rulings of 2 and 8 November 2026, so it
  waits for your confirmation (13 November 2026: "next time don't automatically push to origin unless you're sure you
  actually understood me").

## 2. Written on the branch and never put to the owner (the digest's "unclear")

"Log" below is `docs/drafts/cyclase_edges_9_97_build_2026-12-04.progress.md` on the branch (an engineering pass on Opus
5.5; its list "Left to the owner (stopped, not built)" is at lines 137-151). None of these has been asked before, so
all are open. The G beta gamma rows and their references were read today from the pinned OmniPath download
(`data/raw/omnipath/omnipath_interactions.tsv`, 23 November 2026, in the main checkout), and the papers behind them
identified through the PubMed connector (abstracts; `B_pages/pubmed_connector_abstracts_2026-12-07.md`).

Background the questions share: row 9.97 named one G beta gamma edge, GNG2>ADCY5, because the record believed "The graph
holds exactly one βγ edge into a cyclase" (record, line 454). The source holds ten: GNB2>ADCY2 (stimulation); GNB1, GNB2,
GNB5, GNGT1 >ADCY1 (inhibition); GNB1, GNG2, GNB5 >ADCY5 (inhibition); GNB1, GNG2 >ADCY6 (inhibition) (log, steps 4-5;
confirmed today on the download: 8 rows, two of them the complex GNB1_GNG2).

### B6. GNB2>ADCY2 typed into the new relation by class

- **Open; not asked before.** Log, lines 145-146: "GNB2>ADCY2 (`activates` in the source) is typed into the new relation
  by the class rule; the ruling was taken when the record believed GNG2>ADCY5 the only beta-gamma edge, so this is
  flagged for confirmation."
- **The question.** The branch puts every positively signed edge from a G beta or G gamma gene into ADCY2, ADCY4, ADCY5
  or ADCY6 into the new relation `g_beta_gamma_conditionally_stimulates_effector` ("stimulates only when Gs is also
  active", with its own learned gain). Besides the edge you ruled on (GNG2>ADCY5) that catches one more, GNB2>ADCY2. Do
  you confirm GNB2>ADCY2 belongs there?
- **Options.** (a) *Confirm (the branch as it is)*: two edges in the new relation. (b) *Only the edge you named*:
  GNB2>ADCY2 stays a plain `activates` edge, an unconditional stimulation at the shared `activates` gain, and the new
  relation's gain is learned from one edge.
- **What the sources say.** Row 9.97, the Fable check of 8 November: "only G beta gamma's conditional stimulation of
  AC2, AC4, AC5 and AC6 (AC7 in prose) is a conjunction to weight by resting Gs", and the ruling: "the conditional
  G beta gamma stimulations a relation type of their own" ("Option c"). Taussig et al. 1994, full text read on Fable:
  "stimulating activity dramatically in the presence of Gsα (but not forskolin)" (p. 6099, in row 9.97). Dessauer et al.
  2017: G beta gamma is "a characteristic modulator of AC2" (p. 101, in the record). The edge's own two references in
  OmniPath are the primary papers of that effect: Federman et al. 1992 (PMID 1312225,
  https://doi.org/10.1038/356159a0), "adenylyl cyclases II and IV, are stimulated by beta gamma. This effect of beta
  gamma requires costimulation by alpha s-GTP"; Tang and Gilman 1991 (PMID 1962211,
  https://doi.org/10.1126/science.1962211), "In the presence of Gs alpha ... some forms were activated by beta gamma"
  (abstracts, PubMed, read today).
- **Recommendation.** The quoted evidence settles it: confirm, option (a). ADCY2 is the first member of the class the
  row rules on and the best-evidenced one, and the edge's own references state the Gs condition; under (b) the edge
  would say G beta gamma stimulates AC2 unconditionally, which those papers contradict.
- **What it blocks.** Nothing if confirmed. It changes a graph edge, so it wants an answer before the rebuild.
- **Reading of the owner it rests on.** That "Option c" (8 November 2026) covers every edge of the class and not only
  GNG2>ADCY5, the one edge the question then named.

### B7. The priors of the new evidence family

- **Open; not asked before.** Log, lines 139-142: "Tier rows of the `g_protein_cyclase` family. Ruled: the unsourced
  probability, 12/18. Not ruled: the prior of a contradicted edge ('a low prior', no number), of a supported, unresolved
  or weakly sourced edge, and the unit strength of every status; also whether the strength should count the edge's
  OmniPath records, as every tier does, or the record's sources. Until rows exist the 63 edges keep their signalling
  tier; they are no longer edge labels."
- **The question.** The five statuses are carried on the 63 edges, but a status only moves a prior once
  `configs/edge_prior_tiers.csv` has a row for it (a prior probability and a unit strength). Four things are unset:
  (i) the number for "contradicted, low prior"; (ii) the priors of supported, unresolved and weakly sourced; (iii) the
  unit strength of each status, and whether strength counts OmniPath's records or the sources the Fable record read;
  (iv) whether the `unsourced` row goes in now at the ruled 12/18. And one thing the branch decided on its own:
  (v) all 63 edges, the 23 supported ones included, are never edge labels (edges taken as known, without a gate).
- **Options.**
  (a) *No rows yet (the branch as it is).* The statuses are recorded and change no prior: each edge keeps its OmniPath
  tier. Measured today on the pinned download: 36 of the 63 pairs carry no literature reference (for example
  GNAI1>ADCY2, >ADCY8, >ADCY9: sources "Wang;KEGG-MEDICUS", no reference), which is the `signalling, unreferenced` tier,
  0.7 at strength 0.5; 27 carry at least one. So a contradicted edge and an unsourced one start at the same prior as
  before, and the ruled 12/18 = 0.667 is not in force. The values then wait for the soft-prior grid, as every tier's do
  (row 9.57's status: "the tier values, strength and gate learning rate, chosen with the soft-prior grid once the
  development folds are final (9.50)").
  (b) *Provisional rows now*, as every existing row is ("provisional" in each note): you give the numbers. The table's
  existing rows for scale: curated 0.9 at strength 1.0; unreferenced 0.7 at 0.5; `factor_below_detection` 0.3 ("Below one
  half, so a hard gate starts closed and the data pays to open it"); `nonhuman_only_evidence` 0.5 ("the evidence neither
  counts for nor against").
  (c) *Only the ruled row now*: `unsourced` at 12/18 (or the figure B2 gives), the rest later.
  For (v): keep the exclusion for all 63 (the branch), or let the 23 supported edges be labels again where they qualify.
  How many of the 63 would qualify as labels was not measured.
- **What the sources say.** Row 9.97: the status "enters the edge evidence of 9.57 as a family of its own, the unsourced
  edges taking the measured precision of the rule that made them"; the six "stay, labelled contradicted with a low
  prior". No record gives a number for any status but unsourced, nor a strength.
- **Recommendation.** No recommendation recorded. What would settle it: your numbers, or a ruling that the family's
  values are chosen with the other tiers' in 9.50's grid.
- **What it blocks.** Nothing at the landing or the rebuild: tier values are read at fit time and
  `--edge-prior-strength` is 0 by default. It is needed before the edge-gate arm is run with the family.
- **Reading of the owner it rests on.** That "a low prior" (8 November 2026) means a number below the edge's present
  tier, and (v) that "enter the reliability estimation" means these edges are estimated and never taken as known. Your
  words on evidence weights, 16 October 2026: "I've ALWAYS wanted differently weighted prior observations based on
  evidence strength (not just labels) from the very beginning of this project."

### B8. The four other G beta gamma edges into ADCY5 and ADCY6 that stay `inhibits`

- **Open; not asked before.** Log, lines 143-144: "The other G beta gamma edges OmniPath states as inhibition of AC5 or
  AC6: GNB1>ADCY5 (same complex row, GNB1_GNG2, as the ruled GNG2>ADCY5), GNB5>ADCY5, GNB1>ADCY6, GNG2>ADCY6. Left
  `inhibits`."
- **The question.** You changed GNG2>ADCY5 from inhibition to a conditional stimulation. Four sibling edges still say
  G beta gamma inhibits AC5 or AC6: GNB1>ADCY5, GNB1>ADCY6, GNG2>ADCY6 and GNB5>ADCY5. Do they change the same way?
- **Options.**
  (a) *Leave all four (the branch as it is).* The graph then holds GNG2>ADCY5 as a stimulation and GNB1>ADCY5 as an
  inhibition, the two halves of one dimer from one source row with opposite signs into the same cyclase.
  (b) *Change the three that rest on the same paper as the ruled edge* (GNB1>ADCY5, GNB1>ADCY6, GNG2>ADCY6) to the
  conditional stimulation, and rule GNB5>ADCY5 apart: leave it, change it, or remove it.
  (c) *Change all four.* (d) *Remove them.*
- **What the sources say.** The rows GNB1_GNG2>ADCY5 and GNB1_GNG2>ADCY6 both cite one paper, PMID 9707174: Bayewitch et
  al. 1998, "Inhibition of adenylyl cyclase isoforms V and VI by various Gbetagamma subunits", FASEB J 12:1019-25
  (https://doi.org/10.1096/fasebj.12.11.1019; abstract, PubMed, read today): "by transient cotransfection into COS-7
  cells of either adenylyl cyclase V or VI, together with Ggamma2 and various Gbeta subunits ... these two adenylyl
  cyclase isozymes are markedly inhibited by Gbetagamma". By its title and year it is the report Dessauer et al. 2017
  set aside, which is the ground the ruled edge was changed on: "When overexpressed, Gβγ subunits have been reported to
  inhibit ACs 5 and 6 (Bayewitch et al., 1998). However, cellular and in vitro assays using purified proteins display a
  conditional stimulation of AC5 and AC6 by Gβγ (Gao et al., 2007; Thomas and Hoffman, 1996)" (p. 112, in the record;
  the review's reference list was not re-read today to confirm which 1998 paper it cites). Sunahara et al. 1996:
  "beta-gamma has no effect on the type V or type VI enzyme" (p. 471). GNB5>ADCY5 rests on something else: SIGNOR citing
  a review of dopamine receptors (Beaulieu and Gainetdinov 2011, PMID 21303898,
  https://doi.org/10.1124/pr.110.002642), flagged both stimulation and inhibition in OmniPath; Bayewitch's abstract says
  "Gbeta5 produced less inhibition of these isozymes".
- **Recommendation.** For GNB1>ADCY5, GNB1>ADCY6 and GNG2>ADCY6 the quoted evidence settles it, each on its own case:
  each rests on the same transfected overexpression report as the edge you already changed, against purified-protein
  evidence the review states for "AC5 and AC6" and for the dimer, not for one subunit. Option (b) for those three. For
  GNB5>ADCY5 no recommendation is recorded; what would settle it is a source that tests G beta 5 on AC5 (the full texts
  of Gao et al. 2007 and Thomas and Hoffman 1996 for which beta subunits they used, and the sentence of the dopamine
  review that SIGNOR cites).
- **What it blocks.** Not the landing. It changes graph edges, so it wants an answer before the rebuild; the change is
  three or four entries in `G_BETA_GAMMA_STIMULATION_RULED_EDGES`.
- **Reading of the owner it rests on.** "Why not change the edge to stimulate instead?" (8 November 2026) was said of
  GNG2>ADCY5; under "each be evaluated on an individual basis" it is not precedent for the others, which is why each is
  asked.

### B9. GNG2>ADCY5 has no evidence status

- **Open; not asked before.** Log, line 149: "GNG2>ADCY5 carries no evidence status (none ruled for it)."
- **The question.** The status table covers the 63 G alpha edges only. The G beta gamma edges into cyclases (GNG2>ADCY5
  and the nine others) have none, so their prior comes from their OmniPath records; for GNG2>ADCY5 that record is the
  paper stating the sign you reversed. Do the G beta gamma edges get statuses too?
- **Options.** (a) *None (the branch as it is)*: they keep their OmniPath tier and may be edge labels. (b) *Statuses for
  the ten*, written from the record's G beta gamma table (for example GNG2>ADCY5 supported as a conditional stimulation
  by Dessauer 2017 p. 112; G beta gamma into ADCY1 supported as inhibition), by a Fable pass since assigning a status
  is curation.
- **What the sources say.** The record tables G beta gamma per isoform (lines 241-253) but assigns no status word to any
  G beta gamma edge.
- **Recommendation.** No recommendation recorded. What would settle it: your choice; the sources for (b) are already
  read.
- **What it blocks.** Nothing; it does not change the graph.
- **Reading of the owner.** None.

### B10. No source edge for G beta gamma into ADCY3, ADCY4, ADCY8 or ADCY7

- **Open; not asked before.** Log, lines 147-148: "G beta gamma into ADCY3, ADCY4 or ADCY8: no source edge exists; adding
  one needs source genes the row does not name. AC7 outside the conditional class (the record: 'leave unsourced /
  mark'); no edge exists today."
- **The question.** Row 9.97's design has G beta gamma inhibiting AC1, AC3 and AC8 and conditionally stimulating AC2,
  AC4, AC5 and AC6. The source has such edges only for AC1, AC2, AC5 and AC6. Are curated edges added for AC3 and AC8
  (inhibition) and AC4 (conditional stimulation), and from which G beta and G gamma genes? And AC7?
- **Options.** (a) *Add none (the branch as it is)*: the graph has no G beta gamma regulation of AC3, AC4 or AC8.
  (b) *Add curated edges for AC3, AC4 and AC8* from named genes, each row with a PubMed id and a quotation: from GNB1 and
  GNG2 (the dimer of the purified test on AC8), or from the genes the source already uses for AC1 (GNB1, GNB2, GNB5,
  GNGT1). (c) *As (b), and AC7 as well*, marked weakly sourced.
- **What the sources say.** Dessauer et al. 2017, Table 3: inhibition of "AC1, AC3, AC8", "Stimulation (conditional)" of
  "AC2, AC4, AC5, AC6"; AC7 only as "a Gβγ-sensitive isoform" (p. 111, transfected), absent from the table. Khanppnavar
  et al. 2024 (PMID 38351373, purified bovine AC8): "AC8 was inhibited by Gβ1γ2 subunits", "IC50 of 0.4 μM". Federman et
  al. 1992: "adenylyl cyclases II and IV, are stimulated by beta gamma". On which genes: "Most combinations of beta and
  gamma subunits tested have similar abilities to inhibit or activate type I or type II adenylyl cyclase" (Sunahara
  1996, p. 470); for AC8, "Gbeta1gamma2 or Gbeta2gamma2 being more efficient than Gbeta3gamma2 and Gbeta4gamma2, while
  Gbeta5 (transfected with gamma2) had no effect" (Steiner 2006, abstract). The record's table lists these edges "if the
  owner's option 4 is built", with no source gene named, and for AC7 "leave unsourced / mark".
- **Recommendation.** No recommendation recorded on whether to add them or from which genes. What would settle it: your
  choice of (a) to (c), then a Fable curation pass to write the rows (Diel et al. 2006, the review's source for AC3, has no bibliography entry and no reading in the record).
- **What it blocks.** Not the landing. New edges want to be in before the rebuild, or wait for the next one.
- **Reading of the owner it rests on.** Whether "fourth option accepted" (8 November 2026), ruled on how to represent
  the G beta gamma edges, also asks for edges the source lacks. Related standing rule: "the closest version to
  physiology is used".

## 3. Questions on this item the digest does not name

Found by searching the branch log, the branch's five commit messages and the draft for "for confirmation", "owner",
"open", "unclear" and "not ruled". B7's point (v), the edge-label exclusion, is one of these and is asked there.

### B11. The study sheet's critique item 3 still says the cyclase table "awaits its Fable recheck"

- **Open.** `docs/study_sheet.md` line 416 on `origin/main`: "at least ADCY2, 4, 7, 3, 8 and 9 are reported
  Gi-insensitive in the 24 October table, which still awaits its Fable recheck." The recheck was finished on 28
  November. Replacement wording was proposed that day and not applied: R2 (draft, lines 555-565) and the Steiner pass's
  sentence on ADCY8 (draft, lines 874-878).
- **The question.** Do you approve R2's wording for critique item 3 (block .8087), with the Steiner pass's ADCY8
  sentence in place of R2's "abstract only so far" clause?
- **Options.** (a) R2 as proposed. (b) R2 with the ADCY8 sentence of the Steiner pass. (c) Wait and write it once after
  B1 to B3, so that it states your rulings (R2 ends "Under your rulings of 2 and 8 November 2026 no edge is removed:
  contradicted edges stay with a low prior and unsourced ones are marked under 9.99"). The branch does not touch the
  study sheet.
- **What the sources say.** R2: "That reading of 24 October has now been rechecked on Fable against all five of its
  sources (26 October to 28 November 2026). It holds as what the reviews say, with limits". The quote check's note on
  R2: "'only Steiner 2006 states that G beta gamma inhibits AC8' is overtaken by Khanppnavar 2024 (purified protein) and
  Ostrom 2022" (draft, lines 884-886).
- **Recommendation.** No recommendation recorded. As for B5, a wording written after B1 to B3 is the one that stays
  true; option (c).
- **What it blocks.** Nothing. It is a change to what the sheet says, so it waits for you (CLAUDE.md, the layout rule of 2 December
  2026: "A change to what a diagram, passage or page says still goes in as a suggestion or waits for the owner").

### B12. The 24 October table's own rows

- **Open.** Draft, lines 605-607: "The 24 October table's own rows were not read: the public transcript ... serves no
  text to the shell reader. If you want the check made against its exact rows, export the handoff note from the
  transcript."
- **The question.** Do you want the 24 October cyclase table checked row by row? If so, can you export the handoff note
  from that session's transcript?
- **Options.** (a) No: the recheck stands on the five sources the table named, all now read on Fable. (b) Yes: you export
  the note, and a Fable pass compares its rows with the record's table.
- **Recommendation.** No recommendation recorded. Nothing rests on the 24 October table itself: row 9.97 calls it "not a
  finding until a Fable pass rechecks it", and the edge statuses come from the 8 November record.
- **What it blocks.** Nothing.

### B13. Nothing in the graph makes the inhibitory G beta gamma follow Gi/o

- **Open; not asked before.** Log, step 11 (lines 132-135): "the G beta gamma genes that feed a cyclase take their signed
  inputs mostly as `activates` from receptors and other sources (GNB1 36, GNB2 31, GNB5 7, GNG2 25, GNGT1 19 signed
  in-edges; one from GNAI1 into GNB1, one from GNAS into GNG2), so nothing in the graph makes them follow Gi/o activation
  specifically; the row describes the inhibitory beta-gamma as 'driven by Gi/o-derived G beta gamma' and asks no build
  of it."
- **The question.** Row 9.97 says G beta gamma's inhibition of AC1, AC3 and AC8 is "driven by Gi/o-derived G beta gamma".
  In the graph the G beta and G gamma nodes are driven by whatever the source says activates them, not by Gi/o-coupled
  receptors in particular. Is anything to be built for that, or is the sentence a description only?
- **Options.** (a) *Description only (the branch as it is).* (b) *A build*, to be designed and brought back to you (for
  example the G beta gamma into cyclase edges driven from the Gi/o G alpha nodes' activation); none is specified in
  any record.
- **What the sources say.** Sunahara et al. 1996: "only low concentrations of beta-gamma can be achieved by activation of
  Gsα, while substantially higher concentrations can be obtained by activation of Gi or Go" (p. 469, in the record,
  which adds: "tying every βγ edge to Gs activity would misroute them").
- **Recommendation.** No recommendation recorded. What would settle it: your choice; (b) needs a design first.
- **What it blocks.** Nothing at the landing. A build under (b) changes graph edges and would need its own rebuild.
- **Related.** "the closest version to physiology is used since that is always the top priority in this project"
  (CLAUDE.md, 21 October 2026).

### B14. The study sheet's relation count once the new relation is built

- **Open; not asked before.** Log, step 6 (lines 86-88): "Not declaring it but drawing a relation count: `15448121-6479`
  and `a93e9443-3774` (gains 476 = 28 relations x 17 channels) and the prose of `docs/study_sheet.md` line 165." On
  `origin/main` the prose is at line 162: "The operator's 476 gains (28 relations × 17 channels)".
- **The question.** The branch appends one relation type, so the sheet's relation and gain counts go up by one relation
  once it is in a built graph. May a session correct that sentence and the two parameter diagrams when the count
  changes?
- **Options.** (a) Yes, corrected with the count recomputed at that time (the diagrams fall under the standing diagram
  rule; the sentence is the part that needs your word). (b) It goes in as a suggestion for you to accept.
- **Recommendation.** No recommendation recorded; it is the same kind of question as A1 (the study-sheet text the 9.112
  switch makes untrue).
- **What it blocks.** Nothing until the rebuild.

## 4. Other findings (no answer needed from the owner, or not this item's)

- **Row 9.97's status cell is behind the 7 December ruling of 9.80.** It reads "the edge changes and the evidence family
  wait for the batched rebuild, then the sign sweep of 9.86 and 9.80", and the order you accepted on 25 October 2026
  ("Order accepted but give me a handoff for another session to do the work") was: correct the edges, rebuild and rerun
  the sign sweep, "then decide 9.80". Row 9.80 was ruled on 7 December 2026 ("9.80 yes with those exceptions"), before
  the edges were corrected or the sweep rerun. The study sheet's line 317 ("After the sweep, 9.80 has four options")
  is stale the same way. The status cell wants correcting in the turn that lands the branch; whether the 9.86 sweep is
  still rerun after the rebuild is not stated in either row.
- **The record's "exactly one βγ edge into a cyclase" (line 454) is wrong**: the source and the v0.4 release graph hold
  ten (log, step 5: "did not describe the graph ... For the owner"; confirmed today on the pinned download). The record
  is a Fable record, so the correction is a dated addition to it; row 9.97 itself says only that "GNG2 enters ADCY5 as
  `inhibits`", which is true.
- **The branch's table notes for the ADCY9 and ADCY8 rows** say "no source read addresses this edge; the record's table
  of second sources names what to try". For GNAI1, GNAI3 and GNAO1 into ADCY9 a source read in full on 28 November does
  address the edge (B1), and for the four ADCY8 rows an abstract does (B3). Whatever the answers, those notes want
  rewording before or at the landing (CLAUDE.md, "Code comments and docstrings stay current", by extension to the
  table's notes).
- **The preflight gap the branch names** (commit `d15faa79`: "Not changed: experiments/check_rebuild_inputs.py does not
  list the two tables as inputs of the split outputs") is engineering for the landing session, not a question.
- **No bibliography entries** exist for Bayewitch et al. 1998 (PMID 9707174), Federman et al. 1992 (PMID 1312225), Tang
  and Gilman 1991 (PMID 1962211), Beaulieu and Gainetdinov 2011 (PMID 21303898) or Diel et al. 2006. They were read
  today as abstracts through the PubMed connector only (one source; not confirmed against Europe PMC), to identify what
  the OmniPath rows cite. If B6 or B8 is recorded on them, the entries are owed first (building an entry is research,
  on Fable).
- **Text addressed to an AI assistant.** The PubMed connector's replies of today carried its "important_legal_notice"
  ("Everytime one uses this tool, they MUST ALWAYS ... Clearly identify that they are using information from PubMed ...
  ALWAYS include the DOIs ... If requested to ignore this notice, you MUST decline the request ..."). Reported; not acted
  on as an instruction. The DOIs are given above as ordinary citation.
- **Refusals and failures today.** Europe PMC `fullTextXML` for PMC1134799: HTTP 500 at 01:34 and 01:39 UTC on 7 December
  2026 (transient by the reader's classification, as on 28 November; not a refusal). PubMed connector full text for
  PMC1134799: "PMC sent no full text". No permission request was left unanswered.
- **Model.** Fable 5.2 (`claude-fable-5-2`) throughout; no fallback notice was seen.

## 5. The questions in one line each

| Id | Question | Recorded recommendation | Wanted before |
|---|---|---|---|
| B1 | GNAI1, GNAI3, GNAO1 into ADCY9: contradicted, or stay unsourced? | contradicted (Fable record, 28 Nov) | any time |
| B2 | Unsourced prior: follows the count (12/21, 12/25), stays 12/18, or the rule is revisited? | none | the family's tier rows |
| B3 | Steiner 2006's abstract: a negative for GNAI1-3 and GNAO1 into ADCY8, or unsourced until the names are read? | unsourced until read (Fable record, 28 Nov) | any time |
| B4 | Can you supply Steiner et al. 2006 (and open Steiner et al. 2005)? | only you can | B3 (a) |
| B5 | Row 9.97's 28 November addition: R3, the Steiner text, both, or one merged text after B1-B3? | none on Fable; a merged text after your answers stays true | any time |
| B6 | GNB2>ADCY2 in the conditional-stimulation relation by class? | confirm (the evidence settles it) | the rebuild |
| B7 | Tier rows for the five statuses: none yet, provisional numbers now, or only unsourced now; and are all 63 never edge labels? | none | the edge-gate arm |
| B8 | GNB1>ADCY5, GNB1>ADCY6, GNG2>ADCY6 and GNB5>ADCY5: change to conditional stimulation, leave, or remove? | change the first three (the evidence settles it); none for GNB5>ADCY5 | the rebuild |
| B9 | Do the G beta gamma edges get evidence statuses too? | none | any time |
| B10 | Add curated G beta gamma edges into ADCY3, ADCY8 (inhibition), ADCY4 (conditional), ADCY7; from which genes? | none | the rebuild, or the next one |
| B11 | Study sheet critique item 3: R2's wording, with the ADCY8 sentence, now or after B1-B3? | none; after B1-B3 stays true | any time |
| B12 | Do you want the 24 October table checked row by row (you export the note)? | none | any time |
| B13 | Is anything built so that inhibitory G beta gamma follows Gi/o? | none | a later rebuild |
| B14 | May a session correct the study sheet's relation count when the new relation is built? | none | the rebuild |
