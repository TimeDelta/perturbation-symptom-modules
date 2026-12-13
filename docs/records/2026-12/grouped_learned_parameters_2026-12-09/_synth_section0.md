**Every quantity the operator table uses can meet "no learned per edge"**: each is sourced per edge and fixed, or one
learned value shared by a group, or fixed by the table. Three of the design's rows had to change for that to hold
(section 6). Binary labels identify a group value only relative to something that pins the scale, and never the spread
of true values within the group.

**Sourced per edge and fixed, with no learned value on top:**

- an edge's elasticity e = K/(K + S0) where Km and S0 are sourced. 9.81 (4)'s first level puts it on the edge "as a
  fixed weight with no nonlinearity ... adding no learned parameter" (OD:201). None is held yet;
- the stoichiometric exponent (held on Human-GEM edges, BPG:227);
- a compound's occupancy, from 37h's sourced affinities and item 29;
- each pore's weight at `VM_c` (held, MP:233) and the Nernst map;
- a Hill coefficient, where sourced (37e);
- an isozyme's share, if taken from expression within a cell class (question 5).

Whether a sourced per-edge range is instead learned inside its bounds, as 37g already does for affinities, is question
1.

**Learned, one value per group:**

- **e at positive-sign factor edges**: the relation's existing gain, read as the map's e, per relation type (37f (4)'s
  grain) or per relation x cell class with one channel per class;
- **the weight w at sum edges**: the existing gain per relation x channel, as it is today;
- **the cyclase's stimulated share**: per relation x channel, as ruled under 9.97 (OD:217);
- **a pool's outside-sink share (lambda) and a reversible reaction's reverse-to-forward ratio (rho)**: per node kind x
  compartment and per group of reactions, each replacing two gains that are then fixed. As built, rho reaches Human-GEM
  reactions only, since every Reactome reaction is imported as not reversible (RI:590);
- **shares**, only between groups that meet at nodes (a group value can never separate members of one group); an
  endogenous ligand's site affinity per group only if question 6 allows.

Any of these whose only bound is its definition stays fixed until 37g's reach is ruled (question 2). Each grouping is
its own decision, and a group needs a minimum size, since a group of one edge is a learned value per edge (question 4).

**Fixed by the table:**

- e = 1 at sum edges, and on the relations 9.81 (3) keeps linear;
- isozyme shares equal unless sourced, pore shares equal within each ion, independent sites, Hill n = 1 where
  unsourced;
- the relation gain at 1 at site, `VM_c`, catalyst, balance, reversible and substrate-exponent edges, and the entry
  gain at 1 where occupancy is sourced;
- a factor of negative sign is not built on 1 - f_e(x), which falls below zero for e > 1/2 (a Fable question).

**The operator itself should not be learned per group.** It is fixed by the table, each row after its Fable question.
A perturbation that moves one input of a node carries exactly no information on a blend of sum and product; minimum and
product differ only when two inputs move; and a blend of two laws has no physiological reading unless a Fable pass
finds one, which CLAUDE.md's rule that "the closest version to physiology is used" would require. If the owner wants
the data heard on it, the place is a separately reported robustness reading on combined perturbations (question 7).

**What the existing per-relation gain already covers.** It is one learned value per relation and channel that
multiplies every message of its relation (LRE:1302-1307, 1719), below 0.9 in this build (PR:4126).

- At sum edges it already is the group-learned weight.
- It already learns the cyclase's stimulated share (9.97).
- Read as e at factor edges, it is also 37f (4)'s learned fallback (under the edge reading, which is open) and 9.81
  (3)'s "relation's shared linear gain" (OD:201).
- Elsewhere it only duplicates a held or group value.
- It does not cover the curvature at sum edges, shares within one group, competition at a site, or any spread within
  its relation. The study sheet already names the last as the "one global ratio" problem (SS:160).

**What binary labels can identify** (section 2; test values on synthetic designs, nothing on the project's graph):

- **A per-edge e: no.** With 10 perturbations on the edge its SE is 1.14 at moderate sizes and 0.252 at large ones,
  and on a graph with loops 92 to 97% of edges are unidentified when every edge is learned.
- **A group e: relative to a pinned scale.** SE falls as 1/sqrt(edge-perturbation pairs) while sourced edges pin the
  scale (0.281 at 20 edges, moderate sizes). With nothing sourced, the groups' common level is weakly located at best
  (SE 0.69 to 75 at moderate sizes, by graph depth and head). Contrasts between groups are identified.
- **A group e beside the same relation's gain: one number near rest** (SE 26 to 51 times larger). Reading the gain as
  e removes the pair.
- **A group value carries an error set by the spread within the group**, which more data do not remove. A sourced
  value beats it only where that spread exceeds the source's own error.

**For the owner** (section 4): eight questions, the first whether "no learned per edge" reaches 37h's per-pair offset
and four other per-edge learned values ruled or built before 9 December.
