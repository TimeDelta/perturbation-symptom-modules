import sys
path=sys.argv[1]
t=open(path,encoding='utf-8').read()
E=[]
def e(old,new): E.append((old,new))

# ---- header (findings 7, 6) ----
e("""Fable 5.2 (`claude-fable-5-2`) throughout; no fallback notice was seen. Progress log: `D_cyclase.progress.md` beside
this file. Bibliography drafts: `D_cyclase.bib`. Pages and excerpts saved by this pass: `D_cyclase_pages/`.""",
"""Fable 5.2 (`claude-fable-5-2`) throughout; no fallback notice was seen. Progress log: `D_cyclase.progress.md` beside
this file. Bibliography drafts: `D_cyclase.bib`. Pages and excerpts saved by this pass: `D_cyclase_pages/`.

**Corrected after verification round 1** (8 December 2026, about 17:55 to 18:30 UTC, on Fable 5.2). Every correction is
listed, with the finding it answers, in the last section, "Corrections after verification round 1". The text as it
stood before is `D_cyclase.before_fix_round1.md`; the fix round's log is `D_cyclase.fix_round1.progress.md` and its
saved pages are in `D_fix1_pages/`.""")
e("""- row 9.97 of `docs/open_decisions.md` on `origin/main` at `df43906c`, whole, and the passages of rows 9.99 and 9.109
  that apply the ruling of 2 November 2026;""",
"""- row 9.97 of `docs/open_decisions.md` on `origin/main`, whole: first at `df43906c`, and again in the fix round at
  `a317d31f` (four commits later: `e3eec057`, `fa57b29a`, `cb96c447`, `a317d31f`). Every fragment of the row quoted
  here was found again in the row as it stands at `a317d31f`. What changed in the row: its status now records the
  owner's answer to No. 2, "the cyclase record's questions, which a Fable pass answers first, its answers coming back
  to the owner, among them whether the v5 rebuild waits for them (the owner, 8 December 2026: "have Fable answer the
  cyclase questions"; "Back to me first")". Also the passages of rows 9.99 and 9.109 that apply the ruling of
  2 November 2026;""")
e("""- **Jiang et al. 2013 in full** (PMC3583495): the PubMed connector again answered "PMC sent no full text for
  PMC3583495"; Europe PMC's full-text service answered HTTP 500 at 16:52 UTC and timed out at 16:56 and 17:09 UTC on
  8 December 2026. Transient, not a refusal; to be requested again.""",
"""- **Jiang et al. 2013 in full** (PMC3583495). Two routes, which fail for different reasons. The PubMed connector's
  full-text tool answered "PMC sent no full text for PMC3583495 ... Some publishers do not let PMC give out their full
  text as XML", the same answer in every round today (again in the fix round); the tool gives a restriction by the
  publisher as the cause, so repeating that request is unlikely to open the paper. Europe PMC's full-text service
  answered HTTP 500 at 16:52 UTC and timed out at 16:56, 17:09 and 17:57 UTC on 8 December 2026; that failure is
  transient, not a refusal, and that request is to be made again. The likelier route is the owner opening the article
  (No. 62, part 6).""")
e("""- Tang and Gilman 1991, Sunahara et al. 1996 (the owner's PDF is not on this disk) and the three copies of Nos. 178
  to 180 were not read; the last section says what would change if they were.""",
"""- Tang and Gilman 1991, Sunahara et al. 1996 (the owner's PDF is not on this disk) and the three copies of Nos. 178
  to 180 were not read; the section on Nos. 178 to 180 says what would change if they were.
- **A search that is still owed (No. 59):** a full-text search for a later paper that describes how the 1991 test of
  type III was done. Europe PMC's search answered once in the fix round and found one candidate whose text no
  permitted route served; No. 59 gives the detail.""")

# ---- No. 2 (finding 11) ----
e("""the rebuild starts wait for the next build.** With one rider that costs the rebuild nothing: any of Nos. 58, 60, 61
and 64 that the owner confirms before the cyclase branch of 9.97 lands goes in with that branch, since each is a
constant in a table and the branch is already owed to the batched rebuild. Nos. 59 and 62 cannot be settled today
(each waits on a paper that could not be read) and take the next build in any case.""",
"""the rebuild starts wait for the next build.** With one rider: any of Nos. 58, 60, 61 and 64 that the owner confirms
before the cyclase branch of 9.97 lands may go in with that branch, which is already owed to the batched rebuild,
**where the branch can take it without new code; that is an engineering point this pass did not establish and
whoever lands the branch confirms** (part 3 says what was seen). Nos. 59 and 62 cannot be settled today (each waits
on a paper that could not be read) and take the next build in any case.""")
e("""Row 9.97's status column on `origin/main` already places the ruled changes with the batched rebuild: "The edge changes
and the evidence family wait for the batched rebuild". The rider above only extends that to whatever the owner
confirms in time.""",
"""Row 9.97's status column on `origin/main` already places the ruled changes with the batched rebuild: "The edge changes
and the evidence family wait for the batched rebuild". The rider above only extends that to whatever the owner
confirms in time.

**What the rider costs is not established (corrected in the fix round).** The first version of this answer said each
confirmed change "is a constant in a table" and that the rider "costs the rebuild nothing". What was seen on the
branch (`worktree-agent-ad1bb3625b6b60fc4`, `d15faa79`), without running anything:

- A status or a source on an existing edge (GNB5 into ADCY5 under No. 58, GNB5 into ADCY1 under No. 64) is a row of
  `configs/g_protein_cyclase_edge_evidence.csv`. That much is a table.
- `G_BETA_GAMMA_STIMULATION_RULED_EDGES` (`mechanistic_pathway_learning/graph/build_physiology_graph.py`) re-signs
  edges the source already holds; it holds one entry and adds no edge.
- The five edges the source lacks (two into ADCY8, two into ADCY4, RGS9 into ADCY5) need a route that adds an edge.
  The branch has a table of curated edges (`docs/curated_dead_end_mechanisms.csv`, read by
  `mechanistic_pathway_learning/graph/curated_mechanisms.py`, written for decision 9.68) whose relations include
  `inhibits` between genes and do not include the conditional stimulation. Whether the `inhibits` edges may go in
  through it, and how a conditional-stimulation edge into ADCY4 would be added, were not checked.

So the rider may cost new code for the new edges, most plainly for ADCY4. If it does, those edges wait for the next
build and the recommendation is unchanged: the rebuild does not wait.""")
e("""change or a removal of an existing edge): then that one edge should be in before the rebuild, and it can be, since
it is a one-line change on the 9.97 branch.""",
"""change or a removal of an existing edge): then that one edge should be in before the rebuild. A change of relation
under (ii) would be one more entry in the branch's table of re-signed edges; how a removal under (iv) is made on the
branch was not checked.""")
e("""Only the timing itself: confirm that v5 does not wait, or say that it does. If it does not wait, whether the rider is
wanted (confirmed cyclase rulings ride with the 9.97 branch) or every edge of this record waits for the next build.""",
"""Only the timing itself: confirm that v5 does not wait, or say that it does. If it does not wait, whether the rider is
wanted (confirmed cyclase rulings ride with the 9.97 branch where the branch can take them) or every edge of this
record waits for the next build.""")

# ---- No. 58 (finding 2) ----
e("""  three papers that test nothing on the complex and AC5. Posner et al. 1999 did not test RGS9. Dessauer et al. 2017
  shares an author with Xie et al. 2012. So both edges would say "rests on one source", and the sources tried are
  these.""",
"""  three papers that test nothing on the complex and AC5. Dessauer et al. 2017 shares an author with Xie et al. 2012.
  So both edges would say "rests on one source", and the sources tried are these.
- **A second laboratory tested two of G beta 5's other complexes on type V and found nothing, and on one of them it
  disagrees with Xie et al. 2012. This belongs beside the row.** Posner, Gilman and Harris 1999 (PMID 10521509, doi
  10.1074/jbc.274.43.31087; abstract only, re-read in the fix round through the PubMed connector; complexes purified
  from Sf9 cells, the assay system not in the abstract): "Neither RGS6/beta5 nor RGS7/beta5 altered the activity of
  adenylyl cyclases types I, II, or V". It did not test RGS9. (Licence: Crossref's licence field for the DOI is
  `http://creativecommons.org/licenses/by/4.0/`, content version "vor", from 3 October 2020, saved
  `D_fix1_pages/aede158226a67ec8.txt`; Crossref's record only; PubMed's copyright tool has no statement. Abstract
  sentence only.) Xie et al. 2012 on the striatal enzyme: "RGS6/Gβ5 had a weaker inhibitory effect and RGS7/Gβ5
  showed no significant regulation (Fig. 1E)". So the two laboratories agree that RGS7/Gβ5 does nothing to type V and
  disagree on RGS6/Gβ5 (Posner: no effect; Xie: a weaker inhibition), as the record's 1.5, point 4, notes. What it
  means for this question: the inhibition is not a property of G beta 5 in whatever complex it sits; it is shown for
  RGS9-2/Gβ5 by one laboratory, disputed for RGS6/Gβ5, and absent for RGS7/Gβ5 by two. That **weakens (iii)**, where
  GNB5 alone carries the edge and so stands for every G beta 5 complex, and it speaks for the part of (v) that names
  RGS9. It does not remove the GNB5 edge: G beta 5 is needed for RGS9-2 to exist at all (the "obligate" sentence
  above), so losing GNB5 loses the inhibitor, which is what the knockout shows.""")
e("""  load ("Striatums of RGS9 knockout mice of mice undergoing acute withdrawal from chronic morphine administration had
  higher cAMP concentrations"). So GNB5 is the better single carrier, which is why (iii) is sound as far as it goes.""",
"""  load ("Striatums of RGS9 knockout mice of mice undergoing acute withdrawal from chronic morphine administration had
  higher cAMP concentrations"). So on the knockouts GNB5 is the better single carrier. On the purified tests it is
  not (the bullet above): they tie the action to RGS9-2 and not to G beta 5 as such. The two kinds of evidence pull
  opposite ways on which gene should carry the edge if only one does, which is a reason for (v), where both do, and
  the first version of this answer overstated the case for (iii) by giving the knockout side only.""")
e("""**High** on the sign and on rejecting (i), (ii) and (iv). **Moderate** on (v) over (iii): it is a choice about how a
complex is carried, on one laboratory's paper. A second laboratory's test of RGS9-2 on AC5, in either direction, would
settle it.""",
"""**High** on the sign and on rejecting (i), (ii) and (iv). **Moderate** on (v) over (iii): it is a choice about how a
complex is carried, on one laboratory's paper, with a second laboratory's negative for two sibling complexes beside
it (Posner et al. 1999), which under either option goes on the GNB5 row's status. A second laboratory's test of
RGS9-2 on AC5, in either direction, would settle it. The full text of Posner et al. 1999 would say in what assay the
sibling complexes were tested (the route to it depends on No. 65 or on the owner's copy).""")
e("""Whether a curated edge may be added on one laboratory's paper, that is (v) or (iii). And one wording point: the status
text for "taken out of the G beta gamma class" is engineering on the 9.97 branch; the owner need only confirm the
class change.""",
"""Whether a curated edge may be added on one laboratory's paper, that is (v) or (iii). Under either, whether the GNB5
row's status should carry Posner's negative for RGS6/β5 and RGS7/β5 on type V as a recorded disagreement, which this
pass recommends. And one wording point: the status text for "taken out of the G beta gamma class" is engineering on
the 9.97 branch; the owner need only confirm the class change.""")
E_done=len(E)
for old,new in E:
    n=t.count(old)
    if n!=1: print('ANCHOR COUNT',n,'::',old[:80]); sys.exit(1)
for old,new in E: t=t.replace(old,new)
open(path,'w',encoding='utf-8').write(t); print('applied',len(E))
