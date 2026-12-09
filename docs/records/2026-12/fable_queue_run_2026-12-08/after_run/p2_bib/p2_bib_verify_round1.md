# Verification round 1 of the P2 bibliography entries (8 December 2026, Fable 5.2)

Verdict: **sound**. No blocking finding in the 27 entries of `p2_bib_settled.bib` or in the two sentences drafted
for the main entries. Ten minor points are listed at the end. Progress log: `p2_bib_verify_round1.progress.md`.
Scripts: `verify_r1_scripts/epmc_vs_bib.py`. Nothing in the repository was changed.

## What was read

- According to PubMed (PubMed connector, `get_article_metadata`, three calls, 29 PMIDs, 8 December 2026; the answers
  are in the session transcript and are not saved as files): every field below was compared by eye against the
  connector's answer, not against the settling pass's log.
- PubMed connector `convert_article_ids` for five PMIDs (the PMC id question of `shcheynikov2008slc26a4` and four
  entries without a PMC id).
- Europe PMC core records as the original pass saved them. They are **not** under the `land-partD-1208` worktree
  the brief names (it has no `pages/`); they are on disk under
  `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/item21_9151_transmitter_calcium_changes_2026-12-08/pages/europepmc/`.
  All 29 were present, so no new Europe PMC request was made. No request was refused, withdrawn or unanswered.
- `origin/main:docs/references.bib` at a7c4d4f8 (24355 lines, 1731 records), the two draft files, the record on
  `origin/main`, and its pages manifest.
- Text addressed to an AI assistant: only the PubMed connector's standing notice asking for attribution and DOI
  links, which is followed (DOI list at the end). Nothing else.

## Checks and results

| check | result |
|---|---|
| Authors in order, all 27, against PubMed | agree (22 authors of wang2016tmco1 and 15 of yoshida2004mechanism counted name by name; yang2022ca2 has 12, Tang Tie-Shan once) |
| Title, journal, year, volume, issue against PubMed | agree in all 27; journal names are PubMed's own forms |
| Pages against PubMed | agree; PubMed abbreviates the last page in 16 and the entries write it in full as Europe PMC gives it; PubMed gives no page for mcgilvray2020er and the entry's e56889 is Europe PMC's, as its note says |
| DOI, PMID, PMC id against PubMed | agree in all 27, letter case included; PMC2538934 for PMID 18565999 confirmed twice (metadata and id converter); the 14 entries without a pmcid have none in PubMed |
| Every entry against its saved Europe PMC record (script) | the only differences are the ones the notes state: DOI letter case in four, 13 against 12 authors and title markup in yang2022ca2, no PMC id in Europe PMC for shcheynikov2008slc26a4. Licence field and isOpenAccess in every note match the record; every file name in a note is the right file for that PMID |
| yang2022ca2 author count, third witness | the saved full text (PMC9352667) lists 12 authors, Tang once: PubMed is right |
| Notes say what is held and name both sources | all 27 do (abstract only, or full text with the saved file) and all name PubMed and Europe PMC |
| Abstract quotations in notes | wang, abbas, rasola, uchida, yu, vanoevelen, baker: verbatim in the PubMed abstracts |
| Full-text quotations and licence sentences | bong2024tmco1 (three), mcgilvray2020er (one), chen2023cryo (licence wording): found in the saved fullTextXML files |
| Keys, DOIs, PMIDs, PMC ids against main | none of the 27 is on main (DOIs compared without regard to case); no title of the 27 is on main under another key; the repository's own parser on a scratch copy of main plus the 27 gives 1758 records, no duplicate key, no DOI under two keys, every DOI well-formed |
| TeX | braces balance in all 27; accents are `{\'e}`, `{\"a}`, `{\"o}`, `{\"u}` in the five entries that need them and match PubMed's letters; `\&` in one journal name; no non-ASCII byte; no `%`, `#`, `$`, `~`, `^` or bare `&` anywhere |
| Drafts against settled | the 13 re-confirmed notes are the drafts' character for character apart from the two the report names; the 14 DRAFT notes keep every sentence after the DRAFT sentence; the header's counts (14 settled, 13 re-confirmed, 27) are right |
| Saved files named in notes | all are pinned in `item21_9151_transmitter_calcium_changes_2026-12-08_pages_manifest.tsv` on main |

## The two sentences for existing main entries

- **lissandron2010unique.** The main entry's fields agree with PubMed (4 authors, PNAS 2010;107(20):9198-203,
  DOI, PMC2889052). The drafted sentence follows the P2 draft note ("ABSTRACT ONLY is held ... Trans-Golgi
  'Ca(2+) uptake depends exclusively on the activity of the secretory pathway Ca(2+) ATPase1 (SPCA1)'"), and the
  quotation is verbatim in the PubMed abstract and in the record (lines 404 to 406). Sound.
- **vanbaelen2004pumps.** The main entry's fields agree with PubMed (9 authors in order, 2004;1742(1-3):103-12,
  DOI, no PMC id). The drafted sentence follows the draft note ("ABSTRACT ONLY is held; a review. Cited by
  Human-GEM v2.1.1 for MAR20214"). Sound, with minor point 6.

## Minor points (none blocks filing)

1. `vanbaelen2004ca2` is named in the record on main (line 785, the list of drafted keys). After filing there is no
   such key; the sentence for the main entry carries the old name, which is enough to trace it, but the record's
   line will name a key that does not exist unless it gets a dated addition.
2. Eight re-confirmed notes (rasola, musshoff, shcheynikov, yoshida, hagos, brauburger, barrett, brocker) do not say
   that PubMed abbreviates the last page and the full range is Europe PMC's; only the header comment says it. The
   eight settled-from-draft notes with the same situation do say it.
3. The notes say "in the pass's record directory" for saved pages; that directory is on disk only (the
   `fable-queue-1208` worktree), though each file is pinned in the manifest on main.
4. vanbaelen sentence: "the review Human-GEM v2.1.1 gives for MAR20214" can be read as the sole reference. The
   record (line 395) lists three PMIDs for MAR20214 (15590060, 15831496, 20439740); this is the one review among
   them. "a review Human-GEM v2.1.1 cites for MAR20214" would be exact.
5. The two drafted sentences use single quotation marks and "Ca(2+)", while the main entries they join use double
   quotation marks and brace-protected capitals. Style only.
6. Notes carry unescaped underscores in file names (`read_public_page.py`). Main is mixed (96 lines unescaped, 48
   escaped), so this matters only if notes are ever typeset.
7. mcgilvray2020er: Europe PMC also lists "Comment in: Curr Biol. 2020 Nov 16;30(22):R1387-R1389", which the note
   does not mention.
8. mak2015inositol's note does not say that PMC4458407 exists and was not read, as abbas2020structure's does.
9. Field order (doi, pmid, pmcid) differs from the neighbouring entries on main (pmid, pmcid, doi). Cosmetic.
10. Neither the settling pass nor this check could save the PubMed connector's answers as files; the fields are
    transcribed in `scripts/pubmed_fields.py` and in the two progress logs.

## DOIs of the PubMed records read (attribution the PubMed connector asks for)

[10.1016/j.cell.2016.04.051](https://doi.org/10.1016/j.cell.2016.04.051),
[10.1126/science.aaz2924](https://doi.org/10.1126/science.aaz2924),
[10.1016/0014-5793(95)01052-g](https://doi.org/10.1016/0014-5793(95)01052-g),
[10.1111/jnc.13092](https://doi.org/10.1111/jnc.13092),
[10.1074/jbc.270.9.4361](https://doi.org/10.1074/jbc.270.9.4361),
[10.1146/annurev.biochem.73.011303.073700](https://doi.org/10.1146/annurev.biochem.73.011303.073700),
[10.1074/jbc.M501026200](https://doi.org/10.1074/jbc.M501026200),
[10.1016/j.ceca.2014.12.008](https://doi.org/10.1016/j.ceca.2014.12.008),
[10.1038/s41420-024-02183-0](https://doi.org/10.1038/s41420-024-02183-0),
[10.7554/eLife.56889](https://doi.org/10.7554/eLife.56889),
[10.1038/s41419-022-05131-x](https://doi.org/10.1038/s41419-022-05131-x),
[10.1016/j.neubiorev.2013.04.011](https://doi.org/10.1016/j.neubiorev.2013.04.011),
[10.1016/0378-4347(96)00106-5](https://doi.org/10.1016/0378-4347(96)00106-5),
[10.1371/journal.pone.0005090](https://doi.org/10.1371/journal.pone.0005090),
[10.1113/jphysiol.2008.154468](https://doi.org/10.1113/jphysiol.2008.154468),
[10.1210/en.2004-0048](https://doi.org/10.1210/en.2004-0048),
[10.1007/s00424-008-0489-2](https://doi.org/10.1007/s00424-008-0489-2),
[10.1007/s10545-010-9268-2](https://doi.org/10.1007/s10545-010-9268-2),
[10.1042/bj1510677](https://doi.org/10.1042/bj1510677),
[10.1111/febs.16164](https://doi.org/10.1111/febs.16164),
[10.1074/jbc.M109.077925](https://doi.org/10.1074/jbc.M109.077925),
[10.1083/jcb.201601004](https://doi.org/10.1083/jcb.201601004),
[10.1074/jbc.274.24.16709](https://doi.org/10.1074/jbc.274.24.16709),
[10.1074/jbc.M109.062414](https://doi.org/10.1074/jbc.M109.062414),
[10.1126/sciadv.add9742](https://doi.org/10.1126/sciadv.add9742),
[10.1016/s0197-0186(00)00121-2](https://doi.org/10.1016/s0197-0186(00)00121-2),
[10.1016/j.neuint.2003.12.002](https://doi.org/10.1016/j.neuint.2003.12.002),
[10.1073/pnas.1004702107](https://doi.org/10.1073/pnas.1004702107),
[10.1016/j.bbamcr.2004.08.018](https://doi.org/10.1016/j.bbamcr.2004.08.018).
