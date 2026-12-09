# Progress log: checker for P1 to P3 (7 December 2026, Opus 5.5; briefs only, no research, no web fetches)

- Step 1. Folder read: no P1, P2 or P3 file exists (the writer was stopped before writing them; its log is
  `_writer_P1-P3.progress.md`). So the check has nothing to check and the fix is to write the three briefs, from the
  writer's steps 2 to 5 and the inputs. P4, P5, P7 and README.md are not touched.
- Step 2. Inputs re-read and facts checked against the repository: sheet questions 12, 13, 27, 28, 29, 33;
  pores_humangem.md sections 0, 1, 7; final_wording.md (answers table, P1, P2, P3, left-out sections);
  draft_partC_answers_1207.md ("c12 option c / c13 after", not committed); E.md (E4, E5, U1); E.verify.md (C1, C2,
  C3, M1 to M4); C.md (C2, C10, section 4 item 7); C.verify.md (correction 1). On `records-partD-1207`: row 9.151's
  status cell and step (3) addition; 37a's second 7 December amendment (line 2886). On `origin/main` `e0c314d7`:
  NEVER_CURRENCY_NAMES (27 names, line 68), IONS_WITH_A_CONDUCTANCE_TERM (line 79), INORGANIC_IONS (line 65),
  ION_POOL_ALIASES (line 85), the reversible-pore refusal (reactome_import.py 716-736), MIXED_PORE_PERMEABILITIES
  (line 312), MIXED_PORE_GENE_PREFIXES (line 456), conductance_edge_for_a_pore (line 498), RESTING_CONCENTRATION_MILLIMOLAR
  (Na+ e 145.0). MAR11311 in both model files (v2.0.1 "via Diffusion", no gene, PMID 21749716; v2.1.1 "via Ion
  Channels", 15 genes, seven PMIDs; bounds -1000 to 1000 in both). Upstream clone merges 73e24a02 (#1033), 76e27b99
  (#1105), 6ce747e6 (#1106). Branch C `b78a239d`: POPULATION_SPLITS' MAR_NAX_SODIUM row with pore_class="NALCN".
  Noland et al. 2022 is not in docs/references.bib on main. Next: write P1.
- Step 3. Wrote P1_mar11311_calcium_channels.md; corrected the PR-attribution sentence (sweep record 1033; working list #1033;#1105; E.md 1033 and 1105 with TRPV5/6 from 1106; E.verify 1106), the line range 38-39 of the pore-flux log and the quotation of sheet question 16 (iii). Next: write P2.
- Step 4. Wrote P2_9151_transmitter_calcium_changes.md (the 28 by name; the two lists with the 27 names and the four ion ids; MAR11311 pointed to P1; the six taken-up reactions listed and not re-read; removals beyond the 28 marked waiting on 33 (ii); the count may move on the rebuild's graph, c13 after). Corrected in P1 and P2: Human-GEM's data_sources row gives the licence as "open" with no quote, so the pass quotes LICENSE.md at the v2.1.1 tag; item 21 named as where the route phrase first appears. Next: write P3.
- Step 5. Writing P3_nax_scn7a_pore_class.md was stopped by a safety classifier partway through 'What the build needs from the record'. The file on disk is cut off there; an INCOMPLETE notice was put at its head. Not retried. P1 and P2 are complete.
