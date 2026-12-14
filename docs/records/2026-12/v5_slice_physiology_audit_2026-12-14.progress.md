# Working log: the v5 graph checked against physiology on a slice of its edges (14 December 2026)

The log of `v5_slice_physiology_audit_2026-12-14.md` (CLAUDE.md, "Research passes keep their work on disk"). A
claude.ai session; readings and interpretation on Fable (`claude-fable-5-2`). Times are UTC. Steps 1 to 3 were logged
here after they were taken, from the session's own account of them; from step 4 on the log was kept as the work went.

## Step 1: the curated inputs, read at `main` `a19ce2f` (before 16:28)

- The session could not reach the build's disk, and the graph explorer's node and edge files are over the size its
  artifact tool reads. So the curated tables the graph is built from were read in a clone of the repository:
  `configs/admitted_receptor_g_alpha_coupling.csv`, `configs/g_protein_cyclase_edge_evidence.csv`,
  `docs/curated_presynaptic_receptors.csv`, `docs/curated_oxidant_targets.csv`, `docs/curated_oxidant_sources.csv`,
  `configs/curated_edge_sign_overrides.csv`, `mechanistic_pathway_learning/graph/membrane_potential.py` and
  `mechanistic_pathway_learning/graph/build_physiology_graph.py`, with decision rows 9.23, 9.121 and 9.156.
- The explorer's `graph_info`, split-population and edge-code files were read: 49,392 nodes for the v5 build.
- The 14 reversal potentials on the explorer's edge labels reproduce from the code's constants within 0.04 mV.
- Four candidates, each needing the built edges: the sign of peroxynitrite into ACO1; GABBR1 and GABBR2 absent from
  the admitted coupling table; ADORA2A on GABAergic terminals at -1 against a facilitation measured in globus
  pallidus; three ADRA1A rows whose source does not resolve the subtype.
- Sources read as abstracts through the PubMed connector: PMIDs 12044177, 11588177, 11306661, 12010779, 21401497 and
  15174080.

## Step 2: the export (16:28 to 16:45)

- The owner asked for a prompt to have the build session provide the files. The first prompt pushed the tables to a
  branch of the public repository; the owner asked whether that violates any licence. The repository's own records
  were read (`docs/data_sources.md`, decision 9.164, `mechanistic_pathway_learning/data_release.py`): OmniPath's
  per-resource licences are an open question for what the repository publishes, and the evidence tables hold rows the
  release script blanks. The session withdrew the branch route and the evidence tables.
- 16:45: the owner attached `schema.txt`, `counts.txt`, `slice_edges.csv` and `slice_nodes.csv`. The manifest and the
  audit scripts' outputs were not attached.

## Step 3: the slice measured (16:46 to about 17:00)

- 2,138 edges, 107 nodes. By evidence source: OmniPath 1,667, Reactome entity member 259, CollecTRI 67, Reactome 42.
- ACO1: 17 edges; peroxynitrite into the protein twice, `oxidatively_modifies` +1 (curated) and `inhibits` -1
  (BRENDA); one signed out-edge, `catalyzed_by` into `MAR04454`. Candidate confirmed.
- Coupling: GABBR1 into GNAI1 and GNAO1 and GABBR2 into GNAI1, `activates`; DRD2 and CHRM2 `couples_primary`. NPSR1
  and GRM8 with no edge into a G alpha; GRM4 with one `binds`. Candidate confirmed.
- Release: 24 `regulates_release` edges for seven receptors; ADORA2A -1 into GABA release; ADRA1A +1 into serotonin,
  GABA and glycine release. Both candidates confirmed as edges.
- Cyclases: 36 Gi/o edges at -1 and 9 Gs edges at +1; by the evidence table 6 contradicted and 19 unsourced among the
  36. Read decision 9.97: kept by ruling. The session's earlier expectation was wrong.
- Read `docs/records/2026-11/zero_coupling_receptors_2026-11-27.md` and decision 9.22: the zero-coupling receptors are
  recorded, with a retake on v5 owed. `docs/records/2026-11/curated_presynaptic_receptors_unverified.csv`: ADRA2C,
  GRM4, GRM7 and GRM8 are recorded as unverified candidates.
- New: 16 `activates` +1 edges from GNAI1, GNAI2, GNAI3 and GNAO1 into PLCB1 to PLCB4. Two abstracts read (PMIDs
  23880553, 1465133).
- Reported to the owner with four questions.

## Step 4: the owner's answers (18:04)

- "1 flip", "2 yes", "3 keep b/c the ROIs are going to be included in the next graph build", "4 yes please but i
  don't need to review them".
- `main` fast-forwarded to `c0fc4c7`; none of the files read in step 1 changed. CLAUDE.md and
  `docs/documentation_process.md` read in full.

## Step 5: saved copies of the six sources (18:12)

- Europe PMC, `EXT_ID` search with `resultType=core`, read with `experiments/read_public_page.py`:
  `data/raw/public_pages/fable_2026-12-14_v5_slice_audit/252fdea71c6d9e7f.txt`, 48,235 bytes, 6 records, status 200.
- A script found each of the six quotations of the record word for word in its saved abstract.

## Step 6: two rechecks while writing (after 18:16)

- Each of the 27 curated rows of the seven slice receptors has its edge with the row's sign (a script joined rows to
  edges by receptor and release reaction).
- **A statement in the report to the owner was wrong**: DRD2 has a `couples_primary` edge into GNAI2 as well as a
  `binds` edge; the report called it unsigned only. Corrected in the record, section 4.

## Step 7: the ruling applied (after step 6)

- `docs/curated_oxidant_targets.csv`: `effect_sign` of the peroxynitrite and ACO1 row from 1 to -1, by a replacement
  anchored on the row; no other byte of the file changes.
- Decisions 9.177 and 9.178 written, quoting each question and answer.
- Next: the bibliography entries, the check of each quotation and reference, and the commit messages, on Opus
  (CLAUDE.md, "Models").

## Step 8: the mechanical steps, on Opus (18:25 to 18:33)

- A pass on Opus built the 20 entries of `docs/references.bib` from the PubMed records (connector) and compared every
  field with the saved Europe PMC records. Disagreements, none settled silently: Europe PMC lists one author of PMID
  11588177 twice (the entry follows PubMed); PubMed gives PMC2278560 for PMID 11306661 and Europe PMC none (the entry
  carries it); seven Journal of Biological Chemistry DOIs are in Europe PMC alone.
- It found every quotation of the two records, the table, the two decision rows and the 20 notes word for word in its
  saved abstract or repository file, every path, decision id and section reference in place, and every count of the
  curated tables and of the new table reproduced. It could not check the numbers measured on the slice.
- It reported four points in the record of the phospholipase C beta edges, corrected there before the commit: seven
  Journal of Biological Chemistry papers and not six; four of the cyclase table's five statuses are used; "from bovine
  liver" is not in the Taylor et al. 1991 abstract and is removed; the Berstein et al. 1992 abstract is quoted once.
- The same pass wrote the two commit messages (CLAUDE.md, "Models").
- `experiments/generate_docs_index.py` gained two file-name patterns under "The physiology graph", so the docs index
  has a topic for the two records.
