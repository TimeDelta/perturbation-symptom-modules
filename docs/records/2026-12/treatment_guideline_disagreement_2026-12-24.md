# Test 2 where the guidelines disagree, 24 December 2026

Status: the record behind decision 9.162's ruling of 24 December 2026 on contrasts that two guidelines draw in
opposite directions. The ruling is the owner's, in his words in section 1; everything else here is this session's
reading. It was read from a clone of `origin/main` at 4333c329, from the docs and configs alone, with no model
source read, under the owner's standing rule of 15 December 2026. Section 3's counts are quoted from the
7 December record and were not reproduced, for the reason section 5 gives.

## 1. What was ruled

On 24 December 2026 the owner ruled how test 2 of decision 9.162 scores a contrast that two
guidelines draw in opposite directions: "Both, leave-out as the primary". The primary reading leaves
such contrasts out of the score and reports their count; the reading that scores each against its
own guideline is reported beside it. This answers the half of question 4 of section 11 of
`treatment_data_precedent_and_sufficiency_2026-12-07.md` that the 17 December ruling on a
guideline's silence left open.

## 2. Why, in the terms the ruling rests on

Keeping both sides of a conflict counts exactly half of it as agreement whatever the model says: the
model's difference in differences for a contrast has one sign, so on a conflicting pair it agrees
with one guideline and disagrees with the other. The conflicts therefore carry no information about
the model and only dilute the score toward chance, and under the `per_guideline` aggregate the two
halves do not fall evenly across guidelines, so they also shift weight between guidelines, which
that aggregate exists to keep even. **This is a session's reading, from the definition of the unit;
it is not a measurement and no run was made for it.**

## 3. What the input holds, and why the ruling changes nothing today

Counts in this section are quoted from the 7 December record, which reports them as the harness's
own over three runs. **They were not reproduced here, because the file they were counted from is on
no reachable ref (section 5).**

On the 5 December input, 73 rows from 17 guidelines over 20 presentations and 35 treatments:

| reading of a guideline's silence | contrasts | conflicting | informative |
|---|---|---|---|
| `missing` — only what a guideline states, **the ruled reading** | 2 | 0 | **1** |
| `below_every_listed` — silence counts as not preferred | 102 | 9 | 90 on 7 presentation pairs |

The one informative contrast under the ruled reading is NICE CG185, olanzapine against quetiapine,
bipolar depression against mania. It comes from one guideline, and one guideline cannot disagree
with itself, so no conflict arises. The nine conflicts of the wider reading are four keys, all
bipolar depression against mania and all involving lithium, where CANMAT/ISBD, NICE CG185 and
VA/DoD do not place lithium alike. They return only if the recoding of option B step 2 adds the
stated "do not offer" rows.

## 4. What the scoring does today

`docs/generated/treatment_guideline_distinctions_synthetic.md`, generated 5 December at commit
c2101477, gives the choice as: "each guideline's contrasts are scored as it draws them, and
contrasts two guidelines draw in opposite directions are counted and reported", with "none built"
in the alternatives column. So the reported reading of the ruling is built and the primary one is
not. Neither that page nor the evaluation module has changed since 5 December (checked by
`git log`), so the page is current for the format and the choices.

## 5. What NICE's terms of 14 December left behind

The owner ruled on 14 December that the guideline record stays off `main`, that the explorer cites
the NICE guidelines without quoting NICE text, and that the exemption from exact quoting be stated;
asked about the backup branch holding the NICE extracts, he answered "i'll delete the backup
branch".

**(a) The sourced input is on no reachable ref.** The CSV and its record were never on `main`
(7 December record, section 11). The one pushed copy was
`backup/2026-12-08/worktree-agent-a73345b3e4eebce00` at `ce21a0cd`. **Checked on the remote on
24 December: that ref is gone, and neither `ce21a0cd` nor `0d9e8533` can be fetched.** The
9 December session inventory records that "The record, CSV, logs and every page's sidecar are on
origin (backup `ce21a0cd`). Only the page bodies are here", in that worktree at `0d9e8533`. So the
record and the CSV survive only in that local worktree, if the machine that made it still holds
it; containers on this project have been replaced since. If it is gone, the 5 December reading of
17 guidelines is re-done before test 2 has any input.

**(b) A sourced row needs a verbatim quote.** The input format makes `quote` required on every
sourced row, rejects a row with an empty required cell, and refuses a file mixing sourced and
synthetic rows. A NICE row cannot carry a quote on `main` under the 14 December ruling, so a sourced
CSV holding NICE rows cannot sit on `main` unless the exemption reaches that column. Nothing on
`main` records whether it does.

**(c) The one answer rests on the source whose text cannot be shown.** The single informative
contrast under the ruled reading of silence is NICE CG185's, so dropping NICE rows to escape (b)
would leave test 2 with no informative contrast at all.

## 6. What this record does not settle

- Whether the 5 December CSV and record still exist. Only the machine holding that worktree can say.
- Whether the sourced CSV is rebuilt, and where it lives given (b) and (c). The owner's.
- The quoting terms of the sixteen non-NICE guidelines; only NICE's were put to him.
- Whether tests 2 and 3 rest on some of the same trials, raised on 16 December and still unchecked.
- No count in section 3 was reproduced here.

## 7. Addition of 25 December 2026: where the sourced table lives

Put the three options of section 5(b) and 5(c) to the owner, they ruled on 25 December 2026, in their own
evening of 24 December: "Keep the table off main and cite it". So test 2's sourced guideline table is
rebuilt off `main` and cited as the graph explorer cites the guidelines it reads, and the exemption
from exact quoting they asked for on 14 December 2026 is not extended to the table's `quote` column.

The two options they turned down, with what each would have bought, so that a later reader does not
reopen the question. Exempting the `quote` column would have kept the table public at the price of
the input format's own rule that every sourced row carries the words it was coded from; their ruling of
04:31Z on 24 December about the eMC, "Anywhere, configs included", points that way for that
publisher, so the two publishers are now handled differently on purpose. Dropping the NICE rows would
have satisfied the terms and left test 2 with no informative contrast at all, NICE CG185's being the
only one under their reading of a guideline's silence of 17 December 2026.

**What it costs, and should be said rather than left to be noticed:** a reader of the repository can
see test 2's score and not the rows behind it. That sits inside the descriptive grading the exam's
combined wording of 16 December 2026 gives tests 2 and 3, and it is a limit of the test rather than a
defect of the score.

**Still open after this**, and the owner's: whether the table is rebuilt at all before the
qualifying exam of 21 January 2027, which needs the 17 guidelines read again, since section 5(a) of
this record finds the 5 December 2026 table on no reachable ref.

## Added 26 December 2026: the machine does not hold the sourced input

(a) of section 3 left the sourced input's fate on whether the
machine that made the worktree still held it. It does not. Checked on the container running on 26 December 2026,
with the repository at `c7a71a0f`:

- `git worktree list` holds two worktrees, `main` and `runs/worktrees/study_volume_2026-12-24`; no directory whose
  name carries `a73345b3e4eebce00` exists anywhere on the disk.
- Neither `0d9e8533` nor `ce21a0cd` is in the object store (`git cat-file -e` fails for both), neither appears in
  any reflog, and `git fsck --lost-found` finds neither dangling.
- All three session-only branches the 9 December inventory names are absent, not just this one:
  `worktree-agent-abd4b2171043eaba3` (the item 37a Nax build) and `contraction-comments-1208` as well. None of the
  four scratch folders that inventory places "on the same disk" (`build_37a_nax_b`, `build_37a_nax_c`,
  `settle_point_1208`, `fable_queue_order_1208`) exists either.
- No guideline CSV, no 5 December record and none of the six VA/DoD PDFs is anywhere on the disk. What `main` holds
  for test 2 is the scoring code (`evaluation/guideline_distinctions.py`, its test and its runner) and the synthetic
  rows the scoring was checked against.

So this is a different container from the one the inventory describes, and the 9 December disk is gone entirely
rather than the one worktree being removed from it. The 73 sourced rows from 17 guidelines, their record and the 49
saved page bodies are on no reachable ref and on no disk this project can read. Nothing was reconstructed or
re-read: whether the 5 December reading is re-done before the 21 January exam is the owner's own open question on
row 9.162, which (a) above already states.

## 9. The table rebuilt, and three rulings of the owner's, 26 December 2026

**Why there was anything to rebuild.** The 5 December sourced table (73 rows, 17 guidelines) is on no surviving ref
and on no disk this project can read. No branch was deleted: the backup branch sets of 8 and 9 December are still on
origin, and none of them holds a non-synthetic guideline rows file; `ce21a0cd` and `0d9e8533` are absent from
origin's objects. The owner's words at 19:44Z on 26 December: "No branches have been deleted", which corrected this
record's earlier reading of his 14 December intention as something done.

**Ruled on 26 December 2026: the table is rebuilt.** His words: "Start the rebuild". The rebuilt table is 100 rows
over 5 guidelines (NICE CG185, NG87 and NG97; CANMAT/ISBD 2018 bipolar; CANMAT 2014 anxiety), 10 presentations and 44
treatments, each row carrying the sentence it was coded from, that sentence's locator, the date it was read and a
copy of the page body. It is in the project folder under the owner's ruling of 25 December, not in the repository.
The repository's own loader takes all 100 rows and rejects none. Under the readings he has ruled (interaction unit,
ordinal coding, `missing` from his 17 December "only what a guideline states") it carries 85 contrasts, 84 of which
can move; the lost table carried 2, of which 1 was informative.

**Ruled on 26 December 2026: a presentation keeps its own symptom set.** His words: "Keep their own symptom sets",
said of NICE NG97's dementia subtypes. The reason this is a ruling and not bookkeeping: a presentation's relief is
read for its `symptom_ids`, so two presentations mapped to the same set are one presentation to the model and every
interaction contrast between them is a tie at exactly zero. Mapped to `cognitive_impairment` alone, all three
dementia subtypes were unreadable by the test. **The sets themselves are a session's proposal and are not ruled:**
Alzheimer's `cognitive_impairment`; Lewy body adding `hallucinations` and `parkinsonism`; frontotemporal adding
`disinhibition_or_impulsivity`, `apathy` and `compulsive_behavior`, from the diagnostic criteria NG97 1.2.12 names.
He ruled the principle three seconds before that list reached him, so a correction to any set is still his.

**Ruled on 26 December 2026: both units are reported.** His words: "Report both units". So test 2 reports the
within-presentation unit beside the interaction unit, which settles one of `guideline_distinctions.py`'s
CHOICE_PROPOSALS. What it buys, and the reason it was put to him: NICE CG185 and CANMAT/ISBD 2018 order four pairs
of mania treatments in opposite directions (haloperidol against lithium, haloperidol against valproate, lithium
against olanzapine, olanzapine against valproate), because CG185 1.5.3 offers the antipsychotics first while CANMAT
3.3.2 puts lithium and divalproex first and downgrades haloperidol and olanzapine on safety. Under the
within-presentation unit those are 4 conflicting contrasts under `missing` and 6 under `below_every_listed`, so his
24 December leave-out ruling acts on something for the first time. Under the interaction unit they do not appear at
all, because each guideline leaves one drug of each pair uncoded in bipolar depression.

**Still open after this.** CANMAT states a within-first-line order for mania that the rows do not code; the dementia
symptom sets above; where the rebuilt table finally lives; and the readout, without which the table cannot be scored
at all, since a sourced run needs a trained model's readout and the confirmatory build waits on 9.165.

## 10. Addition of 26 December 2026: the 9 December inventory's push claim

This was written to sit at the end of section 9's "Why there was anything to rebuild" paragraph, and reads as its
continuation. It stands here instead because section 9 was already committed when it arrived, and this record is
append-only: the guard refuses an edit to committed text and names the remedy, a dated addition. Only this
paragraph is the session's; the rest is as it was sent.

**The 9 December inventory's push claim is the unsupported one.** origin/backup/2026-12-08/treatment-diff-tests-2-3-2026-12-05
is still on origin, tip 8834e2c1, and the only commits on it touching a guideline file are 801059d6 and 6b020a51,
both the scoring checked on synthetic inputs: it carries the scoring module, its test, the runner and the synthetic
rows, and no sourced rows file. No commit on any ref records such a push. So the owner's "No branches have been
deleted" and the surviving refs agree with each other, and the inventory's claim that the CSV and record sat on
origin at ce21a0cd has nothing behind it. Two readings of that stay open, and origin's reflogs are not visible from
here, so neither can be chosen: the push may never have happened, or the commit may have sat on a ref later
force-updated rather than deleted, which would leave the branch alive and the commit unreachable exactly as it is
found. Checked in a fresh clone against origin on 26 December 2026.

## 11. Added 26 December 2026: the backup branch was never pushed

This answers the question section 10 left open, and supersedes its closing sentence that neither reading could be
chosen. Only this paragraph and the section's number are the session's; the rest is as it was sent.

Section 9 says no branch was deleted, and row 9.162 said the NICE extracts' copy sat on
`backup/2026-12-08/worktree-agent-a73345b3e4eebce00` (commit `ce21a0cd`), "pushed on 8 December 2026". Origin carries 18
`worktree-agent` branches from that 8 December set and 84 backup refs in all, and that branch is not among them; no
commit on any ref records such a push; and the one backup branch carrying the test 2 work,
`backup/2026-12-08/treatment-diff-tests-2-3-2026-12-05` (tip `8834e2c1`), holds the scoring module, its test, the
runner and the synthetic rows, and no sourced rows file. Asked which of the two readings it was, the owner answered:
"It never went up". So the branch was never pushed, nothing was deleted, and both the 9 December inventory and row
9.162 were wrong to place the record and the CSV on origin. Checked in a fresh clone against origin on 26 December
2026.

## 12. Added 27 December 2026: the three readings section 9 left open

Section 9 left three readings to the owner. He settled all three on 27 December 2026, in his own words.

**"Code the order".** CANMAT's within-line order for acute mania is coded. Its eight first-line agents carry tiers 1
to 8 in the order its text lists them, lithium, quetiapine, divalproex, asenapine, aripiprazole, paliperidone,
risperidone and cariprazine, on its sentence in 3.3.2, "we recommend that the agents listed first in the text and
placed higher in Table 12 be tried first, in the order listed", with lithium named first; its four second-line agents
sit below all eight. Twelve rows changed, each carrying that reason, and the loader still takes all 100. Measured
before and after: the disagreements with NICE under the within-presentation unit with `missing` go from 4 pairs to 7,
the three that join being lithium against quetiapine, lithium against risperidone and risperidone against valproate,
because CANMAT's order puts lithium above both while CG185 1.5.3 offers quetiapine and risperidone first and lithium
only at 1.5.5; interaction contrasts fall from 85 to 81, since an ordered pair in mania no longer matches a flat pair
in bipolar depression. Two limits the ruling does not remove: CANMAT's sentence calls the eight of "comparable
efficacy" and lets the order yield to patient-specific reasons, so the rank is softer than a line label, and the
sentence sits in the mania section and points at its Table 12, so bipolar depression's first line stays flat.

**"They stand".** The three dementia symptom sets stand as proposed: Alzheimer's `cognitive_impairment`; Lewy body
adding `hallucinations` and `parkinsonism`; frontotemporal adding `disinhibition_or_impulsivity`, `apathy` and
`compulsive_behavior`. He ruled this after being told that NG97 names the diagnoses and nothing about their features,
so the sets come from each subtype's diagnostic criteria rather than from the guideline's own words, and that all 10
of NG97's contrasts rest on them.

**"Leave it in the project folder".** The rebuilt table stays off `main`, as his 25 December ruling had it. What was
checked before he ruled: the scorer rejects every row whose `quote` is empty, all 100 of them, so no quote-free copy
of the table can be scored and a copy in the repository would publish 100 sentences from NICE and from Wiley's CANMAT
paper; `saved_copy` is optional, so the saved page bodies need go nowhere either way. The loss of the 5 December table
is no argument the other way, since section 11 records that its branch was never pushed.

With these, the rebuilt table's readings are settled. What test 2 still waits on is the model readout, without which
nothing can be scored: a sourced run needs a trained model's readout and the confirmatory build waits on 9.165.

Nothing else here needs the repository to change: the table itself stays in the project folder, which is what the last
of the three settles.
