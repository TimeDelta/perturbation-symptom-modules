# Progress log: Fable recheck of the KRAKEN assessment (26 December 2026)

Working log of the recheck of `kraken_source_overlap_2026-12-26.md`, run in the session itself on Fable 5.2
(`claude-fable-5-2`) after the owner switched the session's model and asked "Can you please double check now?". Each
step is appended when it is taken: what was read or measured, where the saved copy is, what it showed, the next step.

## Step 1. Quotations and page references (mechanical)

The owner's PDF (`data/raw/supplied_papers/pmid43225927_glen2026_kraken.pdf`) searched page by page with pypdfium2,
soft hyphens and U+FFFE removed. All eight quotations of the record and the bibliography note are word for word on the
pages named (3, 7, 10, 13, 15), as are the counts cited from page 8. The one "missing" quotation of the Opus check was
an extraction artifact: "predicate" is broken across a line on page 3. No text addressed to an AI assistant in the
paper (searched for six such phrases). Next: the 30 rows counted as already held.

## Step 2. The 30 sources counted as "already ingested, each pinned and licence-verified": WRONG AS STATED

Read each matching row of `docs/data_sources.md` (use, licence cell, pinned cell). The comparison script matched a
search term anywhere in the table, which finds a provider's name and says nothing of what the row holds. Found:

- Listed and not ingested: OMIM (clinical synopses, "to pin"), GWAS Catalog ("to pin"), SemMedDB ("optional").
- A different product of the same provider: `infores:go-cam` (causal activity models) and `infores:go-plus` were
  matched on "Gene Ontology", but the rows hold goa_human.gaf.gz and go-basic.obo.
- Held only in part: IntAct is a source row for its negative-interaction file alone; Reactome for 15 pathway SBML
  exports of release 97; GTEx for the v10 median TPM table.
- Queried services with no pinned release: UniChem, RxNav, FAERS through openFDA.
- Licence cells: several early rows state a licence with no quoted sentence and no "verified" (ChEBI, GO GAF, HGNC,
  UniProt, Orphadata product 6, SIDER, GTEx, UniChem, RxNav), so "licence-verified" does not hold for all either.

So the sentence in the record, the `docs/data_sources.md` row and the commit message is false and is corrected. The
deeper fault: a provider being a source here does not make KRAKEN's edges from that provider duplicates of what is
held (GTEx here is expression; in an aggregator it is typically eQTL edges). Source-level overlap flags where to look;
it does not measure assertion-level duplication. Next: does the metagraph snapshot hold per-source edge counts.

## Step 3. The metagraph snapshot holds edge counts per primary source

`data/raw/kraken_api_2026-12-26/14524beabcc2f4ca.txt` (the `/metagraph` answer already saved): keys
`primary_knowledge_sources`, `aggregator_knowledge_sources`, `knowledge_levels`, `agent_types`, `klat_joint`,
`meta_triples`, `source_versions`, `summary`. The per-source counts sum to the total, 120,705,263, so each edge has one
primary source. Measured:

- `infores:robokop-snpeff` 35,268,451 (29.22%) and `infores:gtex` 18,540,748 (15.36%): 53,809,199 edges, 44.58% of the
  graph, equal to the meta-double SequenceVariant to Gene. `infores:gtex` equals the meta-triple SequenceVariant
  `affects` Gene to the edge, so KRAKEN's GTEx content is variant-to-gene (eQTL) edges, not the expression table this
  project holds. The paper's "about 54 million computational predictions" are these (agent type computational_model
  53,837,883). They are not text mining: text_mining_agent is 4,897,818 edges, 4.06%.
- `infores:pdsp` 734, `infores:pdsp-ki` 59, `infores:wombat-pk` 1,769, `infores:drugmatrix` 99. `infores:drugcentral`
  is aggregator for 1,927 edges = 1,769 + 99 + 59 exactly. So these are the activity rows DrugCentral attributes to
  those sources, not the PDSP Ki database, and this project holds DrugCentral's drug.target.interaction file. TO CHECK
  in that file. The Opus record named PDSP as the leading candidate: wrong in scale and probably already held.
- `infores:drugbank` 2,975,291 edges. CLAUDE.md: "DrugBank refused automated reading and is not used as a source." The
  Opus record put it in the candidate pool. It belongs in a class of its own: excluded here by ruling.
- As primary: `infores:robokop-kg` 5,424,755, `infores:rtx-kg2` 401,458, `translator-kg-open` 178,591 (6,004,804,
  4.97%); `infores:hetionet` 910,229; `infores:ubergraph` 10,031,065 (ontology closure).
- As aggregator: robokop-kg 67,003,778; rtx-kg2 27,238,999; translator-kg-open 19,180,306; kraken 4,357,560; agrkb
  130,505; multiomics-drugapprovals 70,184; diseases 3,943; drugcentral 1,927.
- `source_versions` gives translator-kg-open 2026_07_19: the service agrees with the build configuration, so of three
  statements of that version only the paper's Table 1 says 2026_07_05.

Next: what the repository already records about the candidate sources (decisions, alternative_sources.md).

## Step 4. What the repository already records about the "candidate" sources: the Opus pass never looked

`git grep` over docs, configs, experiments and scripts (the Opus pass read `docs/data_sources.md` alone):

- PDSP: `docs/off_target_scoping.md` line 20, DrugCentral's file holds "rows from ChEMBL, DrugMatrix, PDSP, IUPHAR,
  WOMBAT-PK and drug labels"; `experiments/scope_off_target_binding.py` already tracks `DrugCentral:PDSP`.
  `docs/label_source_review.md` line 888 already assessed "DrugBank, PDSP Ki database, Drug Target Commons": licence
  unverified (pdsp.unc.edu "unreachable through the proxy's certificate chain", line 2783, a connection failure and
  for the owner to open), and "PDSP's values already reach the study through DrugCentral (356 rows over 57 drugs)".
  So the Opus record's leading candidate was already assessed here, and KRAKEN's 793 PDSP edges are the same route.
- LINCS: `docs/label_source_review.md` line 1766, "KnockTF 2.0 and LINCS L1000, and all three addresses tried refuse
  automated readers". Already tried.
- BindingDB: `docs/label_source_review.md` line 2787 reports its download pages' text addressed to an AI assistant;
  `docs/records/2026-11/literature_bias_2026-11-20.md` compares its share of actives with ChEMBL's and GtoPdb's.
- Hetionet: `docs/alternative_sources.md`, nodes fetched 3 October 2026, "identifier bridge only (Entrez to symbol);
  superseded by HGNC"; edges not obtainable then.
- DrugBank: `docs/alternative_sources.md`, a 2016 third-party parse kept as "a candidate secondary source", "not
  excluded on license grounds", unused in version 1; CLAUDE.md, "DrugBank refused automated reading and is not used
  as a source". Not a fresh candidate, and not one for the session to propose.
- `docs/alternative_sources.md` states the test a substitute has to pass: "What still decides against a substitute is
  currency, provenance or redundancy", and it set aside two OmniPath-derived aggregates because "neither records the
  OmniPath query date or the per-edge source resources or PubMed references, so edge-level evidence grading (section
  4.3) is not possible from them". KRAKEN does record a primary source and publications per edge: in its favour.
- `docs/records/2026-10/knowledge_graph_practices_review.md` (17 October 2026) already read Hetionet, PrimeKG, SPOKE,
  BioCypher, KGX and the Biolink knowledge-level and agent-type enumerations against this build.

## Step 5. How this project already counts evidence (the owner's actual question)

- `docs/records/2026-10/soft_priors.md` section 2: "Record-level deduplication ... `record_key` counts a pair's
  support by PMID where the report cites one, else by source record, so two arms of one trial, or one paper in two
  sources, are one record"; "the cap defaults to 2 and the exponent to 0.5: the second record multiplies the weight by
  1.41, the fiftieth adds nothing"; "One class decides a pair"; no prior on a labelled pair.
- `docs/records/2026-10/edge_priors.md` section 2: an edge's records are "distinct PubMed ids" per family.
- `knowledge_graph_practices_review.md` section 1: "Counting distinct PubMed ids is CollecTRI's rule".

So the guard the Opus reply proposed "to write regardless" exists already. What overlap can do under these rules is
bounded: a duplicate with the same PMID counts once; a duplicate with no PMID counts as a second source record and
can lift a pair from one record to two, a factor of 1.41 on a soft prior, and nothing beyond two. The Opus record's
"four leak paths" described KRAKEN's internals and never asked what they would do under this project's own counting.

Next: the service itself. OpenAPI schema, then /canonicalize on the owner's own example, /qualifiers for negation.

## Step 6. The service: negation, and canonical merging tested on this project's own constructs

Saved in `data/raw/kraken_api_2026-12-26/` (GETs with `experiments/read_public_page.py`; POSTs with the new
`experiments/query_kraken_service.py`, which uses that reader's robots rule and pacing and saves each query beside its
answer): openapi.json b73dbac68f465b85, /qualifiers fe692ce18c4c605b, /traversal-options c1ef681ba3a00696,
/canonicalize 51c0b6548abce75e, /get-nodes 3420a3a758b4e2f4.

- `/qualifiers` lists 18 qualifier keys and none is a negation. `object_direction_qualifier` takes six values for two
  directions: decreased, increased, upregulated, downregulated, upregulates, downregulates. So sign is recoverable by a
  six-entry map where a direction is given; "not uniformly recoverable" in the Opus record overstated it.
- `/canonicalize` on the 67 identifiers (42 HPO, 25 MeSH) of the 41 fine constructs of
  `docs/symptom_crosswalk_fine.csv`: all resolve, to 52 canonical nodes (20 OMIM:MTHU, 16 MONDO, 13 HP, 3 MESH).
  * The owner's own example is NOT merged: HP:0001249 (intellectual disability) resolves to MONDO:0001071 and
    HP:0100543 (cognitive impairment) to OMIM:MTHU002903. The Opus reply said canonical merging was "directly adverse"
    to keeping those two apart. Refuted for that pair.
  * No canonical node pools two of the project's constructs by a false equivalence. Two nodes receive identifiers of
    two constructs, and both are this project's own table listing the MeSH descriptors Delusions and Hallucinations
    under `psychosis` as well as under their own constructs.
  * But 11 of the 42 HPO symptom terms resolve to a MONDO disease node (`/get-nodes`): Psychosis to "psychotic
    disorder", Depression to "depressive disorder" (31 equivalent ids, 10 of them MedDRA, and both MeSH Depression
    and MeSH Depressive Disorder), Compulsive behaviors to "obsessive-compulsive disorder", Disinhibition to "impulse
    control disorder", Parkinsonism to "parkinsonian disorder", and Bulimia to "binge eating disorder", which is a
    different diagnosis; the other five keep the symptom's name typed as a disease (anxiety, intellectual disability,
    insomnia, tardive dyskinesia, orofacial dyskinesia). So the hazard is real in a narrower form than the Opus record
    argued: symptom and diagnosis share one node for about a quarter of the terms, so a diagnosis-level association
    and a symptom-level one cannot be told apart on that node.

Next: real edges between a compound and its target, for parallel edges, provenance and publications.

## Step 7. One compound and one target: the 35 edges joining haloperidol to DRD2

`/one-hop` from CHEBI:5613 to NCBIGene:1813, mode full (answer b1c90..., saved with its query). The service resolves
them to `RM:0031239` (a RefMet id as the canonical id of haloperidol, 47 equivalent ids) and `HGNC:3023` (categories
Gene and Protein in one node, with UniProtKB P14416 and the TrEMBL entry F8VUV1). 35 edges, 17 primary sources.

- One curated record, three edges: the three `infores:gtopdb` edges cite the same five PMIDs. Two are `affects` with
  activity decreased, one from robokop-kg without a mechanism qualifier and one from translator-kg-open with
  `antagonism`; the third is `directly_physically_interacts_with`. So the Opus record's path (c) is demonstrated: two
  aggregators encode one assertion of one source differently and the merge tuple keeps both. Where the encodings
  agree the merge works: the `infores:drugcentral` edge lists both robokop-kg and rtx-kg2 as aggregators.
- Provenance taken at two levels: an `infores:drugcentral` edge (aggregators robokop-kg, rtx-kg2) beside two
  `infores:wombat-pk` edges whose aggregators are drugcentral and translator-kg-open. One pipeline names DrugCentral
  as primary, another names the source DrugCentral took the row from.
- Integrators as primary sources for the pair: `infores:hetionet` (no publication, knowledge level not_provided),
  `infores:pharos`, `infores:dgidb`, `infores:drug-repurposing-hub`.
- Publications: 366 mentions summed over the 35 edges; 239 summed over the 17 sources; 148 distinct (143 PMIDs).
  83 of the 85 publications on the Pharos edges are also on the BindingDB edges. 11 of the 35 edges carry none.
  So counting edges inflates this pair 2.5 times and counting sources 1.6 times, and this project's own rule
  (distinct PMIDs) is what removes it. The exposure left is the 11 edges without a publication.
- Contradictory direction inside one source: `infores:chembl` holds activity decreased (antagonism, inhibition,
  inverse_agonism) and activity increased (agonism, partial_agonism) for this pair, each with one PMID, agent type
  automated_agent, knowledge level knowledge_assertion; `infores:drugmechdb` holds `regulates` with direction
  "upregulates". Every other source says decreased. This project resolves ChEMBL action conflicts by hand
  (`configs/chembl_action_conflict_resolutions.csv`).
- Forms merged into the compound node: KEGG D00136 haloperidol, D08035 "Haloperidol lactate" and D01898 "Haloperidol
  decanoate (JAN/USP)" (rest.kegg.jp, 7988ba5c111bf7fd and ac950d7523bf305b), the depot ester.
- Currency: of the node's three ChEMBL compound ids, CHEMBL4872303 and CHEMBL4879065 answer 404 at ChEMBL's molecule
  service and "status": "INACTIVE" at its id lookup (8cd1433db958ba2a, e8f9b7b82963f2ea); CHEMBL54 is haloperidol.

Next: a compound and a symptom, the kind of pair this project's labels are made of.

## Step 8. One compound and three symptom nodes: where the owner's concern is demonstrated

`/one-hop` from CHEBI:5613 to MONDO:0010096, MONDO:0005485 and HP:0001300, mode full (saved with its query; the
record of the query is the `.txt.json` beside it). Resolved to 'tardive dyskinesia' (9 edges), 'psychotic disorder'
(10 edges; the node HP:0000709 Psychosis resolves to) and 'parkinsonian disorder' (8 edges; HP:0001300 resolves to).

- SIDER twice on every one of the three pairs: `causes` through robokop-kg (knowledge level not_provided) and
  `has_side_effect` through translator-kg-open (knowledge_assertion, manual_agent). Neither carries a publication.
  One label event of a source this project already holds as its E2 labels, as two edges, with no PMID for the
  distinct-PMID rule to collapse. `infores:sider` has 271,625 edges in all; against the 153,663 rows of the SIDER 4.1
  side-effect table `docs/alternative_sources.md` records that is 1.77 edges a row, consistent with the doubling
  being general. Not measured beyond the three pairs.
- DrugCentral's indication twice on 'psychotic disorder': `treats` (robokop-kg, translator-kg-open) and
  `applied_to_treat` (rtx-kg2).
- On 'psychotic disorder' the compound both treats the node (DrugCentral, FAERS `applied_to_treat`, the Clinical
  Trials KG) and causes it (SIDER, FAERS `has_adverse_event`): the indication, which is a diagnosis, and the label
  event, which is a symptom, meet on the one fused node. That is the confounding this project's one accepted bias
  correction removes, and the fused node is where a reader would find the match.
- Text mining asserts both directions: `infores:semmeddb` holds `causes` (20 PMIDs) and
  `treats_or_applied_or_studied_to_treat` (13 PMIDs) for haloperidol and tardive dyskinesia, and the same pair of
  predicates for parkinsonian disorder (20 and 5).
- Publications: none on any SIDER, FAERS, DrugCentral, MED-RT or Clinical Trials KG edge of the three pairs; all 90
  publication mentions are on the text-mined and CTD edges and all are distinct within their pair.

So for label-like evidence the duplicate carries no PMID, and a report taken from KRAKEN would have to be keyed on
(primary source, pair), never on the edge or the predicate. Next: the build code, for negated statements.

## Step 9. The authors' build code, for what the paper does not say

Read in github.com/Phenome-Health/kraken at commit 3088613bf03208a8190e4c04d0efd1a9eb4c66c2 (MIT), through the GitHub
connector: `src/kraken/schema.py`, `src/kraken/integrate.py`, `src/kraken/harmonizers/base.py`, `robokop.py`,
`translator_kg_open.py`, `docs/entity_resolution_process.md`, `CHANGELOG.md`, `.release-please-manifest.json`.

- Negation, settled from the code and not from the paper's silence: `base.py`, "Drop edges asserting a negation
  (negated=true). KRAKEN has no way to represent negation, so ingesting such an edge would wrongly read as a positive
  assertion. Applies to all sources" (`drop_negated_edges: bool = True`). `schema.py` has no negation property.
  So the Opus record's statement holds, and upstream negated statements are dropped, not turned positive.
- The merge key, from `schema.py`: `in_key=True` on subject, object, predicate, qualifiers and
  primary_knowledge_source, as the paper says. `integrate.py`: "Because aggregator_knowledge_source is not part of the
  key, the same assertion arriving via different aggregators (e.g. kg2 and robokop) collapses into one edge".
- `infores:robokop-kg` as a primary source is not lost provenance: `robokop.py` creates an allele-to-position edge for
  each allele with `primary_ks=self.source_infores`, commenting "ROBOKOP asserted the pairing (as a node equivalence);
  how it was derived isn't recorded". So the Opus record's path (a), six identifiers in both namespaces, is not a leak
  for robokop-kg, nor for DrugCentral, DISEASES or the Drug Approvals KG, which are primary for what they curate and
  aggregator for what they pass on. What `infores:rtx-kg2` (401,458) and `translator-kg-open` (178,591) are primary
  for was not established.
- A third second-hand exclusion beside the two config flags: `robokop.py`, `source_exclusions = {"infores:ubergraph"}`,
  "HUGE (60m edges) and we get it from Translator KG anyway".
- Entity resolution (`docs/entity_resolution_process.md`): "A gene and the protein it encodes in one species are one
  entity, so those clusters are rejoined"; "Ids whose names match also get linked"; step 8, "duplicate edges if
  necessary (like for kg2, which can have multiple original subj/obj per edge)"; "Babel cliques do mix two species".
  `translator_kg_open.py`: Node Normalizer cliques are "some broad enough to bridge distinct entities (e.g. a
  glycolipid class fused with its sphingomyelin member)". `integrate.py` records a "417,750-edge group (thousands of
  wrongly-merged pathways, all pointing at the same object)".
- `CHANGELOG.md`: "add clustering ER rough draft implementation" under 2.2.0 (2026-09-18) and "decrease name sim
  weight, seed splitting with babel labels" under 2.3.0 (2026-09-28); "skip negated edges" under 2.1.0. The paper's
  Methods say entities are resolved "using the equivalence information provided by the sources themselves" and its
  Discussion that entity resolution "is being rebuilt around clustering over identifiers, names, and structural
  descriptors". A disagreement between the paper and the code's changelog, recorded and not settled.

Next: rewrite the comparison script's classes on these findings, write the derived tables, correct the record.

## Step 10. LINCS in KRAKEN, and the state of two rules the first text cited from memory

- `/one-hop` from CHEBI:5613 with `primary_knowledge_source` equal to `infores:lincs`, first five results, mode full
  (f82239b087663613): `regulates` edges with a direction qualifier and no effect size, cell line, dose or publication.
  For haloperidol and CDC20 two LINCS-attributed edges give opposite directions, one with `infores:hetionet` as the
  aggregator inside robokop-kg's attribute block. `docs/label_source_review.md` section 16.3 (12 October 2026) wanted
  LINCS for "a measured transmission magnitude"; these are not that.
- `/traversal-options` (c1ef681ba3a00696): the default ranking preset, `established`, weights the evidence axis 0.5.
- Repository state, read on `origin/main` at ff9c7b67 after `git fetch` (no reset: the working tree held this
  recheck). Amendment item 46 (registered 20 December 2026; decision 9.124's status cell: "registered 20 Dec as item
  46, not built"): "no label is masked, dropped or relabelled for matching an indication", and it "supersedes ruling
  (4) of decision 9.96 for indication-matching labels, which made removing such labels the only accepted bias
  correction". The first text called that removal "the one bias correction this project accepts". Stale, taken from
  the session's memory. Decision 9.58 holds the ruling the first text paraphrased without citing: "The symptom
  constructs go to the finest level the sources support; merging is an output of the model, not an input".
- `evidence/soft_priors.py` `record_key` on main: the PMID where the report cites one, else source and source record
  id, else the report id. `experiments/run_main_model.py`: `--soft-prior-strength` defaults to 0, "the default, and
  the registered model". So the soft-prior arm is off in the registered model.
- `docs/evidence_reports_spec.md` section 2: a label's grade counts "independent_case_series_count = distinct disease
  entries among positive reports". A count of distinct entries is defeated by an identifier renamed on the way in.

## Step 11. The tables, and the authors' code saved as every other source is

- `source_standing.py` rewritten: each standing that makes a claim about this repository names the file and the words
  it rests on and the script refuses to run without them. It caught one of its author's own misquotations on its first
  run (the Access cell of the SemMedDB row). Result: 23 sources that are rows here in comparable form, 4,912,697
  edges, 4.07%.
- `service_tests.py` writes `construct_canonicalization.csv` (67 rows), `pair_edges.csv` (68 rows) and
  `saved_answers.csv` (28 rows) from the saved answers. No MedDRA term is written.
- The nine files of the authors' repository were saved from raw.githubusercontent.com at commit 3088613 with
  `experiments/read_public_page.py`; their byte counts equal those the GitHub connector listed. `LICENSE` reads "MIT
  License" (df6d6496e81e0d60).

## Step 12. The record rewritten, and every quotation checked

The record was rewritten in place (it had not been pushed) with a section listing fourteen statements the recheck
found wrong. A script then searched for each of its 65 quoted passages in the paper, this repository, the saved
answers and code, and the first text: all found but three, which are text between two separate quotations and not
quotations. Six passages the first draft of the rewrite quoted loosely were corrected to the source's words
(the edge-evidence docstring, the paper's "54 million", the substitute test's closing words, and three statements of
the first text). The bibliography note and the `docs/data_sources.md` row were rewritten to the rechecked account.

## Step 13. Where the scripts live, and the commit

The query script and the comparison script were first written under `experiments/` (as steps 6 and 11 name them) and
were then moved into the record's folder, `kraken_source_overlap_2026-12-26/`, as `query_service.py` and
`source_standing.py`, beside `service_tests.py`: they serve this record alone and no stage of the pipeline. `main`
moved by two commits during the recheck (22c383b8 and ff9c7b67, the study sheet's date rule); the unpushed first commit
was rebased onto it and replaced by one commit holding the rechecked text, so the first text never reaches `main`.

## Step 14. A claim of the rewrite that had not been tested: where the `infores:pdsp` edges come from

Proofreading the rewritten record found it asserting that the 734 `infores:pdsp` edges are DrugCentral's rows. Only the
59 `pdsp-ki` edges were covered by the count identity of step 3. Tested: `/one-hop` from haloperidol, clozapine and
quetiapine with the primary source in (`infores:pdsp`, `infores:pdsp-ki`), twelve results, mode full
(56d8a4d99856e8f6). 22 edges, all `infores:pdsp`, all listing `infores:robokop-kg` as their one aggregator, and all
naming `infores:drugcentral` as aggregator inside ROBOKOP's attribute block, with `original_subject` a DrugCentral
identifier and `affinity_parameter` pKi. So the claim holds, on a sample. Two further things it showed: KRAKEN's
aggregator list names the graph it took an edge from and not the aggregators that graph named, and all 22 are `affects`
edges with activity decreased, a direction put on a binding constant. Both are added to the record (sections 4.2 and
6), and `pair_edges.csv` gains the column `aggregators_named_in_attributes` and these 22 rows.

## Step 15. Proofreading the rewrite against what was seen

Four statements of the rewrite claimed more than was observed and were narrowed:

- Section 4.3 said four of the six identifiers in both namespaces were correct provenance. Seen on an edge: DrugCentral
  (both roles, the haloperidol pair) and the Drug Approvals KG (aggregator of the FAERS `applied_to_treat` edges).
  Read in the code: `infores:robokop-kg`. DISEASES was inferred from what it is, and is now said to fit its own
  description (the title of the paper's reference 36) with neither role looked at on an edge.
- The same section gave all 5,424,755 edges `infores:robokop-kg` is primary for as allele-to-position edges. The
  harmonizer writes those as `member_of` between two sequence variants, and the metagraph counts that meta-triple at
  5,129,470. What the other 295,285 are was not established.
- Section 6 gave agent type `automated_agent` for all five ChEMBL direction statements on haloperidol and DRD2. The
  inverse_agonism edge is `manual_agent`; the two "increased" edges are automated.
- Section 5.2 called the decanoate "the monthly depot ester" and said the ester "is not the parent" for this project's
  purposes. Neither was read today. It now says what KEGG's entries say, a parent, a salt and an ester on one node,
  and names the two tables this project keeps per compound.
- Section 9.3 said the PDSP address is "still" on the owner's list. A search of `main` finds no later record of it
  being read, and the text now says that and no more.

Final state: 29 saved answers and files; `pair_edges.csv` 90 rows; the documentation tests and the full suite are run
after the generated pages are written again.
