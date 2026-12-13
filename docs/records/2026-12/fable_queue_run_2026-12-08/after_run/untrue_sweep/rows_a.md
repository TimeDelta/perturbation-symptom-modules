# Untrue sweep, rows A: 9.97, 9.112, 9.131, 9.135, 9.151 (8 December 2026)

Scope: the five rows of `docs/open_decisions.md` (every cell) and their entries in `configs/decision_status.json`,
read as they stand in the uncommitted working tree of
`/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208` (HEAD `df43906c`, with the working
tree's 8 December changes to 9.97 and 9.151). Nothing in the worktree was edited. The replacements below are also
in `rows_a_replacements.json` beside this report, and applied to a scratch copy, `open_decisions_applied.md`, to
check that each old text occurs once, each new text once, and that bold and backtick markers still pair.

Test used: a text is made untrue when it says a pass, check, reading, curation or bibliography entry is owed,
running, queued or not done and a filed record or entry now does it, or it names a count or state the filing
changed. A dated ruling paragraph that says what was ruled ("A Fable pass reads ...") is history framed by its date
and stays true. The status cell and `configs/decision_status.json` hold the current state, so the corrections go
there, except for 9.131, where the clause is in a dated paragraph and gets a dated parenthesis.

## 1. Replacements in `docs/open_decisions.md`

### 9.97 (status cell)

Old:
> Owed besides: the three edges on the branch, two Fable passes (GNB5 into ADCY5; the four cyclases), and bibliography entries for Federman et al. 1992 and Bayewitch et al. 1998, which the 7 December rulings cite (Fable).

New:
> Owed besides: the three edges on the branch. Filed on 8 December 2026: the two Fable passes (GNB5 into ADCY5; the four cyclases), `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md`, which rules nothing and puts its questions to the owner (its section 6), and the bibliography entries for Federman et al. 1992 and Bayewitch et al. 1998 (`federman1992hormonal`, `bayewitch1998inhibition`).

Why: both passes (pass 1, GNB5 into ADCY5; pass 2, G beta gamma into ADCY3, ADCY4, ADCY7 and ADCY8) are the filed
P4 record. The two entries the 7 December rulings cite (PMID 1312225 and PMID 9707174) are in `docs/references.bib`
since `fee608e3`. The three edges on the branch are still owed.

Evidence: `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md` line 1 (its title names both subjects),
line 29 ("This record proposes; it rules nothing."), line 577 ("## 6. The questions for the owner, in one place"),
line 616 (question 8, whether v5 waits). `docs/references.bib` line 20849 (`bayewitch1998inhibition`, pmid 9707174)
and line 20875 (`federman1992hormonal`, pmid 1312225). `bayewitch1998differential` (PMID 9442071) is also filed. Its
note says it is "Not the paper Dessauer et al. 2017 cite", so the new text does not name it.

### 9.135 (status cell)

Old:
> owed before the build: the curation pass on Fable (measured optima, localisations and pH-curve widths per protein);

New:
> owed before the build: the curation pass on Fable (measured optima, localisations and pH-curve widths per protein), whose first return (coverage, and a first tranche of 29 proteins from which the build cannot start yet) was filed on 8 December 2026 as `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md`, how far the curation goes being among its questions for the owner (its section 10);

Why: S1 is filed. It is a partial first return, so the pass is still owed, but the clause read as if nothing had
been done.

Evidence: `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md` lines 9-17 ("Stage 1 (coverage) is complete
... Stage 2 (hand curation) is done for a first tranche of 29 proteins out of the 262 ... the build of 9.135's repair
cannot start from it yet"), line 402 (section 10, "Nothing here is ruled"), line 406 (question 1, "The order and the
stopping point of stage 2").

### 9.131 (13 November addition, a dated parenthesis)

Old:
> Not established: the access terms of CAN-BIND, GENDEP, iSPOT-D, YODA and UK Biobank, several refused by robots files or a human check and respected.

New:
> Not established: the access terms of CAN-BIND, GENDEP, iSPOT-D, YODA and UK Biobank, several refused by robots files or a human check and respected (YODA's were read on 7 December 2026 by pass G2, `docs/records/2026-12/treatment_data_participant_level_access_2026-12-07.md`, section 5, filed 8 December 2026).

Why: the filed G2 record reads YODA's access terms: who may request, who signs, the proposal, the review time, the
cost, the environment and the duration. The status cell's "the unestablished access terms" points back to this list.
The 13 November account is kept as history and gets a dated parenthesis, in the row's style. The other four
providers stay unestablished: no filed record reads their access terms.

Evidence: `docs/records/2026-12/treatment_data_participant_level_access_2026-12-07.md` line 381 ("The address the
earlier pass tried returned 404; the working pages are `https://yoda.yale.edu/request/` ..."), section 5's table
(lines 384-395), section 7's routes table. The record also says, in section 11, that row 9.131's "account of the
obstacle stands and is confirmed". Its question 4 (section 14) leaves the two other additions it names to the owner,
so they are not made here.

## 2. `configs/decision_status.json`

### 9.97: class stays `session`; reason rewritten

New reason:
> ruled 8 November and 7 December 2026; the two Fable passes (GNB5 into ADCY5; edges into ADCY3, ADCY4, ADCY7 and ADCY8) and the bibliography entries for Federman et al. 1992 and Bayewitch et al. 1998 were filed on 8 December 2026 (docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md, which rules nothing); owed: the branch's landing with three more G beta gamma edges re-signed; the batched rebuild, then the sign sweep of 9.86 (whether it is still rerun, 9.80 having been ruled, is open); a Fable pass answers the cyclase record's questions, whether the v5 rebuild waits for them among them, its answers coming back to the owner (8 December 2026); open for the owner: B13 and those answers; Option A is counted under 9.81

Why: the old reason listed the two passes and the two entries as owed. The class stays `session` because the
branch's landing, the rebuild and a Fable pass still come first.

### 9.135: class stays `session`; reason rewritten

New reason:
> the curation pass on Fable filed its first return on 8 December 2026 (coverage and a first tranche of 29 proteins, from which the build cannot start yet; docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md), and the rest of the pass is owed before the build, how far it goes being among its questions for the owner; controls 2 and 3 were run on 7 December 2026 (the local branch ph-controls-1207, not on main) and read on Fable (docs/records/2026-12/ph_optimum_controls_reading_2026-12-08.md, filed 8 December 2026), whose questions, which readings the criteria take among them, are the owner's; after them the owner rules the learned width's start and bounds, the rescaling at rest and the live deviation term

Why: two parts of the old reason were untrue. "Is owed on Fable" is now a filed first return. "Controls 2 and 3
are being built" is untrue: S2 says control 2 ran from `185088ff` on 7 December 2026 at 20:02 UTC, control 3's 324
fits ran from `185088ff` and `4b3b3806`, and the pass read them on Fable on 8 December. `4b3b3806` is the head of
the local branch `ph-controls-1207` and is not an ancestor of HEAD. The class stays `session`, because the row
still names the curation pass as owed before the build.

Evidence: `ph_optimum_controls_reading_2026-12-08.md` lines 1-17 and lines 6-7 ("This is that pass. It proposes and
does not rule"), line 852 (Q1, whether the criteria are adopted as written), line 930 (Q7, the row's two open
questions).

### 9.112, 9.131, 9.151: no change

Each reason and class stays true. 9.131's class and reason are unchanged, but its `row_sha256` changes with the row
edit.

### Hashes to restamp after the row edits

`experiments/check_decision_status.py`, `row_fingerprint`, computed on the scratch copy:

| decision | new row_sha256 |
|---|---|
| 9.97 | `222718a86a8b29b232b33cf6abccd97fbeaf0644adf859555a77ce537991088f` |
| 9.131 | `e59f45e37fc6cd2380e0ca649ae5eb9e19e8b92e66ba6ef224b88b327e58f7ed` |
| 9.135 | `f5adbd23734f72750d9b027926949e40d2578b3b7b73ee41ca2166ab53147675` |

These hold only if no other edit touches the three rows. After the edit, 9.97's line is 18,587 characters, against
the 19,000 ceiling of `tests/test_decision_log_integrity.py`.

## 3. Checked and still true

- **9.97.**
  - The 7 December ruling paragraph's "so a Fable read of the sources B8 names comes first" and "A Fable curation
    pass looks for the sources ... and proposes each edge" say what was ruled, framed by the date. GNB5 into ADCY5 is
    still not ruled. P4 read Gao et al. 2007 in full. Thomas and Hoffman 1996 and the review's own text stayed
    closed (P4 section 1.1-1.2).
  - The 2 November "Still missing (section 43): a source testing Gαi/Gαo/Gαz on AC7 or AC9 ..., Sunahara's
    references 54 and 63, and the full text of Chen and Iyengar 1993" stays true: P4 does not touch them.
  - Also still true: "the three edges on the branch" (owed); the status cell's rebuild, sign-sweep and 9.80 clauses;
    "Option A ... not yet ruled".
- **9.112.** The whole row and its decision_status reason. P3 answers item 37a (v), the conductance of
  `MAR_NAX_SODIUM` (sheet question 28). The row never names Nax, SCN7A or a pass on them, and its open item (the
  `Amends:` switch, then the rebuild) is untouched.
- **9.131.**
  - The status "open: that separate experiment; STAR\*D and CATIE access through a faculty lead recipient, the
    unestablished access terms" stays literally true.
  - "the archive's pages carry a banner": G2 confirms the banner is still there.
  - The four references "given from memory and ... not verified" (Kendell and Jablensky 2003, Rush et al. 2006,
    Marshall et al. 2005, Salomon et al. 2015): none is among the 313 added keys.
  - The decision_status reason stays true.
- **9.135.**
  - "approved two label-blind controls"; "The width's start and bounds wait for the curation pass". S1 has 9 width
    readings from 4 proteins and its question 5 suggests waiting.
  - "open: the learned width's start and bounds (after the curation pass), whether the weight is rescaled to 1 at
    rest, whether the deviation term is made live": S1 Q5 and S2 Q7 leave these to the owner.
  - "after the v5 rebuild: the ceiling on the learned pairs".
- **9.151.**
  - The 7 December paragraphs' "A Fable pass reads each against its sources", "A Fable pass reads its sources first
    (upstream pull request 1033), then the owner rules", "the pass first lists the changes ...; the "about 28" put to
    the owner is ... a count under no stated list" and "the Fable pass may revise either list". P2 did not revise
    the list and put question L1 to the owner instead.
  - "The record's other step (3) items are not ruled: the five calcium-store reactions ... and the GitHub pages the
    pass could not read."
  - "the nine rows ... which v2.1.1 does not change and the corrections table does not hold".
  - The working tree's 8 December addition, the status cell (which already reflects P1 and P2), and the
    decision_status reason and its class, `owner`.
  - P5 (clearing-enzyme coverage), P7 (9.107 (c)) and P9 (pitavastatin's brain entry, 9.92) are named in none of
    these five rows or entries, so nothing about them needed checking here.

## 4. Seen and not replaced: not made untrue by the filing, for the session to weigh

1. **9.97: the working tree's own clause has an unclear referent.** The clause reads "Open for the owner besides:
   B13 and the record's other questions, which a Fable pass answers first, its answers coming back to the owner,
   among them whether the v5 rebuild waits for them".
   - In the committed text, "the record" is the 7 December record (`cyclase_edges_9_97_questions_2026-12-07.md`, where
     B13 is).
   - The question sheet's recording line says the owner's "have Fable answer the cyclase questions" delegates sheet
     No. 2 and Nos. 58 to 65, which are the questions of the 8 December cyclase record (P4). The rebuild question is
     P4's question 8. See `owner_question_sheet_2026-12-08.md`, lines 3689-3699.
   - The replacement above names P4's record just before this clause, so "the record" now reads more easily as P4's.
   - Saying which questions the owner delegated is the session's reading of the owner. I left it alone.
2. **B13 appears answered but is listed open.**
   - The filed P4 record (section 0) states the owner's answer D2 of 8 December 2026, "Option a": "driven by Gi/o-derived
     G beta gamma" is a description only.
   - That is B13's option (a) (`cyclase_edges_9_97_questions_2026-12-07.md`, line 398 onwards). It is quoted from
     scratch `questions1207/owner_answers_1208.md`, line 77.
   - Row 9.97 still lists B13 as open for the owner. This gap existed before the filing. Recording the answer is the
     session's job, under the rule on its reading of the owner.
3. **9.151: owner answers in scratch are quoted by filed records but are not in the row.**
   - P2 (lines 15-19) states D5 "yes. All 155" and D3 (one merged node per shared calcium-store step).
   - P10 (section 1) states D4: "option b", gene rule GPX1 or GPX2 or GPX4, and "hold out" for MAR01389.
   - All three are quoted from `questions1207/owner_answers_1208.md`. The row's status still lists "how removed
     reactions are counted" and "the nine proposed rows" as open.
   - This is a recording gap that predates the filing, not something the filing made untrue.
4. **9.151's "(upstream pull request 1033)" is incomplete.** P1's finding 1 (its section 0) says pull request 1033
   put 13 genes on MAR11311, and pull request 1105 added TRPV5, TRPV6 and six of the seven references. This is a
   factual correction for the session to make with a dated note if it wishes. It does not mark anything as owed.
5. **9.151's "about 28".** P2 section 2.1 counts 47 reactions under the two stated lists (18 removed, 22 changed, 7
   added). The row's sentence describes the 7 December count and stays true. A dated note could add P2's count.
6. **9.151's GitHub pages.** P2 section 18 read two upstream pull-request bodies through GitHub's search API: pull
   request 1123, which P2 calls the 2.1.0 release notes, and pull request 1177. Comment threads and the v2.1.1
   release page stay unread, so "the GitHub pages" stays open, but there are fewer of them.
7. **Study sheet.**
   - `configs/study_sheet_diagrams.json` registers 9.135 under diagrams `20cf5467-e80b` and `a93e9443-3774` and
     passages `mtp7zsmsxgy.32942` and `mtp7zsmsxgy.28782`. It registers 9.97 under passage `mtp7zsmsxgy.13026`. 9.131
     is in no entry.
   - Editing the rows trips `tests/test_study_sheet_diagrams_current.py` until those entries are checked and
     re-stamped.
   - `docs/study_sheet.md` has no text on the curation pass, controls 2 and 3, GNB5 or the two bibliography entries
     (grep).
8. **Minor, in the records and not in the rows.**
   - S1 says both "12 open second sources" (line 409) and "13 single-source proteins" (line 398). The new texts use
     neither number.
   - S1's question 5 says the "71 BRENDA rows" behind S3a's bounds could not be traced. Row 9.135 states them as
     ruled and built, and that stays true as a description of the ruling. The tracing question is the owner's (sheet
     6.19).

## 5. Files

- Report: this file.
- Progress log: `rows_a.progress.md`.
- Replacements, as JSON: `rows_a_replacements.json`.
- The scratch copy with the replacements applied: `open_decisions_applied.md`.
- Each row as it stood in the working tree: `row_<id>.txt`.
