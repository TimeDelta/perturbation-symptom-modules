# Fable's answers to sheet Nos. 2, 5 to 36 and 58 to 65 (8 December 2026), for the owner

Nothing here is recorded or ruled. Each entry is a Fable recommendation for you to accept, change or reject. Every group was checked independently on Fable until a check found nothing blocking; the minor points left are in each group's last check report. Compiled into this list by the session without changing any answer. The full answers, with sources and quotations, are in the files named under each group.

## Sheet Nos. 5 to 9 (MAR11311 record)

**Checking:** 3 independent checks on Fable; the last found it sound, nothing blocking.  
**Full answers:** `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/fable_answers_1208/A_mar11311.md`  
**Last check:** `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/fable_answers_1208/A_mar11311.verify_round3.md`

### No. 5. MAR11311 record, section 4: which representation is closer to physiology

- **Recommended:** 37a's separate populations (the four pores), not upstream's single union reaction.
- **Why:** One channel has one pore-forming subunit; the CaV1, CaV2, CaV3 and ORAI populations differ in gating, function and cell distribution (UniProt; Catterall 2011), and upstream's union is, by its own statement, a flux-balance device.
- **Confidence:** high
- **Moot or conditional:** Probably answered by the owner's "4 confirm", but not in the owner's words for this number; row 9.151 records "confirm" for No. 4 and does not say it answers No. 5.
- **Needs from you beyond confirming:** One question: does "4 confirm" also answer No. 5, or is No. 5 ruled separately? TRPV5 and TRPV6 (no catalysis edge on the 6 December scratch build) stay with question 27.

### No. 6. MAR11311 record: open under Q-A option (i), does the gene-less calcium route stay in the graph

- **Recommended:** Keep it for the v5 rebuild, as option (i) is written; have the session confirm on the rebuilt graph that the node is still inert, and reopen removal only if that check fails.
- **Why:** On the 6 December scratch build (Human-GEM v2.0.1, Reactome 98) the node has two edges, both to currency-tagged calcium nodes, and is inert in the encoder under the registered forward_cone normalisation; under v2.1.1's name it states channel-mediated entry, which is true.
- **Confidence:** moderate
- **Moot or conditional:** Live, conditional on "Yes, option (i)" standing. By row 9.151 the rebuild does not wait for it (the owner, asked: "Yes, as you read it"), so keep or remove does not hold the rebuild.
- **Needs from you beyond confirming:** The choice itself (keep or remove) is the owner's; the evidence does not force it. The licences of the two new papers (Zeng 1997; Jilka and Martonosi 1977) are unverified after four routes, the last a refusal by ScienceDirect (HTTP 403); addresses are given for the owner to open.

### No. 7. MAR11311 record: Q-A option (iii), how a reaction would be removed

- **Recommended:** Not needed now. If removal is ever ruled, use the existing REPLACED_HUMAN_GEM_REACTIONS dictionary in experiments/build_neuronal_graph_variant.py, not a new correction kind.
- **Why:** The neuronal build already deletes listed Human-GEM reactions with a stated reason, and it leaves the corrections table doing one job.
- **Confidence:** high
- **Moot or conditional:** Moot under "Yes, option (i)" with "keep" at No. 6; live only if No. 6 is answered "remove".
- **Needs from you beyond confirming:** Nothing unless No. 6 is answered "remove"; then one dictionary entry, a corrected comment naming the Reactome pore RCT_210420, and a test (engineering).

### No. 8. MAR11311 record: relation to question 29 (the store steps)

- **Recommended:** Decide MAR11311 on its own under Q-A, as the owner has with "Yes, option (i)"; do not carry the store-step treatment over.
- **Why:** The store steps are one step written by two sources; MAR11311 is one source's union of four populations the graph already holds apart, and the pores already carry all 13 CaV and ORAI genes.
- **Confidence:** high
- **Moot or conditional:** Settled by "Yes, option (i)"; the sheet maps "treat the same way" onto option (ii), which the owner did not choose. The store-step words are still not in docs/open_decisions.md at a317d31f.
- **Needs from you beyond confirming:** Nothing beyond confirming that the store-step words were not meant to reach MAR11311.

### No. 9. MAR11311 record: Q-B, the reaction's direction

- **Recommended:** None needed; Q-B falls away under option (i), and row 3 of the proposed rows file is not applied.
- **Why:** With no gene the reaction is not a pore and never reaches the electrical pass; row 9.151 now records "Q-B, the reaction's direction, falls away".
- **Confidence:** high
- **Moot or conditional:** Moot by the owner's answer to No. 3, as recorded in row 9.151; returns only if Q-A is re-ruled (ii) or (iv).
- **Needs from you beyond confirming:** Nothing.

## Sheet Nos. 10 to 23 (transmitter and calcium record: the label, beta-alanine, the removed reactions)

**Checking:** 3 independent checks on Fable; the last found it sound, nothing blocking.  
**Full answers:** `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/fable_answers_1208/B_item21_L_U_R.md`  
**Last check:** `Verification round 3 of B_item21_L_U_R.md (sheet Nos. 10 to 23), 8 December 2026, on Fable 5.2 (claude-fable-5-2). Nothing in the repository was edited or committed; nothing was fetched with the reader (PubMed connector and files on disk only).

Files written:
- /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/fable_answers_1208/B_item21_L_U_R.verify_round3.md
- /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/fable_answers_1208/B_item21_L_U_R.verify_round3.progress.md

VERDICT: sound. Nothing blocking remains.

Round 2's findings, each resolved:
- B1 (No. 14, "one source", "found nothing more"): resolved. According to PubMed, Neels et al. 2008 (https://doi.org/10.1158/0008-5472.CAN-08-0095) and Yamamoto and Newsholme 2000 (https://doi.org/10.1016/s0361-9230(99)00276-2) hold every phrase quoted from them; both are now in sections 2, 3, 4 and 6, the sources line, the header table and the summary row, with what each does not show; section 4 no longer offers "a single abstract" as the hinge for deletion.
- Minor 1: the pass's saved UniProt Q01650 page holds the antiporter sentence with the five PubMed ids including 11847106; according to PubMed, Simmons-Willis et al. 2002 (https://doi.org/10.1042/BJ20020841) holds the quoted trans-stimulation sentence and is from another laboratory.
- Minor 2: according to PubMed, Meier et al. 2002 (https://doi.org/10.1093/emboj/21.4.580) holds the sentence as now quoted in full.
- Minor 3: experiments/audit_transporter_connectivity.py line 11 holds the quoted words; the curation rule is quoted as CLAUDE.md has it.
- Minor 4: according to PubMed, Gomes and Soares-da-Silva 1999 (https://doi.org/10.1016/s0006-8993(99)01387-6) holds both quoted passages.
- Minor 5 (No. 12): origin/main row 9.151 holds the four quoted phrases verbatim, and step (1) is the row's prose.

Also checked and holding: the diff from before_fix_round2 hunk by hunk (changes only in the header, No. 12 section 3, No. 14, summary row 14, one correction row and the new corrections section; all listed, none unlisted); all fourteen question quotations against the sheet by script; the owner's words of 8 December quoted exactly as the brief gives them, with nothing ruled or recorded; moot and conditional claims under Nos. 1 to 4 (No. 12 section 5, No. 14 section 5 on F1 and group 2, No. 21 section 5); the licence statements for the three added papers against the six saved pages in B_fix2_pages (sha256 prefixes match; Europe PMC isOpenAccess N, no licence; Crossref none, tdm only, none) and the connector's copyright record (nothing for any); the three new bibliography drafts field by field against PubMed; the arithmetic of Nos. 13 and 15; the answers file does not use the word CLAUDE.md asks to avoid.

Minor points (five; see findings): (1) No. 14: system L includes a uniporter, LAT3 (Babu et al. 2003, https://doi.org/10.1074/jbc.M305221200), so BCH sensitivity and sodium independence do not separate exchange from uniport; the answer's open sentence can be closed, and the order of first and second choice can stand since LAT3's named substrates do not include aromatic hydroxy or indole amino acids. (2) No. 14: Yamamoto 2000 may show synaptosomal 5-HTP content rather than 5-HTP transport; say so, leaving two direct sources. (3) No. 11: Mori et al. 2002 (https://doi.org/10.1113/jphysiol.2001.013147) is a primary second source for beta-alanine at glycine receptors, with taurine. (4) No. 14 summary row: "in every cell" without the code-reading qualifier. (5) No. 14: the Gomes abstract spells the inhibitor both ways.

Reading notes: no page or record carried text addressed to an AI assistant; no request was refused and none timed out. According to PubMed, PMID 31776959 is Kur'yanova et al. 2019 (https://doi.org/10.1007/s10517-019-04673-z), not on transport, as the corrections section says. Abstracts only were read in this round.`

### No. 10. L1

- **Recommended:** A narrowed (b): add 5-HTP, L-DOPA and choline to the names step (3) reads; not tyrosine or tryptophan, not the quinones. If a listed option is wanted, (b). L1 changes nothing in NEVER_CURRENCY_NAMES.
- **Why:** These three are one step from a transmitter; it brings in only MAR07634 and MAR08441, both already read. Choline's name, like tyrosine's, also brings in unrelated chemistry (MAR08441).
- **Confidence:** moderate
- **Moot or conditional:** Nearly moot in effect under "1 group 1 and the changed reactions only": every reaction any option brings in already has a reading. It decides only whether those rulings are owed before the rebuild.
- **Needs from you beyond confirming:** If the three-name list or (b) is chosen, MAR08441 and MAR06793 need the owner's "adopt"; under (b) the two tripeptide reactions too.

### No. 11. unlabelled (beta-alanine)

- **Recommended:** Yes, beta-alanine belongs on the transmitter list (NEVER_CURRENCY_NAMES) by the test taurine passed. It changes nothing step (3) reads (only MAR00087, already R110).
- **Why:** One review (Tiedje 2010, abstract) for action at inhibitory receptors and UniProt Q9H598, by similarity, for vesicular carriage by VGAT; no second source for the receptor action was read.
- **Confidence:** moderate
- **Moot or conditional:** Not touched by Nos. 1 to 4. No effect on the rebuild.
- **Needs from you beyond confirming:** Adding a name to NEVER_CURRENCY_NAMES is a code change a registered description may depend on; the session checks configs/registered_rules.json first (engineering once the owner says yes).

### No. 12. U1

- **Recommended:** Both halves: "upstream's form" means v2.1.1 as tagged; and for a reaction the owner is ruling one by one, pull request 1177's form may be read and put beside it as a further option that stands on its own sources.
- **Why:** Row 9.151's step (1), which is row prose, fixes the pin to a published release; where upstream has since withdrawn v2.1.1's form the owner should see that before ruling. 1177's own body says thirteen of its changes have weak support, so it is an option and never an authority.
- **Confidence:** high
- **Moot or conditional:** "3 accept suggestions" with "Yes, option (i)" settles MAR11311 without U1. Before the rebuild U1 reaches only MAR07634, MAR05429 (No. 20), MAR00035 (No. 35) and three further duplicates. Confidence is high on the first half, moderate on the second.
- **Needs from you beyond confirming:** This pass read twelve reaction entries at 6d540fec before the owner answered U1; the session should point the owner to that disclosure. If the owner answers "do not read 1177", No. 14's second-choice plain form and No. 20's MAR05429 route fall away; no first recommendation changes.

### No. 13. R1-R7

- **Recommended:** Keep removed, each of MAR00058, MAR00065, MAR00334, MAR01442, MAR01555, MAR01314 and MAR01396 (option (i)).
- **Why:** Each is a lumped vesicular-release form that the build deletes anyway and whose twin carries the step.
- **Confidence:** high
- **Moot or conditional:** Not moot: group 1, which "1 group 1 and the changed reactions only" keeps before the rebuild.
- **Needs from you beyond confirming:** Nothing. F1's test fixture (MAR00334 is gone in v2.1.1) is the session's engineering.

### No. 14. R8

- **Recommended:** MAR00052 (group 2): keep removed (option (i)). MAR07634: restore corrected as an exchange without ATP, 5-HTP[e] + leucine[c] <=> 5-HTP[c] + leucine[e], on MAR06859's pattern, no gene for now. Second choice: the plain 5-HTP[c] <=> 5-HTP[e] (1177's form, leans on U1). Failing both, (iii-a) delete. Not (iii-b), not (ii).
- **Why:** 5-HTP is not a vesicular substrate. Three abstracts show it on the sodium-independent L-type carrier (Gomes 1999, rat brain-capillary cells; Neels 2008, human BON cells; Yamamoto and Newsholme 2000, rat striatal nerve endings); none names a gene or measures exchange. Two primary papers (Meier 2002, Simmons-Willis 2002) show LAT1 and LAT2 are obligatory exchangers, neither on 5-HTP.
- **Confidence:** moderate
- **Moot or conditional:** Not moot, on finding F1 and not on No. 1: v2.1.1's gene-less MAR07634 survives the shortcut deletion, so a rebuild with nothing decided gives (iii-b). The exchange form does not depend on U1; the plain form does. Confidence is high that MAR00052 stays removed and the ATP-driven form is wrong, moderate on the carrier, low to moderate on partner, direction and gene.
- **Needs from you beyond confirming:** (1) Choose between the exchange form, the plain form and deletion. (2) Whether leucine as partner and a reversible arrow are acceptable. (3) Whether a reaction without a gene, present in every cell until the gene is added, is acceptable. (4) A corrections row is needed (not drafted). (5) Owed later: a source naming the gene, and the full texts of the three substrate papers. Deletion would now turn on the unnamed gene, abstracts-only reading or the unmeasured partner, not on a count of sources.

### No. 15. R9

- **Recommended:** Option (i): 3 Na+ : 2 Cl- : 1 GABA on MAR09886; MAR09604 stays removed; inward only.
- **Why:** One human measurement (Rasola 1995, abstract) gives 3:2:1; the dog study (Matskevitch 1999) allows 3:1:1 or 3:2:1 and reports only partial chloride dependence; Reactome agrees but cites the same two papers.
- **Confidence:** moderate
- **Moot or conditional:** Not moot (MAR09604 is group 1, MAR09886 a changed reaction). If No. 17 keeps the Reactome reaction instead, MAR09886 is deleted in the build and Reactome already states this ratio. U1 does not bear: develop keeps 3:2.
- **Needs from you beyond confirming:** (1) One-way needs a corrections row on MAR09886 (not drafted). (2) Outside the question: SLC6A12 is flagged brain-expressed on the held v2.0.1 base graph (history), though in the mouse the protein is on the meninges; the human localisation is not shown by any source read.

### No. 16. R10

- **Recommended:** Option (i): 3 Na+ : 2 Cl- : 1 betaine on MAR09873; MAR09603 stays removed; inward only.
- **Why:** No source disagrees for betaine, but there is no human measurement, the two-chloride line is by similarity, and the dog measurement leaves 3:1 and 3:2 both open.
- **Confidence:** moderate
- **Moot or conditional:** As No. 15: not moot; superseded in form if No. 17 keeps the Reactome reaction. Confidence a little below No. 15's.
- **Needs from you beyond confirming:** The one-way corrections row for MAR09873, as for MAR09886.

### No. 17. R9, R10 (addition)

- **Recommended:** One statement of the step: keep the Human-GEM pair (MAR09886, MAR09873) and leave Reactome reaction 352029 out. The same double statement exists for GAT1-3 and is reported, not answered.
- **Why:** The importer makes Reactome's ligand set its own node (RCTE_352007), not the GABA or betaine nodes, so only the Human-GEM pair puts the two substrates on the step.
- **Confidence:** moderate
- **Moot or conditional:** Conditional on the rebuild's graph (a reading of code, not of a built graph). The owner may rule it in principle now and let the session report which node the build holds.
- **Needs from you beyond confirming:** (1) Reactome's licence page is still unverified; the address to open is https://reactome.org/license. (2) Whether the GAT1-3 double statement becomes its own question. (3) Leaving one Reactome reaction out of the import is new engineering.

### No. 18. R11-R14

- **Recommended:** Keep removed, each of MAR00094, MAR07667, MAR01636 and MAR08930 (option (i)).
- **Why:** SMVT is sodium-coupled and not ATP-coupled; the removed forms duplicate the twin.
- **Confidence:** high
- **Moot or conditional:** Not moot (group 1). 1177 merges a further pantothenate duplicate in the same direction; not needed for the answer.
- **Needs from you beyond confirming:** Nothing.

### No. 19. R15

- **Recommended:** Keep removed, MAR06989 (option (i)); the twin stands at 2 Na+.
- **Why:** The twin carries the step at the sourced stoichiometry.
- **Confidence:** high
- **Moot or conditional:** Not moot (group 1). Untouched by Nos. 2 to 4 and by U1.
- **Needs from you beyond confirming:** Nothing.

### No. 20. R16

- **Recommended:** MAR01444 keep removed (option (i)); (iii) optional later through MAR05429's gene rule (1177's form). MAR08892: adopt, proton exported. Not (ii).
- **Why:** ATP12A's sodium mode has one source for (Grishin 1998) and one against (Adams 2001), and ATP12A is not a brain protein by UniProt's tissue line and the held v2.0.1 base graph (history).
- **Confidence:** moderate
- **Moot or conditional:** Not moot (group 1, and MAR08892 a changed reaction). The MAR05429 route depends on U1. Confidence is high for MAR08892, moderate on (i) over (iii).
- **Needs from you beyond confirming:** (1) Whether (iii) is wanted at all. (2) For the session: ATP4A is flagged brain-expressed on the held base graph while its partner ATP4B is not; worth a look on the rebuild's graph.

### No. 21. R17

- **Recommended:** Keep removed, MAR07629 (option (i)).
- **Why:** PMCA moves 1 Ca2+ per ATP on two sources; MAR00119 carries it.
- **Confidence:** high
- **Moot or conditional:** Not moot (group 1). Consistent with "4 confirm" and "3 accept suggestions".
- **Needs from you beyond confirming:** Nothing. F2 (the five (gene, MAR07629) pairs of HUMAN_GEM_CATALYSIS_REMOVED go when the pin moves) is the session's engineering.

### No. 22. R18

- **Recommended:** Keep removed, MAR09941 (option (i)).
- **Why:** It is an exact gene-less duplicate of MAR08796 (GLYAT); having no gene, it would have stayed in every cell regardless of expression.
- **Confidence:** high
- **Moot or conditional:** Not moot (group 1; glycine is on the list). Untouched by Nos. 2 to 4.
- **Needs from you beyond confirming:** Nothing.

### No. 23. R19

- **Recommended:** Keep removed, MAR12264, and accept the rule "SLC10A1 or SLC10A2" on MAR10119 (option (i)).
- **Why:** One reaction with the joined rule states the same transport once.
- **Confidence:** high
- **Moot or conditional:** Not moot (group 1, with MAR10119 a changed reaction). Untouched by Nos. 2 to 4.
- **Needs from you beyond confirming:** Nothing. Whether either gene carries unconjugated hyocholic acid in particular is not shown by anything read; that is not what is asked.

## Sheet Nos. 24 to 36 (transmitter and calcium record: the calcium-store steps and the changed reactions)

**Checking:** 2 independent checks on Fable; the last found it sound, nothing blocking.  
**Full answers:** `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/fable_answers_1208/C_item21_M_C.md`  
**Last check:** `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/fable_answers_1208/C_item21_M_C.verify_round2.md`

### No. 24. M1

- **Recommended:** The proposed SERCA merged node with the luminal proton countertransport: 2 Ca2+[c] + ATP[c] + H2O[c] + 2 H+[r] -> 2 Ca2+[r] + ADP[c] + Pi[c] + 3 H+[c], one-way, genes ATP2A1, ATP2A2, ATP2A3, Reactome's five regulators kept, luminal calcium on the 9.75 ER store pool.
- **Why:** SERCA is a calcium-proton exchanger; one H+ per Ca2+ was measured (Yu 1993, abstract, on ATP2A1), so the form with the protons is the one closer to physiology and differs only in currency edges.
- **Confidence:** moderate
- **Moot or conditional:** Not moot. Rests on the owner's 8 December words on the shared steps being confirmed as read (No. 78). Row 9.151 on origin/main (cb96c447) now records that the rebuild waits for the owner's rulings on M1 to M4.
- **Needs from you beyond confirming:** Nothing to decide beyond the ruling. Engineering finding F3 (v2.1.1's Ca2+[r] must map to the 9.75 store pool) matters to the build. The unsourced phrase 'ATP2A2, the pump of neurons' was replaced by Sepulveda 2009 and Baba-Aissa 1998 (one laboratory).

### No. 25. M2

- **Recommended:** Option (a), the Golgi-lumen calcium as a currency sink as on main, if the Golgi pair (No. 72) is ruled (ii) or (iii) or is not yet ruled; option (b), the new Golgi pool, if No. 72 is ruled (i). Keep 1 Ca2+ per ATP, noted as structural and not measured.
- **Why:** A neuron has an SPCA1-filled store (Sepulveda 2009), but a pool with one edge in and none out behaves exactly as the sink; no release from the Golgi is shown in a neuron.
- **Confidence:** high
- **Moot or conditional:** Conditional on No. 72 and on No. 78. Row 9.151 on origin/main records that the rebuild waits for the rulings on M1 to M4.
- **Needs from you beyond confirming:** The Golgi ruling itself (No. 72, with Nos. 73 to 77). The 'sink with one edge' words are now attributed to the code comment (reactome_import.py line 189), not to row 9.75. Confidence is high for the conditional answer and moderate for the ratio.

### No. 26. M3

- **Recommended:** Option A: two release nodes by channel family, each merged with Human-GEM's genes for its family (RCT_169683 with ITPR1-3, RCT_2855020 with RYR1-3); MAR20215 not imported as a third node.
- **Why:** The two families are opened by different signals and are enriched in different populations and parts of a neuron (while overlapping in many, Sharp 1993), and in CA1 neurons draw on functionally distinct stores (Chen-Engerer 2019); one node would let IP3 gate ryanodine receptors.
- **Confidence:** high
- **Moot or conditional:** Not moot. Rests on No. 78. Choosing A removes M4's option T2. Row 9.151 on origin/main records that the rebuild waits for the rulings on M1 to M4.
- **Needs from you beyond confirming:** One observation, not proposed: Chen-Engerer 2019's two stores (with Abdul-Ghani 1996's 'distinct pool' beside it, and Sharp 1993's 'may interact to varying degrees' against generalising) sit against the single 9.75 ER pool; whether to look at it is the owner's.

### No. 27. M4

- **Recommended:** T1 by a narrow margin over T3: a node of its own, 'ER calcium leak through TMCO1', Ca2+[ER store] -> Ca2+[c], gene TMCO1, no IP3 edge and no cytosolic-calcium gating edge, with the mechanism dispute (channel, Wang 2016; indirect through the translocon role, McGilvray 2020) written in its note in both sides' words. T2 is wrong under either M3 option.
- **Why:** Two laboratories agree that lowering TMCO1 fills the store (Wang 2016; Bong 2024, whose full sentence shows peak unchanged but area under curve raised); the dispute is over mechanism, where one direct liposome experiment stands against an inference by McGilvray 2020 that measured no calcium, and T1 gives the right sign under either.
- **Confidence:** low
- **Moot or conditional:** Not moot. T2 is possible only under M3's option B. Rests on No. 78. Row 9.151 on origin/main records that the rebuild waits for the rulings on M1 to M4.
- **Needs from you beyond confirming:** Yes, two things. (1) The choice between T1 and T3 is closer than a confirmation: if a reaction node must state a mechanism an independent laboratory supports, the answer is T3 (McGilvray 2020: the calcium defects 'likely result from biogenesis defects in hundreds of different multi-pass proteins'; UniProt: 'lower levels in brain'; no neuronal measurement). (2) Wang et al. 2016 full text for the owner to open: https://doi.org/10.1016/j.cell.2016.04.051 (publisher refused the reader by robots). Confidence is low to moderate for T1 over T3, high that T2 is wrong.

### No. 28. C1

- **Recommended:** (i) adopt v2.1.1: 4-aminobutyrate[c] <=> 4-aminobutyrate[n], reversible; no corrections row.
- **Why:** The nuclear pore is a sieve open to small solutes by two independent papers (Timney 2016 in yeast; Paine, Moore and Horowitz 1975 in amphibian oocytes, pore radius about 45 angstrom); the one-way form is a drain with no return.
- **Confidence:** high
- **Moot or conditional:** Not moot. A changed reaction, so the rebuild waits for its ruling under the owner's answer to No. 1.
- **Needs from you beyond confirming:** Nothing. No source read measures GABA in a nucleus.

### No. 29. C2-C5

- **Recommended:** (i) for each of the four, decided one by one: adopt v2.1.1's one-way spontaneous condensation amine + formaldehyde -> product + H2O (MAR04554 serotonin, MAR06742 noradrenaline, MAR06744 adrenaline, MAR06807 dopamine); no corrections row.
- **Why:** Every source read describes the ring closing from the amine and none the reverse; the reversible form would let the graph make a transmitter from its condensation product.
- **Confidence:** high
- **Moot or conditional:** Not moot. All four are changed reactions, so the rebuild waits for the rulings under No. 1.
- **Needs from you beyond confirming:** Nothing. C2 (serotonin) is moderate to high: its second source is fixation chemistry, and the living case rests on Musshoff 1996 alone.

### No. 30. C6

- **Recommended:** (i) adopt PXMP2 as catalyst of glycine[c] <=> glycine[x] on MAR03848, with a note that PXMP2 is one route of at least two; this reaction only.
- **Why:** PXMP2 is the one identified peroxisomal pore and its loss restricts permeability in part (Rokka 2009); the channel is one laboratory's measurement, and the independent papers found (Charton 2019 review; Singh 2020 on the yeast homologue, which points to a second role) add no second measurement.
- **Confidence:** moderate
- **Moot or conditional:** Not moot; a changed reaction under No. 1. Tied to question C6b (sheet No. 71, whether a peroxisomal pore counts under decision 9.112), which was not put to this pass.
- **Needs from you beyond confirming:** Upstream added the same gene to 40 reversible peroxisomal transports; only MAR03848 is in the sheet, and this answer is not a ruling on the other 39. Whether they are put to the owner is the owner's to say.

### No. 31. C7

- **Recommended:** (i) adopt the protein-bound product '[protein]-N6-(S-aminomethyldihydrolipoyl)lysine' on MAR08433, with MAR08434 changing with it.
- **Why:** The aminomethyl group stays on the H protein's lipoyl arm; two independent sources (UniProt P23378; Kikuchi 2008) and nothing for the free form.
- **Confidence:** high
- **Moot or conditional:** Not moot; a changed reaction under No. 1.
- **Needs from you beyond confirming:** Nothing.

### No. 32. C8

- **Recommended:** (i) adopt v2.1.1: 4-methylthio-2-oxobutanoic acid[c] + glutamine[c] -> 2-oxoglutaramate[c] + methionine[c], gene KYAT1; the reaction no longer makes glutamate.
- **Why:** A transaminase takes glutamine's alpha-amino group and leaves the amide, so the product is 2-oxoglutaramate (UniProt Q16773 for the product; Cooper 2004 and 2022, one laboratory, for the methionine keto acid as substrate).
- **Confidence:** high
- **Moot or conditional:** Not moot; a changed reaction under No. 1, and the one that takes a transmitter edge away.
- **Needs from you beyond confirming:** One observation, not a recommendation: Cooper 2022 names KYAT3 as a second glutamine transaminase for this keto acid; UniProt Q6YP21 lists glutamine only on a line inferred from another entry (evidence tag ECO:0000250) and with glyoxylate as acceptor. A gene-rule row would need a second source first.

### No. 33. C9, C10

- **Recommended:** C9 (MAR10107): (i) adopt, nothing to restore (only a participant's id moved). C10 (MAR12993): (i) adopt the form with 2 H2O[r] on the left.
- **Why:** C9 is the same reaction by name, bounds and gene rule; C10 is two hydrolyses (glutamate, then glycine removed; Hanna and Anders 2019), so two waters.
- **Confidence:** high
- **Moot or conditional:** Not moot in form: both are changed reactions under No. 1, though C9 changes nothing.
- **Needs from you beyond confirming:** Nothing to decide. Observation only: MAR12993 is written in the ER with no gene in both releases, which this answer did not check.

### No. 34. C11

- **Recommended:** (i) adopt 1 iodide per chloride on MAR08671: chloride[e] + iodide[c] -> chloride[c] + iodide[e], SLC26A4.
- **Why:** Two independent sources give 1:1 and electroneutral exchange: Shcheynikov 2008 (measurement) and UniProt O43511, whose sentence cites four other papers and not that one; nothing read gives 2:1.
- **Confidence:** high
- **Moot or conditional:** Not moot; a changed reaction under No. 1.
- **Needs from you beyond confirming:** Nothing.

### No. 35. C12

- **Recommended:** (i) adopt for each of the five (MAR00035, MAR07029, MAR07092, MAR07093, MAR07097): 'hydrochloride' becomes chloride and a proton, genes unchanged.
- **Why:** Each follows from the chloride ruling already recorded in row 9.151 (the owner, 5 December 2026: "I accept fix A for chloride"), and hydrogen chloride in water is chloride and a proton.
- **Confidence:** high
- **Moot or conditional:** Close to moot: the 5 December ruling covers the five. MAR00035 is conditional on question U1 (sheet No. 12): upstream's unreleased pull request 1177 changes it again, and it is looked at again if U1 brings that in.
- **Needs from you beyond confirming:** Nothing beyond U1.

### No. 36. C13, C14

- **Recommended:** (i) for each: adopt MAR20209 and MAR20210 as upstream gives them, 3 Na+[e] + 2-hydroxyglutarate[e] -> 3 Na+[c] + 2-hydroxyglutarate[c] for the (S) and the (R) form, SLC13A3, with a note on each that the substrate rests on one laboratory.
- **Why:** One laboratory measured both forms on human NaDC3 (Hagos 2008, Brauburger 2011); the 3 Na+ is measured by one other laboratory for succinate and N-acetylaspartate (Wang 2000, Huang 2000), which are the basis of UniProt's 'probable' line and not a source beside it; UniProt also writes glutarate at 3 Na+.
- **Confidence:** moderate
- **Moot or conditional:** Not moot. These are added reactions, which the words of No. 1 do not name. Row 9.151 on origin/main names M1 to M4 as waited for and not C13 or C14, while its status cell's range '(sheet Nos. 10 to 36)' includes this question. Adopting is what the build does with no row.
- **Needs from you beyond confirming:** Yes: whether the rebuild waits for a ruling on these two added reactions, read with the recorded words of row 9.151 (quoted at the head of the answers file). The answers do not decide it.

## Sheet No. 2 and Nos. 58 to 65 (cyclase record)

**Checking:** 2 independent checks on Fable; the last found it sound, nothing blocking.  
**Full answers:** `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/fable_answers_1208/D_cyclase.md`  
**Last check:** `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/fable_answers_1208/D_cyclase.verify_round2.md`

**Refusals met:** karger.com (article page of Olianas et al. 2013, reached from https://doi.org/10.1159/000335208): HTTP 403 at 17:10 UTC on 8 December 2026; respected, no other route to that page tried; the paper is held by its abstract

### No. 2. Cyclase record: question 8 (what the v5 rebuild waits for)

- **Recommended:** The v5 rebuild does not wait for the rulings on this record; edges not ruled when it starts take the next build. Rider: any of Nos. 58, 60, 61, 64 confirmed before the 9.97 branch lands may ride with it, but only where the branch takes the change without new code, which is not established and is for whoever lands the branch to confirm. Timing is the owner's to confirm.
- **Why:** No recommended answer puts a wrong sign into v5; up to five edges would be missing (as in every graph so far) and two statuses out of date. The earlier claim that the rider 'costs the rebuild nothing' is withdrawn: the branch's re-sign table adds no edge and its curated-edge table has no conditional-stimulation relation.
- **Confidence:** moderate
- **Moot or conditional:** Not moot. The owner's answer to No. 2 asked for this answer and did not rule the timing; row 9.97 on origin/main (a317d31f) now records that.
- **Needs from you beyond confirming:** The timing itself, and whether the rider is wanted.

### No. 58. Cyclase record: question 1 (GNB5 into ADCY5)

- **Recommended:** Option (v): keep GNB5 into ADCY5 `inhibits`, re-sourced to Xie et al. 2012, out of the G beta gamma class, one-laboratory status with Posner et al. 1999's negative for RGS6/β5 and RGS7/β5 on type V recorded on the row; add RGS9 into ADCY5 `inhibits`. Fallback (iii) if the owner wants no new edge on one laboratory's paper.
- **Why:** Native knockout and purified RGS9-2/Gβ5 both show inhibition, and the contact with AC5 is RGS9-2's. Added in the fix round: a second laboratory found no effect of two sibling Gβ5 complexes on type V (agreeing with Xie on RGS7, disagreeing on RGS6), which weakens (iii) and speaks for naming RGS9.
- **Confidence:** moderate
- **Moot or conditional:** Not moot; does not hold the rebuild under the recommended answer to No. 2.
- **Needs from you beyond confirming:** Whether a curated edge may be added on one laboratory's paper ((v) or (iii)), and whether the GNB5 row's status carries Posner's negative as a recorded disagreement.

### No. 59. Cyclase record: question 2 (GNB1 and GNG2 into ADCY3)

- **Recommended:** Option (b): hold the two rows out of v5 until the 1991 test of type III is read (Sunahara et al. 1996 Table 2 first, then Tang and Gilman 1991); if neither gives the conditions, (c).
- **Why:** Diel 2006 inhibited a calmodulin- and forskolin-driven enzyme with no Gαs; Tang and Gilman's abstract puts all its outcomes under Gαs, the physiological activator, so the unread test bears on the relation itself. Corrected: the unsourced 'bulb also holds type I' is removed, three transfected 'not affected' statements are added as uncounted weak evidence, and a full-text search for a later description of the 1991 test is named as still owed.
- **Confidence:** moderate
- **Moot or conditional:** Not moot; not in v5 under (b). Conditional on No. 63, and on No. 65 for the subunit named from Diel's full text.
- **Needs from you beyond confirming:** Two copies: Science 254:1500-3 (Tang and Gilman 1991) and the pinned PDF of Sunahara et al. 1996 on a readable disk; or a choice now between (a) with a conditional status and (d).

### No. 60. Cyclase record: question 3 (GNB1 and GNG2 into ADCY8)

- **Recommended:** Accept, `inhibits`, with the status carrying: purified enzyme with no native-tissue test found; Mn2+ in the reaction mixture and no other stimulus stated in the text for the Gβγ curve; IC50 0.4 μM; second source transfected.
- **Why:** Khanppnavar et al. 2024 shows inhibition by Gβ1γ2 on purified AC8 (CC BY 4.0, re-read in the saved full text), and Steiner et al. 2006 names the same dimer in transfected cells, where Gβ5γ2 had no effect.
- **Confidence:** moderate
- **Moot or conditional:** Not moot; conditional on No. 63 (whether a purified-enzyme assay counts as sourced).
- **Needs from you beyond confirming:** Nothing beyond accept or refuse, and No. 63.

### No. 61. Cyclase record: question 4 (ADCY4)

- **Recommended:** Option (c): GNB1 and GNG2 into ADCY4 as the conditional stimulation, status saying the effect is sourced and the genes are chosen by analogy. If the owner keeps the session default 'genes only where a source names them', the answer is (a).
- **Why:** The effect is sourced cell-free by three groups. The one native study (Olianas et al. 2013) is held by its abstract: its knockdown shows AC4 carries the M1 potentiation, while βγ's part is stated with the method unread, the same standing as Jiang 2013 in No. 62. The use of the uniform-method rule for the gene choice is now marked as this pass's extension by analogy.
- **Confidence:** low
- **Moot or conditional:** Not moot; conditional in part on No. 63.
- **Needs from you beyond confirming:** Whether a gene may be chosen by analogy at all; the session default is not an owner ruling.

### No. 62. Cyclase record: question 5 (ADCY7)

- **Recommended:** Option (c): wait for the full text of Jiang et al. 2013; until it is read there is no edge, which for v5 is the same as (a).
- **Why:** Gβγ on AC7 rests on transfected cells plus one abstract whose method is unread, and the same laboratory's own experiment found Gα13, not βγ. Corrected: the PubMed connector's failure for PMC3583495 is a limit of that route, not transient; only Europe PMC's failure is transient.
- **Confidence:** high
- **Moot or conditional:** Not moot, but it cannot hold the rebuild in practice since it waits on a read.
- **Needs from you beyond confirming:** Opening PMC3583495 (doi 10.1124/mol.112.082446) is now the likelier route; the passage needed is how 'regulation of cAMP by Gβγ' was established.

### No. 63. Cyclase record: question 6 (does 'sourced' include a cell-free reconstitution on membranes?)

- **Recommended:** First option, with the tier written on each row: for a direct Gβγ-to-cyclase edge a cell-free positive with purified, named protein counts as sourced, a purified-enzyme assay included; transfected intact cells alone do not; the 2 November ruling stays on negatives.
- **Why:** A direct protein-on-enzyme claim is exactly what a cell-free test with purified components tests, unlike a receptor coupling. Corrected: the 7 December ruling's ground is quoted from row 9.97 (Dessauer 2017 p. 112), and the Sf9/Gβ1γ2 detail is marked as coming from the Consensus reading of Gao 2007.
- **Confidence:** moderate
- **Moot or conditional:** Not moot; it decides whether Nos. 60 and 61 can ride with the rebuild.
- **Needs from you beyond confirming:** The reading itself: these are the owner's own words being read, so nothing is recorded until the owner confirms.

### No. 64. Cyclase record: question 7 (GNB5 into ADCY1)

- **Recommended:** Keep the edge and its sign (`inhibits`), take it out of the G beta gamma class, status 'contradicted' with a low prior; not re-sourced, not changed to conditional stimulation, not removed. 'Unresolved' is the closest alternative; 'unsourced' and 'weakly sourced' are set out.
- **Why:** Posner et al. 1999 states no effect of purified RGS6/β5 and RGS7/β5 on type I, and the one positive is a cotransfected Gβ5γ2 dimer no source reports in neurons. Corrected: the owner's transfected-cells lean was given for ADCY3/4/7/8 and is no longer applied here as their standard; Stewart 2014's hedge is restored.
- **Confidence:** moderate
- **Moot or conditional:** Not moot; a status change only, so it cannot make v5 wrong either way.
- **Needs from you beyond confirming:** Which status the kept edge takes, or removal as an explicit exception to the 2 November ruling; and whether the transfected-cells lean reaches edges outside the four cyclases it was given for.

### No. 65. Cyclase record: question 9 (the Consensus connector's full-text tool)

- **Recommended:** Option (b), plus: a Consensus quotation is marked and checked against a second rendering. (b) has two readings: by the copy's origin (a known third host) or by the article's licence (Consensus itself counts as another host where the version of record is openly licensed and the session has verified the licence). Lean, low confidence: the licence reading. Under (b) the outcome for Diel 2006, Gao 2007 and Zimmermann and Taussig 1996 is undetermined until the owner says which reading.
- **Why:** Crossref lists the five J Biol Chem papers CC BY 4.0 (version of record) and OpenAlex agrees, while Europe PMC and PubMed do not show it and the journal's page is closed to the reader, so the licence is verified on Crossref's record only. The earlier 'None known' and 'withdrawn' were wrong, and 'needs no new exception' holds for the origin reading only.
- **Confidence:** low
- **Moot or conditional:** Not moot and not conditional on Nos. 1 to 4; nothing in v5 turns on it.
- **Needs from you beyond confirming:** The rule ((a), (b) or (c)); if (b), which reading; if the licence reading, whether Crossref's field counts as the licence verified. The three PDFs are needed only under the origin reading or (c). A CLAUDE.md line under (a) or the licence reading.
