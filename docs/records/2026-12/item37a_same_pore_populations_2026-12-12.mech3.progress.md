# Mechanical check, round 3, progress log: item37a_same_pore_populations_2026-12-12 (12 December 2026)

Opus (claude-opus-4-8), CLAUDE.md "Models" item (3). Three checks only: (a) each cited work exists;
(b) each quotation word for word in its saved source; (c) each line/section/file/CSV-row reference points where it
says. No judgement of whether a source supports what it is cited for. Edits only `.mech3.md` and this log.

- Step 0. Read the record (588 lines, SHA-256 f433fbcf...), CSV (119 lines incl. header, 7e75a90f...), build script
  (576ba0c5...), and the predecessor checks (.check.md, .mech.md, .recheck.md, .mech2.md) and fix logs (.fix,
  .fix2). git: record modified vs HEAD (the fix passes); CSV and script unchanged vs HEAD (empty diff). Saved pages
  in P1-SAMEPORE_pages/ (25 pages + work/ with extracted text, uniprot_all.json, tcdb plain texts, gtex_brain_max.json).
  Tools dir: MECH3-SAMEPORE_tools/. Next: extract identifiers and resolve works.

- Step 1 (works exist). PubMed connector get_article_metadata resolved all 23 PMIDs (21 record + CSV 15591059, 23576756);
  each is the work section 10 names, with matching journal/year/volume/pages. convert_article_ids on the 12 PMCIDs:
  all correct; PMC5599801 -> PMID 28784597 = Katsyuba & Auwerx, EMBO J 2017 (the record's "another paper", correct);
  PMC11339754 -> PMID 38123150 = Concise Guide, doi 10.1111/bph.16178. CSV DOIs all map to resolved PMIDs
  (Kim 2005 case-only M/m, already noted). Seharaseyon pii S0021-9258(19)83278-7 matches record section 11 address.
  No blocking.
- Step 2 (quotations). Built corpus from uniprot_all.json (276 genes), 8 UniProt TSVs (12 Dec) + 27-Nov copies,
  TCDB plains, the 6 paper plain texts, Tien 28-Nov copy (760f7037), the Concise Guide fullTextXML (4a0c122a),
  Europe PMC records, MECH2 robots page, prereg and rulings-draft. Document-level quote extraction (not line-wise).
  Normalisation: whitespace, unicode dashes, UniProt (PubMed:...)/{ECO:...} tag stripping, Guide inline-XML +
  K_V/K_2P subscript rendering, TCDB inline-tag->space, beta<->β. All ~102 record quotes and ~259 CSV quotes verify
  verbatim after this normalisation. Per-gene attribution re-checked for the crossing table, tie-breaks and section 5
  (32 gene/quote pairs): each is in the NAMED gene's entry (KCNH2 heteromultimer quote correctly attributed to KCNH2).
  fix-added quotes (Storch, Cui, Tien, Hofmann, Broker-Lai) verify. Residual not-verifiable are all carried/out-of-repo
  non-blocking: 7-Dec sheet option-(a) wording (sheet not on disk), "PMC sent no full text" (connector reply unsaved),
  Nax "beta3" vs source "β3", Reactome "potassium transport channels" lowercase-P, record's own phrases/proposed
  wording. No new word-for-word failure.
- Step 3 (references). Sections 1-12 present; all internal section/item/point refs resolve (sec5 items 1-11, sec6
  table, .check.md B1/B2 + sec2 point 4, .mech.md findings 1-4, .recheck.md/.mech2.md/.fix2.progress.md exist). File
  refs resolve: data/raw/hpa, owner_supplied (two unrelated PDFs kaye1989/murdoch1992), GTEx, prereg, rulings-draft
  (sec 10/11/12), build script, CSV; data/processed absent as stated; commit 4fc91c9c = 2026-12-06. Section-10 saved
  hash prefixes all map to the right papers/TCDB; GTEx b951fd32, HPA b24e46d4 match pinned files; MECH2 robots
  1efefe44 exists. Counts recomputed from CSV: 56 grain pops/74 nodes/13 multi; 98 strict/117 nodes/14 multi; 260
  catalysts; 197 pore + 63 aux; 92 subfamily. 13 same-pore rows and the section-4 main table (56 reactions) match CSV
  (0 mismatch); crossing-table 29 gene/reaction memberships all hold. 84/85 consistent (85 only as sequence step +
  "from 85 to 84" history); 98->93->89->84 arithmetic consistent across sec 3 and 4. GTEx (sec 5/9) and HPA (sec 7)
  values recompute to the record. item37a_pore_reactions_2026-12-06.md states 56 reactions / 260 genes.
- Done. No blocking findings. Non-blocking are the carried items the fix passes left unaddressed. Report written.
