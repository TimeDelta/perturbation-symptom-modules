# Recheck of the record "Item 21: the glutathione peroxidase rows of sheet question 32" (pass P10)

## Round 1, 8 December 2026

Model: Fable 5.2 (`claude-fable-5-2`). Checked: the record
`docs/records/2026-12/item21_gpx_rows_question32_2026-12-08.md` as it stands after the fix round, its rows file, the
six pages the fix added, against the check report (`.check.md`), the fix log (`.fix.progress.md`) and the pre-fix
copies in the session's scratch folder (`fable_queue_1208/P10_round2_prefix/`). Progress log:
`item21_gpx_rows_question32_2026-12-08.recheck.progress.md` beside this file. This round wrote only these two files;
scratch work is in `fable_queue_1208/P10_recheck1/`.

**Verdict: sound.** Nothing blocking. All seven findings of the check are resolved and resolved correctly. Five minor
points remain, the third of which carries new information about upstream that the session may want in the rows' note
before the questions go to the owner.

### 1. The seven findings of the check

1. **Archambault quotation: resolved.** The saved XML (`pages/f446cdf8d7f5d87a.txt`) prints "dihomo-γ-linolenic acid"
   in the quoted sentence; section 6 and the `source_2` cell of the MAR02559 equation and name rows now say the
   quotation is verbatim but for that letter. Wording of the cell: minor point 2 below.
2. **UniProt and Fig. 4B: resolved.** Fig. 4B re-read from the saved zip: GPX2's solid bars are H2O2, tBHP, CHP,
   13S-HpODE, 5S-HpETE, 12-HpETE, 15S-HpETE and 15S-HpEDE (about 1.3 U/mg); the three HpEPE bars are pale. P18283's
   flat file holds RHEA:16833, 19057, 69412, 69651, 48888, 48620, 76691, 76695 and no EPA, eicosadienoate or DHA
   reaction. The sentence quoted in section 4 ("The activity of GPX2 against all three hydroperoxides ... was very
   low") is word for word in `pages/8d56eecd738eac04.txt`.
3. **Fig. S3G and the enzyme amounts: resolved.** "10 nM GPX1, 115 nM GPX2 or 120 nM GPX4" is verbatim in the legends
   of Fig. 3 and Fig. S3. Fig. S3G re-read: black falls fastest (about 0.98 to 0.77), red to about 0.84, green to
   about 0.89, blue to about 0.94. Fig. 3G: green lowest, blue next, red on black. Section 2, section 4, question 2 and
   the two MAR02545 `note` cells say this, and the finding stays "not settled". One inexactness in the new arithmetic:
   minor point 1.
4. **Licences: resolved.** HGNC's sentence is verbatim on `pages/cb361a81a09f2f5b.html`
   (`www.genenames.org/about/license/`), and `docs/data_sources.md` on `origin/main` gives CC0. The two sentences from
   Yates et al. 2026 are verbatim in `pages/e52be4507c29388b.txt` (the second with an honest ellipsis); the article's
   own licence element is CC BY 4.0. According to PubMed (connector, read in this round) and Europe PMC's saved record,
   it is "Ensembl 2026", Nucleic Acids Res 54(D1):D1053-D1060, PMID 41296548, PMC12807669,
   [doi:10.1093/nar/gkaf1239](https://doi.org/10.1093/nar/gkaf1239), a journal article. EMBL-EBI's terms page
   (`pages/f0e32be0b599c812.html`) reads "Last revised: 14th October 2026" and holds both quoted fragments word for
   word. The REST index page states no terms. Ensembl's legal page, requested again with the reader, still redirects
   (308) to `jun2026.archive.ensembl.org`, whose robots file disallows it; the refusal stands. "No Creative Commons
   licence is named for Ensembl's data in what was read" is accurate.
5. **Rows and the figure route: resolved.** Question 4's list of cells was compared with the six rows: every cell it
   names cites the figures as it says.
6. **Upstream statements: the record is honest that they are unchecked, and this round checked part of them** (minor
   point 3).
7. **Notes for the session: resolved.** `origin/main` (5a6cd996): `docs/references.bib` holds none of PMIDs 36608588,
   30118527, 8847485, 11115402, 8428933, 41296548; `configs/documentation_registry.json` has no entry for the record.

### 2. What else was checked

- **Rows file.** Seven lines of nine cells, pure ASCII, header equal to the table's. Against the pre-fix copy exactly
  four cells differ: `source_2` of the MAR02559 equation and name rows, `note` of the MAR02545 equation and gene-rule
  rows. The record's csv block equals the file's six data lines. So the fixer's slip left no trace.
- **Format check, rerun.** The table with the six rows (byte-identical to the fixer's scratch table) parses with
  `read_human_gem_corrections`; `correct_sbml_text` on the pinned `Human-GEM.xml` gives both reactions
  `reversible="false"`, the new names, hydroperoxide + 2 MAM02026c -> hydroxy acid + MAM02027c + MAM02040c, and genes
  ENSG00000167468, ENSG00000176153, ENSG00000233276. Nothing under `configs/`, `docs/open_decisions.md` or
  `docs/references.bib` is changed in the worktree.
- **The owner's words.** `questions1207/owner_answers_1208.md` gives D4 as "option b" and, in the third batch, "hold
  out"; the record and the `ruling` cell carry both as given. Row 9.151 on `origin/main` still lists the nine rows as
  not ruled, and the record says the cell is the session's reading, not yet on `main`. The record rules nothing; its
  four open choices are questions, and the fix changed no option.
- **The brief.** Each of its tasks still has its section. Section 5's gene versions (.9, .13, .20) are as the UniProt
  flat files print them. The record and rows use "compound" throughout.

### 3. Minor points

1. **The new arithmetic of section 4 leaves out a factor the paper states.** The methods say the activities of Fig. 4
   were calculated "considering only the amount of active selenoprotein (20% for GPX1, 14% for GPX2 and 13% for GPX4)",
   so the bars are per milligram of active selenoprotein, not "per milligram of enzyme". With the factor the predicted
   raw slopes are about 234, 140, 64 (GPX4, GPX1, GPX2) for 5(S)-HpEPE and 296, 114, 16 for 15(S)-HpEPE, where the
   record computes 1800, 700, 460 and 2280, 570, 115. The order is the same in both, so the conclusion and finding 2
   stand; the sentence should name the factor.
2. **The cell's wording for the Greek letter reads oddly.** "the paper prints it in "dihomo-gamma-linolenic acid""
   puts the ASCII spelling in quotation marks as what the paper prints. Clearer: "the paper prints the Greek letter
   where this table, ASCII throughout, spells 'gamma'".
3. **Upstream can be read, and its branch differs from the rows in one way the note does not say.** The HTTP 403 that
   section 9 records for the two GitHub pages is the session's own GitHub gate, not a refusal by GitHub: the answer is
   736 bytes of JSON and the reader found no robots file, which `github.com` serves. Git read access to the public
   repository works through the session's git proxy, and this round read the `develop` branch that way (head 3c5fe86d,
   18 November 2026; `main` is tag v2.1.1, 7 October 2026, still the latest tag). What it shows, as of 8 December 2026:
   - MAR02559 was rewritten by commit 4dc3e737 (19 October 2026), merged by pull request #1177 (31 October 2026) and in
     no release: hydroperoxide + 2 GSH -> hydroxy acid + GSSG + H2O, one-way. The rows' statement holds.
   - MAR02545 is unchanged on `develop` ("5(S)-HEPE hydrolysis", reversible, no gene rule). The rows' statement holds.
   - **Upstream gives MAR02559 the nine-gene rule of MAR00960**, GPX2 among the nine, with the name "glutathione
     peroxidase (15(S)-HpEPE)" and the reference PMID:11034610. The sweep recorded this ("with the GPR and EC of
     MAR00960"); the new MAR02559 note says only that upstream "rewrote this reaction the same way". It is a rule by
     analogy and not a measurement, but it bears on questions 1 and 3 and one sentence in the note would say so.
   - The branch's files hold no Rhea identifier for MAR02559 and no grade (`reactions.tsv`; 0 hits for the reaction
     ids or "analogue substrate" under `data/modelCuration`). So "citing RHEA:76707", the grade "moderate: Rhea of an
     analogue substrate" and the quotation "left for the bile-acid and eicosanoid curation" are text of issue #1173,
     which stays unread and dated 24 November 2026.
4. **A by-eye value differs by 0.01.** The two MAR02545 `note` cells say "about 0.99 to 0.77"; the check, the fix log
   and this round read about 0.98. Not worth a change on its own.
5. **For the session at filing, unchanged:** six bib entries to build on Fable, the registry entries, and the owner's
   confirmation of the `ruling` cell. Question 4 (the figure route) still governs the wording of the cells it lists.

### 4. Not done by this round

- Issue #1173's and pull request #1177's own text was not read (the GitHub API is not enabled for that repository in
  this session).
- The Rhea and portlandpress.com refusals were not requested again; the two Consensus searches were not rerun.
- No permission request went unanswered. No text addressed to an AI assistant was met. Nothing of the owner's went
  into any request.
