# Independent check of `item21_9151_transmitter_calcium_changes_2026-12-08.md` (pass P2, decision 9.151 step (3))

Check run on Fable 5.2 (`claude-fable-5-2`), 8 December 2026. It checks the record, its folder
`item21_9151_transmitter_calcium_changes_2026-12-08/`, its progress log and its brief. Nothing in the record, its
folder, the decision log, the configs or the code was edited. The check's own scripts and pages are in scratch:
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P2_check_work/`
(progress log beside the brief: `P2_9151_transmitter_calcium_changes.check.progress.md`).

**Verdict: fix.** The record can stand once five things are corrected in it (section 1 below). Its counts
reproduce, all 155 removals have a section, every quotation was found where the record says it is, every cited
paper exists with the identifiers given, and it rules nothing. The five blocking findings are four misstatements of
what a saved source or the model file says, each feeding an option or a drafted row put to the owner, and two
licences relied on with no sentence quoted.

**Graph the numbers are from.** As in the record: the two releases' model files (v2.0.1, the pin, commit
`93e8d292a0cb`, confirmed as tag `v2.0.1` in the upstream clone; v2.1.1, the held copy of 4 December 2026). No graph
on v2.1.1 exists, and this check built none.

## 1. Blocking findings (each can be fixed in the record)

### A. Section 15.4 and two drafted rows misstate what the saved UniProt rows say of ABCC2 and ABCC3

The record: "UniProt Q92887 (ABCC2, version 229) and O15438 (ABCC3, version 220) describe transport of 'substrates
conjugated with glucuronate, glutathione or sulfate'; neither names an unconjugated or taurine-conjugated bile acid
in the lines read. So ABCB11 has a second source for the family; ABCC2 and ABCC3 on these two reactions rest on the
model's own annotation".

The saved page `pages/uniprot/ddfa00f336014698.txt`, same entries and versions:

- O15438 (ABCC3), function: "Can transport various bile acid conjugates such as taurocholate, glycocholate,
  taurochenodeoxycholate-3-sulfate and taurolithocholate-3-sulfate", with catalytic-activity lines
  "taurocholate(in) + ATP + H2O = taurocholate(out) + ADP + phosphate + H(+)" and the same for glycocholate.
- Q92887 (ABCC2), function: "transports sulfated bile salts such as taurolithocholate sulfate", with the activity
  line "taurolithocholate 3-sulfate(in) + ATP + H2O = taurolithocholate 3-sulfate(out) + ADP + phosphate + H(+)".

So UniProt gives ABCC3 the same kind of family-level support it gives ABCB11 (taurine- and glycine-conjugated bile
acids, 1 ATP), and gives ABCC2 a sulfated taurine conjugate. Hyocholate and taurohyocholate are named for none of
the three. The cause is the pass's reading through `uniprot_digest.py`, which prints the first N characters of each
field. To fix: correct the paragraph in 15.4; reword option R29/R30 (ii), whose ground "no source read gives ABCC2
this substrate" holds equally of ABCB11 and ABCC3; and correct the `source_2` cell of the rows for MAR10103 and
MAR10101 in `proposed_rows_2026-12-08.csv` ("names only 'substrates conjugated with glucuronate, glutathione or
sulfate' in the lines read").

### B. Section 17.3: the twin of MAR06815 is reversible, not one-way

The record: twin MAR12023 "**GSTM2 only**, one-way" and "Same step, 19 genes lost and the reverse direction lost".
In both releases' `Human-GEM.yml` MAR12023 has lower bound -1000 and upper bound 1000 (reversible), unchanged; the
pass's own `show_reactions.py` prints it with `<=>`. The 19 lost genes stand; the lost direction does not. Option
R112 (ii) ("restore the twenty-gene reversible form") should be reworded accordingly. I compared direction and gene
rule of every one of the 102 removal/twin pairs against the text (table in my progress log's step 11); this is the
only direction error found.

### C. Section 14.3 counts a line as SPCA's second source that section 5.1 sets aside

14.3: "With UniProt's 1 Ca2+ line that is two sources for the merged SPCA node's ratio." The saved UniProt rows
give ATP2A1 (O14983, SERCA) and ATP2C1/ATP2C2 (P98194, O75185) the identical line, "Ca(2+)(in) + ATP + H2O =
Ca(2+)(out) + ADP + phosphate + H(+)", RHEA:18105. Section 5.1 calls that same line, for SERCA, "Rhea's class form
and not a measured ratio" (which is the pass's inference, not a quotation), and SERCA's ratio is 2. A line that reads
the same for a 2:1 pump and a 1:1 pump cannot be the second source for 1:1. As read, SPCA's 1 Ca2+ per ATP rests on
the two curated models (Human-GEM MAR20214, Reactome R-HSA-936883) and one primary paper (Chen et al. 2023, a
structure: "SPCA1 lacks another metal-binding pocket (site I)", an inference to stoichiometry and not a transport
measurement). The record should say so in 14.3 and in section 8's row for the merged steps.

### D. UniProt's and Reactome's licences are relied on with no sentence quoted

Section 1 gives "CC BY 4.0, as `docs/data_sources.md` rows 59-62 record" and "CC0, as `docs/data_sources.md` row 69
records", each "not re-read", and section 9 says "the licences stand as `docs/data_sources.md` records them".
Those rows hold the licence name only, no sentence, and `docs/label_source_review.md` holds no sentence for either.
UniProt is the second source for most of the record, and Reactome is one of the two sources of every merged
calcium-store step. The record tried no route for either. Routes this check tried for UniProt, 8 December 2026:

- `https://rest.uniprot.org/help/license`: HTTP 500 at 03:50, 03:52 and 03:52 UTC. Transient, not a refusal; still
  to be repeated on the same host.
- `https://www.uniprot.org/help/license`: read (200), but it is the site's JavaScript shell and carries no licence
  text (saved `P2_check_work/pages/47530c4ca2230b56.html`).
- `https://ftp.uniprot.org/pub/databases/uniprot/LICENSE`: refused by the site's robots file; respected.

To fix: read and quote each sentence (UniProt's REST help page once it answers; Reactome from its publications, as
the record itself proposes), or name each licence as unverified with the routes tried. Human-GEM's licence is
confirmed (section 3 below), as are the four article licence sentences.

### E. Question L1, option (b): the reactions it would add are misstated

The record: option (b), adding "the named precursors" (5-HTP, L-DOPA, choline, tyrosine, tryptophan), "adds
MAR07634, MAR06813, MAR06877 and MAR08441 to the changed reactions step (3) reads" (section 12: "adding 4 changed
reactions"). Listed from the two model files with those five names (the pass's `read_model`, exact names):

- changed: **MAR06793, MAR07634, MAR08441, MAR11142, MAR11188** (five);
- removed: MAR00052, MAR04696, MAR08544 (all three already among the 155);
- added: none.

MAR06813 (dopamine-O-quinone to dopaminochrome) and MAR06877 (5-S-cysteinyldopa and L-dopaquinone) hold none of the
five names, so option (b) as worded does not add them; MAR11142 ("Hydrolysis of ProHisTyr") and MAR11188
("Hydrolysis of TrpProGly"), each losing an H+, appear nowhere in the record. The option's effect was taken from
the 24 November working list and not counted from the files. Section 2.2's table also marks MAR06793 "(removed)";
it is changed (it is the twin of the removed MAR08544). To fix: restate option (b) with the counted list, and say
whether the owner is being offered the five names or a wider set that would reach the quinones.

## 2. Minor findings

1. **Section 16.3's heading says "11 removals"; it lists 12** (R45 to R56; section 12 says "twelve"). Section 16
   sums to 50 only with 12.
2. **Section 16's closing count is stale**: "for MAR01806 and MAR03209 one look is owed" was answered in 17.1, and
   16.4 still carries option (iii) for a case 17.1 closes.
3. **Section 17.6** says the digest "did not print CYP4F2's tocopherol line itself". The saved row P78329 has it:
   "Catalyzes omega-hydroxylation of the phytyl chain of tocopherols (forms of vitamin E), with preference for
   gamma-tocopherols over alpha-tocopherols". The removal has direct UniProt support; the record understates it.
4. **Section 17.4 and the MAR00826 row**: NEU1's line is not cut in the saved row; it ends "in the multienzyme
   complex".
5. **Section 16.1**: "whose cofactor is made NADPH where it was NADH" holds for MAR02132 only. MAR02134 and
   MAR02136 had no nicotinamide cofactor; MAR02130, MAR02138, MAR02143 and MAR02145 already used NADPH; MAR02140
   keeps NADH in v2.1.1. MAR02138 and MAR02140 already carried CYP24A1.
6. **Section 17.1**: the twin MAR01611 itself lost CYP27A1 between the releases (v2.0.1 CYP27A1, v2.1.1 no gene);
   the table gives its v2.1.1 state without saying it changed.
7. **Row kinds named in prose that the corrections table does not have**: `gene_rule`, `reaction_changed` and
   `reaction_removed` (13.2, 13.3, 13.10, 15.4, 17.1, 17.4, 17.9). The table's kinds are `reaction_gene_rule`,
   `reaction_equation`, `reaction_added` and others; it has none that removes a reaction, so C13/C14 (ii) would
   need a new kind or a deletion in the build. The eight drafted rows use existing kinds.
8. **F4 is read from the export, not from a graph.** Reaction 352029 is in the held `R-HSA-112316.sbml` exactly as
   quoted, but section 12 calls F4 "a finding about the graph as built". No neuronal graph on the v98 exports was
   read by the pass or is at hand (the v0.4 release graphs hold no such node). The export reading is right; the
   wording should carry what it was read on.
9. **`reactome_import.py`, line 188**: the quoted comment is at line 189 of the worktree's file.
10. **UniProt quotations with an evidence tag dropped inside the quotation marks and no ellipsis**: Q8WWT9's
    tissue line reads "Expression is highest in kidney (PubMed:16331647). Detected in ..." in the saved row.
11. **Bibliography drafts**: 16 of the 29 entries are marked DRAFT (fields from Europe PMC only), which the
    convention of commit `8ad304c` does not allow to be filed; the record says so. All 29 agree with the saved
    Europe PMC records on year, volume, pages, DOI, PMC id and first author.
12. **Refusals**: the Rhea address in section 11 is abbreviated ("query=..."), and neither refusal (Rhea,
    cell.com) has a saved answer in `pages/`; the progress log holds the times.
13. **Papers read as abstracts carry no licence sentence** in the record, only Europe PMC's licence field in the
    bibliography notes. Nothing but short quotations is taken from them.
14. **"Reaches the graph"** is said reaction by reaction in sections 3, 13 and 15, and only by group in 16 and 17
    (through section 2.3's general statement). The brief asked for it for each listed reaction.

## 3. What was checked and found right

- **Counts, rerun.** `list_changes.py` rerun into scratch: `removed.tsv`, `changed.tsv`, `added.tsv` and
  `counts.txt` are byte-identical to the record's. Counted independently from the two `reactions.tsv`: 12,877 and
  12,748 reactions, 155 removed, 26 added, 102 with a `rxnRetired` twin and 53 without. `table_155.tsv` holds
  exactly the 155, its twins equal `rxnRetired`, groups 18 / 12 / 125. Every removed id is named in a section of
  its group. 18 + 22 + 7 = 47 under the two lists.
- **Quotations.** 282 quoted strings outside the table of section 7. 246 are verbatim in the record's saved pages
  (compared on letters and digits); the others are the owner's words, the brief, code, model names or the record's
  own labels, each traced. By source:
  - UniProt (four saved answers, 103 entries): every accession's gene and entry version match the saved row, and
    every quotation is in the row of the accession named before it.
  - Upstream merge messages (20 saved): every quotation is in the message of the pull request the record names.
    The messages of 1106 and 1107 repeat 1105's text; the record attributes to the earliest.
  - Papers: all 46 paper quotations are in the abstract or saved full text of the PMID named before them.
  - Reactome: reactions 427910, 936883, 169683, 2855020 and 352029 read directly in the held v98 exports;
    participants, stoichiometry, catalysts, regulators and notes as the record gives them.
  - GitHub search answers (two saved): pull requests 1123 and 1177, bodies as quoted; 1177 merged 31 October 2026,
    commit `6d540fec`, 280 commits past `v2.1.1`.
- **Paraphrases of UniProt checked against the full rows**: all hold except findings A and minor 3 and 4 (VMAT2
  lists no 5-HTP; SLC10A1 lists taurohyocholate, neither lists hyocholate; KYAT1, SLC13A3, ALDH7A1, COQ6, CYP4V2,
  CYP2E1, CYP2J2, GSTM2, GSTK1, NQO1, CYB5D1, FAM227B, FUT6, CYP4F3/8/11/22 and SLC16A1 as described).
- **Sources exist.** All 31 papers the record quotes or drafts have a saved Europe PMC record with the PMID, DOI
  and PMC id given. According to PubMed (connector, read 8 December 2026), six of the load-bearing ones are as
  cited: Wang et al. 2016 ([DOI](https://doi.org/10.1016/j.cell.2016.04.051)), Rasola et al. 1995
  ([DOI](https://doi.org/10.1016/0014-5793(95)01052-g)), Chen et al. 2023
  ([DOI](https://doi.org/10.1126/sciadv.add9742)), Matskevitch et al. 1999
  ([DOI](https://doi.org/10.1074/jbc.274.24.16709)), Juge et al. 2009
  ([DOI](https://doi.org/10.1074/jbc.M109.062414)) and Bong et al. 2024
  ([DOI](https://doi.org/10.1038/s41420-024-02183-0)). All are journal articles; none is a preprint.
- **Licences confirmed.** Human-GEM `LICENSE.md` at tag `v2.1.1` (git): headed "Attribution 4.0 International".
  The licence sentences of Bong 2024, McGilvray 2020, Yang 2022 and Chen 2023 are in their saved full texts as
  quoted.
- **Second sources.** Where a row or option rests on one source the record says so ("upstream alone", "one
  source", "rests on UniProt"), with the second sources tried, except finding C.
- **Owner's rulings.** "yes. All 155", "I don't mean have two nodes in the graph. I meant have one node based on
  the two sources obviously.", "c13 after", "hold out" and the MAR03138 ruling are quoted as the scratch answers
  and row 9.151 on `records-partD-1207` hold them. The record chooses nothing: every R, C, M, L and U item is put
  as options, the 8 December calcium ruling is not used as precedent for BGT1 or TMCO1, MAR03138 is left as ruled,
  and whether the rebuild waits for all 155 is left to the session.
- **Brief.** Every part of "What to return" is present: lists and counts by list, sections for all 155 with twin,
  second source and options, the table of 155, the three merged steps with M1 to M4 and TMCO1's placement, drafted
  rows, bibliography drafts, refused requests, nothing unread. The Golgi pair and MAR11311 are left to P6 and P1.
- **Code readings** (F1, F2, section 2.3, the TRIC lines) and the model forms of the reactions sections 3, 5, 13
  and 15 rest on: confirmed on the worktree and with `show_reactions.py`.
- **Wording.** The record and its drafts do not use the word CLAUDE.md asks to avoid.

## 4. Requests

- Unanswered permission requests: none (none was made).
- Transient and outstanding: `https://rest.uniprot.org/help/license` (HTTP 500 three times).
- Refused and respected: `https://ftp.uniprot.org/pub/databases/uniprot/LICENSE` (robots).
- Text addressed to an AI assistant: none on any web page. The PubMed connector's result carries a notice to the
  assistant asking for attribution and DOI links on every use; it is reported here and the DOIs are given above.
