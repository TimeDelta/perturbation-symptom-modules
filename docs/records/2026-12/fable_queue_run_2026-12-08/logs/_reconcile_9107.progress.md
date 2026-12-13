# Progress log: reconcile the three scratch briefs to the owner's 9.107 ruling (7 December 2026; Opus 4.8; editing briefs, not research)

## The reconciliation this pass makes

A previous writer rewrote P5 and P7 after reading the committed `records-partD-1207` / `partD_drafts/final_wording.md`,
which records the owner's answer 17 as "what pushback?" = not understood = all of decision 9.107 pending. That
committed record is **stale**: it predates the owner's later words of the same evening (7 December 2026). The correct
reading, from the owner's exact quotes in order:

1. "17 what pushback?" (owner had not followed the session's pushback)
2. the session restated the pushback
3. "17 oh. that has to be allowed as a perturbation" -> RULES 9.107 (a): a clearing-enzyme allele seeded together with
   a medication is ADMITTED as a study perturbation, not a comparative check only.
4. "and metabolizer status standing for a genotype is questionable. queue it for a fable pass" -> 9.107 (c) QUEUED.
5. (later follow-up list) "Q1 on by default, reported together and separately" -> 9.107 (a) is ON BY DEFAULT in the
   confirmatory model (amends preregistration item 23, where combined perturbations are a per-run data path, not a
   default); results reported both with the combined perturbations in the loss and as a separate breakout.
6. "Q4 source the symptoms" -> the combined perturbation carries the symptom a source reports in the poor-metaboliser
   subgroup, not only the medication's own positives; this sourcing is Fable work folded into P5 and P7.

So: (a) RULED admitted and on by default; (b) RULED ("i) yes", confirmatory graph becomes the enzymes variant,
amendment item 37k); (c) QUEUED for a Fable pass, owner questions it, NO lean recorded; Q4 confirms sourcing the
subgroup symptoms.

Scope: only the three SCRATCH files (P7, P5, README). Do NOT edit any committed file or git branch. The session
separately drafts the 9.107 decision-row update and the item 23 amendment and shows the owner. Leave P1, P2, P3, P4,
P6 untouched. Wording: "medication" not "drug" in prose (file names/ids keep their spelling); they/them; no serial
comma.

## Steps

- Step 1. Read all three target files and the latest writer's progress log
  (`_writer_1207_late.progress.md`). Confirmed the stale reading is woven through P7 (retitled "(held)... all of
  9.107 is pending"), P5 (states 9.107 pending, "edges silent", "Not in this pass: combined-perturbation labels") and
  README (P5 line, "Held, not gating" P7 section, order line 71, "Not for the passes" heading). Plan set above. Next:
  rewrite P7, then P5, then README; append here after each.

- Step 2. Rewrote P7 (full Write). New title line: "# P7 (Fable). 9.107 (c): may metaboliser status stand for a
  genotype?" — removed "(held)" and "all of 9.107 is pending". P7 is now a queued Fable pass. Added: standard
  progress-log/restarted-pass boilerplate; a "9.107 state this pass runs under (context; do not re-rule)" section
  ((a) admitted + on by default, Q1 amends preregistration item 23; (b) enzymes variant "i) yes", item 37k; (c)
  queued, no lean) with the explicit note that final_wording.md is stale on 9.107 and that committed files/branches
  are not edited (session drafts the row + item 23 amendment); a "what is already read (with paths)" section; the
  (c) question; the Q4 combined-perturbation symptom-label sourcing (poor-metaboliser subgroup), shared with P5; the
  candidate sources for (c); the named CLAUDE.md source rules; what to return; a stop rule with "do not rule 9.107
  (c) yourself". Next: P5.
- Step 3. Fixed P5 by targeted edits (kept its main job: expand clearing-enzyme table coverage — CYP3A4, CYP1A2, the
  UGTs; weigh CPIC's 56 pairs; keep the 23 FDA edges; bring contradictions to the owner after Fable consults
  sources). Changed: the "Decision 9.107 is not touched" paragraph -> "9.107 is ruled ((a) admitted + on by default,
  Q1/item 23; (b) enzymes variant; (c) queued to P7); committed record stale; do not edit committed files"; the
  rebuild-waits "silent" clause -> edges live in the on-by-default combined perturbation; the "What is settled, and
  what is open" heading -> "settled and ruled", dropped the stale `final_wording.md A1` citation; the "Open with the
  owner (all of 9.107 pending)" bullet -> "Ruled ... for context (do not re-rule)"; the "Not in this pass:
  combined-perturbation labels" section -> "Folded in: the combined-perturbation symptom labels (Q4)" cross-referring
  P7; added a Q4 output bullet to "What to return"; added do-not-re-rule-9.107 / do-not-edit-committed to the stop
  rule. Stale-term scan clean (remaining "silent"/"what pushback" hits are in corrected context or unrelated "label
  is silent"). Next: README.

- Step 4. Fixed README (left P1, P2, P3, P4, P6 lines untouched). Changed: the P5 line ("9.107 is not touched: all
  pending" -> "(a) admitted + on by default (Q1), (b) enzymes variant, (c) queued to P7; edges live; P5 folds in Q4
  sourcing"); section heading "Held, not gating" -> "Queued, not gating" and the P7 entry ("Held, all pending" ->
  "queued for a Fable pass; (a)/(b) ruled context; sources Q4 subgroup symptoms shared with P5; brings options on
  (c); does not gate the rebuild"); order step 4 ("P7 only if the owner rules or queues 9.107" -> "9.107 (c) is
  queued; runs after the gating passes, not gating"); "Not for the passes" heading ("when the owner's Part C and
  9.107 answers land" -> "when Part C lands and the 9.107 row is recorded"); "State, for a restarted pass" -> added
  that final_wording.md is stale on 9.107 and P5/P7 carry the corrected reading. Also fixed one pre-existing serial
  comma in P5's "So the task is" summary ("...one source, and bring..." -> "...one source and bring..."). Verified:
  no "drug" in prose (only file names/ids/relations/column names); no gendered pronouns; no serial comma before the
  last item of a 3+ list in new prose. Done.
