# Fable answers, pass A: sheet Nos. 5 to 9 (the MAR11311 record)

**Filed 8 December 2026.** Fable's answers to sheet Nos. 5 to 9 of
`docs/records/2026-12/owner_question_sheet_2026-12-08.md` (the MAR11311 record,
`docs/records/2026-12/mar11311_calcium_channels_2026-12-08.md`): recommendations for the owner, not rulings. Written on
8 December 2026 on Fable 5.2 (`claude-fable-5-2`) and corrected twice the same day on the same model after independent
checks on Fable. Three check rounds read it, and the third (`answers_mar11311_sheet_5_to_9_2026-12-08.check_round3.md`)
found it sound with nothing blocking; its six minor points are listed there and were not applied to the text below.
Below this note the file is the pass's text byte for byte. Where it, its checks or its logs name a file in the session's
scratch folder (`fable_queue_1208/after_run/fable_answers_1208/`), the filed file is as follows: `A_mar11311.md` is this
file; `A_mar11311.progress.md` is `answers_mar11311_sheet_5_to_9_2026-12-08.progress.md`;
`A_mar11311.verify_round<n>.md` and `A_mar11311.verify_round<n>.progress.md` are
`answers_mar11311_sheet_5_to_9_2026-12-08.check_round<n>.md` and
`answers_mar11311_sheet_5_to_9_2026-12-08.check_round<n>.progress.md`; `A_mar11311.fix_round<n>.progress.md` is
`answers_mar11311_sheet_5_to_9_2026-12-08.fix_round<n>.progress.md`; `A_mar11311.bib` is
`answers_mar11311_sheet_5_to_9_2026-12-08_bib_drafts.bib`, whose entries are in `docs/references.bib`; and the saved
pages are under `answers_mar11311_sheet_5_to_9_2026-12-08_pages/` beside this file, which is not committed
(`docs/records/2026-12/.gitignore`), is pinned by `answers_mar11311_sheet_5_to_9_2026-12-08_pages_manifest.tsv` and is
copied to `data/raw/public_pages/fable_queue_2026-12-08/answers_mar11311_sheet_5_to_9_2026-12-08_pages/` on the machine
where the passes ran: `A_mar11311_pages/` is `pass/`; `A_mar11311_verify1_pages/` is `check_round1/`;
`A_mar11311_fix1_pages/` is `fix_round1/`; `A_mar11311_fix2_pages/` is `fix_round2/`. The sheet named
`owner_questions_1208.md` (`fable_queue_1208/after_run/owner_questions/`) is the text filed as
`docs/records/2026-12/owner_question_sheet_2026-12-08.md`, whose line numbers are three higher for its filed note. The
copies made before each correction round (`A_mar11311.before_fix_round<n>.*`) and, but for the pages named above, the
rounds' scripts and their `_tools` and `_work` folders stay in the session's scratch and are not filed.

Written 8 December 2026 on Fable 5.2 (`claude-fable-5-2`, the model this pass's system prompt states), and corrected
the same day on the same model after verification rounds 1 and 2 (the corrections are listed at the end). These are
recommendations for the owner to confirm or overrule. Nothing here is a ruling, and nothing was recorded in
`docs/open_decisions.md`, the records, `docs/references.bib`, configs, code or the study sheet.

Progress log: `A_mar11311.progress.md` beside this file. Bibliography drafts: `A_mar11311.bib`. Pages saved by this
pass: `A_mar11311_pages/`; by the verification: `A_mar11311_verify1_pages/`; by the correction round:
`A_mar11311_fix1_pages/` and `A_mar11311_fix2_pages/`. The file as it stood before each correction round is
`A_mar11311.before_fix_round1.md` and `A_mar11311.before_fix_round2.md`.

**The owner's words this pass works under**, as the brief gives them (chat answers of 8 December 2026 to the question
sheet):

- "1 group 1 and the changed reactions only"
- "2 have Fable answer the cyclase questions"
- "3 accept suggestions", then, asked to choose, "Yes, option (i)"
- "4 confirm"
- "5-36 ask Fable"
- on whether Fable's answers are recorded directly or come back first: "Back to me first (Recommended)"

**Where they are recorded.** When this file was first written they were in no row. Since commit `e3eec057` (17:16:13
UTC, 8 December 2026, "Record the owner's answers to Nos. 1 to 4 of the 8 December question sheet") row 9.151 of
`docs/open_decisions.md` holds the answers to Nos. 1 to 4. Read by this round on `origin/main` at `a317d31f` (the
file is the same there as at `cb96c447`, the hash the verification read; the one commit between touches `CLAUDE.md`
only). The sheet itself is filed as `docs/records/2026-12/owner_question_sheet_2026-12-08.md`. The row, on these
questions:

- "**MAR11311 takes no genes, as in v2.0.1** (Q-A of `docs/records/2026-12/mar11311_calcium_channels_2026-12-08.md`,
  option (i), sheet No. 3: the owner, "accept suggestions", then, asked whether that is option (i), "Yes, option
  (i)"): its gene rule is corrected to empty in the corrections table (the record's proposed row 1), the four pores
  of the 6 December list (item 37a) carrying the 13 CaV and ORAI genes, on the reading the owner confirmed (sheet
  No. 4, "confirm"): "that the pores are the project's representation of these channels and upstream's flux-balance
  union is not". Q-B, the reaction's direction, falls away, and the rebuild does not stop on MAR11311."
- An owner quotation the brief does not have, on exactly Nos. 5 to 9. The rebuild "still waits for the rulings on the
  label question, beta-alanine and the merged calcium-store steps M1 to M4 (sheet Nos. 10 to 12 and 24 to 27), under
  the 7 December words "my rulings", and not for those on MAR11311's remaining questions (Nos. 5 to 9) (the owner,
  asked: "Yes, as you read it")."
- "The two records' other questions (sheet Nos. 5 to 36) and the cyclase record's (9.97) go to a Fable pass, whose
  answers come back to the owner before anything is recorded (the owner: "5-36 ask Fable"; asked whether Fable's
  answers are recorded directly: "Back to me first")."

So the reading of "Yes, option (i)" (MAR11311 takes no genes; the four pores carry the 13 CaV and ORAI genes; Q-B
falls away; the rebuild does not stop on MAR11311) is no longer only the session's in the brief: it is the recorded
row. The owner's own words in it are the quotations ("accept suggestions", "Yes, option (i)", "confirm", "Yes, as you
read it"); "the rebuild does not stop on MAR11311" is the row's wording, and the record's, not the owner's. The row
does not say the owner's "confirm" answers No. 5, and it records no ruling on any of Nos. 5 to 9.

**Graph versions.** Every graph measurement below was taken by this pass on the scratch build of 6 December 2026
(session scratch `pores37a/build/`, Human-GEM v2.0.1 and Reactome release 98, builds `graph_full` and
`graph_full_neuronal_pores`). That is the build behind the 6 December pore list. It is not the v5 graph and not a
v2.1.1 graph; no v2.1.1 graph exists yet. The numbers are reported as that build's and should be repeated on the
rebuild. Statements about code are about the worktree `land-partD-1208`, read at `df43906c` and now at `a317d31f`;
no code this file cites changed between the two (outside `docs/`, `configs/` and `CLAUDE.md` only
`experiments/generate_docs_index.py` did). Statements about Human-GEM are
from git in the read-only clone `/home/user/sysbiochalmers/human-gem`.

**Sources and licences used here.**

| Source | Read as | Licence, quoted, and where read |
| --- | --- | --- |
| UniProt reviewed human entries of the 15 genes | the record's saved flat files (`mar11311_calcium_channels_pages/uniprot/`, in the worktree `fable-queue-1208`), re-opened 8 December 2026 | CC BY 4.0, verified: the footer of each of the 15 files reads "Distributed under the Creative Commons Attribution (CC BY 4.0) License" |
| Human-GEM v2.1.1 (`model/Human-GEM.yml`) and upstream pull request 1033 and issue 1001 | git; and the record's saved GitHub search pages (`github/733be66fa5c4fd0f.txt`, `github/7beeecbb24324f0b.txt`), re-opened | CC BY 4.0 for the repository, as the record verified it at the tag (`LICENSE.md`: "Creative Commons Attribution 4.0 International Public License"). The issue and pull request are not peer reviewed; used as upstream's own statement of its reason only |
| Catterall 2011, *Cold Spring Harb Perspect Biol* 3:a003947 (PMID 21746798) | abstract, in the record's saved copy (`pubmed/mar11311_references_pubmed_connector_2026-12-08.md`) | "Copyright © 2011 Cold Spring Harbor Laboratory Press; all rights reserved" (the record, section 1); short quotation only |
| Zeng, Borchman and Paterson 1997, *Exp Eye Res* 64:115-120 (PMID 9093027, [doi](https://doi.org/10.1006/exer.1996.0186)) | abstract, PubMed connector, 8 December 2026. **New to the project** | **Unverified after four routes.** (1) The connector's copyright tool returns "not_available". (2) Europe PMC gives `isOpenAccess: N` and no licence (saved `A_mar11311_pages/fd53e814810b7274.txt`). (3) Crossref (read by the verification, saved `A_mar11311_verify1_pages/c27403183b5bdb90.txt`, re-opened): publisher "Elsevier BV", one licence entry, `content-version: tdm`, `https://www.elsevier.com/tdm/userlicense/1.0/`, which is Elsevier's text-mining licence and not an open one. (4) The publisher's page: the DOI leads to `linkinghub.elsevier.com` (saved `A_mar11311_fix1_pages/5135c0763afc7995.html`, a redirect page with no licence sentence, carrying `tdm-reservation` "1"), and the article page on `www.sciencedirect.com` refused the reader with HTTP 403 twice on 8 December 2026: in correction round 1, between 17:14:48 UTC (the saved time of the DOI request) and 17:16:46 UTC (that round's log line), with no record saved; and at 18:08:28 UTC in round 2, one request of the same address made to hold a record (the reader's output is saved as `A_mar11311_fix2_pages/sciencedirect_S0014483596901864_reader_output.txt`: no robots file served, "the site answered with a refusal or a check that the visitor is human (HTTP 403)"). The refusal is respected. Nothing read says the article is open. Short quotation only. Address for the owner: `doi.org/10.1006/exer.1996.0186` |
| Jilka and Martonosi 1977, *Biochim Biophys Acta* 466:57-67 (PMID 139922, [doi](https://doi.org/10.1016/0005-2736(77)90208-5)) | abstract, PubMed connector, 8 December 2026. **New to the project** | **Unverified after the same routes.** Connector "not_available"; Europe PMC `isOpenAccess: N`, no licence (saved `A_mar11311_pages/f4e9881acc80ff3b.txt`); Crossref (saved `A_mar11311_verify1_pages/0acd1e25d935e829.txt`, re-opened): "Elsevier BV", two licence entries, both `content-version: tdm`, `https://www.elsevier.com/tdm/userlicense/1.0/` and `https://www.elsevier.com/legal/tdmrep-license`; the DOI leads to `linkinghub.elsevier.com` (saved `A_mar11311_fix1_pages/34d426cff98aae42.html`, the same kind of redirect page), and its ScienceDirect page was not requested in either round after that host refused the other article. Short quotation only. Address: `doi.org/10.1016/0005-2736(77)90208-5` |
| `docs/preregistration.md`, `docs/open_decisions.md`, the code | the repository | the project's own |

According to PubMed, the two new papers are as cited above; their records were read through the PubMed connector and
their fields confirmed against Europe PMC.

No page read carried text addressed to an AI assistant. One site refused: `www.sciencedirect.com` answered HTTP 403
(a refusal or a check on the visitor) to the one article page requested in correction round 1. Round 2 asked for the
same address once more, only so that the refusal has a saved record (round 1 kept none), and got the same 403; the
page was not read another way. Crossref answered 429 once to the verification and was read on the retry. No permission
request went unanswered. Nothing of the owner's went into a request.

---

## The correction row option (i) needs

Row 1 of `docs/records/2026-12/mar11311_calcium_channels_2026-12-08_proposed_rows.csv` (line 2 of the file) is the
row. Rows 2 and 3 are the alternatives for options (ii) and Q-B (a) and are **not** applied. The cells, for
`configs/human_gem_corrections.csv` on the v2.1.1 pin:

| Column | Value |
| --- | --- |
| `kind` | `reaction_gene_rule` |
| `row_id` | `MAR11311` |
| `column` | `gene_reaction_rule` |
| `pinned_value` | `ENSG00000006283 or ENSG00000081248 or ENSG00000100346 or ENSG00000102001 or ENSG00000127412 or ENSG00000141837 or ENSG00000148408 or ENSG00000151067 or ENSG00000157388 or ENSG00000160991 or ENSG00000165125 or ENSG00000175938 or ENSG00000196557 or ENSG00000198216 or ENSG00000276045` |
| `corrected_value` | empty |
| `source_1` | as drafted in row 1 (the 6 December pore list, item 37a (ii), upstream's reason from pull request 1033) |
| `source_2` | as drafted in row 1 (the co-assembly groups: UniProt, Lis et al. 2007, Catterall 2011) |
| `ruling` | the draft has "PROPOSED 8 December 2026, not ruled". On the held branch `humangem-v211-ready` (below) the session has already written the cell: "9.151 Q-A option (i) (the owner, 8 December 2026, on sheet No. 3 of docs/records/2026-12/owner_question_sheet_2026-12-08.md: "accept suggestions", then, asked whether that is option (i), "Yes, option (i)")". The cell names 9.151 and does not itself quote the owner's answer to No. 4, the reading option (i) rests on. Row 9.151 on `origin/main` (`a317d31f`) now holds that answer ("on the reading the owner confirmed (sheet No. 4, "confirm")"), so the cell reaches it through the row it names. Whether the cell should also quote it is for the session; this pass edits nothing |
| `note` | as drafted, with two edits: drop "Alternative to the next row, not to be applied with it" (the next row is not taken), and keep "Not measured on a v2.1.1 graph" until the rebuild. The held branch's row has both |

Checked by this pass:

- The `pinned_value` equals v2.1.1's rule character for character (`git show v2.1.1:model/Human-GEM.yml`, the
  `gene_reaction_rule` line of `MAR11311`: the same 15 Ensembl ids in the same order). The row is only for the
  v2.1.1 pin: on v2.0.1 the rule is already empty and the loader rejects a row whose pinned and corrected values are
  equal.
- **The loader accepts an empty corrected rule, read in the code and not run.** `parse_gene_rule("")` returns `None`;
  the SBML path removes the `fbc:geneProductAssociation` and writes none back (`human_gem_corrections.py`, lines
  577-588); the cobra path sets `gene_reaction_rule` to the empty string (line 726). No row in the table on `origin/main`
  (`a317d31f`; the same at `df43906c`, where it was first read) is for MAR11311 or empties a rule: of its five `reaction_gene_rule` rows, two fill an empty rule (MAR02560, MAR02571, 0 to
  9 genes), two add a gene to a rule (MAR20096, MAR20097, 1 to 2) and one narrows a rule (MAR05339, 12 to 11). So the
  MAR11311 row is the first that empties one.
- **One held branch now carries the row.** The local branch `humangem-v211-ready` is at `68ef14da` (committed
  16:41:22 UTC, 8 December 2026, by the session, as this file was first being finished; on the remote only as the
  backup copy `origin/backup/2026-12-08/humangem-v211-ready`). Line 55 of its `configs/human_gem_corrections.csv` is
  the row: the 15-gene `pinned_value` above, an empty `corrected_value`, and the ruling cell quoted in the table
  above. `humangem-v211-adjudicated` (`ac43b9ba`) has no MAR11311 row. This file's first version said neither branch
  had one; that was out of date when it was written.
- **What is tested and what is not.** On that branch `tests/test_human_gem_corrections.py`
  (`test_the_repository_table_parses`) now expects `"MAR11311": (mar11311_pinned, "")`, so the table test covers the
  row as parsed. No test on the branch applies an emptied rule to a model (searched: every other `reaction_gene_rule`
  row in the tests has a non-empty corrected rule), and none checks that a built graph then holds MAR11311 with no
  catalyst edge. That check is engineering for the session before the rebuild relies on it; it is the same check
  No. 6 asks for on the rebuilt graph.
- With row 1 applied the reaction keeps v2.1.1's name, "Calcium (Ca+2) Transport via Ion Channels (Extracellular to
  Cytosol)", its seven references and its reversible bounds. None needs a row under option (i): a gene-less reaction
  is not a pore, so the importer's refusal of a reversible pore does not meet it.

---

## No. 5. MAR11311 record: unlabelled (section 4, which representation is closer to physiology)

**1. The question, from the sheet.**

> *Which representation is closer to physiology.* For this graph, 37a's: the populations differ in voltage dependence, gating (ORAI is store-operated and not voltage-gated), cell distribution (CACNA1S "Skeletal muscle specific", CACNA1F retina and muscle, CACNA1I "Brain specific") and auxiliary subunits, and a perturbation of one gene should reach its own population's current. Upstream's single reaction is the right form for flux balance, by its own stated reason, and loses exactly those distinctions. This is a physiological reading, not a numerical one; the owner rules it.

Options on the sheet: 37a's separate populations; upstream's single union reaction.

**2. Recommended answer.** 37a's separate populations. This is the record's own recommendation and the same choice the
owner confirmed at No. 4.

**3. Reasoning and evidence.**

- *One channel has one pore-forming subunit, and the three CaV families do different jobs.* UniProt, on five of the
  CaV entries (CACNA1A, CACNA1B, CACNA1D, CACNA1E, CACNA1F; saved flat files, CC BY 4.0): "The channel activity is
  directed by the pore-forming and voltage-sensitive alpha-1 subunit." Catterall 2011 (abstract; a peer-reviewed
  review, independent of UniProt's curation): "The Ca(V)1 subfamily initiates contraction, secretion, regulation of
  gene expression, integration of synaptic input in neurons ... The Ca(V)2 subfamily is primarily responsible for
  initiation of synaptic transmission at fast synapses. The Ca(V)3 subfamily is important for repetitive firing of
  action potentials in rhythmically firing cells". So a change in CACNA1A (CaV2.1) and a change in CACNA1G (CaV3.1)
  are changes in different currents with different consequences. One node with fifteen genes joined by "or" would
  hand both the same effect.
- *ORAI is a different kind of channel.* UniProt ORAI1 (Q96D31): "Pore-forming subunit of two major inward rectifying
  Ca(2+) channels at the plasma membrane: Ca(2+) release-activated Ca(2+) (CRAC) channels and arachidonate-regulated
  Ca(2+)-selective (ARC) channels"; "Oligomerizes in homomeric and heteromeric ORAI complexes. Native CRAC channels
  most likely consist of hexameric ORAI heteromers". It is gated by store depletion, not voltage. On the scratch
  graph the three CaV pores each carry a `voltage_gates` edge and the ORAI pore carries none, which is that
  difference written into the graph. A union node could carry one gating or the other, not both.
- *The cell distributions differ.* UniProt: CACNA1S "Skeletal muscle specific"; CACNA1I "Brain specific"; CACNA1F
  "Expression in skeletal muscle and retina". The project's weights are per pore population (item 37a (iv),
  `docs/preregistration.md` line 2864: "One weight per pore population"); a union node has no single expression
  profile to weight.
- *Upstream's reason for the union is about flux balance and upstream says so.* Pull request 1033 (saved page,
  re-opened): "every plasma-membrane Ca2+ influx channel catalyses this identical reaction, so separate per-channel
  reactions would be duplicates and they share this GPR." In a stoichiometric model that is correct, since only the
  equation matters there. It is not a claim that the channels are one population.
- *Measured on the 6 December scratch build:* the four pores `RCT_210420`, `MAR_CAV1_CALCIUM`, `MAR_CAV3_CALCIUM` and
  `MAR_ORAI_CALCIUM` between them carry all 13 CaV and ORAI genes as catalysts, none missing. So choosing 37a's form
  drops none of those 13 from a pore. The other two genes of v2.1.1's rule, TRPV5 (ENSG00000127412) and TRPV6
  (ENSG00000165125), are on no pore: on that build each is a gene node with no catalysis edge (`GENE:TRPV5`: 11
  `activates`, 6 `inhibits`, 2 `binds`; `GENE:TRPV6`: 14 `activates`, 9 `inhibits`, 6 `regulates_transcription_of`, 2
  `binds`). Under option (i)
  they catalyse no calcium entry anywhere in the graph. That is the record's question 27 (item 37a (v)), which is
  asked on its own and which this answer does not decide.
- *Limit, as the record says:* nothing read tests whether a subunit of one group can assemble with one of another;
  the separation is what the sources describe, not a demonstrated exclusion.

This is a choice between two physiological descriptions, not a numerical one, so the justification CLAUDE.md asks of
a numerical choice does not arise. It is decided on MAR11311's own physiology and not as precedent from any other
row.

**4. Confidence.** High. It would change only if a source showed these families co-assembling into one channel, or
if the project stopped holding the four pores.

**5. Moot or conditional?** Probably answered, but not in the owner's words for this number. The record calls it the same choice as No. 4, and the owner's answer to
No. 4 is "4 confirm". The owner sent No. 5 to Fable ("5-36 ask Fable") and has not said that "4 confirm"
answers it too (row 9.151, which now records "confirm" for No. 4, does not say so either), so that is a question for the owner and not something to record on their behalf: *does your "4
confirm" also answer No. 5, or do you want No. 5 ruled separately?* This pass's recommendation is the same either
way.

**6. Beyond confirming.** One question for the owner, above: whether "4 confirm" also answers No. 5. TRPV5 and TRPV6
stay with question 27.

---

## No. 6. MAR11311 record: unlabelled (open under Q-A option (i))

**1. The question, from the sheet.**

> *Open under this option:* whether a gene-less, catalyst-less calcium route across the plasma membrane should stay in the graph at all (see (iii)).

Options on the sheet: keep it (option (i) as written); remove it (option (iii)).

**2. Recommended answer.** Keep it for the v5 rebuild, as option (i) is written. Have the session confirm on the
rebuilt graph that the node is still inert (the check is one line, below), and reopen removal only if that check
fails. This is still live under option (i): it is the one question of the five that the owner's answers do not
settle. It does not hold the rebuild either way: by row 9.151 the rebuild waits "not for those on MAR11311's
remaining questions (Nos. 5 to 9) (the owner, asked: "Yes, as you read it")".

**3. Reasoning and evidence.** The record left this open because it had not looked at a graph. This pass did.

*What the gene-less node does, measured on the 6 December scratch build.*

- MAR11311 is a reaction node with an empty gene rule and exactly two edges: `MAM01413e` to MAR11311
  (`substrate_of`) and MAR11311 to `MAM01413c` (`product_of`). It has no catalyst edge, no `changes_ion_pool` edge,
  no `driving_force` edge and no conductance edge. The same holds in the base build and the neuronal pores build.
- Both calcium nodes it touches are tagged as currency. The encoder's rule for currency nodes
  (`linear_response_encoder.py`, lines 35-36): "Currency metabolites ... receive the response but do not pass it on";
  and `docs/preregistration.md`, item 22a: "a currency node's outgoing edges are dropped".
- So nothing reaches MAR11311. The encoder drops every edge whose source is a currency node
  (`linear_response_encoder.py`, lines 1259-1260, `keep = ~non_propagating_nodes.bool()[source]`). That takes the
  stored `substrate_of` edge from `MAM01413e` and also the derived `product_opposes` edge the encoder adds from
  `MAM01413c` because the reaction is reversible. No gene catalyses it.
- What it sends goes to two currency nodes, not one: the stored `product_of` edge to `MAM01413c`, and a derived
  `depletes_substrate` edge to `MAM01413e` (lines 1227-1237). Both pass nothing on.
- In the encoder it is therefore inert, and keeping it and removing it give the same computed response on that graph
  **under the registered normalisation, `forward_cone`** (`configs/registered_rules.json`: "counting only the edges
  whose source the seed can reach, per seed"). No seed reaches MAR11311, so its two outgoing edges never count. Under
  the other normalisation, `total_in_degree`, they would sit in the divisors of the two calcium nodes and removal
  would change those nodes' incoming weights slightly. So "inert" is a statement about the registered setting.
- It is not the pores' route. The four pores write the neuronal pool `NEURON_MAM01413c`. Fifteen reactions join
  `MAM01413e` and that pool by substrate and product edges, 14 inward and 1 outward (`RCT_418309`); counting any edge
  type, cofactor and regulatory edges included, it is 21. MAR11311 is in neither count. MAR11311 writes Human-GEM's own cytosolic calcium node
  `MAM01413c`.
- `MAM01413c` has only two reactions producing it: MAR11311 and MAR01529 ("Na+/Ca2+-NH4+ Antiport", reversible, two
  genes). Seven reactions take it as substrate: five one-way calcium exporters (MAR00119 "Ca ATPase"; MAR07629, MAR07630,
  MAR07631 and MAR07632, transports of Ca2+ from cytosol to outside), MAR09580 ("transport of Li+ (cytosol to
  extracellular)", one-way, one gene) and MAR10371 ("Transport of Homocarnosine", reversible, no gene). So MAR11311 is one of the two statements in the graph
  that calcium enters the metabolic layer's cytosol from outside.

*The physiology.* A protein-free bilayer passes almost no calcium, so "diffusion" was never the right description:

- Zeng, Borchman and Paterson 1997 (abstract; protein-free vesicles): "The calcium permeability coefficient, P, was
  4.46 x 10(-13) cm s-1 at 37 degrees C. This value was about 4 fold higher than that for LUVs prepared from egg
  phosphatidylcholine".
- Jilka and Martonosi 1977 (abstract; another laboratory and method): "Incorporation of the Ca2+ transport ATPase
  into phospholipid bilayers of widely different fatty acid composition increases their passive permeability to Ca2+
  by several orders of magnitude."
- Derivation, written out: flux = P x (outside minus inside) = 4.46e-13 cm/s x (2.0e-6 - 7e-11) mol/cm3 = 8.9e-19
  mol per cm2 per second, using the registered 2.0 mM and 70 nM. Over 1,000 square micrometres of membrane (1e-5 cm2)
  that is about 5 calcium ions a second, or 1.7e-13 A per cm2.
- That figure leaves out the membrane potential. With it, by the constant-field equation with inside calcium
  negligible, inward flux = P x outside x u / (1 - exp(-u)), where u = 2 x F x 65 mV / (R x T) = 4.86 at 37 degrees C
  and -65 mV (an assumed resting potential; RT/F = 26.7 mV). The factor is 4.86 / (1 - 0.0077) = 4.9, so about 4.4e-18
  mol per cm2 per second, or about 26 ions a second over the same area. The order of magnitude is unchanged.
- What each source carries. The number is Zeng's alone, from lens lipids and not a neuron's membrane, so it is an
  order of magnitude and no more. Jilka and Martonosi give no permeability coefficient in their abstract; they
  support the qualitative statement only, that a bilayer without the protein is less permeable to calcium by
  "several orders of magnitude" than one with it. They do not confirm Zeng's value.
- Upstream reached the same view, which is why it renamed the reaction (pull request 1033: "uncoupled Ca2+ influx is
  channel-mediated"; issue 1001: "This diffusion is not passive").

*Why keep rather than remove, by this case's physiology.*

1. On the v2.1.1 pin with row 1 applied, the node is named "Calcium (Ca+2) Transport via Ion Channels (Extracellular
   to Cytosol)". Read that way it does not claim channel-free diffusion. It says calcium enters the cytosol through
   channels, which is true, and it names no channel because the project names them on the pores (No. 4). The false
   statement was v2.0.1's name, "via Diffusion", and the pin update removes it.
2. Removing it would leave Human-GEM's cytosolic calcium node with pumps and exchangers taking calcium out and a
   single reversible antiport bringing it in. That is a less physiological account of that node than the placeholder
   is: cells outside the neuronal pool also take calcium in through channels.
3. It computes nothing either way, so keeping it is not a numerical choice made against the physiological version.
   The two options differ in what the graph states, not in what the model does.
4. Keeping adds no step, and neither answer holds the rebuild. Row 9.151 on `origin/main` (`a317d31f`) now records
   the reading of the owner's "accept suggestions" and "Yes, option (i)": "Q-B, the reaction's direction, falls away,
   and the rebuild does not stop on MAR11311". It also says the rebuild waits "not for those on MAR11311's remaining
   questions (Nos. 5 to 9) (the owner, asked: "Yes, as you read it")". "Does not stop on" is the row's wording and
   the record's (Q-A option (i): "the rebuild does not stop on it"), not the owner's; the owner's words are the three
   quotations.

*The case for removing, so the owner sees it.* A reader of the graph finds a calcium route with no carrier, and its
harmlessness rests on the currency mask and not on physiology. If the calcium nodes ever lost the currency tag, or
`MAM01413c` and `NEURON_MAM01413c` were merged, MAR11311 would become a live calcium entry that no gene and no
voltage controls. That is the condition under which this answer flips.

*Not checked.* Which consumers other than the linear-response encoder walk through currency nodes. One does by
option: the leakage adversary's "stored" edge set "walks every stored edge", while its other set leaves out currency
nodes' outgoing edges "as the linear-response encoder does" (`leakage_only_adversary.py`, lines 79-81). A walk over
every stored edge passes through MAR11311 as it passes through any reaction on a currency node, so the node is inert
in the encoder and not in every count. The degree features also count its two edges. And the measurement is on v2.0.1
and Reactome 98.

**4. Confidence.** Moderate. High that the node is inert on the scratch build; moderate on "keep" as the better
statement of physiology, since the two options compute the same thing and reasonable readers could prefer the
cleaner graph. The answer changes to "remove" if, on the rebuilt graph, MAR11311 has any edge beyond the two above or
either calcium node is not currency-tagged.

**5. Moot or conditional?** Live, and conditional on the owner's "Yes, option (i)" standing (under (ii) or (iv) the
node would have genes and the question would not arise). The owner's answers to Nos. 1, 2 and 4 do not touch it.
By row 9.151 the rebuild does not wait for this ruling (the owner, asked: "Yes, as you read it"), so keep or remove
stays open without holding the rebuild; a "remove" ruled after the rebuild would be a change to the built graph by
the mechanism of No. 7.

**6. Beyond confirming.**

- The choice itself is the owner's: keep, or remove. It is a statement about what the graph should say, and the
  evidence does not force it.
- For the session, engineering and not the owner's: on the rebuilt graph, check that MAR11311 has degree 2, no
  catalyst, and that `MAM01413e` and `MAM01413c` both carry `is_currency`; report the result with the graph version.
- A neighbour the owner may want asked separately, decided on its own: MAR08976 ("K Transport") is, by the 6 December
  build log, also "reversible and [has] no gene". The scratch build holds 2,736 gene-less transport reactions, 1,391
  of them between cytosol and outside. This pass read none of them and proposes nothing for them.
- The licences of the two new papers are unverified after four routes, the last a refusal by the publisher's site
  (the table above, with the addresses for the owner to open); nothing read says either is open, and only short
  abstract quotations are used.

---

## No. 7. MAR11311 record: unlabelled (Q-A option (iii), engineering to be put to the owner)

**1. The question, from the sheet.**

> `configs/human_gem_corrections.csv` has no kind that removes a reaction (`CORRECTION_KINDS` in `graph/human_gem_corrections.py`), so this needs a new kind or another mechanism, which is engineering to be put to the owner.

Options on the sheet: a new correction kind; another mechanism.

**2. Recommended answer.** Not needed now. If the owner ever rules removal (No. 6), use another mechanism, and one
already exists: add MAR11311 to `REPLACED_HUMAN_GEM_REACTIONS` in `experiments/build_neuronal_graph_variant.py`. No
new correction kind.

**3. Reasoning and evidence.** The record is right that the corrections table cannot remove a reaction: its kinds are
"value", "species_id", "species_name", "species_added", "reaction_species", "reaction_equation",
"reaction_gene_rule", "reaction_name" and "reaction_added" (`mechanistic_pathway_learning/graph/human_gem_corrections.py`,
lines 154-155). But the record did not find the mechanism the neuronal build already has
(`experiments/build_neuronal_graph_variant.py`, lines 383-385):

> `# Human-GEM reactions the curated set replaces, deleted with every edge they carry`
> `REPLACED_HUMAN_GEM_REACTIONS = {"MAR01527": "Sodium Transport (Uniport) lumps the Nav, HCN, NALCN, ENaC and TPCN families, whose voltage dependence differs; split into MAR_NAV_SODIUM, MAR_HCN_CURRENT, MAR_SODIUM_LEAK and MAR_ENAC_SODIUM"}`

The importer deletes each listed reaction node (`reactome_import.py`, line 472) and writes the reason into the build
summary. That is the fitting tool for this case, were removal ruled, for three reasons. It acts in the neuronal
build, which is where the pores that stand in for MAR11311 live; the base graph has no pores and would keep
upstream's placeholder. It carries a stated reason per reaction. And it leaves the corrections table doing one job,
correcting Human-GEM against its sources, where a removal kind would also strip the reaction from the flux model.

One thing would need a word if it were used. The dictionary's comment reads "Human-GEM reactions the curated set
replaces", and the build summary reports it under the key `human_gem_reactions_replaced_by_curated_ones`
(`reactome_import.py`, line 936; read again by `experiments/report_build_exclusions.py`, line 811, as "replaced by
curated ones"). Three of MAR11311's four stand-ins are curated reactions; the fourth, `RCT_210420`, is Reactome's. So
the comment, and the entry's own reason, would have to say that one of the replacing pores is a Reactome reaction
(CLAUDE.md, "Code": comments stay current).

MAR01527 is cited here as the mechanism's existing use, not as precedent for the decision: that reaction had genes
and was a pore, which gene-less MAR11311 is not, and No. 6 is decided on MAR11311's own case.

Row 1 would still be needed with removal, since the base build has no pores and would otherwise carry the 15 genes.

**4. Confidence.** High that the mechanism exists and fits (read in the code; its test is
`tests/test_reactome_import.py`, line 380). Not run by this pass with MAR11311 in it.

**5. Moot or conditional?** Moot under the owner's "Yes, option (i)" together with "keep" at No. 6. It becomes live
only if the owner answers No. 6 "remove". The sheet's own note says the same: "Asked only if Q-A (No. 3) is answered
(iii)."

**6. Beyond confirming.** Nothing unless No. 6 is answered "remove"; then one dictionary entry with its reason, the
comment corrected as above, and a test, which is engineering.

---

## No. 8. MAR11311 record: unlabelled (relation to question 29)

**1. The question, from the sheet.**

> if the owner wants MAR11311 treated the same way (one node per population drawing on both sources), that is option Q-A (ii) with the split, and the "both sources" would be Human-GEM's gene list and the existing pore's.

Options on the sheet: treat MAR11311 the same way (= Q-A (ii) with the split); decide MAR11311 on its own under Q-A.

**2. Recommended answer.** Decide MAR11311 on its own under Q-A, which the owner has done with "Yes, option (i)". Do
not carry the store-step treatment over.

**3. Reasoning and evidence.**

- *The two cases differ in kind.* For the three shared store steps (MAR20212, MAR20214, MAR20215) two sources each
  write the same step, so there is a real question of one node or two. MAR11311 is one source's union of four
  populations that the graph already holds apart. There is no second statement of "the same step" to merge with:
  the counterpart of MAR11311 is four pores, not one.
- *Treating it the same way would add nothing.* "One node per population drawing on both sources" means four nodes,
  each taking Human-GEM's genes for that population and the pore's. Measured on the scratch build, the four pores
  already carry all 13 CaV and ORAI genes. Of those 13, Human-GEM's list would contribute none the pores lack. Its
  other two genes, TRPV5 and TRPV6, are on no pore (the record's section 4 table: "none"), and a merge would not
  place them either: they belong to none of the four populations, and whether they enter at all is question 27 (item
  37a (v)), where the record says they "would enter as their own population, not through MAR11311". The pores carry
  more: the
  alpha2delta, beta and gamma subunits, STIM1 and STIM2, the voltage gating and the driving force. The merged nodes
  would be the pores as they stand.
- *What Human-GEM does add is recorded anyway.* Its seven references and its gene list are in the record and, under
  row 1, in the `pinned_value` and sources of the corrections row. So upstream's evidence is kept as a source for the
  pores' membership without a second node. In that sense the pores already draw on both sources.
- *CLAUDE.md's rule is the record's point.* "A ruling on one is not precedent for the other; each is settled by the
  physiology of its own case, and the relation is recorded so the two can be read together." The record's section 9
  records the relation.
- *The premise is not yet a recorded ruling.* The owner's words on the store steps, "I don't mean have two nodes in
  the graph. I meant have one node based on the two sources obviously", are in the session's scratch notes;
  `docs/open_decisions.md` on `origin/main` at `a317d31f` does not hold them (searched again in round 2: 0 hits for
  "one node based on the two sources"; the same at `df43906c`), and the Golgi pair record calls "One merged reaction
  node per shared step", with the merge curated by P2, "the session's reading of those words". So there is, today,
  nothing recorded to extend to MAR11311 even if extension were right.
- *The Golgi pair does not bear on it.* That record (`golgi_calcium_pair_2026-12-08.md`) reads whether neurons have a
  Golgi store with uptake and release; its options are about a store pool. Nothing in it concerns plasma-membrane
  entry.

**4. Confidence.** High. It would change only if the owner said they do want Human-GEM's union reaction itself to be
the node the pores are merged into, which is option (ii) and the opposite of "Yes, option (i)".

**5. Moot or conditional?** Settled by "Yes, option (i)": the sheet maps "treat the same way" onto option (ii), which
the owner did not choose. What remains is only for the owner to confirm that their store-step words were not meant to
reach MAR11311.

**6. Beyond confirming.** Nothing. For the session: when the store-step words are recorded, the row can say in one
clause that MAR11311 was decided apart (No. 8), so the two can be read together.

---

## No. 9. MAR11311 record: Q-B

**1. The question, from the sheet.**

> Q-B. MAR11311's direction

Options on the sheet: (a) one-way inward, by a corrections row; (b) left reversible, kept out of the electrical pass;
(c) a general rule instead of a row.

**2. Recommended answer.** None needed. Q-B falls away under the owner's "Yes, option (i)". Row 3 of the proposed
rows file (the `reaction_equation` row) is not applied.

**3. Reasoning.** The record: "Needed only if MAR11311 keeps genes ((ii) or (iv)); under (i) and (iii) it never
reaches the electrical pass." With no gene the reaction is not a pore, so the importer's refusal of a reversible pore
never meets it. This pass confirmed on the scratch build that gene-less MAR11311 has no conductance, driving-force or
ion-pool edge. The reaction stays as v2.1.1 writes it, "MAM01413e <=> MAM01413c".

For the record only, should the question ever return: the record's reading that net movement through these channels
is inward stands on its own sources (Silver and Erecinska 1990; Raimondo et al. 2015; Zheng et al. 2015; E_Ca of
about +129 to +137 mV), and the three ORAI entries in the saved UniProt files do carry
"PhysiologicalDirection=right-to-left; Xref=Rhea:RHEA:29673". This pass did not re-derive it and recommends nothing
from it.

**4. Confidence.** High that it is moot. It returns only if Q-A is re-ruled (ii) or (iv).

**5. Moot or conditional?** Moot by the owner's answer to No. 3. Section 6.15 of the sheet groups it with upstream's
later forms (pull request 1177 makes the reaction one-way on `develop`); that grouping asks nothing more of MAR11311
under option (i). If a later release carries develop's bound, the reaction's bounds would change at the next
re-anchoring with no row of the project's involved, and a gene-less one-way reaction is still not a pore.

**6. Beyond confirming.** Nothing.

---

## Summary

| Sheet No. | Label | Recommended answer | Confidence |
| --- | --- | --- | --- |
| 5 | Section 4, which representation is closer to physiology | 37a's separate populations, the choice the owner confirmed at No. 4; the owner is asked whether "4 confirm" also answers No. 5 | High |
| 6 | Open under Q-A option (i): does the gene-less route stay | Keep it for v5; it is inert in the encoder on the 6 December scratch build under the registered `forward_cone` normalisation; confirm that on the rebuilt graph and reopen only if it fails. Still live; the owner chooses | Moderate |
| 7 | Q-A option (iii), how a reaction would be removed | Moot unless No. 6 is answered "remove"; then `REPLACED_HUMAN_GEM_REACTIONS`, an existing mechanism, not a new correction kind | High |
| 8 | Relation to question 29 | Decide MAR11311 on its own; settled by "Yes, option (i)"; the store-step words are not carried over | High |
| 9 | Q-B, direction | Falls away under option (i); row 3 not applied | High |

---

## Corrections after verification round 1

Made 8 December 2026 on Fable 5.2 (`claude-fable-5-2`), in place, after `A_mar11311.verify_round1.md`. Each finding was
re-checked against its source before the text was changed; the log is `A_mar11311.fix_round1.progress.md`. The file as
it stood before is `A_mar11311.before_fix_round1.md`. No finding is disputed. None of the five recommendations
changed. Graph re-measurements are on the same scratch build of 6 December 2026 (`pores37a/build/graph_full_neuronal_pores`,
Human-GEM v2.0.1 and Reactome release 98), not the v5 graph and not a v2.1.1 graph.

| Finding | Re-checked against | Correction |
| --- | --- | --- |
| Blocking, No. 6: reason 4 gave the owner words that are the session's and the record's | The brief (the owner's words are "3 accept suggestions" and "Yes, option (i)"); the record, Q-A option (i): "the rebuild does not stop on it" | Reason 4 now quotes the record for its words and names the rest as the session's reading, "not the owner's" |
| Blocking, row section: "neither held branch carries a MAR11311 row" was false | git, on the local branches: `humangem-v211-ready` at `68ef14da` (16:41:22 UTC, 8 December 2026), row at line 55 of its corrections table, ruling cell read out of the CSV; `humangem-v211-adjudicated` at `ac43b9ba`, no row | Three statements restated: the branch line (one branch carries the row; the earlier sentence is named as out of date); the `ruling` cell (already written on that branch, quoted, without "4 confirm", and left to the session and the owner); and the test (the table test covers the row as parsed; no test applies an emptied rule to a model or checks the built graph, searched on the branch) |
| Minor, Nos. 5 and 8: TRPV5 and TRPV6 | v2.1.1's 15-id rule; the scratch graph, where `GENE:TRPV5` and `GENE:TRPV6` carry no catalysis edge (round 1 wrote "regulatory edges only"; they also carry `binds` edges, corrected in round 2); the record's section 4 table (line 209, "none") and section 7 | Both places now say the statement holds for the 13 CaV and ORAI genes, that TRPV5 and TRPV6 are on no pore, and that they are question 27's (item 37a (v)) |
| Minor, No. 6: "the two sources agree on the order" | Both abstracts re-read through the PubMed connector (PMID 9093027, [doi](https://doi.org/10.1006/exer.1996.0186); PMID 139922, [doi](https://doi.org/10.1016/0005-2736(77)90208-5)): according to PubMed, Zeng gives the coefficient and Jilka and Martonosi give none | The sentence is removed. The text now says the number is Zeng's alone and that Jilka and Martonosi support the qualitative statement only. A line adds the membrane potential by the constant-field equation: a factor of 4.9 at -65 mV and 37 degrees C, about 4.4e-18 mol per cm2 per second, the same order |
| Minor, No. 6: the encoder | `linear_response_encoder.py` lines 1227-1260; `configs/registered_rules.json`, `normalisation`: `forward_cone` | The description now names both currency targets (the stored `product_of` edge and the derived `depletes_substrate` edge), the dropped derived `product_opposes` edge, and the normalisation under which "same computed response" holds; the summary row says so too |
| Minor, No. 6: two loose counts | Re-measured: 21 by any edge type, 15 by substrate and product edges (14 inward, 1 outward, `RCT_418309`); the seven consumers of `MAM01413c` listed by id | "21 reactions" replaced by both counts with what each counts; "the pumps and exchangers all take calcium out of it" replaced by the seven reactions, MAR09580 and MAR10371 named |
| Minor, licences of the two new papers | The verification's saved Crossref pages re-opened (Elsevier BV; `tdm` licence entries only). This round also tried the publisher's page: the DOIs lead to `linkinghub.elsevier.com` (two pages saved in `A_mar11311_fix1_pages/`, no licence sentence), and `www.sciencedirect.com` refused the one article page requested with HTTP 403 | Both rows stay "unverified" and now list four routes and what each showed. The source note at the head records the refusal, which was respected, and Crossref's one 429 |
| Minor, row section: "fill one or narrow one" | `configs/human_gem_corrections.csv` at `df43906c` | Now: two fill (MAR02560, MAR02571), two add a gene (MAR20096, MAR20097), one narrows (MAR05339) |
| Minor, No. 5: item 37b cited for the per-pore weight | `docs/preregistration.md` line 2864 (37a (iv), "One weight per pore population") and line 2919 (37b, brain expression) | Citation changed to item 37a (iv), with its words |
| Minor, No. 5 part 5: "can be recorded as covering it" read the owner | The brief: "4 confirm" and "5-36 ask Fable" | Replaced by a question for the owner: whether "4 confirm" also answers No. 5. Part 6 and the summary row follow |
| Minor, No. 7: the mechanism's comment and summary key | `experiments/build_neuronal_graph_variant.py` line 383; `reactome_import.py` line 936; also `experiments/report_build_exclusions.py` line 811, which reads the key | A paragraph says the comment and the entry's reason would need to name the Reactome pore `RCT_210420` if the mechanism were used; part 6 lists it |

Also changed, beyond the findings: the head of the file names the correction round and the page folders, and the
note on refusals is no longer "no site refused". Round 1 left the bibliography drafts in `A_mar11311.bib` unchanged
and left the narrowing of the `jilka1977effect` note to the session; round 2 corrected the drafts (below).

---

## Corrections after verification round 2

Made 8 December 2026 on Fable 5.2 (`claude-fable-5-2`), in place, after `A_mar11311.verify_round2.md`. Each finding was
re-checked against its source before the text was changed; the log is `A_mar11311.fix_round2.progress.md`, and the
edits are in `A_fix2_edit.py`. The files as they stood before are `A_mar11311.before_fix_round2.md` and
`A_mar11311.before_fix_round2.bib`. No finding is disputed. None of the five recommendations changed. The graph
re-measurement is on the same scratch build of 6 December 2026 (`pores37a/build/graph_full_neuronal_pores`, Human-GEM
v2.0.1 and Reactome release 98), not the v5 graph and not a v2.1.1 graph.

| Finding | Re-checked against | Correction |
| --- | --- | --- |
| Blocking, Nos. 5 to 9: the file said the owner's answers were in no row and `origin/main` was at `df43906c` | git in the worktree `land-partD-1208`: `origin/main` is now at `a317d31f`, one commit past the `cb96c447` the verification read, and that commit touches `CLAUDE.md` only; `df43906c..origin/main` is `e3eec057` (17:16:13 UTC), `fa57b29a`, `cb96c447`, `a317d31f`. Row 9.151 read on `origin/main` (copy saved as `A_fix2_open_decisions_a317d31f.txt`, line 261): the quotations the finding gives are there word for word, "Yes, as you read it" among them. Still true at `a317d31f`: no MAR11311 row and five `reaction_gene_rule` rows in `configs/human_gem_corrections.csv`; 0 hits for "one node based on the two sources" in `docs/open_decisions.md`; under the code directories only `experiments/generate_docs_index.py` changed since `df43906c` | Six places restated. (1) The head quotes row 9.151 for the answers to Nos. 1 to 4 and adds "Yes, as you read it" with what the row says it answers. (2) The paragraph on the reading, and No. 6 reason 4: the reading is the recorded row's; "the rebuild does not stop on MAR11311" stays the row's and the record's wording, not the owner's. (3) No. 6 parts 2 and 5: by the row, keep or remove does not hold the rebuild. (4) The `ruling` cell line: the answer to No. 4 is now in row 9.151, which the held branch's cell names. (5) The two statements that still hold carry `a317d31f`. (6) No. 5 part 5 notes that the row does not say "confirm" answers No. 5 |
| Minor, No. 6: `A_mar11311.bib` not updated in round 1 | The file (dated 16:39 UTC; two licence routes in each note; `jilka1977effect` "Second, independent source ... that a protein-free phospholipid bilayer barely passes calcium") | Both notes now list the four routes and what each showed, as the licence table does. The `jilka1977effect` note now says it supports the qualitative statement only, gives no permeability coefficient and does not confirm Zeng's value. No bibliographic field changed. The closing note of round 1 above is restated |
| Minor, No. 6: the ScienceDirect 403 had no saved record, and "17:15" | `A_mar11311_fix1_pages/` (the two `linkinghub.elsevier.com` pages only); the round 1 log (line at 17:16:46 UTC); the saved DOI request (17:14:48 UTC) | The exact time of the round 1 refusal was not recorded, so the table now gives the two times that bound it. To hold a record, the same address was requested once more with `experiments/read_public_page.py` at 18:08:28 UTC: no robots file served, HTTP 403, "the site answered with a refusal or a check that the visitor is human"; the reader's output is saved in `A_mar11311_fix2_pages/`. The refusal is respected; the page was not read another way, and the second article's page was not requested. The note on refusals at the head says so. Both licences stay unverified |
| Minor, No. 8: the Golgi pair record's phrase quoted in lower case | `docs/records/2026-12/golgi_calcium_pair_2026-12-08.md`, lines 33-34: "One merged reaction node per shared step", with the merge curated by P2, is "the session's reading of those words" | Quoted with its capital, and the words between the two quotations given as the record has them |
| Minor, No. 5: "a gene node with regulatory edges only" | Re-measured: `GENE:TRPV5` 11 `activates`, 6 `inhibits`, 2 `binds`; `GENE:TRPV6` 14 `activates`, 9 `inhibits`, 6 `regulates_transcription_of`, 2 `binds`; neither has a catalysis edge | Now "no catalysis edge", with the counts. The same phrase in the round 1 table is corrected |
