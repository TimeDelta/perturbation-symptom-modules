# The G-protein-to-phospholipase-C-beta edges of the v5 graph, sourced: first pass (14 December 2026)

A claude.ai session on Fable (`claude-fable-5-2`), 14 December 2026. It answers the owner's "2 yes" of that day to the
question "should these 16 edges get the same treatment the cyclase edges got (a sourced table and a ruling)?"
(`v5_slice_physiology_audit_2026-12-14.md`, section 5; decision 9.178). The treatment the cyclase edges got is
decision 9.97's: every G-protein-to-cyclase edge takes an evidence status from the sources read
(`configs/g_protein_cyclase_edge_evidence.csv`), and the owner rules what each status does to its edges. This record
is the first half for the phospholipase C beta edges: a status for each pair, with its sources, in
`g_protein_plc_beta_edge_evidence_2026-12-14.csv` beside it. **Every status rests on abstracts**; the full texts, a
check round and the owner's ruling are owed (section 7). The working log is
`g_protein_plc_beta_edges_2026-12-14.progress.md`.

**Nothing is changed by this record**: no edge, no build table and no code. The table is beside this record and not in
`configs/`, because no build reads it and nothing is ruled.

## 1. The edges

**Measured on the v5 build of 14 December 2026**, `data/processed/graph_full_neuronal_split_binders`, on 14 December
2026, through the slice of its edges the build session exported and the owner attached (`slice_edges.csv`, 2,138 of the
graph's 273,126 edges, SHA-256 `9d622f88…d55b`; the audit record gives the files in full). The slice holds every edge
out of nine G alpha proteins: GNAI1, GNAI2, GNAI3, GNAO1, GNAS, GNAQ, GNA11, GNA12 and GNA13.

| from | into PLCB1 | PLCB2 | PLCB3 | PLCB4 | edges |
|---|---|---|---|---|---|
| GNAQ, GNA11 (Gq/11) | both | both | both | both | 8 |
| GNAI1, GNAI2, GNAI3, GNAO1 (Gi/o) | all four | all four | all four | all four | 16 |
| GNAS (Gs) | yes | no | no | no | 1 |
| GNA12, GNA13 (G12/13) | both | no | no | no | 2 |

All 27 are `activates`, sign +1, with OmniPath as the evidence source. So in the v5 graph a Gi/o-coupled receptor
reaches the four PLC beta isozymes through its G alpha subunit with the same relation and sign as a Gq-coupled one.

**Not in the slice, so not known for v5:** the edges out of GNA14, GNA15, GNAL, GNAZ and the transducins, and every
edge out of a G beta or G gamma protein. **As history only**, the release graph `data/releases/v0.4/graph_full`
(created 6 October 2026) held 35 G alpha into PLCB edges, the 27 pairs above and GNA14 and GNA15 each into all four,
and 68 G beta or G gamma into PLCB edges: GNB1 to GNB5 and twelve G gamma genes, each into all four isozymes, all
`activates` +1 except GNB1 into PLCB1, `inhibits` -1. A measurement on v0.4 says nothing about v5 (CLAUDE.md, "A
measurement carries the graph it was taken on"); it is here to say what the full v5 graph is to be checked for.

## 2. The sources read

Each was read as its PubMed record through the PubMed connector on 14 December 2026, abstract only. The same records
are saved as Europe PMC returned them, in `data/raw/public_pages/fable_2026-12-14_v5_slice_audit/f450ef2e35b063f6.txt`
(SHA-256 beginning `f450ef2e35b063f6`, read 18:12 UTC with `experiments/read_public_page.py`). Each quotation below is
from the abstract. The tier is the one decision 9.97 (sheet No. 63) names for a cyclase source.

| source | system (tier) | what the abstract states | in its words |
|---|---|---|---|
| Hepler et al. 1993, PMID 8314796 (`hepler1993purification`) | purified recombinant G alpha subunits and purified PLC isozymes (purified enzyme) | Gq alpha and G11 alpha each stimulate PLC beta 1, beta 2 and beta 3, beta 2 about tenfold less, and neither delta 1 nor gamma 1. Recombinant Gi alpha 1, Gi alpha 2, Gi alpha 3, Go alpha (A), Gs alpha and Gz alpha stimulate none. Brain beta gamma stimulates the three beta isozymes | "all failed to stimulate any of the isoforms of PLC" |
| Jhon et al. 1993, PMID 8454637 (`jhon1993cloning`) | purified PLC beta isozymes with alpha q, alpha 11 and alpha 16 and GTP gamma S (purified enzyme) | each of the three alpha subunits activates beta 1 and beta 3, and beta 2 far less | "PLC-beta 1 > or = PLC-beta 3 >> PLC-beta 2" |
| Lee et al. 1994, PMID 7929227 (`lee1994regulation`) | purified PLC beta 4 (purified enzyme) | PLC beta 4 is activated by Gq alpha, not by transducin alpha and not by G beta gamma | "activated by the alpha subunit of Gq but not by the transducin alpha subunit" |
| Wu et al. 1992, PMID 1309799 (`wu1992activation`) | transfected Cos-7 cells, and their washed membranes with purified PLC beta 1 (transfected; cell-free on membranes) | G alpha q and G alpha 11 raise inositol phosphates; G alpha z, oA, oB and transducin do not; membranes from G alpha q and G alpha 11 cells, not G alpha oA cells, give GTP gamma S-stimulated hydrolysis | "did not increase inositol phosphate formation" |
| Jiang, Wu and Simon 1994, PMID 8125982 (`jiang1994activation`) | cotransfection in COS-7 cells (transfected) | G alpha q, 11, 14, 15 and 16 activate PLC beta 4; no beta gamma combination tested does; neither does the alpha subunit of transducin or of Gi2 | "gave no activation of PLC beta 4" |
| Park et al. 1993, PMID 8383116 (`park1993activation`) | purified components in lipid vesicles (purified enzyme) | brain beta gamma activates beta 1 2.5-fold, beta 2 4-fold and beta 3 8.5-fold; signals that dissociate Go or Gi in brain are read as acting through beta gamma | "primarily through activation of PLC-beta 3" |
| Katz, Wu and Simon 1992, PMID 1465134 (`katz1992subunits`) | cotransfection (transfected) | beta gamma activates PLC beta 2 and not beta 1; receptor-mediated release of beta gamma from pertussis toxin-sensitive G proteins can activate the enzyme | "specifically activate the beta 2 and not the beta 1 isoform" |
| Camps et al. 1992, PMID 1465133 (`camps1992isozyme`) | purified beta gamma on PLC beta 1 and beta 2 expressed in cultured cells | both are stimulated by free beta gamma, beta 2 the more sensitive | "PLC-beta 2 is a prime target of beta gamma stimulation" |
| Smrcka and Sternweis 1993, PMID 8387502 (`smrcka1993regulation`) | PLC beta 1 and beta 3 purified from rat brain, beta 2 from HL60 cells, with purified alpha q/11 (purified enzyme) | all three are activated by alpha q/11 and by beta gamma. The alpha preparation is a mixture of two gene products, so no row rests on it | "activated by purified G protein alpha q/11 subunits" |
| Taylor et al. 1991, PMID 1707501 (`taylor1991activation`) | a purified, activated G alpha subunit of the Gq class (purified enzyme) | it activates PLC beta 1, not gamma 1 or delta 1. The abstract names the class, not the gene, so no row rests on it | "specifically activates the beta 1 isozyme" |
| Smrcka et al. 1991, PMID 1846707 (`smrcka1991regulation`) | purified Gq alpha and PI-PLC from bovine brain (purified enzyme) | Gq alpha stimulates the enzyme. The abstract does not name the isozyme, so no row rests on it | "identify Gq as a G protein that regulates PI-PLC" |
| Lyon and Tesmer 2013, PMID 23880553 (`lyon2013structural`) | review | PLC beta as the target of G alpha q, with G beta gamma among its other regulators | "the canonical downstream target of the heterotrimeric G protein Gαq" |
| Hains et al. 2006, PMID 16554409 (`hains2006galpha`) | COS-7 cells (transfected) | G alpha 12/13 and Rho drive inositol lipid hydrolysis through PLC epsilon; nothing on PLC beta 1 | "activated by Galpha(12/13) and Rho family GTPases" |
| Berstein et al. 1992, PMID 1322796 (`berstein1992phospholipase`) | purified M1 receptor, Gq/11 and PLC beta 1 in lipid vesicles (purified enzyme) | PLC beta 1 speeds the hydrolysis of GTP bound to Gq/11 (section 5) | "acts as a GTPase-activating protein (GAP) for its physiologic regulator, Gq/11" |

Europe PMC lists a PubMed Central copy for one of the fourteen (PMID 23880553, PMC3781385). No full text was read and
no licence was verified.

## 3. The status of each pair

The statuses are those of the cyclase table (`CYCLASE_EVIDENCE_STATUSES` in
`mechanistic_pathway_learning/graph/edge_evidence.py`), used as that table uses them. Four of its five occur here:
**supported**, a positive from a source read that names the gene; **contradicted**, a stated negative and no positive
from any source read; **weakly sourced**, one positive from transfected cells; **unsourced**, no source read addresses
the pair. No row is unresolved, the fifth.

| pairs | status | rests on |
|---|---|---|
| GNAQ into PLCB1, PLCB2, PLCB3; GNA11 into PLCB1, PLCB2, PLCB3 (6) | supported | Hepler et al. 1993 (purified, each gene's product named) and Jhon et al. 1993; for PLCB1 also Wu et al. 1992. PLCB2 is the weak one in both |
| GNAQ into PLCB4 (1) | supported | Lee et al. 1994 (purified) and Jiang, Wu and Simon 1994 (transfected) |
| GNA11 into PLCB4 (1) | weakly sourced | Jiang, Wu and Simon 1994 alone, transfected. Lee et al. 1994 name Gq alpha only |
| GNAI1, GNAI2, GNAI3, GNAO1 into PLCB1, PLCB2, PLCB3 (12) | contradicted | Hepler et al. 1993: each of the four purified recombinant proteins stimulated no PLC isoform. For GNAO1 into PLCB1 also Wu et al. 1992. The other eleven rest on one source |
| GNAI2 into PLCB4 (1) | contradicted | Jiang, Wu and Simon 1994, transfected, one source |
| GNAS into PLCB1 (1) | contradicted | Hepler et al. 1993, purified, one source read |
| GNAI1, GNAI3, GNAO1 into PLCB4 (3) | unsourced | no source read tests them on PLC beta 4 |
| GNA12, GNA13 into PLCB1 (2) | unsourced | no source read tests them on PLC beta 1 |

That is 7 supported, 1 weakly sourced, 14 contradicted and 5 unsourced, 27 in all. Of the 16 Gi/o edges the owner's
answer was about, 13 are contradicted and 3 unsourced, and none has a positive from any source read.

Three rules of CLAUDE.md shaped the rows. **No gene is chosen by analogy**: the Gi2 negative on PLC beta 4 is not
carried to Gi1, Gi3 or Go, the Gq alpha positive on purified PLC beta 4 is not carried to G11 alpha, and a source that
names a class or a mixture (Taylor et al. 1991; Smrcka and Sternweis 1993) carries no row. **Manual curation takes
more than one source where possible**: 14 of the 22 rows with a source rest on one, and each says so. **A failed
source is not a finished search**: the five unsourced rows are not negatives, and section 7 names what to try.

## 4. What the sources say the Gi/o route is

The sources read put the Gi/o route to PLC beta on the beta gamma dimer and not on the alpha subunit. Park et al. 1993
measured beta gamma on the purified isozymes and read Go and Gi in brain as acting through it, mainly on PLC beta 3;
Katz, Wu and Simon 1992 showed that receptor-mediated release of beta gamma from pertussis toxin-sensitive G proteins
can activate PLC beta 2; Camps et al. 1992 proposed the same route. Two sources agree that PLC beta 4 does not respond
to beta gamma (Lee et al. 1994, purified; Jiang, Wu and Simon 1994, transfected), and the two transfection studies
found no response of PLC beta 1 (Katz, Wu and Simon 1992; Jiang, Wu and Simon 1994, in passing) where the two
purified-protein studies found a small one (Park et al. 1993, 2.5-fold; Hepler et al. 1993).

So the physiology the sources describe is not "no route from a Gi/o-coupled receptor to PLC beta". It is a route
through G beta gamma, to PLC beta 3 and beta 2 chiefly, weakly or not at all to beta 1, and not to beta 4. Whether the
v5 graph also carries that route is not known from the slice (section 1); the v0.4 graph carried G beta and G gamma
edges into all four isozymes.

## 5. Other edges seen in the slice, not sourced here

- **PLCB1 into GNA11, `activates` +1, OmniPath.** Berstein et al. 1992 show PLC beta 1 acting as a GTPase-activating
  protein for Gq/11. A GTPase-activating protein speeds the return of the alpha subunit to its GDP-bound, inactive
  form, so the sign of its effect on signalling through the alpha subunit is negative; "activating" in the name is of
  the GTPase reaction. One source, abstract only, and the abstract names the Gq/11 pair, not the gene. A candidate for a sign
  correction; whether PLCB1 has the same edge into GNAQ is not in the slice's reach to say (it holds none).
- **G alpha into PLC gamma and PLC epsilon**, 8 edges, all `activates` +1, OmniPath: GNAQ into PLCE1, PLCG1 and PLCG2,
  and GNA11, GNAI1, GNAI2, GNAI3 and GNAO1 into PLCG1. Hepler et al. 1993 state that Gq alpha and G11 alpha failed to
  stimulate PLC gamma 1, and that the Gi and Go alpha subunits stimulated no isoform, gamma 1 among those tested; Taylor
  et al. 1991 state that their Gq-class subunit did not activate gamma 1. These are outside the question the owner
  answered and are named so that the next pass can take them.

## 6. Questions this record prepares for the owner

None is put to the owner yet; they wait for the full texts and the check round (section 7).

1. **What a contradicted status does here.** The ruling of 2 November 2026 for the cyclase edges was that "a negative
   from a reconstituted or transfected system removes no edge" (decision 9.97), and the contradicted cyclase edges stay
   with a low prior. Related decisions are decided one by one (CLAUDE.md, "Modelling"). The cases differ in one way the
   ruling may turn on: some Gi/o alpha subunits do inhibit some cyclases, so a contradicted cyclase edge sits beside
   supported ones of the same family, whereas no Gi/o alpha subunit has a positive on any PLC beta isozyme in any
   source read.
2. **Whether the Gi/o edges are removed, kept with a status, or replaced by the beta gamma route** the sources
   describe (section 4), and for which isozymes.
3. **The three unsourced Gi/o edges into PLCB4 and the two G12/13 edges into PLCB1**: whether they wait for a source,
   as ADCY4 waits under the no-analogy rule, or take the unsourced status as the cyclase edges did.
4. **GNAS into PLCB1**, contradicted on purified protein.
5. **PLCB1 into GNA11** (section 5): whether its sign is corrected.

## 7. Owed

- **The full texts**, of Hepler et al. 1993 first, since 13 of the 14 contradicted rows rest on its abstract's one
  sentence, 12 of them on nothing else: which Go splice form, which concentrations, and whether any condition gave a response. Europe PMC's
  records carry a licence field for the seven Journal of Biological Chemistry papers; it is not verified here.
- **Second sources** for the fourteen one-source rows, and a source for the five unsourced ones. To try: a purified or
  reconstituted test of a Gi/o alpha subunit on PLC beta 4; any test of G alpha 12 or G alpha 13 on a PLC beta
  isozyme; the paper decision 9.20 quotes for "overexpression of α12 or αs did not enhance histamine-stimulated
  phospholipase C activation", which was not read in this pass.
- **The full v5 graph**: the pairs out of GNA14 and GNA15 (Jiang, Wu and Simon 1994 and Jhon et al. 1993 bear on
  them), every G beta and G gamma edge into PLCB, and whether PLCB1 also has an edge into GNAQ.
- **A check round** by a pass that did not write this record, as the cyclase sheet had (CLAUDE.md, "Models": the
  mechanical part on Opus, the substance on Fable).
- **Native tissue.** Every source read is purified protein, membranes or transfected cells. A native-cell test of a
  Gi/o-coupled receptor's phosphoinositide response, with pertussis toxin and a beta gamma scavenger, would speak to
  section 4 directly.
