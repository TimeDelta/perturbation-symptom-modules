# P2: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.md
Model: Fable 5.2 (claude-fable-5-2); complete: True

## The pass's summary
Round 2 finished the pass's list: every reaction now has a section and options, and nothing is ruled, built, committed or edited outside the record folder and the progress log. The depth of reading is uneven, and that is the main thing the independent check should know.

**What has a section**
- All 155 removed reactions: group 1 (18, section 3, round 1), group 2 (12, section 15), group 3 (125: section 16 for the 50 with no twin, section 17 for the 75 with a twin). The table in section 7 is regenerated with all 155 marked.
- 21 of the 22 changed reactions under the two lists (MAR11311 is P1's) and 5 of the 7 added (the Golgi pair is P6's); round 2 wrote the 18 that round 1 left, in section 13.
- The three merged calcium-store steps (section 5, round 1), now with a structural source for SPCA's one Ca2+ per ATP (Chen et al. 2023, full text).

**Where the reading is thin**
- Group 1 and the changed reactions each have a second source where one exists.
- In group 3, about 15 no-twin removals and a few twin removals rest on upstream's argument alone; each says so and names the second source tried.
- Most papers were read as abstracts only, and the papers upstream cites for several removals were not read (listed in section 9).
- UniProt's and Reactome's licences are cited as `docs/data_sources.md` records them; their sentences were not re-read at a provider page.

**Questions for the owner** (section 12): L1, U1, R1 to R154 (one per removal), C1 to C14, M1 to M4. MAR03138 is not put again: the owner's ruling is on `records-partD-1207`.

**Findings**
- **F4:** the Reactome layer already carries BGT1's GABA and betaine uptake at 3 Na+ : 2 Cl- (reaction 352029 in the held v98 Neuronal System export), so Human-GEM's MAR09886 and MAR09873 state the same step twice. Put to the owner as a further option under R9 and R10.
- **F5:** upstream's pull request 1177, merged into `develop` on 31 October 2026 and in no release, changes v2.1.1 again. It touches MAR07634 (becomes a plain 5-HTP transport), MAR11311 (reversible becomes one-way, P1's reaction), MAR00035, and MAR01389 and MAR02559 (question 32, P10's). Only the pull-request body was read, not the diff. Question U1 asks whether "upstream's form" means v2.1.1 as tagged.
- MAR08607 no longer produces glutamate in v2.1.1 (it is glutamine transaminase K, giving 2-oxoglutaramate); two sources agree.
- BGT1's chloride number is unsettled in the primary literature (Matskevitch 1999: "3:1:1 or 3:2:1"), and VGAT's coupling is disputed (Juge 2009 against Farsi 2016).
- MAR04697's removal reason does not hold taken alone: ALDH7A1 has a cytosolic isoform with that activity (UniProt, Brocker 2010). What it lacks is a cytosolic substrate supply.
- MAR01518 and MAR08922 (metanephrine secretion with no gene) are in the neuronal graph on the pin, because the vesicular-shortcut deletion tests catalysts.
- F1 to F3 from round 1 stand; F1 now has upstream's stated reason for MAR07634's lost genes ("GPRs without evidence", pull request 1123).

**Refusals, both by robots and respected:** Rhea's REST search, and cell.com for Wang et al. 2016's full text (no PMC copy, so that full text stays unread). No permission request went unanswered, and no page carried text addressed to an AI assistant. One PMID I recalled wrongly (19754044) was fetched and discarded.

According to PubMed, the abstracts newly quoted in round 2 are: [10.1016/0378-4347(96)00106-5](https://doi.org/10.1016/0378-4347(96)00106-5), [10.1371/journal.pone.0005090](https://doi.org/10.1371/journal.pone.0005090), [10.1113/jphysiol.2008.154468](https://doi.org/10.1113/jphysiol.2008.154468), [10.1210/en.2004-0048](https://doi.org/10.1210/en.2004-0048), [10.1007/s00424-008-0489-2](https://doi.org/10.1007/s00424-008-0489-2), [10.1007/s10545-010-9268-2](https://doi.org/10.1007/s10545-010-9268-2), [10.1042/bj1510677](https://doi.org/10.1042/bj1510677), [10.1016/s0925-4439(98)00015-5](https://doi.org/10.1016/s0925-4439(98)00015-5), [10.1111/febs.16164](https://doi.org/10.1111/febs.16164), [10.1074/jbc.M109.077925](https://doi.org/10.1074/jbc.M109.077925), [10.1016/0014-5793(95)01052-g](https://doi.org/10.1016/0014-5793(95)01052-g), [10.1016/j.cell.2016.04.051](https://doi.org/10.1016/j.cell.2016.04.051).

Files are in /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/:
- proposed_rows_2026-12-08.csv (8 drafted corrections rows, each "PROPOSED 2026-12-08, not ruled")
- references_draft_round2.bib (15 entries: 9 confirmed PubMed against Europe PMC, 6 marked DRAFT)
- references_draft.bib (round 1's 14; ten still lack a PubMed read)
- table_155.md
- compact_group3.txt
- siblings_no_twin.txt
- show_group2.txt
- pages/ (saved UniProt, Europe PMC and GitHub answers)

## The pass's next step
The brief's stop rule is met (every listed reaction has its section and options), so no further round is required. If the session or its independent check wants the reads deepened, section 9 of the record lists them in order:

1. Sources owed to written sections:
   - Rasola et al. 1995 full text (publisher's page not yet requested);
   - an end-to-end read of Yang et al. 2022;
   - UniProt's and Reactome's licence sentences at a provider page;
   - the diff of upstream pull request 1177, if the owner answers U1 that way.
2. Upstream-cited papers not read: PMID 14724282, 25697095, 11067870, 6578214, 11786541, 25210150, 26579438, 17404808, 19498215, 25225291.
3. Second sources for the removals marked "upstream alone": MAR01578, MAR02895, MAR04840, MAR08111, MAR01518, MAR08922, MAR01597, MAR10395, MAR08703, MAR08706, MAR02283, MAR10470, MAR10473; also ADH1B on MAR01608, the glutathione transferases of MAR06815, and the CYP3A genes of MAR07056.
4. MAR06813 and MAR06877, if the owner answers L1 with (b).
5. PubMed records for the 16 bibliography drafts marked DRAFT (ten in references_draft.bib, six in references_draft_round2.bib).

P1 should be told of finding F5: upstream's pull request 1177 makes MAR11311 one-way.

## Owner questions it raised
1. L1: does step (3)'s transmitter list also cover the transmitters' immediate precursors (5-HTP, L-DOPA, choline, tyrosine, tryptophan)? (a) no, the 27 names; (b) yes, which adds MAR07634, MAR06813, MAR06877 and MAR08441 (section 2.2).
2. U1 (new): upstream changed v2.1.1 again in pull request 1177 (merged to develop 31 October 2026, in no release), touching MAR07634, MAR11311, MAR00035, MAR04130, MAR06515, MAR01389, MAR02559 and others. Does 'upstream's form' mean v2.1.1 as tagged, or should 1177's form be read and put beside it reaction by reaction? (section 18, finding F5)
3. R1 to R154: each of the 155 removed reactions except MAR03138 (already ruled), one question per reaction: (i) accept the removal, (ii) restore the v2.0.1 reaction by corrections rows, and for some (iii) another form (sections 3, 15, 16, 17; grouped for reading in section 12).
4. R8: MAR00052 and its gene-less twin MAR07634: accept and delete MAR07634 by name in the build, keep it uncatalysed, restore, or take the plain 5-HTP transport pull request 1177 writes (sections 3.1, 18).
5. R9 and R10: BGT1 (MAR09886 for GABA, MAR09873 for betaine): (i) v2.1.1's 3 Na+ : 2 Cl-; (ii) v2.0.1's pair; (iii) UniProt's 3 Na+ : 1 Cl- for GABA; (iv) one node for the step, since Reactome reaction 352029 already carries it (finding F4); direction separately (sections 3.2, 14.1).
6. R16: MAR01444 and the change to MAR08892: accept; restore; or add ATP12A's sodium mode at 3 Na+ : 2 K+ (section 3.5).
7. R21: MAR04697 (cytosolic betaine aldehyde dehydrogenase, ALDH7A1): accept the removal because its substrate has no cytosolic source, or restore it since the enzyme activity is real (section 15.1).
8. R29, R30: MAR12262 and MAR12294: accept with the twin's joined gene rule, or keep the twin at ABCB11 or ABCC3 since no source read gives ABCC2 the substrate (section 15.4).
9. R91, R112, R115, R124, R126, R150: third options that keep or widen a gene rule on the twin, or set 1 ATP for uniformity (sections 17.1, 17.3, 17.4, 17.5, 17.9; rows drafted in proposed_rows_2026-12-08.csv).
10. C1 to C14: each changed or added reaction under the lists read in round 2: adopt v2.1.1's form or keep v2.0.1's. Among them: MAR07752 (GABA to nucleus), the four condensations with formaldehyde, MAR03848 (PXMP2), MAR08607 (no longer makes glutamate), MAR08671 (pendrin 1:1), MAR20209 and MAR20210 (adopt, or leave out until a second laboratory is read) (section 13).
11. C6b: does a peroxisomal pore gene (PXMP2, now on 40 reversible transports upstream) count as a 'pore' under decision 9.112? (section 13.3)
12. M1: SERCA merged node, with or without the luminal proton countertransport (section 5.1).
13. M2: SPCA merged node, where its product lands: as on main until P6 is ruled, or a Golgi pool if one is created (section 5.2).
14. M3: ER release as two nodes by channel family (IP3 receptors, ryanodine receptors) or one node (section 5.3).
15. M4: TMCO1: a node of its own, inside a single release node, or left out for now (section 5.4).
16. For the session to put, not this pass: does the rebuild wait for the owner's rulings on all 155, or on group 1 and the changed reactions only?

## Refusals
[
 "https://www.rhea-db.org/rhea?query=rhea:30391+OR+...&columns=rhea-id,equation,ec,uniprot&format=tsv&limit=50 : refused by the site's robots file, 8 December 2026 03:11 UTC; respected. Rhea ids are cited from UniProt's catalytic-activity lines instead.",
 "https://www.cell.com/cell/fulltext/S0092-8674(16)30496-2 (Wang et al. 2016, TMCO1 full text): refused by the site's robots file, 8 December 2026 03:31 UTC; respected. No PMC copy exists, so the full text is unread; this is the address for the owner to open."
]

## Independent check: verdict fix, blocking 5
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.check.md

Verdict: fix. The record can stand once five things are corrected in it; nothing found makes it unsound. Ran on Fable 5.2 throughout, with no fallback.

**What holds**
- **Counts:** rerunning `list_changes.py` gives byte-identical outputs. An independent count from the two `reactions.tsv` files gives 155 removed, 26 added, 102 with a twin and 53 without; the table of 155 matches, and every removed id has a section.
- **Quotations:** all 282 quoted strings were traced. UniProt quotes sit in the row of the accession named, with entry versions matching. Upstream quotes sit in the merge message of the pull request named. All 46 paper quotes sit in the abstract or full text of the PMID named. The five Reactome reactions and both GitHub search answers read as quoted.
- **Sources:** every cited paper exists with the identifiers given; none is a preprint. According to PubMed, six load-bearing ones are as cited: Wang 2016 (https://doi.org/10.1016/j.cell.2016.04.051), Rasola 1995 (https://doi.org/10.1016/0014-5793(95)01052-g), Chen 2023 (https://doi.org/10.1126/sciadv.add9742), Matskevitch 1999 (https://doi.org/10.1074/jbc.274.24.16709), Juge 2009 (https://doi.org/10.1074/jbc.M109.062414), Bong 2024 (https://doi.org/10.1038/s41420-024-02183-0).
- **Licences:** Human-GEM's and the four article licence sentences are confirmed.
- **Rulings and brief:** the owner's rulings are quoted correctly, the record chooses nothing, and every part of the brief's "What to return" is present.

**Blocking, all fixable in the record**
- **A. ABCC2/ABCC3 (section 15.4 and two drafted rows):** the record says neither UniProt entry names a taurine-conjugated bile acid. The saved rows name taurocholate and glycocholate for ABCC3 and taurolithocholate sulfate for ABCC2; the pass read a truncated digest.
- **B. MAR06815 (section 17.3):** the twin MAR12023 is reversible in both releases, not "one-way", so no direction is lost.
- **C. SPCA ratio (section 14.3):** UniProt's 1 Ca2+ line is counted as the second source, but it is the identical line UniProt gives SERCA, which section 5.1 sets aside.
- **D. Licences (section 1):** UniProt's and Reactome's are relied on with no sentence quoted and no route tried.
- **E. Question L1 option (b):** the reactions it would add are misstated. Counted from the model files they are MAR06793, MAR07634, MAR08441, MAR11142 and MAR11188, not MAR06813 and MAR06877; MAR11142 and MAR11188 are nowhere in the record.

The report also lists 14 minor findings (the structured findings group them), including a heading miscount, two understated UniProt lines, row kinds that do not exist, and 16 bibliography drafts still lacking a PubMed read.

**Requests**
- Unanswered permission requests: none.
- Transient and outstanding: `https://rest.uniprot.org/help/license` answered HTTP 500 three times.
- Refused by robots and respected: `https://ftp.uniprot.org/pub/databases/uniprot/LICENSE`.
- Text addressed to an AI assistant: none on any web page. The PubMed connector's result carries a notice asking for attribution and DOI links; reported here and followed by giving the DOIs.

Nothing but the check report and its progress log was written. The log is beside the report and beside the brief; scratch scripts and pages are in `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P2_check_work/`.

## Fix after the check (fixed: True, model claude-fable-5-2 (Fable 5.2))
All five blocking findings and all eleven minor ones were re-checked against the saved sources or the two Human-GEM model files and found real; none is disputed, so no line was added to the check report. The record is corrected in place (it was read only by the check and is unfiled), each correction dated where it stands, and a new section 19 lists them all.

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08.md
Progress log: /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P2_9151_transmitter_calcium_changes.progress.md ("Fix pass after the independent check", steps 0 to 8)

Blocking findings:
- A (section 15.4, rows MAR10103 and MAR10101): the saved UniProt rows were re-read whole. ABCC3 is given taurocholate and glycocholate, ABCC2 sulfated bile salts only, ABCB11 cholate and taurine/glycine conjugates; hyocholate and taurohyocholate are named for none. The paragraph is rewritten and option (ii) of R29/R30 now rests on substrate class. An option R29 (iii) (ABCB11 only) is added, not drafted as a row. The `source_2` and note cells of the two rows in `proposed_rows_2026-12-08.csv` are corrected; the proposed value is unchanged.
- B (section 17.3): the twin MAR12023 is reversible in both releases (bounds -1000/1000, GSTM2 only). Only the 19 genes are lost; the description and R112 (ii) are reworded.
- C (section 14.3, also 5.2 and 8): UniProt's line is withdrawn as a source for SPCA's 1 Ca2+ per ATP, since it is identical for SERCA. The record now says the ratio rests on two curated models and one structural paper (Chen 2023), with no transport measurement. This weakens the basis of the proposed merged SPCA node.
- D (section 1):
  - UniProt's licence is now quoted from the provider's own paper: "UniProt resources are available under a CC-BY (4.0) license via the web at https://www.uniprot.org/." (UniProt Consortium 2021, PMID 33237286, PMC7778908, full text saved).
  - Reactome's licence is named as unverified. Routes tried: the licence page (refused by robots, respected); the export header (no terms); five Reactome NAR papers, 2016 to 2024 (they say "open-source and open-access" and name no data licence); the source repositories (software licences only). The address for the owner to open is https://reactome.org/license.
- E (section 2.2, question L1): recounted from the model files. Option (b) adds five changed reactions: MAR06793, MAR07634, MAR08441, MAR11142, MAR11188. It does not reach MAR06813 or MAR06877, so a wider option (c) for the quinones is named, uncounted. MAR06793 is now marked changed, not removed.

Minor findings, all corrected:
- Section 16.3's heading says 12 removals; section 16's count is 35 with a second source and 15 on upstream's argument; 16.4's option (iii) is withdrawn.
- 17.6 quotes CYP4F2's tocopherol line and 17.4 quotes NEU1's line whole.
- 16.1 gives each surviving vitamin D reaction's change; 17.1 says MAR01611 lost CYP27A1.
- Row kinds in prose are the ones the corrections table has, and C13/C14 (ii) says no kind removes a reaction.
- F4 is said to be read from the export, not a built graph; the code comment is at line 189; the SLC13A3 quotation matches the saved row; the Rhea request's form is given.
- For sections 16 and 17, a new `reaches_graph_table.py` writes `reaches_graph_155.tsv`, applying main's vesicular-shortcut rule to each removal and twin. Of group 3, only MAR00087 and its twin MAR07736 are deleted by it, and none holds an ion of the electrical layer. This is a reading of main's code on the model files, not a count on a built graph.

One error beyond the check's list: the saved NEU1 row names no partner of the multienzyme complex, so the claim that UniProt supports CTSA and GLB1 "in part" had no basis. Section 17.4 and the drafted MAR00826 row are corrected.

No page read carried text addressed to an AI assistant. No permission request was made, so none went unanswered. Nothing was committed, and no config, code, decision log or study-sheet file was touched.

Remaining: - Reactome's licence is unverified. The owner needs to open https://reactome.org/license; whether the record's use of Reactome (the merged calcium-store steps, finding F4) may stand on `docs/data_sources.md` row 69 until then is the owner's or the session's call.
- `https://rest.uniprot.org/help/license` answered HTTP 500 seven times on 8 December 2026 (03:50 to 04:15 UTC, three to the check and four to this pass). It is transient and to be repeated on the same host; the help-search address on that host also answered 500 once. UniProt's licence sentence is so far read only in the provider's 2021 paper.
- `https://api.github.com/repos/reactome/reactome.github.io/readme` answered 403; it was taken as a refusal and not repeated.
- SPCA's 1 Ca2+ per ATP has no transport measurement behind it; one is owed before M2 is read as settled.
- New owner-facing options created by the corrections, none ruled: L1 option (c), the wider quinone list, uncounted; R29 (iii), ABCB11 only for unconjugated hyocholate.
- MAR11142 and MAR11188, which option (b) of L1 would bring in, have no section and no source read.
- UniProt statements of absence made through the truncating digest elsewhere in sections 13 to 17 were not all re-read in the saved rows (section 19.12). A row drafted from one should be re-read first.
- 16 of 29 drafted bibliography entries are still DRAFT (no PubMed record read) and cannot be filed yet.
- Still unread, as before: Rasola 1995 and Wang 2016 full texts; the four papers the hyocholate reactions cite; an end-to-end read of Yang 2022; PR 1177's diff.
- The two robots refusals from round 2 (Rhea, cell.com) have no saved answer, only the progress-log lines.
- The check's comparison of all 102 removal/twin pairs for direction was not repeated by this pass.
