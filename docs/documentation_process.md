# The documentation process: what is current, what is a record, and what checks it

Written 15 October 2026, after the audit the owner asked for ("audit and automate the documentation process in a
way that avoids any issues with stale information interfering with your or anyone else's understanding but still
maintains a valid research study log"). It extends the mechanism they settled for the registration the same day: a
frozen baseline, a living document free to be overwritten, and a history generated from the git log rather than
written by hand (`experiments/generate_amendment_history.py`). The practices it draws on are the ones research-record
and documentation standards agree on: a record is corrected by adding to it, never by overwriting it (NIH IRP notebook
guidance, 2024: "Correct documentation errors, do not remove them"; MHRA GxP data-integrity guidance, 2018: corrections
"without obscuring or overwriting the original record"); a decision that is reversed is kept and marked superseded
(Nygard, 2011); documents without a review date go stale (Winters, Manshreck and Wright, *Software Engineering at
Google*, 2020, ch. 10); and generated documents are regenerated and diffed in CI rather than trusted (`cog --check`).

## What the audit found (15 October 2026)

144 tracked Markdown documents. 93 are written by scripts, and almost none of them said when, from which data or at
which commit: their only date was the last commit that touched them, and the oldest (the mechanism cards, the Phase 2
baseline tables) describe runs from the first week of October that live on the disks of the containers that made
them (the owner keeps every container of this project), not in this repository. The README restated
release counts by hand, and two of them were wrong against the manifest (261,369 edges against the manifest's
255,367; an evidence table of 3,838 observations that had become 3,910 in the release and 5,604 in the rebuild).
Decisions were recorded in the log after they were taken (the owner's complaint of 13 October); the git history
shows 12 of 51 closed decisions recorded and closed in the same commit, one id used by two rows, two ids that
vanished (1.5 and 9.10, renumbered into 9.10a and 9.10b), and one line holding three rows behind literal `\n`. One
decision (9.47) and one operational document (`docs/job_harness.md`) describe a container or a session, which is true
on one machine and false on the next. Several generated tables exist in two to six versions as separate files with
nothing saying which is current.

## The classes

Every tracked Markdown document is in `configs/documentation_registry.json` with one of five classes. The class
decides what `tests/test_documentation_process.py` checks; an unregistered document fails the suite, and
`python experiments/register_documents.py --add-missing` adds a guessed entry that fails until a session confirms it.

| class | what it is | the rule | checked by |
| --- | --- | --- | --- |
| generated | written by a script from data, a run or the git log | names its script in the first lines; once regenerated after 16 October 2026 it carries the stamp `provenance_stamp` writes (script, date, commit, inputs); never edited by hand | stamp present; generator exists; paths it names exist |
| living | hand-written and kept current by overwriting | describes the repository, never a container or a session; `reviewed` and `as_of_commit` in the register say when it was last read against the repository | no session-state phrases; paths, decisions and items it names exist; review due after 60 days or when a named file changed |
| record | dated: a review, a reading of a source, a rebuild report, the decision log | written once; a correction is a dated addition; `append_only: true` means the committed text is a prefix of the working tree | append-only records unchanged at their committed prefix; the decision log keeps every id |
| frozen | byte-exact | SHA-256 pinned in the register; replaced by a new frozen copy, never edited | digest matches |
| draft | text for the owner to act on | no claim about the current state | registered only |

The study log is the set of records plus the two generated histories. `docs/open_decisions.md` is the decision log:
a row is added in the turn the decision is taken, edited only to close it (the id struck through) or to add a dated
correction, and ids are never dropped or renumbered. `docs/decision_history.md` is its chronology, read from the git
history of the log by `experiments/generate_decision_history.py`: the commit that first holds a row is the earliest
the decision can have been recorded, whatever date the row claims. `docs/amendment_history.md` is the same for the
registration, from `Amends:` trailers. `docs/data_layer_rebuild.md`, the readings under
`docs/records/2026-10/exposure_sources/` and the other records the register marks `append_only: true` are append-only.

## Where documents live (20 November 2026)

The owner, 20 November 2026: "can you please start an agent to improve the organization of the docs directory? it's
become insanely bloated". Git tracked 279 files under `docs/` that day, 225 of them at its top level, so the documents
kept current were lost among the dated ones. Each file now goes where its class puts it, and the top of `docs/` holds
what is kept current:

| place | what goes there |
| --- | --- |
| `docs/` | every living document, the frozen baseline, and the exceptions below |
| `docs/generated/` | every page a script writes, every data file a script wrote, and the inputs a page's script reads, beside the page |
| `docs/records/<YYYY-MM>/` | every record, in the month of its `recorded` date in the register, with the data files it explains |
| `docs/drafts/` | every draft |
| `configs/` | a data file the graph or evidence build reads, beside the other build tables (phase 3 below) |

The owner settled the layout the same day, answering five questions about it in turn ("1 class / 2 yes / 3 yes / 4
sure / 5 either there or the readme"): folders by class rather than by topic; a session may change the three paths the
owner's Claude Docs study sheet names for files that move (`module_names.md`, `physiological_adherence_review.md`,
`curated_pathway_modules.csv`) in the doc and export it again; the build inputs move to `configs/` at the next
data-layer rebuild; the exploration queue and the study sheet join the reference list of the landing page,
`docs/README.md`; and the rule on where a new document goes is stated in this document and on the landing page (the
last point below).

- `expected_location` in `mechanistic_pathway_learning/documentation.py` is the rule. It is read from the register's
  class, so no file needs a judgement of its own. A file keeps its name when it moves, and a folder moves whole under
  its own name: `docs/mechanism_cards/<run>/` goes to `docs/generated/mechanism_cards/<run>/`, and the readings'
  folder `exposure_sources/` into `docs/records/2026-10/`. A family of versions moves together, as do a data file and the
  document that explains it, and a script's inputs and its page. `docs/figures/` and `docs/study_sheet_figures/` stay
  where they are, because `figures.md` and `study_sheet.md` link into them relatively.
- The exceptions that stay at the top, each with its reason, are `TOP_LEVEL_EXCEPTIONS` in the same module: the six
  process pages (`README.md`, `status.md`, `file_index.md`, `decision_history.md`, `amendment_history.md`,
  `registered_core.md`), `graph_summary.md`, the decision log and the three other running logs
  (`label_source_review.md`, `development_sessions.md`, `data_layer_rebuild.md`), `alternative_sources.md` (the licence
  statement of the immutable release v0.4 names it), the owner's rulings draft of 13 November 2026 while it is open,
  and `references.bib`.
- `configs/moved_paths.json` lists the moves made, with the date, and the moves planned, with their phase. Phase 1 is
  every move that needs no edit to a file other work is changing. Phase 2 waits: for work in flight on another branch
  or in another checkout that changes a file the move must edit, until it lands, so that no branch meets a conflict;
  and for the owner where the move would change their rulings draft. Where a move changes one of the three paths the
  study sheet names (above), the session changes it in the doc first, then in the doc's Markdown copy, and exports the
  doc again: that is what the owner's answer of 20 November 2026 allowed, for those three paths. Phase 3 holds the
  build inputs, moved to `configs/` just before a data-layer rebuild and when no job is running, because a moved file
  has a new modification time on every checkout and `experiments/check_rebuild_inputs.py` would report the builds
  there as stale. What a planned move waits for is worked out on the day, not stored. Phase 1 was applied on 20
  November 2026: 148 files, the references rewritten in the same commit (12f4923). One phase-2 move was made the same
  day, `docs/generated/module_names.md`, which only the study sheet held (40f3ca8). The rest of phase 2 was applied on 27
  November 2026, at the owner's "Yes start on the ready list": 46 files, the renames committed on their own (12b05b0)
  and the references rewritten by the tool (7412ae6) and by hand (28e5fca) in the two commits after them. One phase-2
  move is left planned, `docs/off_target_scoping.md`, which would change a line of the owner's rulings draft and waits
  for the owner. Phase 3's 11 build inputs wait for the next data-layer rebuild. The rebuild behind release v0.5 (15
  December 2026) ran without the move, because nothing in the rebuild named it; since 27 December 2026
  `scripts/rebuild_v5_job.sh` refuses to start a new rebuild while phase 3 has files to move, and names the command.
- `PYTHONPATH=. python experiments/move_documents.py --phase N` applies a phase, as a dry run until it is given
  `--apply`. It renames each file with `git mv`, rewrites the old path in code, scripts, tests, YAML configs, living
  documents, drafts and the bibliography, renames the register keys where they stand, and gives each generated page
  that names an old path an allowance in `names_absent_paths` until its script writes the page again. It then checks
  that every moved file is staged as a pure rename (git's R100) and that no record and no frozen file changed.
- Records, the decision log, the frozen baseline, the provenance columns of build tables and the quotations in
  `configs/registered_rules.json` keep the old paths they were written with, as records do. `docs/file_index.md` prints
  every move, old path, new path and date, so an old path leads to the file, and its unchanged name finds it as well.
- A move is not a change. The dates read from git follow a pure rename back to the last change to the text
  (`content_change_commits`), so a page generated before the stamp keeps its date, a record moved and edited in one
  commit is still compared with its old text, and `--review` does not call a living document due because a file it
  names moved.
- **Where a new document goes.** Where its class puts it, from the start: a living document at the top of `docs/`, a
  record in `docs/records/<YYYY-MM>/` for the month the register says it was recorded, a page or data file a script
  writes in `docs/generated/`, a draft in `docs/drafts/`, and a table the graph or evidence build reads in `configs/`.
  `python experiments/register_documents.py --add-missing` prints the place for a new Markdown document, and
  `tests/test_documentation_process.py` fails for a registered document outside it that is not a planned move, for a
  file left at the top of `docs/`, and for code or a YAML config that still names a moved path. Asked on 20 November
  2026 whether `CLAUDE.md` should say where a new document goes, the owner answered "either there or the readme", and
  on 21 November 2026, asked which of the two "the readme" meant, `docs/README.md` or the top-level `README.md`, they
  answered "Whichever makes more sense to you". It is the docs landing page, `docs/README.md`, because that is where a
  person goes to find or add a document; so the rule is stated there and here, and `CLAUDE.md` is not edited.

## What is current

`docs/status.md` is generated by `experiments/generate_status.py` from the release manifests,
`configs/registered_rules.json`, the git history of the decision log and the register. It is the one page that says
what is current: the releases and their counts, the registered rules and their amendments, the decisions open and
closed, which generated documents carry a stamp and which predate it, and when each living document was last
reviewed. Whether a review is due depends on today's date and on what changed after the reviewed commit, so that
diagnostic is printed by `python experiments/generate_status.py --review` and never committed, where it would be
stale by the next commit or the next day. The same script renders the release counts into the README between `<!-- generated:release_counts -->`
markers, so the README restates no number by hand; a test asserts that no release count appears in the README
prose outside that block. It also writes `docs/README.md`, the index of every registered document by topic, through
`experiments/generate_docs_index.py` (added 17 October 2026).

**Which member of a family of versions is current (20 November 2026).** Six families of generated documents exist in
several versions: the Phase 2 baseline tables, the label plasma binders, the drug administration routes, the leakage
group rules, the module health results and the rewiring null distribution. Asked which member of each is current, the
owner answered "6 yes" and then, asked which question 6, "Version families": the current member is the one generated
on the tables the registered model reads, v5. `"current": true` on that member's entry in
`configs/documentation_registry.json`, beside the `family` field that groups the members, names it, and
`experiments/generate_docs_index.py` prints it on the family's line of `docs/README.md`. A family with no v5 member
has no current member until one is regenerated, and its members are listed as history. None of the six has one: every
member was last written between 3 and 11 October 2026 (the dates `content_change_commits` reads through the renames),
before any v5 table existed - `evidence_full_v5` is first named in this repository on 16 October 2026 and
`graph_full_neuronal_split_binders_drugs_v5` on 17 October - and no member names a v5 table: the two leakage pages
name `data/processed/evidence_full_v3_max3_targets` and `data/processed/evidence_full_v2`, the two newest Phase 2
tables the v2 label selection, and the two rewiring pages `data/processed/graph` and `data/processed/evidence`.

**What the stamp of a process page says (27 December 2026).** The six process pages (`docs/status.md`, `docs/README.md`,
`docs/file_index.md`, `docs/decision_history.md`, `docs/amendment_history.md`, `docs/registered_core.md`) are written
only when something besides their stamp would change (`write_generated_page` in
`mechanistic_pathway_learning/documentation.py`), so the stamp names the run that last changed the page and not the last
run that checked it. Before, every run rewrote all six, and two sessions landing at once met a conflict in pages that said
the same thing. That a page is current is what its generator's `--check` says, not the age of its stamp.

What is deliberately absent from every living document: the state of a container, a session or a running job. That
state is on a machine's disk and is read there (`bash scripts/resume_jobs.sh --status`). A dated record may say
"the container of 15 October did not hold the rebuild" because the date scopes it; a living document may not.

## What a session does

- Before acting on a statement about the current state, read `docs/status.md` and the stamp or date of the document
  the statement is in. A generated document without a stamp was written before 16 October 2026 and describes the
  data of its last commit date at best.
- Record a decision in `docs/open_decisions.md` in the turn it is taken, with the date and the owner's words; close
  it by striking the id. Never remove or renumber an id. Write amendments to registered rules as `Amends:` trailers.
- After changing data, rules, the decision log or any document, run the generators from the checkout's root with
  `PYTHONPATH=.`: `experiments/generate_status.py` (which also writes `docs/README.md`),
  `experiments/generate_decision_history.py`, `experiments/generate_amendment_history.py`,
  `experiments/generate_registered_core.py` (one entry per registered rule, added 27 October 2026) and
  `experiments/generate_file_index.py` (every file under `docs/`, added 2 November 2026), then
  `pytest tests/test_documentation_process.py tests/test_amendment_history.py -q`, which together fail on any of
  their pages left stale (the second file has run the amendment history's `--check` since 28 November 2026). The
  decision log and the pages generated from it go in two commits, the log first, because `docs/decision_history.md`
  records the hash of the commit that first holds each row (`CLAUDE.md`, Documents); the three generators that read
  the git log refuse a shallow clone unless given `--allow-shallow`. The `.claude/settings.json` hook runs both test
  files after an edit to a Markdown file under `docs/`, to `README.md`, `CLAUDE.md`,
  `configs/documentation_registry.json` or `configs/registered_rules.json`, so a stale page is reported in the same
  turn that made it stale. Since 20 November 2026 the full suite runs once when a session or a subagent finishes, not
  after every code edit (the owner: "can you stop it from running the full suite for every code edit and only do it
  when each is done?"; b9c1dcb): the Stop and SubagentStop hooks of `.claude/settings.json` run
  `.claude/hooks/run-suite-if-code-changed.sh`, which tests the checkout the hook input names, so an agent in a
  worktree is tested in its worktree, only when that checkout's `.py` files under `mechanistic_pathway_learning/` and
  `tests/` differ from the last passing run's, one run per checkout at a time, and wakes the session when the suite
  fails. Since 28 November 2026 a checkout deleted while the hook ran, and a run in which pytest reported no result
  and did not crash, wake nobody and record no pass, while a crash in a checkout that still exists (python3 killed by
  a signal, or pytest's internal-error or usage-error exit status) wakes the session with its exit status
  (`tests/test_suite_hook.py`).
- When a generated document is regenerated, its generator writes the stamp; a generator that does not yet (most of
  the generated documents predate the stamp; `docs/status.md` counts them) is given it at its next change by calling
  `provenance_stamp` from `mechanistic_pathway_learning/documentation.py`.
- A new document is registered before it is committed, and is placed where its class puts it ("Where documents live"
  above). Its entry's `topic` names the heading `docs/README.md` lists it under, one of `DOCUMENT_TOPICS` in
  `mechanistic_pathway_learning/documentation.py`: `python experiments/register_documents.py --add-missing --topic "<topic>"`
  sets it, and without `--topic` a progress log or a file in a record's folder takes its document's topic. (Until 27
  December 2026 the topic was a file-name rule in `experiments/generate_docs_index.py`.) A document that is superseded
  gets `superseded_by` in the register and stays; nothing is deleted from the record.
- A living document that `docs/status.md` lists as due is read against the repository, corrected by overwriting, and
  its `reviewed` date and `as_of_commit` are updated in the register.
- The study sheet's diagrams are checked with the decisions and code they depict (the owner, 5 November 2026;
  `CLAUDE.md`, Documents). `configs/study_sheet_diagrams.json` lists each diagram of the owner's Claude Docs study sheet
  with the decision rows and code files it depicts and a SHA-256 of each, taken when a session last checked it;
  `tests/test_study_sheet_diagrams_current.py` fails while any of them has changed since. A commit that changes a
  depicted row or file therefore checks the diagram in the doc, corrects it there if it is wrong, and re-stamps it with
  `PYTHONPATH=. python experiments/check_study_sheet_diagrams.py --stamp <widget id> --revision <doc revision>`. Each
  diagram shows the
  architecture as last built or as decided, with one of each where the two differ. Since 24 November 2026 the register
  also holds the sheet's prose passages that describe the architecture, under `passages` by block id, and an entry
  lists the amendment items it depicts (`items`, fingerprinted by the item's text) beside its decision rows and code
  files; a passage is checked and stamped as a diagram is (`CLAUDE.md`, Documents).
- The repository's copy of the study sheet, `docs/study_sheet.md` with its figures in `docs/study_sheet_figures/`, is
  the one the owner reads (the owner, 3 December 2026: "The repository copy is always the one I mean"), so it is
  refreshed and pushed in the same turn as every change to the doc (`CLAUDE.md`, Documents). The steps:
  1. Set the date chip under the doc's title to the day of the change (the owner, 26 December 2026: "Always follow").
     Then read each changed widget through the docs connector (`read` with `engine` "widget" and a node ref), read the
     view of the prose node (`payload` kind "view"), and export the tab as Markdown, all at the doc's new revision.
  2. `PYTHONPATH=. python experiments/extract_study_sheet_reads.py --sources <widget ids> --view-out <scratch>/view.xml
     --export-out <scratch>/export.md` saves each source byte-exact to `docs/study_sheet_figures/sources/<widget
     id>.jsx` and writes the view and the export, refusing if they are of different revisions. It reads the
     connector's answers from the session transcripts, the one place they land.
  3. A new diagram gets its entry in `configs/study_sheet_diagrams.json` first, with `figure`, its PNG's name.
     `node scripts/study_sheet/render_figures.mjs <widget ids>` (after `npm install` in `scripts/study_sheet/`) renders
     each into `docs/study_sheet_figures/<figure>.png` and records the SHA-256 of its source and its PNG in
     `docs/study_sheet_figures/rendered_from.json`. Look at each PNG before committing it.
  4. `PYTHONPATH=. python experiments/build_study_sheet_copy.py --export <scratch>/export.md --view <scratch>/view.xml`
     writes the copy, each figure in its diagram's place followed by its caption, and states the revision.
  5. Each changed diagram, record or passage is checked and stamped with `--stamp <id> --revision <doc revision>`,
     which records its source's SHA-256 and the revision.
  `tests/test_study_sheet_copy_current.py` then fails while a registered diagram or record has no PNG shown once in
  the copy, its PNG was rendered from another source than the one stamped or changed after rendering, the saved
  source differs from the one stamped, a figure or source belongs to no entry, or the copy was exported at a revision
  older than a stamp. It cannot see the doc, so a Stop hook does what it can there (the owner, 3 December 2026: "yes,
  add the hook please"): `.claude/hooks/study_sheet_edit_guard.py` logs every study-sheet widget a session publishes
  or creates through the docs connector and the source of every widget read, and at the end of a turn blocks the stop
  once while a widget edited in that session has not been read since, or its source as read is not the one main
  stamps; a second stop goes through with a warning, so a turn that has to wait is never trapped. Edits made outside
  these sessions (the owner's own, in the app) and edits to the prose rest on the rule alone.
- Who each open decision waits on is kept the same way (since 2 December 2026, when the owner asked how many open
  decisions are left and chose a badge in the repository, with the rows sorted first). `configs/decision_status.json`
  gives every open row of `docs/open_decisions.md` one class, "owner", "session", "external" or "record", with a
  reason and a SHA-256 of the row as it read when the class was set; `tests/test_decision_status_current.py` fails
  while an open row has no class, a closed row keeps one, a **nothing owed** row is not "record", or a row has changed
  since. A commit that records, changes or closes a decision therefore runs
  `PYTHONPATH=. python experiments/check_decision_status.py --set <id> <class> "<reason>"`, `--stamp <id>` or
  `--remove <id>` in the same commit as the row, before the regenerated pages. `experiments/generate_status.py` counts
  the classes on `docs/status.md` and draws them on `docs/generated/decisions_badge.svg`, which `README.md` shows.
- Every row of the decision log has exactly three cells: a `|` inside a cell, code spans included, is written `\|`,
  or a renderer of GitHub's tables cuts the row at it and drops its status (`tests/test_decision_log_integrity.py`,
  since 2 December 2026, after five rows were found cut that way).

## Defects repaired, and what is left to the owner

Line 204 of the decision log (three rows behind literal `\n`) was split into its rows, and the opening row of 9.5 was
merged with the closing row that had been appended below it, so the id names one row (the owner, 15 October:
"Whatever you think is best for the 9.5 duplicate ... Just make it honest"); the tests fail on any literal `\n` or
on an id that names two rows. The six families of generated documents that exist in several versions are settled by
the owner's answer of 20 November 2026, under "What is current" above: the member generated on the v5 tables is the
current one, the register names it, and none of the six has such a member, so every version of each is history.
`docs/status.md` lists the oldest unstamped documents.
