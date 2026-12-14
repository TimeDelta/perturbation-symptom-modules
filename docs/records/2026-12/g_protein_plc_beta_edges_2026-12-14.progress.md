# Working log: the G-protein-to-phospholipase-C-beta edges of the v5 graph, first sourcing pass (14 December 2026)

The log of `g_protein_plc_beta_edges_2026-12-14.md`, kept from the first step (CLAUDE.md, "Research passes keep their
work on disk"). A claude.ai session on Fable (`claude-fable-5-2`). Times are UTC.

## Step 1: the edges, measured on the v5 slice (after 16:46)

- Graph: `data/processed/graph_full_neuronal_split_binders`, the v5 build of 14 December 2026, read through a slice
  the build session exported and the owner attached to the chat on 14 December 2026 (`slice_edges.csv`, 2,138 edges,
  SHA-256 `9d622f88e4f2e20711ff3b40f5ca93675424f101e4e443ca6d8ff714b821d55b`). The slice holds every edge with an
  endpoint among the nodes matched for 31 gene symbols and one reaction, nine G alpha genes among them (GNAI1, GNAI2, GNAI3, GNAO1, GNAS,
  GNAQ, GNA11, GNA12, GNA13), so it holds every edge out of those nine and none out of GNA14, GNA15, GNAL, GNAZ or
  the transducins unless its other end is a slice node.
- Found: 27 edges from those nine G alpha proteins into PLCB1 to PLCB4, all `activates`, sign +1, evidence source
  OmniPath. 16 from GNAI1, GNAI2, GNAI3 and GNAO1 (each into all four), 8 from GNAQ and GNA11 (each into all four),
  and one each from GNAS, GNA12 and GNA13 into PLCB1.
- Also in the slice, not sourced here: GNAQ into PLCE1, PLCG1 and PLCG2; GNA11, GNAI1, GNAI2, GNAI3 and GNAO1 into
  PLCG1 (8 edges, `activates` +1, OmniPath); and PLCB1 into GNA11, `activates` +1, OmniPath.
- Next: two abstracts on which G protein subunit acts on PLC beta.

## Step 2: two abstracts through the PubMed connector (before 18:04)

- PMID 23880553 (Lyon and Tesmer 2013, review): PLC beta as the downstream target of G alpha q, with regulation by G
  beta gamma among others.
- PMID 1465133 (Camps et al. 1992): G beta gamma stimulates PLC beta 2 most; proposed as the route by which pertussis
  toxin-sensitive G proteins stimulate PLC.
- Reported to the owner as a candidate, with the question whether these edges get the treatment the cyclase edges got.

## Step 3: the owner's answer (18:04 UTC, 13:04 in the owner's time zone)

- "2 yes", to "should these 16 edges get the same treatment the cyclase edges got (a sourced table and a ruling)?".
- Next: read the cyclase treatment's form (`configs/g_protein_cyclase_edge_evidence.csv`,
  `tests/test_cyclase_edges_9_97.py`, `mechanistic_pathway_learning/graph/edge_evidence.py`), then find primary
  sources for each pair.

## Step 4: primary sources found and read as abstracts, PubMed connector (between 18:04 and 18:12)

Searches by title and by author. Records read (abstract only, each):

- PMID 1707501, Taylor et al. 1991: a purified, activated G alpha subunit of the Gq class activates PLC beta 1, not
  gamma 1 or delta 1.
- PMID 1846707, Smrcka et al. 1991: purified Gq alpha stimulates PI-PLC from bovine brain; the isozyme is not named in
  the abstract.
- PMID 8314796, Hepler et al. 1993: purified recombinant Gq alpha and G11 alpha each stimulate purified PLC beta 1,
  beta 2 and beta 3 (beta 2 about tenfold less), not delta 1 or gamma 1; recombinant Gi alpha 1, Gi alpha 2, Gi alpha
  3, Go alpha (A), Gs alpha and Gz alpha stimulated no PLC isoform; brain beta gamma stimulated the three beta
  isoforms. The key record for the negatives.
- PMID 8387502, Smrcka and Sternweis 1993: purified brain alpha q/11 (a mixture, so no gene is read from it) activates
  beta 3, beta 1 and, far less, beta 2; beta gamma activates all three.
- PMID 1309799, Wu et al. 1992: G alpha q and G alpha 11 raise inositol phosphates in transfected Cos-7 cells; G alpha
  z, oA, oB and transducin do not; membranes of G alpha q and G alpha 11 cells, not G alpha oA cells, give GTP gamma
  S-stimulated hydrolysis with purified PLC beta 1.
- PMID 1465134, Katz, Wu and Simon 1992: in cotransfection G beta gamma activates PLC beta 2 and not beta 1;
  receptor-mediated release of beta gamma from pertussis toxin-sensitive G proteins can activate the phospholipase.
- PMID 8125982, Jiang, Wu and Simon 1994: in COS-7 cells G alpha q, 11, 14, 15 and 16 activate PLC beta 4; no beta
  gamma combination tested does; the alpha subunit of transducin or of Gi2 gives no activation.
- PMID 7929227, Lee et al. 1994: purified PLC beta 4 is activated by the alpha subunit of Gq, not by transducin alpha,
  and not by G beta gamma.
- PMID 8383116, Park et al. 1993: purified components in lipid vesicles; beta gamma activates beta 1 2.5-fold, beta 2
  4-fold and beta 3 8.5-fold; the abstract reads signals through Go or Gi in brain as acting through beta gamma, mainly
  on PLC beta 3.
- PMID 8454637, Jhon et al. 1993: alpha q, alpha 11 and alpha 16 each activate beta 1, beta 3 and, far less, beta 2.
- PMID 16554409, Hains et al. 2006: G alpha 12/13 and Rho activate PLC epsilon in COS-7 cells; nothing on PLC beta 1.
- PMID 1322796, Berstein et al. 1992: purified PLC beta 1 is a GTPase-activating protein for Gq/11, which speeds the
  hydrolysis of bound GTP.
- PMID 11673450 (Siehler et al. 2001) came up in the G alpha 12/13 search and does not bear on these edges; not used.

The connector's replies are not saved by the connector. Saved copies of the same records: step 5.

## Step 5: saved copies, Europe PMC (18:12)

- `experiments/read_public_page.py` read two addresses on Europe PMC's REST service (`www.ebi.ac.uk`, search by
  `EXT_ID`, `resultType=core`), each answering 200, into `data/raw/public_pages/fable_2026-12-14_v5_slice_audit/`:
  `252fdea71c6d9e7f.txt` (48,235 bytes, 6 records, the audit's sources) and `f450ef2e35b063f6.txt` (90,745 bytes, 14
  records, this record's sources). The name of each file is the first 16 characters of its SHA-256; the address, time
  and full digest are in the `.txt.json` beside it.
- Europe PMC marks none of the 14 with a PubMed Central copy except PMID 23880553 (PMC3781385). No full text was read.
  No licence was verified (CLAUDE.md, "Models": verifying a licence runs on Opus).
- Next: the table.

## Step 6: history, the v0.4 release graph (after 18:12)

- `data/releases/v0.4/graph_full` (release created 6 October 2026), read as history and not as evidence about v5:
  35 G alpha into PLCB edges, all `activates` +1, the 27 pairs of the v5 slice and GNA14 and GNA15 each into all four;
  68 G beta or G gamma into PLCB edges (GNB1 to GNB5 and twelve G gamma genes, each into all four), all `activates` +1
  except GNB1 into PLCB1, `inhibits` -1.
- So what the full v5 graph is owed: the pairs out of GNA14 and GNA15, and every G beta and G gamma edge into PLCB.

## Step 7: the table and the record (after step 6)

- `g_protein_plc_beta_edge_evidence_2026-12-14.csv`, 27 rows: 7 supported, 1 weakly sourced, 14 contradicted, 5
  unsourced. Every status rests on abstracts.
- The record written section by section. Nothing in the graph, a build table or the code is changed.
- Next: the mechanical checks (each quotation in its saved source, each cited work in `docs/references.bib`), on Opus.
