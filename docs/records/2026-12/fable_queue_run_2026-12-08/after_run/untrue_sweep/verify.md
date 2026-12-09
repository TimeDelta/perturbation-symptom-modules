# Independent check of the proposed corrections to texts made untrue by the filing of 8 December 2026

Checked on 8 December 2026 on Opus 5.5. This is a document-consistency check: it compares repository texts with what the filed records say about their own status. It reads no source outside the repository and rules nothing.
Worktree read, not edited: `/home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208` (HEAD `df43906c` = origin/main, with uncommitted changes to rows 9.151 and 9.97). Progress log: `verify.progress.md` beside this file. Scratch apply: `verify_work/open_decisions.after.md` (built from `final_od.json` by `apply_final.py`).

## 1. Mechanical checks (all pass)

- Each of the seven old texts occurs exactly once in its file. The six in `docs/open_decisions.md` are on lines 217 (9.97), 251 (9.131), 256 (9.135), 272 (9.162, twice) and 276 (9.166). The seventh is on line 280 of `CLAUDE.md`.
- After the final replacements, each new text occurs once. Every edited row still has three cells and an even count of `**`. Row 9.97 is 18,653 characters, under the 19,000 ceiling.
- No replacement overlaps another. The 9.97 replacement ends where the working tree's changed sentence ("Open for the owner besides: ...") begins, so the two do not overlap, but they do conflict in meaning (section 2.1).
- The fingerprints before the edits equal `configs/decision_status.json`. The finders' 9.97 hash `222718a8...` and 9.135 hash `f5adbd23...` reproduce for their own texts.

## 2. Verdicts on the replacements

### 2.1 9.97, "Owed besides": CORRECTED

The proposed text is true: P4 says "This record proposes; it rules nothing." (line 29), and its section 6 holds nine questions. `federman1992hormonal` has pmid 1312225 and `bayewitch1998inhibition` has pmid 9707174, both added in fee608e3. Leaving out `bayewitch1998differential` is right, since its note reads "Not the paper Dessauer et al. 2017 cite".

**What is wrong is the next sentence, which the working tree changed:** "Open for the owner besides: B13 and the record's other questions, which a Fable pass answers first ... ("have Fable answer the cyclase questions")".
- On HEAD, "the record" is the 7 December record (`cyclase_edges_9_97_questions_2026-12-07.md`, B1 to B14).
- The owner delegated only the cyclase record's questions. The sheet's own account (`owner_question_sheet_2026-12-08.md` line 3698) reads: "the delegation of the cyclase questions (No. 2 and Nos. 58 to 65) in row 9.97", which are all P4's.
- Row 9.151, in the working tree, also calls them "the cyclase record's (9.97)".
- So the working-tree sentence sends the 7 December record's other questions (B1 to B5, B7, B9, B11, B12, B14, which are Part E, Nos. 39 to 46 of the 7 December sheet and unanswered) to Fable. Once the P4 path is inserted just before it, "the record" becomes ambiguous as well.

Corrected new text, which names P4 as "the cyclase record", the label row 9.151 uses:
> Owed besides: the three edges on the branch. Filed on 8 December 2026: the two Fable passes (GNB5 into ADCY5; the four cyclases), as the cyclase record `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md`, which rules nothing and puts its questions to the owner (its section 6), and the bibliography entries for Federman et al. 1992 and Bayewitch et al. 1998 (`federman1992hormonal`, `bayewitch1998inhibition`).

Companion fix (missed text, in the session's own uncommitted sentence):
- old: "Open for the owner besides: B13 and the record's other questions, which a Fable pass answers first"
- new: "Open for the owner besides: B13, the 7 December record's other questions, and the cyclase record's questions, which a Fable pass answers first"

The 9.97 cell records the session's reading of the owner, so the owner sees it before the push in any case.

### 2.2 9.135: ACCEPTED

S1 (lines 9-17) says: "Stage 1 (coverage) is complete ... Stage 2 ... a first tranche of 29 proteins out of the 262 ... the build of 9.135's repair cannot start from it yet". Section 10 is "Nothing here is ruled", and its question 1 is "The order and the stopping point of stage 2". The pass remains owed and the new text keeps it owed.

### 2.3 9.131: ACCEPTED

G2 section 5 reads YODA's terms: who may request, who signs, the proposal, review time, cost, environment and duration. G2 does not mention CAN-BIND, GENDEP, iSPOT-D or UK Biobank, so they stay "not established". Its section 11 says the row's obstacle account "stands and is confirmed", and its question 4 leaves the other additions to the owner; the parenthesis adds none of them.

**Missed:** the row changes, so the status entry needs `--stamp 9.131`. The class (owner) and reason ("STAR*D and CATIE access through a faculty lead; the separate experiment comes later") still hold, since this is G2's question 1.

### 2.4 9.162, "the build's reading on Fable owed": ACCEPTED

S3 line 7 reads "This pass proposes and does not rule". Its section 8 holds six questions, with the note "None gates the rebuild", and line 830 reads "The record still rules nothing."

### 2.5 9.162, "tests 2 and 3 being sourced": CORRECTED

The proposed text uses a comma, which makes G1 to G3 read as the sourcing of tests 2 and 3. G2 serves the patient route ("In parallel", 9.131), not tests 2 and 3, and the sourcing is not complete: test 2's guideline record (commit `0d9e8533`, only on `worktree-agent-a73345b3e4eebce00`) is "held on the owner's question about NICE's terms" (G3 record, Files). The G3 record also runs partly under a waiver, and CLAUDE.md asks that this be flagged where it is cited.

Corrected new text:
> tests 2 and 3 being sourced; the records of the treatment-data passes G1 to G3 filed on 8 December 2026 (`docs/records/2026-12/treatment_data_posted_item_results_2026-12-07.md`, `docs/records/2026-12/treatment_data_participant_level_access_2026-12-07.md`, `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.md`, and the Fable recheck of the part of the G3 check that ran on Opus 5.5 under the owner's waiver, `docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.md`), none of which rules anything, their questions to the owner gathered in section 11 of the G3 record |

### 2.6 9.166: ACCEPTED

S6 says "Every figure in the row's passage is reproduced" and identifies the two inexact points (section 1, and question 1 (c)). Questions 1 and 2 are as the new text states them.

The record's section 6 is "a draft for the owner", and it includes a new status clause. Every option of question 1 changes the status to say the check was done, so this correction anticipates no choice of the owner's. The new text does not adopt the passage and does not say the counts may now be relied on.

### 2.7 CLAUDE.md waiver bullet: REJECTED as a filing correction (it may still go to the owner as a suggestion)

Nothing in the bullet is made untrue. "One case ran under a waiver" is dated ("recorded 27 October 2026"), and its present-tense claims still hold:
- "nothing written under the waiver awaits a recheck": the waiver meant is the one of 26 October.
- "a waived pass is flagged where it is recorded": the G3 record does flag its waived part.

The added sentence rests on reading "finish the G3 check yourself" as a waiver. The G3 record's question 2 itself asks what that waiver covered. That makes the correction not clear-cut, so under the worktree CLAUDE.md's rule "A text a landing makes untrue ..." it is shown to the owner and does not ride in the filing correction. If it is shown, its wording is accurate to the two records. Note that the owner's "Waiver for the three" (P5, P9 and P7, in the scratch `owner_answers_1208.md`) will add cases once those passes are filed.

## 3. Status entries

| id | verdict | class | row_sha256 after the final replacements |
|---|---|---|---|
| 9.97 | corrected: the proposal's "open for the owner: B13 and those answers" drops the 7 December record's other questions, which the HEAD reason held and which the owner has not answered | session | `867d8920b3dd400892c44fe7d674bdcda621df2064d99d63eab9459013426bf0` |
| 9.135 | corrected: "after them the owner rules ... the rescaling at rest and the live deviation term" is muddled, because S2's Q7 already puts those two questions to the owner now; only the width waits for the curation pass (row: "(after the curation pass)") | session | `f5adbd23734f72750d9b027926949e40d2578b3b7b73ee41ca2166ab53147675` |
| 9.162 | corrected: class owner accepted, since the only work left to a session (landing test 2's record) is held on the owner's NICE question; the reason now names that question instead of dropping tests 2 and 3 | owner | `275967a56bea6cf86a77785576240fbc369587fa9a762cbe4d7135e4c856c8f4` |
| 9.166 | accepted | session | `a2273dd283759de77b777c9a062fdab9571b13b65c231dd0dbb129638beefae6` |
| 9.131 | missed: `--stamp` with class and reason unchanged | owner | `e59f45e37fc6cd2380e0ca649ae5eb9e19e8b92e66ba6ef224b88b327e58f7ed` |

The full reasons are in the structured return.

## 4. Study-sheet lines: both ACCEPTED (confirmed)

The registry registers 9.135 under 20cf5467-e80b, a93e9443-3774, mtp7zsmsxgy.32942 and mtp7zsmsxgy.28782, and 9.97 under mtp7zsmsxgy.13026. 9.131, 9.162 and 9.166 are in no entry. `docs/study_sheet.md` holds no affected text: line 414's "the 24 October table, which still awaits its Fable recheck" is B12 and is not affected by P4.

## 5. Not made untrue by the filing; flagged only, nothing proposed here

1. **B13 (sheet question 26 of 7 December).** The owner answered "Option a" (D2) on 8 December. P4 (lines 41-49) says this answer is not yet on main. Row 9.97 and the status reasons still list B13 as open. Recording the answer is a reading of the owner, so it goes to the owner first.
2. **Sheet question 32, the nine proposed rows (row 9.151).** The owner's D4 ("option b"; MAR01389 "hold out") is quoted in P10 as the session's note and is not recorded on main.
3. **P3 and item 37a of `docs/preregistration.md` (lines 2899-2908).** The text says the class the Fable pass supports "is recorded here with both sources and is built directly". P3 is filed, and its section 10 offers the wording "for the session to place and show the owner". This is a recording owed under an `Amends:` trailer, not a minimal fix, and it is outside `docs/open_decisions.md`.
4. **Other status cells.** Every other status-cell hit for owed, queued or scheduled work names unfiled work and stays true: 9.107 (c) (P7), 9.102 (the interspecies pass), 9.99 (106 receptors) and 9.156 (the bibliography entries).
