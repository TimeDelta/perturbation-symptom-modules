# Progress log: brief writer for P4, P5, P6 (started 7 December 2026, Opus; writing briefs, not research)

- Step 1. Read P7_9107c_metaboliser_status.md (the format) and README.md (queue order). No P4/P5/P6 file existed in
  the folder at the start. Next: read the question sheet, then B.md, B.verify.md, cyclase.md for P4.

- Step 2. Read the sources (writing briefs, not researching):
  - questions1207/owner_question_sheet_2026-12-07_with_status.md (Part B B8=q24, B10=q25; Part D q27, 29; Part D q22 clearance).
  - questions1207/B.md (B6, B8, B10, section 4/5) and B.verify.md (corrections 1-6, M1-M4). GNB5->ADCY5 source =
    SIGNOR:21303898 (Beaulieu & Gainetdinov 2011 dopamine review), both signs flagged; the three ruled under (b);
    cyclases ADCY3/4/7/8 absent from the OmniPath pinned download.
  - partD_drafts/cyclase.md (sections 4 P1/P2 = the two Fable briefs; section 7 pending) and final_wording.md
    ("5 ok" recorded the three-edge change; "6" transfected-only not sourced; ADCY7 in scope; genes only where named
    = session default).
  - partD_drafts/clearance.md, clearance_9107ac_update_1207.md, A.md (A2/A3/A4), A.verify.md (corrections 5,6),
    final_wording.md A1 (37k note as committed), exploration_queue item 24 (on origin/main). label_source_review.md
    15.5 and 16.2 (CPIC: 56 pairs over 45 compounds, 4 genes; CC0 verified in cpic-data LICENSE.md; data-usage policy
    www.clinpgx.org/page/dataUsagePolicy unread, owner's to open). configs/drug_clearing_enzymes.csv = 44 rows,
    23 gives_an_edge True over 22 compounds, 4 enzymes (CYP2D6/2C19/2C9/NAT2).
  - questions1207/E.md (E1), E.verify.md (C1 MAR11311), sheet q29. Golgi pair MAR20213/MAR20216; Fable record
    recommends option 2 + "Golgi pair wants a full-text read". Candidate neuronal sources: Lissandron 2010
    (PMID 20439740), Pinton 1998 (PMID 9736609), Van Baelen 2004 (PMID 15590060 review).
  - origin/main at e0c314d7; records-partD-1207 holds a0474292/f8858506 (the Part D answers), not on main.
  Next: write P4 (cyclase), then P5 (clearing table + combined labels), then P6 (Golgi).

- Step 3. Wrote P4_cyclase_edges.md (GNB5 into ADCY5 B8, and ADCY3/4/7/8 B10). Carries answers 5 and 6, the
  transfected-only standard, ADCY7 in scope, genes-only-where-named as the session default, and names that the
  rebuild-waits question is unruled. Next: P5 (clearing table expansion + combined-perturbation labels).

- Step 4. Wrote P5_clearing_enzyme_coverage.md (item 24 / 37k coverage; keeps FDA rows; CPIC weighed; contradictions
  to owner after Fable; rebuild waits on it; folds in P7's combined-perturbation labels and cross-references P7;
  uses "medication" per clearance.md convention). Next: P6 (Golgi pair).

- Step 5. Wrote P6_golgi_calcium_pair.md (Golgi pair MAR20213/MAR20216; serves either outcome of pending q29;
  neuronal full-text read). Corrected the 9.75 compartment names from reactome_import.py (i = mitochondrial
  intermembrane space, l = endolysosome lumen). Checked all three briefs: the forbidden word appears only in
  file names / identifiers; no 3-item serial comma in my own prose (quoted sheet wording kept as is). P4, P5, P6
  written; README and P7 left untouched (the session updates README). Done.
