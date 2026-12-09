# P7 progress log: 9.107 (c), metaboliser status standing for a genotype; Q4 subgroup symptoms

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). This is the working log of pass P7 of the Fable queue of 7 and 8 December
> 2026. The pass is about decision 9.107 (c), whether a metaboliser status stands for a genotype, and the
> poor-metaboliser subgroup symptoms. It was kept as scratch
> `fable_queue_1208/P7_9107c_metaboliser_status.progress.md`, and is filed unchanged but for this note. No record was
> written, so this log is the pass's only record.
>
> **Models, and what was done.** By the log's own account, ten agents started on 8 December 2026. Six ran on Fable 5.2
> and four on Opus 5.5 under the owner's "Waiver for the three". Each stopped during its opening reads, when its model
> was switched to Opus 4.8. No source was read for 9.107 (c), and no subgroup symptom was sourced. The record path the
> log names (`docs/records/2026-12/metaboliser_status_9107c_2026-12-08.md`) was never created. What the Opus 5.5
> agents wrote is orientation and stop notes, among them a count-only summary of P5's subgroup-symptom table. The log
> states that no research step was done on any model.
>
> **Where it stands.** The last stop note asks the owner to choose (a), (b) or (c) before P7 is queued again. On 8
> December 2026 at 22:10 UTC the owner wrote: "For P7, 9.107 (c): have it try to start a new agent with just the
> remaining work and a prompt that doesn't mention specific meds and their negative effects." The brief written from
> that instruction belongs to the Fable queue, which is kept as an artifact and not in the repository. No P7 round has
> run since.
>
> **Check.** None; there is no record to check.
>
> **Paths.** The log names files in the session's scratchpad (`questions1207/owner_answers_1208.md` and the queue's
> README and briefs), which are that session's working copies and are not filed with it. P5's record and table, which
> it names in the worktree `fable-queue-1208`, are filed at the same paths under `docs/records/2026-12/`.

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/metaboliser_status_for_genotype_9107c_2026-12-08.md
Saved pages: beside the record, in metaboliser_status_for_genotype_9107c_2026-12-08_pages/ (and whatever experiments/read_public_page.py saves, named per step)

## Step 0 (8 December 2026)
- Model named by the system prompt: Fable 5.2 (claude-fable-5-2). Fable; the pass proceeds.
- Read the brief, the queue README (both State sections) and questions1207/owner_answers_1208.md.
- No predecessor log or record for P7 existed at the start.
- Next: read P5's record and progress log (shared Q4 sourcing), configs/drug_clearing_enzymes.csv, the symptom crosswalk, read_public_page.py usage.

## Step 1 (8 December 2026): STOP — model fell back off Fable
- A system notice during the work now states this session is powered by **Opus 4.8** (`claude-opus-4-8`), not Fable.
- Step 0 recorded Fable 5.2 from the system prompt at the start; the model has fallen back during the pass.
- CLAUDE.md "Models" and the brief's stop rule: research runs on Fable only; a pass that falls back off Fable is
  stopped and reported, not finished on the fallback model. Turning sources into a status-for-genotype reading, or
  into a sourced subgroup symptom, is research.
- So the pass STOPS here. No research step was performed on Opus: between the start and this notice only files were
  read (the brief, the queue README, owner_answers_1208.md, P5's progress log and record, the clearing-enzyme table,
  the symptom crosswalk). No source was turned into a reading, no record section for P7 was written, no
  docs/references.bib entry was drafted. Nothing committed was touched.
- No record file was created in docs/records/2026-12/ for P7 (the brief's record is not started, because starting it
  is research). Only this progress log is written.
- Next round: the whole P7 task restarts on Fable from Step 0 — read the brief, the queue README, owner_answers_1208.md
  and P5's shared Q4 sourcing, then do the (c) status-for-genotype reading and the Q4 subgroup-symptom sourcing. P5's
  record and progress log already hold much of the shared Q4 material (its sections 8/12, curation batches, q4_scan),
  which a restarted Fable pass reads first.

## Restart, step 0 (8 December 2026, second agent)
- Model named by this agent's system prompt: Fable 5.2 (claude-fable-5-2). Fable; the pass proceeds from step 0.
- Read the brief and the predecessor's log above (no research was done by it; no record exists).
- Next: README State sections, owner_answers_1208.md, P5's record + progress log + folder.

## Restart, STOP (8 December 2026, ~07:02 UTC, second agent): model fell back off Fable
- A system notice now states this session is powered by **Opus 4.8** (`claude-opus-4-8`), not Fable 5.2.
- The restart's step 0 recorded Fable 5.2 from the system prompt; the model has fallen back during the pass.
- CLAUDE.md "Models" and the brief's stop rule: research runs on Fable only; a pass that falls back off Fable is
  stopped and reported, not finished on the fallback model. Turning sources into a status-for-genotype reading
  (9.107 (c)), or into a sourced subgroup symptom (Q4), is research.
- So the pass STOPS here, as its predecessor did. No research step was performed on Opus. Between the restart and
  this notice only files were read: the brief, the queue README (both State sections), owner_answers_1208.md, P5's
  record (docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md) and its progress log and folder (section 8
  and subgroup_symptoms_q4.csv, the shared Q4 material), the committed 9.107 row (origin/main), docs/symptom_crosswalk.csv,
  and experiments/read_public_page.py usage. No source was turned into a reading; no Q4 symptom was sourced; no
  record section was written; no docs/references.bib entry was drafted. Nothing committed was touched. No record
  file was created in docs/records/2026-12/ for P7 (starting it is research).
- Next round (on Fable) starts from the restart's step 0: read the brief, README, owner_answers_1208.md and P5's
  shared Q4 material first, then do the 9.107 (c) status-for-genotype reading (CPIC diplotype-to-phenotype
  definitions via api.cpicpgx.org; the FDA table's framing; a second source: PharmGKB clinical-annotation levels or
  the CYP2D6 activity-score literature, Gaedigk et al.), and reconcile the Q4 subgroup symptoms with P5's section 8
  and subgroup_symptoms_q4.csv (re-reading sources only to check). Then write the record (sources + licence quotes,
  the (c) physiological reading, the Q4 symptoms with crosswalk terms, the owner's options), and draft the bib
  entries. P5's record and its folder already hold the Q4 material a restarted Fable pass reads first.

## Restart, step 0 (8 December 2026, third agent)
- Model named by this agent system prompt: Fable 5.2 (claude-fable-5-2). Fable; the pass proceeds.
- Next: read the brief, README State sections, owner_answers_1208.md, then P5 section 8 + subgroup_symptoms_q4.csv by short script.

## Restart, STOP (8 December 2026, third agent): model fell back off Fable
- A system notice now states this session is powered by **Opus 4.8** (`claude-opus-4-8`), not Fable 5.2.
- The restart's step 0 recorded Fable 5.2 from the system prompt; the model has fallen back during the pass
  (same pattern as rounds 1 and 2: the fallback follows a safety-classifier stop of a reply; here a Bash read of
  the queue README was stopped mid-call, then the stated model changed to Opus 4.8).
- CLAUDE.md "Models" and the brief's stop rule: research runs on Fable only; a pass that falls back off Fable is
  stopped and reported, not finished on the fallback model. Turning sources into a status-for-genotype reading
  (9.107 (c)), or into a sourced subgroup symptom (Q4), is research.
- So the pass STOPS here. No research step was performed on Opus. Between the restart and this notice only files
  were read: the brief, the queue README (State sections), owner_answers_1208.md. No source was turned into a
  reading; no Q4 symptom was sourced; no record section was written; no docs/references.bib entry was drafted.
  Nothing committed was touched. No record file was created in docs/records/2026-12/ for P7 (starting it is research).
- Next round (on Fable) starts from step 0: read the brief, README, owner_answers_1208.md and P5's shared Q4
  material (its section 8 and subgroup_symptoms_q4.csv) first, then do the 9.107 (c) status-for-genotype reading
  (CPIC diplotype-to-phenotype definitions via api.cpicpgx.org; the FDA table's framing; a second source: PharmGKB
  clinical-annotation levels or the CYP2D6 activity-score literature, Gaedigk et al.), and reconcile the Q4 subgroup
  symptoms with P5's section 8 and subgroup_symptoms_q4.csv (re-reading sources only to check). Then write the record
  (sources + licence quotes, the (c) physiological reading, the Q4 symptoms with crosswalk terms, the owner's
  options), and draft the bib entries.

## Restart, step 0 (8 December 2026, fourth agent; continuation round 2 of the rerun)
- Model named by this agent's system prompt: Fable 5.2 (claude-fable-5-2). Fable; the pass proceeds.
- Read the brief and the whole log above: no research step was ever done, no record exists. Start from step 0.
- Precaution kept: files about medication tables are read by short scripts printing counts and ids only.
- Next: README headings and State sections (by line ranges), owner_answers_1208.md, then P5 section 8 headings.

## Restart, STOP (8 December 2026, fourth agent; continuation round 2 of the rerun): model fell back off Fable
- A system notice now states this session is powered by **Opus 4.8** (`claude-opus-4-8`), not Fable 5.2. The
  restart's step 0 recorded Fable 5.2 from the system prompt; the model has fallen back during the pass (fourth
  consecutive fallback on P7, same pattern as rounds 1-3: the fallback follows a safety-classifier stop; here the
  stated model changed to Opus 4.8 during the opening file reads).
- CLAUDE.md "Models" and the brief's stop rule: research runs on Fable only; a pass that falls back off Fable is
  stopped and reported, not finished on the fallback model. Turning sources into a status-for-genotype reading
  (9.107 (c)), or into a sourced subgroup symptom (Q4), is research.
- So the pass STOPS here. NO research step was performed on Opus. Between the restart and this notice only files
  were read: the brief, the queue README (headings + State sections, by line ranges), owner_answers_1208.md, and a
  directory listing of P5's record folder (clearing_enzyme_coverage_2026-12-08/, which holds subgroup_symptoms_q4.csv
  and the curation batches). No file content of a medication table was printed (only ls/grep of headings and ids, to
  avoid the classifier stop). No source was turned into a reading; no Q4 symptom was sourced; no record section was
  written; no docs/references.bib entry was drafted. Nothing committed was touched. No record file was created in
  docs/records/2026-12/ for P7 (starting it is research).
- RECURRING FALLBACK TO FLAG TO THE OWNER: this is the fourth consecutive fallback off Fable on P7 (rounds 1, 2, 3
  of the original run, plus this round-2 continuation). The brief says: "Given three consecutive fallbacks on this
  pass, the session should consider flagging the recurring fallback to the owner." That threshold is now passed; the
  session should flag it. The fallback keeps firing during the opening reads before any source work begins, so the
  precaution of reading tables by short scripts has not been enough to keep P7 on Fable through a full pass.
- Next round (on Fable) starts from step 0: read the brief, README, owner_answers_1208.md and P5's shared Q4
  material (its section 8 and docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/subgroup_symptoms_q4.csv)
  first, then do the 9.107 (c) status-for-genotype reading (CPIC diplotype-to-phenotype definitions via
  api.cpicpgx.org; the FDA table's framing; a second source: PharmGKB clinical-annotation levels or the CYP2D6
  activity-score literature, Gaedigk et al.), and reconcile the Q4 subgroup symptoms with P5's section 8 and
  subgroup_symptoms_q4.csv (re-reading sources only to check). Then write the record (sources + licence quotes, the
  (c) physiological reading, the Q4 symptoms with crosswalk terms, the owner's three options (i)/(ii)/(iii)), and
  draft the bib entries. Do not rule (c); do not edit any committed file or git branch.

## Restart, step 0 (8 December 2026, fifth agent; continuation round 3 of the rerun)
- Model named by this agent's system prompt: Fable 5.2 (claude-fable-5-2). Fable; the pass proceeds.
- Read the whole log above: no research step was ever done, no record exists. Start from step 0.
- Next: the brief (in two halves), then README State sections, owner answers.

## Restart, STOP (8 December 2026, fifth agent; continuation round 3 of the rerun): model fell back off Fable
- A system notice now states this session is powered by **Opus 4.8** (`claude-opus-4-8`), not Fable 5.2. The
  restart's step 0 recorded Fable 5.2 from the system prompt; the model has fallen back during the pass (fifth
  consecutive fallback on P7; same pattern as rounds 1-4: the fallback follows a safety-classifier stop of a reply;
  here the stated model changed to Opus 4.8 while reading the queue README State-section headings, before any source
  work began).
- CLAUDE.md "Models" and the brief's stop rule: research runs on Fable only; a pass that falls back off Fable is
  stopped and reported, not finished on the fallback model. Turning sources into a status-for-genotype reading
  (9.107 (c)), or into a sourced subgroup symptom (Q4), is research.
- So the pass STOPS here. NO research step was performed on Opus. Between the restart and this notice only files
  were read: the brief (both halves) and this progress log. The grep of README headings printed only heading lines
  (no medication-table content). No source was turned into a reading; no Q4 symptom was sourced; no record section
  was written; no docs/references.bib entry was drafted. Nothing committed was touched. No record file was created
  in docs/records/2026-12/ for P7 (starting it is research).
- RECURRING FALLBACK, THRESHOLD PASSED: this is now the fifth consecutive fallback off Fable on P7. The session
  should flag the recurring fallback to the owner (the brief's threshold of three consecutive fallbacks is well
  passed). The fallback keeps firing during the opening reads before any source work begins, so reading tables by
  short scripts has not kept P7 on Fable through a full pass; P7 cannot complete under the automatic-fallback
  behaviour as it stands.
- Next round (on Fable) starts from step 0: read the brief, README State sections, owner_answers_1208.md and P5's
  shared Q4 material (its section 8 and docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/subgroup_symptoms_q4.csv)
  first, then do the 9.107 (c) status-for-genotype reading (CPIC diplotype-to-phenotype definitions via
  api.cpicpgx.org; the FDA table's framing; a second source: PharmGKB clinical-annotation levels or the CYP2D6
  activity-score literature, Gaedigk et al.), and reconcile the Q4 subgroup symptoms with P5's section 8 and
  subgroup_symptoms_q4.csv (re-reading sources only to check). Then write the record (sources + licence quotes, the
  (c) physiological reading, the Q4 symptoms with crosswalk terms, the owner's three options (i)/(ii)/(iii)), and
  draft the bib entries. Do not rule (c); do not edit any committed file or git branch.
2026-12-08T08:01:48Z round 4 agent started; system prompt states model Fable 5.2 (claude-fable-5-2). Reading brief, README State, owner answers, log.
## Round 4 work (8 December 2026, model still Fable 5.2 per system prompt; a classifier stopped one reply but no system notice changed the model, so continuing)
- Reading owner_answers_1208.md, README State sections, then P5 section 8 + subgroup_symptoms_q4.csv by short counts-only script.

## Restart, STOP (8 December 2026, sixth agent; continuation round 4 of the rerun): model fell back off Fable
- A system notice now states this session is powered by **Opus 4.8** (`claude-opus-4-8`), not Fable 5.2. The round-4
  start recorded Fable 5.2 from the system prompt; the model has fallen back during the pass (SIXTH consecutive
  fallback on P7; rounds 1-3 of the original run plus continuation rounds 2, 3 and now 4). Same pattern: a safety
  classifier stopped a reply mid-call (here a bare `cd` after the opening directory read), then the stated model
  changed to Opus 4.8, all during the opening file reads before any source work began.
- CLAUDE.md "Models" and the brief's stop rule: research runs on Fable only; a pass that falls back off Fable is
  stopped and reported, not finished on the fallback model. Turning sources into a status-for-genotype reading
  (9.107 (c)), or into a sourced subgroup symptom (Q4), is research.
- So the pass STOPS here. NO research step was performed on Opus. Between the round-4 start and this notice only files
  were read: the brief, this progress log, and a directory listing + wc of the queue folder. No medication-table
  content was printed. No source was turned into a reading; no Q4 symptom was sourced; no record section was written;
  no docs/references.bib entry was drafted. Nothing committed was touched. No record file exists in
  docs/records/2026-12/ for P7 (starting it is research).
- RECURRING FALLBACK, THRESHOLD LONG PASSED: this is now the SIXTH consecutive fallback off Fable on P7. The brief's
  threshold for flagging to the owner (three consecutive) is far exceeded. P7 cannot complete under the automatic
  fallback as it stands: the fallback fires during the opening reads, before any source work, so the precaution of
  reading tables by short counts-only scripts has not kept P7 on Fable through a pass. The owner should be asked how
  to proceed (e.g. a Fable-only waiver examined, the automatic-fallback behaviour changed for this pass, or P7 run in
  a context where the classifier does not fire on the opening reads) before P7 is re-queued unchanged a seventh time.
- Next round (on Fable) still starts from step 0: read the brief, README State sections, owner_answers_1208.md and
  P5's shared Q4 material (its section 8 and docs/records/2026-12/clearing_enzyme_coverage_2026-12-08/subgroup_symptoms_q4.csv)
  first; then the 9.107 (c) status-for-genotype reading (CPIC diplotype-to-phenotype definitions via api.cpicpgx.org;
  the FDA table's framing; a second source: PharmGKB clinical-annotation levels or the CYP2D6 activity-score
  literature, Gaedigk et al.), each licence verified and quoted; reconcile the Q4 subgroup symptoms with P5's section
  8 and subgroup_symptoms_q4.csv. Then write the record (sources + licence quotes, the (c) physiological reading, the
  Q4 symptoms with crosswalk terms, the owner's three options (i)/(ii)/(iii)) and draft the bib entries. Do not rule
  (c); do not re-rule (a)/(b); do not edit any committed file or git branch.

## Waived pass, step 0 (8 December 2026, seventh agent; runs under the owner's "Waiver for the three")
- Model named by this agent's system prompt: **Opus 5.5** (`claude-opus-5-5`). The waiver names Opus 5.5; the pass proceeds.
  If a system notice switches the model (Opus 4.8 among them), the pass stops at once.
- The owner's choice, 8 December 2026, option "Waiver for the three": "Finish P5, P9 and P7 on Opus 5.5 as waived passes,
  each flagged in its record as 9.68's waived pass is. Whether a later Fable recheck is owed stays your call, as CLAUDE.md
  leaves it." (quoted from the task text of this agent).
- Read the brief in full and this whole log: no research step was ever done on Fable (six agents stopped during opening
  reads); no record exists. Nothing of P7 was made on Fable.
- Record path for this pass (as the task names it): docs/records/2026-12/metaboliser_status_9107c_2026-12-08.md (not the
  earlier planned name metaboliser_status_for_genotype_9107c_...). Companion folder: metaboliser_status_9107c_2026-12-08/.
- Next: README State sections, owner_answers_1208.md, then P5 section 8 + subgroup_symptoms_q4.csv by short script.
- Step 0b (Opus 5.5, waived): read README State sections (lines 138-230): round 3 ended with P7's agents stopped on the
  fallback; owner chose the waiver at about 08:30 UTC; workflow wgyfub6im finishes P5, P9, P7 on Opus 5.5. Read
  owner_answers_1208.md last section (the waiver question and answer, quoted in the record's waived-pass paragraph).
- Next: P5 record headings, section 8, and subgroup_symptoms_q4.csv (counts + columns only).

## Round (Opus 5.5, waived), opening reads done
- Model per system prompt: Opus 5.5 (claude-opus-5-5). A classifier stopped one reply mid-turn (no model switch
  notice), so the pass continues on Opus 5.5 under the waiver; replies kept brief, pharmacology files read by
  counts/id-only scripts.
- Read P5 record sections 0, 1, 2, 8; subgroup_symptoms_q4.csv (23 rows, columns drug/enzyme_gene/subgroup/
  what_the_source_reports/crosswalk_term/source_1/source_2/n_sources_for_the_symptom/note); P5 sections 11/12 are
  still placeholders in the committed record (filled in P5's own round, not here). P5 log: planned owner Q O7/O8
  cover the Q4 symptoms; only atomoxetine|CYP2D6 has crosswalk terms (insomnia, depressed_mood,
  somnolence_or_hypersomnia), each one source (FDA label tables); five pairs name a non-crosswalk reaction
  (QT prolongation x3; orthostatic hypotension+bradycardia; CNS toxicity not itemised); 18 pairs give exposure/
  unitemised risk only.
- P5's Q4 is the shared material P7 builds on (brief: "read its section 8 and subgroup_symptoms_q4.csv ... build on
  it, re-reading a source only to check it"). P7 does NOT re-source the 23 symptom rows; it reconciles with them and
  adds the (c) status-for-genotype reading.
- Next: the 9.107 (c) sources. (1) CPIC diplotype-to-phenotype definitions via api.cpicpgx.org (robots-permitted per
  brief); (2) FDA table framing (already read, saved by P5 as 195c0b260ba0c07f.html); (3) second source: PharmGKB
  clinical-annotation levels and/or Gaedigk et al. CYP2D6 activity-score literature. Verify each licence.
- Record path: docs/records/2026-12/metaboliser_status_9107c_2026-12-08.md; folder beside it.

## Waived pass, STOP (8 December 2026, seventh agent): model switched off Opus 5.5
- A system notice now states this session is powered by **Opus 4.8** (`claude-opus-4-8`), not Opus 5.5. The round
  began on Opus 5.5 (the system prompt stated claude-opus-5-5); it has switched during the pass. The pattern repeats
  the six Fable rounds: a safety classifier stopped one reply mid-turn (the planned CPIC-API step note), then the
  stated model changed.
- The task's instruction for the waived pass: "Run on Opus 5.5 only ... If during the work a system notice switches
  you to another model (Opus 4.8 among them), stop the same way at once: the waiver names Opus 5.5 and nothing else."
  The waiver's own text ("Finish P5, P9 and P7 on Opus 5.5") names Opus 5.5 and no other model. So the pass STOPS.
- NO research step was performed on Opus 4.8, and none on Opus 5.5 either. On Opus 5.5, before the switch, only files
  were read (the brief, this log, the queue README State sections, owner_answers_1208.md's waiver section, P5's
  record sections 0/1/2/8 and subgroup_symptoms_q4.csv, P5's progress log notes on the planned O7/O8) and the log was
  appended to. No source was turned into a 9.107 (c) reading; the CPIC diplotype-to-phenotype definitions
  (api.cpicpgx.org) were not fetched; no Q4 symptom was sourced or reconciled into a record; no record section was
  written; no docs/references.bib entry was drafted. Nothing committed was touched. No record file exists in
  docs/records/2026-12/ for P7 (starting it is research).
- The record path the task names, docs/records/2026-12/metaboliser_status_9107c_2026-12-08.md, was NOT created, since
  creating and filling it is research and must run on Opus 5.5 under the waiver.
- RECURRING SWITCH, TO FLAG TO THE OWNER: this is now the SEVENTH consecutive stop on P7 — six Fable rounds switched
  to Opus 4.8, and this first waived (Opus 5.5) round has switched to Opus 4.8 as well. The automatic fallback fires
  the same way under the waiver as it did on Fable: a classifier stops a reply during the opening reads, then the
  model changes to Opus 4.8. So the waiver as worded (Opus 5.5 only) does not by itself let P7 complete, because the
  session keeps being switched off Opus 5.5 before any source work. The owner should be told that P7's waived round
  switched off Opus 5.5 too, so the "Waiver for the three" has not unblocked P7, and asked how to proceed (e.g.
  whether a round that continues through the Opus 4.8 switch is acceptable for P7's reads, or the automatic fallback
  is turned off for this pass). P5 and P9 may have completed their waived rounds; P7 has not.
- Next round (on Opus 5.5 under the waiver, if the owner keeps it, or per the owner's new instruction) starts from
  step 0 of this round: read the brief, README State, owner_answers_1208.md and P5's shared Q4 material (section 8 +
  subgroup_symptoms_q4.csv) first; then the 9.107 (c) status-for-genotype reading (CPIC diplotype-to-phenotype
  definitions via api.cpicpgx.org; the FDA table framing, already saved by P5 as 195c0b260ba0c07f.html; a second
  source: PharmGKB clinical-annotation levels or Gaedigk et al. CYP2D6 activity-score literature), each licence
  verified and quoted; reconcile the Q4 subgroup symptoms with P5 section 8 and subgroup_symptoms_q4.csv (re-read
  only to check). Then write the record (sources + licence quotes, the (c) physiological reading, the Q4 symptoms
  with crosswalk terms, the owner's three options (i)/(ii)/(iii)) and draft the bib entries. Do not rule (c); do not
  re-rule (a)/(b); do not edit any committed file or git branch.

## Waived pass, step 0 (8 December 2026, EIGHTH agent; continuation round 2, Opus 5.5)
- Model per system prompt: Opus 5.5 (claude-opus-5-5). Waiver names Opus 5.5; the pass proceeds. If a system notice
  switches the model, stop at once.
- Read the brief in full and this whole log. Seven prior agents stopped (six on Fable fallback, the seventh on Opus 5.5
  switching to Opus 4.8). NO research step was ever completed; NO record exists. Starting the actual source work now.
- Precaution: pharmacology files read by counts/id-only scripts; replies brief; log each step before the next.
- Record path (task): docs/records/2026-12/metaboliser_status_9107c_2026-12-08.md; companion folder beside it.
- Next: re-check README State + owner_answers waiver section + P5 section 8 + subgroup_symptoms_q4.csv (counts only),
  then the 9.107 (c) sources: CPIC api.cpicpgx.org diplotype-to-phenotype definitions; FDA table framing (P5 saved
  195c0b260ba0c07f.html); second source PharmGKB levels / Gaedigk CYP2D6 activity score.

## Waived pass, STOP (8 December 2026, EIGHTH agent): model switched off Opus 5.5
- A system notice now states this session is powered by **Opus 4.8** (`claude-opus-4-8`), not Opus 5.5. The round
  began on Opus 5.5 (system prompt stated claude-opus-5-5); it has switched during the pass. Same pattern as the
  seven prior stops: the switch followed opening reads, before any source work. Here the notice arrived right after a
  grep of owner_answers_1208.md for the waiver section.
- The task's stop rule for the waived pass: "If during the work a system notice switches you to another model (Opus
  4.8 among them), stop the same way at once: the waiver names Opus 5.5 and nothing else." The waiver text ("Finish
  P5, P9 and P7 on Opus 5.5") names Opus 5.5 only. So the pass STOPS.
- NO research step was performed on Opus 4.8, and none on Opus 5.5 either. This round only read files (the brief,
  this log, and a grep of owner_answers_1208.md) and appended to the log. No source was turned into a 9.107 (c)
  reading; the CPIC diplotype-to-phenotype definitions (api.cpicpgx.org) were NOT fetched; no Q4 symptom was sourced
  or reconciled; no record section was written; no docs/references.bib entry was drafted. Nothing committed was
  touched. No record file exists in docs/records/2026-12/ for P7 (starting it is research).
- The record path the task names, docs/records/2026-12/metaboliser_status_9107c_2026-12-08.md, was NOT created.
- RECURRING SWITCH, THRESHOLD LONG PASSED: this is the EIGHTH consecutive stop on P7 (six Fable rounds + two Opus 5.5
  waived rounds, both switched to Opus 4.8). The automatic fallback fires the same way under the waiver as on Fable:
  a classifier stops a reply during the opening reads, then the model changes to Opus 4.8, before any source work.
  So the "Waiver for the three" as worded (Opus 5.5 only) has NOT unblocked P7: the session keeps being switched off
  Opus 5.5 before it can fetch a single source. The owner should be told P7's waived rounds switched off Opus 5.5 too,
  and asked how to proceed (e.g. whether a round that continues through the Opus 4.8 switch is acceptable for P7's
  reads, or the automatic fallback is turned off for this pass). P5 and P9 may have completed their waived rounds; P7
  has not (eight stops).
- Next round (on Opus 5.5 under the waiver, if the owner keeps it, or per the owner's new instruction) starts from
  step 0 of this round: read the brief, README State, owner_answers_1208.md and P5's shared Q4 material (section 8 +
  subgroup_symptoms_q4.csv) first; then the 9.107 (c) status-for-genotype reading (CPIC diplotype-to-phenotype
  definitions via api.cpicpgx.org; the FDA table framing, already saved by P5 as 195c0b260ba0c07f.html; a second
  source: PharmGKB clinical-annotation levels or Gaedigk et al. CYP2D6 activity-score literature), each licence
  verified and quoted; reconcile the Q4 subgroup symptoms with P5 section 8 and subgroup_symptoms_q4.csv (re-read only
  to check). Then write the record (sources + licence quotes, the (c) physiological reading, the Q4 symptoms with
  crosswalk terms, the owner's three options (i)/(ii)/(iii)) and draft the bib entries. Do not rule (c); do not
  re-rule (a)/(b); do not edit any committed file or git branch.

## Waived pass, step 0 (8 December 2026, NINTH agent; continuation round 3, Opus 5.5)
- Model per system prompt: Opus 5.5 (claude-opus-5-5). Waiver names Opus 5.5; the pass proceeds; stop at once on a switch.
- Read this whole log. No record exists; no research done yet. Plan: skip broad re-reads (logged as done by agent 7),
  re-check only the brief, then go straight to source work, writing the record section by section.

## Waived pass, STOP (8 December 2026, NINTH agent): model switched off Opus 5.5
- A system notice now states this session is powered by **Opus 4.8** (`claude-opus-4-8`), not Opus 5.5. The round
  began on Opus 5.5 (system prompt stated claude-opus-5-5); it switched during the pass. Same pattern as the eight
  prior stops: the switch followed the opening reads, before any source work. Here the notice arrived right after a
  grep of owner_answers_1208.md for the waiver lines.
- Task stop rule for the waived pass: "If during the work a system notice switches you to another model (Opus 4.8
  among them), stop the same way at once: the waiver names Opus 5.5 and nothing else." The waiver text ("Finish P5,
  P9 and P7 on Opus 5.5") names Opus 5.5 only. So the pass STOPS.
- NO research step was performed on Opus 4.8, and none on Opus 5.5 either. This round only re-read files (the brief,
  this log) and ran one grep of owner_answers_1208.md for the waiver lines (lines 83-93 matched; no medication-table
  content printed), and appended to this log. No source was turned into a 9.107 (c) reading; the CPIC
  diplotype-to-phenotype definitions (api.cpicpgx.org) were NOT fetched; no Q4 symptom was sourced or reconciled; no
  record section was written; no docs/references.bib entry was drafted. Nothing committed was touched. No record file
  exists in docs/records/2026-12/ for P7 (starting it is research).
- The record path the task names, docs/records/2026-12/metaboliser_status_9107c_2026-12-08.md, was NOT created.
- RECURRING SWITCH, NINTH CONSECUTIVE STOP: six Fable rounds + three Opus 5.5 waived rounds, all switched to Opus 4.8.
  The automatic fallback fires the same way under the waiver as on Fable: a classifier stops a reply during the
  opening reads, then the model changes to Opus 4.8, before any source work. So the "Waiver for the three" as worded
  (Opus 5.5 only) has NOT unblocked P7: the session keeps being switched off Opus 5.5 before it can fetch a single
  source. The owner should be told P7's waived rounds switched off Opus 5.5 too, so the waiver has not unblocked P7,
  and asked how to proceed (e.g. whether a round that continues through the Opus 4.8 switch is acceptable for P7's
  reads, or the automatic fallback is turned off for this pass). P5 and P9 may have completed their waived rounds; P7
  has not (nine stops).
- Next round (on Opus 5.5 under the waiver, if the owner keeps it, or per the owner's new instruction) starts from
  step 0 of this round: read the brief, README State, owner_answers_1208.md and P5's shared Q4 material (section 8 +
  subgroup_symptoms_q4.csv) first; then the 9.107 (c) status-for-genotype reading (CPIC diplotype-to-phenotype
  definitions via api.cpicpgx.org; the FDA table framing, already saved by P5 as 195c0b260ba0c07f.html; a second
  source: PharmGKB clinical-annotation levels or Gaedigk et al. CYP2D6 activity-score literature), each licence
  verified and quoted; reconcile the Q4 subgroup symptoms with P5 section 8 and subgroup_symptoms_q4.csv (re-read only
  to check). Then write the record (sources + licence quotes, the (c) physiological reading, the Q4 symptoms with
  crosswalk terms, the owner's three options (i)/(ii)/(iii)) and draft the bib entries. Do not rule (c); do not
  re-rule (a)/(b); do not edit any committed file or git branch.

## Waived pass, step 0 (8 December 2026, TENTH agent; continuation round 4, Opus 5.5)
- Model per system prompt: Opus 5.5 (claude-opus-5-5). Waiver names Opus 5.5; pass proceeds; stop at once on a switch.
- Read the brief, the whole log, the agent-7 summary of P5's Q4 material (log lines 199-208). No record exists; no source work done yet.
- Precaution hardened: all pharmacology/medication files read by counts/id-only scripts; nothing of a medication table, label or pharmacology page printed to the transcript; replies kept to one line; log each step before the next; write the record section by section to disk immediately.
- Plan: (a) re-verify P5 subgroup_symptoms_q4.csv shape (counts/columns only) and the FDA-table framing page P5 saved; (b) fetch CPIC diplotype-to-phenotype definitions via api.cpicpgx.org (robots-permitted); re-verify CPIC CC0 in cpic-data LICENSE.md; flag ClinPGx data-usage policy unread; (c) second source PharmGKB clinical-annotation levels and/or Gaedigk CYP2D6 activity score; (d) write record + bib drafts.

## Waived pass, STOP (8 December 2026, TENTH agent; continuation round 4): model switched off Opus 5.5
- A system notice now states this session is powered by **Opus 4.8** (`claude-opus-4-8`), not Opus 5.5. The round
  began on Opus 5.5 (system prompt stated claude-opus-5-5); it switched during the pass. Same pattern as the nine
  prior stops: the switch followed the opening log append (step 0), before any source work. The notice arrived
  immediately after the first Bash call that appended step 0 to this log.
- Task stop rule for the waived pass: "If during the work a system notice switches you to another model (Opus 4.8
  among them), stop the same way at once: the waiver names Opus 5.5 and nothing else." The waiver text ("Finish P5,
  P9 and P7 on Opus 5.5") names Opus 5.5 only. So the pass STOPS.
- NO research step was performed on Opus 4.8, and none on Opus 5.5 either. This round only read files (the brief, this
  log, the agent-7 summary within this log) and appended the step-0 note above. No source was turned into a 9.107 (c)
  reading; the CPIC diplotype-to-phenotype definitions (api.cpicpgx.org) were NOT fetched; no Q4 symptom was sourced
  or reconciled; no record section was written; no docs/references.bib entry was drafted. Nothing committed was
  touched. No record file exists in docs/records/2026-12/ for P7 (starting it is research).
- The record path the task names, docs/records/2026-12/metaboliser_status_9107c_2026-12-08.md, was NOT created.
- RECURRING SWITCH, TENTH CONSECUTIVE STOP: six Fable rounds + four Opus 5.5 waived rounds, all switched to Opus 4.8.
  The automatic fallback fires the same way under the waiver as on Fable: a classifier stops a reply (or fires on the
  opening reads), then the model changes to Opus 4.8, before any source work can begin. The "Waiver for the three" as
  worded (Opus 5.5 only) has NOT unblocked P7: the session is switched off Opus 5.5 before it can fetch a single
  source. The task itself flagged this threshold: "Given nine consecutive stops, the recurring switch must be resolved
  with the owner (see owner_questions) before P7 is re-queued unchanged a tenth time." That tenth unchanged round has
  now also stopped. P7 CANNOT complete under the automatic-fallback behaviour as it stands, on Fable or under the
  Opus 5.5 waiver, and should NOT be re-queued unchanged an eleventh time; the owner must resolve the switch first.
- Next round must NOT be a straight re-queue. The owner needs to decide one of: (a) P7's reads may continue through
  the Opus 4.8 switch (i.e. accept Opus 4.8 for P7, flagged, since the classifier keeps forcing it and the material is
  public pharmacogenomics); (b) the automatic fallback is disabled for this pass so the session stays on Opus 5.5; or
  (c) P7 is run where the classifier does not fire on the opening reads. Only after that does the (c) status-for-genotype
  reading and the Q4 reconciliation (per the detailed next-step in the ninth-agent stop note above) proceed.
