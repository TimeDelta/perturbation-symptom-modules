# The study sheet's repository copy is ahead of the doc, and stays that way for now

On 25 December 2026 the owner was shown that `docs/study_sheet.md` and the diagram sources under
`docs/study_sheet_figures/sources/` hold content the owner's Claude Docs study sheet does not, and was
asked which way to reconcile them. Their answer, after first asking for the reconciliation and then
withdrawing it: "Actually, just keep the repo updated". So the repository is kept current and the doc is
left as it stands.

**This record exists to stop a later session "fixing" the copy.** Rebuilding `docs/study_sheet.md` from
the doc's Markdown export, which is what `docs/documentation_process.md` describes and what the usual
rule asks for, would delete the newer content listed below. It was run once on 25 December 2026 and
reverted unpushed when the diff showed what it removed. Do not run it until the doc has been brought up
to the repository, and do not read the mismatch as the copy being stale.

## What the repository holds that the doc does not

Commit `8e4fc1e4` of 25 December 2026 wrote into the copy and the saved sources directly, without
publishing the same text to the doc:

- **62 prose passages**, among them the Start-here checklist items on 9.90's positive-unlabelled
  likelihood, what 9.158 leaves open after the rulings of 25 December and 9.124's label selection; and
  the count of decisions waiting on the owner, "47 of the 154 open on 25 December 2026", which
  `configs/decision_status.json` confirms exactly (47 of class `owner`, 154 rows). The doc still reads
  "63 of the 143 open on 14 December 2026".
- **Twelve redrawn diagrams.** Three measured on 25 December: `713638b8-497a` is 1,172 tall in the
  repository against 892 in the doc, carrying six lines that record 9.160's rulings (the tighter floor at
  0.05 for "not determinable", the nosology built from determinate links only, a link's price counted as
  n_yes·n_no/n, and a link's evidence as the share of members carrying evidence); `a93e9443-3774` is 824
  against 740, with "adds 84" and `2K(S + 1) + S` where the doc has "adds 43" and `K × S + S`;
  `28b5ac4a-e053` reads "its only neighbour, L" where the doc reads "its best neighbour, C".
- The nine others are `012dc8f5-8ee9`, `15dbd45a-f218`, `236f9823-56fb`, `2d0e94ac-2bbc`,
  `64d7b2e6-81e2`, `a2c305c9-428b`, `a644aab5-1739`, `d282955a-f81a` and `e14e5c78-5ab9`.

## What was done to the doc on 25 December, and what was not

Five labels were set in the doc to the repository's own wording, so that where the two speak of the same
thing they now say the same words: `grow-d`, `stop-a` and `head-links` of `713638b8-497a`, `note-seeds`
of `28b5ac4a-e053` and `learn-9170-d` of `a93e9443-3774`. Two prose edits were also made there: the
Start-here line on 9.81's count 3, which the ruling of 25 December closed, and a grammar fix beside it.
Nothing else in the doc was touched, and the twelve modules were not republished into it.

## What finishing would take

The doc takes the repository's twelve modules, each republished whole through the docs connector, and the
62 passages; then one export brings the copy back into step and the usual guard holds again. Until then
an edit made in the doc builds on text a day behind the repository, which is the cost of leaving it.

## Superseded the same night (addition of 26 December 2026)

Commit `3c3033e2`, pushed at 23:47Z, did the reconciliation this record said was owed: twelve diagrams and four
prose passages were written into the doc, which went to revision 308, and `docs/study_sheet.md` was rebuilt from
that revision's export and view, so the doc and the copy agree. `09c_module_growth_as_decided.png` was re-rendered
from the doc's own source and its registry entry re-stamped at revision 308.

So **the hazard this record was written against is gone**: the copy is once again the doc's export, rebuilding it
from the export no longer deletes anything, and the usual rule in `docs/documentation_process.md` applies without
the exception above. Checked at commit `3c3033e2` just after midnight UTC on 26 December 2026: the copy carries "47 of the 154 open on 25
December 2026", and `experiments/check_study_sheet_diagrams.py` reports every diagram and passage current with what
it depicts.

Two places were settled the other way, in the doc's favour, because the owner wrote them there: the Saturation
checklist item, added in the doc after revision 302 and missing from the copy, and the seed note of the
module-growth diagram, which the owner left in the secondary colour. The five labels and two prose lines this
record names as set on 25 December were made before that commit and stand within it.

The record is kept because it holds the measured account of the divergence, which nothing else does.

## The seed note's colour was not the owner's choice (addition of 26 December 2026)

The addition above, and the message of commit `3c3033e2`, say the owner "left" the module-growth diagram's
seed note in the secondary colour, and so count it among the two places settled in the doc's favour. An
audit of the day's work on 26 December 2026 found that the colour was not a choice of theirs. Reading
`note-seeds` of `docs/study_sheet_figures/sources/28b5ac4a-e053.jsx` at the three commits gives
`fill={quiet}` at `1eda02c2`, before any edit of 25 December; `fill={ink}` at `8e4fc1e4`, the hand edit;
and `fill={quiet}` again at `3c3033e2`. The copy of the widget read out of the doc at 23:29Z on 25
December, before the session's write to it, carries the owner's new text on that note with `fill={quiet}`
unchanged. So the owner rewrote the note's words and left its colour attribute as it stood from before,
and the colour on `main` is that attribute, not a selection. What was settled in the doc's favour on that
note is its text, which is the owner's and which the session's write kept.

The same holds the other way for two labels of `713638b8-497a`. `grow-d` and `stop-a` read `fill={quiet}`
at `1eda02c2` and in the doc before the session's write, and `fill={ink}` at `HEAD`: the owner rewrote
both lines from proposals ("Proposed: seeds at the nodes whose profile norm exceeds every neighbour's",
"Not set: X, what counts as stable, and which epoch's model is kept") into statements of the rulings of 25
December, and left the colour the proposals had carried. The session's write kept their words and changed
the colour. The diagram does not code its two text fills strictly, so neither value contradicted it:
`prune-name` is the primary colour and reads "Proposed", while `reduce-share`, `head-a` and the subtitle
are the secondary colour and are not proposals, so the secondary colour marks aside text rather than an
unruled state, and the key's "Grey dotted" names the dotted strokes of the boxes, not the text. Asked
which the two labels should read, the owner answered "Primary" (26 December 2026), so `main`'s
`fill={ink}` stands and neither label is redrawn. No text of theirs was lost on any of the three.
