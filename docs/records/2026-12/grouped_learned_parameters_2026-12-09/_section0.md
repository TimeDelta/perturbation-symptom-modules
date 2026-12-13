## 0. The answer in brief

**Grouping fits the owner's words and the registered precedents, but binary labels identify a grouped value only
under conditions, and some quantities not at all.** Four derived facts decide most of it (section 2):

- a complete loss passes every edge map as -1, whatever e (OD:201's "f(-1) = -1");
- near rest, e is seen only through the edge's slope g w e;
- anything else that scales the response (a relation's gain, the head's readout slope) takes that slope away and
  leaves only the curvature, whose information grows like x^4;
- at rest, the invisible changes of (gains, e's) number the connected components of the relation-by-group graph.

The six questions, on synthetic graphs (test values; SE = standard error; e in (0, 1], planted 0.5):

- **(a) A per-edge learned e** (the excluded reference). Not identified:
  - SE 1.14 at moderate sizes and 0.25 at large ones, with 10 perturbations on the edge and everything else known;
  - inf for an edge that only held-out perturbations move, or whose target reaches no module node;
  - inf for 92 to 97% of edges when every edge is learned, on a graph with loops.
- **(b) A group e shared by k edges.** SE = s / sqrt(edge-perturbation pairs) while something else pins the scale.
  - At k = 20 with 10 perturbations per edge: 1.29 (small), 0.28 (moderate), 0.08 (large).
  - When every edge's e is learned in groups, the groups' common level is not identified at small or moderate sizes:
    one group's SE stays about 75 whatever k, and at large sizes 90% of fits fall between 0.17 and 1.0.
  - Contrasts between groups are identified: the log-ratio has SE 0.71 at k = 20 and 0.44 at k = 50.
- **(c) A shared operator blend.** Q18 is reproduced: 0.504 and 0.252 at head slopes 3 and 10.
  - Sharing helps as 12.5 / sqrt(k n).
  - Only a perturbation that moves two inputs of one node at once informs it; one moving input gives exactly zero.
  - From single seeds reaching both inputs, SE is 0.5 to 6 at k = 100.
  - A generalised-mean exponent is informed by one input too, but weakly (SE 0.42 at k = 100, large sizes).
- **(d) A group e with the gain per relation.** Near rest only their product is seen (correlation -0.999).
  - Large perturbations separate them, at a cost of a factor 1.4 to 6 on SE(e).
  - Complete losses separate them too, but only with the gain as a multiplier and the head's curve traced.
  - With e grouped by relation type, 37f (4)'s fallback headroom and that relation's gain are one quantity at rest.
- **(e) Shares from group logits.** Identified as contrasts between groups that meet at nodes. They are slopes at rest,
  so no curvature is needed.
  - SE 0.40 (moderate) and 0.135 (losses+large) at 100 mixed nodes.
  - Not identified from losses alone with the head learned.
- **(f) A group value standing in for spread-out true values.** It leaves an error that more data never removes: 17 to
  46% of the target here.
  - A sourced value within a factor 1.4 beats it everywhere tested.
  - Per-edge learning is worse than the group.
  - Shrinkage toward the group gives the group's error.

**Must be sourced or fixed**, because labels cannot identify it (section 10):

- per-edge e;
- the common level of the groups, unless sourced edges pin the scale;
- one of a relation's gain and that relation's group e wherever the data are mostly small, or else the grouping
  should cross relation types;
- operator blends;
- shares of groups that never meet another group;
- the spread within a group.

**For the owner** (section 11): whether "no learned per edge" bears on 37h's per-pair offset (PR:3219), with five
more questions.
