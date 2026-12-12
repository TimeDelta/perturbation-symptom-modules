# Progress log: independent check of pass P1-SAMEPORE (item 37a, [P 1]), 12 December 2026

Model: claude-fable-5-2 (named in the system prompt at the start). Checks substance only; edits nothing but this log
and the check report `item37a_same_pore_populations_2026-12-12.check.md`.

## Step 1
- Read the record (.md, 446 lines), its progress log, and listed the saved pages in the pass folder
  (`.../scratchpad/fable_queue_1212/P1-SAMEPORE_pages/` and `work/`). A separate `.mech.progress.md` exists (the
  mechanical check, not mine); not relied on.
- Next: recount the table from the CSV; then re-read the sources behind each conclusion.

## Step 2 (recount; data files; saved sources re-read)
- CSV recounted (118 rows): 98 strict populations, 56 at the reaction grain, 14 and 13 on more than one reaction;
  arithmetic of 92 (98 - 6) and 53 (56 - 3) holds; Kv = 13 strict units, Nav = 9. HOLDS.
- HPA single-nucleus zip (main checkout `data/raw/hpa/rna_single_nuclei_cluster_type/`, sha256 b24e46d4...): KCNJ8
  pericytes 90.1, VSMC 15.9, choroid plexus 13.8, forebrain projection neurons 5.1, astrocytes 3.9, orexinergic 0.0;
  KCNJ11 max 6.4; ABCC9 and ABCC8 values as the record says. HOLDS. Not in the record: orexinergic cluster holds
  KCNJ11 3.3 and ABCC8 65.3. Limit not in the record: per-type mean, not weighted by cell abundance.
- GTEx v10 brain maxima recomputed for the 18 populations and ENaC: all values as stated. HOLDS.
- Rulings draft sections 5, 6, 10, 11 and item 37a of the preregistration re-read. Ruling 1 (K_ATP) is "by the
  co-assembly rule of section 5, unless sources show the two co-assemble in neurons". Section 10: "2 to 4 of 47 ...
  (5.9 per cent of the present weight), 14 thin and 29 not sourced" (4+14+29 = 47; 5.9 per cent = 4/68 or 3/51): a
  lead on 47 the record does not use.
- UniProt merged file (work/uniprot_all.json) reverse-searched for every weakly joined member. Quotations stand.
  Findings: (i) the strict grain joins by chains (Kv7: KCNQ1 only via KCNQ5; GlyR via GLRB; P2X1-6; Kv2 a star on
  KCNB1) and on "By similarity"/"May" statements (KCNQ4 "May form ... with KCNQ3"; HCN3 "Interacts with HCN1 (By
  similarity)"; KCNH2 by similarity), but does NOT join other named co-assemblies: KCNK1-KCNK2 (astrocytes),
  KCNK1-KCNK3/9, KCNK18-KCNK2/10, TRPV1-TRPV3 ("may form a heteromeric channel"), KCNB1-KCNH1/KCNH2,
  KCNV2/KCNG3/KCNG4-KCNC1, KCNV1-KCNC4/KCND1 ("interacts"), KCNJ16-KCNJ2 ("May ... (Probable)"), GABRR1-GABRA1,
  CHRNA7-CHRNB2, P2RX4-P2RX7 ("interacts"), and K_ATP (Cui 2001 full text: "readily coassemble") and ANO1-ANO2 (Tien
  2013) by ruling. So 98 is not the product of one rule.
  (ii) UniProt's VRAC-swell sentence for TTYH1-3 is "By similarity" to the mouse entries; its direct human evidence is
  PubMed 15010458 (Suzuki and Mizuno 2004); TTYH1's "Homodimer" cites PubMed 34385445, which is Sukalskaia 2021.
- TCDB 1.A.48, 1.A.46, 1.A.17.1.4 plain text re-read in context. Quotations stand. The 1.A.48 page also states, before
  the two structural papers, that the family "produce large conductance chloride (maxi-Cl-) currents" (Suzuki 2004,
  2006): TCDB records both sides, it does not side against UniProt. 1.A.17.1.4 likewise reports chloride-channel
  findings ("essential component of the outwardly rectifying chloride channel", "anion channel with delayed Ca2+
  activation") beside the cation-channel and no-channel ones.
- Hofmann 2002 (PMC124253 text): TRPC7 was tested (FRET for TRPC6/TRPC7 and TRPC3/TRPC7), so TRPC7's membership is
  not by analogy. Cui 2001, Broeker-Lai 2017 quotations in context: stand.
- Next: Bharill 2014 (the sole basis of four bestrophin populations, not read by the pass); Pountney 2001's host;
  the 53-empty claim; the refusals as saved.

## Step 3 (sources the pass did not read; remaining claims)
- PubMed connector, metadata for PMIDs 24748110, 11448141, 34824283, 34385445, 31138989 (12 Dec 2026). According to
  PubMed: Bharill 2014 is PMC4035945 (doi 10.1073/pnas.1400248111), abstract matches TCDB's summary; only hBest1 is
  stated to lack interaction with the others; MeSH "Xenopus", "Recombinant Proteins". Pountney 2001 is J Mol Cell
  Cardiol (doi 10.1006/jmcc.2001.1407), not a journal of either host that refused. Li 2021 is PMC8617170 (doi
  10.1038/s41467-021-27283-8), Sukalskaia 2021 PMC8361169 (doi 10.1038/s41467-021-25106-4), both abstracts as TCDB
  summarises. Han 2019 (PMC6526117, doi 10.5607/en.2019.28.2.183) is the astrocyte VRAC-swell paper (knockdown in
  cultured and hippocampal astrocytes; HEK293T and CHO-K1). All four are in PMC; none was tried by the pass.
- Sancho 2022 and Hosford 2019 quotations found in the saved texts. Sancho's text does mention astrocytes (endfeet,
  adenosine), not Kir6.1 in them. PMC5599801 is Katsyuba and Auwerx: HOLDS. 53 empty brain_median_tpm_max of 260:
  HOLDS.
- Next: write the check report.

## Step 4
- Check report written: `item37a_same_pore_populations_2026-12-12.check.md`. Two blocking findings (B1 the strict
  grain is not one rule, so 98 is not a one-method count and the same-pore rows omit the K2P crossing; B2 the
  "closest to physiology" label of option A (b)), eleven not blocking. Finished; no stop condition met.
