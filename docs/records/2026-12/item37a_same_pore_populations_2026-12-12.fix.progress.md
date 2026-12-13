# Fix pass progress log: `item37a_same_pore_populations_2026-12-12.md` (12 December 2026)

On claude-fable-5-2 (named by the system prompt). Applies the blocking findings of `.check.md` (B1, B2) and `.mech.md`
(1 to 4). Edits only the record and, if needed, its table. No commits.

- Step 0. Read the record (434 lines), `.check.md` and `.mech.md` in full. Next: re-read the sources each finding
  names (preregistration 37a (v); saved UniProt rows; rulings draft section 11; the CSV rows; pinned GTEx file).
- Step 1. Re-read `docs/preregistration.md` 37a (v), line 2871: "the non-selective TRP reaction `RCT_3295579` is split
  into one node per co-assembled population". The record's line 47 string is not there. Mech finding 2 holds. Next: UniProt.
- Step 2. Re-read the saved UniProt rows (`P1-SAMEPORE_pages/work/uniprot_all.json`, 276 entries). "Homotetramer" is in
  KCNA3, KCNA10 and KCNC4 ("Homotetramer (Probable). Heterotetramer of potassium channel proteins (By similarity)", no
  partner named). KCNH3, KCNH4, KCNH8: "homo- or heterotetrameric complex of pore-forming alpha subunits". KCNJ14:
  subunit field empty. Mech finding 3 holds.
- Step 3. Cui 2001's DOI, three renderings. According to PubMed (connector, `get_article_metadata`, PMID 11136227, read
  again in this pass): doi 10.1073/pnas.98.2.729 ([DOI](https://doi.org/10.1073/pnas.98.2.729)), pii 011370498. NCBI's
  converter (connector, `convert_article_ids`): 10.1073/pnas.011370498. The saved PMC page (`work/PMC14656.plain.txt`,
  line 1) also prints "doi: 10.1073/pnas.011370498", which is where the pass took it. The mechanical check's saved
  Crossref page (`MECH-SAMEPORE_pages/08a8aaf3...`) holds "DOI":"10.1073/pnas.98.2.729"; the 301 is as that check
  reports, not requested again here. Mech finding 1 holds: the 27 November DOI is canonical.
- Step 4. CSV line 61 and section 4 row 32: GNB1-5, ten GNG genes, GNGT1-2 = 17. Mech finding 4 holds.
- Step 5. Rulings draft section 11 (line 345-346): ruling 1 reads "by the co-assembly rule of section 5, unless sources
  show the two co-assemble in neurons (a Fable check)". Cui's text and PubMed abstract: "Kir 6.1 and Kir 6.2 readily
  coassemble to produce functional channels" (HEK293). B1 (i) holds.
- Step 6. Reverse scan (this pass, script not kept in the repository): the subunit comment of each of the 197 pore
  genes searched for the symbol of a pore gene in another strict population. Channel-forming statements that cross
  the column: KCNK1-KCNK2, KCNK1-KCNK3/KCNK9, KCNK18-KCNK2/KCNK10 (K2P); TRPV1-TRPV3 ("may"); KCNB1-KCNH1/KCNH2;
  KCNV2/KCNG3/KCNG4-KCNC1; KCNJ16-KCNJ2 ("May ... (Probable)"); GABRR1-GABRA1 (By similarity); CHRNA7-CHRNB2 (ruled);
  TRPC4-TRPC5 (ruled). Bare "Interacts with" crossings: KCNV1 with KCNC4 and KCND1; P2RX4 with P2RX7; ANO1 with TRPV4
  (not a shared pore); TRPC1 isoform short with TRPC3 isoform 2. One false hit: KCNJ6's entry prints "KCNJ5/GRIK4",
  UniProt's own slip for GIRK4, not the kainate gene. Limit: symbols only, aliases not searched; K_ATP and ANO1/ANO2
  come from Cui 2001 and Tien 2013, not UniProt. B1 (ii) holds and the list is the check's plus nothing new of the
  channel-forming kind.
- Step 7. Counts under each rule, from 98: K2P four families to one (95); TRPV1 with TRPV3 (94); Kv2, Kv3, Kv10, Kv11
  to one (91); Kir4.1/5.1 with Kir2 (90); GABA_A-rho with GABA_A (89). With the ruled splits joined by the same
  standard: K_ATP (88), ANO1/ANO2 (87), alpha-7 with the heteromeric nicotinic set (86), TRPC1/4 with TRPC1/5 (85).
  Counting bare "Interacts with" as well: Kv3.4 and Kv4 into the Kv set, P2X7 into P2X (82). Ruling 1's standard
  everywhere: not countable from what was read (the subunit comments mostly do not give the preparation); above 98.
- Step 8. GTEx brain maxima re-read from `work/gtex_brain_max.json` (the pass's extraction of the pinned file):
  SCN4A 0.27, SCN5A 0.80, SCN10A 0.01, SCN11A 0.41, CACNA1S 0.50, KCNA10 0.00; KCNK6 1.44, KCNK7 5.07 (expressed, but
  UniProt places neither at the plasma membrane). B2's numbers hold. Next: edit the record.
- Step 9. Record edited by anchored replacement (script and a copy of the record as it was in
  `.../scratchpad/fable_queue_1212/FIX-SAMEPORE_tools/`). Changes, by finding:
  - Mech 1 (fixed): section 5 item 11 keeps the PMCID half; the DOI half now gives the three renderings and says the
    27 November DOI, 10.1073/pnas.98.2.729, is canonical and that calling it wrong was this pass's error. Section 10's
    Cui row now carries the canonical DOI with the PMC form beside it. Section 12 item 6 drops the DOI. **The CSV's
    six Cui labels were left as they are** (10.1073/pnas.011370498): the form resolves to the paper, the mechanical
    check allows either, and changing the CSV without its build script (which this pass may not edit) would end the
    byte-for-byte reproduction the check confirmed. The record says which form the CSV carries.
  - Mech 2 (fixed): section 2 quotes 37a (v) word for word.
  - Mech 3 (fixed): the sentence is split as the CSV has it (KCNA3, KCNA10 "Homotetramer"; KCNC4; KCNH3, KCNH4, KCNH8;
    KCNJ14 empty).
  - Mech 4 (fixed): 19 changed to 17, with the three groups named.
  - B1 (fixed in the record; the CSV unchanged): five tie-breaks written out at the end of section 2; section 3's
    table renamed and a range table added (53, 56, 85, 89, 92, 98, more than 98, each with its rule and what it would
    reopen); section 1 item 2 and the No. 48 paragraph restated; section 4 gains a table of twelve named pores across
    the column's populations and a paragraph stating the K2P exception and its reason (the pass's, no source's); the
    sentence "No source read supports any other pair of reactions as one pore" now excepts them; section 8 moves the
    counts out of "Measured"; "every unit is one pore that sources name" removed. The same-pore rows of the CSV were
    not completed: the crossings are stated as an exception, as the finding allows, and are in the CSV's partner
    column already (the GABRR1-GABRA1 one is in the GABA_A note only). 92 is marked as membership by resemblance,
    which is the check's non-blocking 2.4, touched only because the range had to carry it.
  - B2 (fixed): option A now separates what a node is from what it weighs for (a), (b) and (c), drops the label
    "the closest to physiology" from (b), gives the paralogue multiplication with the GTEx values and the KCNK6 and
    KCNK7 statements, and says (b) is the physiological option for a node's identity only together with G; option G
    says so from its side and adds the crossings. The uniform-method paragraph of section 3 is marked as the pass's
    reading of the rule (non-blocking 2.7, touched because the paragraph was rewritten for B1).
- Step 10. Every quotation added (28 UniProt strings, Cui, Tien from the CSV's verified cell, 37a (v), 37a (vii)
  "2 to 4 of 47 populations", the two rulings-draft strings) checked by script as a substring of its saved source
  after whitespace collapse: all present. Not done: the non-blocking findings of either check, the CSV, the build
  script. No commit. No reply was stopped; the model did not change.
