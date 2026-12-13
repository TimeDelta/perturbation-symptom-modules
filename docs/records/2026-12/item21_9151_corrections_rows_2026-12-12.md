# Three corrections rows owed by row 9.151 before the rebuild: MAR07634, MAR09886, MAR09873 (pass R9151-ROWS)

**Written 12 December 2026 on Fable 5.2 (`claude-fable-5-2`).** A research pass. It proposes three rows for
`configs/human_gem_corrections.csv` as that table stands on the held branch `humangem-v211-ready` (commit `68ef14da`),
and the text of row 9.151's status cell once they are built. **Nothing here is ruled, built, committed or applied.** The
rows go to the session to build and the questions in section 9 go to the owner.

- The rows: `item21_9151_corrections_rows_2026-12-12_rows.csv`, beside this file, in exactly the table's nine columns.
- The progress log: `item21_9151_corrections_rows_2026-12-12.progress.md`, beside this file.
- **Changed after the checks, 12 December 2026** (on Fable 5.2): the two blocking findings of
  `item21_9151_corrections_rows_2026-12-12.check.md` were applied to this file and to the source and note cells of
  rows 2 and 3. Section 13 lists what changed; the log is `item21_9151_corrections_rows_2026-12-12.fix.progress.md`.
  No equation changed.
- Pages saved by this pass (not in git):
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/R9151-ROWS_pages/`.
- The dry-run scripts and the exported branch module (not in git):
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/R9151_dryrun/`.

**What fixed the content.** Fable's answers to sheet Nos. 14, 15 and 16
(`answers_item21_sheet_10_to_23_2026-12-08.md`, with its three check rounds), which the owner accepted on 8 December
2026. The owner's words as row 9.151 quotes them: "accept all recommendations except 61. no choosing genes by analogy.
use option (a) instead". This pass re-read each source the rows rest on, wrote the rows in the form the branch's reader
takes, and tried them on the pinned files.

**Which model the identifiers and measurements are from.** Human-GEM v2.1.1, the files whose SHA-256 equal
`PINNED_HUMAN_GEM_SHA256` on the branch, read at `data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/` (the
main checkout's `data/raw/Human-GEM/model/` is not that release: its yml has another hash). The dry run of section 5 is
a property of those model files and of the branch's reader, taken on 12 December 2026. **No graph was built**, on
v2.1.1 or otherwise; nothing below is a statement about a built graph.

**Summary.**

| row | reaction | what the row does | kind |
|---|---|---|---|
| 1 | MAR07634 | `3 5-HTP[c] + 2 ATP[c] + 2 H2O[c] -> 3 5-HTP[e] + 2 ADP[c] + 2 H+[c] + 2 Pi[c]` becomes `5-HTP[e] + leucine[c] <=> 5-HTP[c] + leucine[e]`; no gene (the pinned rule is already empty) | `reaction_equation` |
| 2 | MAR09886 | GABA by BGT1, `3 Na+ : 2 Cl- : 1`, reversible becomes one-way inward; ratio and gene rule as pinned | `reaction_equation` |
| 3 | MAR09873 | betaine by BGT1, `3 Na+ : 2 Cl- : 1`, reversible becomes one-way inward; ratio and gene rule as pinned | `reaction_equation` |

All three apply to the pinned files through the branch's reader, in the SBML text and in the cobra model, and change no
other reaction (section 5). One thing found in re-reading goes to the owner as new: a review that names SLC6A12 among
transporters argued to carry one chloride, not two (section 6.1). It does not change what rows 2 and 3 do, which is the
direction only, and it is recorded on the rows as a disagreement, not settled. A second thing, found by the check of
substance and added here, also goes to the owner as new: the pinned model states the same carrier a second time at
another ratio, in MAR08889 (betaine) and MAR04691 (GABA), and no row here touches either (section 4.1; section 9,
question 5). So rows 2 and 3 set the direction of two reactions; they do not by themselves leave SLC6A12 at one ratio.

## 1. What the table accepts (read on the branch, read-only)

`git show humangem-v211-ready:mechanistic_pathway_learning/graph/human_gem_corrections.py` (docstring,
`parse_corrections`, `_correct_sbml_reaction`, `_correct_cobra_reaction`) and the table's 54 rows.

- Columns, in order: `kind,row_id,column,pinned_value,corrected_value,source_1,source_2,ruling,note`.
- A reaction's participants and direction are corrected by one `reaction_equation` row: `row_id` the reaction id,
  `column` "equation", both values written in species ids as the yml writes them, `<=>` for reversible and `->` for one
  way. The pinned value is compared with the held reaction as participants, coefficients and direction, and a row whose
  pinned value the file does not hold is refused.
- **There is no kind for bounds.** A direction is set through the arrow: `->` sets the lower flux bound to 0
  (`cobra_0_bound` in the SBML, `lower_bound = 0.0` in cobra) and `<=>` sets it to the default lower bound; the upper
  bound and the gene association are kept. So a row whose two equations differ only in the arrow is the way to make a
  reaction one-way, and "inward" is written by putting the extracellular species on the left.
- A gene rule is corrected by a `reaction_gene_rule` row, and a row whose corrected value equals the pinned one is
  refused ("the corrected value equals the pinned one"). **MAR07634's pinned rule is already empty**, so "no gene"
  needs no row and could not take one.
- A reaction takes either `reaction_species` rows or one `reaction_equation` row, not both. None of the three reactions
  has a row in the table now, and no code on the branch names MAR07634, MAR09886, MAR09873, MAR06859, MAR00052, MAR09604
  or MAR09603 (`git grep` over `*.py`, `*.csv`, `*.json`).

## 2. The three reactions as the pinned v2.1.1 model holds them

Read from `Human-GEM.yml` (sha256 `daee00ca...a904`) and `metabolites.tsv` (sha256 `0b7509a3...2a96`).

| reaction | name in the model | equation in species ids | bounds | gene rule | rxnFrom |
|---|---|---|---|---|---|
| MAR07634 | transport of 5-hydroxy-L-tryptophan (cytosol to extracellular) | `3 MAM01107c + 2 MAM01371c + 2 MAM02040c -> 3 MAM01107e + 2 MAM01285c + 2 MAM02039c + 2 MAM02751c` | 0, 1000 | none | HMRdatabase |
| MAR09886 | GABA Transport by Bgt | `MAM00970e + 2 MAM01442e + 3 MAM02519e <=> MAM00970c + 2 MAM01442c + 3 MAM02519c` | -1000, 1000 | ENSG00000111181 (SLC6A12) | Recon3D |
| MAR09873 | Betaine Transport by Bgt | `MAM01393e + 2 MAM01442e + 3 MAM02519e <=> MAM01393c + 2 MAM01442c + 3 MAM02519c` | -1000, 1000 | ENSG00000111181 (SLC6A12) | Recon3D |
| MAR06859 (the pattern for row 1; not changed) | solute carrier (L-dopa) | `MAM02354e + MAM02360c -> MAM02354c + MAM02360e` | 0, 1000 | ENSG00000103257 and ENSG00000168003 (SLC7A5 and SLC3A2) | Recon3D |

Species: MAM01107 5-hydroxy-L-tryptophan (BiGG `5htrp`), MAM02360 leucine (`leu__L`), MAM00970 4-aminobutyrate
(`4abut`), MAM01393 betaine, MAM01442 chloride (`cl`), MAM02519 Na+ (`na1`), MAM01371 ATP, MAM01285 ADP, MAM02751 Pi,
MAM02039 H+, MAM02040 H2O; names as the SBML gives them. In v2.1.1 the only reactions holding MAM01107e are MAR07634 and
the boundary exchange MAR09094 (re-read; the answer to No. 14 says the same).

## 3. Row 1: MAR07634 (sheet No. 14)

**The row.** `reaction_equation`, `MAR07634`, `equation`; pinned
`3 MAM01107c + 2 MAM01371c + 2 MAM02040c -> 3 MAM01107e + 2 MAM01285c + 2 MAM02039c + 2 MAM02751c`; corrected
`MAM01107e + MAM02360c <=> MAM01107c + MAM02360e`, that is `5-HTP[e] + leucine[c] <=> 5-HTP[c] + leucine[e]`, written
with the extracellular substrate on the left as MAR06859 is. Reversible, so the reader sets the lower bound to -1000.
No gene row (section 1).

**Sources, each re-read on 12 December 2026, and which copy.** The abstracts were read again from the source through
the PubMed connector (saved: `R9151-ROWS_pages/pubmed_connector_abstracts_8_pmids.json`, sha256 `79bb8396...eda3`); the
8 December pass had not saved them. Every sentence the answer to No. 14 quotes from them is in the abstract as returned
on 12 December. The UniProt rows were re-read from the copies saved on 8 December. According to PubMed:

- *`source_1`, that 5-HTP is carried by the sodium-independent L-type system, two laboratories.*
  Gomes and Soares-da-Silva 1999, PMID 10350540 ([DOI](https://doi.org/10.1016/s0006-8993(99)01387-6)), abstract; rat
  brain-capillary endothelial cells: "Non-linear analysis of the saturation curves for L-DOPA and L-5-HTP revealed in
  RBE 4 cells Km values (in microM) of 72 and 102"; L-DOPA uptake without sodium "was similar to that observed in the
  presence of increasing concentrations of sodium"; the cells "are endowed with the L-type amino acid transporter
  through which L-DOPA and L-5-HTP can be taken up".
  Neels et al. 2008, PMID 18757434 ([DOI](https://doi.org/10.1158/0008-5472.CAN-08-0095)), abstract; the human
  neuroendocrine tumour line BON: "Cellular transport of both tracers was inhibited by amino-2-norbornanecarboxylic
  acid".
  Neither names a gene and neither measures efflux or exchange.
- *`source_2`, that the carrier is an exchanger, two laboratories, neither on 5-HTP.*
  Meier et al. 2002, PMID 11847106 ([DOI](https://doi.org/10.1093/emboj/21.4.580)), abstract: "Quantification of amino
  acid influx and efflux by HPLC demonstrated an obligatory amino acid exchange with 1:1 stoichiometry"; "obligatory
  exchangers with relatively symmetrical substrate selectivities but strongly asymmetrical substrate affinities".
  Simmons-Willis et al. 2002, PMID 12117417 ([DOI](https://doi.org/10.1042/BJ20020841)), abstract; human LAT1 and LAT2
  in oocytes: "Uptake and efflux of [(3)H]methionine and [(14)C]MeHg-L-cysteine were trans -stimulated by leucine and
  phenylalanine, but not by glutamate".
  UniProt Q01650 (SLC7A5, entry version 233; saved copy
  `data/raw/public_pages/fable_queue_2026-12-08/answers_item21_sheet_10_to_23_2026-12-08_pages/pass/uniprot/7c25bffaffd62ca4.txt`,
  hash recomputed): "Functions as an obligatory amino acid antiporter, mediating the exchange of amino acids and amino
  acid-related compounds across the plasma membrane (PubMed:11557028, PubMed:12117417, PubMed:12225859,
  PubMed:11847106, PubMed:17896864)". It cites both papers, so the row gives it as a curated summary and not as a third
  source. Its activity lines are all exchanges and name tryptophan and leucine; 5-hydroxytryptophan is not in the saved
  fields.
  The pinned model's own MAR06859 (section 2) is the form followed.
- *That the ATP-driven export has no support.* UniProt Q05940 and P54219 (the vesicular monoamine transporters; saved
  copy `.../item21_9151_transmitter_calcium_changes_2026-12-08/pages/uniprot/7edc2e0966f4bdda.txt`, hash recomputed):
  the activity lines name serotonin, dopamine, histamine and noradrenaline; 5-hydroxytryptophan is in neither row.

**What the row's note carries.**

1. *The last check's first point: LAT3 is a system L uniporter.* Babu et al. 2003, PMID 12930836
   ([DOI](https://doi.org/10.1074/jbc.M305221200)), abstract, re-read: LAT3-mediated transport "was Na+-independent and
   inhibited by 2-aminobicyclo[2.2.1]heptane-2-carboxylic acid, consistent with the properties of system L", and "The
   transport of l-leucine was electroneutral and mediated by a facilitated diffusion." Its named substrates are
   leucine, isoleucine, valine and phenylalanine. So sodium independence and sensitivity to BCH, which is all that
   `source_1` shows, do not tell an exchanger from a uniporter. The exchange form rests on the inference that the
   carrier in those cells is LAT1; if 5-HTP entered by a uniporter of system L, the plain form would be the right one.
2. *The last check's second point: Yamamoto and Newsholme 2000 may show content, not transport.* PMID 10779700
   ([DOI](https://doi.org/10.1016/s0361-9230(99)00276-2)), abstract, re-read; rat striatal synaptosomes, the treatment
   given to the animal: "a post-fatigue decreased tryptophan uptake (-22%, p < 0.05) and 5-hydroxytryptophan (5-HTP)
   uptake (-29%, p < 0.01) into the synaptosomes", then "a significant decrease in synaptosomal tryptophan and 5-HTP"
   and "These levels were lower". Less 5-HTP held by a serotonergic nerve ending would also follow from less tryptophan
   entering it. The row does not count this paper in `source_1`; the note names it and says why.
3. *No gene.* The pinned rule is empty; no source read names a gene for 5-HTP on this carrier; none is put there by
   analogy with L-dopa or tryptophan (CLAUDE.md, "No gene is chosen by analogy"). Until one is sourced no gene
   perturbation reaches the reaction.
4. *Two choices no source measured for 5-HTP:* leucine as the partner, which is MAR06859's, and the reversible arrow,
   which is the answer's (MAR06859 itself is one-way inward).
5. Upstream's later form (pull request 1177), plain `5-HTP[c] <=> 5-HTP[e]`, is named as not taken.
6. The pinned name is left as it is (section 10, point 3).

## 4. Rows 2 and 3: MAR09886 (GABA, sheet No. 15) and MAR09873 (betaine, sheet No. 16)

**The rows.** Each is a `reaction_equation` row whose corrected value is the pinned equation with `<=>` replaced by
`->`: extracellular substrate, 2 chloride and 3 sodium on the left, the cytosolic species on the right. The reader sets
the lower bound to 0 and keeps the upper bound and the gene rule. **The ratio is not changed by either row:** v2.1.1
already writes 3 Na+ : 2 Cl- : 1 for both, which is the ratio the owner accepted. v2.0.1's 1:1:1 twins MAR09604 and
MAR09603 are among the removals the owner ruled kept removed, and need no row.

The two are decided one by one, as CLAUDE.md asks of related decisions, and their rows say where betaine's case is
thinner.

**Sources, each re-read on 12 December 2026, and which copy.** According to PubMed (abstracts through the connector,
saved as above):

- Rasola et al. 1995, PMID 7589472 ([DOI](https://doi.org/10.1016/0014-5793(95)01052-g)), abstract; the human
  transporter: "Functional studies reveal a Km = 20 microM for GABA transport and a coupling to Na+ and Cl- with a
  stoichiometry 3 Na+:2 Cl-:1 GABA. At 500 microM the GABA transport was inhibited by various compounds with the
  following potency order: quinidine > verapamil > phloretin > betaine." The only coupling ratio read for the human
  protein (GABA transport by the human protein was also studied by Borden 1995 and Ruiz-Tachiquín 2002, below, whose
  abstracts give no ratio). It is of GABA uptake; for betaine it shows only that betaine was the weakest of four
  inhibitors. The full text is unread (no PMC copy).
- Matskevitch et al. 1999, PMID 10358010 ([DOI](https://doi.org/10.1074/jbc.274.24.16709)), abstract; the dog
  transporter in oocytes, another laboratory: "Betaine is an osmolyte accumulated in cells during osmotic cell
  shrinkage"; betaine or GABA "induced an inward current under voltage clamp conditions"; currents and tracer uptake
  "were strictly Na+-dependent but only partially dependent on the presence of Cl-"; "A comparison of 22Na+-, 36Cl--,
  and 14C-labeled GABA and 14C-labeled betaine fluxes and GABA- and betaine-induced currents yielded a coupling ratio of
  Na+/Cl-/organic substrate of 3:1:1 or 3:2:1."
- UniProt P48065 (SLC6A12, entry version 197; saved copy `.../pages/uniprot/7edc2e0966f4bdda.txt`, re-read): GABA
  line "4-aminobutanoate(out) + chloride(out) + 3 Na(+)(out) = 4-aminobutanoate(in) + chloride(in) + 3 Na(+)(in)"
  (RHEA:70731), evidence PubMed:7589472, "PhysiologicalDirection=left-to-right"; betaine line "glycine betaine(out) + 2
  chloride(out) + 3 Na(+)(out) = glycine betaine(in) + 2 chloride(in) + 3 Na(+)(in)" (RHEA:71175), evidence
  "ECO:0000250|UniProtKB:P27799" (by similarity to the dog protein), "PhysiologicalDirection=left-to-right".
- Reactome reaction 352029 (held v98 export `data/raw/_held_copies_2026-12-04/reactome_v98/R-HSA-112316.sbml`, sha256
  `9f6c17cf...b66e`, fetched 4 December 2026, re-read): `reversible="false"`; one "ligands of SLC6A12 (BGT-1)", 2 Cl-
  and 3 Na+ from the extracellular region to the cytosol, catalyst SLC6A12; "Together with each amino acid molecule, 3
  sodium ions and 2 chloride ions are taken up." It cites PubMed 10358010 and 7589472 and nothing else. **Reactome's
  licence is still unverified** (the 8 December records list the routes tried).
- Kempson, Zhou and Danbolt 2014, PMID 24795654 ([DOI](https://doi.org/10.3389/fphys.2014.00159)), a review, full
  text (saved copy `.../pass/pubmed_connector_fulltext_PMC4006062_kempson2014.json`, sha256 `ebce2232...d0da`,
  re-read): BGT1 "mediates cellular uptake of betaine and GABA in a sodium- and chloride-dependent process"; and "At the
  molecular level, the transport mechanism and specific sites that bind and couple betaine transport to the movement of
  Na+ and Cl- ions are not understood." It gives no ratio. On the mouse clone of 1992 named below: "It is important to
  note that the mouse isoform was originally called mouse GAT2 or mGAT2 (López-Corcuera et al., 1992) and that BGT1
  therefore should not be confused with rat/human GAT2 (slc6a13) which does not transport betaine."

**Added after the check (finding B2): measurements with betaine that the first search could not find.** The search of
section 6.1 required "stoichiometry", "coupling ratio" or "charge flux", so it could only return papers that report a
ratio. The check of substance searched without that restriction and named six papers; this pass read their abstracts
through the PubMed connector on 12 December 2026 (saved:
`R9151-ROWS_pages/pubmed_connector_abstracts_6_pmids_betaine_fix.json`, sha256 `b9266447...64d5`). The full texts are
unread. **None of the six abstracts gives a coupling ratio.** According to PubMed:

- López-Corcuera et al. 1992, J Biol Chem 267:17491-3, PMID 1517200 (the PubMed record holds no DOI), abstract; a clone
  from mouse brain that the authors named GAT2, expressed in oocytes, at the Roche Institute of Molecular Biology: the
  clone "is highly homologous to the betaine transporter (BGT1) cloned from canine kidney"; "Expression of GAT2 in
  Xenopus oocytes revealed a Km of 79 microM for GABA uptake"; "GAT2 transports betaine with a Km of about 200 microM".
  That this clone is the mouse BGT1, and not the carrier now called GAT2 (SLC6A13), is Kempson 2014's sentence above;
  the abstract itself says only "highly homologous".
- Forlani et al. 2001, Biochim Biophys Acta 1538:172-80, PMID 11336788
  ([DOI](https://doi.org/10.1016/s0167-4889(00)00144-0)), abstract; the dog transporter in oocytes, at the University of
  Insubria, Varese: "a transport-associated current, seen upon addition of betaine or GABA"; "The transport-associated
  current is strictly dependent on the presence of Na(+)." The abstract does not give the sign of the current.
- Moeckel et al. 1997, Am J Physiol 272:F100-6, PMID 9039055
  ([DOI](https://doi.org/10.1152/ajprenal.1997.272.1.F100)), abstract; tubule suspensions from rat renal medulla, native
  tissue: "The removal of Na+ and Cl- reduced betaine uptake in the outer medullary tubules by 86% and 82%,
  respectively." The carrier is identified there by function and by a 3.0 kb mRNA band, not isolated, and the abstract
  writes "transporter(s)". H. M. Kwon is an author of this paper and of Matskevitch 1999.
- Völkl and Lang 2001, Pflugers Arch 442:136-40, PMID 11374061 ([DOI](https://doi.org/10.1007/s004240000503)),
  abstract (PubMed notes a published correction, Pflugers Arch 442:141, unread); isolated perfused straight proximal
  tubules of the mouse: "The betaine-induced depolarization was virtually abolished in the absence of extracellular Na+
  and blunted in the absence of extracellular Cl-." Its conclusion is that the transport "is similar to the transport
  by BGT in terms of Na+ and Cl- sensitivity but not the apparent affinity for GABA", so the abstract does not show
  that the carrier measured is BGT1. F. Lang is an author of this paper and of Matskevitch 1999. Of BGT-1 the
  introduction says: "Cl- may be transported together with Na+ and organic substrate but it is not an obligatory
  substrate", the authors' summary of earlier work, which belongs with the chloride disagreement below.
- Borden et al. 1995, J Neurochem 64:977-84, PMID 7861179 ([DOI](https://doi.org/10.1046/j.1471-4159.1995.64030977.x)),
  abstract; a second human clone, from brain, "its functional properties have been examined in mammalian cells": "The
  transporter displays high affinity for GABA (IC50 of 30 microM)"; "The osmolyte betaine is approximately 25-fold
  weaker than GABA, displaying an IC50 of approximately 1 mM." For betaine this is inhibition, not transport.
- Ruiz-Tachiquín et al. 2002, J Neurosci Res 69:125-32, PMID 12111824 ([DOI](https://doi.org/10.1002/jnr.10258)),
  abstract; human U373 MG astrocytoma cells: "The uptake of [(3)H]GABA was dependent on both extracellular Na(+) and
  Cl(-) ions"; "[(3)H]GABA uptake was also inhibited by betaine". GABA uptake only; the carrier is identified by its
  pharmacology, RT-PCR and a Western blot.

The authors of Matskevitch 1999 were re-read for this (University of Tübingen; H. M. Kwon, J. S. Handler and F. Lang
among them). López-Corcuera 1992 and Forlani 2001 share no author with it.

**How the two-source rule is met, and where it is not.**

- *GABA (row 2).* Two independent primary papers: Rasola 1995 (human; 3:2:1; uptake) and Matskevitch 1999 (dog; inward
  current, accumulation; 3:1:1 or 3:2:1). Reactome and UniProt are given as curated readings of those two papers, not
  as further sources.
- *Betaine (row 3); rewritten after the check (finding B2).* The first draft of this bullet said there was one
  measurement of betaine transport and "no measurement on BGT1 beyond these two". That was wrong: the search behind it
  could only find ratio papers. Three things are now kept apart.
  - *That the carrier takes betaine up.* Measured with betaine itself on the cloned carrier in three laboratories and
    two species: Matskevitch 1999 (dog, Tübingen; inward current and tracer uptake), López-Corcuera 1992 (mouse,
    Nutley; transport with a Km of about 200 microM) and Forlani 2001 (dog, Varese; a sodium-dependent
    transport-associated current). So for row 3's transport, and for uptake as its direction, the two-source rule is
    met by measurement on betaine, without the inference from GABA. Moeckel 1997 (rat tubules) agrees in native
    tissue and is not counted as a further laboratory: it shares an author with Matskevitch 1999 and does not
    isolate the carrier. Völkl and Lang 2001 is not counted: it shares an author too, and its own conclusion leaves
    open which carrier it measured.
  - *The coupling ratio.* One coupling ratio measured with betaine was read (Matskevitch 1999, dog; 3:1:1 or 3:2:1).
    The second source for the ratio is still Rasola 1995's human GABA figure, carried to betaine on the ground that one
    carrier with one binding cycle does not couple differently to its two substrates; the answer to No. 16 states that
    as an inference and the row does too. UniProt's betaine line is by similarity to the dog protein. So for the ratio
    with betaine the row rests on one measurement in another species and an inference. Second sources tried for the
    ratio: the PubMed search of section 6.1 (no further coupling ratio for BGT1), Kempson 2014 (no ratio), and the six
    abstracts above (no ratio).
  - *The human protein.* No abstract read reports betaine transport, or a ratio with betaine, measured on the human
    protein: Rasola 1995, Borden 1995 and Ruiz-Tachiquín 2002 each report betaine as an inhibitor of GABA transport,
    which is not transport of betaine. A further search of this pass (section 12; 85 records, 8 abstracts read) found
    none. That is a statement of what was read; 77 records of that search were not read, so it is not shown that there
    is none.
- *Direction, both rows.* No source read measured that reverse transport is absent. What was measured is uptake and
  inward current, in both papers; UniProt and Reactome both write the step one-way inward; and the answer's own
  arithmetic (sodium and chloride each about 12-fold higher outside, -65 mV, net charge +1, so a gradient of about 12^6,
  roughly three million) says a 3:2:1 carrier does not run backward in a living cell. The rows say that the one-way
  arrow is a statement of physiological direction and that the arithmetic is the answer's, not a source.

**Disagreement recorded on the rows, not settled.** On the chloride count: UniProt's GABA line has one chloride on the
evidence of Rasola 1995, whose abstract says two; Matskevitch 1999 leaves 3:1:1 open and reports only partial chloride
dependence; and the review of section 6.1 argues for one chloride across the family. Völkl and Lang 2001 (above)
summarise the earlier work on BGT-1 the same way: "it is not an obligatory substrate". The rows leave the count as
pinned and as accepted.

### 4.1 A second statement of the same carrier in the pinned model, at another ratio (added after the check, finding B1)

The first draft said that v2.1.1 "already writes 3 Na+ : 2 Cl- : 1 for both" and named only the removed 1:1:1 twins
and Reactome 352029 as other statements of the step. The pinned model holds two more, and the draft did not say so.
Read from the pinned v2.1.1 `Human-GEM.yml` (held copy, sha256 `daee00ca...a904`) on 12 December 2026; **no graph was
built**, and this is a statement about the model files only:

| reaction | name in the model | equation in species ids | bounds | gene rule | rxnFrom |
|---|---|---|---|---|---|
| MAR08889 | transport of betaine (cytosol to extracellular) | `MAM01393e + 2 MAM02519e -> MAM01393c + 2 MAM02519c`, that is `betaine[e] + 2 Na+[e] -> betaine[c] + 2 Na+[c]` | 0, 1000 | ENSG00000111181 (SLC6A12) alone | HMRdatabase |
| MAR04691 | transport of 4-aminobutyrate (cytosol to extracellular) | `MAM00970e + 2 MAM02519e -> MAM00970c + 2 MAM02519c`, that is `GABA[e] + 2 Na+[e] -> GABA[c] + 2 Na+[c]` | 0, 1000 | `ENSG00000010379 or ENSG00000111181 or ENSG00000132164 or ENSG00000157103` (SLC6A13, SLC6A12, SLC6A11, SLC6A1, by the model's `genes.tsv`) | HMRdatabase |

- Neither has a row on the corrections table of `humangem-v211-ready` (`git show` of the table, searched for both ids:
  none). The earlier records name them only as reactions that upstream's pull request 1177 merges into MAR09873 and
  MAR09613 (`item21_9151_transmitter_calcium_changes_2026-12-08.md`, line 1759), and the answer to No. 17 notes that
  MAR04691 has "SLC6A12 among its genes". Pull request 1177 is in no release; the pin is v2.1.1 as tagged, so both
  reactions are in the model the rows are applied to.
- **What follows.** With rows 2 and 3 built, the pinned model carries betaine by SLC6A12 twice, at 3 Na+ : 2 Cl- : 1
  (MAR09873) and at 2 Na+ with no chloride (MAR08889), and GABA by SLC6A12 twice, at 3 Na+ : 2 Cl- : 1 (MAR09886) and
  at 2 Na+ with no chloride (MAR04691, where SLC6A12 is one of four alternative genes). The accepted answers read "the
  step is carried at 3 Na+ : 2 Cl- : 1"; the three rows do not by themselves deliver that, and the answer to No. 15
  argued against exactly this kind of difference between two nodes for one carrier. It is the same kind of doubled
  statement as No. 17, for the same gene, inside Human-GEM and not only between Human-GEM and Reactome.
- **What is not affected.** The equations and the direction of rows 2 and 3. Both of these reactions are already
  one-way inward (lower bound 0), so with the rows built all four agree on direction. The dry run's finding that the
  rows change no other reaction stands.
- **What was not done.** No source was looked for on whether SLC6A12 carries either substrate with two sodium and no
  chloride, and none read here says so. Nothing is proposed for either reaction: each is its own decision (CLAUDE.md,
  "Related decisions are decided one by one"), taking SLC6A12 off MAR04691's rule would be a `reaction_gene_rule` row
  that needs its own two sources, and how a reaction is removed on the branch was not read. It goes to the owner as
  question 5 of section 9, is listed in section 7, and is named on rows 2 and 3 as not settled by them.

## 5. The rows tried on the pinned files (a dry run, 12 December 2026)

The branch's reader was exported unedited from `68ef14da` (`git archive`, into the scratch folder) and run on the
pinned v2.1.1 files with the branch's 54 rows followed by the three proposed rows. Scripts: `tools/dry_run.py` (the
SBML text path) and `tools/dry_run_cobra.py` (the cobra path, cobra 0.32.1), in the dry-run folder named at the top.
Nothing on the branch was changed.

| check | result |
|---|---|
| the five model files against `PINNED_HUMAN_GEM_SHA256` | equal (v2.1.1) |
| `parse_corrections` on 54 + 3 rows | accepted |
| MAR07634 after, SBML | `5-hydroxy-L-tryptophan[e] + leucine[c] <=> 5-hydroxy-L-tryptophan[c] + leucine[e]`; lower bound `cobra_default_lb`, upper `cobra_default_ub`; no gene; name unchanged |
| MAR09886 after, SBML | `4-aminobutyrate[e] + 2 chloride[e] + 3 Na+[e] -> ...[c]`; lower bound `cobra_0_bound`; gene ENSG00000111181 kept |
| MAR09873 after, SBML | `betaine[e] + 2 chloride[e] + 3 Na+[e] -> ...[c]`; lower bound `cobra_0_bound`; gene ENSG00000111181 kept |
| the same three in the cobra model | bounds (-1000, 1000), (0, 1000), (0, 1000); gene rules none, ENSG00000111181, ENSG00000111181 |
| balance of each corrected reaction (formula and charge from the SBML species; `check_mass_balance` in cobra) | balanced, charge 0 |
| `corrections_without_their_row` (the branch's own guard helper) | empty: every row finds its target |
| reactions that differ from the result of the branch's table alone | MAR07634, MAR09873, MAR09886 and no other (12,749 reactions either way) |
| a row with a stale pinned value (MAR09886 written with one chloride) | refused, as the reader intends |
| species MAR07634 gives up (ATP, ADP, Pi, H+, H2O in the cytosol) | each still in hundreds of reactions; none is left without a reaction |

What this does not show: nothing about a built graph (none was built), and the branch's test suite was not run with
the rows in, since this pass edits nothing on the branch.

## 6. Found in re-reading, for the owner and the session

### 6.1 A review argues for one chloride across the GABA transporters and names SLC6A12 (new)

The answer to No. 15 wrote: "A PubMed search for further measurements of BGT1's coupling found none." I repeated a
search through the PubMed connector on 12 December 2026, `(BGT-1 OR BGT1 OR "betaine/GABA transporter" OR SLC6A12) AND
(stoichiometry OR "coupling ratio" OR "charge flux")`: four records (PMIDs 28828607, 10358010, 11241581, 7589472).
Saved: `R9151-ROWS_pages/pubmed_connector_bgt1_stoichiometry_search.json` (sha256 `bf3da82f...923c`). Because every
record had to hold one of the three ratio terms, this search bears on coupling ratios only; it could not return a
measurement of transport that reports no ratio (those are in section 4, added after the check). According to PubMed:

- Eskandari, Willford and Anderson 2017, PMID 28828607 ([DOI](https://doi.org/10.1007/978-3-319-55769-4_5)), a review
  in the book series Advances in Neurobiology, abstract: "to highlight recent evidence in support of a 3 Na+: 1 Cl-: 1
  GABA coupling stoichiometry for plasma membrane GABA transporters (SLC6A1, SLC6A11, SLC6A12, SLC6A13)"; "Only the 3
  Na+: 1 Cl-: 1 GABA stoichiometry model correctly predicts the results of all six experimental measurements."
- Its primary paper, found by an author search: Willford, Anderson, Spencer and Eskandari 2015, PMID 25824654
  ([DOI](https://doi.org/10.1007/s00232-015-9797-6)), abstract: "We expressed GAT1 and GAT3 in Xenopus laevis oocytes";
  "our results strongly suggest a 3 Na(+):1 Cl(-):1 GABA coupling stoichiometry for the GABA transporters."
- The fourth record, Gadea and López-Colomé 2001, PMID 11241581 ([DOI](https://doi.org/10.1002/jnr.1040)), a review,
  gives no ratio in its abstract and is not relied on.

What it does and does not show. The measurements are on GAT1 and GAT3, not on BGT1, so the answer's sentence stays
true of measurements on BGT1. But the review's abstract names SLC6A12 among the transporters it puts at one chloride,
and the answer to No. 15 gave as one of the things that would change it "if a later measurement gave 3:1". This is a
later argument for 3:1:1 from another laboratory, extended to BGT1 by family and not by measurement; it agrees with
UniProt's one-chloride GABA line and with one of Matskevitch 1999's two readings, and disagrees with Rasola 1995, the
one measurement on the human protein. Only the abstracts were read. The review is a chapter in a book series whose
peer review I did not determine, so by CLAUDE.md ("A source whose peer review cannot be determined is kept and never
cited alone") it is cited here beside the journal paper it reports.

What I did with it: recorded it on rows 2 and 3 as a disagreement, and left the ratio as pinned and as the owner
accepted it. The rows change the direction only, and the direction does not depend on the chloride count (at 3:1:1 the
net charge is +2 and the carrier is driven inward more strongly, not less). Whether the accepted 3:2:1 is looked at
again is the owner's (section 9, question 1).

It bears more directly on a reaction outside this pass: MAR09613, GABA with 2 Na+ : 1 Cl- by SLC6A1, SLC6A11 or
SLC6A13, one-way inward in v2.1.1, and Reactome's "GAT1-3 mediate Na+/Cl- dependent GABA transport" at the same ratio.
Willford 2015 measured exactly those carriers and argues for three sodium, not two. Nothing is proposed on it here.

### 6.2 Smaller points

- *Gomes 1999 measured 5-HTP's own uptake.* The abstract gives 5-HTP its own saturation curve and Km (102 and 118
  microM in the two clones), not only its inhibition of L-DOPA uptake. Check round 3 said so in passing; the answer's
  section 3 quotes only the competition. Row 1 quotes the Km sentence. This makes the first substrate source a direct
  one.
- *Meier 2002's species.* The answer to No. 14 writes "human LAT1-4F2hc and LAT2-4F2hc in oocytes" for Meier 2002. The
  abstract does not state the species of the clones; Simmons-Willis 2002's does ("two of the major L-type carriers in
  humans"). Row 1 says "human" for Simmons-Willis only. The full text would settle it (section 12).
- *Betaine on the human protein.* Rasola 1995's abstract places betaine last of four inhibitors of GABA transport at
  500 microM. That is the abstract's only word on betaine and it is not a measurement of betaine transport; row 3 says
  so. Borden 1995's abstract, on a second human clone, also gives betaine only as an inhibitor ("an IC50 of
  approximately 1 mM"). No abstract read measures betaine transport by the human protein (section 4).

## 7. Open and not settled by these rows

- **Whether the doubled statement found for BGT1 is asked for GAT1 to GAT3 (sheet No. 17).** The answer reported that
  the Reactome export also holds "GAT1-3 mediate Na+/Cl- dependent GABA transport" beside Human-GEM's MAR09613 and
  MAR04691, and recommended nothing. It stays open, is the owner's, and is noted on rows 2 and 3. Section 6.1 adds a
  second matter about the same reactions (their sodium count), also open.
- **The second statement of BGT1 inside the pinned model (section 4.1; added after the check).** MAR08889 (betaine with
  2 Na+ and no chloride, SLC6A12 its only gene) and MAR04691 (GABA with 2 Na+ and no chloride). MAR04691 is not only a
  GAT1 to GAT3 reaction, as the bullet above could be read: its rule holds SLC6A12 too. Rows 2 and 3 touch neither, so
  with them built SLC6A12 is still written at two ratios for each substrate. Each reaction is its own decision and the
  owner's (section 9, question 5).
- **Reactome reaction 352029** is left out of the import only if the rebuild's graph shows the importer brings it in as
  a reaction (No. 17); that is a build and a check on the rebuild's graph, not a corrections row.
- **SLC6A12's brain flag** (the answer to No. 15, point (2); item 37b): untouched.
- **The carrier gene for 5-HTP** and the full texts of the papers read as abstracts: owed, not before the rebuild.

## 8. Row 9.151: the status cell proposed once these rows are built

Row 9.151 was read in full in this worktree on 12 December 2026 (one line of 18,992 characters, 8 under the 19,000
ceiling of `tests/test_decision_log_integrity.py`; status cell 1,733). **The row was not edited.** The proposal is three
uniquely-anchored replacements in the status cell, each fragment checked to occur once in the row, which together leave
the row at 18,992 characters when the date is written as "DD December 2026" with a two-digit day:

1. Replace `MAR11311 takes no genes (built with the move to v2.1.1), ` with
   `MAR11311 takes no genes (built with the move to v2.1.1), MAR07634 the exchange and MAR09886 and MAR09873 inward only (rows built DD December 2026), `
   where the date is the day the rows are committed on the branch.
2. Delete ` the corrections rows for MAR07634 (the exchange) and for MAR09886 and MAR09873 (inward only), drafted on Fable;`
   (with its leading space) from the "owed before the rebuild" list.
3. Replace `a source naming MAR07634's gene,` with `a source naming MAR07634's gene, Rasola 1995 in full,` in the
   "owed, not before the rebuild" list.

The status cell would then read (every other clause as it stood on 12 December; if another build has landed since, its
clause changes too and this text is to be re-read against the row):

> ruled, not built; in step (3), chloride ruled 5 December 2026 (option A), built with the move to v2.1.1; ruled 7 December 2026: methylcobalamin's node and its reaction restored (option (b) flagged for sourcing), the two ceramide rows confirmed, step (3)'s count taken on the rebuild's graph and the transmitter and calcium changes read before the rebuild; ruled 8 December 2026: MAR11311 takes no genes (built with the move to v2.1.1), MAR07634 the exchange and MAR09886 and MAR09873 inward only (rows built DD December 2026), of the removed reactions the rebuild waits on group 1 only, Fable's recommendations on sheet Nos. 5 to 36 accepted, MAR08441 and MAR06793 adopted as v2.1.1 gives them (No. 10) and the reading at sheet No. 78 confirmed (Nos. 24 to 27 rest on it); owed before the rebuild, by a session, on the held branch `humangem-v211-ready`: methylcobalamin's restoration; the merged SERCA, SPCA and release nodes and the TMCO1 leak node, with Human-GEM's Ca2+[r] sent to the 9.75 store pool; a way to leave Reactome reaction 352029 out of the import, used if the importer brings it in as a reaction; the test fixture that uses MAR00334; a test that applies MAR11311's emptied rule; owed on the rebuild's graph: step (3)'s count, the chloride arithmetic of 9.4 and the checks of Nos. 6 and 17; owed, not before the rebuild: beta-alanine on `NEVER_CURRENCY_NAMES`, a source naming MAR07634's gene, Rasola 1995 in full, and MAR00035 beside 1177's form; also ruled 8 December 2026: the nine proposed rows, and each removed reaction counted only once adjudicated; open: the Golgi pair (sheet Nos. 72 to 77), the GitHub pages, the group 2 and 3 removals (Nos. 37 to 57) and the GPX record's questions (Nos. 80 to 82 and 177)

**What the three rows close:** the status cell's item "the corrections rows for MAR07634 (the exchange) and for
MAR09886 and MAR09873 (inward only), drafted on Fable", which is one of the items owed before the rebuild on the held
branch. With them built, what the row still lists as owed before the rebuild is methylcobalamin's restoration, the
merged calcium-store nodes, the way to leave Reactome 352029 out, the MAR00334 fixture and the MAR11311 test.

**What stays owed from Nos. 14 to 17 and is not closed by them:** on the rebuild's graph, the check of No. 17 (which
node the build holds for BGT1); not before the rebuild, a source naming MAR07634's gene and the full texts of the
papers read as abstracts, with Rasola 1995 named because the answer to No. 15 says its full text could change the
ratio; open for the owner, the GAT1 to GAT3 question of No. 17, which the row's body already lists under "Left open by
the answers", and the question of section 6.1, which is new and is in no row. I did not put 6.1 into the proposed status
text: it is a question the owner has not seen, and the row has no room for it without moving text. The same holds for
the two reactions of section 4.1 (question 5), added after the check: they are in no row and the owner has not seen the
question. If the owner's answer leaves them open, they belong in the cell's "open" list, and since the row is 8
characters under its ceiling that clause needs other text in the row shortened first; that is left to the session.

The words "ruled, not built" at the head of the cell stay: the rebuild itself is not built.

## 9. Questions for the owner

1. **One chloride or two for BGT1 (new, section 6.1).** A 2017 review from the laboratory that re-measured GAT1 and
   GAT3 puts SLC6A12 with them at 3 Na+ : 1 Cl- : 1 GABA; the measurement is not on BGT1. The accepted form is 3:2:1 on
   the one human measurement (Rasola 1995). Options: (a) keep 3:2:1 as accepted, with the disagreement on the rows as
   drafted; (b) have a pass read Willford 2015, the review and Rasola 1995 in full before the rebuild and come back;
   (c) the same reading, not before the rebuild. The rows as drafted are right under (a) and (c), and under (b) only
   their direction is settled.
2. **GAT1 to GAT3 (sheet No. 17, still open, and now two matters).** Whether the doubled statement found for BGT1 is
   asked for GAT1 to GAT3; and, from section 6.1, whether MAR09613's 2 Na+ : 1 Cl- is read against Willford 2015's
   3:1:1. Neither is settled or proposed here.
3. **MAR07634's name.** The pinned name says "(cytosol to extracellular)"; the corrected reaction is a reversible
   exchange written from outside to inside. The owner accepted the form, not a name. Leave the name as pinned (as
   drafted), or add a `reaction_name` row, for example "exchange of 5-hydroxy-L-tryptophan with leucine (L-type
   carrier)"? Upstream's own names do not track direction (MAR09613 is named "(cytosol to extracellular)" and runs
   inward), so leaving it is consistent with the model.
4. **Whether the confirmation the session's reading asked for is given.** The session read "accept all recommendations"
   as accepting No. 14 whole (the form, leucine as partner, the reversible arrow and a reaction with no gene), though
   the answer had put those to the owner as four separate points. Row 1 is drafted on that reading and says in its note
   which parts are choices no source measured.
5. **The second statement of BGT1 in the pinned model (new; section 4.1; added after the check).** With rows 2 and 3
   built, v2.1.1 still carries betaine by SLC6A12 at 2 Na+ with no chloride (MAR08889) and still lists SLC6A12 among
   the genes of GABA uptake at 2 Na+ with no chloride (MAR04691), beside the accepted 3 Na+ : 2 Cl- : 1. Two decisions,
   each on its own case:
   - *MAR08889* (SLC6A12 is its only gene): (a) leave it as pinned until upstream's merge of it into MAR09873 (pull
     request 1177) is in a release the project pins; (b) remove it as a second statement of MAR09873 at another ratio;
     (c) keep it, with the reason two ratios stand.
   - *MAR04691* (SLC6A12 is one of four genes): (a) leave it as pinned; (b) take SLC6A12 off its rule, which is a
     `reaction_gene_rule` row needing its own two sources; what the reaction is for the other three genes is part of
     question 2.
   No source was read for either and none is recommended here; if the owner wants a recommendation, that is a pass of
   its own. Rows 2 and 3 are right as drafted under every option, since both reactions already run one-way inward.

## 10. For the session that builds the rows (engineering; nothing done here)

1. Append the three rows of the CSV to `configs/human_gem_corrections.csv` on `humangem-v211-ready`. The ruling column
   quotes the owner; CLAUDE.md's "Pushing" rule on a session's reading of the owner applies to how that cell is worded.
2. In the same commit, the docstring of `mechanistic_pathway_learning/graph/human_gem_corrections.py` lists the
   repairs by kind ("A reaction's equation, gene rule or name") and names every corrected reaction; it needs the three
   new ones, and `tests/test_human_gem_identifier_guards.py::test_the_corrected_reactions_are_what_the_rulings_say`
   is where the branch asserts each corrected reaction. I read neither for what else they would need.
3. If the owner wants the name changed (question 3), that is one more row of kind `reaction_name`, column "name",
   pinned value `transport of 5-hydroxy-L-tryptophan (cytosol to extracellular)`.
4. `source_2` of row 1 says the PMC copy of Meier 2002 was asked for and not obtained; if a later request succeeds, the
   cell changes with it.
5. The earlier proposed rows (`item21_9151_transmitter_calcium_changes_2026-12-08/proposed_rows_2026-12-08.csv`): its
   MAR09886 row is the 3:1 form (option R9 (iii)) and is not applied, as the session's notes say; row 2 here is written
   against the pinned 3:2 equation and would be refused if that row were applied first, since a reaction takes one
   equation row. Its MAR03848 row is also not applied and is not touched here.
6. Rows 2 and 3 were changed after the checks in `source_1`, `source_2` and `note` only (section 13). Their `kind`,
   `row_id`, `column`, `pinned_value`, `corrected_value` and `ruling` are as they were when the dry run of section 5
   was taken, and row 1 is unchanged. The SBML dry run (`tools/dry_run.py`) was run again on the edited rows file on
   12 December 2026: accepted, the same three reactions differ and no other; the cobra path was not run again.

## 11. Works relied on, for licence verification and bibliography entries (Opus work, not done here)

| work | identifiers | copy read by this pass | relied on for |
|---|---|---|---|
| Gomes and Soares-da-Silva 1999, Brain Res 829:143-50 | PMID 10350540; DOI 10.1016/s0006-8993(99)01387-6 | abstract, PubMed connector, 12 December 2026 | row 1, `source_1` |
| Neels et al. 2008, Cancer Res 68:7183-90 | PMID 18757434; DOI 10.1158/0008-5472.CAN-08-0095 | abstract, connector | row 1, `source_1` |
| Meier et al. 2002, EMBO J 21:580-9 | PMID 11847106; PMC125871; DOI 10.1093/emboj/21.4.580 | abstract, connector (full text not obtained, section 12) | row 1, `source_2` |
| Simmons-Willis et al. 2002, Biochem J 367:239-46 | PMID 12117417; PMC1222880; DOI 10.1042/BJ20020841 | abstract, connector (PMC copy not requested) | row 1, `source_2` |
| Babu et al. 2003, J Biol Chem 278:43838-45 | PMID 12930836; DOI 10.1074/jbc.M305221200 | abstract, connector | row 1, note |
| Yamamoto and Newsholme 2000, Brain Res Bull 52:35-8 | PMID 10779700; DOI 10.1016/s0361-9230(99)00276-2 | abstract, connector | row 1, note (named as not counted) |
| Rasola et al. 1995, FEBS Lett 373:229-33 | PMID 7589472; DOI 10.1016/0014-5793(95)01052-g | abstract, connector (no PMC copy) | rows 2 and 3 |
| Matskevitch et al. 1999, J Biol Chem 274:16709-16 | PMID 10358010; DOI 10.1074/jbc.274.24.16709 | abstract, connector | rows 2 and 3 |
| Kempson, Zhou and Danbolt 2014, Front Physiol 5:159 | PMID 24795654; PMC4006062; DOI 10.3389/fphys.2014.00159 | full text, the copy saved 8 December 2026 | row 3 (also, since the check, that the mouse clone of 1992 is BGT1) |
| López-Corcuera et al. 1992, J Biol Chem 267:17491-3 (added after the check) | PMID 1517200; no DOI in the PubMed record | abstract, connector, 12 December 2026 | row 3, `source_2` |
| Forlani et al. 2001, Biochim Biophys Acta 1538:172-80 (added after the check) | PMID 11336788; DOI 10.1016/s0167-4889(00)00144-0 | abstract, connector | row 3, `source_2` |
| Moeckel et al. 1997, Am J Physiol 272:F100-6 (added after the check) | PMID 9039055; DOI 10.1152/ajprenal.1997.272.1.F100 | abstract, connector | row 3, `source_2` (native tissue; not counted as a further laboratory) |
| Völkl and Lang 2001, Pflugers Arch 442:136-40 (added after the check) | PMID 11374061; DOI 10.1007/s004240000503 | abstract, connector (the published correction unread) | section 4 only (not counted; chloride summary) |
| Borden et al. 1995, J Neurochem 64:977-84 (added after the check) | PMID 7861179; DOI 10.1046/j.1471-4159.1995.64030977.x | abstract, connector | row 2, `source_1`; row 3, note |
| Ruiz-Tachiquín et al. 2002, J Neurosci Res 69:125-32 (added after the check) | PMID 12111824; DOI 10.1002/jnr.10258 | abstract, connector | row 2, `source_1` |
| Eskandari, Willford and Anderson 2017, Adv Neurobiol 16:85-116 | PMID 28828607; DOI 10.1007/978-3-319-55769-4_5 | abstract, connector | rows 2 and 3, note (disagreement); peer review not determined |
| Willford et al. 2015, J Membr Biol 248:795-810 | PMID 25824654; DOI 10.1007/s00232-015-9797-6 | abstract, connector | row 2, note (disagreement) |
| UniProtKB Q01650, P48065, Q05940, P54219 | entry versions 233, 197, 213, 203 | `rest.uniprot.org` answers saved 8 December 2026 (sha256 `7c25bffa...`, `7edc2e09...`) | rows 1 to 3 |
| Reactome v98, reaction R-HSA-352029 in `R-HSA-112316.sbml` | sha256 `9f6c17cf...b66e` | held copy of 4 December 2026 | rows 2 and 3 (licence unverified) |
| Human-GEM v2.1.1 | files pinned by `PINNED_HUMAN_GEM_SHA256` | held copy | all three rows |

The 8 December answers file holds licence findings for most of these (its "Sources and licences" table) and
`answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib` holds draft entries for Gomes, Neels, Yamamoto, Meier and
Simmons-Willis. New to the project's records as far as this pass read, and so without a licence finding or an entry it
knows of: Babu 2003 (named by check round 3, licence "not checked here"), Eskandari 2017 and Willford 2015, and the six
works added after the check (López-Corcuera 1992, Forlani 2001, Moeckel 1997, Völkl and Lang 2001, Borden 1995,
Ruiz-Tachiquín 2002). Each paper is quoted by one to three sentences of its abstract. The quotations added after the
check have not been through a mechanical word-for-word round; the saved file named in section 4 is what to check them
against.

## 12. Reading notes

- **Not obtained, to be requested again.** Meier 2002 in full. The PubMed connector's full-text tool answered "PMC sent
  no full text for PMC125871". The second route, Europe PMC's REST service through `experiments/read_public_page.py`
  (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC125871/fullTextXML`), answered HTTP 500 three times on 12
  December 2026 (15:21:57, 15:22:44 and 15:27:24 UTC). That is a busy or failed service and not a refusal; the same
  address on the same host is to be asked again. Nothing was read through a cache or a mirror. The row cites the
  abstract.
- No request was refused, no page carried a check that the visitor is human, and no page or record read carried text
  addressed to an AI assistant.
- No permission request was made or left unanswered.
- **Reading done after the check, 12 December 2026.** Through the PubMed connector: the six abstracts of section 4 and
  Matskevitch 1999 again for its authors; and one search, `(BGT-1 OR BGT1 OR "betaine/GABA transporter" OR SLC6A12)
  AND betaine AND (uptake OR transport) AND human`, 85 records, of which the 40 returned are listed in the saved file
  and 8 abstracts were read (PMIDs 27873492, 26182429, 15464040, 22071246, 9575900, 9186874, 8057281, 15452713; none
  reports betaine uptake measured on the human protein, and none is relied on). Saved as
  `R9151-ROWS_pages/pubmed_connector_abstracts_6_pmids_betaine_fix.json` (sha256 `b9266447...64d5`), the text copied
  from the connector's answers by the pass. The pinned yml and the saved Kempson 2014 full text were re-opened. No
  request was refused and nothing read carried text addressed to an AI assistant.
- This file and the rows do not use the word CLAUDE.md asks replies and briefs to avoid.

## 13. Changes after the checks (12 December 2026, on Fable 5.2)

The check of substance (`item21_9151_corrections_rows_2026-12-12.check.md`) raised two blocking findings; the
mechanical check raised none. Both were found to hold on re-reading and both were applied. Its non-blocking findings
(N1 to N10) and the mechanical round's six points were not taken up in this change and stand as written in the checks.

- **B1 (a second statement of the carrier in the pinned model).** Added: section 4.1; a sentence in the summary; a
  bullet in section 7; a sentence in section 8; question 5 in section 9; an "OPEN" clause on row 2 (MAR04691) and on
  row 3 (MAR08889). No equation changed.
- **B2 (a wrong statement about betaine's sources).** Withdrawn: "One measurement of betaine transport (Matskevitch
  1999, dog)", "no measurement on BGT1 beyond these two" (section 4), "The one measurement of betaine transport by BGT1
  read; there is none on the human protein" (row 3, `source_1`) and "The only measurement read on the human protein"
  (section 4 and row 2, `source_1`). In their place: the six abstracts in section 4, the rewritten betaine bullet, row
  3's `source_1` and `source_2` rewritten so that betaine transport rests on three laboratories and the ratio on one
  measurement and an inference, row 3's note bounded the same way, row 2's `source_1` bounded to "coupling ratio", a
  caveat on the search in section 6.1, a sentence in section 6.2, six rows in section 11 and a note in section 12.
- New citations and quotations: the six works above, one further sentence from Kempson 2014's saved full text, and the
  author list of Matskevitch 1999. Licence findings and bibliography entries for the six are owed (Opus work).
