import sys
p=sys.argv[1]; t=open(p).read()
def rep(old,new):
    global t
    assert t.count(old)==1, (t.count(old), old[:70])
    t=t.replace(old,new)

# header
rep("Written 8 December 2026 on Fable 5.2 (`claude-fable-5-2`, the model this pass's system prompt states). These are",
    "Written 8 December 2026 on Fable 5.2 (`claude-fable-5-2`, the model this pass's system prompt states), and corrected\nthe same day on the same model after verification round 1 (the corrections are listed at the end). These are")
rep("Pages saved by this\npass: `A_mar11311_pages/`.",
    "Pages saved by this\npass: `A_mar11311_pages/`; by the verification: `A_mar11311_verify1_pages/`; by the correction round:\n`A_mar11311_fix1_pages/`. The file as it stood before correction is `A_mar11311.before_fix_round1.md`.")

# licence rows (minor 5)
rep("| **Unverified.** The connector's copyright tool returns \"not_available\"; Europe PMC gives `isOpenAccess: N` and no licence (saved `A_mar11311_pages/fd53e814810b7274.txt`). Short quotation only. Address for the owner: `doi.org/10.1006/exer.1996.0186` |",
    "| **Unverified after four routes.** (1) The connector's copyright tool returns \"not_available\". (2) Europe PMC gives `isOpenAccess: N` and no licence (saved `A_mar11311_pages/fd53e814810b7274.txt`). (3) Crossref (read by the verification, saved `A_mar11311_verify1_pages/c27403183b5bdb90.txt`, re-opened): publisher \"Elsevier BV\", one licence entry, `content-version: tdm`, `https://www.elsevier.com/tdm/userlicense/1.0/`, which is Elsevier's text-mining licence and not an open one. (4) The publisher's page: the DOI leads to `linkinghub.elsevier.com` (saved `A_mar11311_fix1_pages/5135c0763afc7995.html`, a redirect page with no licence sentence, carrying `tdm-reservation` \"1\"), and the article page on `www.sciencedirect.com` refused the reader with HTTP 403 (17:15 UTC, 8 December 2026); the refusal is respected. Nothing read says the article is open. Short quotation only. Address for the owner: `doi.org/10.1006/exer.1996.0186` |")
rep("| **Unverified**, same two routes with the same answers (saved `A_mar11311_pages/f4e9881acc80ff3b.txt`). Short quotation only. Address: `doi.org/10.1016/0005-2736(77)90208-5` |",
    "| **Unverified after the same routes.** Connector \"not_available\"; Europe PMC `isOpenAccess: N`, no licence (saved `A_mar11311_pages/f4e9881acc80ff3b.txt`); Crossref (saved `A_mar11311_verify1_pages/0acd1e25d935e829.txt`, re-opened): \"Elsevier BV\", two licence entries, both `content-version: tdm`, `https://www.elsevier.com/tdm/userlicense/1.0/` and `https://www.elsevier.com/legal/tdmrep-license`; the DOI leads to `linkinghub.elsevier.com` (saved `A_mar11311_fix1_pages/34d426cff98aae42.html`, the same kind of redirect page), and its ScienceDirect page was not requested after that host refused the other article. Short quotation only. Address: `doi.org/10.1016/0005-2736(77)90208-5` |")
rep("No page read carried text addressed to an AI assistant. No site refused, no check on the visitor was met, no\npermission request went unanswered. Nothing of the owner's went into a request.",
    "No page read carried text addressed to an AI assistant. One site refused: `www.sciencedirect.com` answered HTTP 403\n(a refusal or a check on the visitor) to the one article page requested in the correction round, and was not asked\nagain or read another way. Crossref answered 429 once to the verification and was read on the retry. No permission\nrequest went unanswered. Nothing of the owner's went into a request.")

# row section (B2, minor 6)
rep("| `ruling` | the draft has \"PROPOSED 8 December 2026, not ruled\". The session replaces it with the owner's words once they confirm the reading: \"3 accept suggestions\" and \"Yes, option (i)\" (8 December 2026), and \"4 confirm\" for the reading the option rests on |",
    "| `ruling` | the draft has \"PROPOSED 8 December 2026, not ruled\". On the held branch `humangem-v211-ready` (below) the session has already written the cell: \"9.151 Q-A option (i) (the owner, 8 December 2026, on sheet No. 3 of docs/records/2026-12/owner_question_sheet_2026-12-08.md: \"accept suggestions\", then, asked whether that is option (i), \"Yes, option (i)\")\". It does not carry the owner's \"4 confirm\", the answer to the reading option (i) rests on; whether to add it is for the session and the owner, and this pass edits nothing |")
rep("| `note` | as drafted, with two edits: drop \"Alternative to the next row, not to be applied with it\" (the next row is not taken), and keep \"Not measured on a v2.1.1 graph\" until the rebuild |",
    "| `note` | as drafted, with two edits: drop \"Alternative to the next row, not to be applied with it\" (the next row is not taken), and keep \"Not measured on a v2.1.1 graph\" until the rebuild. The held branch's row has both |")
rep("""No row in the table today empties
  a rule (the five `reaction_gene_rule` rows fill one or narrow one), so this is the first of its kind. A test that an
  emptied rule leaves the reaction with no catalyst edge is engineering for the session before the rebuild relies on
  it.
- Neither held branch (`humangem-v211-ready`, `humangem-v211-adjudicated`) carries a MAR11311 row yet.""",
"""No row in the table on `origin/main`
  (`df43906c`) empties a rule: of its five `reaction_gene_rule` rows, two fill an empty rule (MAR02560, MAR02571, 0 to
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
  No. 6 asks for on the rebuilt graph.""")

# No. 5 (minor 7, 1, 8)
rep("The project's cell-class weights (item 37b) act per pore population; a\n  union node has no single expression profile to weight.",
    "The project's weights are per pore population (item 37a (iv),\n  `docs/preregistration.md` line 2864: \"One weight per pore population\"); a union node has no single expression\n  profile to weight.")
rep("between them carry all 13 CaV and ORAI genes as catalysts, none missing. So choosing 37a's form\n  drops no gene from the graph.",
    "between them carry all 13 CaV and ORAI genes as catalysts, none missing. So choosing 37a's form\n  drops none of those 13 from a pore. The other two genes of v2.1.1's rule, TRPV5 (ENSG00000127412) and TRPV6\n  (ENSG00000165125), are on no pore: on that build each is a gene node with regulatory edges only. Under option (i)\n  they catalyse no calcium entry anywhere in the graph. That is the record's question 27 (item 37a (v)), which is\n  asked on its own and which this answer does not decide.")
rep("Under \"Yes, option (i)\" there is nothing further to decide here; the owner's confirmation of\nNo. 4 can be recorded as covering it.",
    "The owner sent No. 5 to Fable (\"5-36 ask Fable\") and has not said that \"4 confirm\"\nanswers it too, so that is a question for the owner and not something to record on their behalf: *does your \"4\nconfirm\" also answer No. 5, or do you want No. 5 ruled separately?* This pass's recommendation is the same either\nway.")
rep("**6. Beyond confirming.** Nothing.\n\n---\n\n## No. 6.",
    "**6. Beyond confirming.** One question for the owner, above: whether \"4 confirm\" also answers No. 5. TRPV5 and TRPV6\nstay with question 27.\n\n---\n\n## No. 6.")

# No. 6 encoder (minor 3)
rep("""- So nothing reaches MAR11311: its only incoming edge leaves a currency node and is dropped, and no gene catalyses
  it. And what it sends goes to a currency node, which passes nothing on. In the encoder it is inert. Keeping it and
  removing it give the same computed response on that graph.""",
"""- So nothing reaches MAR11311. The encoder drops every edge whose source is a currency node
  (`linear_response_encoder.py`, lines 1259-1260, `keep = ~non_propagating_nodes.bool()[source]`). That takes the
  stored `substrate_of` edge from `MAM01413e` and also the derived `product_opposes` edge the encoder adds from
  `MAM01413c` because the reaction is reversible. No gene catalyses it.
- What it sends goes to two currency nodes, not one: the stored `product_of` edge to `MAM01413c`, and a derived
  `depletes_substrate` edge to `MAM01413e` (lines 1227-1237). Both pass nothing on.
- In the encoder it is therefore inert, and keeping it and removing it give the same computed response on that graph
  **under the registered normalisation, `forward_cone`** (`configs/registered_rules.json`: "counting only the edges
  whose source the seed can reach, per seed"). No seed reaches MAR11311, so its two outgoing edges never count. Under
  the other normalisation, `total_in_degree`, they would sit in the divisors of the two calcium nodes and removal
  would change those nodes' incoming weights slightly. So "inert" is a statement about the registered setting.""")
# counts (minor 4)
rep("The four pores write the neuronal pool `NEURON_MAM01413c` (21 reactions join\n  `MAM01413e` and that pool; MAR11311 is not among them).",
    "The four pores write the neuronal pool `NEURON_MAM01413c`. Fifteen reactions join\n  `MAM01413e` and that pool by substrate and product edges, 14 inward and 1 outward (`RCT_418309`); counting any edge\n  type, cofactor and regulatory edges included, it is 21. MAR11311 is in neither count.")
rep("The pumps and exchangers all take calcium out of it. So MAR11311 is one of the two statements in the graph",
    "Seven reactions take it as substrate: five one-way calcium exporters (MAR00119 \"Ca ATPase\"; MAR07629, MAR07630,\n  MAR07631 and MAR07632, transports of Ca2+ from cytosol to outside), MAR09580 (\"transport of Li+ (cytosol to\n  extracellular)\", one-way, one gene) and MAR10371 (\"Transport of Homocarnosine\", reversible, no gene). So MAR11311 is one of the two statements in the graph")
# derivation (minor 2)
rep("""- Derivation, written out: flux = P x (outside minus inside) = 4.46e-13 cm/s x (2.0e-6 - 7e-11) mol/cm3 = 8.9e-19
  mol per cm2 per second, using the registered 2.0 mM and 70 nM. Over 1,000 square micrometres of membrane (1e-5 cm2)
  that is about 5 calcium ions a second, or 1.7e-13 A per cm2. The vesicles are lens lipids and not a neuron's
  membrane, so this is an order of magnitude and no more; the two sources agree on the order.""",
"""- Derivation, written out: flux = P x (outside minus inside) = 4.46e-13 cm/s x (2.0e-6 - 7e-11) mol/cm3 = 8.9e-19
  mol per cm2 per second, using the registered 2.0 mM and 70 nM. Over 1,000 square micrometres of membrane (1e-5 cm2)
  that is about 5 calcium ions a second, or 1.7e-13 A per cm2.
- That figure leaves out the membrane potential. With it, by the constant-field equation with inside calcium
  negligible, inward flux = P x outside x u / (1 - exp(-u)), where u = 2 x F x 65 mV / (R x T) = 4.87 at 37 degrees C
  and -65 mV (an assumed resting potential; RT/F = 26.7 mV). The factor is 4.87 / (1 - 0.0077) = 4.9, so about 4.4e-18
  mol per cm2 per second, or about 26 ions a second over the same area. The order of magnitude is unchanged.
- What each source carries. The number is Zeng's alone, from lens lipids and not a neuron's membrane, so it is an
  order of magnitude and no more. Jilka and Martonosi give no permeability coefficient in their abstract; they
  support the qualitative statement only, that a bilayer without the protein is less permeable to calcium by
  "several orders of magnitude" than one with it. They do not confirm Zeng's value.""")
# B1
rep("4. The owner's reading of option (i) is that \"the rebuild does not stop on MAR11311\". Keeping adds no step.",
    "4. The record's option (i) says of its effect \"the rebuild does not stop on it\", and the session's reading of the\n   owner's \"Yes, option (i)\" (given in the brief, and the session's words, not the owner's) includes that the rebuild\n   does not stop on MAR11311. Keeping adds no step.")
rep("- The licences of the two new papers are unverified (addresses in the table above); only short abstract quotations\n  are used.",
    "- The licences of the two new papers are unverified after four routes, the last a refusal by the publisher's site\n  (the table above, with the addresses for the owner to open); nothing read says either is open, and only short\n  abstract quotations are used.")

# No. 7 (minor 9)
rep("MAR01527 is cited here as the mechanism's existing use, not as precedent",
    "One thing would need a word if it were used. The dictionary's comment reads \"Human-GEM reactions the curated set\nreplaces\", and the build summary reports it under the key `human_gem_reactions_replaced_by_curated_ones`\n(`reactome_import.py`, line 936; read again by `experiments/report_build_exclusions.py`, line 811, as \"replaced by\ncurated ones\"). Three of MAR11311's four stand-ins are curated reactions; the fourth, `RCT_210420`, is Reactome's. So\nthe comment, and the entry's own reason, would have to say that one of the replacing pores is a Reactome reaction\n(CLAUDE.md, \"Code\": comments stay current).\n\nMAR01527 is cited here as the mechanism's existing use, not as precedent")
rep("then one dictionary entry with its reason and a\ntest, which is engineering.",
    "then one dictionary entry with its reason, the\ncomment corrected as above, and a test, which is engineering.")

# No. 8 (minor 1)
rep("already carry all 13 genes. Human-GEM's list would contribute no gene the pores lack, and the pores carry more:",
    "already carry all 13 CaV and ORAI genes. Of those 13, Human-GEM's list would contribute none the pores lack. Its\n  other two genes, TRPV5 and TRPV6, are on no pore (the record's section 4 table: \"none\"), and a merge would not\n  place them either: they belong to none of the four populations, and whether they enter at all is question 27 (item\n  37a (v)), where the record says they \"would enter as their own population, not through MAR11311\". The pores carry\n  more:")
# summary
rep("| 37a's separate populations; already covered by the owner's \"4 confirm\" | High |",
    "| 37a's separate populations, the choice the owner confirmed at No. 4; the owner is asked whether \"4 confirm\" also answers No. 5 | High |")
rep("it is inert on the 6 December scratch build;", "it is inert in the encoder on the 6 December scratch build under the registered `forward_cone` normalisation;")
open(p,'w').write(t)
