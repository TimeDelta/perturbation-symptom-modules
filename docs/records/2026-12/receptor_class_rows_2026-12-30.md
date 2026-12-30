# A curated row may name a receptor class: the eleven rows, the loader guard and the checks

30 December 2026. Decision 9.210, registered as amendment item 66. The owner's ruling came relayed with their
approval from another of their chats: "Yes, let a row carry a class", and then, on the collapse, "Collapse the eight
into four". Engineering throughout; no source was read for this and no curated value was changed except the gene or
class each row names.

## What the ruling settles

Decision 9.208 left three points open. This is the first: whether a row may carry a receptor class with no gene.
The alternatives put to the owner were to keep such rows removed, or to defer until after the fold draw. They took
the class, having been shown what it costs: three sourced effects come back, the loader needs a class node, a class
node has no gene and so cannot reach the brain-expression layer, it needs a registration amendment, and it should
land before the fold draw or not at all.

## Two corrections to the scope as it was first put

Both were checked against `main` at `bf2b2880` and accepted by the session that relayed the ruling.

- **Eleven rows, not twelve.** The GLRA1 row was listed as the same shape as the GABA-A grid rows. It is not: its
  cited study names the alpha-1 subunit, and the row's mechanism was corrected to say so on 29 December 2026 after
  this session wrongly put it among the convention cases. It keeps its gene.
- **The collapse was not among the costs the owner first saw.** Applying the class to the GABA-A grid does not
  relabel eight rows; it replaces them with four. That was put to the owner before it was built, and they ruled on
  it.

## The eleven rows

**Three `alpha-1-adrenoceptor` rows return**, removed by decision 9.208 when ADRA1A came off them. Their mechanism
read "Gq (alpha1; subtype not resolved in cited study)" and now reads "Gq (alpha-1 adrenoceptor; subtype not
resolved in cited study)". Nothing else about them changed.

| population | site | pmid |
| --- | --- | --- |
| serotonergic | somatodendritic | 25547714 |
| GABAergic | presynaptic_terminal | 10691235 |
| glycinergic | presynaptic_terminal | 10691235 |

**Eight GABA-A rows become four.** Each pair was one piece of evidence split in two, sharing population, site, role,
PMID **and an identical supporting quote**, and differing only in which subunit the curator named by convention.
Under a class they would be duplicates on (identifier, population, role, site), so the collapse is what the ruling
requires rather than a loss: the grid had been asserting two distinct receptors where the evidence named one.

| population | site | pmid | was |
| --- | --- | --- | --- |
| serotonergic | somatodendritic | 11071365 | GABRA1 + GABRG2 |
| histaminergic | somatodendritic | 27498778 | GABRA1 + GABRG2 |
| glutamatergic | presynaptic_terminal | 26463733 | GABRA1 + GABRG2 |
| GABAergic | somatodendritic | 11071365 | GABRA1 + GABRG2 |

The table goes from 89 rows to 88, of which 7 are class rows.

## The loader, and the guard that had to come first

`mechanistic_pathway_learning/graph/neurotransmission_regulation.py` minted node ids straight from the cell, so a
blank `receptor_gene` would have produced the node `GENE:` with nothing to stop it. That is why decisions 9.201 and
9.208 removed rows rather than emptying their gene cells. `receptor_identifier` now reads whichever of
`receptor_gene` and `receptor_class` is filled and raises on a row that names both or neither. A gene row is
unchanged. A class row mints `RCPT_CLASS:<class>`, no gene node and no `member_of` edge, and keeps its ligand edge
and its signed regulation edges.

**What a class row cannot do**, stated plainly because it is the cost of the ruling: the brain-expression layer
matches on a gene symbol, so a class receptor is present in the graph and absent from any expression filter. Nothing
in this change hides that.

## Checks

- `tests/test_neuronal_regulation.py` gains two tests: that a class row mints no `GENE:` node of any form and no
  `member_of` edge while keeping its regulation and ligand edges, with a gene row in the same table unaffected; and
  that a row naming both a gene and a class, or neither, raises.
- Its well-formedness test now asserts that every row names exactly one of the two, and keys uniqueness on whichever
  it names. The old key was `receptor_gene` alone, which would have let a GABA-A row and an alpha-1 row on the same
  population, role and site collide on an empty gene cell; both exist in the table after this change.
- Nothing registered counts these rows. `configs/registered_rules.json` holds fifteen rules and none names the
  table, gene nodes or `member_of`; no living document states a row count.
  `data/releases/v0.5/MANIFEST.json` names the table but is pinned to that release.

**Not checked:** the effect on a built graph. The change reaches it at the next rebuild, which will show seven
receptors with no gene node and four fewer GABA-A activation nodes than v0.5 carries.

## The serotonergic row keeps no gene, 30 December 2026 (decision 9.211)

The `alpha-1-adrenoceptor` class row restored above for the serotonergic somatodendritic step (PMID 25547714) was
the subject of the second of decision 9.208's three open points: whether ADRA1B may stand on it, one source naming
alpha-1b for that step in words. The owner ruled, relayed with their approval: "No, leave it without a gene". So the
row stays exactly as this record describes it, and nothing in the table changed.

**The ground is worth separating from the no-analogy rule**, because they are different objections and only one
applies here. The no-analogy rule of `CLAUDE.md` forbids putting a sibling isoform, a paralogue or another family
member on a step a source names for a different one. That is not this case: a 2018 study names alpha-1b for this
step, in the right nucleus, for these cells. What is missing is the experiment behind the naming — no source ties
the effect to the subtype by measurement — and the owner ruled that an attribution without a subtype-resolved
measurement does not count as naming.

That is a narrower test than the no-analogy rule and bites where the no-analogy rule does not. It is recorded here as
the ground of this ruling and **not** as a standing rule: the owner ruled this row, and whether the test generalises
to curation at large has been put to them and is not decided.
