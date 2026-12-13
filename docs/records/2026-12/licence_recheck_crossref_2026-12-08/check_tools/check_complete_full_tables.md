# Completeness check of the Crossref licence re-check draft (8 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The full tables behind
> `licence_recheck_crossref_2026-12-08.check_complete.md` (Opus 5.5, 8 December 2026), kept by that check beside its
> scripts. The filing note of `licence_recheck_crossref_2026-12-08.md` says what is applied (nothing), which questions
> to the owner are open, and where each scratch path named here is filed.

**Status: a critic's report, written in scratch by an Opus pass on 8 December 2026; not committed.** It changes no file
in the repository. The worktree `record-answers-1208` (commit `666599cc1b70ba21699546660dcc9b3ddf17af4d`) was read only.

**What was checked.** The draft record `licence_recheck_crossref_2026-12-08.md` (beside this file) lists 1525 places in
104 files, found by five sort passes over files chosen by one regular expression (batch 1, 15 files; batch 2, 30;
batch 3, 25; batch 4, 25; the nine `.bib` files). This pass searched the worktree in ways those passes did not: every
tracked file (1969), other wordings, bib entries embedded in records, configuration and record tables, page manifests,
and passages about works whose licence the repository relies on without stating it. It then compared what it found
with the draft's places (path and line) and with the 716 DOIs the draft names (626 of them fetched from Crossref).
It also drew 15 rows of the draft's table at random and read each place.

**Rule held in view.** CLAUDE.md, "A licence is verified", as ruled on 8 December 2026: a Crossref licence entry for
the version of record ("vor") or of unspecified version, once in force, verifies the work's licence alone; "tdm" does
not; "am" does not verify the version of record. This pass fetched nothing and judged no licence; it only finds
places. No content of any work was appraised.

**Model.** Opus, by the owner's instruction of 8 December 2026 ("change license verification in general to opus").

**Counting convention.** "Place" is used as the draft uses it: a passage that states or implies that a published work's
licence is unverified, owed, held only as a text-and-data-mining entry, absent from Crossref, resting on one index's
field or flag, or relied on for later verification. The sort passes' own precedent (sort_bib, step 3) counts a note
that rests only on Europe PMC's licence field, an `isOpenAccess` flag or PubMed's copyright record as unverified; this
report applies the same precedent.

## 1. Summary

The draft is not complete. Its places are accurate where they exist (section 5: all 15 sampled rows hold, one
citing a line inside its passage rather than the first), but the file selection left out whole records and tables, and the bibliography sort read notes only when they carried licence wording.

**Works the draft never reached (no place, DOI not among its 716):**

- **`docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md`** (not in any batch). Section 11, lines 479-483, says
  of every abstract the record quotes "I did not verify any article's licence at its publisher"; lines 621-622 say the
  two saved full texts' licences were "not verified at the publisher". Its table
  `ph_optimum_curation_9135_2026-12-08_rows.csv` (43 rows, lines 2-44) gives each row the licence cell "Europe PMC and
  PubMed abstracts quoted in short extracts, each article under its own terms". **57 of the record's 59 works are not
  in the draft** (section 2.1); their `docs/references.bib` notes (lines 21331-22098) carry no licence wording, which
  is why the bibliography sort passed them.
- **`docs/records/2026-12/item_level_trial_effects_2026-12-05.md`** (the record; the sort read only its progress log).
  Its source tables (lines 49-116) have a Licence column: 43 rows, 21 of them "not determined" (mostly subscription
  papers), the others one index's field, "not checked" or "none stated"; section 9 (lines 270-275) says every licence
  in the tables "falls short of 'A licence is verified'". **23 of the 43 rows name 36 publications the draft does
  not hold by DOI or PMID** (most give a PMID only), and the record's own rows are missed places for all 43
  (section 2.2).
- **`docs/records/2026-12/receptor_plasticity_design_2026-12-05.md`**, bib entries at lines 1175-1666: 39 works, 37 of
  them "ABSTRACT ONLY ... Europe PMC isOpenAccess N", none in `docs/references.bib` and **none in the draft**
  (section 2.3).
- **`docs/drafts/pineal_9_156_bib_entries_2026-11-28.md`**, lines 42-277: 19 works for decision 9.156, 18 "not open
  access" and one on Europe PMC's field alone, none in `docs/references.bib` and **none in the draft** (section 2.4).
- Single works in prose places outside the 104 files (section 2.5): van Harten 1993
  (10.2165/00003088-199324030-00003), Sutherland et al. 2001 (10.1042/bj3530091), Mori et al. 2002
  (10.1113/jphysiol.2001.013147) and Luo and Chen 2013 (10.1016/j.jspi.2012.08.015).

**Places missed whose works the draft did re-check through another place (section 3):** 122 bib-entry notes in
eight `.bib` drafts the sort did not read and in eleven records that embed bib entries (section 3.1; two of these
works, van Harten 1993 and Luo and Chen 2013, are the ones in section 2.5); 43 prose or table places (204 lines,
counting ranges) in 40 files outside the 104 (section 3.2); and 16 places (73 lines) inside 10 of the 104 files
(section 3.3), reached by wordings the sort did not search for ("not open access", "copyright record", "QUOTATION
ONLY", "own terms", "Unverified; short quotation only", "needs permission"). Three more places state a restrictive
licence already verified (section 3.4). These works are re-checked, but the draft's section 5 proposes no text for
these places, so they would keep their old wording.

**Works the repository relies on without ever stating a licence (section 4):** 1236 of the 1814 notes in
`docs/references.bib` carry no licence wording at all (1151 with a DOI, 144 of them re-checked by the draft through
other places); 344 bib entries in records or drafts likewise; tables in `configs/` and `docs/` that transcribe or quote
works (for example `configs/kalvass2007_table2.csv`, Table 2 of Kalvass et al. 2007 in 136 rows, and the
`docs/curated_*.csv` tables with their supporting quotations); and committed raw search outputs that hold publishers'
abstracts. Whether each of these is a licence the repository "relies on" is for the session or the owner; they are
listed because the brief asked for them.

## 2. Works the draft never reached

### 2.1 The pH-optimum curation record (decision 9.135)

Prose and table places, none in the draft:

| Place | What it says | Works |
|---|---|---|
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md:479-483` | "Europe PMC's own licence field reads "cc by" for the J Biol Chem papers and for Murtas 2017, Hinkovska-Galcheva 2018 and Simcikova 2019, and is empty for the others; I did not verify any article's licence at its publisher, because no article's text or data is taken beyond a quoted sentence. If a figure is digitised later, that article's licence must be verified first." | all 59 works of the record's bib drafts (57 below, plus simcikova2019identification and koncitikova2019kinetic, which the draft has through other places) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md:621-622` | "Licences of the two saved full texts: Europe PMC's record gave "cc by" for both in round 1; neither was verified at the publisher" | Hayman et al. 1989 (10.1042/bj2610601) and Malmstrom and Aberg 1982 (10.1042/bj2010489), both below |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_rows.csv:2-44` | licence cell of every row: "Europe PMC and PubMed abstracts quoted in short extracts, each article under its own terms (record section 11)" | the source_1/source_2 works of each of the 43 rows (most among the 57 below) |
| `docs/references.bib:21331-22098` | the 57 notes of the same works (copied from the drafts) state no licence at all | the 57 below |

Nineteen of the 57 are J Biol Chem papers (DOIs `10.1074/jbc.*` and `10.1016/s0021-9258(...)`), the journal whose
Crossref records gave "vor" CC BY 4.0 entries for other works in the draft; this pass fetched nothing, so their
verdicts are not stated here.

The 57 bib-draft entries (`docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib`), none covered by the draft; each note holds no licence wording, so the collective passage above is their only licence statement.

| Place | Work (key) | DOI | DOI in draft | What the note says (shortened) |
|---|---|---|---|---|
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:27` | Atkinson 1997 (atkinson1997cytosolic) | 10.1016/s0076-6879(97)81019-1 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:41` | Baricos 1988 (baricos1988kidney) | 10.1042/bj2520301 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:54` | Bernardo 1995 (bernardo1995purification) | 10.1074/jbc.270.19.11098 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:67` | Chen 1996 (chen1996purification) | 10.1074/jbc.271.22.13077 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:80` | Cho 1998 (cho1998enzymatic) | 10.1046/j.1471-4159.1998.71010323.x | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:93` | Cho 2000 (cho2000vitro) | 10.1002/(sici)1097-4547(20000101)59:1<32::aid-jnr5>3.0.co;2-a | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:106` | Clarke 1987 (clarke1987liver) | 10.1016/0003-9861(87)90616-3 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:119` | Fagerlund 2006 (fagerlund2006effects) | 10.1016/j.abb.2006.03.010 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:132` | Fairhead 2008 (fairhead2008heavy) | 10.2174/092986608783330468 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:145` | Frigon 1978 (frigon1978plasma) | 10.1016/s0021-9258(17)37987-5 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:158` | Gao 2005 (gao2005identification) | 10.1111/j.0022-202x.2005.23761.x | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:171` | Gassler 2007 (gassler2007regulation) | 10.1053/j.gastro.2007.06.005 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:185` | Hashimoto 2015 (hashimoto2015active) | 10.1371/journal.pone.0145067 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:199` | Hayman 1989 (hayman1989purification) | 10.1042/bj2610601 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:212` | He 2003 (he2003purification) | 10.1074/jbc.m301936200 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:226` | Hinkovska-Galcheva 2018 (hinkovskagalcheva2018determinants) | 10.1194/jlr.m084012 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:239` | Hofinger 2007 (hofinger2007recombinant) | 10.1093/glycob/cwm003 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:266` | Janckila 2002 (janckila2002stable) | 10.1016/s0009-8981(02)00280-2 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:279` | Kelson 1997 (kelson1997liver) | 10.1016/s0304-4165(96)00126-2 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:292` | Kurys 1989 (kurys1989aldehyde) | 10.1016/s0021-9258(18)83802-9 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:304` | Leone 2019 (leone2019hidden) | 10.1016/j.ijbiomac.2019.07.138 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:317` | Li 1996 (li1996expression) | 10.1042/bj3130057 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:331` | Li 2011 (li2011identifying) | 10.1039/c0mb00244e | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:344` | Liao 1996 (liao1996cloning) | 10.1074/jbc.271.45.28348 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:357` | Lin 2001 (lin2001cloning) | 10.1074/jbc.m011084200 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:370` | Lloyd 2007 (lloyd2007characterisation) | 10.1080/14756360701425360 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:384` | Malmström 1982 (malmstrom1982biosynthesis) | 10.1042/bj2010489 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:397` | Mao 2001 (mao2001cloning) | 10.1074/jbc.m102818200 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:411` | Mason 1986 (mason1986elastinolytic) | 10.1042/bj2330925 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:425` | Matzner 2009 (matzner2009saposin) | 10.1074/jbc.m809457200 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:438` | Monti 2004 (monti2004molecular) | 10.1016/j.ygeno.2003.08.019 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:451` | Morena 2014 (morena2014analytical) | 10.1021/ac4023555 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:464` | Murtas 2017 (murtas2017biochemical) | 10.3389/fmolb.2017.00088 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:477` | Nomura 1996 (nomura1996characterization) | 10.1006/bbrc.1996.1733 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:490` | Orlacchio 2001 (orlacchio2001alpha) | 10.1007/pl00007827 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:504` | Park 2005 (park2005characterization) | 10.1074/jbc.m508930200 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:517` | Porter 1972 (porter1972cerebroside) | 10.1016/0005-2744(72)90178-7 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:531` | Reitinger 2009 (reitinger2009designed) | 10.1074/jbc.c109.004358 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:544` | Schenk 2009 (schenk2009interaction) | 10.1007/s10719-008-9222-9 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:557` | Sopelsa 2000 (sopelsa2000characterization) | 10.1016/s0009-9120(00)00049-7 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:570` | Soyombo 1997 (soyombo1997molecular) | 10.1074/jbc.272.43.27456 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:583` | Stair-Nawy 1999 (stairnawy1999hyaluronidase) | 10.1006/bbrc.1999.1802 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:596` | Stevens 1975 (stevens1975purification) | 10.1016/s0021-9258(19)41628-1 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:609` | Stinshoff 1975 (stinshoff1975comparison) | 10.1016/0005-2744(75)90293-4 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:622` | Takata 2006 (takata2006polymerase) | 10.1074/jbc.m604317200 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:635` | Torchetti 2011 (torchetti2011synthase) | 10.1111/j.1742-4658.2011.08368.x | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:648` | Tringali 2004 (tringali2004properties) | 10.1074/jbc.m308381200 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:661` | Uyama 2009 (uyama2009characterization) | 10.1016/j.bbalip.2009.07.001 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:675` | Venkatesan 2009 (venkatesan2009lysosomal) | 10.1002/pro.235 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:688` | Verkruyse 1996 (verkruyse1996lysosomal) | 10.1074/jbc.271.26.15831 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:701` | Wei 2006 (wei2006second) | 10.1074/jbc.m606646200 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:714` | Wu 1993 (wu1993expression) | 10.1016/s0021-9258(18)31480-7 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:727` | Xu 1995 (xu1995sugar) | 10.1021/bi00018a011 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:741` | Yi 2022 (yi2022alkaline) | 10.1371/journal.pone.0271540 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:770` | Koren\vc 2015 (korenc2015human) | 10.1111/febs.13499 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:783` | Malmstr\"om 1984 (malmstrom1984biosynthesis) | 10.1016/s0021-9258(17)43635-0 | no | (no licence wording) |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib:796` | Paciotti 2017 (paciotti2017lysosomal) | 10.2741/4478 | no | (no licence wording) |

### 2.2 The item-level trial effects record (decision 9.162)

`docs/records/2026-12/item_level_trial_effects_2026-12-05.md` is not among the draft's 104 files (only its progress
log is). Two kinds of place:

- **Lines 270-275, section 9 ("Licences")**: "Each licence in the tables is one index's field (PMC through the PubMed
  connector, or Europe PMC's `license` field; saved response `83725fdf82cd262d.txt`), not the sentence on the
  article's own page. That falls short of "A licence is verified": before any published table is copied into the
  repository, the licence sentence is to be read on the article and quoted." This covers every row below.
- **The Licence cell of each source row** (tables at lines 49-116; 43 source rows). Under the sort passes' own
  precedent every cell is a place: 21 read "not determined", one "not checked" (two rows), one "none stated in either
  index", the rest one index's field or PubMed's record.

The 43 rows, with whether the draft holds the work's DOI ("draft") or not ("NOT"). Rows marked NOT that carry no DOI
in the record give PMIDs only; the draft, which works by DOI, cannot reach them without a PMID-to-DOI step.

| Line | Work as the record names it | DOI (as recorded) | PMID(s) | Access | Licence cell | In draft |
|---|---|---|---|---|---|---|
| 51 | Hieronymus et al. 2016, Mol Psychiatry, PMID 25917369, PMC4804177, 10.1038/mp.2015.53 | 10.1038/mp.2015.53 | 25917369 | free in PMC | CC BY-NC-ND 4.0 (PMC, via the connector) | draft |
| 52 | Lisinski et al. 2020, Neuropsychopharmacology, PMID 31521062, PMC6969189, 10.1038/s41386-0 | 10.1038/s41386-019-0523-4 | 31521062 | free in PMC | CC BY 4.0 (PMC, via the connector) | draft |
| 53 | Hieronymus, Lisinski, Eriksson 2024, eClinicalMedicine, PMID 39568633, PMC11576391, 10.101 | 10.1016/j.eclinm.2024.102904 | 39568633 | free in PMC | CC BY (Europe PMC's licence field) | draft |
| 54 | Hieronymus et al. 2019, Lancet Psychiatry, PMID 31303567, 10.1016/S2215-0366(19)30216-0 | 10.1016/s2215-0366(19)30216-0 | 31303567 | subscription | all rights reserved (PubMed record) | draft |
| 55 | Boschloo et al. 2023, Transl Psychiatry, PMID 36681669, PMC9867733, 10.1038/s41398-022-022 | 10.1038/s41398-022-02285-2 | 36681669 | free in PMC | CC BY (Europe PMC) | draft |
| 56 | Peters et al. 2021, Brain Behav, PMID 34124858, PMC8413740, 10.1002/brb3.2222 | 10.1002/brb3.2222 | 34124858 | free in PMC | CC BY-NC-ND (Europe PMC) | draft |
| 57 | Montgomery et al. 2014, Int Clin Psychopharmacol, PMID 24172160, PMC4235391 | - | 24172160 | free in PMC | CC BY-NC-ND 3.0 (PMC, via the connector) | NOT by DOI; held by PMID (progress log, "no DOI found") |
| 58 | Faries et al. 2000, J Psychiatr Res, PMID 10696827, 10.1016/s0022-3956(99)00037-0 | 10.1016/s0022-3956(99)00037-0 | 10696827 | subscription | not determined | NOT |
| 59 | Adjunctive aripiprazole, J Affect Disord 2010, PMID 19656577 | - | 19656577 | subscription | not determined | NOT |
| 60 | Desvenlafaxine (PMID 19752839), selegiline transdermal (PMID 18007565), both Psychopharmac | - | 19752839,18007565 | not in PMC | not determined | NOT |
| 61 | Komulainen et al. 2021, Mol Psychiatry, PMID 32939019 | - | 32939019 | subscription | not determined | NOT |
| 62 | Boschloo et al. 2019, World Psychiatry, PMID 31059603, PMC6502416 | - | 31059603 | free in PMC (the connector sends no text) | none stated in either index | NOT by DOI; held by PMID (progress log, "no DOI found") |
| 63 | de Vries et al. 2019, BJPsych, PMID 29952277, PMC7557872 | - | 29952277 | free in PMC | not checked | NOT |
| 64 | Chekroud et al. 2017, JAMA Psychiatry, PMID 28241180, PMC5863470 | 10.1001/jamapsychiatry.2017.0025 | 28241180 | free in PMC (not read) | not checked | NOT |
| 70 | Hieronymus et al. 2022, World Psychiatry, PMID 36073711, PMC9453909, 10.1002/wps.21029 | 10.1002/wps.21029 | 36073711 | free in PMC | none stated ("(c) World Psychiatric Association") | draft |
| 71 | Peters et al. 2021 (as in section 2), PMC8413740 | - | - | free in PMC | CC BY-NC-ND (Europe PMC) | NOT on this row; same work as row 56 (draft) |
| 72 | Thase et al. 2026, Neuropsychiatr Dis Treat, PMID 42344568, PMC13289650, 10.2147/NDT.S5948 | 10.2147/ndt.s594893 | 42344568 | free in PMC | CC BY-NC (Europe PMC) | draft |
| 73 | Khan et al. 2014, Int Clin Psychopharmacol, PMID 24247740, PMC3901802 | - | 24247740 | free in PMC | CC BY-NC-ND 3.0 (connector) | NOT by DOI; held by PMID (progress log, "no DOI found") |
| 74 | Montgomery et al. 2014 (as in section 2), PMC4235391 | - | - | free in PMC | CC BY-NC-ND 3.0 | NOT by DOI; held by PMID (progress log, "no DOI found") |
| 75 | Papakostas et al. 2026, Neuropsychiatr Dis Treat, PMID 41948533, PMC13051242 | - | 41948533 | free in PMC | CC BY-NC (Europe PMC) | NOT by DOI; held by PMID (progress log, "no DOI found") |
| 76 | Floden et al. 2022, CNS Drugs, PMID 35441931, PMC9166828 | - | 35441931 | free in PMC | CC BY-NC (Europe PMC) | NOT by DOI; held by PMID (progress log, "no DOI found") |
| 77 | Park et al. 2020, Acta Psychiatr Scand, PMID 32677051, PMC10072788 | - | 32677051 | free in PMC | "a U.S. Government work ... in the public domain in the USA" (PubMed r | NOT by DOI; held by PMID (progress log, "no DOI found") |
| 78 | Vortioxetine meta-analysis, Eur Neuropsychopharmacol 2016, PMID 27139079 | - | 27139079 | not in PMC | not determined | NOT |
| 79 | Adjunctive brexpiprazole, J Affect Disord 2018, PMID 29055257 | - | 29055257 | subscription | not determined | NOT |
| 80 | Lumateperone in bipolar depression (PMID 36640735), cariprazine in bipolar depression (PMI | - | 36640735,32942346,23485111,22027845,20473067,20581790,43010217 | varies | not determined | NOT |
| 86 | Hieronymus, Kolbaek, Correll, Ostergaard 2021, npj Schizophrenia, PMID 34453057, PMC839778 | 10.1038/s41537-021-00168-x | 34453057 | free in PMC | CC BY (Europe PMC) | draft |
| 87 | Aripiprazole pooled analysis, Schizophr Res 2008, PMID 18790605 | - | 18790605 | subscription | not determined | NOT |
| 88 | Cariprazine, Eur Neuropsychopharmacol 2019, PMID 30470662 | - | 30470662 | subscription | not determined | NOT |
| 89 | Miura et al. 2026, Int Clin Psychopharmacol, PMID 41369302, PMC13015809 | - | 41369302 | free in PMC | CC BY-NC-ND (Europe PMC) | NOT by DOI; held by PMID (progress log, "no DOI found") |
| 90 | Lurasidone pooled, Eur Psychiatry 2015, PMID 25280429 | - | 25280429 | subscription | not determined | NOT |
| 91 | Hopkins et al. 2018, Schizophr Bull, PMID 28981857, PMC5890480 | - | 28981857 | free in PMC | CC BY-NC 4.0 (connector) | NOT by DOI; held by PMID (progress log, "no DOI found") |
| 92 | Iloperidone (PMID 21700430, PMID 22161738) | - | 21700430,22161738 | subscription | not determined | NOT |
| 93 | Lancet Psychiatry 2026, PMID 42456706 | - | 42456706 | subscription | not determined | NOT |
| 94 | Insight item, Eur Neuropsychopharmacol 2017, PMID 27842941 | - | 27842941 | subscription | not determined | NOT |
| 100 | Cazorla et al. 2013, Neuropsychiatr Dis Treat, PMID 23569381, PMC3616130, 10.2147/NDT.S383 | 10.2147/ndt.s38390 | 23569381 | free in PMC | CC BY-NC (Europe PMC) | draft |
| 101 | Cariprazine, Eur Neuropsychopharmacol 2015, PMID 26419293 | - | 26419293 | subscription | not determined | NOT |
| 102 | Quetiapine, J Affect Disord 2007, PMID 17391773 | - | 17391773 | subscription | not determined | NOT |
| 103 | Aripiprazole, paediatric, J Child Adolesc Psychopharmacol 2011, PMID 21823911 (and PMID 23 | - | 21823911,23044285 | subscription | not determined | NOT |
| 104 | Cariprazine irritability and hostility, J Affect Disord 2024, PMID 38657773 | - | 38657773 | subscription | not determined | NOT |
| 113 | Meta-analysis, Compr Psychiatry 2024, PMID 38564872, 10.1016/j.comppsych.2024.152479 | 10.1016/j.comppsych.2024.152479 | 38564872 | not read | not determined | NOT |
| 114 | Venlafaxine XR pooled, Depress Anxiety 2004, PMID 15022148 | - | 15022148 | subscription | not determined | NOT |
| 115 | Quetiapine XR pooled, Hum Psychopharmacol 2011, PMID 22143997 | - | 22143997 | subscription | not determined | NOT |
| 116 | Duloxetine (PMID 29558528, PMC5860757; PMID 18478624), vilazodone (PMID 27486544, PMC49564 | - | 29558528,18478624,27486544,27583543,18084791 | varies | not determined | NOT |

Notes on the table. The "Work" cell is the record's first column cut at 90 characters; the full cell is at the line
given. Row 71 repeats Peters et al. 2021 (row 56, whose DOI the draft holds) and row 74 repeats Montgomery et al.
2014 (row 57). Eight works (rows 57, 62, 73, 75, 76, 77, 89, 91; row 74 repeats 57) the draft does hold, by PMID,
through the progress log's lines 178-184, under "no DOI found" (the draft's lines 1829-1836), so
they are left "unchanged"; the record's own rows for them are still missed places. Rows 64 (Chekroud 2017,
10.1001/jamapsychiatry.2017.0025), 58 (Faries 2000, 10.1016/s0022-3956(99)00037-0) and 113 (Compr Psychiatry 2024,
10.1016/j.comppsych.2024.152479) carry a DOI the draft does not have. Rows 60, 80, 92, 103 and 116 each name two to
seven works. **Counted by work, 23 rows name 36 publications that the draft does not hold at all**, by DOI or by
PMID (each PMID above was searched in the draft text); 21 of those 23 rows read "not determined".

### 2.3 The receptor plasticity design record (39 bib entries)

`docs/records/2026-12/receptor_plasticity_design_2026-12-05.md` embeds a bibliography (a bibtex block from line 1164 to the
end, line 1668) whose entries are not in `docs/references.bib`; the record says (lines 1160-1162) that building them
into the file would be a later research step. The file is not among the draft's 104, and 37 of the 39 entries carry a
DOI, none of them among the draft's 716 (Zou 1996 and Buckholtz 1990 have none). Each note line is a place: 37
read "ABSTRACT ONLY (...; Europe PMC isOpenAccess N)", Hansen 2022 "ABSTRACT ONLY" with "isOpenAccess Y", and Tadokoro
2012 "FULL TEXT HELD" with "isOpenAccess Y"; no note states a licence, and an open-access flag is not one under the
sort's precedent.

| Place | Work (key) | DOI | Licence-bearing words of the note (extracted) |
|---|---|---|---|
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1175` | Ginovart 2009 (ginovart2009d2) | 10.1038/npp.2008.116 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1188` | Muller 1978 (muller1978dopaminergic) | 10.1007/bf00429171 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1201` | Tadokoro 2012 (tadokoro2012chronic) | 10.1093/schbul/sbr006 | FULL TEXT HELD; isOpenAccess Y |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1214` | Kornhuber 1989 (kornhuber1989spiperone) | 10.1007/bf01250639 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1227` | Norman 1987 (norman1987differential) | 10.1523/jneurosci.07-05-01484.1987 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1240` | Leff 1984 (leff1984dopamine) | 10.1073/pnas.81.12.3910 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1253` | Neve 1985 (neve1985denervation) | 10.1016/0006-8993(85)90528-1 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1265` | Zou 1996 (zou1996chronic) | - | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1278` | Dewar 1997 (dewar1997alterations) | 10.1016/s0197-0186(96)00069-1 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1291` | Fuxe 1987 (fuxe1987evidence) | 10.1016/0304-3940(87)90362-4 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1304` | Peroutka 1980 (peroutka1980long) | 10.1126/science.6251550 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1317` | Meyer 2001 (meyer2001paroxetine) | 10.1176/appi.ajp.158.1.78 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1330` | Yatham 1999 (yatham1999decrease) | 10.1001/archpsyc.56.8.705 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1342` | Buckholtz 1990 (buckholtz1990lysergic) | - | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1355` | Gray 2001 (gray2001paradoxical) | 10.1016/s0361-9230(01)00623-2 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1368` | Battaglia 1986 (battaglia1986vitro) | 10.1111/j.1471-4159.1986.tb13008.x | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1381` | Pinto 1994 (pinto1994comparative) | 10.1016/s0026-895x(25)09858-x | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1394` | Wolfe 1978 (wolfe1978presynaptic) | 10.1016/s0022-3565(25)31441-2 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1407` | Bergstrom 1979 (bergstrom1979adrenergic) | 10.1016/s0022-3565(25)31650-2 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1420` | Aarons 1980 (aarons1980elevation) | 10.1172/jci109781 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1433` | Bristow 1982 (bristow1982decreased) | 10.1056/nejm198207223070401 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1446` | Miller 1988 (miller1988tolerance) | 10.1016/s0022-3565(25)20998-3 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1459` | Miller 1988 (miller1988discontinuation) | 10.1016/s0022-3565(25)20999-5 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1472` | Gallager 1984 (gallager1984chronic) | 10.1038/308074a0 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1485` | Tempel 1985 (tempel1985neurochemical) | 10.1016/s0022-3565(25)20595-x | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1498` | Yoburn 1986 (yoburn1986pharmacodynamic) | 10.1016/s0022-3565(25)23908-8 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1511` | Williams 2013 (williams2013regulation) | 10.1124/pr.112.005942 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1524` | Benmansour 1999 (benmansour1999chronic) | 10.1523/jneurosci.19-23-10494.1999 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1537` | Piñeyro 1994 (pineyro1994desensitization) | 10.1523/jneurosci.14-05-03036.1994 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1550` | Benmansour 2004 (benmansour2004regulation) | 10.1016/s0006-3223(03)00676-0 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1563` | Benwell 1988 (benwell1988evidence) | 10.1111/j.1471-4159.1988.tb10600.x | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1576` | Perry 1999 (perry1999increased) | 10.1016/s0022-3565(24)38304-1 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1589` | Shi 1999 (shi1999chronic) | 10.1023/a:1006901005925 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1602` | Chou 1985 (chou1985caffeine) | 10.1016/0024-3205(85)90325-x | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1615` | Green 1986 (green1986chronic) | 10.1172/jci112280 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1628` | Holtzman 1991 (holtzman1991role) | 10.1016/s0022-3565(25)23061-0 | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1641` | Hansen 2022 (hansen2022mapping) | 10.1038/s41593-022-01186-3 | ABSTRACT ONLY; isOpenAccess Y |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1653` | Hamilton 1990 (hamilton1990desensitization) | 10.1111/j.1365-2125.1990.tb05484.x | ABSTRACT ONLY; isOpenAccess N |
| `docs/records/2026-12/receptor_plasticity_design_2026-12-05.md:1666` | Cerrito 1985 (cerrito1985rat) | 10.1002/jnr.490140405 | ABSTRACT ONLY; isOpenAccess N |

### 2.4 The pineal bib draft for decision 9.156 (19 entries)

`docs/drafts/pineal_9_156_bib_entries_2026-11-28.md` holds 19 entries that are not in `docs/references.bib`; the file
is not among the draft's 104 and none of its DOIs is among the 716. The same DOIs are cited in row 9.156 of
`docs/open_decisions.md`, so the works are relied on. Eighteen notes say the work is not open access (abstract
only); Munoz 2022 rests on Europe PMC's "cc by-nc" field alone; Barkovich 1997 has no DOI (PMID 9367320, "Copyright ©
American Society of Neuroradiology").

| Place | Work (key) | DOI | Licence-bearing words of the note (extracted) |
|---|---|---|---|
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:42` | Kaur 2017 (kaur2017circumventricular) | 10.14670/hh-11-881 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:55` | Duvernoy 2007 (duvernoy2007circumventricular) | 10.1016/j.brainresrev.2007.06.002 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:68` | Ermisch 1985 (ermisch1985blood) | 10.1038/jcbfm.1985.49 | ABSTRACT ONLY is held, and PubMed's abstract is cut; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:81` | Greenberg 1976 (greenberg1976peptides) | 10.1016/0091-3057(76)90345-2 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:94` | Matsushima 1975 (matsushima1975ultrastructural) | 10.1002/aja.1001430302 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:107` | Hewing 1985 (hewing1985differential) | 10.1007/bf00214636 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:120` | Moller 1976 (moller1976ultrastructure) | 10.1007/bf00219303 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:133` | Mu\~noz 2022 (munoz2022microglia) | 10.1177/17590914221135697 | Full text held; Europe PMC gives it as open access, "cc by-nc" |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:146` | Duvernoy 2000 (duvernoy2000human) | 10.1080/01616412.2000.11740753 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:159` | M\oller 2002 (moller2002anatomy) | 10.1007/s00441-002-0580-5 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:172` | Horsburgh 2013 (horsburgh2013circumventricular) | 10.1007/s00276-012-1048-2 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:185` | Barkovich 1997 (barkovich1997mr) | - | ABSTRACT ONLY is held: the PMC page https://pmc; not open access; Copyright © American Society of Neuroradiology" on the PMC page, not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:198` | Stoschitzky 1999 (stoschitzky1999influence) | 10.1007/s002280050604 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:211` | Arendt 1985 (arendt1985immunoassay) | 10.1210/jcem-60-6-1166 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:223` | Arendt 1985 (arendt1985some) | 10.1002/9780470720981.ch16 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:236` | Paparrigopoulos 2002 (paparrigopoulos2002melatonin) | 10.1034/j.1600-0447.2002.02342.x | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:249` | Brismar 1988 (brismar1988melatonin) | 10.1111/j.0954-6820.1988.tb17690.x | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:263` | Kiecker 2018 (kiecker2018origins) | 10.1111/joa.12771 | ABSTRACT ONLY is held; not open access |
| `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md:277` | Cowen 1983 (cowen1983atenolol) | 10.1111/j.1365-2125.1983.tb02099.x | not open access |

### 2.5 Single works in places outside the draft's files

| Place | Work | DOI | What the place says |
|---|---|---|---|
| `docs/records/2026-12/owner_upload_paper_2026-12-04.md:188-189`; bib note at line 198; progress log `owner_upload_paper_2026-12-04.progress.md:40` | van Harten 1993, Clin Pharmacokinet (fluvoxamine review; the owner's scan) | 10.2165/00003088-199324030-00003 | "Europe PMC: not open access, not in Europe PMC, no PDF. The page prints "© Adis International Limited. All rights reserved."" The bib note repeats it. No Crossref licence was read. Not in `docs/references.bib`. |
| `docs/records/2026-12/item21_gpx_rows_question32_2026-12-08.md:254-256`; progress log `item21_gpx_rows_question32_2026-12-08.progress.md:50` | Sutherland et al. 2001, Biochem J | 10.1042/bj3530091 | "Europe PMC lists the article as not open access"; abstract only read; "It is an analogue only, so nothing in the rows rests on its full text." Not in `docs/references.bib`. |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08.check_round3.md:78` | Mori, Gähwiler and Gerber 2002, J Physiol | 10.1113/jphysiol.2001.013147 | "Rat, abstract only read here; licence not checked." Not in `docs/references.bib`. |
| `docs/records/2026-12/link_price_2026-12-02.md:436` (bib entry) and `link_price_2026-12-02.progress.md:15` | Luo and Chen 2013, J Stat Plan Inference | 10.1016/j.jspi.2012.08.015 | No licence wording; only the arXiv preprint 1107.2502v1 was read, for its restatement of the extended BIC. The `docs/references.bib` copy (line 17762) is the same. The record's filing note (line 495) says the saved `pages/` and `text/` hold "articles whose licence is not established" and are not filed. |

Not missed after reading: Schwarz et al. 2023 (10.1016/j.redox.2022.102593, `item21_gpx_rows_question32_2026-12-08.md:59-61`)
is verified in place on Crossref's "vor" CC BY 4.0 entry, and the record notes that PubMed's "All rights reserved"
is wrong; Iñiguez-Lluhi et al. 1992, Ueda et al. 1994 and Taussig et al. 1993 in
`answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib` (lines 34-123, no `doi` field) are verified in their
notes on Crossref "vor" entries and are in the draft by PMID. Ishibashi et al. 2018 (10.1016/j.neuropharm.2018.09.036),
named at `decision_9_28_epar_reading_2026-11-28.md:580`, is cited there for its numbers, not its licence; its
`docs/references.bib` note (line 16504) states no licence, so it belongs to section 4. The six GRAC editions of
`docs/label_source_review.md` lines 4321-4325 are in the draft (its row 86, line 4325).

## 3. Places missed whose works the draft re-checks through another place

These works' DOIs are among the draft's 716 (or, for a few, their PMIDs are), so the draft's Crossref verdict reaches
them; but the places below are not among its 1525, and its section 5 proposes no text for them. If the draft's
corrections are applied as written, these places keep their old wording.

### 3.1 Bib-entry copies in records and drafts (122 places)

Copies of `docs/references.bib` entries embedded in records, and `.bib` drafts beside records, that the bibliography
sort did not read (it read the nine `.bib` files of its batch 5; these are other files or embedded blocks). Each place
is the entry's `note` line; the words given are those of the note that make it a place under the sort's precedent.
112 of them are the B1 group of `check_tools/missed_entries.tsv` (notes with negative wording), one (Gautron 2001) was added by hand, and 9 come from its B2
group (notes the classifier put with the verified ones but which rest on an open-access flag, an index's field,
PubMed's copyright record, or say the licence was not examined). Two works here are not in the draft at all, van
Harten 1993 and Luo and Chen 2013 (section 2.5).

| Place | Work (key) | DOI | In draft | Licence words of the note |
|---|---|---|---|---|
| `docs/records/2026-11/anticholinergic_indications_faers_2026-11-07.md:284` | Bergman 2018 (bergman2018anticholinergic) | 10.1002/14651858.cd000204.pub2 | yes | Europe PMC isOpenAccess N, in PMC as PMC6491293; |
| `docs/records/2026-11/anticholinergic_indications_faers_2026-11-07.md:297` | Avillach 2014 (avillach2014coprescription) | 10.1002/pds.3454 | yes | not open access (Europe PMC isOpenAccess N). |
| `docs/records/2026-11/anticholinergic_indications_faers_2026-11-07.md:310` | Shaffer 2004 (shaffer2004tardive) | 10.1331/1544345042467191 | yes | not open access (Europe PMC isOpenAccess N). |
| `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md:334` | Cressman 2009 (cressman2009influence) | 10.1007/s10827-008-0132-4 | yes | Europe {PMC} isOpenAccess N, inPMC Y; |
| `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md:348` | Ullah 2009 (ullah2009influence) | 10.1007/s10827-008-0130-6 | yes | Europe {PMC} isOpenAccess N, inPMC Y; |
| `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md:361` | Nicholson 1998 (nicholson1998extracellular) | 10.1016/s0166-2236(98)01261-2 | yes | {Abstract only (not open access;; Europe {PMC} isOpenAccess N, checked on Fable 7 November 2026); |
| `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md:374` | Jones 1987 (jones1987control) | 10.1113/jphysiol.1987.sp016419 | yes | Europe {PMC} isOpenAccess N, checked on Fable 7 November 2026); |
| `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md:387` | Heinemann 1977 (heinemann1977ceiling) | 10.1016/0006-8993(77)90903-9 | yes | {Abstract only (not open access;; Europe {PMC} isOpenAccess N, checked on Fable 7 November 2026); |
| `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md:401` | Ransom 2000 (ransom2000activity) | 10.1111/j.1469-7793.2000.00427.x | yes | {Abstract only (Europe {PMC} isOpenAccess N, checked on Fable 7 November 2026); |
| `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md:415` | Larsen 2014 (larsen2014contributions) | 10.1002/glia.22629 | yes | {Abstract only (Europe {PMC} isOpenAccess N, checked on Fable 7 November 2026); |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:300` | Starkov 2004 (starkov2004kgdhcros) | 10.1523/jneurosci.1899-04.2004 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:313` | Tretter 2004 (tretter2004kgdhros) | 10.1523/jneurosci.1842-04.2004 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:326` | Tretter 2000 (tretter2000krebsinhibition) | 10.1523/jneurosci.20-24-08972.2000 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:339` | Quinlan 2014 (quinlan2014oxoaciddehydrogenases) | 10.1074/jbc.m113.545301 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:352` | Quinlan 2012 (quinlan2012complexii) | 10.1074/jbc.m112.374629 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:365` | Orr 2012 (orr2012mgpdh) | 10.1074/jbc.m112.397828 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:378` | Mr\'a\v cek 2014 (mracek2014mgpdhros) | 10.1016/j.bbabio.2013.08.007 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:391` | Treberg 2011 (treberg2011twositescomplexi) | 10.1074/jbc.m111.252502 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:404` | Goncalves 2015 (goncalves2015sitesrestexercise) | 10.1074/jbc.m114.619072 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:443` | Korshunov 1997 (korshunov1997protonicpotential) | 10.1016/s0014-5793(97)01159-9 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:456` | Nulton-Persson 2001 (nultonpersson2001modulation) | 10.1074/jbc.m100320200 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:469` | Moser 2009 (moser2009complexiioxaloacetate) | 10.1016/j.abb.2009.06.009 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:482` | Humphries 1998 (humphries1998lipoicacidhne) | 10.1021/bi981512h | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:495` | Applegate 2008 (applegate2008kgdhglutathionylation) | 10.1021/bi7017464 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:508` | Yan 2013 (yan2013dldhinactivation) | 10.3109/10715762.2012.752078 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:547` | Radi 1994 (radi1994peroxynitriteelectrontransport) | 10.1006/abbi.1994.1013 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:560` | Cassina 1996 (cassina1996nitricoxideperoxynitrite) | 10.1006/abbi.1996.0178 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:573` | Ferrer-Sueta 2006 (ferrersueta2006manganeseporphyrins) | 10.1016/j.freeradbiomed.2006.04.028 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:586` | Powell 2003 (powell2003mnsodenzymeactivities) | 10.1152/ajplung.00253.2002 | yes | Europe PMC isOpenAccess N} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:599` | Zhang 1990 (zhang1990oxidativeinactivation) | 10.1016/s0021-9258(17)46227-2 | yes | Europe PMC isOpenAccess N} } ``` --- ## 6. |
| `docs/records/2026-11/nalcn_extracellular_calcium_2026-11-07.md:269` | Forsberg 2025 (forsberg2025evaluation) | 10.1111/jnc.16209 | yes | Europe PMC isOpenAccess Y, inPMC Y, licence cc by-nc} } |
| `docs/records/2026-11/nalcn_extracellular_calcium_2026-11-07.md:283` | Lee 2019 (lee2019methylation) | 10.1038/s12276-019-0325-0 | yes | Europe PMC isOpenAccess Y, inPMC Y, licence cc by} } |
| `docs/records/2026-11/nalcn_extracellular_calcium_2026-11-07.md:297` | Chen 2010 (chen2010presynaptic) | 10.1371/journal.pone.0008563 | yes | Europe PMC isOpenAccess Y, inPMC Y, licence cc by} } |
| `docs/records/2026-11/nalcn_extracellular_calcium_2026-11-07.md:310` | Smith 2004 (smith2004recordings) | 10.1016/s0896-6273(03)00837-7 | yes | ONLY THE ABSTRACT IS HELD: Europe PMC reports isOpenAccess N and inPMC N, and no PMCID exists, so the full text was not read. |
| `docs/records/2026-11/nalcn_extracellular_calcium_2026-11-07.md:324` | Kang 2022 (kang2022structure) | 10.1038/s41467-022-30403-7 | yes | Europe PMC isOpenAccess Y, inPMC Y, licence cc by} } |
| `docs/records/2026-11/nalcn_extracellular_calcium_2026-11-07.md:338` | Zhou 2022 (zhou2022architecture) | 10.1038/s41421-022-00392-4 | yes | Europe PMC isOpenAccess Y, inPMC Y, licence cc by} } ``` **One field needs a check before use.** `zhou2022architecture`'s volume, issue and page were ... |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:401` | Ulrich 2003 (ulrich2003differential) | 10.1046/j.1460-9568.2003.02942.x | yes | Europe {PMC} records isOpenAccess N and no {PMCID} (checked on Fable, 7 November 2026). |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:414` | Mitchell 2003 (mitchell2003shunting) | 10.1016/s0896-6273(03)00200-9 | yes | Europe {PMC} records isOpenAccess N and no {PMCID} (checked on Fable, 7 November 2026). |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:427` | Farrant 2005 (farrant2005variations) | 10.1038/nrn1625 | yes | Europe {PMC} records isOpenAccess N and no {PMCID} (checked on Fable, 7 November 2026). |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:440` | Nusser 2002 (nusser2002selective) | 10.1152/jn.2002.87.5.2624 | yes | Europe {PMC} records isOpenAccess N and no {PMCID} (checked on Fable, 7 November 2026). |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:453` | Bieda 2004 (bieda2004major) | 10.1152/jn.00223.2004 | yes | Europe {PMC} records isOpenAccess N and no {PMCID} (checked on Fable, 7 November 2026). |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:467` | Caraiscos 2004 (caraiscos2004selective) | 10.1523/jneurosci.2063-04.2004 | yes | Europe {PMC} gives license cc by-nc-sa with isOpenAccess N (checked on Fable, 7 November 2026), and the {DOI} is recorded there in lower case, ... |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:481` | Cheng 2006 (cheng2006alpha5) | 10.1523/jneurosci.5024-05.2006 | yes | Europe {PMC} gives license cc by-nc-sa with isOpenAccess N (checked on Fable, 7 November 2026), and records the {DOI} in lower case, normalised here. |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:495` | Stell 2003 (stell2003neuroactive) | 10.1073/pnas.2435457100 | yes | Europe {PMC} records isOpenAccess N (checked on Fable, 7 November 2026). |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:509` | Maguire 2014 (maguire2014extrasynaptic) | 10.1038/npp.2013.326 | yes | {ABSTRACT ONLY is held: the {PMC} record PMC3957119 returned an empty full-text body through the PubMed {MCP} on 7 November 2026, and Europe {PMC} ... |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:523` | Pavlov 2009 (pavlov2009outwardly) | 10.1523/jneurosci.2747-09.2009 | yes | Europe {PMC} gives license cc by-nc-sa with isOpenAccess N (checked on Fable, 7 November 2026), records the {DOI} in lower case, normalised here, and ... |
| `docs/records/2026-11/shunting_inhibition_count_2026-11-07.md:536` | Milenkovi\'c 2011 (milenkovic2011development) | 10.33549/physiolres.932178 | yes | Europe {PMC} records isOpenAccess N and no {PMCID} (checked on Fable, 7 November 2026). |
| `docs/records/2026-11/signor_disputed_signs_2026-11-07.md:552` | Slee 2013 (slee2013requirement) | 10.1038/srep03105 | yes | CC BY-NC-ND per the Europe PMC licence field. |
| `docs/records/2026-11/signor_disputed_signs_2026-11-07.md:672` | Chen 2023 (chen2023pin1) | 10.1038/s41418-023-01128-x | yes | CC BY per the Europe PMC licence field. |
| `docs/records/2026-11/signor_disputed_signs_2026-11-07.md:726` | Yu 2011 (yu2011chk2) | 10.1093/nar/gkr567 | yes | CC BY-NC per the Europe PMC licence field. |
| `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:83` | Boran 2011 (boran2011identification) | 10.1016/j.cellsig.2011.05.002 | yes | Licence: "Copyright © 2011 Elsevier Inc.; All rights reserved." (PubMed's copyright tool);; Crossref has Elsevier's text-mining licence only (saved ... |
| `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:96` | Mons 1998 (mons1998immunological) | 10.1016/s0006-8993(98)00005-5 | yes | Licence (read in the fix round, 8 December 2026): PubMed's copyright tool gives "Copyright 1998 Elsevier Science B.V.", not open access; |
| `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:110` | Belevych 2001 (belevych2001ach) | 10.1111/j.1469-7793.2001.00677.x | yes | Licence (read in the fix round, 8 December 2026): PubMed's copyright tool gives "The Physiological Society 2001", not open access; |
| `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:136` | Wang 2017 (wang2017regulator) | 10.1096/fj.201700197rr | yes | Licence (read in the fix round, 8 December 2026): PubMed's copyright tool gives "© FASEB.", not open access; |
| `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:150` | Stewart 2014 (stewart2014regulator) | 10.1096/fj.13-235648 | yes | Licence (read in the fix round, 8 December 2026): PubMed's copyright tool gives "© FASEB", not open access; |
| `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:164` | Baker 1999 (baker1999regulation) | 10.1523/jneurosci.19-01-00180.1999 | yes | Licence (read in the fix round, 8 December 2026): PubMed's copyright tool gives "Copyright © 1999 Society for Neuroscience", not open access; |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:27` | Kempson 2014 (kempson2014betaine) | 10.3389/fphys.2014.00159 | yes | Licence, read in the full text: 'This is an open-access article distributed under the terms of the Creative Commons Attribution License (CC BY).' (CC ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:40` | Zhou 2012 (zhou2012betaine) | 10.1152/ajprenal.00464.2011 | yes | Decision 9.151 step (3), BGT1: 'There is some BGT1 in the leptomeninges, but brain parenchyma, brain blood vessels, ependymal cells, the renal ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:54` | Lehre 2011 (lehre2011deletion) | 10.1016/j.eplepsyres.2011.02.014 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:67` | Wang 1999 (wang1999human) | 10.1074/jbc.274.21.14875 | yes | Licence: Crossref's record of the DOI (api.crossref.org, read with experiments/read_public_page.py on 8 December 2026, saved ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:80` | Eskandari 1997 (eskandari1997thyroid) | 10.1074/jbc.272.43.27230 | yes | Decision 9.151 step (3), MAR06989 and its twin MAR08924: 'Stoichiometry of Na+/anion cotransport was 2:1.' Licence: Crossref's record of the DOI ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:93` | Grishin 1998 (grishin1998atp1al1) | 10.1074/jbc.273.43.27772 | yes | Licence: Crossref's record of the DOI (api.crossref.org, read with experiments/read_public_page.py on 8 December 2026, saved ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:106` | Adams 2001 (adams2001catalytic) | 10.1021/bi010191y | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:119` | Larsen 1978 (larsen1978red) | 10.1007/bf01872000 | yes | Decision 9.151 step (3), MAR07629 and its twin MAR00119: 'It is concluded that the stoichiometry of the Ca2+-pump of the RBC plasma membrane is one ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:133` | Gong 2018 (gong2018structure) | 10.1038/s41467-018-06075-7 | yes | Licence, read in the full text: 'This article is licensed under a Creative Commons Attribution 4.0 International License';; Europe PMC licence field: ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:146` | Gomes 1999 (gomes1999ldopa) | 10.1016/s0006-8993(99)01387-6 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:159` | Tiedje 2010 (tiedje2010betaalanine) | 10.1016/j.neuint.2010.06.001 | yes | Europe PMC licence field: none given;; isOpenAccess N} } % Added in fix round 1 (8 December 2026, Fable 5.2), for the corrected answer to No. |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:176` | Meier 2002 (meier2002activation) | 10.1093/emboj/21.4.580 | yes | Licence: PubMed connector copyright record 'Copyright (c); 2002 European Molecular Biology Organization', no open licence;; Europe PMC licence field ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:193` | Neels 2008 (neels2008manipulation) | 10.1158/0008-5472.can-08-0095 | yes | Licence: no open licence found on three routes (PubMed connector copyright record: none;; Europe PMC licence field empty, isOpenAccess N;; Crossref: ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:206` | Yamamoto 2000 (yamamoto2000diminished) | 10.1016/s0361-9230(99)00276-2 | yes | Licence: no open licence found on three routes (PubMed connector copyright record: none;; Europe PMC licence field empty, isOpenAccess N;; Crossref: ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib:220` | Simmons-Willis 2002 (simmonswillis2002transport) | 10.1042/bj20020841 | yes | Licence: no open licence found on three routes (PubMed connector copyright record: none;; Europe PMC licence field empty, isOpenAccess N;; Crossref: ... |
| `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_bib_drafts.bib:125` | Xie 2012 (xie2012complex) | 10.1126/scisignal.2002922 | yes | No open licence ({PubMed} and Crossref give none): quotation only. |
| `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_bib_drafts.bib:190` | Gao 1991 (gao1991cloning) | 10.1073/pnas.88.22.10178 | yes | No licence found: Crossref's record has no licence field. |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:11` | Wang 2016 (wang2016tmco1) | 10.1016/j.cell.2016.04.051 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:25` | Abbas 2020 (abbas2020structure) | 10.1126/science.aaz2924 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:38` | Rasola 1995 (rasola1995molecular) | 10.1016/0014-5793(95)01052-g | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:51` | Uchida 2015 (uchida2015major) | 10.1111/jnc.13092 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:64` | Yu 1995 (yu1995variable) | 10.1074/jbc.270.9.4361 | yes | Europe PMC licence field: cc by;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:77` | Toyoshima 2004 (toyoshima2004structural) | 10.1146/annurev.biochem.73.011303.073700 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:90` | Van Baelen 2004 (vanbaelen2004ca2) | 10.1016/j.bbamcr.2004.08.018 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:103` | Vanoevelen 2005 (vanoevelen2005secretory) | 10.1074/jbc.m501026200 | yes | Europe PMC licence field: cc by;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:117` | Lissandron 2010 (lissandron2010unique) | 10.1073/pnas.1004702107 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:131` | Mak 2015 (mak2015inositol) | 10.1016/j.ceca.2014.12.008 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:159` | McGilvray 2020 (mcgilvray2020er) | 10.7554/elife.56889 | yes | Europe PMC licence field: cc by;; isOpenAccess Y} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:173` | Yang 2022 (yang2022ca2) | 10.1038/s41419-022-05131-x | yes | Europe PMC licence field: cc by;; isOpenAccess Y} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:186` | Baker 2013 (baker2013role) | 10.1016/j.neubiorev.2013.04.011 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:12` | Musshoff 1996 (musshoff1996formaldehyde) | 10.1016/0378-4347(96)00106-5 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:26` | Rokka 2009 (rokka2009pxmp2) | 10.1371/journal.pone.0005090 | yes | Europe PMC licence field: cc by;; isOpenAccess Y} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:39` | Shcheynikov 2008 (shcheynikov2008slc26a4) | 10.1113/jphysiol.2008.154468 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:52` | Yoshida 2004 (yoshida2004mechanism) | 10.1210/en.2004-0048 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:65` | Hagos 2008 (hagos2008organic) | 10.1007/s00424-008-0489-2 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:79` | Brauburger 2011 (brauburger2011sodium) | 10.1007/s10545-010-9268-2 | yes | Europe PMC licence field: cc by-nc;; isOpenAccess Y} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:93` | Barrett 1975 (barrett1975reaction) | 10.1042/bj1510677 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:106` | Banerjee 2022 (banerjee2022mitochondrial) | 10.1111/febs.16164 | yes | Europe PMC licence field: cc by-nc;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:120` | Brocker 2010 (brocker2010aldehyde) | 10.1074/jbc.m109.077925 | yes | Europe PMC licence field: cc by;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:134` | Timney 2016 (timney2016simple) | 10.1083/jcb.201601004 | yes | Europe PMC licence field: cc by-nc-sa;; isOpenAccess Y} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:147` | Matskevitch 1999 (matskevitch1999functional) | 10.1074/jbc.274.24.16709 | yes | Europe PMC licence field: cc by;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:161` | Juge 2009 (juge2009vesicular) | 10.1074/jbc.m109.062414 | yes | Europe PMC licence field: cc by;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:188` | Maruyama 2001 (maruyama2001inhibitory) | 10.1016/s0197-0186(00)00121-2 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:201` | Cooper 2004 (cooper2004role) | 10.1016/j.neuint.2003.12.002 | yes | Europe PMC licence field: none given;; isOpenAccess N} } |
| `docs/records/2026-12/link_price_2026-12-02.md:436` | Luo  (luo2013extended) | 10.1016/j.jspi.2012.08.015 | no | `pages/` and `text/` (the text extracted from saved PDFs, among them articles whose licence is not established) |
| `docs/records/2026-12/mar11311_calcium_channels_2026-12-08_bib_drafts.bib:176` | Kunert-Keil 2006 (kunertkeil2006tissue) | 10.1186/1471-2164-7-159 | yes | CC BY 2.0 as PubMed Central records it ("Copyright (c); licensee BioMed Central Ltd.").; Second source, the article's permissions element in Europe ... |
| `docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md:637` | Tremblay 2011 (tremblay2011neuronal) | 10.1152/jn.00417.2010 | yes | Europe PMC core record saved as docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/97acd1be6472e7e9.txt, isOpenAccess N). |
| `docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md:664` | Hiyama 2013 (hiyama2013endothelin) | 10.1016/j.cmet.2013.02.018 | yes | Europe PMC core record saved as docs/records/2026-12/nax_scn7a_pore_class_2026-12-08_pages/54e000722651e6c6.txt, isOpenAccess N). |
| `docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md:677` | Gautron 2001 (gautron2001genetic) | 10.1002/1098-1136(200103)33:3<230::aid-glia1022>3.0.co;2-8 | yes | ABSTRACT ONLY is held (...; Europe PMC core record saved ..., isOpenAccess N; ...) [added by hand: the parser ran this last entry of its block past the closing brace to line 786, so a draft place at 697 made it look covered] |
| `docs/records/2026-12/owner_upload_paper_2026-12-04.md:198` | van Harten 1993 (vanharten1993clinical) | 10.2165/00003088-199324030-00003 | no | Not open access (Europe PMC);; All rights reserved". |
| `docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.bib:67` | Persi 2018 (persi2018systems) | 10.1038/s41467-018-05261-x | yes | CC BY per Europe PMC's licence field (not read as prose). |
| `docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.bib:298` | Jenkins 2009 (jenkins2009roles) | 10.1016/j.cellsig.2009.01.026 | yes | Licence: the PMC copy is an author manuscript and neither PubMed's copyright record nor the PMC page (read 8 December 2026 by the fix step of the ... |
| `docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.bib:408` | Bolivar 2019 (bolivar2019microenvironment) | 10.3390/molecules24193460 | yes | CC BY per Europe PMC's licence field (not read as prose). |
| `docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.bib:420` | Gado 2025 (gado2025machine) | 10.1038/s42256-025-01026-6 | yes | Code MIT (LICENSE, github.com/beckham-lab/EpHod, commit e823cd2f);; data and weights "Creative Commons Attribution 4.0 International" on both Zenodo ... |
| `docs/records/2026-12/ph_optimum_isozymes_and_brenda_2026-12-07.bib:128` | Jenkins 2009 (jenkins2009roles) | 10.1016/j.cellsig.2009.01.026 | yes | Licence: the PMC copy is an author manuscript and neither PubMed's copyright record nor the PMC page (read 8 December 2026 by the fix step of the ... |
| `docs/records/2026-12/ph_optimum_isozymes_and_brenda_2026-12-07.bib:546` | Gado 2025 (gado2025machine) | 10.1038/s42256-025-01026-6 | yes | Code MIT (LICENSE, github.com/beckham-lab/EpHod, commit e823cd2f);; data and weights "Creative Commons Attribution 4.0 International" on both Zenodo ... |
| `docs/records/2026-12/schwarz_grunwald_2026-12-02.md:234` | Schwarz 1978 (schwarz1978estimating) | 10.1214/aos/1176344136 | yes | not kept in the repository, its licence not being established: Crossref gives none and OpenAlex gives licence null, oa_status bronze).; The earlier ... |
| `docs/records/2026-11/anticholinergic_indications_faers_2026-11-07.md:323` | Fusaroli 2026 (fusaroli2026pitfalls) | 10.1007/s40264-025-01604-y | yes | Open access (Europe PMC isOpenAccess Y, PMC12860863). |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:417` | Robb 2018 (robb2018retcomplexi) | 10.1074/jbc.ra118.003647 | yes | Europe PMC isOpenAccess Y} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:430` | Chouchani 2014 (chouchani2014succinateret) | 10.1038/nature13909 | yes | Europe PMC isOpenAccess Y} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:521` | Horv\'ath 2022 (horvath2022kgdhcsubunitret) | 10.3390/antiox11081487 | yes | Open access;; Europe PMC isOpenAccess Y} } |
| `docs/records/2026-11/krebs_oxidant_literature_2026-11-07.md:534` | Chalifoux 2023 (chalifoux2023pdhkgdhperoxide) | 10.1016/j.jbc.2023.105399 | yes | Open access;; Europe PMC isOpenAccess Y} } |
| `docs/records/2026-11/nalcn_extracellular_calcium_2026-11-07.md:255` | Martiszus 2021 (martiszus2021enhanced) | 10.7554/elife.67914 | yes | Europe PMC isOpenAccess Y, inPMC Y, licence cc0} } |
| `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_bib_drafts.bib:268` | Yen 2024 (yen2024structure) | 10.1038/s41594-024-01263-0 | yes | Copyright per {PubMed}: "The Author(s), under exclusive licence to Springer Nature America, Inc.". |
| `docs/records/2026-12/mar11311_calcium_channels_2026-12-08_bib_drafts.bib:23` | Bordbar 2011 (bordbar2011iabrbc283) | 10.1186/1752-0509-5-110 | yes | CC BY 2.0 as PubMed Central records it ("Copyright (c)2011 Bordbar et al;; licensee BioMed Central Ltd.", creativecommons.org/licenses/by/2.0/).; ... |
| `docs/records/2026-12/weak_links_2026-12-02.md:561` | Fedorov  (fedorov2009consequences) | 10.1002/pst.331 | yes | The PDFs are reprints or reports whose licences were not examined;; `pages/` and `text/` (saved PDFs and the text extracted from them, among them ... |

Set aside from the B1 group after reading, because the note itself verifies the licence or records a disagreement
between sources as the rule asks (8): `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md:584` (Dessauer 2017 (dessauer2017iuphar)); `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:18` (Olianas 2013 (olianas2013coincidence)); `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:43` (Iñiguez-Lluhi 1992 (iniguezlluhi1992g)); `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:55` (Ueda 1994 (ueda1994g)); `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:69` (Li 2013 (li2013heterotrimeric)); `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08_bib_drafts.bib:122` (Taussig 1993 (taussig1993regulation)); `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft.bib:145` (Bong 2024 (bong2024tmco1)); `docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/references_draft_round2.bib:175` (Chen 2023 (chen2023cryo)). The other
28 B2 notes quote a licence sentence read on the article, or a Crossref "vor" entry, or a code repository's licence;
they are not places.

### 3.2 Prose and table places in files outside the draft's 104 (43 entries)

Found by the wider wording search (`check_tools/candidates.py`: "not open access", "copyright record", "copyright
tool", "rights reserved", "TDM"/"text and data mining", "quotation only", "short extracts only", "own terms", "not
verified at the publisher", "licence not checked", and the brief's list), then read one by one. Lines within two of a
draft place were not counted. A place in a check, fix or recheck log of a record that the draft does cover repeats
what the record says; it is listed because a later reader of that log meets the old wording.

| Place (file: lines) | Work | DOI | In draft | First line of the place |
|---|---|---|---|---|
| `docs/records/2026-10/exposure_sources/lombardo2018.md`: 38,70-71,84-95,145-146,154-160,166,170,275 | Lombardo et al. 2018 | 10.1124/dmd.118.082966 | yes | / `https://www.elsevier.com/tdm/userlicense/1.0/` / `experiments/read_public_page.py` / read (`raw/metadata/98d7bac9e7114f07.html`) / |
| `docs/records/2026-10/exposure_sources/benet2011_bddcs.md`: 27,29,57,61,69,163 | Benet et al. 2011 | 10.1208/s12248-011-9290-9 | yes | / `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:"10.1208/s12248-011-9290-9"&resultType=core&format=json` / curl / ... |
| `docs/records/2026-10/exposure_sources/hosey2016_bddcs.md`: 24,26,54,58,64 | Hosey et al. 2016 | 10.1208/s12248-015-9845-2 | yes | / `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:"10.1208/s12248-015-9845-2"&resultType=core&format=json` / curl / ... |
| `docs/generated/drug_exposure_table.md`: 73-74,83 | Lombardo 2018, Benet 2011, Hosey 2016, Hiemke 2018 | 10.1124/dmd.118.082966; 10.1208/s12248-011-9290-9; 10.1208/s12248-015-9845-2; 10.1055/s-0043-116492 | yes, yes, yes, yes | / Lombardo et al. 2018, [doi:10.1124/dmd.118.082966](https://doi.org/10.1124/dmd.118.082966) / **permission required.** The copyright ... |
| `docs/records/2026-10/pet_occupancy_feasibility.md`: 76 | (review) | 10.1016/j.pharmthera.2009.03.002 | yes | / Grimwood & Hartig 2009, *Pharmacol Ther* 122(3):281-301 (PMID 19306894, doi 10.1016/j.pharmthera.2009.03.002). The one paper whose stated ... |
| `docs/records/2026-10/pet_occupancy_feasibility.md`: 77,336 | de Greef et al. | 10.1208/s12248-010-9247-4 | yes | / de Greef et al. 2011, *AAPS J* 13(1):121-130 (PMID 21184291, doi 10.1208/s12248-010-9247-4). Table II, "Overview of the PET Data Sources ... |
| `docs/records/2026-10/pet_occupancy_feasibility.md`: 79 | (J Psychopharmacol) | 10.1177/02698811261470450 | yes | / Aboukaoud, Hoch & Amiaz 2026, *J Psychopharmacol* (PMID 42549822, doi 10.1177/02698811261470450). A pharmacometric NET-occupancy ... |
| `docs/records/2026-10/pet_occupancy_feasibility.md`: 83 | collective statement on the primary single-compound studies of its section 5 | - | the works' DOIs: yes (through other lines) | / Primary single-drug studies / 18 drugs with a number (section 5) / Yes, one drug per paper / mostly not open access; three verified ... |
| `docs/records/2026-10/brain_exposure_data_feasibility.md`: 59,350 | (Drug Metab Pharmacokinet 2025) | 10.1016/j.dmpk.2025.101507 | yes | / Hariba et al. 2025, *Drug Metab Pharmacokinet* 66:101507, doi 10.1016/j.dmpk.2025.101507, PMID 41455406 / unbound CSF-to-serum ratios ... |
| `docs/records/2026-12/two_point_bound_2026-12-02.md`: 419-421,430-431 | Le Cam 1973; Yu 1997; Tsybakov 2009 | 10.1214/aos/1193342380; 10.1007/978-1-4612-1880-7_29; 10.1007/b13794 | yes, yes, yes | - Licences were not established for any of the three files (Crossref gives none for Le Cam and Yu and a text-mining |
| `docs/records/2026-12/schwarz_grunwald_2026-12-02.md`: 48-49,145 | Schwarz 1978 | 10.1214/aos/1176344136 | yes | Licence: not established. Crossref's record carries no licence field and OpenAlex gives `license: null` with |
| `docs/records/2026-11/decision_9_28_epar_reading_2026-11-28.md`: 412,422,591 | Girgis et al. 2016 | 10.1007/s00213-016-4382-y | yes | pass did not open", "the papers are not open access and their abstracts do not carry the occupancy figure", |
| `docs/records/2026-11/per_class_chloride_2026-11-07.md`: 119,197 | (J Neurosci 2003) | 10.1523/jneurosci.23-23-08237.2003 | yes | Second source tried: Europe PMC - record present (PMID 12967985) but `isOpenAccess: N`, no free body text. |
| `docs/records/2026-11/nalcn_extracellular_calcium_2026-11-07.md`: 46 | Smith et al. 2004 | 10.1016/s0896-6273(03)00837-7 | yes | / 9 / **Smith et al. 2004**, Neuron 41(2):243-256 (Tsien/Smith) — *the original phenomenon, called indirect* / Lowering [Ca2+]o activates a ... |
| `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md`: 134 | (J Neurophysiol 2000) | 10.1152/jn.2000.84.1.495 | yes | isOpenAccess N, inPMC N, the only "Free" link an abstract page and the DOI "Subscription required"; no PMC version. |
| `docs/study_sheet.md`: 324 | Zou et al. 2025 and its correction | 10.1208/s12248-025-01035-8; 10.1208/s12248-026-01256-5 | yes, yes | / Open Zou et al. 2025, AAPS J, and its 2026 correction / not open access / the only paper covering this project's drug classes for ... |
| `docs/drafts/living_document_reviews_owner_drafts_2026-11-27.md`: 119 | sources of preregistration items 36-40 (Kazmi, Langthaler, Sato and others) | (several, all in the draft) | yes | - **docs/preregistration.md:** the source claims of items 36 to 40 were not checked (Kazmi, Langthaler, Sato, the Europe PMC staff post, ... |
| `docs/records/2026-12/answers_mar11311_sheet_5_to_9_2026-12-08.progress.md`: 16-17 | two works | 10.1006/exer.1996.0186; 10.1016/0005-2736(77)90208-5 | yes, yes | - NEW SOURCE (No. 6, for "no channel-free diffusion of calcium through a bilayer", which the record rested on upstream's unreviewed ... |
| `docs/records/2026-12/answers_mar11311_sheet_5_to_9_2026-12-08.check_round1.md`: 55-57,96-97 | as the progress log | 10.1006/exer.1996.0186; 10.1016/0005-2736(77)90208-5 | yes, yes | as Elsevier BV and gives one licence entry for each, `content-version: tdm`, |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08.check_round3.md`: 40-42 | Neels, Yamamoto, Simmons-Willis, Meier | (in the draft) | yes | names): Europe PMC `isOpenAccess` "N" for all three and no licence field; Neels's publisher copy "Free after 12 |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08.fix_round2.progress.md`: 4-13 | as above | (in the draft) | yes | - Step 1. Read verify_round2 report and No. 12, No. 14 of the answers. Read through PubMed connector (abstracts): PMID 18757434 (Neels ... |
| `docs/records/2026-12/answers_item21_sheet_10_to_23_2026-12-08.fix_round1.progress.md`: 16-20 | as above | (in the draft) | yes | - Step 11 (B1 second source): PubMed connector PMID 11847106 (Meier, Ristic, Klauser, Verrey 2002, EMBO J 21(4):580-9, doi ... |
| `docs/records/2026-12/answers_item21_sheet_24_to_36_2026-12-08.fix_round1.progress.md`: 8-22 | the answers' works | (in the draft) | yes | - Step 3: origin/main has moved since the verification: now cb96c447; commit e3eec057 (8 Dec 2026 17:16 UTC) recorded the owner's answers ... |
| `docs/records/2026-12/answers_item21_sheet_24_to_36_2026-12-08.progress.md`: 8-15 | the answers' works | (in the draft) | yes | - 2026-12-08T16:47:13Z Full texts through the PubMed connector: Rokka 2009 PMC2662417 (saved pmc_fulltext_PMC2662417_rokka2009.json, sha256 ... |
| `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.check.progress.md`: 77,89 | the record's works | (in the draft) | yes | Beaulieu 2011 (10.1124/pr.110.002642) "blocked: not open access ..." (agrees with the record). |
| `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.recheck.progress.md`: 7,18-19,25 | the record's works | (in the draft) | yes | - Step 3. Saved pages. 6532cea1a4790dff.txt (Crossref, Jiang 2007): licence field holds CC BY 4.0, content-version "vor", start 2020-10-02, ... |
| `docs/records/2026-12/golgi_calcium_pair_2026-12-08.recheck.progress.md`: 8,12,21,24 | the record's works | (in the draft) | yes | - Step 4: saved Europe PMC records `fbc080c1e78e56f9.txt` (Zatti 2006) and `eba62b9a0fa783a8.txt` (Brunello 2009) opened: all fields of the ... |
| `docs/records/2026-12/golgi_calcium_pair_2026-12-08.fix.progress.md`: 25 | the record's works | (in the draft) | yes | Medicine/Blackwell Publishing Ltd", no licence element. m3 and m5 hold. |
| `docs/records/2026-12/item37o_vesicle_lumen_ph_2026-12-06.progress.md`: 188,219,248 | the record's works | (in the draft) | yes | - Step 1 (19:18Z): Europe PMC search for PMID 15304635 / DOI 10.1038/nrm2820 (pages_gaps/epmc_casey_paroutis.json): Casey 2010 is PMID ... |
| `docs/records/2026-12/ph_optimum_records_1207_checks_2026-12-08.progress.md`: 41-43,66,114 | the checked records' works | (in the draft) | yes | (XML 4f70..), Lowe CC BY-NC-ND (S5_work/pages_A/485c0d3b0a68f936.txt; PubMed says All rights reserved), Talley |
| `docs/records/2026-12/ph_optimum_identifiability_controls_2026-12-07.recheck.md`: 79-86 | the record's works | (in the draft) | yes | **R1. The `_pages` folder also holds abstracts of works that are not open access, and the record's question to the |
| `docs/records/2026-12/ph_optimum_isozymes_and_brenda_2026-12-07.recheck.progress.md`: 15,24 | the record's works | (in the draft) | yes | - Step 10 (07:53 to 07:56 UTC): Europe PMC `fullTextXML` for PMC6243250: HTTP 500 at 07:53:42 UTC (transient; sixth request of the day ... |
| `docs/records/2026-12/ph_optimum_predictors_2026-12-07.fix.progress.md`: 139,197 | the record's works | (in the draft) | yes | The only licence wording is the US Government's retained licence; no reuse licence. The headline is "a root mean |
| `docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.recheck.progress.md`: 12 | the record's works | (in the draft) | yes | - Step 7: read the record's Status, section 0, 4.1, 5.6 to 7 and the whole diff (sections 9 and 10). F2's "1.2 to 1.5 units above 7.2" ... |
| `docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.progress.md`: 87 | the record's works | (in the draft) | yes | - Not done in this step, and said in the record's section 9: Lu 2008's full text was not requested again; the PMC copies of eleven ... |
| `docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.fix.progress.md`: 9-16 | McCutcheon et al. 2023 and others | (in the draft) | yes | - Step 4 (B1). Supplement `mmc1.pdf` unpacked from the archive (146,385 bytes, 3 pages, SHA-256 b1ec196659f9da56..., MD5 ... |
| `docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.recheck.progress.md`: 8-13 | as above | (in the draft) | yes | - Step 4: `_pages/06157c6cd163a6ee.txt` (Crossref) re-hashed, matches. Licence array: two "tdm" entries (start 2023-10-01) and one "vor", ... |
| `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.check.md`: 20,127-128 | the record's works | (in the draft) | yes | / The licence relied on (Huhn et al. 2019) / saved Europe PMC XML and Crossref pages opened; PubMed copyright record re-read; the appendix ... |
| `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.recheck.progress.md`: 13-20 | the record's works | (in the draft) | yes | - Step 8 (C-10): reran `fix/spearman_exact11.py` (25 s): output identical (n=10: 0.5636 tail 0.04814, next 0.5515 tail 0.05244; n=11: ... |
| `docs/records/2026-12/ion_currency_constants_buffering_2026-12-05.progress.md`: 68,103 | the record's works | (in the draft) | yes | PMC8805620 answers 500 (not open access through Europe PMC). Eitelmann et al. 2025 Bio Protoc (PMC11825299) read, |
| `docs/drafts/owed_rechecks_for_the_owner_2026-11-28.md`: 824-851,930 | the owed licence rechecks listed there | (in the draft) | yes | carrying a text-and-data-mining reservation marker. |
| `docs/records/2026-12/ternary_labels_design_2026-12-04.md`: 399 | the record's works | (in the draft) | yes | access: no licence to redistribute text; a curated row would hold their numbers with a short quotation. |
| `docs/records/2026-12/item_level_trial_effects_2026-12-05.md`: 54 | Hieronymus et al. 2019 (row 54) | 10.1016/s2215-0366(19)30216-0 | yes | / Hieronymus et al. 2019, Lancet Psychiatry, PMID 31303567, 10.1016/S2215-0366(19)30216-0 / citalopram, paroxetine, sertraline (fluoxetine ... |

### 3.3 Lines missed inside files the draft does cover (16 entries)

Lines in the draft's own 104 files that a wording the sort did not search for reaches, more than two lines from any
draft place.

| Place (file: lines) | Work | DOI | In draft | First line of the place |
|---|---|---|---|---|
| `docs/label_source_review.md`: 1064-1094 | Lombardo et al. 2018 ("needs permission") | 10.1124/dmd.118.082966 | yes | "no licence found" to "the stated terms require permission".** |
| `docs/label_source_review.md`: 3698 | Hill 1997 | 10.1016/s0031-6997(24)01328-0 | yes | al. 1997 has no abstract in the PubMed record, is `inEPMC: N` and `isOpenAccess: N` in Europe PMC, and |
| `docs/label_source_review.md`: 3746,4612 | Sunahara et al. 1996 | 10.1146/annurev.pa.36.040196.002333 | yes | rights reserved" read on p. 461, and the finding that bears on 9.97 is that the review covers seven of the graph's |
| `docs/label_source_review.md`: 4032 | Mondillo et al. 2005 | 10.1095/biolreprod.105.041285 | yes | is no PMC identifier and Europe PMC has the record as `inEPMC: N`, `isOpenAccess: N`, `hasPDF: N`. CONICET Digital, |
| `docs/references.bib`: 7153 | alexander2013 (PubMed record "wrong") | 10.1111/bph.12445 | yes | by Europe {PMC} (license cc by, isOpenAccess {Y}). {PubMed}'s own copyright record for this article |
| `docs/references.bib`: 7192 | alexander2025 (PubMed record "wrong") | 10.1111/bph.70230 | yes | cited", corroborated by Europe {PMC} (license cc by, isOpenAccess {Y}); {PubMed}'s copyright record |
| `docs/references.bib`: 12505 | dessauer2017 | 10.1124/pr.116.013078 | yes | pages; PubMed's copyright record gives licence null and open access false; Europe {PMC} gives |
| `docs/references.bib`: 13486 | li2016constrained ("Not open access") | 10.1002/sim.6813 | yes | November 2026 and it was not read. Not open access (Europe PMC isOpenAccess N). Every field read from the |
| `docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md`: 33,257-258 | Salgado-Mozo ("not verified on a licence sentence") | (in the draft) | yes | PubMed connector's copyright tool returned no licence for this PMID, so the article's own statement is the |
| `docs/records/2026-10/exposure_sources/hiemke2018_agnp.md`: 20,27-28,38,43,66 | Hiemke et al. 2018 | 10.1055/s-0043-116492 | yes | open access, which means free to read at the publisher without an open licence), but the site's robots file turns |
| `docs/membrane_potential_constants.md`: 567 | (Cell 2007) | 10.1016/j.cell.2007.02.041 | yes | page. Europe PMC's core record for PMID 17448995 gives isOpenAccess N, inPMC N, "Subscription required". |
| `docs/records/2026-10/relation_timescale_ordering_2026-10-26.md`: 263-268 | collective statement on how every abstract's licence was read (index fields only) | - | the record's works: in the draft through its table rows | with no open licence, the licence is the publisher's copyright and the quotation is a short citation of an abstract; |
| `docs/records/2026-11/endosomal_nhe_literature_2026-11-07.md`: 297 | Ouyang 2013, Lee 2022, Ilie 2019, Morrow 2008, Markunas 2010, Lasky-Su 2008, Garbern 2010, Lizarraga 2021, Zhang-James 2019 | (all in the draft) | yes | rights reserved or no licence metadata: Ouyang 2013 (Elsevier), Lee 2022 (OUP), Ilie 2019 (Elsevier), |
| `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08.md`: 463,894-904 | the answers' works | (in the draft) | yes | PubMed's copyright tool has no statement). The AC8 result |
| `docs/records/2026-12/answers_item21_sheet_24_to_36_2026-12-08.md`: 87,931 | the answers' works | (in the draft) | yes | from (a) to (d). A "tdm" entry in Crossref is a text-mining licence and says nothing on reuse, so it is |
| `docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.md`: 457-459 | McCutcheon et al. 2023 ("not verified by a second route") | (in the draft) | yes | rights reserved", as section 7 says, and is not counted. McCutcheon 2023: the PubMed copyright record |

### 3.4 Places that state a licence already verified as restrictive (3 entries)

These say the licence was verified, by named routes, as the publisher's copyright with quotation only. They are not
"unverified" places and need no Crossref verdict, but the draft's own table lists places of this kind elsewhere (for
example Alexander et al. 2025, "already verified"), so they are given for completeness. Where the draft holds the DOI,
its Crossref verdict should agree with them; a disagreement would be reported, not settled.

| Place (file: lines) | Work | DOI | In draft | First line of the place |
|---|---|---|---|---|
| `docs/records/2026-11/anion_permeability_pdfs_2026-11-07.md`: 37,249,457-458,710-731,735-748,769 | Fatima-Shad and Barry 1993; Bormann et al. 1987; Kaila et al. 2014 | 10.1098/rspb.1993.0083; 10.1113/jphysiol.1987.sp016493; 10.1038/nrn3819 | yes, yes, NO | **Licences (step 5): quotation only for both, as expected**, each verified by two independent routes. |
| `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md`: 25,535,540-544,603,728-732 | Dessauer et al. 2017 | 10.1124/pr.116.013078 | yes | - [x] Licence verified three ways: quotation only. |
| `docs/records/2026-12/decision_9_97_text_moved_2026-12-08.md`: 25 | Dessauer et al. 2017 | 10.1124/pr.116.013078 | yes | > **Added 2 November 2026, from the Fable reading of the owner's supplied PDF of Dessauer et al. 2017** (PMID 28255005, verified against ... |

## 4. Works the repository relies on without stating a licence anywhere near them

This section answers the brief's last search: passages about a published work whose licence the repository relies on
but never states. None of these is a place in the draft's sense, since nothing says "unverified"; they are where the
licence is simply absent. Whether a short quotation or a cited number "relies on" a licence is for the session or the
owner; they are listed so that the decision can be made with the whole set in view. The full lists are in
`check_tools/missed_entries.tsv` (categories C1 and C2) beside this report.

### 4.1 `docs/references.bib` notes with no licence wording (1236 entries)

1236 of the 1814 entries in `docs/references.bib` have a note that says nothing about a licence, open access, a
copyright record or a text-and-data-mining entry. 1151 of them carry a DOI; 144 of those DOIs are among the draft's
716 (the draft reaches them through another place), so **1007 entries with a DOI have neither a licence statement nor
a Crossref verdict in the draft**. Among them are the 57 pH-curation works of section 2.1 (lines 21331-22098), whose
only licence statement is the record's collective "I did not verify any article's licence at its publisher", and
works whose numbers are cited in decision rows, for example Ishibashi et al. 2018 (10.1016/j.neuropharm.2018.09.036,
note at line 16504), the repository's only source for one occupancy row (`decision_9_28_epar_reading_2026-11-28.md:578-581`),
and Cumbay and Watts 2004 (10.1124/jpet.104.065748, note at line 17038).

### 4.2 Bib entries in records and drafts with no licence wording (344 entries)

344 entries embedded in records, or in `.bib` drafts beside them, have no licence wording in their notes (318 with a
DOI, 80 of those among the draft's). In some of these records the prose states the licences elsewhere (the pH records
of 7 December have a licence section), so a missing note is not always a missing statement; the list is for checking,
not a finding about each work. By file:

| File | Entries |
|---|---|
| `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07_bib_drafts.bib` | 62 |
| `docs/records/2026-12/ph_optimum_isozymes_and_brenda_2026-12-07.bib` | 36 |
| `docs/records/2026-11/signor_disputed_signs_2026-11-07.md` | 30 |
| `docs/records/2026-12/repeated_draw_inference_2026-12-05.md` | 29 |
| `docs/records/2026-11/graph_grown_module_supports_2026-11-07.md` | 24 |
| `docs/records/2026-12/ph_optimum_compartment_tracking_2026-12-07.bib` | 23 |
| `docs/records/2026-12/mar11311_calcium_channels_2026-12-08_bib_drafts.bib` | 19 |
| `docs/records/2026-12/ph_optimum_identifiability_controls_2026-12-07.bib` | 18 |
| `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_bib_drafts.bib` | 16 |
| `docs/records/2026-12/chronic_exposure_design_2026-12-05.md` | 15 |
| `docs/records/2026-12/ph_optimum_predictors_2026-12-07.bib` | 14 |
| `docs/records/2026-11/module_support_reduction_2026-11-07.md` | 12 |
| `docs/records/2026-12/weak_links_2026-12-02.md` | 11 |
| `docs/records/2026-12/treatment_data_posted_item_results_2026-12-07_bib_drafts.bib` | 10 (none of their DOIs in the draft) |
| `docs/records/2026-12/r_rules_37i_family_gates_2026-12-02.md` | 7 |
| `docs/records/2026-12/link_price_2026-12-02.md` | 5 |
| `docs/records/2026-12/slot_attention_sources_2026-12-01.md` | 5 |
| `docs/records/2026-12/ternary_labels_design_2026-12-04.md` | 4 |
| `docs/records/2026-12/golgi_calcium_pair_2026-12-08_bib_drafts.bib` | 3 |
| `docs/records/2026-12/planted_head_checks_reading_2026-12-01.md` | 1 |

### 4.3 Tables that transcribe or quote published works and carry no licence column

| Table | What it holds from the works | Identifiers not among the draft's DOIs |
|---|---|---|
| `configs/kalvass2007_table2.csv` (136 rows) | Table 2 of Kalvass et al. 2007, Drug Metab Dispos (10.1124/dmd.106.012294), transcribed value by value | none: the draft has this DOI (its row 1008, `docs/references.bib:3436`, verdict "tdm only"). **The transcription itself is not a place in the draft, and the draft's verdict leaves the licence of a whole transcribed table unverified.** |
| `docs/curated_presynaptic_receptors.csv` (95 rows) | a `supporting_quote` from each work | 82 identifiers (41 DOIs, the rest PMIDs); none in `docs/references.bib` |
| `docs/curated_oxidant_targets.csv` (38 rows) | `supporting_quote` | 64 (32 DOIs) |
| `docs/curated_oxidant_sources.csv` (23 rows) | `supporting_quote` | 36 (18 DOIs) |
| `docs/curated_dead_end_mechanisms.csv` (7 rows) | `quotes` | 13 (all in `docs/references.bib`) |
| `docs/records/2026-11/curated_oxidant_edges_unverified.csv` (10 rows) | cited works, no quotation | 13 (6 DOIs) |
| `docs/curated_edge_species.csv` (2 rows) | `quote` | 6 (3 DOIs) |
| `docs/curated_plasma_carriage.csv` (22 rows) | `supporting_quote` | 6 (all in `docs/references.bib`) |
| `configs/comparative_checks.csv` (214 rows) | `quote` | 6 |
| `configs/carrier_and_displacement_statements.csv` (10 rows) | `quote` | 4 |
| `configs/curated_drug_targets.csv` (95 rows) | `source`, `note` | 4 |
| `configs/human_gem_corrections.csv` (82 rows) | `source_1`, `source_2` | 3 |
| `configs/edge_negative_likelihood_ratios.csv` | cited works | 3 |
| `configs/perturbation_identity_overrides.csv` | `reason` | 3 |
| `docs/curated_alternative_members.csv` | `quotes` | 3 |
| `configs/allele_mechanism_adjudications.csv`, `configs/neomorphic_alleles.csv` | cited works | 5 and 4 (PMIDs) |
| `configs/statin_trial_negatives.csv`, `configs/symptom_minimum_assessment_age.csv`, `configs/physiology_validation_set.csv`, `configs/drug_target_additions.csv` | cited works | 2, 2, 1, 1 |
| `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_rows.csv` | quoted extracts; licence cell "each article under its own terms" (section 2.1) | 39 |
| `docs/records/2026-11/decision_9_28_epar_readings_2026-11-28.csv` | quoted extracts | 6 |
| `docs/records/2026-11/item21_human_gem_proposed_rows_2026-11-24.csv`, `docs/records/2026-12/item21_gpx_rows_question32_2026-12-08_rows.csv` | cited works | 1 and 1 |

`configs/admitted_receptor_g_alpha_coupling.csv` cites 564 identifiers (557 PMIDs) as references for each coupling,
without quotation; it is set aside as citation only.

### 4.4 Committed raw outputs holding publishers' text

`docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07/opus_check/opus_G3/consensus/q1_subtypes_differential.txt`
and `.../q3_symptom_domain_nma.txt` are committed search outputs that hold whole abstracts, several ending with the
publisher's "All rights reserved". No licence is stated for them and the draft does not reach them (the sort excluded
`/consensus/` folders). Whether whole abstracts may be kept in the repository as provenance is a question the
licence rule does not settle by itself.

## 5. The 15 sampled rows

Fifteen rows of the draft's section 2 table, drawn with seed 20261208 (draft lines 191, 367, 469, 606, 775, 874, 1044,
1173, 1188, 1207, 1224, 1357, 1390, 1505, 1509). For each, the place was read in the worktree (the quoted fragment
found at that line, the work and DOI matched), and, where the draft fetched the DOI, its saved Crossref record
(`crossref_licences.json`, `saved_file`) was reopened and its `license` array compared with the draft's column.

| Draft row (line) | Place | Work, DOI | Draft's Crossref column and verdict | Check |
|---|---|---|---|---|
| 65 (191) | `docs/label_source_review.md:2778` | Lombardo et al. 2018, 10.1124/dmd.118.082966 | tdm only (Elsevier TDM URLs); unchanged | holds; the quoted sentence ("Refused and still unread ... every address on `dmd.aspetjournals.org` ... `marketplace.copyright.com` ...") runs over lines 2775-2779, so the row's line is inside the passage, not at its start (minor) |
| 241 (367) | `answers_cyclase_sheet_2_58_to_65_2026-12-08.check_round1.progress.md:19` | Taussig 1993, Mons 1998, Belevych 2001, Wang 2017, Stewart 2014, Baker 1999 | no DOI found; unchanged | holds: the line lists the six copyright-tool answers as quoted |
| 343 (469) | `answers_item21_sheet_10_to_23_2026-12-08.check_round1.md:133` | Wang et al. 1999, 10.1074/jbc.274.21.14875 | CC BY 4.0, vor, from 2020-10-08; VERIFIED | holds; the saved record has that entry. The same item names "the three JBC abstracts" and owes the check "for the other two"; the draft has them at line 136 (rows 344, Grishin and Caplan 1998, and 345, Eskandari et al. 1997) |
| 480 (606) | `answers_item21_sheet_24_to_36_2026-12-08_bib_drafts.bib:112` | Cohen et al. 1972, 10.1126/science.175.4027.1269 | no licence entry; unchanged | holds: the saved record has no `license` field |
| 649 (775) | `item21_9151_transmitter_calcium_changes_2026-12-08.check.md:13,66,78` | Reactome v98 SBML exports | dataset, not re-checked | holds (a dataset, correctly left to other routes) |
| 748 (874) | `owner_question_sheet_2026-12-08.md:2877` | McGoldrick et al. 2018, 10.1038/nature25182 | tdm only (Springer TDM); unchanged | holds |
| 918 (1044) | `ph_optimum_predictors_2026-12-07.md:850` | Venus-DREAM code | software, not re-checked | holds |
| 1047 (1173) | `docs/references.bib:6927` | Hammarlund-Udenaes et al. 2008, 10.1007/s11095-007-9502-2 | CC BY-NC 2.0, vor, from 2007-12-05; VERIFIED | holds |
| 1062 (1188) | `docs/references.bib:7189` | Alexander et al. 2025, 10.1111/bph.70230 | not fetched; already verified | holds: the note quotes the article's permissions block. Lines 7192 (this entry) and 7153 (Alexander 2013) also say PubMed's copyright record is wrong; those lines are in section 3.3 |
| 1081 (1207) | `docs/references.bib:7644` | Davies et al. 1999, 10.1038/16941 | tdm only (Springer TDM); unchanged | holds |
| 1098 (1224) | `docs/references.bib:7940` | Ludwig et al. 1998, 10.1038/31255 | tdm only (Springer TDM); unchanged | holds |
| 1231 (1357) | `docs/references.bib:10738` | Bae et al. 2013, 10.4196/kjpp.2013.17.4.291 | "tdm only: http://creativecommons.org/licenses/by-nc/3.0/"; unchanged | holds: the saved record gives CC BY-NC 3.0 with content-version "tdm" only. Under the rule as written this does not verify; it is the one sampled case where the tdm entry names an open licence, which the session may want to put to the owner rather than decide |
| 1264 (1390) | `docs/references.bib:11918` | Selfe et al. 2024, 10.1038/s41467-024-53074-y | CC BY 4.0, vor, from 2024-10-16; VERIFIED | holds |
| 1379 (1505) | `docs/references.bib:17996` | Wood et al. 1979, 10.1002/cpt1979251103 | Wiley terms, vor, from 2016-01-04; VERIFIED | holds: the vor entry is Wiley's terms and conditions, not an open licence, so "verified" here means the publisher's terms are verified, which agrees with the note's "not open access" |
| 1383 (1509) | `docs/references.bib:18047` | Calvo et al. 1989 | no DOI; unchanged | holds |

## 6. Searches run, and what was set aside

**Searches.**

1. A broad search over all 1969 tracked files of the worktree for `licen[cs]`, "rights reserved", `tdm`,
   "text-and-data-mining", "text-mining", "content-version", "copyright", "Creative Commons", "CC BY", "CC0",
   "isOpenAccess", "open access" and "paywall": 386 files hit, 282 of them outside the draft's 104 (1799 lines).
2. A narrower search of negative wordings, the brief's list among them ("licence not stated", "licence unknown", "no
   licence found", "rights reserved", "TDM", "text and data mining", "content-version", "could not read the licence",
   "licence page refused", "licence: not", "licence row") and others the sort did not use ("not open access",
   "isOpenAccess N", "copyright tool", "copyright record", "QUOTATION ONLY", "short extracts only", "under its own
   terms", "not verified at the publisher", "licence not checked", "did not verify any ... licence"), over
   uncovered files (506 lines in 135 files) and over covered files away from the draft's places (178 lines more than
   two from any place). All read.
3. Every bib entry in the repository: `docs/references.bib` (1814), the eighteen other tracked `.bib` files (ten not
   read by the sort, eight of them holding 162 entries), and bib blocks embedded in 22 records and drafts. Each note
   classified by its licence wording (`check_tools/classify_notes.py`), then compared with the draft's places and DOIs.
4. A collective-wording search ("no licence was verified", "each article under its own terms", "the three ...
   abstracts", "none of these", "every abstract") for passages that speak for several works at once (211 lines).
5. `configs/*.csv` and `docs/**/*.csv`: headers read, and every DOI and PMID collected (890 identifier occurrences in
   28 tables) and compared with the draft and `docs/references.bib`.
6. `docs/label_source_review.md` (all sections) and `docs/data_sources.md` (all rows) were in the draft's files; the
   searches above found the missed lines of section 3.3 in the first and none in the second.
7. The twenty `*_pages_manifest.tsv` files under `docs/records/2026-12/`: each lists path, bytes and SHA-256 only;
   the saved pages themselves are not committed. They name no work and no licence, so they hold no places.
8. Every DOI and PMID named at a missed place was looked up in the draft's 716 DOIs and in its text (for PMIDs).

**Set aside after reading.**

- Datasets, databases and software, which the draft also leaves to other routes: HPA, UniProt, Reactome, GTEx, EFO,
  OmniPath, CellPhoneDB, MetalinksDB, Human-GEM, Ensembl, HGNC, SIDER, CTD and the like, including the HPA per-cluster
  file's terms (`hpa_per_cluster_file_licence_2026-12-04.md` and its log), `v5_rebuild_research_2026-12-04.md`, the
  Human-GEM adjudication, and the Siletti et al. 2023 paper (10.1126/science.add7046, in the draft) read there only as
  a route to the data's terms.
- Statements that no licence is relied on ("No licence is newly relied on", "relies on no licence") and statements
  about access, not licence (a full text not open by the routes tried: `deflation_multistart_2026-11-24.md:341`,
  `item37a_pass_check_2026-11-28.md:403`, `item37d_pass_check_2026-11-28.md:384`, `owner_question_sheet_2026-12-08.md`
  lines 1108 and 3053).
- False hits: "TDM" meaning therapeutic monitoring of blood levels (the Hiemke et al. 2018 note), "does not license"
  as a verb, "own terms" in other senses, "text-mining layer" (ExTRI).
- Places that verify a licence in place, with or without a recorded disagreement: Schulz et al. 2020
  (`exposure_sources/schulz2020.md` lines 45-57; its line 64 only says the PDF carries no licence line), Schwarz et
  al. 2023, the cyclase bib drafts' Iñiguez-Lluhi 1992, Ueda 1994, Taussig 1993, Olianas 2013 and Li 2013,
  `docs/label_source_review.md:4225-4229`, and the 28 B2 notes listed in section 3.1.
- Providers' documents that are not published works (`treatment_data_participant_level_access_2026-12-07.md:664`:
  data-access agreements and a Federal Register notice).
- `10.1006/bbrc.1995.2033` at `answers_cyclase_sheet_2_58_to_65_2026-12-08.check_round2.md:86-92`: a wrong pointer
  that the check corrected, not a work relied on.
- Untracked, gitignored `*_pages` folders in the worktree (copies of pages and of repository files): not part of the
  repository, so not searched for places.
- `configs/admitted_receptor_g_alpha_coupling.csv`: 564 cited identifiers without quotation (section 4.3).

**Limits.** The classifier of bib notes misfires both ways (notes mixing an index field with a verification; an entry
parsed past its block, section 3.1), and every group was read rather than trusted, but a note set aside by hand as
verified could still be wrong. The regular expression that chose the sort's 104 files is not recorded in scratch, so
this pass took those files as the sort's scope. No page was fetched and no licence judged.

## 7. Files

- This report: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/check_complete.md`
- Its progress log: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/check_complete.progress.md`
- Every bib entry the draft does not reach, by category (A1b, A2, A3, B1, B2, C1, C2), with place, work, DOI, whether
  the draft holds the DOI, and the note's licence words:
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/check_tools/missed_entries.tsv`
- The prose and table places of sections 3.2 to 3.4:
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/check_tools/prose_places.tsv`
- The item-level record's 43 source rows (section 2.2):
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/check_tools/item_level_rows.tsv`
- All candidate lines read (525, with the dataset and false-hit flags):
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/check_tools/candidates_view.txt`
- The 15-row sample: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/check_tools/sample15.json`
- Table identifiers (section 4.3): `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/check_tools/csv_works.json`
- The draft checked: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/licence_recheck_1208/licence_recheck_crossref_2026-12-08.md`
