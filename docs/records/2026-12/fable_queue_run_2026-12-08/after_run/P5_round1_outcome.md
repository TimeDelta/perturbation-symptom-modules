# P5: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md
Model: Opus 4.8 (claude-opus-4-8); complete: False

## The pass's summary
STOPPED on a model fallback. A system message reported this session is now on Opus 4.8 (claude-opus-4-8), not Fable. P5 is research under CLAUDE.md "Models" (Fable only), so per the rule ("a research step whose model falls back from Fable is stopped and reported, not finished on the fallback model") and the brief's stop rule, the pass stops here; no further research step was finished on the fallback model, and nothing but the progress-log stop note was written after the fallback was noticed.

Work done while the system prompt stated Fable 5.2 (stands as Fable work, all on disk in the worktree /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208):
- Record docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md holds sections 0-5 (task; the 222-medication list from configs/drug_administration_routes_v4.csv, with the 38 further v5 medications owed when the v5 table exists; sources and their verified licences; the committed table checked against today's FDA pharmacogenetic page; the method).
- Data products (complete): proposed_clears_rows.csv = 386 rows over all 222 medications, of which 284 are candidate `clears` edges over 130 medications and 37 enzymes (CYP3A4 73, CYP2D6 49, CYP2C19 27, CYP1A2 26, CYP2B6 15, CYP2C9 13, UGT2B7 9, plus UGTs/MAOA/NAT2/BCHE/CES1/AOX1/COMT and others the FDA table missed). Each row carries role (main/contributing/minor/none/unknown), the stated fraction where given, the FDA label quote with set id and date, EMA quote, ChEMBL refs split into literature- vs label-referenced, FDA examples-table class, CPIC level, and the committed FDA pharmacogenetic row. subgroup_symptoms_q4.csv holds the Q4 poor-metaboliser-subgroup symptoms (atomoxetine the only label with itemised subgroup frequencies: insomnia, depressed_mood, somnolence crosswalk terms; tremor/weight/appetite/QT/orthostatic hypotension have no crosswalk term; most other FDA-edge medications state exposure change only). summary_table.md, references_draft.bib (7 peer-reviewed entries), curation_batch1-7.txt with per-row reasoning. All small pages in pages/ with pages_index.tsv; large labels in data/raw/public_pages/fable_2026-12-08_p5/ and .../_ema/.

Licences verified and quoted (in record section 3 and the log): openFDA/FDA CC0 and public domain; ChEMBL CC BY-SA 3.0; EMA reproduction notice; CPIC CC0 (re-verified at the cpic-data LICENSE.md), with every CPIC-derived statement flagged as resting on the unopened ClinPGx data-usage policy (www.clinpgx.org, the owner's to open, not opened). eMC was read but its terms forbid populating a database, so nothing in the rows rests on eMC.

Robots/transient handling: Thieme (the 2026 AGNP TDM consensus guideline, the best single second source for enzyme tables) is a robots refusal, respected and recorded; its DOI https://doi.org/10.1055/a-2860-7861 is for the owner to open. EMA answered 429 to about half the requests at the reader's pace; those were retried slowly (not treated as refusals) and all read on the second pass. No unanswered permission requests.

Preliminary FDA-row finding (for the owner, to be written up on Fable): of the 23 FDA pharmacogenomic edges, NO source contradicts the FDA-named enzyme; the points to raise are framing (clobazam 2C19 is the active metabolite; pimozide/tetrabenazine 2D6 secondary or metabolite-level; protriptyline 2D6 has no by-name label sentence, resting on the FDA table plus CPIC).

## The pass's next step
Resume on Fable. The research is substantially done and on disk; the next round is mostly assembly. Start at: writing record sections 6-12 of /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md from the finished data products (proposed_clears_rows.csv, subgroup_symptoms_q4.csv, summary_table.md, references_draft.bib, curation_batch1-7.txt) - section 6 coverage result and counts, 7 literature, 8 Q4 symptoms, 9 the medications with no sourced enzyme and the sources tried, 10 FDA rows a source contradicts (none contradicted; framing points only, see the progress log's stop note), 11 the owner questions O1-O8, 12 status/what is owed. Two small research items remain, both on Fable: (a) a second atomoxetine label for the adult poor-metaboliser subgroup table (the label read gave atomoxetine-vs-placebo columns, not the subgroup list); (b) oxazepam UGT literature (Court et al.; the Europe PMC search timed out twice - retry 'TITLE:oxazepam AND UGT2B15 AND AUTH:Court' with backoff). Optionally add second sources for the 63 single-source 'main' rows where a second agency or paper exists. Then the session (not the pass) files and commits the record after an independent Fable check, per the brief and the queue README.

## Owner questions it raised
1. O1 (not for the owner to act on until the record is written on Fable): the committed table misses a 24th FDA pharmacogenetic edge, CYP2D6 to vortioxetine (the study medication named 'Lu'), because the name match missed 'Lu AA21004'. Confirmed by the label, ChEMBL and CPIC. Add it?
2. O2: how many of the 284 candidate edges enter v5 - main only, main+contributing, or all including minor? (128 main, 97 contributing, 59 minor.)
3. O3: do single-source rows enter a build, or wait for a second source? 179 of 284 candidate edges rest on one source (139 on the FDA label alone).
4. O4: may a CPIC-only or CPIC-supported row enter a build, given that every CPIC statement rests on the ClinPGx data-usage policy the owner has not opened?
5. O5: the UGT edges that make the valproate-lamotrigine interaction representable (lamotrigine UGT1A4/UGT2B7; valproate UGT2B7/UGT1A6/UGT1A9/...) rest on in-vitro reaction-phenotyping papers, not the label (the labels name only 'UGT'). Enter them on that basis?
6. O6: how is the fractional contribution handled where unknown (most rows)? It is method-dependent (mass balance vs in-vitro vs fold-change) and recorded in the row's own words where stated.
7. O7 (Q4): the combined perturbation's symptom label - only atomoxetine's label itemises subgroup-specific reactions mappable to the crosswalk (insomnia, depressed_mood, somnolence). Should the combined perturbation otherwise carry the medication's own positives, since most labels state only an exposure change in the subgroup?
8. O8 (Q4): phenytoin/fosphenytoin poor-metaboliser 'central nervous system toxicity' and several QT/orthostatic findings have no crosswalk term; which constructs, if any, should these map to is the reader's interpretation and is left for the owner.

## Refusals
[
 "Thieme (www.thieme-connect.de / .com): robots file disallows automated readers - the 2026 AGNP TDM consensus guideline (Hart et al., Pharmacopsychiatry 2026;59(4):166-295, DOI 10.1055/a-2860-7861), which would have been the best cross-medication second source for enzyme tables, was not read. No PMC copy exists. For the owner to open: https://doi.org/10.1055/a-2860-7861",
 "www.clinpgx.org/page/dataUsagePolicy: not opened (the owner's to open); every CPIC-derived statement is flagged as resting on it."
]

## Independent check: verdict None, blocking None
Report: None

None

## Fix after the check (fixed: None, model None)
None

Remaining: None
