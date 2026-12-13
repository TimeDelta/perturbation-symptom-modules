# Recheck log: item37a_same_pore_populations_2026-12-12 (fix verification)

Model: claude-fable-5-2 (named in the system prompt). Started 12 December 2026.

- Step 1: read the fix log and the record lines 1-200. Next: record lines 200-569, both checks, then findings one by one.
- Step 2: read the record in full (569 lines), `.check.md`, `.mech.md` (blocking part). `git diff` shows the CSV and its
  build script unchanged against HEAD and the fix pass's `record.before.md` equal to HEAD's record. Preregistration
  line 2871 holds "TRP reaction `RCT_3295579` is split into one node per co-assembled population"; line 2983 holds
  "2 to 4 of 47 populations"; rulings draft lines 346-347 hold "unless sources show the two co-assemble in neurons" and
  "three populations by the same rule".
- Step 3: recounted from the CSV: 99 population ids with CHRNA9's (98 without), 57/56 at the reaction grain, 118/117
  nodes, 14 on more than one reaction, 197 pore genes; Kv 13, Nav 9, Cav1 4, TRP reaction 12, RCT_1299304 3 units.
  Own rescan of the saved UniProt subunit comments (`P1-SAMEPORE_pages/work/uniprot_all.json`) for the symbol of a
  pore gene of another population: the same crossings as the fix log (K2P, TRPV1/TRPV3, KCNB1-KCNH1/KCNH2,
  KCNC1-KCNG3/KCNG4/KCNV2, KCNJ16-KCNJ2, GABA_A-rho, CHRNA7-CHRNB2, TRPC4-TRPC5; bare interactions KCNV1-KCNC4/KCND1,
  P2RX4-P2RX7, ANO1-TRPV4, TRPC3 isoform 2 with TRPC1 isoform short; the KCNJ6 "GRIK4" slip). Homotetramer rows as the
  fix states (KCNA3, KCNA10, KCNC4; KCNH3/4/8 "homo- or heterotetrameric complex"; KCNJ14 empty).
  Next: Storch 2012 and the Guide for crossings outside UniProt; PubMed's record for Cui; GTEx values; quotation check.
- Step 4: Cui 2001's identifiers re-read. According to PubMed (connector, `get_article_metadata`, PMID 11136227): doi
  10.1073/pnas.98.2.729 ([DOI](https://doi.org/10.1073/pnas.98.2.729)), pii 011370498. NCBI's converter (connector):
  10.1073/pnas.011370498 for PMID 11136227; PMC5599800 for PMID 28790178. Crossref requested again through
  `experiments/read_public_page.py` (21:26:58 UTC): `api.crossref.org/works/10.1073/pnas.011370498` answers 301 to
  `works/10.1073/pnas.98.2.729`, then 200, SHA-256 `08a8aaf3...` (same bytes as the mechanical check's page); saved in
  `.../scratchpad/fable_queue_1212/RECHECK-SAMEPORE_pages/08a8aaf30d32c949.txt`. Finding 1 met in the record; the CSV's
  three label lines still carry the second form, as the fix log says.
- Step 5: GTEx values from `work/gtex_brain_max.json`: SCN4A 0.269, SCN5A 0.800, SCN10A 0.010, SCN11A 0.409, CACNA1S
  0.502, KCNA10 0.0, KCNK6 1.44, KCNK7 5.07. UniProt KCNK6 and KCNK7 function sentences as quoted. B2's numbers hold.
- Step 6: quotations the fix added, checked as substrings of the saved UniProt rows (GABRR1, KCNK1, KCNQ5, P2RX4,
  KCNV1, SCNN1D, TRPC4, CHRNA7, KCNV2, KCNQ4, KCNH2, KCNK9, HCN3, KCNC4, KCNH3/4/8) and of Cui's saved PMC text: all
  present. UniProt function comments scanned for crossings: none beyond the subunit-comment list (they add native
  wording for the K2P crossings: KCNK1:KCNK9 in dentate granule neurons, TREK/TRESK in trigeminal neurons).
  Concise Guide copy of 27 November searched for heteromer sentences: no crossing beyond K2P1 with K2P3/K2P9 and the
  alpha-7 sentence.
- Step 7: **one crossing the fix's list lacks.** Storch et al. 2012 (saved `work/PMC3271006.plain.txt`, read in full
  by the pass, section 6): "TRPC1 was shown to form functional heteromeric, receptor-operated channel complexes with
  TRPC3, -4, -5, -6, and -7". The CSV's TRPC1/4 note carries it. It is a channel-forming statement read that crosses
  TRPC1/4, TRPC1/5 and TRPC3/6/7 (apart by 37a (v)), absent from section 4's crossing table (which tie-break 3 says
  "lists them all") and from the row "every channel-forming statement read joins ... the ruled splits too": that row
  is 84 by its own rule, not 85 (and 81, not 82, with bare interactions). 89 is unaffected (the TRP split is ruled).
  Hofmann 2002 (saved text) tested and did not find TRPC1 with TRPC3; Bröker-Lai 2017 names none.
- Step 8: leftover wording searched in the record ("closest to physiology", "one pore that sources name", "upper
  count", "One method", "wrong identifier", "19 G"): none left in the old sense. Next: write the recheck.
- Step 9: wrote `item37a_same_pore_populations_2026-12-12.recheck.md`. Result: findings 1-4 and 6 met; finding 5 met except the Storch 2012 crossing and the 85 that should be 84 (still blocking, small). Nothing else edited. No reply stopped; model unchanged (claude-fable-5-2). Done.
