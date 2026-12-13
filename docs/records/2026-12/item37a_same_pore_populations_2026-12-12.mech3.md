# Mechanical check, round 3, of `item37a_same_pore_populations_2026-12-12.md` and its CSV (12 December 2026)

This round ran on Opus (claude-opus-4-8), under CLAUDE.md "Models", item (3). It made three checks only:

- (a) each cited work exists (each PMID, DOI and PMCID resolved through the PubMed connector, with Europe PMC and the
  saved pages for the sources held on disk);
- (b) each quotation is word for word in its saved source;
- (c) each line, section, file and CSV-row reference points where it says.

Whether a source supports what it is cited for was not judged. Quotations were compared by a whitespace-normalising
script that printed verdicts only; no source text is reproduced here.

**What was checked.** The record as it stands after the second fix pass (`.fix2.progress.md`, 22:18 UTC): 588 lines,
SHA-256 `f433fbcf...`. The CSV (`7e75a90f...`, 118 data rows + header) and the build script (`576ba0c5...`) are
unchanged against HEAD (`git diff` empty); the record is the only modified tracked file in the folder. Round 1's and
round 2's blocking findings are fixed in the record (confirmed below). Every quotation and reference was rechecked,
with the most attention on the text the two fix passes added (the Storch 2012 crossing row and tie-break, the 85→84
edits, and the section 11 jbc.org correction).

**Tools and pages.** The scripts are in `.../scratchpad/fable_queue_1212/MECH3-SAMEPORE_tools/`: `qcheck3c.py` (corpus
build and quotation scan), `genecheck.py` and `attrib.py` (per-gene attribution), `targeted.py` (Guide/TCDB/abstract
fragments). The progress log is `item37a_same_pore_populations_2026-12-12.mech3.progress.md`. No page was fetched;
all sources were read from the pass's saved copies (`P1-SAMEPORE_pages/`, the robots page in `MECH2-SAMEPORE_pages/`),
the committed 27/28 November copies under `data/raw/public_pages/fable_passes_2026-11-27/item37a/`, the pinned GTEx and
HPA files in the main checkout, and the repository documents. Nothing in the repository was edited but this report and
its log.

## Verdict

**No blocking findings.** All three mechanical checks pass. Round 1's four blocking findings and round 2's two blocking
findings are fixed in the record, and the fix passes introduced no new mechanical error: the quotations they added are
word for word in the sources named, the Storch 2012 crossing row's gene/reaction memberships hold, the 85→84 edits are
internally consistent, and the section 11 jbc.org identifier matches PubMed and the saved Europe PMC record.

The non-blocking findings below are all carried-forward items that the two fix passes deliberately did not take up
(their logs say so); none is new, and none blocks.

## Blocking

None.

## Non-blocking (all carried from rounds 1–2; unchanged by the fixes)

1. **The 7 December sheet is not on disk, so the quotation at line 188 cannot be checked against a source.** Section 3
   quotes No. 48 option (a) of the 7 December sheet as "`[P 1]` gives the count, and 37a (vii) gets a dated note". The
   7 December question sheet (the pass read "Nos. 48–50" of it, per its progress log) is not saved in the repository
   or the pass folder, and the phrase is nowhere on disk, so this quotation has no saved source to verify against and
   the reference gives no path. (Round 1 non-blocking finding 10.)
2. **"PMC sent no full text" (lines 411 and 562) was not saved.** This is the PubMed connector's reply, which the pass
   did not write to disk, so the check cannot read it. (Round 1 non-blocking finding 8.)
3. **CSV row 99 (`second_source`, Nax): "beta3-subunit" for the source's "β3".** The quotation
   "the human NaX channel in complex with the auxiliary beta3-subunit" matches the source — the Nax record
   `nax_scn7a_pore_class_2026-12-08.md`, line 99, quoting Noland et al. 2022 — only once β is spelled out as "beta".
   (Round 1 non-blocking finding 7.)
4. **"potassium transport channels" lowercases Reactome's capital P** (record line 248; CSV rows 67 and 68,
   `population_at_reaction_grain`). Reactome's reaction name, which the record's own table row 37 reproduces, is
   "Activation of **P**otassium transport channels". (Round 1 non-blocking finding 5.)
5. **Quoted strings that are not source quotations.** "mural cells first" (line 437) is the record's own phrase; the
   option E (b) wording at line 504 is proposed rewording, not a quotation; "Not read" (line 559) is a self-reference
   to the record's own section 6 label. None needs a source. (Round 1 non-blocking finding 6; round 2 noted the
   proposed-wording case.)
6. **The published correction to Tien et al. 2013 (PMID 27621452) is still not mentioned.** PubMed returns it as a
   `correction` notice on PMID 23576756; the record cites Tien without it. The work itself exists and resolves.
   (Round 1 non-blocking finding 11.)
7. **References outside the repository with no path remain** (the 7 December sheet of item 1 here, the 27 November
   report, the 28 November `values.checked.csv`), and `data/processed` is named as "empty" where it does not exist in
   this checkout. (Round 1 non-blocking findings 9 and 10.) The 27/28 November copies the carried quotations rest on
   are themselves committed under `data/raw/public_pages/fable_passes_2026-11-27/item37a/` and were used here.

## What was checked and held

### (a) Works exist

- **PMIDs.** The PubMed connector resolved all 23 PMIDs — the 21 in the record and the CSV's 15591059 (Kim 2005) and
  23576756 (Tien 2013). Each is the work section 10 names, with the journal, year, volume and pages that section 10
  gives (Cui 98:729-34; Hofmann 99:7461-6; Storch 287:3530-40; Bröker-Lai 36:2770-2789; Sancho 15:eabl5405; Hosford
  39:2089-2095; Ando 57:1383-1399; Seharaseyon 275:17561-5; Köhler 10:491-500; Egebjerg 90:755-9; Burnashev 485:403-18;
  Parsons PMID 20554857). According to PubMed ([Cui DOI](https://doi.org/10.1073/pnas.98.2.729),
  [Tien DOI](https://doi.org/10.1073/pnas.1303672110)).
- **PMCIDs.** `convert_article_ids` on the 12 PMCIDs: each is the work named. **PMC5599801 → PMID 28784597 = Katsyuba
  and Auwerx, EMBO J 2017** ([DOI](https://doi.org/10.15252/embj.201797135)) — the record's section 5 item 11
  identification of it as "another paper" is correct; the paper itself is **PMC5599800 → PMID 28790178** (Bröker-Lai).
  **PMC11339754 → PMID 38123150** = the Concise Guide ([DOI](https://doi.org/10.1111/bph.16178)).
- **DOIs.** Every DOI in the record and the CSV is the one PubMed or the converter gives for its PMID. Kim 2005's CSV
  DOI differs in letter case only (`...m409162200` vs `...M409162200`). Cui's two renderings (canonical
  10.1073/pnas.98.2.729; the PMC-side 10.1073/pnas.011370498 the CSV carries) both resolve to the paper, as section 5
  item 11 states.
- **Seharaseyon address.** PubMed's pii for PMID 10837494 is `S0021-9258(19)83278-7`, matching the paper address
  section 11 now gives; the saved Europe PMC record (`5f25b06a...`) links `...S0021925819832787/pdf`, as the record
  says. Round 2's blocking finding 1 (the request of 19:50 went to `...83275-0`, another article) is fixed.

### (b) Quotations

- **Corpus.** Built from `work/uniprot_all.json` (276 reviewed human entries), the eight 12 December UniProt TSVs and
  the 27 November UniProt copies, the three TCDB family pages, the six paper plain texts (Cui PMC14656, Hofmann
  PMC124253, Storch PMC3271006, Bröker-Lai PMC5599800, Sancho PMC9623876, Hosford PMC6775590 XML), the Tien 28 November
  copy (`760f7037`), the Concise Guide full-text XML (`4a0c122a`), the Europe PMC abstracts, the jbc.org robots file
  (`MECH2-SAMEPORE_pages/1efefe44`), `docs/preregistration.md` and `docs/item37_rulings_draft_2026-11-13.md`.
- **Normalisation applied** (standard, and the same the build script and round 2 used): collapse whitespace; unify
  dashes and quotation marks; strip UniProt evidence tags `(PubMed:…)` and `{ECO:…}`; strip the Concise Guide's inline
  XML and render K_V/K_2P subscripts; render TCDB inline tags as spaces; treat β and "beta" alike.
- **Record.** All quotations (≈100 quoted spans) verify word for word under this normalisation except the carried
  non-blocking items above. The quotations the fix passes added verify: Storch 2012
  ("TRPC1 was shown to form functional heteromeric…"), Cui 2001 ("Kir 6.1 and Kir 6.2 readily coassemble…"),
  Tien 2013 ("TMEM16A coimmunoprecipitated…"), Hofmann 2002 (both sentences), Bröker-Lai 2017 (the ternary-assembly
  sentence), and the section 11 robots lines ("User-agent: anthropic-ai", "User-agent: ClaudeBot", "Disallow: /").
- **Attribution.** The 32 gene-attributed UniProt quotations of the crossing table (section 4), the tie-breaks
  (section 2) and section 5 were each checked against the **named gene's** entry and found there: KCNK1, KCNK18,
  KCNJ16, GABRR1, TRPV1, KCNB1, KCNC1, KCNV2, KCNV1, P2RX4, HCN3, KCNQ4, KCNQ5, KCNK6, KCNK7, KCNK9, KCNC4, KCNA3,
  KCNA10, KCNH3, CHRNA7, TRPC4, TTYH1/2/3, SCNN1D, ASIC5, and the KCNH6/KCNH7 heteromultimer sentence correctly
  attributed to KCNH2. No attribution error of the kind round 1 found (finding 14) remains.
- **Guide and TCDB.** The Guide's "…only be formed within subfamilies (e.g. Kv1.1 with Kv1.2; Kv7.2 with Kv7.3)" and
  "…heterodimers across subfamilies (e.g. K2P3.1 with K2P9.1)" are verbatim once the inline XML is stripped and the
  subscripts rendered. The TCDB ANO6 sentences (section 5 item 2) and the Tweety and bestrophin sentences are verbatim
  under the inline-tag-to-space rendering. The Hosford and Thomzig fragments joined by "…" are each verbatim in their
  sources.

### (c) References

- **Internal structure.** Sections 1–12 are present and every internal "section N / item M / point 2.4" reference
  resolves: section 5 holds items 1–11, section 6 is the residue table. `.check.md` has B1 and B2 and, in its section
  2, point 4 on the 92 variant ("the check's point 2.4"); `.mech.md`'s blocking list is findings 1–4; `.recheck.md`,
  `.mech2.md`, `.fix.progress.md` and `.fix2.progress.md` exist.
- **Files.** All file references resolve: `item37a_pore_reactions_2026-12-06.md` (which itself states "56 pore
  reactions" and "260 distinct genes"), its `_catalyst_genes.csv` (260 rows), the CSV, the build script,
  `docs/preregistration.md`, `docs/item37_rulings_draft_2026-11-13.md` (sections 10, 11, 12 as cited),
  `docs/references.bib`, `experiments/read_public_page.py`, the GTEx and HPA pinned files and `data/raw/owner_supplied`
  (which holds exactly two unrelated PDFs, kaye1989 and murdoch1992, as section 6 says) — all in the main checkout; the
  worktree does not materialise `data/`. `data/processed` does not exist, as the record states. Commit `4fc91c9c` is
  real (2026-12-06).
- **Saved-page hashes.** Each of the 14 paper/TCDB hash prefixes in section 10, and the three in section 11, maps to
  the saved page whose address is the work it labels. The pinned-data prefixes are correct: GTEx `b951fd32`, HPA
  `b24e46d4`.
- **Counts, recomputed from the CSV.** 56 reaction-grain populations (74 pore nodes; 13 on more than one reaction);
  98 strict populations (117 pore nodes; 14 on more than one reaction), both excluding CHRNA9's excluded node; 92 the
  subfamily variant; 260 catalyst genes = 197 pore-forming in a population + 63 not in a population. The 13 same-pore
  rows match the CSV; the section 4 main table (all 56 reactions) matches the CSV's population sets with 0 mismatch;
  the 13-row crossing table's 29 gene-to-reaction memberships all hold. The 85→84 edit is consistent — "85" survives
  only as the sequence step "(85)" and the "from 85 to 84" history line — and the 98→93→89→84 arithmetic agrees
  between sections 3 and 4.
- **Measurements.** The GTEx brain maxima of section 5 item 9 and section 9 recompute from the pass's extraction
  (SCN4A 0.27, SCN5A 0.80, SCN10A 0.01, SCN11A 0.41, CACNA1S 0.50, KCNA10 0.00, SLC26A7 0.12, TRPM5 0.06, CHRNA7 0.36,
  TRPA1 0.07, ASIC5 0.02). The HPA single-nucleus values of section 7 recompute from the pinned table (48 cluster
  types): KCNJ8 pericytes 90.1, vascular smooth muscle cells 15.9, choroid plexus epithelial 13.8, forebrain
  projection neurons 5.1, astrocytes 3.9, vascular endothelial 3.5, ependymal 3.1, Bergmann glia 2.6, Purkinje 2.4,
  orexinergic 0.0; KCNJ11 highest 6.4 (cerebellar granular cells), pericytes 0.3, astrocytes 0.7; ABCC9 pericytes
  468.3, ependymal 187.6, astrocytes 103.6; ABCC8 Purkinje 152.7, astrocytes 50.1.

### The PubMed connector's notice

The connector's results carry a notice asking that PubMed be named and each DOI linked; done above, because citing the
sources is this check's task. No saved page read in this round carried text addressed to an AI assistant.
