# Working log: recommendations on five open biology-heavy decisions (14 December 2026)

The log of `bio_decision_recommendations_2026-12-14.md` (CLAUDE.md, "Research passes keep their work on disk"). A
claude.ai session on Fable (`claude-fable-5-2`), at the owner's "do a pass over a small batch of the most consequential
bio-heavy ones that you choose please". Times are UTC.

## Step 1: choosing the batch (about 18:50)

- `configs/decision_status.json` at `1c59f736`: of 143 open decisions, 63 wait on the owner, 50 on a session, 29 are
  records and 1 is external. Of the 63, about 29 turn on biology rather than on the model's design.
- Read in full: 9.54, 9.65, 9.69, 9.75, 9.85, 9.98, 9.110, 9.127, 9.128. Read by status line only: the rest.
- Chosen: **9.54, 9.65, 9.69, 9.98, 9.128**. Each is a question the sources or the graph's own counts can settle, each
  bears on what the graph can represent rather than on a training choice, and none needs a measurement on a graph this
  session cannot reach. Left out of this pass: 9.127 (transporter reversal), 9.110 (the asymmetry, which is a model
  question), 9.85 and 9.96 (the crosswalk, which is one question across three rows and wants its own pass), and the
  compound-target rows 9.117, 9.121 and 9.123, which are long sweeps rather than single rulings.

## Step 2: sources (18:50 to 19:05)

- PubMed connector, abstracts: Badonyi and Marsh 2024 (PMID 39172982), 2025 (PMID 40998763), Collins et al. 2022
  (35917817), Field et al. 2006 (17088553), Hoppa et al. 2012 (22678293), Bauer et al. 2009 (19339603), Wang et al.
  1994 (8046438), Lemeignan et al. 1984 (6744035).
- Full text through the connector (PubMed Central): **Badonyi and Marsh 2025** (PMC12462468) and **Hoppa et al. 2012**
  (PMC3376018). PMC returned no full text for Field et al. 2006 (PMC1859964), the publisher not allowing it, so that
  paper is cited from its abstract and marked.
- Every DOI the draft cites was resolved with the review helpers: 12 checked, 0 not found, 0 retracted. Dolphin 2012
  carries an erratum (`10.1038/nrn3317`), which this draft reports beside it; nothing is quoted from Dolphin here
  beyond what row 9.69 already quotes.

## Step 3: two things the full texts changed (19:05)

- **9.54.** Row 9.54 gives "23.8 to 32.5 percent" for the gain-of-function share of dominant phenotypes. The full text
  bears it out exactly, and gives the rest of the split, which the row does not: in single-phenotype dominant genes
  loss of function 54.6%, gain 23.8%, dominant negative 21.6%; in multi-phenotype dominant genes 48.1%, 32.5% and
  19.3%. That third class is what makes the recommendation possible, since the project reads a dominant negative as a
  loss.
- **9.69.** Hoppa et al. 2012, read in full, states that gabapentin changed neither release probability nor channel
  trafficking in cultured hippocampal neurons. That **disagrees** with Hendrich et al. 2008, which row 9.69 already
  quotes for chronic inhibition. Recorded in the draft, not settled (CLAUDE.md, "Manual curation takes more than one
  source where possible").

## Step 4: counts rechecked against the 14 December build (19:05 to 19:15)

- From `counts.txt` of the v5 slice: `binds` 31,190, `product_of` 28,513, 273,126 edges in all.
- So row 9.98's three stale `binds` counts are now four numbers: 31,118 twice in
  `mechanistic_pathway_learning/` (`evaluation/negative_controls.py`, `graph/plasma_binding.py`), 31,177 in the row,
  and 31,190 in the build of 14 December 2026.
- **A correction for row 9.98**: it cites the 31,177 as "`docs/physiology_audit.md`, v5". That page is stamped 17
  October 2026 at commit `4642a07` on `data/processed/graph_full_neuronal_split_binders_drugs_v4`, so the number is of
  the **v4** graph. Reported in the draft; the row is not edited by this session.

## Step 5: the draft (19:15 on)

- Written section by section. Nothing built, nothing ruled, no table and no code changed.
- `experiments/generate_docs_index.py` gains the draft's file-name pattern, as the two records of this morning did.
- Next: register the draft, run the document tests, commit locally, and ask the owner before pushing.
