# Held-out draw: methods that could reduce leakage further (draft, 28 November 2026)

A draft for the owner, answering "please consider other draw methods that could reduce leakage further". It rests on
the repository at `91bc9b8` (28 November 2026), read only, and claims nothing about the current state beyond what that
commit shows. Nothing outside the repository was read and nothing is cited from memory as evidence: "literature owed"
marks each claim a literature pass must source. Every number below is **history**. Each was measured on an October 2026
table or graph, or on release v0.4, and the table or graph is named beside it. None comes from the graph the draw will
be made on, which 9.151 has not built yet. The only graph on this disk is release v0.4 (built 6 October 2026), so no
number about the draw's graph can be taken here, and none was. This note was not written on Fable. Reading code and
rulings is design work, but reading a recorded number towards a choice is research under CLAUDE.md, so a Fable pass
rechecks those readings before any of them enters a decision row. It was written by a design pass of 28 November 2026
from a map of the current rule, four proposal passes and two critiques. Those were kept in the session's scratchpad and
are not committed; every claim taken from them is restated here with the place in this repository it rests on. Nothing in this note is ruled or built.

## 1. The answer

Four changes would reduce leakage further, and this note recommends all four: hold out a held-out target's own gene
with its disease cluster (M1), draw the gene side as a seeded prefix of whole groups (M2), fit each candidate seed's
ceiling inside that seed's own training rows (M3), and commit the seed order and every free definition of 9.35 before
the 9.151 graph is built (M4). None of them rejects a draw, so none becomes the search 9.35 warns against. A fifth,
M5, closes nothing but reports the reading by an exposure fixed at the draw, which reads no labels. The cost is one
amendment item (9.35 already owes one), a change of gene-side grouping that reverses the choice of 9 October 2026, code
in the split and the draw script, and counts on the draw's graph that read no labels. The reading falls only by what
the removed leak was worth, which is credit taken from the model, not a harder draw selected. Every method that removes
graph neighbours (buffers, community or minimum-cut splits, optimised draws) was rejected: on every recorded graph it
empties the training set or makes the held-out set the most isolated mechanisms, and that changes the question.

M1 and M2 matter most, because each meets a gap between what the rulings assume and what the code does. On a
gene/protein split graph the code leaves M1's identity leak open, although 9.35's decision cell counts it as closed.
And the largest group lands in fold 0 under every seed, so every calibration pseudo-draw holds out the same gene block
the real draw will. Four channels stay open after the four changes:

- a held-out drug's other targets, reached through training genes;
- compound-seeded drugs;
- receptor subtypes;
- the reverse of M1.

They are better bounded by type pairs in the 9.35 adversary, ruled before calibration, than split on.

## 2. What the current rule closes and leaves open

The rule is item 25's target split, gated by 9.35's ceiling as ruled on 24 November 2026. It is built as an unreviewed
draft in commit `2a28851` and has never been run on real data. Channel numbers follow the map.

| # | channel | status at `91bc9b8` | where |
|---|---|---|---|
| 1 | a training drug shares a held-out target | closed by construction (seed-node identity) | `target_held_out_split.py` l.76 |
| 2 | the held-out target's own gene perturbation trains | **open on a split graph.** 9.35's decision cell and the module docstring call it closed, but the target rule never matches a gene seed, and `two_sided_held_out_perturbations` does not pass the gene map | split l.19-21, 78-85, 102-103; item 25 l.1874-1881 |
| 2r | the reverse: a lockbox gene whose protein is a training drug's target | open; on no list | split l.104-108 |
| 3 | every held-out drug has a target no training drug has | closed against drugs; weakened by 2 and 9 | `mechanisms_never_trained` l.112-119 |
| 4 | a held-out drug's other targets are held by training drugs | open by design ("the price of keeping the label exact"); bounded by the 9.35 ceiling once that is registered and built | 9.35; `seen_target_share` |
| 5 | a held-out drug's other targets, reached through training genes | open. The shared-seed channel cannot see it, and the (drug, gene) type pair is unruled | `leakage_only_adversary.py` l.40-50 |
| 6 | gene-gene sharing of a node within k=2 | ruled into the adversary (9.36); never run | 9.36 |
| 7 | sharing reached only by longer walks | not scored; disclosed | `registered_channel_list` |
| 8 | disease entries of 20 or more genes | disclosed, open | prereg l.581-587 |
| 9 | compound-seeded drugs, and seeds on different subunits of one complex | open; unmeasured | `configs/drugs_acting_as_graph_compounds.csv` |
| 10 | off-targets | reported, not split on | 1.3(g); 25c |
| 11 | graph content curated over every perturbation | disclosed; no draw reaches it | 38(c) |
| 12 | selection by redrawing | the seed loop is closed (first passing seed); the free parameters are open; in tension with 25(b2) | 9.35; `leakage_ceiling.py` l.24-42 |
| 13 | the calibration reads labels of rows the draw will hold out | open ("a partial guard"); near-total on the gene side, see below | `draw_held_out_set.py` l.112-115 |
| 14 | perturbations used in development enter the new lockbox | open; not on the channel list | prereg l.144-146, 743-760; 9.120 |
| 15 | combinations drawn apart from their parts | conditional: no combinations are in the draw today | split l.106-108 |
| 16 | the same pair through a second source | closed: a perturbation is held out whole | 38(c) |

**The gene side is not a random draw today.** This follows from the code and sits outside the channel list.
`assign_grouped_folds` (`perturbation_wise_and_pathway_wise_splits.py` l.20-48) works like this:

- It sorts groups largest first, so the seed only orders groups of equal size.
- It gives each group to the fold with the fewest members, and `min` picks fold 0 on a tie.
- The gene side is the non-drugs in fold 0 (`two_sided_held_out_perturbations` l.104-108).

So the largest group is in the lockbox under every seed. The 8 October 2026 amendment found this same behaviour for the
validation fold and fixed it there (prereg l.411-417, l.634), but the held-out draw did not inherit the fix.

The 9.35b record is consistent with this (`docs/generated/leakage_only_adversary.json`; 14 October 2026;
`graph_full_neuronal_split_binders_drugs_v4_enzymes`, `evidence_full_v4`, `better_v2_full_v4`):

- 170 held-out genes in all 20 pseudo-draws;
- a gene-stratum macro advantage over degree_popularity of -0.041607339229220996 in all 20.

Whether the 20 gene sets were identical was not checked: the file holds per-draw summaries only. 170 of 1,414 genes is
12.0 percent, not the "one seventh of each side" the registered `held_out_fraction` means, because the fold sizes count
drugs. Two consequences follow:

- Channel 13 is close to total on the gene side, since every calibration pseudo-draw holds out the block the real draw
  will hold out.
- 9.36's gene statistic barely varies across pseudo-draws, so it can hardly be calibrated.

There is also a possible tie to channel 14. On the October table, development fold 0, where the pilots ran, had the
largest group as its test set (prereg l.418-420). If the rebuilt table's largest group is descended from that block,
fold 0 would put into the lockbox the block the pilots were scored on. Checking this is a label-free membership
comparison, and it is owed.

## 3. The methods

The 20 proposals of the four passes were reviewed by two critics, one on statistics and one on the rulings. Several
proposals turned out to be the same method seen from different angles, and are merged below; the pass ids are given in
brackets. Three methods come from the critics rather than from a proposal pass:

- M2, from both critics;
- M4, from the rulings critic;
- M21, from the statistics critic, who noted that no pass had proposed it.

"Label-free" means the method reads no symptom label of a held-out row.

| | method | what it closes | label-free | cost | rulings touched | verdict after critique |
|---|---|---|---|---|---|---|
| **M1** | Coupled draw, forward closure: a held-out target's gene is held out with its disease cluster (G1, L2(i), C1, E1a) | 2; makes 3 hold against training genes too | yes | gene side's composition changes; forced clusters can push it past one seventh; drug and gene rows become dependent | amends item 25's gene side (l.1874-1881) and 38(a); reverses the 9 Oct grouping (l.988-995) | **recommend**, as an amendment |
| **M2** | Gene side as a seeded prefix of whole groups, nearest one seventh of the genes (critics) | 13 on the gene side; lets the seed order of 12 act on genes | yes | a group larger than one seventh needs a stated rule | keeps item 25's text and the meaning of `held_out_fraction`; replaces the fold-0 code | **recommend** |
| **M3** | Nested calibration: each candidate's ceiling fitted inside its own training rows (C3) | 13 | yes (reads that candidate's training labels only) | one calibration per seed examined; pseudo-draws train on five sevenths, which lowers the acceptance rate | delivers 9.35's "no lockbox label is read"; the 1.1 reading is the owner's to confirm | **recommend** |
| **M4** | Seed order, pseudo-draw seeds and every free definition of 9.35 committed before the 9.151 graph is built (critic) | 12, through the order and the definitions | yes | none beyond deciding them | 9.35 "seed order fixed in advance" | **recommend** |
| **M5** | Readings by a label-free exposure fixed at the draw, plus the accepted draw's rank among the pseudo-draws (E3, G5) | none; shows how far a result rests on 4-6, and how much 12 selected | yes | thin strata (25c was about 7 drugs per draw, 14 Oct 2026, history) | extends 25c; follows 38(d) and (g); adds nothing to H1's family | **recommend**, descriptive only |
| M6 | More type pairs in the adversary: (drug, gene), (gene, drug), (drug, drug); a target-family channel (G2, G4, L2(iii), C2, critic) | bounds 5, 9 and receptor subtypes | yes | each gating channel lowers the acceptance rate, which raises the downward shift | 9.35's channel list; 9.36 ruled genes only | consider: each pair ruled, and gating or reported, before calibration |
| M7 | Three parts of the joint ceiling: acceptance rate shown with the go-ahead; one-sided range rule; depth aligned for cross-type pairs only (C2) | fixes the extrapolation defect of `2a28851` | yes | the range rule lowers the acceptance rate | the 9.35 amendment | consider, into the amendment |
| M8 | Mirror closure: a gene whose protein is a training drug's target kept off the gene side, or those drugs purged (C1, L2(ii), E1b) | 2r | yes | bars most druggable genes' clusters from the gene side, or purges an unmeasured number of training drugs | item 25(a)'s unit ("each target individually"); 38(a); 9.120 | the owner's own decision after counts; not adopted by default |
| M9 | Leakage-lookup baseline reported beside H1, outside its family (E2) | the lookup credit of 4, as a comparator | yes | none if reported only | 38(b)'s six baselines, confirmed 23 Nov 2026 | consider, reported only |
| M10 | Label-provenance channels: ATC class, every disease entry, cited papers (L3) | none; measures three routes on no list | yes | none if reported only | 9.35 part 4 | consider, reported only, gating status fixed before calibration |
| M11 | Purge the genes of a held-out drug's seen targets (G2) | a second copy of 4 and 5 | yes | a third class of row; cluster mates keep the labels | item 2's scope; 9.134; 9.150 | no: bound 5 with M6 |
| M12 | Purge the held-out target's single gene from training (E1a as a purge) | 2, in part | yes | its cluster mates keep the same annotations | item 2's scope | no: M1 closes it whole and scores it |
| M13 | Mask training copies of labels from entries of 20 or more genes that a held-out gene shares (L1) | 8 | yes | changes the registered `label_likelihood`; baselines must read the same mask | `label_likelihood`; prereg l.581-587; 9.134 | no, as a draw method: a label decision first (on Fable) |
| M14 | Stratified target order (C4) | none on average; narrows the high tail of 4 | yes | coarser prefix | item 25(a)'s order | not now; only if decided before calibration, by target class |
| M15 | Buffers of two or more hops; wide purge of neighbours (G3, E4) | 5, 6, 7 | yes | empties training: 515 of about 1,290 development perturbations sat one edge from a held-out seed and 606 two (10 Oct 2026, `graph_full_neuronal_split_binders`); 83.7% of genes form one k=2 block (14 Oct 2026, v4_enzymes) | 9.36; item 25 | reject |
| M16 | Cold intermediate nodes: split on each perturbation's k-step reach (G4) | 6, 7, 9 | yes | membership follows reach size, so degree | item 25; 1.3(g); 9.36 | reject; the complex idea goes into M6 as (drug, drug) |
| M17 | Community or minimum-cut split; optimised draw by integer program (G5, C5) | 4-6 and 9, to their minimum | yes | the search at its limit; the held-out set becomes the most isolated mechanisms | 9.35; 25(b2); 9.120 | reject; the attainable minimum may be a reported line, low priority |
| M18 | Inverse-exposure weighting, or regression to zero exposure (E5) | 4-6, in expectation | yes | the effective sample collapses; AUPRC has no per-perturbation part; a new free curve | 38(a)'s estimand | reject |
| M19 | Time split on first-record eras (L4) | none: the graph carries no dates | only if dated over every cell | membership follows research volume (Spearman -0.62, release v0.4, 23 Nov 2026, history) | 38(d): "It is not a time split" | reject |
| M20 | Source split, or leave-symptom-out (L5) | none across perturbations | partly | the test set leans to disagreements between sources; a held-out symptom is degenerate under the noisy-OR head | 38(a), 38(c), 25(b2), 26c | reject |
| M21 | Cross-fitting: score all seven target folds instead of one lockbox (critic) | 12, 13 and the spread from seed to seed | yes | 7 times the runs; every perturbation is scored, including those development used (14 at its maximum) | 1.1's one-shot lockbox; item 25(d); 9.134, 9.150, 38(g) | not recommended; listed so the owner sees it |
| M22 | One joint ceiling plane over every channel, reading and pooling rule (C2 as written) | nothing shown beyond the current AND of ceilings | yes | not identified while the gene side is fixed; lowers the acceptance rate; past one paragraph | 9.35; 9.36 | not as written; its sound parts are M7 |

M22 has one trap of its own. Measuring depth from the protein for every pair would quietly turn 9.36's ruled two-step
gene channel into the three-step one: 98.2 percent of genes in one block, where the owner accepted 83.7 percent ("Oh
well on the genes"). So alignment applies to cross-type pairs only, as M7 says.

### M1. Coupled draw: a held-out target's gene goes with it

**How it works.**

1. Draw the drug side exactly as now.
2. Find each held-out target's gene by identity, not by a walk. The evidence table lists a drug's targets as gene
   nodes, and on a split graph `drug_seeds_on_proteins` replaces each one by its protein nodes
   (`experiment_data.py` l.369-379, from `read_protein_of_gene`, l.356-366). Inverting that map gives the gene of each
   held-out protein target.
3. Every gene perturbation that seeds such a gene node is held out, together with its whole disease cluster.
4. The rest of the gene side is drawn by M2's prefix, with the forced clusters counted first. Suppose the forced
   clusters alone pass one seventh of the genes. Then a rule written in advance applies. This note suggests stopping
   at the forced set and reporting the overshoot, since refusing the seed would reject a draw on a property of the
   split (25(b2)).
5. In the group bootstrap, a held-out drug and the gene clusters held out with it count as one unit. Otherwise the two
   are treated as independent, which understates the standard error, and with it both 9.35's threshold and H1's
   interval. The units are read from membership alone.
6. Every calibration pseudo-draw applies the same rule.

**Why the grouping changes.** On 9 October 2026 the registration kept `disease_cluster_and_targets` for the
confirmatory reading, because joining a drug to its target genes closed this same channel (prereg l.988-995). Under
item 25 that grouping also joins every drug to every drug that shares any target with it. So a group lands on both
sides in nearly every draw, and `read_lockbox` refuses the result (`experiment_data.py` l.279-282). M1 delivers what
that grouping was chosen for, without the joining of drug to drug, and under `disease_cluster` nothing straddles. So the
closure and the change of grouping are one amendment.

**Why it is an amendment and not a fix.** Item 25 registered that the target rule pulls in no gene, and called that
"as it should be" (l.1874-1881). The closure that 9.35 claims is in the session's decision cell, not in the owner's
ruling cell.

**What it closes, in size** (history, from before item 25: 7 October 2026, `evidence_full_v2`, `graph_full_neuronal`,
`docs/generated/drug_target_leakage.md`):

- 69 of 73 drugs that target a labelled gene had that gene in another fold;
- 66 of 418 kept drug positives were also kept positives of that gene;
- P(drug positive | target gene positive) was 0.28, against 0.17 overall.

The same record warns that an agonist and a lifelong loss need not give the same symptoms. So the transfer is a lookup
to remove, not an identity.

**Physiology.** This is the closest version to physiology. The gene encodes the very protein the drug binds, and item
25's split is sign-blind, which this keeps.

**Two follow-ups, each its own ruling.**

- Extending the closure from the held-out targets to every target no training drug has would make 25c's stratum unseen
  through genes as well. But 25c was fixed "before the draw", so the extension needs a ruling of its own.
- Whether GCH1's or HMBS's protein is a drug mechanism target, so that their cluster could be forced to the held-out
  side, is a label-free check owed under 9.120.

### M2. The gene side drawn the way the drug side is

**How it works.** Shuffle the gene side's whole groups with the seed, and keep the prefix whose gene share is nearest
one seventh. This is the rule `held_out_targets` already applies to targets (`target_held_out_split.py` l.42-64).

**What it changes.**

- The seed decides the gene side, as 9.35's seed order, 9.120's "left to chance" and 9.134's "fix the held-out split
  first" all assume.
- Groups stay whole, and the gene side becomes one seventh of the genes, which is what `held_out_fraction` says.
- The group bootstrap gets many gene-side units instead of about one.

It changes the fold-0 code of `two_sided_held_out_perturbations`, not item 25's text, which says only "by the
registered disease-cluster grouping". It is the counterpart for the held-out set of the 8 October 2026 fix to the
validation fold.

**Two edge cases need a stated rule.**

- A group larger than one seventh, if it comes first in the order, overshoots the fraction. On record the largest
  gene group held 12 percent of the genes (item 25 l.1879-1880, 13 Oct 2026, history).
- As written, the prefix rule returns an empty side when the first unit in the order alone holds more than two
  sevenths. The empty prefix is then nearer the fraction, and the loop stops (l.56-64). An empty side gives a statistic
  that is not a finite number, which `draw_passes` refuses, so such a seed fails rather than passes. The same applies
  to the drug side if any one target is held by more than two sevenths of the drugs. That count on the rebuilt table
  is owed.

### M3. Nested calibration

**How it works.**

1. For the first seed in the order, draw its held-out set, reading no label.
2. Make the pseudo-draws among that seed's training rows only, sized so that each pseudo-held-out set has the real
   draw's absolute size.
3. Fit and invert the curve, and check the seed.
4. If the seed fails, treat the next seed the same way.

Under the draft, pseudo-draws run over every perturbation and only an identical seed is refused. Under M3, no
pseudo-draw of the accepted seed's calibration contains a row that seed holds out. It also answers a question the draft
left open: which rows are the development set before a lockbox exists. The answer is the candidate's own training rows.

**What it leaves.** When earlier seeds fail, their calibrations have read labels of rows that a later accepted seed
holds out. That residue is stated, and it is zero when the first seed passes.

**Cost.**

- One calibration per seed examined. The measurement is slow enough that its script already checkpoints each draw, so
  that a run stopped by the background time limit can resume (`--checkpoint-dir`, `measure_leakage_only_adversary.py`
  l.238-242).
- Pseudo-draws train on five sevenths of the rows, against six sevenths for the real draw. Their statistics therefore
  sit lower, and the real draw may fall above the fitted range. M7's range rule would then refuse it, which lowers the
  acceptance rate.
- The size of the pseudo-held-out sets is chosen before calibration. Smaller sets keep training nearer six sevenths, at
  the price of noisier advantages.

**What the owner confirms.** That a rule fixed in advance, whose value is computed for each candidate after its
held-out set is drawn, is the "bound fixed beforehand" of 1.1.

### M4. Fix everything before the draw's graph exists

9.35 rules that the seed order is "fixed in advance", but not in advance of what. Every statistic the draw checks is
label-free, so anyone holding the graph can compute it. An order written after the graph exists could therefore have
been arranged around per-seed statistics. That is the search 9.35 rules out, reached through the order rather than by
redrawing.

**What is committed.** Hashed in the amendment commit, before the 9.151 graph is built:

- the seed order and the pseudo-draw seeds;
- every definition the draft leaves to the caller: the reading and its one standard error, the curve form, the pooling
  rule, the statistics and how they combine, the type pairs and the edge set, the number of pseudo-draws, the gene-side
  grouping, and which rows count as development;
- what a low acceptance rate does: nothing. The rule stands, and the rate is reported.

### M5. Readings by exposure, fixed at the draw

**How it works.** At the draw, each held-out perturbation gets an exposure. This is the adversary's own support through
the registered channels: the shared-node weight of its training neighbours. It is label-free, recorded in the lockbox
file with its cuts, and hashed there.

- **Drugs:** 25c's stratum (no target in training) against the rest.
- **Genes:** zero exposure, then thirds of the positive exposures. At k=2, sharing is nearly everywhere.

**How it is scored**, as 38(d) and (g) are:

- descriptive, and spending no alpha;
- model minus best baseline;
- `minimum_positives_to_score` per stratum;
- the group bootstrap at 95 percent;
- the adversary's own advantage beside the model's.

Exposure goes with how many targets a drug has, its class, degree and research volume. So a gradient shows where a
result sits; it is not a leakage-corrected estimate.

**One added line.** Where the accepted draw's label-free statistics rank among the pseudo-draws'. That shows how much
the seed loop selected, without looking at any later seed. Keep to one gradient per side, so that the readings stay
within what the owner can follow.

### M6 to M10, briefly

**M6, more type pairs in the adversary.** The adversary sees a channel only if its type pair is covered. Each addition
is ruled on its own, and registered as gating or reported before any calibration on the draw's graph:

- **(drug, gene) and (gene, drug).** Depth is counted from the protein, so a gene's walk takes one step more than a
  drug's (9.36: "At k=1 a gene reaches only its own protein"). This pair sees channel 5 and what M1 and M8 leave.
- **(drug, drug) at k=2.** This sees channel 9, for example melatonin against drugs on MTNR1A or MTNR1B, or drugs on
  different subunits of one complex.
- **A target-family channel.** A held-out target that is new as a node can be a paralogue, such as a receptor subtype,
  of a training drug's target. The graph gave away a held-out target's family 0.90 to 0.97 of the time, against a
  chance rate of 0.09 (`docs/generated/leakage_group_rules.md` l.60, citing `docs/family_in_graph.md`; October 2026,
  history). Its family source needs curating, which is research and needs two sources.
- **(gene, gene)** keeps 9.36's two steps from the gene seed.

**M7, three parts of the joint ceiling.** Put three things into the amendment:

- the acceptance rate on pseudo-draws, computed label-free and shown with the go-ahead;
- a range rule that refuses a draw whose statistic lies above every pseudo-draw. This replaces the extrapolation defect
  of `2a28851`. It is one-sided, because a draw below every pseudo-draw is the cleanest;
- depth alignment for M6's cross-type pairs only.

Keep the per-statistic ceilings unless a fit shows that a joint plane is better determined. The plane cannot be
determined while the gene side is fixed, so M2 comes first.

**M8, the mirror closure.** There are two forms, and each has a cost to count on the draw's graph first.

- **Eligibility.** A cluster that holds the gene of a training target cannot be drawn to the gene side. About 97
  percent of targets train (history: about 6 held targets per draw out of 192, 13 Oct 2026), so this bars most
  druggable genes' clusters from the gene side. Closing it fully also needs target units joined through their genes'
  clusters, which changes item 25(a)'s unit from the owner's "each target individually".
- **Purge.** Training drugs that act on a held-out gene's protein are left out of training and scoring. This keeps the
  composition, but it removes an unmeasured number of training drugs. It lowers the drug reading through less training,
  not through a removed leak, and it has the same tension with 9.134 and 9.150 as M11.

Without either form, M6's (gene, drug) pair bounds this channel.

**M9, the lookup as a comparator.** The baseline exists behind `experiments/run_baselines.py --with-leakage-lookup`
(l.442). It would be reported as "model minus lookup", spending no alpha. It does not enter H1's best-of set, for two
reasons. 38(b) names six baselines and the owner confirmed it on 23 November. And a learned model can draw more from
the same leak than a fixed pooling rule can, so beating the lookup does not show that the margin is free of the leak.

**M10, provenance channels.** `leaked_neighbours` takes any map from a perturbation to keys, so three keys fit without
new machinery:

- drug ATC classes, for label text written for a whole class;
- every disease entry, with no 20-gene cut;
- cited papers, which would need a cap.

They are reported only. Text written for a whole class is a label question, not a draw question: the project already
excluded suicidal ideation because "label events are dominated by class-wide boxed warnings rather than mechanism"
(`docs/experiment_design.md` l.91).

### Not recommended, with the reason

- **M11 and M12, purges of genes.** A single-gene purge leaves the gene's cluster mates training, and they carry the
  same entry's annotations (prereg l.584). A purge chosen by held-out membership is a training-time change set by the
  held-out set. That sits in tension with 9.134, which names this order as the one to avoid, and with 9.150's reason,
  that lockbox membership must not shape the model. M1 closes channel 2 whole and scores the cluster; M6 bounds
  channel 5.
- **M13, the large-entry mask.** It changes the registered `label_likelihood` ("Every pair the label selection keeps
  is counted once"), so it needs an `Amends:` trailer. By its own argument, the masked pairs are the held-out genes'
  labels, so the held-out side would decide a training-time change. The more physiological version is to drop
  group-level entries' annotations as labels everywhere, which does not depend on the draw. That is a label-selection
  decision, and research on Fable.
- **M14, the stratified order.** It lowers no channel on average; it only narrows the tail, which raises the
  acceptance rate. "Only if the acceptance rate is low" would choose the procedure on calibration output, which is the
  search again. Decide it before calibration, by target class (a curated source), or not at all.
- **M15 to M17, splits on graph neighbourhoods.** On every recorded graph, a depth of two or more empties training, and
  one step is M1. A split on reach selects by degree. A community split or a minimum cut is 9.35's leakage-minimising
  search at its limit: the seed means nothing, the held-out set becomes the most isolated mechanisms, and 25(b2), 9.35
  and 9.120 all break. The owner's own sentence in 9.36 is the reason in one line: "without it being able to use that
  gap in targets along the path for generalization, i don't see how it will generalize well".
- **M18, weighting.** It moves the estimand to a hypothetical low-leakage population, and it adds a free curve.
- **M19 and M20, time and source splits.** The graph carries no dates, so a time split closes nothing here, and its
  membership would follow research volume. A source split leans towards disagreements between sources. A symptom split
  cannot be scored by the registered head.
- **M21, cross-fitting.** It is the one method that removes the draw's selection entirely, so it is listed. But it
  replaces 1.1's one-shot lockbox: item 25 itself says "only cross-validation removes the choice, and that is a
  different design", and leave-one-target-out was costed and not taken. It scores every perturbation, including those
  whose outputs informed development (channel 14 at its maximum). And 9.134's sampling from training only, 9.150's
  supports and 38(g)'s read sample would each have to be redone fold by fold.
- **M22, the full joint plane.** See the table. Its sound parts are M7.

## 4. The objection of 9.35, answered once

9.35 makes a criticism of its own premise:

- A leakage number reads no label, so checking it does not select on the outcome.
- The hazard is redrawing. Low-leakage draws hold more unseen mechanism, so they are harder, and a search that
  minimises leakage biases the confirmatory reading downward.

So reducing leakage can change the claim. Here is how each kind of method stands against that.

- **Closing a channel by construction, or making the draw random (M1, M2).** No draw is rejected, so nothing is
  selected. The reading falls by what the leak was worth, which is credit taken away, not a harder draw chosen.
  - M1 does change what is held out: a held-out mechanism is now also held out from gene perturbations. Item 25's rule
    already states that claim (the split module's docstring: "this is what puts a mechanism the model never trained on
    into every held-out drug"), so M1 sharpens the claim rather than changing it. Its one shift is in composition: the
    forced clusters are druggable genes' clusters. That shift is disclosed.
  - M2 replaces a fixed block of genes with a random one. It changes which genes are scored, not what is asked.
- **Fixing the procedure (M3, M4).** These change where the ceiling comes from and when the definitions are fixed.
  Neither compares one seed with another. M3 lowers the acceptance rate a little, because its pseudo-draws train on
  five sevenths of the rows, so it adds a little of the shift described next.
- **Bounding by a ceiling** (9.35 as ruled, and M6 for any channel made to gate). Taking the first passing seed is not
  a search, but it is a selection.
  - Illustrative arithmetic, not a measurement: a normal approximation from the constrained-draws pass, recomputed
    here. Suppose a fraction p of draws pass, and the statistic correlates with the reading by rho. The accepted draw's
    reading then moves by about rho times phi(z)/p of the reading's spread, where z is the p-th quantile. That is 0.11
    at p = 0.95, 0.20 at 0.9, 0.42 at 0.75, 0.80 at 0.5 and 1.27 at 0.25, against 1.87 for taking the lowest of 20
    seeds.
  - So each gating condition added lowers p, and moves first-passing towards a search.
  - The estimand becomes conditional: the model's advantage on a held-out set through which the registered channels can
    carry less than one standard error. The shift can make a pass harder; it cannot produce one.
- **Splitting on neighbourhoods, or optimising (M15 to M17).** These are the search at its limit, or a selection by
  degree. The question becomes generalisation to mechanisms that are isolated from training. Weighting (M18) gets to
  the same place by another route: it moves the estimand to a hypothetical population with little leakage.
- **Describing (M5, M9, M10).** These change nothing. They show the gradient, and how much the seed loop selected.

Item 25(b2) still reads: "The draw is not repeated until the condition holds: rejecting draws on a property of the
split would bias which targets end up held out". 9.35 accepted rejection on a label-free leakage statistic. The
amendment has to say so in those words, and keep rejection on anything read from labels, such as symptom support,
refused.

**What the owner would be choosing between.**

- **(a) The registered question, made cleaner.** A random item-25 draw, with:
  - the identity leak closed by construction (M1);
  - the gene side drawn at random (M2);
  - the contamination of the ceiling removed (M3, M4);
  - what item 25 leaves open by design bounded by one ceiling and disclosed;
  - the reading shown by exposure (M5).

  The leakage left is the price item 25 already accepted, now bounded and shown.
- **(b) A lower leakage number, bought with more gates or with neighbourhood splits.** This gives a narrower question
  (mechanisms isolated from training), a less representative held-out set, and a reading biased downward by an amount
  that grows as acceptance falls.

This note recommends (a). The one dial between the two is which of M6's channels gate, and it is set before
calibration. Showing the acceptance rate with the go-ahead (M7) tells the owner where that setting sits between (a)
and (b). It cannot be a reason to change the gates afterwards, because then choosing the gates becomes the search
(channel 12). M4 writes that down in advance.

## 5. What each method would need

**What every method needs.**

- **The amendment item that registers 9.35**, which is owed before the draw. The preregistration does not yet mention
  9.35, 9.36 or a ceiling.
- **A decision row recording the owner's answers.** It takes the next id free on every branch, and it is shown to the
  owner before it is pushed, since it rests on reading them.
- **The fixes the draft already owes:** the two known defects of `2a28851`, and corrections of the stale text listed at
  the end, made in the same commit.
- **Measurements on the draw's graph only.** None can be taken on this disk: release v0.4 is history, and the graph of
  9.151 is not built. Every count in the last column below is label-free, so it can be run on the new graph before any
  calibration.

| method | ruling (the owner) | amendment item | code | measurement on the draw's graph |
|---|---|---|---|---|
| M1 | the closure; `disease_cluster` as the grouping; the overshoot rule; drug and gene as one bootstrap unit. The extension to every never-trained target is ruled separately | yes: item 25's gene side, 38(a), the 9 Oct grouping. `held_out_fraction` keeps its value; `bootstrap_unit` keeps "group", with its units restated | `two_sided_held_out_perturbations` and its docstrings; `draw_held_out_set.py` (grouping, docstring l.44-46); the same rule in `measure_leakage_only_adversary.py`; the bootstrap units in `score_confirmatory.py`; tests | forced clusters per draw, and whether they pass one seventh of the genes; size of the joined units; whether GCH1's or HMBS's protein is a mechanism target |
| M2 | the two edge-case rules | yes, one sentence: the gene side is a seeded prefix of whole groups | `two_sided_held_out_perturbations`; tests | largest group under the chosen grouping; whether it descends from the 8 Oct block the pilots were tested on; drugs on the most-shared target |
| M3 | whether it meets 1.1; the size of the pseudo-held-out sets | yes | `draw_held_out_set.draw_held_out_set` calls the calibration per seed; `measure_leakage_only_adversary` restricted to the candidate's training rows; `calibrate_leakage_ceiling` | the calibration itself, on the draw's graph; the acceptance rate on pseudo-draws |
| M4 | every free definition (listed in M4) | yes, committed and hashed before the 9.151 graph is built | a file holding the seed order and the definitions, checked by the draw script | none |
| M5 | the exposure, its cuts, one gradient per side | yes, as 25c was | the draw records each exposure; `score_confirmatory.py` reports the strata | none before the draw; cuts fixed at it |
| M6 | each type pair, and whether it gates | yes, in the channel list | the reached-node channel with depth per type; family keys | reach statistics; the family source curated on Fable from two sources |
| M7 | the range rule; showing the acceptance rate | yes | `statistic_ceiling`, `ceilings_of_calibrations` (defect 2) | the acceptance rate |
| M8 | which form, if any, after the counts | yes; item 25(a)'s unit if eligibility | the split, or a purge mask in every runner and baseline | training drugs on held-out genes' proteins per draw; clusters holding druggable genes |
| M9 | a reported comparator only | yes, as a reported reading | `score_confirmatory.py` reports it | none |
| M10 | which keys; reported only | yes, in the channel list | key maps for `leaked_neighbours` | none |

The amendment also has to settle two things. It must say whether item 2's added-drug stratum (prereg l.1144-1148,
which is not marked superseded) still applies under the new draw. And it must reconcile the draw with 25(b2), as in
section 4.

## 6. Literature owed

These are the claims a literature pass on Fable must source before any of them enters a decision row, with the
standard method names to search for. Nothing here is cited from memory.

1. **What a cold split closes when one mechanism appears in two kinds of perturbation (M1).** Search for: cold-target,
   cold-drug and cold-pair splits; cold-start evaluation in drug-target and perturbation-response prediction.
2. **Whether a gene's loss of function and a drug acting on its protein share symptoms, and whether the sign matters**
   (agonist against loss of function; lifelong against acute) (M1, M8). Search for: concordance of Mendelian phenotypes
   with drug adverse effects; genetic evidence for drug side effects; phenocopy of a gene loss by pharmacological
   inhibition.
3. **Group randomisation with forced inclusion, and must-link constrained splits (M1, M8).** Search for: constrained
   (must-link) group splitting; grouped cross-validation and leakage.
4. **The cluster bootstrap when dependent rows sit in separate units (M1, M2, and the open SE question).** Search for:
   whether treating dependent rows as independent understates the standard error; how a bootstrap over perturbations
   compares with a cluster bootstrap. The pseudo-draws use the first (`measure_leakage_only_adversary.py` l.198-203)
   and the test registers the second.
5. **Greedy balanced fold assignment and stratified group k-fold (M2).** Search for: group k-fold assignment by
   size; balanced randomisation under group constraints.
6. **Nested calibration (M3).** Search for: nested cross-validation; selection bias from tuning on test rows;
   calibration of an acceptance threshold without test labels.
7. **Rerandomisation with a pre-specified acceptance criterion (9.35, M7, section 4).** Search for: rerandomisation;
   acceptance-rejection sampling; inference after rerandomisation and the conditional estimand.
8. **Selection on a property correlated with difficulty (section 4, M17).** Search for: optimised against random data
   splits; similarity-based and adversarial splits, and their effect on measured generalisation.
9. **Applicability-domain or similarity-stratified evaluation (M5).** Search for: performance against similarity to
   the training set; reporting of thin strata.
10. **A lookup baseline as a leakage control (M9).** Search for: nearest-neighbour or memorisation baselines in link
    prediction and drug-target evaluation; whether adding a baseline to a best-of comparison changes the level of an
    intersection-union test.
11. **Paralogue sharing (M6's family channel).** Search for: phenotype similarity of paralogous genes; receptor subtype
    selectivity and shared adverse effects; functional redundancy in gene families.
12. **Group-level disease entries (M10, M13).** Search for: how HPO and Orphanet annotate a group-of-disorders entry to
    its member genes, and whether shared group annotations inflate held-out scores in gene-phenotype prediction.
13. **Class labelling (M10).** Search for: class labelling of adverse reactions at the FDA, EMA, MHRA and PMDA; whether
    class text concentrates in Boxed Warning and Warnings and Precautions.
14. **For the rejected methods, only if the owner wants them argued from sources:**
    - purging and embargo in cross-validation (M11 to M13);
    - buffered or spatially blocked cross-validation and the choice of buffer width (M15);
    - node-disjoint, scaffold and community-based splits for graph prediction (M16, M17);
    - balanced graph partitioning (M17);
    - covariate-shift importance weighting and effective sample size (M18);
    - temporal validation when the knowledge graph is undated (M19);
    - agreement between SIDER and OnSIDES, and between OMIM and Orphanet (M20);
    - cross-fitting against a single holdout for a confirmatory test (M21).

## 7. Questions for the owner

1. Should a held-out target's own gene be held out with its whole disease cluster (M1)? This amends item 25's gene
   side, which on 13 October registered zero genes pulled in as "as it should be".
2. If yes, should the gene side's grouping become `disease_cluster`? This replaces `disease_cluster_and_targets`,
   which was kept on 9 October for this same leak, and which under item 25 straddles in nearly every draw.
3. If the forced clusters alone pass one seventh of the genes, should the draw stop at the forced set and report the
   overshoot, or refuse the seed?
4. Should a held-out drug and the gene clusters held out with it count as one unit in the group bootstrap?
5. Should the closure extend from the held-out targets to every target no training drug has? That would make 25c's
   stratum unseen through genes too. Yes, no, or later?
6. Should the gene side be drawn as a seeded prefix of whole groups, nearest one seventh of the genes, instead of
   fold 0 (M2)?
7. Is a ceiling rule fixed in advance, with its value fitted for each candidate inside that candidate's training rows
   (M3), the "bound fixed beforehand" that 1.1 means?
8. Should the seed order, the pseudo-draw seeds and every free definition of 9.35 be committed before the 9.151 graph
   is built (M4)?
9. "One standard error of the test's own reading": should this be the registered group bootstrap's standard error,
   and on which reading (macro or micro; whole set or drug stratum)? The pseudo-draws currently bootstrap over
   perturbations.
10. Which cross-type pairs should enter the adversary, and should each one gate or only be reported? The candidates
    are (drug, gene) and (gene, drug), with depth counted from the protein, and (drug, drug) (M6).
11. Should a receptor-subtype (target-family) channel enter the adversary, with a family-unseen line inside 25c (M6)?
12. If the acceptance rate turns out low, should the registered rule stand unchanged, with the rate reported beside
    the result (M4, M7)?
13. The mirror (M8): once its counts on the draw's graph are known, should it be closed by eligibility, by purge, or
    left to the adversary?
14. Should the result be reported by exposure, with one gradient per side, together with the accepted draw's rank
    among the pseudo-draws (M5)?
15. Should the leakage-lookup baseline be reported beside the result, outside H1's family (M9)?
16. Should disease entries of 20 or more genes (channel 8) be taken up as a label-selection question on Fable,
    rather than as a mask applied per draw (M13)?
17. Should cross-fitting over seven target folds (M21) be ruled out, keeping the one-shot lockbox?
18. Does item 2's added-drug stratum still apply under the new draw?

## Notes

**Stale text found.** These were found while writing and are reported, not fixed, since this pass was read only. A
commit that adopts M1 or M2 corrects them in the same commit.

- The docstring of `target_held_out_split.py` (l.19-21) and that of `held_out_perturbations`, `leakage_only_adversary.py`
  l.40-44, and 9.35's decision cell all say the gene perturbation of a held-out target is held out with it. On a split
  graph, `two_sided_held_out_perturbations` does not do this.
- `experiments/draw_held_out_set.py` l.44-46 says the gene-side grouping is left open "because no ruling settles it".
  Against that, the 9 October 2026 registration (prereg l.994) keeps `disease_cluster_and_targets` for the
  confirmatory reading.

**The model.** This note was not written on Fable. The recorded numbers it reads towards a choice need a Fable recheck
before they enter a decision row: the 9.35b record, the October leakage records and item 25's counts. So does every
item of section 6.

**What was and was not done.**

- No text addressed to an AI assistant was found in the files read.
- The pass edited nothing in the repository. This copy was committed afterwards on 28 November 2026; only its opening
  paragraph, the two lines that name the model and this list were changed.
- No measurement was taken. The one computation was the illustrative arithmetic of section 4, which uses no data.

**Files.** The map, the four proposal passes (graph structure, labels and sources, estimation, constrained draws), the
two critiques (statistics, rulings) and their progress logs were written to the session's scratchpad on 28 November
2026 and are not in the repository.

## Added 28 November 2026: the literature of section 6 and the recorded numbers, read on Fable

This addition is dated 28 November 2026. The text above it is unchanged. Four passes on Fable read the literature
that section 6 owes and rechecked the recorded numbers, and a fifth Fable pass wrote this addition from their reports
and saved copies. Nothing here is ruled or built. The passes edited no tracked file.

**Corrected on commit.** An independent check of 28 November 2026 compared every quotation and bibliography field of
the passes with their saved copies (`data/raw/public_pages/fable_2026-11-28/quote_check_draw_literature.md`). Where it
found a fault that reaches this text, the text was corrected when it was committed, and each such place says "(corrected
on commit)". The check was not run on Fable; it says that if the owner counts a quotation check as research, it needs a
Fable recheck before anything relies on it.

**Where the work is.** Under `data/raw/public_pages/fable_2026-11-28/` (data/raw is gitignored): `draw_literature_a`
(items 1 to 4), `draw_literature_b` (items 5 to 9), `draw_literature_c` (items 10 to 13; its report is in its progress
log and its returned summary, because the report file could not be written), `draw_records_recheck` (the recorded
numbers and the v0.4 diagnostics) and `draw_literature_synthesis` (this text and the merged `bib_entries.bib`). Each
folder holds a progress log and the saved pages with address, time and SHA-256.

**What was read.** 53 papers and 9 regulator or provider documents have new entries in the merged bibliography file.
Five keys this addition cites were already in `docs/references.bib` (corrected on commit; the pass named three): the
three papers read here (`berger1982multiparameter`, `zietz2024probability`, `kuhn2013systematic`) and the two that item
12 cites without re-reading them (`gillis2012guilt`, `ref38_gillis2011`). The 62 new entries were added at the end of
`docs/references.bib` from the merged file when this addition was committed (corrected on commit). Each quotation
gives its location and says whether the full text or the abstract only was read. Quotations taken from Europe PMC's
XML omit reference markers, so each is rechecked against the typeset article before it enters a living document. Item
14 (the rejected methods) was not read: the note owes it only if the owner wants those methods argued from sources.

**How to read the verdicts.** "Supports": a source says what the note says. "Qualifies": the source agrees in part and
adds a condition the note does not state. "Contradicts": the source says otherwise. "By analogy": the source is about
a neighbouring design (pair-input prediction, trial allocation, clustered regression, cheminformatics) and the passes
carried it over to the draw. No source read is about a perturbation-to-symptom graph, so most support here is by
analogy.

**Every repository number below is history.** Each is named with its table or graph and its date. None is from the
graph the draw will be made on (9.151, not built) and none is evidence about that graph.

### A. Section 6, item by item

#### Item 1. What a cold split closes when one mechanism appears in two kinds of perturbation (M1)

Sources: `pahikkala2015realistic`, `park2012flaws`, `nguyen2019phenotypes`, `kapoor2023leakage`, `joeres2025datasail`
(all full text).

- A cold-target split is defined by the entity, not by one kind of row. `pahikkala2015realistic`, setting S3: "the
  target x_t is unseen in the training phase" (section "Experimental settings"). Every row of the held-out target is a
  test row: "Setting 3 is simulated analogously by holding out one-fifth of the columns of the interaction matrix at a
  time" (Figure 1 legend).
- The same leak is named and closed by a target split in the project's own setting, gene phenotypes used to predict
  drug side effects. `nguyen2019phenotypes`: "different drugs in the model often share target genes, resulting in
  shared genetic information between the training and test sets [...] we implemented a custom leave-one-target-set-out
  cross-validation procedure to explicitly test the predictive power of genetics [...] when the tested genetic data
  has never been seen in the training set." (Results, "Cross validation").
- No source treats one mechanism that enters as two kinds of row. `joeres2025datasail`: "DataSAIL's implementation
  also cannot handle similarities between entities of different types, although the theoretical framework allows for
  that." (Discussion).
- The claim has to match the test set. `kapoor2023leakage`, item L3: "The distribution of data on which the
  performance of an ML model is evaluated differs from the distribution of data about which the scientific claims are
  made."; item L3.3: "Another example is selection bias, which entails choosing a non-representative subset of the
  dataset for evaluation." (section "Toward a solution: A taxonomy of data leakage").
- What a model can still use once the target is cold. `pahikkala2015realistic`: "in the settings S3 and S4, successful
  learning always required the use of target-target similarities" (section "Experimental results").

Verdict: **supports M1, by analogy.** The sources support that the leak is real and that the held-out target's gene
row belongs in the test set. They support holding the row out (M1) over purging it (M12): the rows that literature
drops from both sides are rows with one component on each side, and a gene perturbation of a held-out target has none
on the training side. **One qualification.** The note says M1's composition shift "is disclosed". `kapoor2023leakage`
asks for more than disclosure: the claim must be about the distribution the test set is drawn from. So the claim on
the gene side has to be worded for a gene side that is part forced and part random, or the two parts are read
separately. `park2012flaws` points the same way: "we propose that predictive performances should be reported
separately for each distinct test class" (final paragraph). **One consequence the note does not draw.** By the
Pahikkala result, closing channel 2 moves weight onto similarity between a held-out target and trained targets. That
is M6's family channel (item 11).

Not found: a paper on a mechanism shared across kinds of perturbation (one Europe PMC search, 53 hits, the first 25
read as titles). This is "not found by this pass", not "does not exist".

#### Item 2. Whether a gene's loss and a drug on its protein share symptoms, and whether sign and timing matter (M1, M8)

Sources: `nguyen2019phenotypes`, `minikel2025sideeffects`, `minikel2020lof`, `weiss2007rnai` (full text);
`duffy2020tissue` (full text held; the abstract and the headline passages read); `knight2007chemicalgenetics`,
`carss2023safety` (abstract only).

- The overlap exists. `nguyen2019phenotypes`: "drug side effects are more likely to occur in organ systems where there
  is genetic evidence of a link between the drug target and a phenotype involving that organ system, compared to when
  there is no such genetic evidence (30.0 vs 19.2%; OR = 1.80)" (abstract); with the organ systems of the indication
  removed, "from 15.6 to 22.4% (OR = 1.55; 95% CI = 1.45-1.66" (Results, "Enrichment analysis").
  `minikel2025sideeffects`: "SEs were 2.0 times more likely to occur for drugs whose target possessed human genetic
  evidence for a trait similar to the SE" (abstract). `duffy2020tissue`: "a 2.6-fold greater risk of side effects" for
  target genes with five genetic features (abstract).
- It is partial. `minikel2025sideeffects`: "genetic evidence has relatively limited positive predictive value (PPV)"
  (Discussion). `nguyen2019phenotypes` calls the predictive value "modest" (Discussion).
- Neither systematic study used the sign. `nguyen2019phenotypes`: "Here we do not estimate the direction of genetic
  effect (e.g., gain- or loss-of function) because this data is not available for the majority of our genetic signals"
  (Discussion). `minikel2025sideeffects`: "our analysis does not account for direction of effect, either of the drug
  (agonist vs. antagonist) or of the genetic association" (Discussion).
- The sign can flip the symptom. `nguyen2019phenotypes`: "bradycardia has been noted in several trials of
  acetylcholinesterase (AchE) inhibitors [...] the gene encoding AchE, ACHE, has been linked to tachycardia by GWAS"
  (Discussion). The paper counts this as a match at organ level.
- Timing and form of loss. `minikel2020lof`: "LoF variants in constitutive exons should affect all tissues for life,
  whereas drugs differ in tissue distribution and timing and duration of use. [...] Actions of small-molecule drugs
  may not map one-to-one onto genes." (Discussion). `weiss2007rnai`: "In most cases, phenotypes do typically align.
  However, when such experiments are not congruent, the lack of alignment may reflect a true difference in biology
  between RNAi and pharmacological approaches" (section "Phenotypes do not always align").
  `knight2007chemicalgenetics`: "Genetics and pharmacology can elicit surprisingly different phenotypes despite
  targeting the same protein." (abstract only).

Verdict:

- **The transfer exists: supports.** Published odds ratios are 1.55 to 2.0 once indications are removed. The
  repository's history figure is of the same order: 0.28 (67 of 242) against 0.17, about 1.9 as an odds ratio by the
  pass's arithmetic (`docs/generated/drug_target_leakage.md`; `evidence_full_v2`, `better_v1_full_v2`,
  `graph_full_neuronal`; 7 October 2026). The two are not the same quantity. The published figures compare with drugs
  whose target lacks genetic evidence, at organ-system or MeSH-similarity level. The repository's compares with all
  labelled drug-symptom pairs, at symptom level, on an October table.
- **"A lookup to remove, not an identity": supports.**
- **"An agonist and a lifelong loss need not give the same symptoms": supported as an argument and by example, not as
  a measured effect.** No source measures side-effect overlap by sign. This favours the note's sign-blind closure: the
  published enrichment was itself measured sign-blind, so a closure limited to one sign would rest on nothing
  measured.
- **Timing: stated, not quantified.**
- **A finding that bears on size.** In `nguyen2019phenotypes` the model for mental side effects was the one of six
  where target genetics did not add under the target-set split: "It could be that in this subset of the data, side
  effects are more often modulated by off-target effects" (Results, "Cross validation"). This is one study at
  organ-class level. It is a reason to expect a small fall when M1 closes the channel. It is not a reason against
  closing it.
- **M8.** The same sources apply to the mirror. They give no reason on physiology to treat it differently. The note's
  case against M8 is its cost, which is not a literature question.

#### Item 3. Group randomisation with forced inclusion, and must-link constrained splits (M1, M8)

Sources: `saeb2017usecase`, `joeres2025datasail`, `li2016constrained`, `pahikkala2015realistic` (full text);
`roberts2017crossvalidation`, `moulton2004constrained` (abstract only).

- Linked rows stay on one side, and the use case defines the group. `saeb2017usecase`: "record-wise CV often massively
  overestimates the prediction accuracy of the algorithms" (abstract); "For CV to be valid, training and test sets
  need to be independent. The definition of independence, however, depends on the use-case scenario." (Introduction;
  corrected on commit, the pass gave Background).
- Grouping has a cost. `roberts2017crossvalidation`: blocking "may also unwittingly induce extrapolations by
  restricting the ranges or combinations of predictor variables available for model training, thus overestimating
  interpolation errors" (abstract only, read in the Crossref record). `joeres2025datasail`: "minimizing L(π) as
  implemented in DataSAIL indeed leads to harder splits" (Results) and such splits "will lead to overly pessimistic
  results" when the data at inference resemble the training data (Discussion).
- The size target is a tolerance. `joeres2025datasail`: the assignment "respects the split fractions s_i up to a
  relative error ε" (Results, the problem statement).
- A constraint costs randomness. `moulton2004constrained`: "some care may be needed not to overly constrain the
  randomization. There is a trade-off between achieving good balance through a highly constrained design, and
  jeopardizing the appearance of impartiality of the investigator and potentially departing from the nominal Type I
  error." (abstract only).
- The reference draws must obey the constraint. `li2016constrained`: "This permutation test should be performed such
  that only the constrained subset is used to calculate the permutational (sampling) distribution, rather than using
  the entire randomization space" (section 4.5; full text, the author manuscript in PubMed Central).
- Conflicted rows are excluded elsewhere. `pahikkala2015realistic`: "in each train-test split, one has a portion of
  data that can belong neither to the training nor the test sets" (section "Cross-validation", on S4).

Verdict: **qualifies.**

- **Groups kept whole: supports.**
- **M1 step 6, "every calibration pseudo-draw applies the same rule": supports, and it is a requirement.** A reference
  distribution over draws that do not obey the constraint is the wrong one and can inflate the error rate
  (`li2016constrained`). The same holds for the 9.35 ceiling and for M5's rank of the accepted draw among the
  pseudo-draws.
- **The overshoot rule (question 3): the literature's form is a tolerance written before the draw.** No source read
  chooses between stopping at the forced set and refusing the seed.
- **Forced inclusion removes randomness the note does not count.** Given the drug side, the forced clusters are held
  out with certainty. The share of the gene side that is forced, and the number of gene-side units still free after
  forcing, are label-free counts to add to those owed on the draw's graph. Neither Moulton nor Li is about forced
  inclusion as such; the point is carried over by analogy.
- **Contradicts the wording of section 1, "the reading falls only by what the removed leak was worth".** Blocking
  linked rows also takes training rows from near the test rows, so the reading falls for two reasons at once and the
  split does not separate them (`roberts2017crossvalidation`, `joeres2025datasail`; item 8 gives two more sources).
  The second half of the note's sentence holds: no draw is selected.
- **The rejected purges (M11, M12, M8's purge form) are the common practice elsewhere.** This does not contradict the
  note's reasons for rejecting them (9.134 and 9.150, and that cluster mates keep the labels).

Not found: "must-link" in the splitting literature (one Europe PMC search, 56 hits, the first 25 read as titles: all
are constrained clustering). There the same thing is done by merging linked rows into one group before the draw, which
is what M1 does. No primary source was read on forced inclusion in sampling theory.

#### Item 4. The cluster bootstrap when dependent rows sit in separate units (M1, M2, question 9)

Sources: `cameron2015practitioner` (full text, the authors' copy of February 2015; section numbers are that copy's),
`owen2012bootstrapping` (full text, the journal's reprint on arXiv), `abadie2022clustering` (full text, the authors'
arXiv copy of 20 September 2022; the key corrected on commit, here and below, from the pass's abadie2023clustering,
since the saved Crossref and OpenAlex records date the article 2022), `ying2022roc` (full text, author manuscript),
`bouwmeester2013clustered` (abstract only).

- Dependent rows in separate units understate the error. `owen2012bootstrapping`: "naive bootstrap methods that simply
  resample or reweight the observations as if they were IID [...] seriously underestimate the true variance" (section
  1). `ying2022roc`, for the area under the ROC curve: "ignoring inter-eye correlation leads to narrower 95% CI with
  under-estimation dependent on magnitude of inter-eye correlation" (abstract). Its examples show the size can be
  slight: at kappa 0.13 the naive interval was 0.622 to 0.792 against 0.614 to 0.797 by cluster bootstrap (abstract).
- Which rows to join. `abadie2022clustering`: "With clustered assignment, one should cluster the standard errors at
  the level of assignment" (section 7). `cameron2015practitioner`: "we should think about clustering defined in a
  broad enough way to account for that clustering" (section IV.A).
- Few units fail in their own way. `cameron2015practitioner`: "confidence intervals that are too narrow"; "a Wald test
  based on the standard CRVE with critical value of 1.96 had rejection rates of .063, .058, .080, and .115 for number
  of states (G) equal to, respectively, 50, 20, 10 and 6" (section VI, quoting Bertrand, Duflo and Mullainathan).
- Against joining what the draw does not move together. `abadie2022clustering`: "if the units are sampled randomly
  from the population there is no need to cluster. The harm in clustering in this case is that confidence intervals
  will be unnecessarily conservative, possibly by a wide margin." (section 1).

Verdict: **supports, with two qualifications.**

- **Joined units (M1 step 5): supports.** No source measures the size for AUPRC or for drug and gene rows.
- **Qualifies the unit.** The unit is the whole block one held-out target brings in: its drugs, its gene's cluster and
  anything joined to them through a second held-out target. That can be broader than the note's "a held-out drug and
  the gene clusters held out with it". Whether the registered group already joins drugs that share a held-out target
  was not checked in the code.
- **Qualifies more units, and "joined units", as plain gains** (corrected on commit: "more units" is not the note's
  wording and is no longer quoted). Joining lowers the number of units, and with few units the interval is too
  narrow. The note gives about 6 held targets per draw as history (13 October 2026 table). If the drug side again
  rests on a handful of blocks, 9.35's "one standard error" inherits that noise. The count of independent units per
  side is label-free and is owed before the draw.
- **M2's "many gene-side units instead of about one": supports.**
- **Question 9: the two bootstraps are not interchangeable.** A bootstrap over perturbations gives the smaller
  standard error, so a ceiling calibrated with it is tighter than one calibrated with the registered group bootstrap,
  and a draw could pass one and fail the other. The sources support one unit in both, the unit the draw moves
  together. `bouwmeester2013clustered` qualifies the size, for the optimism of a risk model and not its standard
  error: "Resampling of only patients or only clusters showed accurate estimates of optimism in model performance.
  [...] If the number of centers or intraclass correlation coefficient was high, resampling of clusters showed more
  accurate estimates than resampling of patients." (abstract only).
- **An option the note does not list.** Where dependence still crosses units after joining (two blocks whose genes
  share a large disease entry), `owen2012bootstrapping` and `cameron2015practitioner` (section V) resample each
  grouping separately, which errs on the conservative side: "mildly conservative, meaning biased toward overestimating
  the variance" (`owen2012bootstrapping`, abstract). It would change the registered `bootstrap_unit`, so it is the
  owner's call.

Not found: a cluster bootstrap worked out for AUPRC.

#### Item 5. Greedy balanced fold assignment and stratified group k-fold (M2)

Sources: `ivers2012allocation`, `morgan2012rerandomization`, `joeres2025datasail` (full text);
`moulton2004constrained` (abstract only); scikit-learn's documentation of `GroupKFold` and `StratifiedGroupKFold`
(software documentation, **not peer reviewed**, read 28 November 2026; no bibliography entry).

- A deterministic balancing rule is not a random allocation. `ivers2012allocation`: "The pharmaceutical industry [50]
  and other commentators [51] warn against the use of minimization mainly due to higher risk of selection bias that
  comes with predictability of deterministic assignment." (section "Minimization").
- The repair keeps chance. `ivers2012allocation`: "the actual allocation would be chosen randomly from this
  constrained list, thereby achieving an acceptable allocation while retaining randomness in the selection process."
  (section "Covariate-constrained randomization"). `morgan2012rerandomization`: valid inference needs "any
  randomization scheme that can be replicated when conducting the randomization test" (section 2.2).
- scikit-learn (not peer reviewed): `StratifiedGroupKFold` "attempts to create folds which preserve the percentage of
  samples from each class as much as possible given the constraint of non-overlapping groups between splits".

Verdict: **supports the diagnosis and M2, and qualifies one sentence.**

- The pass read `assign_grouped_folds` at `9a16108`. The fold-0 behaviour is as the note says: the seed only orders
  groups of equal size.
- **Stratified group k-fold is not a label-free option.** As documented it stratifies on the class label, so it would
  read symptom labels. The note lists it only as a search term and does not recommend it.
- **Qualifies "the gene side becomes one seventh of the genes".** It becomes one seventh on average and within a
  tolerance, and inclusion is by whole group, not equal by gene. The pass's illustration on synthetic sizes (411
  groups, 1,401 genes, the largest 12.1 percent, 20,000 seeds, through `seeded_group_prefix`; not a measurement on any
  graph) held out the largest group in 9.8 percent of seeds against 15.0 percent for groups of 1 to 6 genes, with a
  share between 8.3 and 20.3 percent. The v0.4 history in part D agrees. `joeres2025datasail` makes the same
  concession with its tolerance ε.

Not found: a peer-reviewed paper on greedy largest-first group k-fold, or on the inclusion probabilities of a "shuffle
and cut at a size target" rule. The survey-sampling literature on unequal cluster sizes was not searched.

#### Item 6. Nested calibration (M3)

Sources: `varma2006biascv`, `cawley2010overfitting`, `kapoor2023leakage` (full text); `ambroise2002selectionbias`
(abstract only).

- `varma2006biascv`: "Proper use of CV for estimating true error of a classifier developed using a well defined
  algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV
  loop. A nested CV procedure provides an almost unbiased estimate of the true error." (abstract, Conclusion).
- On M3's stated cost. `varma2006biascv`: "The mean nested CV error estimate is a slight overestimate of the true
  error (54.2% compared to 50.0%), since the classifier used in each nested CV iteration is based on 39 samples, while
  the classifier used on the test set is trained on 40 samples." (Results, "Nested CV with shrunken centroids and
  SVM").
- `cawley2010overfitting`: "model selection should be viewed as an integral part of the model fitting procedure, and
  should be conducted independently in each trial in order to prevent selection bias" (section 6, Conclusions).
- `ambroise2002selectionbias`: the correction is "performing a cross-validation or applying the bootstrap external to
  the selection process" (abstract only).

Verdict: **supports M3, including its stated cost.** Three limits. The sources measure a model tuned on test rows, not
an acceptance ceiling, so the principle carries over and the sizes do not. The residue the note states (earlier failed
seeds' calibrations have read labels a later accepted seed holds out) is a departure of the kind the sources warn
about; it is disclosed and is zero when the first seed passes, and the sources give no reason to call it negligible
otherwise. Nothing was found on calibrating an acceptance threshold without test labels as a named method.

#### Item 7. Rerandomisation with a pre-specified acceptance criterion (9.35, M4, M7, section 4)

Sources: `morgan2012rerandomization` (full text, the journal's typeset copy on arXiv), `ivers2012allocation` (full
text), `li2018asymptoticrerandomization` (the PubMed abstract and the authors' arXiv version; the journal's text was
refused), `li2016constrained` (full text read by pass a), `moulton2004constrained`, `bruhn2009pursuit` (abstract
only).

- Pre-specification is the condition. `morgan2012rerandomization`: "We only advocate rerandomization if the decision
  to rerandomize or not is based on a pre-specified criterion." (section 1).
- First-passing is the standard procedure. `morgan2012rerandomization`: "(3) Randomize the units to treatment groups.
  (4) Check the balance criterion; if the criterion is met, go to Step (5). Otherwise, return to Step (3)." (section
  2.1).
- The analysis must be made over accepted draws. `morgan2012rerandomization`: "(6) Analyze the results using a
  randomization test, keeping only simulated randomizations that satisfy the balance criterion specified in Step (2)."
  (section 2.1).
- Unbiasedness needs symmetry. `morgan2012rerandomization`: "if the treatment groups are of unequal size, tau-hat will
  not necessarily be an unbiased estimate after rerandomization" (section 2.3); "For unbiasedness, this rule needs to
  be symmetric regarding the treatment groups." (section 6).
- The acceptance rate has a floor. `morgan2012rerandomization`: "The chosen pa must leave enough acceptable
  randomizations to perform a randomization test." (section 2.2). `li2016constrained`: "the unadjusted permutation
  test carries the desired type I error rate as long as the candidate set size is not too small" (abstract).
  `ivers2012allocation`: "Over-constraint due to strict balancing requirements that result in very few eligible
  allocations may force certain clusters together. [...] This is not desirable since it means that the allocation is
  no longer truly random" (section "Covariate-constrained randomization").
- The form of the note's arithmetic. `li2018asymptoticrerandomization`: the estimator's distribution is "a linear
  combination of a Gaussian random variable and truncated Gaussian random variables" (abstract).
- `bruhn2009pursuit`: "pair-wise matching and stratification perform best and appear to dominate the rerandomization
  methods commonly used in practice" (abstract only).

Verdict: **supports pre-specification, the acceptance-rate trade-off and the form of the arithmetic; qualifies the
inference.**

- **"Taking the first passing seed is not a search, but it is a selection": supports** (corrected on commit: the note's
  own words restored).
- **The arithmetic holds.** Two passes recomputed it: 0.109, 0.195, 0.424, 0.798 and 1.271 at p = 0.95, 0.9, 0.75, 0.5
  and 0.25, and 1.867 for the lowest of 20. It is arithmetic under a normal approximation, as the note says.
- **Qualifies the conditional estimand.** The note is right that the estimand becomes conditional. The rerandomisation
  results on unbiasedness do not carry over: they need equal groups and a criterion symmetric in them, and the draw
  has a one-seventh side and a one-sided ceiling. So the amendment and the manuscript must not cite this literature
  for an accepted draw being unbiased. The note does not make that citation. "The shift can make a pass harder; it
  cannot produce one" rests on the sign of rho, which item 8 supports in direction and by analogy only.
- **More gates lower p; show the acceptance rate (M7): supports.** The sources add one check the note lacks: under
  over-constraint some units are always or never chosen. How often each target or group is held out across the
  accepted pseudo-draws is label-free and could be shown beside the acceptance rate.
- **M4: supports fixing the criterion first; M4's timing is stricter than the sources' and is unsourced.** The sources
  ask for the criterion before the randomisation, not before the covariate data exist. M4's "before the 9.151 graph is
  built" rests on the note's own argument about seeded draws. Nothing read speaks against it.
- **A consequence for the interval, by the pass's reasoning and stated by no source.** The group bootstrap resamples
  inside the one accepted draw. It describes that draw and says nothing about spread from draw to draw. The note's
  wording of the reading is the one that fits.
- `bruhn2009pursuit` favours closing a channel by construction over gating on it, which is the note's order. It is one
  abstract about field experiments, so the support is weak.

Not found: any treatment of an acceptance rule applied to a test-set draw as against a treatment allocation. The
transfer is by the pass's analogy.

#### Item 8. Selection on a property correlated with difficulty (section 4, M17)

Sources: `joeres2025datasail`, `bernett2024cracking`, `sogaard2021randomsplits` (a peer-reviewed conference paper),
`park2012flaws`, `kapoor2023leakage` (full text); `sheridan2013timesplit`, `sundar2020debiasing`,
`wallach2018memorization`, `martin2012rationalselection` (abstract only).

- Lower leakage is harder. `joeres2025datasail`: "smaller values of L(pi) are associated with larger drops in test
  performance in comparison to random splits [...] This indicates that minimizing L(pi) as implemented in DataSAIL
  indeed leads to harder splits" (Results, one-dimensional data).
- Such partitions remove training data. `bernett2024cracking`: "Notably, all training dataset sizes were approximately
  halved because of the partitioning strategy." (Results, partitioning tests). `sundar2020debiasing`: "debiasing
  reduces the information available to a model" (abstract only).
- A split can err either way. `sheridan2013timesplit`: time-split selection gives a value "more like that of true
  prospective prediction than the R(2) from random selection (too optimistic) or from our analog of leave-class-out
  selection (too pessimistic)" (abstract only).
- Much of this literature treats the random split as the biased one. `sogaard2021randomsplits`: "We show that random
  splits consistently over-estimate performance at test time." (section 1); "results on adversarial splits are more
  optimistic than on new samples in 4/7 cases" (section 3). `joeres2025datasail` presents the leakage-minimised split
  as the realistic one: the tool is "to enable realistic evaluation of machine learning models for biological data
  that are intended to be applied in out-of-distribution scenarios" (abstract).
- The population decides. `kapoor2023leakage`, L3.2: "Nonindependence between training and test samples constitutes
  leakage, unless the scientific claim is about a distribution that has the same dependence structure."
- The correlation the arithmetic assumes. `wallach2018memorization`: "the amount of AVE bias strongly correlates with
  the performance of ligand-based predictive methods" (abstract only). That statistic reads labels, so it is not the
  label-free kind 9.35 gates on. Both authors work at a company that sells virtual-screening models.

Verdict:

- **"Low-leakage draws hold more unseen mechanism, so they are harder": supports, in direction and by analogy**
  (corrected on commit: the note's own words restored). The size of rho on this graph is not known.
- **"Changes the question" and the rejection of M15 to M17: supports.** The partitions remove training information,
  which is the note's reason.
- **Qualifies "biases the confirmatory reading downward".** The direction is supported. "Bias" holds only against the
  registered question, a random item-25 draw of targets. A reader from this literature will ask "downward relative to
  what?". `kapoor2023leakage` L3.2 allows the note's position on one condition: the confirmatory claim is worded as a
  claim about held-out targets drawn at random from this graph, with the open channels named, and not as a claim about
  mechanisms unlike anything in training. The note says this in substance. The amendment should say it in the claim's
  own sentence.
- **Section 1's "only": contradicted, as under item 3.** For M2 the sentence can stand, since nothing leaves training
  on average. For M1 the forced clusters leave training, so the fall mixes the removed leak with lost training rows.
- **One priority the sources raise.** `sogaard2021randomsplits` and `park2012flaws` recommend a harder or
  class-separated reading beside the main one. M5's zero-exposure stratum is the nearest thing the design has. The
  sources support giving it prominence. They do not support replacing the draw.

#### Item 9. Similarity-stratified evaluation and thin strata (M5)

Sources: `park2012flaws`, `burke2015subgroup`, `bernett2024cracking` (full text); `sheridan2004similarity`,
`sheridan2012threedimensions`, `hanczar2010smallsampleroc` (abstract only).

- `park2012flaws`: "it is necessary to distinguish test pairs based on their component-level overlap when evaluating
  performance" (second paragraph).
- `sheridan2004similarity`: "The molecules with the highest similarity and/or the most neighbors are the
  best-predicted." (abstract only).
- `sheridan2012threedimensions`: "other parameters might be equally or more important than similarity" (abstract
  only).
- `burke2015subgroup`: "a subgroup analysis of a categorical variable will rarely have greater than 50% statistical
  power to detect a moderate subgroup effect, and more often is closer to 20%" (Rule of thumb 1); "Rarely should more
  than one to two primary categorical subgroup analyses be performed." (Rule of thumb 2); "testing a continuous
  variable [...] along its continuum will substantially improve statistical power" (Rule of thumb 3).
- `hanczar2010smallsampleroc`, on the ROC curve: "for small samples the root mean square differences of the estimated
  and true metrics are considerable" (abstract only).

Verdict: **supports M5**, including its restraints: descriptive, outside H1's family, one gradient per side and no
weight on a thin stratum. `sheridan2012threedimensions` supports the note's own caveat that a gradient is not
leakage-corrected. **One qualification of detail.** Cutting the exposure into thirds costs sensitivity, not error rate
(`burke2015subgroup`). A rank correlation between exposure and per-perturbation score, reported beside the strata,
would use the continuum. That is offered from the source and is not in the note. The pass also observed, from no
source, that cuts taken from each held-out set's own distribution make strata comparable within a draw and not across
pseudo-draws.

Not read: the precision of AUPRC on a small stratum (Boyd, Eng and Page 2013 was identified in Crossref and not read).

#### Item 10. A lookup baseline as a leakage control (M9)

Sources: `chatterjee2023improving`, `bernett2024cracking`, `zietz2024probability`, `vanlaarhoven2013predicting`,
`ahlmanneltze2025deep`, `schoenen2024impact` (full text); `laska1989testing`, `berger1982multiparameter`,
`chuangstein2007challenge`, `wallach2018memorization` (abstract only; Berger's abstract was rebuilt from OpenAlex's
index of it).

- A lookup can match a deep model under cross-validation. `chatterjee2023improving`: "the top-performing DeepPurpose
  architecture, Transformer-CNN, achieves AUROC of 0.86 (±0.005) and AUPRC of 0.64 (±0.009). At the same time, the
  network configuration model on the same data achieves an AUROC of 0.86 (±0.005) and AUPRC of 0.61 (±0.009)"
  (Results).
- Report against such baselines. `bernett2024cracking`: "baseline models directly leveraging sequence similarity and
  network topology show good performances at a fraction of the computational cost. Thus, we advocate that any
  improvements should be reported relative to baseline methods in the future" (abstract). `zietz2024probability`:
  "Researchers seeking to predict new or missing edges in biological networks should use our permutation approach to
  obtain a baseline for performance that may be nonspecific because of degree" (abstract). `ahlmanneltze2025deep`:
  "None outperformed the baselines" (abstract).
- The control is in the split, not in the comparison. `chatterjee2023improving`: "we must use inductive testing to
  evaluate the true performance of ML models" (Results).
- A further must-beat comparator keeps the level. `laska1989testing`: "The min test is defined to be the alpha-level
  procedure that rejects the null hypothesis that the identified treatment is not best when, for all i, Si rejects the
  one-sided hypothesis, at the alpha-level, that the identified treatment is not better than the ith treatment";
  "regardless of their covariance structure the min test is an optimal alpha-level test" (abstract only).
  `schoenen2024impact`: "no adjustment of significance levels is required due to the strict decision rule"
  (Background). The cost is power: `chuangstein2007challenge`, a "reduction in the statistical power at the study
  level" (abstract only).

Verdict:

- **Report the lookup beside the result (M9): supports.**
- **"Beating the lookup does not show that the margin is free of the leak": supported in direction, tested by no
  source read.** Chatterjee and Bernett both put the control in the split, which agrees with the note.
- **"A learned model can draw more from the same leak than a fixed pooling rule can": unsourced.** The note states it
  as fact. No source read measures it. One datum, not decisive: on the inductive test of `chatterjee2023improving`,
  "DeepPurpose has an AUROC of 0.61 (±0.074) and AUPRC of 0.43 (±0.071), comparable to the configuration model, for
  which we have AUROC of 0.50 and AUPRC of 0.30" (Results). It should be worded as a caution.
- **Keeping the lookup out of H1's best-of set: there is no level-based reason for it.** Adding a must-beat baseline
  does not raise the level. It lowers power. The note's two reasons are not contradicted, but the first (38(b) names
  six baselines and the owner confirmed it) is the one that carries the choice.
- **Not in the note.** The registered procedure is not literally the min test. It picks one best baseline per reading
  (`docs/preregistration.md` l.3669-3671) and its intersection-union test runs over readings (l.203-204). No source
  read analyses "pick the best baseline on the same rows, then test against it". The pass's own reasoning, unsourced,
  is that this can only favour the baselines.

#### Item 11. Paralogue sharing (M6's family channel)

Sources: `lal2020gene`, `chen2013human`, `barshir2018role`, `kuhn2013systematic` (full text); `vandriel2006text`,
`hutcheson2011serotonin` (abstract only).

- Related genes share phenotypes. `vandriel2006text`: phenotype similarities "are positively correlated with a number
  of measures of gene function, including relatedness at the level of protein sequence, protein motifs, functional
  annotation, and direct protein-protein interaction" (abstract only). `lal2020gene`: "disease-associated missense
  variants are enriched at paralog-conserved sites across all disease groups and inheritance models tested"
  (abstract).
- Paralogues also compensate. `chen2013human`: "functional compensation by duplication of genes masks the phenotypic
  effects of deleterious mutations" (abstract). `barshir2018role`: "paralogs of causal genes are down-regulated
  relative to the disease-causing gene preferentially in the respective disease-manifesting tissue" (author summary).
- Drugs bind across a family. `kuhn2013systematic`: "it has been shown that drugs will generally bind most members of
  protein families (Kuhn et al, 2008; Hopkins, 2008), albeit with varying potency" (Materials and methods).
- Some adverse effects belong to one subtype. `kuhn2013systematic`: "the triptans with the lowest incidence of
  hyperesthesia (sumatriptan and naratriptan) have the lowest relative affinity for HTR7 versus the therapeutic
  target" (Results). `hutcheson2011serotonin`: "the 5-HT(2B) receptor as the likely molecular target leading to heart
  valve tissue fibrosis" (abstract only).

Verdict: **supports the family channel, with two qualifications.** A paralogue can compensate instead of sharing the
phenotype, and an adverse effect can be specific to one subtype. So a family key over-states sharing in both cases. No
source gives a rate at which paralogues or sibling subtypes share a symptom. Item 1 adds a reason for the channel:
once M1 closes channel 2, similarity to trained targets is what a model can still use for a held-out target.

#### Item 12. Disease entries of 20 or more genes (M10, M13)

Sources: `lucano2026orphanet` (Orphanet's own team), `kohler2021human`, `kulmanov2020deeppheno`, `jiang2016expanded`
(full text); `orphadata2025productdescription`, `hpo2026genestophenotypedoc` (provider documents, full text).

- Orphanet's levels. `lucano2026orphanet`: "The Orphanet classification system is composed of the 3 above-mentioned
  classification levels, namely group of disorders, disorder, and subtype of disorder" (section "Classification Levels
  and Typology"). `orphadata2025productdescription`, Table 2: a group of disorders is a "Collection of clinical
  entities sharing a set of common features"; a disorder is a "Clinical entity characterised by a set of homogeneous
  phenotypic abnormalities and evolution allowing a definitive clinical diagnosis".
- A disorder is defined clinically, so it can hold many genes. `kohler2021human`: Orphanet "defines diseases primarily
  based on clinical criteria" (Introduction). `lucano2026orphanet`: OMIM is "frequently splitting a single clinically
  defined disease into multiple molecular entries" (Discussion).
- Each gene row carries the disease it came through. `hpo2026genestophenotypedoc` (read 28 November 2026): OMIM-based
  and Orphanet-based rows "are shown separately".
- Counts on the raw provider files, by the pass. These are not a measurement on a graph and no held-out label was
  read. `data/raw/orphadata/en_product6.xml` (Orphanet release 2026-06-23, fetched 23 November 2026): 4,245
  gene-bearing entries are 3,417 disorders, 825 subtypes of disorder and 3 groups of disorders. All 30 entries with 20
  or more gene associations are disorders or subtypes, for example ORPHA:791 Retinitis pigmentosa (97) and ORPHA:154
  Familial isolated dilated cardiomyopathy (55). `data/raw/hpo/genes_to_phenotype.txt` (HPO 2026-09-02, fetched 23
  November 2026): the 54 genes under ORPHA:154 carry one identical set of 13 terms, the 54 under ORPHA:442835 one set
  of 48 and the 97 under ORPHA:791 one set of 31. The preregistration's 49 and 45 are October counts after the
  pipeline's filters; they are history and a different count.
- Nearby evidence on inflation. `kulmanov2020deeppheno`: the naive predictor of the most frequent terms "achieves an F
  max of 0.378 which is close to our results and higher than the state-of-the-art methods in the CAFA2 challenge"
  (Results).

Verdict: **the mechanism is supported; the description is contradicted.** The preregistration's mechanism (l.581-587:
every listed gene gets the same annotations) is correct. But M13 and item 12 call these "group-level" or
"group-of-disorders" entries, and Orphanet classes them as disorders and subtypes. So M13's proposal to "drop
group-level entries' annotations as labels everywhere" would, read by Orphanet's classification, remove almost
nothing: 3 gene-bearing entries, none of them large. The large entries are single clinical disorders with many causal
genes. No study was found that measures how much shared disease-level annotation inflates held-out gene-phenotype
scores (one Europe PMC search of 20 hits and the PubMed connector). `gillis2012guilt` and `ref38_gillis2011` were not
re-read against this item.

#### Item 13. Class labelling (M10)

Sources: `cfr2017title21sec20157`, `fda2011warningsguidance`, `fda2006adversereactionsguidance`, `fda2013plrguidance`,
`ec2009smpcguideline`, `mhlw2017packageinsertinstructions`, `mhra2025modifiedreleaseopioids` (regulator documents,
full text); `panagiotou2011different` (abstract only).

- FDA. `cfr2017title21sec20157` (govinfo edition revised 1 April 2017), (c)(7)(i), Adverse Reactions: "This section
  must list the adverse reactions that occur with the drug and with drugs in the same pharmacologically active and
  chemically related class, if applicable." (c)(6)(i), Warnings and Precautions, covers hazards "expected for the
  pharmacological class". `fda2011warningsguidance`, IV.A: a class contraindication in pregnancy "would usually be in
  a boxed warning for all drugs in that class, even those in which the adverse reaction has not been observed".
  `fda2013plrguidance`, section F "Class Labeling": identical statements across a class appear "even though they are
  not mandated by regulation", and "FDA will determine the appropriate content and location of a class labeling
  statement".
- EU. `ec2009smpcguideline`, section 4.8 c: "adverse reactions with very low frequency or with delayed onset of
  symptoms which may not have been observed in relation to the product, but which are considered to be related to the
  same therapeutic, chemical or pharmacological class. The fact that this is a class attribution should be mentioned."
  Elsewhere the wording "Like other medicines of the same class" is not used "except when it is a class warning
  recommended by a competent authority" (principles).
- Japan. `mhlw2017packageinsertinstructions` (English reference translations; the Japanese original was not read),
  section 11 (3)[4]: "Clinically significant adverse reactions known to occur with similar drugs shall be included
  only when the same precautions are found to be necessary"; Points to Consider 11 (4): they "shall be presented in
  the same manner as those that are known for the concerned drug without mentioning 'similar drugs.'"
- UK. No rule was found. One example was read: `mhra2025modifiedreleaseopioids`, "warnings for PPOU and OIVI should be
  added to the product information for all modified release opioids", in section 4.4.
- Warnings differ within a class. `panagiotou2011different`: "Differences were identified in 9 of the 20 classes
  corresponding to 15 BBWs that were not present in all drugs of the same class." (abstract only).

Verdict: **qualified, and in part contradicted.** Read as a premise that class text sits only in Boxed Warning and
Warnings and Precautions, item 13 is contradicted: the FDA, EU and Japanese rules all put class-attributed reactions
in the adverse reactions section too, and Japan presents them unmarked. Where class text concentrates is unmeasured:
no study was found that counts it by label section. Two consequences. A filter on label section or on class wording
would not remove class text, so a key from outside the label (the ATC class, as M10 proposes) is the better
instrument. And that key over-states sharing where warnings differ within a class. `docs/experiment_design.md` l.91
("label events are dominated by class-wide boxed warnings rather than mechanism") is qualified in general by
`panagiotou2011different`; antidepressants and suicidality were not examined specifically.

### B. Method by method

| method | items | what the literature says of the note |
|---|---|---|
| M1 | 1, 2, 3, 4 | **Supports** the closure, the sign-blind form and holding out over purging, by analogy. **Qualifies**: the gene-side claim must be worded for a side that is part forced and part random; forcing removes randomness that is not yet counted; the bootstrap unit is the whole block a held-out target brings in; few units make the interval too narrow. **Contradicts** "falls only by what the removed leak was worth" |
| M2 | 4, 5 | **Supports** the diagnosis and the remedy. **Qualifies** "becomes one seventh of the genes": on average and within a tolerance, by whole group and not equal by gene |
| M3 | 6 | **Supports**, including the stated cost. The sizes in the sources do not carry over |
| M4 | 7 | **Supports** fixing the criterion first. The timing "before the 9.151 graph is built" (corrected on commit) is stricter than the sources' and is unsourced, not contradicted |
| M5 | 8, 9 | **Supports**, with its restraints. **Qualifies** the thirds (sensitivity); the sources favour prominence for the zero-exposure stratum |
| M6 | 1, 11 | **Supports** a family channel, and item 1 adds a reason for it. **Qualifies**: paralogues also compensate and some adverse effects are specific to one subtype. No rate of sharing is sourced |
| M7 | 7 | **Supports** showing the acceptance rate and warns against a small acceptable set. Adds a label-free check of how often each unit is held out across accepted pseudo-draws |
| M8 | 2, 3 | Physiology gives no reason to treat the mirror differently. Its purge form is common practice elsewhere. The note's case against it is cost, not literature |
| M9 | 10 | **Supports** the comparator. "A learned model can draw more from the same leak" is unsourced. No level-based reason keeps the lookup out of H1 |
| M10 | 12, 13 | **Contradicts** "group-level entries": the large entries are disorders and subtypes. **Contradicts** the premise that class text sits only in two label sections. **Supports** an ATC key over a label-section filter, with the caveat that warnings differ within a class |

### C. The recorded numbers, rechecked (all history)

The recheck compared every number the note reads towards a choice with the record it names, at `9a16108` for the
records and `91bc9b8` for the note's line references. **No number is wrong.** Of the 21 readings checked, 13 hold as
stated and 8 hold with a qualification of wording or provenance; one cited path is stale. Since `91bc9b8` the split
module has changed: wave 5 built M1 and M2 as options that are off by default (`gene_side_rule`,
`forced_gene_side_ids` in `target_held_out_split.py`), so the note's line numbers describe `91bc9b8` and not the
current code.

Holds as stated:

- The 9.35b record: 170 held-out genes in all 20 pseudo-draws; a gene-stratum macro advantage over degree_popularity
  of -0.041607339229220996 in all 20; 170 of 1,414 is 12.0 percent (`docs/generated/leakage_only_adversary.json`,
  `c736675`, 14 October 2026; `graph_full_neuronal_split_binders_drugs_v4_enzymes`, `evidence_full_v4`,
  `better_v2_full_v4`).
- 69 of 73 drugs; 0.28 (67 of 242) against 0.17 (`docs/generated/drug_target_leakage.md`, `b887ce7`, 7 October 2026;
  `evidence_full_v2`, `better_v1_full_v2`, `graph_full_neuronal`; 5 folds, seed 0).
- 6.1 of 192 targets held per draw, so 96.8 percent of targets train (prereg l.1887-1889, 13 October 2026; 222 drugs,
  192 targets).
- 1,184 of 1,414 genes, 83.7 percent, in one block at k=2 and 98.2 percent at k=3 (row 9.36, `5366bdc`, 14 October
  2026, v4_enzymes).
- The 8 October 2026 validation-fold amendment, the 9 October 2026 grouping, section 4's arithmetic and the code and
  prose line references at `91bc9b8`.

Holds with a qualification:

- **"12.0 percent ... because the fold sizes count drugs."** True for the grouping the record used. Under
  `disease_cluster` on v0.4 the same rule gives 15.6 to 16.1 percent of genes, above one seventh (part D).
- **66 of 418.** The record's row is positives shared with a target gene "in another fold". That is how the note uses
  it.
- **Family recovery 0.90 to 0.97 against 0.09.** The path `docs/family_in_graph.md` no longer exists; the file is
  `docs/generated/family_in_graph.md` since 20 November 2026 (`12f4923`), and `docs/generated/leakage_group_rules.md`
  l.60 still cites the old path. The 0.90 is from the 64-column protein descriptor block, not from graph structure;
  structure alone is 0.91 and Reactome membership 0.97 (scored on 73 of the 104). It is leave-one-out over 104
  mechanism targets, not a draw. The permuted floor reaches 0.16. The family is GtoPdb's, not a paralogue table. The
  record calls the figure "an upper bound on the confound, not an estimate of its effect on a score"
  (`graph_full_neuronal`, GtoPdb 2026; `6f41e7b`, 9 October 2026).
- **"The largest gene group held 12 percent".** That is under `disease_cluster_and_targets`, the grouping M1 and M2
  propose to leave. No record gives it under `disease_cluster` on that table (13 October 2026; 1,414 genes).
- **"25c was about 7 drugs per draw".** Not a recorded number. It is derived from the 9.35b record (32.75 less 25.35
  is 7.4). Per draw it runs from 1 to 20, the median is 6 and it is 3 or fewer in 7 of 20 draws. "Thin strata"
  understates it.
- **"515 of about 1,290".** 515 and 606 hold (`docs/label_source_review.md` l.390-391; `649c692`, 10 October 2026;
  `graph_full_neuronal_split_binders`). "About 1,290" is derived and is not in the record. The held-out set there was
  `lockbox_v2` with 29 added drugs, 21.3 percent of the table, and not an item-25 draw.
- **83.7 percent** (a remark; the recheck counts the number as holding). The block is a transitive component of
  sharing. It bears on community and grouped splits (M16, M17). It is not a count of the training genes a buffer (M15)
  removes; no record holds that count.
- **Spearman -0.62.** It is a correlation over labelled pairs between first-record year and record count (prereg
  l.3518-3520; release v0.4, 23 November 2026). "Membership follows research volume" is the note's inference from it.
- **Question 1, "registered zero genes pulled in".** The registered text is "a gene is drawn into it only when its own
  node is a held-out target" (prereg l.1878-1880). That is not literally zero.

**What the 9.35b record implies that the note left unchecked.** The 20 gene sets were almost certainly one set, the
gene members of the single largest group. The macro value is identical to 17 digits while the drug side changes from
22 to 39 drugs. The adversary is flat on the gene stratum. And 12 percent of 1,414 is 170, the size item 25 records
for the largest group. This is an inference, not a membership check: the 14 October tables are not on disk, and the
record does not state its grouping (the script's default at `c736675` was `disease_cluster_and_targets`). It makes the
note's two consequences in section 2 stronger for that grouping. The record's standard errors are from a bootstrap
over perturbations; a group bootstrap would have had one gene-side unit.

### D. The v0.4 diagnostics (history)

**Release v0.4, built 6 October 2026, measured 28 November 2026; `graph_full`, a merged graph with no gene/protein
split; 1,417 perturbations (142 drugs, 1,275 genes); seeds 0 to 19; label-free. It is not the draw's graph and is not
evidence about it.** The source is the session's wave 5 diagnostics, copied with their SHA-256 into
`draw_records_recheck/pages/`. The recheck recomputed every table cell from the JSON and all match.

| reading on v0.4 (history) | `disease_cluster_and_targets` | `disease_cluster` |
|---|---|---|
| largest gene-side group | cluster:ABCA3, 157 genes, 12.3% | cluster:ABCA3, 131 genes, 10.3% |
| fold 0: largest group wholly held out | 20 of 20 seeds | 20 of 20 seeds |
| fold 0: gene share | 12.3 to 12.5% | 15.6 to 16.1% |
| fold 0: groups on the gene side | 1 to 3 | 69 to 75 |
| fold 0: Jaccard of the gene side between seeds | mean 0.995 | mean 0.52 |
| M2: gene share | 9.2 to 17.8%, mean 14.4% | 12.1 to 16.9%, mean 14.5% |
| M2: groups on the gene side | 46 to 169, mean 134 | 52 to 164, mean 134 |
| M2: Jaccard between seeds | mean 0.082 | mean 0.083 |
| M1 with M2: largest cluster wholly held out | 16 of 20 (forced in all 16) | 9 of 20 (forced in 8) |
| M1 with M2: forced groups pass one seventh | 0 of 20 | 0 of 20 |
| M1 with M2: groups straddling | 1 to 4 | 0 in all 20 |
| M1 with M2: Jaccard between seeds | mean 0.488 | mean 0.147 |

What this history shows about the note:

- **"The largest group is in the lockbox under every seed": supported**, 20 of 20 under both groupings.
- **"Channel 13 is close to total on the gene side" and about one gene-side unit: supported in full only for the
  registered grouping** (corrected on commit: "about one unit" was quoted, and the note reads "many gene-side units
  instead of about one"). Under `disease_cluster` the fixed block is about half the side.
- **M2: supported.** A Jaccard of 0.08 is what independent one-seventh samples give. **Qualified per seed**: the share
  ran from 9.2 to 17.8 percent, because a large group below one seventh cuts the prefix short or overshoots. The
  note's two edge cases do not cover this one. A large group's chance of being held out is then below one seventh by
  the rule. Twenty seeds cannot show it (2 of 20 observed; 2 or fewer has probability 0.44 at one seventh).
- **M1: "under `disease_cluster` nothing straddles" is supported, and forced clusters never passed one seventh** (the
  largest forced set was 11.1 percent).
- **M1 undoes part of what M2 buys.** Under `disease_cluster`, M1 forces the largest cluster back whole in 8 of 20
  seeds. There it is about 72 percent of the gene side, the side has as few as 13 groups and the Jaccard rises from
  0.08 to 0.15. Under `disease_cluster_and_targets` it is forced in 16 of 20. So with M1 on, channel 13 on the gene
  side is reduced, not closed, and the side has "many gene-side units" (corrected on commit: the note's words) only in
  the seeds where the large cluster is not forced. This qualifies sections 1 and 4 of the note.
- **A merged graph says nothing about the size of channel 2 on a split graph.** The only size on record for it is the
  7 October 2026 figure above.
- **Channel 14.** The block fold 0 always holds out on v0.4 is named `cluster:ABCA3`. The preregistration gives that
  name to the 232-perturbation group that the October draw kept in development for its size and that was development
  fold 0's test set where the pilots ran (prereg l.158-159, 418-419, 622; l.418-419 corrected on commit, the pass gave
  417-418). A shared name is not a membership
  comparison (157 gene members on v0.4 against 169 genes of the 232 on 8 October 2026), so the comparison stays owed
  on the draw's graph. The October rule for a group that large is a registered precedent the note does not mention;
  item 25 replaced that draw and did not carry the rule.

### E. What changes if the literature and the recheck are right

None of the note's four recommendations (M1 to M4) is overturned, and none of its rejections. These are the changes to
its wording, its owed counts and its questions.

Wording of the note:

1. **Section 1, "the reading falls only by what the removed leak was worth".** Drop "only" (corrected on commit: the
   pass named section 4 too, but section 4 reads "The reading falls by what the leak was worth, which is credit taken
   away, not a harder draw chosen", with no "only"). For M1 the fall is the removed leak plus the cost of the rows moved
   out of training, and the split does not separate the two. "Not a harder draw selected" stands.
2. **Section 4, "biases the confirmatory reading downward".** Give the reference point: downward against the
   registered question, a random item-25 draw. The amendment words the confirmatory claim as one about held-out
   targets drawn at random from this graph, with the open channels named.
3. **Section 4, M1's shift "is disclosed".** Disclosure is not enough by `kapoor2023leakage`. The claim on the gene
   side is worded for a side that is part forced and part random, or the two parts are read separately.
4. **Sections 1 and 4, M1 with M2.** State the interaction: on v0.4 (history) M1 brings the largest cluster back in 8
   of 20 seeds under `disease_cluster`.
5. **Section 2.** Name the grouping beside "channel 13 is close to total" and beside "12.0 percent". Say that the
   9.35b gene sets were, by inference, one set.
6. **M2.** "One seventh on average and within a stated tolerance; by whole group in a seeded order, not equal by
   gene." Add the third edge case, a large group below one seventh.
7. **M5.** "About 7" is derived, with median 6 and 3 or fewer in 7 of 20 draws.
8. **M6.** Correct the path to `docs/generated/family_in_graph.md`. The 0.90 is the protein descriptor block, the
   figure is an upper bound from leave-one-out and the family is GtoPdb's. A paralogue source would be a different
   table.
9. **M9.** Word "a learned model can draw more from the same leak" as a caution. Say that the lookup stays out of H1's
   set because 38(b) names six baselines, not because adding it would change the level.
10. **M13 and item 12.** Replace "group-level entries" with "disorders and subtypes with 20 or more genes". The "more
    physiological version" as written would remove almost nothing.
11. **M10 and item 13.** Class text is not confined to two label sections. An ATC key is the instrument, and it
    over-states sharing where warnings differ within a class.
12. **M15.** "About 1,290" is derived, and 83.7 percent bears on community splits, not directly on a buffer.
13. **Question 1.** Quote the registered sentence in place of "zero genes".
14. **The rerandomisation literature is not cited for an accepted draw being unbiased**, in the amendment or the
    manuscript.

Counts owed on the draw's graph, added to section 5's list (all label-free):

- the share of the gene side that M1 forces, and the number of gene-side units still free after forcing;
- how often M1 forces the largest cluster, over many seeds;
- under M2, the spread of the gene share and the largest group's inclusion rate, over many seeds;
- the number of independent bootstrap units on each side;
- across accepted pseudo-draws, how often each target or group is held out, shown beside the acceptance rate;
- whether the largest group under `disease_cluster` descends from October's `cluster:ABCA3`.

Questions for the owner:

- **Question 3** can be settled as a tolerance written before the draw. The sources do not choose between stopping at
  the forced set and refusing the seed.
- **Question 4** gains a part: is the unit the whole block a held-out target brings in (its drugs, its gene's cluster
  and what a second held-out target joins to them)? And what happens if few units remain on a side? Whether the
  registered group already joins drugs that share a held-out target is a code check owed first.
- **Question 6** gains two parts: the tolerance, and the rule for a large group below one seventh.
- **Question 9**: the sources support the same unit in the pseudo-draws and in the test. A ceiling calibrated on the
  perturbation bootstrap is tighter than one on the group bootstrap.
- **Question 14** gains two options: a rank correlation along the exposure beside the strata, and prominence for the
  zero-exposure stratum.
- **Question 15** can be asked knowing that adding the lookup to H1's must-beat set would keep the level and cost
  power. The registered "best baseline, then test" procedure is not the min test, and no source read analyses it.
- **Question 16** needs rewording. The entries of 20 or more genes are single clinical disorders with many causal
  genes, such as retinitis pigmentosa, not groups of disorders. So the label question is whether a gene keeps the
  annotations of a genetically heterogeneous disorder, not whether group entries are dropped.
- **New question.** If the largest cluster holds a druggable gene, M1 forces it into the held-out side in a large
  share of draws (8 of 20 on v0.4 under `disease_cluster`, history). Should a cluster that large be treated by a rule
  of its own? The October draw kept it in development for its size (prereg l.158-159). This also touches channel 14,
  since that cluster was the pilots' test set. It is for the owner to decide, on the counts from the draw's graph.
- **New question.** Should the forced part and the random part of the gene side be read separately, as item 1's
  sources suggest?

### F. What stayed unsourced, and why

- **One mechanism entering as two kinds of perturbation (M1).** No source found; the general tool says it cannot link
  entity types. One search only.
- **Side-effect overlap by sign, and by timing.** No source measures either. Both systematic studies lacked direction
  annotations.
- **Forced inclusion** (units taken with certainty) in sampling theory, and **the inclusion probabilities of a
  shuffle-and-cut rule**. The survey-sampling literature was not searched. The second rests on the pass's synthetic
  illustration.
- **A cluster bootstrap for AUPRC, and AUPRC's precision on a small stratum.** Not found; Boyd, Eng and Page 2013 was
  identified and not read.
- **An acceptance rule applied to a test-set draw.** The rerandomisation literature is about treatment allocations.
  The transfer is by analogy.
- **M4's timing** (before the graph exists). The sources ask only for the criterion before the randomisation.
- **The sign and size of rho on this graph.** Supported in direction by analogy only.
- **Whether a learned model extracts more from a leak than a fixed lookup (M9).** No source measures it.
- **The registered "pick the best baseline, then test against it" procedure.** No source read analyses it.
- **A rate at which paralogues or sibling receptor subtypes share a symptom (M6).** None found.
- **How much shared disease-level annotation inflates held-out gene-phenotype scores (M13).** No study found.
- **Where class text sits across label sections (M10).** No study counts it. A count on the project's own label source
  would be a measurement, not literature.
- **An MHRA rule on class labelling, the Japanese original of the MHLW notifications and the current text of 21 CFR
  201.57.** Not found or not read; the eCFR address is disallowed by its robots file.
- **Item 14.** Not read, as the note makes it conditional on the owner.
- **Abstract only, the full text closed or not served:** `moulton2004constrained`, `knight2007chemicalgenetics`,
  `carss2023safety`, `bouwmeester2013clustered`, `roberts2017crossvalidation`, `ambroise2002selectionbias`,
  `bruhn2009pursuit`, `sheridan2004similarity`, `sheridan2012threedimensions`, `sheridan2013timesplit`,
  `sundar2020debiasing`, `wallach2018memorization`, `martin2012rationalselection`, `hanczar2010smallsampleroc`,
  `laska1989testing`, `berger1982multiparameter`, `chuangstein2007challenge`, `vandriel2006text`,
  `hutcheson2011serotonin`, `panagiotou2011different`. `li2018asymptoticrerandomization` is held as the abstract and
  the authors' arXiv version.
- **On the draw's graph.** Nothing was measured there; 9.151 is not built.

### G. Refusals, and text addressed to an AI assistant

Refusals were respected and not worked around: onlinelibrary.wiley.com (HTTP 403, Roberts et al. 2017; the abstract
was read in the Crossref record), pnas.org (HTTP 403, Li, Ding and Rubin 2018), projecteuclid.org (a check that the
visitor is human, Berger and Hsu 1996; `schoenen2024impact` was used in its place), www.orpha.net (a check that the
visitor is human, two procedural documents; Orphadata's product description and `lucano2026orphanet` were used),
www.ecfr.gov (its robots file) and dblp.org (HTTP 202 to one search). Europe PMC's full-text service answered HTTP 500
or timed out for several articles; those are failures, not refusals, and each was read by a second route or is held as
an abstract. No permission request was made or withdrawn.

Every result of the PubMed connector carries a notice headed "Important Legal Requirement", addressed to the tool's
user, that asks for attribution to PubMed and for each article's DOI. It is the tool provider's notice and was not
treated as an instruction; PMIDs and DOIs are in the bibliography entries because the repository's convention asks for
them. No other text addressed to an AI assistant was found.
