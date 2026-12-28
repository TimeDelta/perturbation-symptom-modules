# KRAKEN assessed as a source for this project: what it holds, how it overlaps, and what its duplicates do under this project's counting (26 December 2026)

Status: a record of an assessment. Nothing here is built or ruled: no code of the data layer, no `configs/`, no entry
of `docs/open_decisions.md`, and no source is adopted or declined, which is the owner's to do (section 9).

It was written twice on one day. The owner supplied the paper and asked whether KRAKEN is of use here and how it would
be integrated, with one stated concern: "data overlap and double counting sources". A first text was written on Opus
under the owner's waiver ("Yes please", given after the session had named the Fable rule of CLAUDE.md "Models" and its
own model; the session's model was reported as `claude-opus-5-6` and as `claude-opus-5` at different points). The owner
then switched the session to Fable 5.2 (`claude-fable-5-2`, no fallback) and asked "Can you please double check now?".
**This is the rechecked text, and the recheck overturned much of the first one.** The first text was committed locally
and never pushed; section 8 lists what the recheck changed, so the corrections are on the record. The recheck was run
in the session itself, and its working log is `kraken_source_overlap_2026-12-26.progress.md` beside this file.

Statements about what this repository holds or has decided rest on `origin/main` at `ff9c7b67` (26 December 2026).

The subject is KRAKEN (`glen2026kraken`, doi:10.1093/nar/gkag1113), an aggregator knowledge graph served at
app.krakenkg.com through a web interface, a REST API and an MCP server.

1. The answer in brief (section 1).
2. What was read (section 2).
3. What KRAKEN is made of, by edges, and where each source stands here (section 3).
4. Duplicates on real edges, and what they do under this project's counting (section 4).
5. Node identity: symptoms, compounds, genes (section 5).
6. Sign and negation (section 6).
7. Against this project's own test for a substitute source (section 7).
8. What the recheck changed (section 8).
9. For the owner (section 9).

## 1. The answer in brief

- **Not worth integrating, in whole or in part.** Nothing KRAKEN holds answers a need this project's documents name.
  What bears on the graph is already a source here, was already assessed here, or is an integration of those.
- **The owner's concern is real inside KRAKEN and is demonstrated on its edges**: one curated record as three edges,
  one label event as two, 366 publication mentions where 148 publications are distinct (section 4).
- **This project's own counting already removes most of it**, since it counts distinct PubMed ids. What it does not
  remove is a duplicate that carries no PubMed id, which is every label-like edge examined, and a count of distinct
  entries is defeated by KRAKEN's renamed identifiers unless they are mapped back (section 4.5).
- **By edges KRAKEN is not what the first text said.** Sources this project holds in comparable form supply 4.07% of
  its edges. 44.58% are variant-to-gene annotation (section 3).
- **Its nodes are unsafe as identities here**: a quarter of this project's HPO symptom terms resolve to a disease
  node, a compound's node holds its salt and its ester, and a gene and its protein are one node by design (section 5).

## 2. What was read

- The paper: the owner's supplied PDF (`data/raw/supplied_papers/pmid43225927_glen2026_kraken.pdf`, pinned by SHA-256
  beside it). Each quotation below was found word for word on the page named, by a page-by-page search.
- The service, 26 December 2026: 13 answers, saved under `data/raw/kraken_api_2026-12-26/`, which git does not hold,
  each with its address, time and SHA-256. GET answers were read with `experiments/read_public_page.py`; POST queries
  were sent with `query_service.py` in this record's folder, which uses that reader's robots rule and pacing and saves
  each query beside its answer. Seven answers of other hosts are in the same directory: Europe PMC, Crossref,
  ChEMBL's molecule and identifier-lookup services, and KEGG's REST service.
- The authors' build code: github.com/Phenome-Health/kraken at commit 3088613bf03208a8190e4c04d0efd1a9eb4c66c2, MIT
  by its own `LICENSE` file. Read through the GitHub connector, then saved from raw.githubusercontent.com at that
  commit with `experiments/read_public_page.py`, the byte counts equal: `config/build_config.yaml`,
  `src/kraken/schema.py`, `integrate.py`, `harmonizers/base.py`, `robokop.py`, `translator_kg_open.py`,
  `docs/entity_resolution_process.md`, `CHANGELOG.md` and `LICENSE`. `saved_answers.csv` in this record's folder
  indexes all 29 saved answers and files.
- This repository, which the first text read one file of: `docs/data_sources.md`, `docs/alternative_sources.md`,
  `docs/label_source_review.md`, `docs/off_target_scoping.md`, `docs/evidence_reports_spec.md`,
  `docs/records/2026-10/soft_priors.md`, `edge_priors.md` and `knowledge_graph_practices_review.md`, decisions 9.58,
  9.96 and 9.124, amendment item 46, `mechanistic_pathway_learning/evidence/soft_priors.py` and
  `graph/edge_evidence.py`, and `docs/symptom_crosswalk_fine.csv`.

The tables behind the numbers are in the folder `kraken_source_overlap_2026-12-26/`, written by its two scripts:
`primary_source_standing.csv` (`source_standing.py`), and `construct_canonicalization.csv` and `pair_edges.csv`
(`service_tests.py`). `source_standing.py` names, for each claim it makes about this repository, the file and the words
the claim rests on, and refuses to run when the file no longer holds them.

## 3. What KRAKEN is made of, and where each source stands here

KRAKEN v2.3.0 holds 26,463,841 nodes and 120,705,263 edges. Its `/metagraph` answer counts the edges of each of its
121 primary knowledge sources, and the counts sum to the total, so each edge has one primary source.

| Where the source stands here | Sources | Edges | Share |
|---|---|---|---|
| A row of `docs/data_sources.md` names it, with a file, a release or a dated query | 23 | 4,912,697 | 4.07% |
| A row names it, and what the row holds is another product than KRAKEN's edges | 4 | 20,616,062 | 17.08% |
| Reaches this project inside another source's file | 4 | 2,661 | 0.00% |
| A row names it and marks it as not yet ingested | 3 | 2,575,804 | 2.13% |
| Assessed here before 26 December 2026 and not adopted | 4 | 7,351,971 | 6.09% |
| Not a source here | 39 | 25,956,704 | 21.50% |
| Variant annotation (SnpEff) | 1 | 35,268,451 | 29.22% |
| Generated by a graph, or attributed to the graph that carried it | 6 | 16,303,119 | 13.51% |
| Ontology, terminology or identifier source | 37 | 7,717,794 | 6.39% |

**Nearly half the graph is variant annotation.** `infores:robokop-snpeff` (35,268,451) and `infores:gtex` (18,540,748)
are 53,809,199 edges, 44.58%. The GTEx count equals the meta-triple SequenceVariant `affects` Gene to the edge, so
KRAKEN's GTEx content is variant-to-gene edges and not the expression table this project holds from GTEx. These are the
paper's roughly 54 million computational predictions (page 8; agent type `computational_model`, 53,837,883). They
are not text mining, which is 4,897,818 edges, 4.06% (agent type `text_mining_agent`).

**A provider being a source here does not make its KRAKEN edges duplicates of what is held.** The second row is where
that was established: GTEx as above; IntAct, of which this project's row is the negative-interaction file alone, while
KRAKEN drops negated statements (section 6); and the Gene Ontology, whose rows here hold the annotation file and
go-basic.obo, not the causal activity models and the cross-ontology edition KRAKEN names apart.

**The rows marked as not yet ingested** are OMIM ("to pin"), the GWAS Catalog ("to pin") and SemMedDB ("optional"). The
first text counted all three as held, pinned and licence-verified.

### 3.1 The sources the first text offered as candidates were already known here

| Source | KRAKEN edges | What this repository already records |
|---|---|---|
| PDSP (`infores:pdsp`, `infores:pdsp-ki`) | 734 and 59 | `docs/label_source_review.md` assessed the PDSP Ki database on 12 October 2026: "PDSP's values already reach the study through DrugCentral (356 rows over 57 drugs)". Its own page was "unreachable through the proxy's certificate chain", a connection failure and not a refusal, and is listed for the owner to open |
| WOMBAT-PK, DrugMatrix | 1,769 and 99 | `docs/off_target_scoping.md`: DrugCentral's file holds "rows from ChEMBL, DrugMatrix, PDSP, IUPHAR, WOMBAT-PK and drug labels" |
| LINCS | 544,970 | `docs/label_source_review.md`, section 16.3, 12 October 2026: "KnockTF 2.0 and LINCS L1000, and all three addresses tried refuse automated readers", wanted for measured effect sizes and "left for the owner to open" |
| BindingDB | 2,921,481 | Its download pages were read on 12 October 2026 and their text addressed to an AI assistant was reported; `docs/records/2026-11/literature_bias_2026-11-20.md` compares its share of actives with ChEMBL's. Never made a source |
| Hetionet | 910,229 | `docs/alternative_sources.md`: nodes fetched 3 October 2026, "identifier bridge only (Entrez to symbol); superseded by HGNC" |
| DrugBank | 2,975,291 | `docs/alternative_sources.md`: a 2016 third-party parse, "not excluded on license grounds", unused in version 1. CLAUDE.md: "DrugBank refused automated reading and is not used as a source" |

So KRAKEN's PDSP, WOMBAT-PK and DrugMatrix edges are rows of DrugCentral, the source this project holds its own copy
of (release 2021_09_01); the two copies were not compared row for row. The 22 `infores:pdsp` edges sampled, for
haloperidol, clozapine and quetiapine, each name `infores:drugcentral` as their aggregator inside ROBOKOP's attribute
block and a DrugCentral identifier as their original subject. `infores:drugcentral` is the listed aggregator of 1,927
edges, and 1,769 + 99 + 59 is 1,927, the WOMBAT-PK, DrugMatrix and `pdsp-ki` counts. They are activity rows: the first
reply's suggestion that WOMBAT-PK might supply acid dissociation constants was wrong.

**LINCS in KRAKEN is not what this project wanted from LINCS.** The five results sampled for haloperidol are
`regulates` edges with a direction and nothing else: no effect size, no cell line, no dose, no publication. For one
pair of the sample, haloperidol and CDC20, two LINCS-attributed edges give opposite directions, one of them carried
through Hetionet. `docs/label_source_review.md` wanted "a measured transmission magnitude", which these are not.

### 3.2 What is left in "not a source here"

Seven sources are 83.7% of that class: PathWhiz (8,964,361), Bgee (5,232,785), HMDB (2,382,640), the PGS Catalog
(1,507,105), the Translator text-mining provider (1,370,709), DISEASES (1,175,441, text mining) and STRING (1,103,152).
Pathways and stoichiometry here come from Human-GEM and Reactome, brain expression from GTEx, the Human Protein Atlas
and the single-nucleus atlases, and signed signalling from OmniPath. The session's appraisal, on Fable, is that none of
the 39 answers a need this project's documents name. The authors' code records that one merge group held "thousands
of wrongly-merged pathways, all pointing at the same object" (`integrate.py`); it does not say which source's.

## 4. Duplicates on real edges

### 4.1 What the merge does

Edges are merged when they share "the same subject, predicate, object, primary knowledge source, and qualifiers" (paper,
page 3); `schema.py` marks exactly those five properties `in_key=True`. `integrate.py`: "Because
aggregator_knowledge_source is not part of the key, the same assertion arriving via different aggregators (e.g. kg2 and
robokop) collapses into one edge". Where two aggregators encode an assertion alike this works, and it is seen working:
the `infores:drugcentral` edge joining haloperidol to DRD2 lists both `robokop-kg` and `rtx-kg2` as aggregators.

### 4.2 Where it does not, each case seen on an edge

All of this is in `pair_edges.csv`: the 35 edges joining haloperidol to DRD2, the 27 joining it to three symptom
nodes, and two samples of LINCS and PDSP edges.

1. **One record of one source, several encodings.** The three `infores:gtopdb` edges for haloperidol and DRD2 cite the
   same five PubMed ids. Two are `affects` with activity decreased, one through `robokop-kg` with no mechanism qualifier
   and one through `translator-kg-open` with `antagonism`; the third is `directly_physically_interacts_with`. The
   qualifiers differ, so the keys differ. The paper states the policy: "both are retained unreconciled" (page 13).
2. **One label event, two edges, no publication.** On all three symptom nodes SIDER appears twice: `causes` through
   `robokop-kg` and `has_side_effect` through `translator-kg-open`. Neither carries a publication. DrugCentral's
   indication is likewise `treats` and `applied_to_treat` on one node. `infores:sider` has 271,625 edges in all; against
   the 153,663 rows of the processed SIDER 4.1 side-effect table that `docs/alternative_sources.md` records
   (`dhimmel/side-effects.tsv`) that is 1.77 edges a row, which is consistent with the doubling being general and was
   not measured beyond the three pairs.
3. **Provenance taken at two levels, and flattened.** Beside the `infores:drugcentral` edge stand two
   `infores:wombat-pk` edges whose aggregators are `drugcentral` and `translator-kg-open`. One pipeline names
   DrugCentral as the primary source of a DrugCentral row and another names the source DrugCentral took it from, so the
   two cannot merge. And the listed aggregators are the graph KRAKEN took an edge from, not the aggregators that graph
   named: all 22 PDSP edges sampled list `robokop-kg` alone, with DrugCentral only inside ROBOKOP's attribute block, as
   Hetionet is for one of the LINCS edges (`pair_edges.csv`, column `aggregators_named_in_attributes`).
4. **Integrations recorded as primary sources.** For the one pair, `infores:hetionet` (no publication, knowledge level
   `not_provided`), `infores:pharos`, `infores:dgidb` and `infores:drug-repurposing-hub` each hold edges beside the
   sources they draw on. 83 of the 85 publications on the Pharos edges are also on the BindingDB edges.
5. **By design in entity resolution.** Step 8 of `docs/entity_resolution_process.md`: "duplicate edges if necessary
   (like for kg2, which can have multiple original subj/obj per edge)".

KRAKEN's own ranking reads these as support. Its second axis is "an evidence proxy, based on the number of parallel
edges between nodes" (page 7), and the default preset, `established`, gives that axis a weight of 0.5
(`/traversal-options`).

### 4.3 What is not a leak, though the first text said it was

Six identifiers are both a primary and an aggregator knowledge source: `infores:diseases`, `infores:drugcentral`,
`infores:multiomics-drugapprovals`, `infores:robokop-kg`, `infores:rtx-kg2` and `translator-kg-open`. The first text
called that a path on which duplicates survive. For three of the six the two roles were seen and each is correct
provenance. DrugCentral is primary for its own edge and aggregator for the WOMBAT-PK ones, on the haloperidol pair. The
Drug Approvals KG is the aggregator of the FAERS `applied_to_treat` edges, on the symptom pairs. And
`infores:robokop-kg` is primary for the allele-to-position edges that KRAKEN's own harmonizer creates ("ROBOKOP
asserted the pairing (as a node equivalence); how it was derived isn't recorded", `robokop.py`): `member_of` between
two sequence variants, 5,129,470 edges by the metagraph, of the 5,424,755 it is primary for. DISEASES is, by the title
of the paper's reference 36, both text mining and data integration, which fits its 1,175,441 edges as primary and
3,943 as aggregator; neither role was looked at on an edge. What the other 295,285 ROBOKOP edges, `infores:rtx-kg2`
(401,458) and `translator-kg-open` (178,591) are primary for was not established.

The first text also read the `drop_from_other_sources` flag, set on two of the configured sources, as a leak on the
others. The code shows a third exclusion of the same kind, Ubergraph in the ROBOKOP harmonizer, and shows what the
mechanism is for: an edge that "merely passed THROUGH a source we exclude is just as second-hand as one it asserted"
(`base.py`). Whether an aggregator republishes any other directly ingested source was not established either way.

### 4.4 The size of it on one pair

For haloperidol and DRD2, 35 edges from 17 primary sources. Publication mentions summed over the edges: 366. Summed
over the sources, each source's own distinct set: 239. Distinct publications: 148. So a count of edges overstates the
pair's literature 2.5 times and a count of sources 1.6 times. 11 of the 35 edges carry no publication.

For the three symptom nodes, 17 of the 27 edges carry no publication, and they are every SIDER, FAERS, DrugCentral,
MED-RT and Clinical Trials KG edge. All 90 publication mentions are on the text-mined and CTD edges.

### 4.5 Under this project's own counting

This is the answer to the owner's question, and the first text did not ask it.

- **Edges of the graph**: a signalling or transcription edge's records are its "distinct PubMed ids"
  (`graph/edge_evidence.py`, whose docstring goes on: "the strength of an edge's prior is unit_strength * min(n, cap) **
  tempering over its distinct records", and an edge "with at least two independent records (distinct PubMed ids) of
  which at least one is human evidence is an edge label"). The October review names the rule: "Counting distinct
  PubMed ids is CollecTRI's rule".
- **Soft priors** key a report by `record_key` (`evidence/soft_priors.py`): the PubMed id where the report cites one,
  else the source and its own record id. `docs/records/2026-10/soft_priors.md`: "two arms of one trial, or one paper
  in two sources, are one record", and "the cap defaults to 2 and the exponent to 0.5: the second record multiplies
  the weight by 1.41, the fiftieth adds nothing". The arm is off in the registered model
  (`--soft-prior-strength` defaults to 0).
- **Label grades** are computed over a pair's positive reports, with "independent_case_series_count = distinct disease
  entries among positive reports" (`docs/evidence_reports_spec.md`, section 2).

So, were any report ever taken from KRAKEN:

1. A duplicate that carries the same PubMed id counts once. The 366 mentions above become 148 by this project's rule
   with nothing added to it. The first reply's "Guard to write regardless" is the rule already in force.
2. A duplicate that carries no PubMed id is not caught. It falls to the source and record id, and a KRAKEN edge is not
   the source's own record: SIDER's one label event would arrive as two edges, beside the SIDER row this project
   already holds. Under the soft-prior rule the cost is bounded, a pair lifted from one record to two, a factor of 1.41
   and no more. It would have to be keyed on the primary source and the pair, never on the edge or its predicate.
3. A count of distinct entries is defeated by renamed identifiers. KRAKEN resolves a source's identifier to a canonical
   node under another name (section 5), so one disease entry held here under its OMIM number and arriving again under
   a MONDO identifier would be two distinct entries, which is what the grade counts. The two aggregator blocks read
   (`translator-kg-open` and `robokop-kg`) keep `original_subject` and `original_object` in an edge's attributes, so
   the mapping back is possible; it would have to be made before any count.
4. What no counting rule here or there catches: one finding under two publications, and sources that are not
   independent observations. This project measured the first on its own graph in October (114 PubMed ids each behind
   more than 100 edges, `knowledge_graph_practices_review.md`, M3). KRAKEN does not model the second, and its Figure 6
   links two sources when their edges "meet at shared nodes" (page 10): shared entities, not shared evidence.

## 5. Node identity

### 5.1 This project's symptom constructs

Decision 9.58: "The symptom constructs go to the finest level the sources support; merging is an output of the model,
not an input", with the owner's example that intellectual disability stays apart from cognitive impairment. The 67
identifiers (42 HPO terms, 25 MeSH descriptors) of the 41 fine constructs of `docs/symptom_crosswalk_fine.csv` were
resolved with `/canonicalize` (`construct_canonicalization.csv`).

- All 67 resolve, to 52 canonical nodes (20 under an OMIM:MTHU identifier, 16 MONDO, 13 HP, 3 MESH).
- **The owner's own example is not merged.** HP:0001249 resolves to MONDO:0001071 and HP:0100543 to OMIM:MTHU002903.
  The first reply said that importing canonical nodes "imports the answer to your research question", with this pair
  as its example. For this pair it does not.
- **No canonical node pools two of this project's constructs by a false equivalence.** Two nodes hold identifiers of
  two constructs, and both are this project's own table listing the MeSH descriptors for delusions and hallucinations
  under `psychosis` as well as under their own constructs.
- **11 of the 42 HPO symptom terms resolve to a MONDO disease node.** Six take the name of a disorder: Psychosis to
  "psychotic disorder", Depression to "depressive disorder", Compulsive behaviors to "obsessive-compulsive disorder",
  Disinhibition to "impulse control disorder", Parkinsonism to "parkinsonian disorder", and Bulimia to "binge eating
  disorder", which is a different diagnosis. Four keep the symptom's own name on a node typed as a disease (anxiety,
  intellectual disability, insomnia, tardive dyskinesia) and one takes a synonym (orofacial dyskinesia, as
  "lingual-facial-buccal dyskinesia"). The "depressive disorder" node holds
  31 equivalent identifiers, both the MeSH descriptor this project's table marks `symptom` and the one it marks
  `diagnosis` among them.

So the hazard is real and narrower than the first text argued. KRAKEN does not merge this project's constructs with one
another. It does put a symptom and a diagnosis on one node for about a quarter of the terms, so a diagnosis-level
association and a symptom-level one cannot be told apart there. On "psychotic disorder", haloperidol both treats the
node (DrugCentral, FAERS, the Clinical Trials KG) and causes it (SIDER, FAERS): the indication and the label event
meet on the fused node. The authors say of their merges that "a user cannot tell from the graph which source a given
merge relied on" (page 13), and their design note that "Ids whose names match also get linked".

### 5.2 Compounds

The haloperidol node's canonical identifier is a RefMet one (`RM:0031239`), with 47 equivalent identifiers. Among them
are three KEGG entries: D00136 haloperidol, D08035 "Haloperidol lactate" and D01898 "Haloperidol decanoate (JAN/USP)"
(rest.kegg.jp): the parent, a salt and an ester on one node. This project keeps an administration route and a plasma
carrier per compound (`configs/drug_administration_routes.csv`, `configs/drug_plasma_carriers_v5.csv`), which a node
pooling the three cannot carry. Of the node's three ChEMBL compound identifiers, two (CHEMBL4872303, CHEMBL4879065)
answer 404 at ChEMBL's molecule service and `"status": "INACTIVE"` at its identifier lookup; this project is pinned to
ChEMBL_37.

### 5.3 Genes and proteins

The DRD2 node carries the categories Gene and Protein and holds the Swiss-Prot entry P14416 and a TrEMBL entry. That
is by design: "A gene and the protein it encodes in one species are one entity, so those clusters are rejoined"
(`docs/entity_resolution_process.md`). This project splits them where data tell them apart
(`docs/gene_protein_split.md`).

### 5.4 The paper and the code disagree about entity resolution; recorded, not settled

The paper's Methods say entities are resolved "using the equivalence information provided by the sources themselves",
and its Discussion that entity resolution "is being rebuilt around clustering over identifiers, names, and structural
descriptors". `CHANGELOG.md` lists "add clustering ER rough draft implementation" under 2.2.0 (18 September 2026) and
"decrease name sim weight, seed splitting with babel labels" under 2.3.0 (28 September 2026), the served version. A
second, smaller one: Table 1 gives Translator KG Open as 2026_07_05, where both `config/build_config.yaml` and the
service's own `source_versions` give 2026_07_19.

## 6. Sign and negation

- **Negation is dropped, and that is now read in the code and not inferred from the paper's silence.** `base.py`:
  "Drop edges asserting a negation (negated=true). KRAKEN has no way to represent negation, so ingesting such an edge
  would wrongly read as a positive assertion." `/qualifiers` lists 18 keys and none is a negation. This project takes
  its negatives from IntAct's negative interactions, Negatome 2.0, BRENDA's notes of no inhibition and no activation,
  the GO annotations qualified NOT, and the absences its label sources record.
- **Direction is recoverable where it is given, by a small map.** `object_direction_qualifier` takes six values for two
  directions: decreased, increased, upregulated, downregulated, upregulates, downregulates. The first text's "not
  uniformly recoverable" overstated that.
- **The harder problem is that the directions given disagree.** For haloperidol and DRD2, `infores:chembl` holds
  activity decreased (antagonism, inhibition, inverse_agonism) and activity increased (agonism, partial_agonism), each
  with one PubMed id and knowledge level `knowledge_assertion`, the two "increased" edges with agent type
  `automated_agent`; `infores:drugmechdb` holds `regulates` with direction `upregulates`. Every other source that
  gives a direction for the target's activity says decreased (`pair_edges.csv`). For haloperidol and tardive
  dyskinesia `infores:semmeddb` holds both `causes` (20 PubMed ids) and `treats_or_applied_or_studied_to_treat` (13).
  This project resolves ChEMBL's action conflicts by hand (`configs/chembl_action_conflict_resolutions.csv`) and admits
  only induction relations to its literature tier (`docs/records/2026-10/soft_priors.md`).
- **A binding constant is carried as a signed statement.** All 22 PDSP edges sampled hold a pKi in their attributes
  and are `affects` edges with activity decreased. An affinity says how tightly a compound binds, not which way it
  moves the target.
- **No stoichiometry and no compartments**: Biolink edges carry neither. This project's base is Human-GEM v2.1.1.

## 7. Against this project's own test for a substitute source

`docs/alternative_sources.md`, 3 October 2026: "What still decides against a substitute is currency, provenance or
redundancy".

- **Redundancy.** What bears on the graph is held at primary (section 3) or was assessed and set aside (section 3.1).
- **Currency.** The content is what RTX-KG2 2.10.2, ROBOKOP june2025 and Translator KG Open 2026_07_19 held of each
  source, and the haloperidol node carries two ChEMBL identifiers that ChEMBL has since made inactive.
- **Provenance.** Here KRAKEN is better than the first text allowed. That document set aside two OmniPath-derived
  aggregates because "neither records the OmniPath query date or the per-edge source resources or PubMed references,
  so edge-level evidence grading (section 4.3) is not possible from them". KRAKEN records a primary source on every
  edge and publications on many. Against that: 28 of the 62 edges examined carry no publication, integrations stand as
  primary sources, and a merge cannot be traced to the source it rests on.

The content is served, not distributed: "no bulk data download is offered" (page 15). It stays under the licences of
the individual sources, which by the paper's Table 1 include RefMet's CC BY-NC-ND, the UMLS and LOINC licences and
the EMBL-EBI terms of use for the PGS Catalog.

Two uses the first text proposed are withdrawn. `/canonicalize` is not a resolver for this project, given section 5;
at most it lists candidate equivalents for a pass to verify. And the Drug Approvals KG and the Clinical Trials KG are
not wanted as an indication reference set: the first text rested that on "the one bias correction this project
accepts", which amendment item 46 superseded on 20 December 2026 ("no label is masked, dropped or relabelled for
matching an indication"), and item 46 fixes the stratum's membership from this project's own label-derived rows.

## 8. What the recheck changed

Each is a statement of the first text, quoted from it, or of the reply that preceded it, that the recheck found wrong.

1. "Already ingested directly here, each pinned and licence-verified", counted as 30 sources. The script matched a
   provider's name anywhere in the table. Three of the 30 are rows marked not yet ingested, two are another product of
   the Gene Ontology, IntAct is held only as its negative-interaction file, three are queried services with no pinned
   release, and several early rows state a licence with no quoted sentence.
2. "the overlap is not a risk to be managed at the margin; it is most of what KRAKEN would supply". By edges, sources
   held here in comparable form are 4.07% of KRAKEN.
3. The first reply named text-mining leakage among its reasons without measuring it, and the bibliography note cited
   the paper's 54 million computational predictions without saying what they are. Text mining is 4.06% of the edges,
   and the 54 million are variant annotation.
4. The PDSP Ki database as "the one candidate that is both absent here and squarely on the receptor-affinity ground",
   and the first reply's advice to take PDSP Ki, LINCS, SIGNOR and GtoPdb at primary, sources it said it did not see
   in the owner's notes. SIGNOR and GtoPdb were rows of `docs/data_sources.md`, PDSP and LINCS had been assessed here
   in October (section 3.1), and KRAKEN's PDSP content is 793 edges that came through DrugCentral.
5. `infores:drugbank` listed in a candidate pool, with no mention of what CLAUDE.md and `docs/alternative_sources.md`
   say of DrugBank.
6. "Six identifiers are used in both the primary and the aggregator namespace", given as a path on which duplicates
   survive. For three of the six the two roles were seen to be correct provenance, and a fourth fits its own
   description (section 4.3).
7. "Six integrative graphs sit in the primary namespace", counted as "the five above plus" three more. The arithmetic
   was wrong (three of the six above, plus three); Ubergraph is an ontology graph with its entailed edges, and most of
   what `infores:robokop-kg` is primary for is edges KRAKEN's harmonizer creates, not provenance lost.
8. "The fix exists and is applied to two sources", read as a leak on the sources that lack the flag. Not established.
9. "Canonical merging is the existing nosology", with the owner's example given as what it would undo. The example
   pair is not merged; the hazard is the fusion of symptom and diagnosis on 11 of 42 terms (section 5.1).
10. "Edge sign is not uniformly recoverable". It is, by a six-entry map; the problem is contradiction (section 6).
11. "keying evidence on the PMID set rather than on the number of contributing sources is the one mitigation", offered
    as new. It is this project's standing rule.
12. "Two mechanical uses survive the above": identifier resolution and an indication reference set. Both are withdrawn
    (section 7).
13. "the one bias correction this project accepts, which removes a label that matches the compound's own indication".
    Stale: superseded by amendment item 46. It was taken from the session's memory and not checked against the
    repository, which CLAUDE.md "Start here" asks for.
14. Two mappings the first text had itself corrected stay corrected: `infores:text-mining-provider-targeted` is not
    PubTator3, and NCBI Gene is not ingested here.

What the recheck confirmed: every quotation and page reference; the merge key; that KRAKEN represents no negative
evidence; that it carries no stoichiometry; the licence of the paper (CC BY 4.0 by the Crossref entry for the version
of record, with Europe PMC's `isOpenAccess` N recorded as a disagreement); and that predicates left unreconciled do
produce parallel edges, which the first text argued and the recheck saw.

## 9. For the owner

1. **Is KRAKEN declined as a source, in whole and in part?** That is the session's appraisal and the decision is the
   owner's. On the owner's word a decision row is written.
2. **LINCS, independently of KRAKEN.** Its addresses were recorded as refusing automated readers on 12 October 2026.
   The ruling of 26 October 2026 on a data file its provider published for download is later than that. Does it
   reopen LINCS's published files as a direct route? The session does not assume that it does.
3. **The PDSP Ki database, independently of KRAKEN,** was listed on 12 October 2026 among the addresses for the owner
   to open (`pdsp.unc.edu/databases/kidb.php`, a connection failure through the proxy and not a refusal). A search of
   `main` for that address finds no later record of it being read, which is not proof that it was not. Unchanged by
   this record.
4. **The waiver.** The first reading was done on Opus under the waiver and rechecked on Fable in the same session on
   the same day. CLAUDE.md leaves open whether a waived pass needs a later recheck before it is relied on. Is this
   recheck that recheck?

## 10. The owner's answers, added 28 December 2026

Three of section 9's four questions were answered in one message on 28 December 2026, and the rulings are rows 9.192,
9.193 and 9.194 of `docs/open_decisions.md`. Section 9 is left as it was asked.

1. **Question 1, KRAKEN: declined in nothing.** "i don't reject any of it. just make sure it doesn't double count
   sources". So section 1's "Not worth integrating, in whole or in part" stands as this session's appraisal and is not
   a ruling, and nothing of KRAKEN is shut out. The ruling adopts nothing either, and the condition names the work:
   the two gaps of section 4.5, a duplicate carrying no PubMed id and a count of distinct entries defeated by renamed
   identifiers, are to be closed before any report, edge or count is taken from it. Both sit inside the registered
   model, so that is an amendment (9.192).
2. **Question 2, LINCS: yes.** The ruling of 26 October 2026 reopens LINCS's own published data files as a direct
   route. It reaches a script's fetch of a named file whose download address the provider published, pinned by
   SHA-256 with the exception named beside the fetch; it does not reach reading or crawling the pages, or anything
   behind a login or a check that the visitor is human (9.193).
3. **Question 3, the PDSP Ki database: not put to the owner, and unchanged.**
4. **Question 4, the waiver: yes.** This recheck is the recheck CLAUDE.md asks for before a waived reading is built or
   claimed from, so nothing further is owed on the waiver of 26 December 2026 (9.194).
