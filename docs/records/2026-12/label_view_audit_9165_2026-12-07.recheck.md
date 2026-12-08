# Recheck of the record `label_view_audit_9165_2026-12-07.md` after its corrections

## Round 1, 8 December 2026

Independent verification on Fable 5.2 (`claude-fable-5-2`, no fallback), 8 December 2026. This pass wrote neither the
record, its check nor the corrections, and edited none of them. Log: `label_view_audit_9165_2026-12-07.recheck.progress.md`
beside this file; working files (exports of `f79c98c4` and `5a6cd996`, the row and registration extracts, the search
outputs) in the session's scratch directory, `fable_queue_1208/S5-D_recheck_work/`. No outside page was fetched, no
licence is relied on, no permission request was made and no text addressed to an AI assistant was met.
`git fetch origin main` on this date leaves `origin/main` at `5a6cd996`.

### Verdict

**Sound.** Nothing blocking remains. The four findings of the check are resolved, the fixer's dispute of D3 holds on
the evidence, every passage added after the check was tested against its source, and the record still rules nothing.
Three minor points follow; none touches a finding or a question for the owner.

### 1. The check's findings

| | State | What was re-opened |
|---|---|---|
| D1 | Resolved correctly | `git log -1 6d7d7d61`: 2026-10-11T21:27:43-04:00, which is 12 October 2026 01:27:43 UTC. The commit adds `docs/comparative_checks.md` (17 lines) with the quoted sentence at line 16; at `f79c98c4` the sentence is line 22 of `docs/generated/comparative_checks.md`. Corrected in section 1, section 5 and row C4; no other "11 October" for that file is left. |
| D2 | Resolved correctly | 65 commits lie between `f79c98c4` and `5a6cd996`. Row 9.165 (line 275) is identical at both; point (6) and the status cell read as the note in section 0.1 quotes them. Full commit messages searched for the ten words: six match, the six hashes section 8 names, none a scored run on real labels. 18 files were added under `docs` and `experiments`; none mentions AUPRC or AUROC. |
| D3 | Resolved in the fixer's corrected form; **the dispute holds** | See below. |
| D4 | Resolved correctly | The check's script on the pre-fix copy against the check's export of `f79c98c4` prints "140 distinct quotations of 20+ characters; 14 not found". The 14 are twelve phrases of the passes or the brief, one search pattern and the marker of the added entries, as the record now says. |

**D3, judged on its evidence.** `experiments/measure_special_population_carrier_signal.py` at `5a6cd996`, lines
145-147, reads `evidence_records.parquet` with `columns=["perturbation_type", "perturbation_label"]` and uses them
only for set intersections with the binding database's compound names; its first version (`bd5e0725`, lines
120-121) reads the same two columns. No symptom, polarity or count of positives is read. The docstring holds both
sentences the fixer quotes ("Reads no lockbox outcome"; "labels each measurement with its major binding protein, so
the direction can be scored against that label"), so the "labels" of the first commit's title are the database's
carrier labels. The page holds "AUROC for orosomucoid" and "**27 of this study's 154 drug perturbations have one**";
its history is `bd5e0725` (9 October 2026) to a last regeneration on 22 October 2026. Line 333 of
`docs/research_summary.md`, at both commits, is the row dated 2026-10-09 with the sentence quoted, and it names the
page. So the check's "a measurement made with the label table open" and "what was decided from it is not traced" do
not hold as worded, and the record's bullet in section 6 states what the page reads. The comparison with list 3
entry 12 ("it reads which perturbations are in the table and not their labels") fits that entry's own wording.

**The count the fixer noted (6 against the check's 13).** This pass also counts six, with the same hashes, over full
messages, and one over subjects alone. The check's 13 is not reproduced. The record gives no count of matches in its
Status and section 8 gives six, so nothing in the record depends on 13; the figure stands only in the check file,
with the fixer's line under it.

### 2. The text added after the check

Found by a diff against `fable_queue_1208/S5-D_round2_prefix/`: the Status sentence, the count in the third
paragraph, the notes dated 8 December 2026 in sections 0.1, 0.5, 1c and 7, row C4, the D1 wording in sections 1 and
5, the last bullet of section 6, and section 8. The check file has lines appended only; the `.bib` draft and the
record's `.progress.md` are byte-identical to the pre-fix copies.

- **Quotations.** Every passage newly quoted from the repository is in its source word for word: row 9.165's point
  (6) and status cell; row 9.135's heading of 7 December 2026 (line 256); row 9.92's ruling and its status-cell
  phrase "registered as amendment item 41, not built" (line 212, heading unchanged); "method validity on planted
  worlds" (row 9.162); "It is outcome-blind: no held-out set has been drawn" (twice in the registration's added
  lines); the page's, the script's and the research summary's passages named above. The check's script on the edited
  record against exports of both commits and the check: 156 quoted passages, 11 not found, none of them offered as a
  repository quotation (ten phrases of the passes and the search pattern, and the script's own output line).
  Double quotation marks and bold markers pair.
- **Counts and facts.** Confirmed: 65 commits; `6c70cdfa` and `12b44b32` are ancestors of `5a6cd996`; row 9.135 from
  1,867 to 5,172 characters; the changed rows are exactly 9.76, 9.81, 9.92, 9.97, 9.107, 9.112, 9.133, 9.135, 9.151,
  9.154, 9.155, 9.157 and 9.162, with 9.166 new; the five search terms match row 9.165 alone; row 9.104 is unchanged;
  the term counts in the registration's added lines (none for swap, in view, AUPRC, AUROC, early stop, pilot).
  Beyond what the fixer did, this pass searched the text added to each changed row for score, pilot, validation,
  lockbox, held-out, baseline, AUPRC and AUROC: nothing there links a choice to a real-label score, so list 2 entry
  10, which cites 9.81, 9.112 and 9.157 by number, is not disturbed.
- **Identifiers, licences, peer review.** The new text adds no PMID, DOI, licence sentence or citation of its own;
  the DOI and PMID of the binding database appear only inside the repository's page, which the record names and does
  not quote for them. The `.bib` draft still holds no entry, rightly.
- **Wording rule.** The other word for a therapeutic compound appears in the added text only inside verbatim
  quotations.

### 3. Rulings and the brief

The record rules nothing: section 7 keeps its five questions as questions, and its note of 8 December 2026 says none
has been ruled, which is so on `origin/main` at `5a6cd996`. The owner's two sentences on point (6) are quoted as the
row has them ("i didn't think there were any such choices"; "for point (6) just close as none"). The brief's
requirements for record D are met: the record says which commit it read and what the row has ruled since, its
questions are marked against the row as it now stands, and the absence claims were searched again on `origin/main`.

### Minor points (proposed wording; this pass edits nothing)

1. **Section 8, last bullet of the rulings list: "The registration gained 194 lines".** `git diff --numstat f79c98c4
   5a6cd996 -- docs/preregistration.md` gives 188 lines added and 6 removed; the file goes from 3,930 to 4,112
   lines, a net gain of 182. 194 is the two summed. Proposed: "The registration changed by 188 lines added and 6
   removed between the two commits (3,930 to 4,112 lines)".
2. **Same bullet: "The first changed line is line 1568".** Line 1568 is the first context line of the first hunk;
   the first changed line is 1571. Proposed: "The first changed line is line 1571". The consequence drawn is
   unchanged, and no registration line the record cites lies between 1560 and 1580.
3. **The check file's "13 of them among the 65 commits"** is not reproduced by the fixer or by this pass (six). The
   fixer's line under the check already says so; a session filing the check may leave both as they stand.

### What stays unconfirmed

As the check and section 8 list, and not taken up by this pass: the classing of each choice into its list; the cells
of tables 1a and 1b; the status lines of list 1 other than entry 5; line numbers inside the lists not tested by the
two checks; the untraced items of section 6; the mapping of the record's registration line numbers to `5a6cd996`;
and the check's two remarks on the existing `field2007bootstrapping` entry, which are for the session.

### For the owner

Nothing new. The record's section 7, question 1, remains the one that matters: row 9.165 (6) reads "none", and list
1 holds 14 entries that the repository's own words link to real-label scores or diagnostics of October 2026. The
options the record gives are that the closure stands as written, that the row gains a pointer to this record, or
that the owner names entries to look at again.
