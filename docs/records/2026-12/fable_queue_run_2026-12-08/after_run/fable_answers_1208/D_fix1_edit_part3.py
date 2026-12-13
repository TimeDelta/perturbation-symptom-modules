import sys
path=sys.argv[1]
t=open(path,encoding='utf-8').read()
E=[]
def e(old,new): E.append((old,new))

# Mn2+ claim without a source: remove
e("""  Mn2+ raises the activity of cyclases by itself, so the status should say the inhibition was measured in the
  presence of Mn2+ with the other stimulus not stated in the text. It bears on the status wording, not on the sign.""",
"""  So the status should say the inhibition was measured with Mn2+ in the mixture and with no other stimulus stated in
  the text. It bears on the status wording, not on the sign.""")

# ---- No. 59 part 4 (B1 consequence) ----
e("""test on membranes does not count as sourced, the rows fall whatever the 1991 paper says. If the owner answers No. 65
with (b) or (c), the subunit named for these rows (bovine Gβ1γ2, from Diel's full text) is withdrawn to what the
abstract and Crossref record hold until another route opens, which is one more reason to hold.""",
"""test on membranes does not count as sourced, the rows fall whatever the 1991 paper says. If the owner answers No. 65
with (c), or with (b) read by the origin of the copy, the subunit named for these rows (bovine Gβ1γ2, from Diel's
full text) is withdrawn to what the abstract and Crossref record hold until another route opens; under (a), or (b)
read by the article's licence, it stands (No. 65 sets out the two readings). Either way the rows are held.""")

# ---- No. 63 (finding 8) ----
e("""into ADCY6 changed to the conditional stimulation ("D24 as recommended") on a cell-free test, Sf9 membranes with
purified Gβ1γ2 (Gao et al. 2007), against a transfected report of the opposite sign.""",
"""into ADCY6 changed to the conditional stimulation ("D24 as recommended") on the ground row 9.97 gives: "the
conditional stimulation of AC5 and AC6 that purified proteins show (p. 112, above)", against a report of inhibition
on "transient cotransfection into COS-7 cells". The page is Dessauer et al. 2017's, from the owner's PDF. What kind
of cell-free test stands behind that page (Sf9 membranes carrying the enzyme, with purified Gβ1γ2 added; Gao et al.
2007) is not in the row: it is from the cyclase record's reading of Gao et al. 2007 through the Consensus connector,
the route No. 65 asks about. No. 65 says the same of these edges.""")

# ---- No. 64 (findings 3, 9, 1, 2) ----
e("""  altered the activity of adenylyl cyclases types I, II, or V". (Licence not verified; abstract sentence only.) The
  same is seen for RGS7 on the striatal enzyme: "RGS7/Gβ5 showed no significant regulation" (Xie et al. 2012).""",
"""  altered the activity of adenylyl cyclases types I, II, or V". (Re-read in the fix round through the PubMed
  connector. Licence: Crossref's licence field is CC BY 4.0, "vor", Crossref's record only, as given under No. 58;
  abstract sentence only.) The same is seen for RGS7 on the striatal enzyme: "RGS7/Gβ5 showed no significant
  regulation" (Xie et al. 2012).""")
e("""  as the record quotes it): "AC I activity was inhibited by both G beta 1/gamma 2 and G beta 5/gamma 2 combinations".
  By the owner's standard on row 9.97 transfected cells alone do not make an edge sourced, and no source read reports
  a native Gβ5-Gγ dimer in neurons (the record's 1.4).""",
"""  as the record quotes it): "AC I activity was inhibited by both G beta 1/gamma 2 and G beta 5/gamma 2 combinations".
  No source read reports a native Gβ5-Gγ dimer in neurons (the record's 1.4), so the species the positive was shown
  for is not known to exist in the cell; that is the ground this answer rests on. **A point of scope (corrected in
  the fix round):** the first version added "By the owner's standard on row 9.97 transfected cells alone do not make
  an edge sourced". The owner's words, "i lean toward transfected-only not counting as sourced here", were given for
  the edges into ADCY3, ADCY4, ADCY7 and ADCY8 that the source lacks (row 9.97: "does not count as sourced for
  them"). Applying them to an existing edge into ADCY1 is this pass's extension, not the owner's ruling; CLAUDE.md
  says a ruling on one decision "is not precedent for the other". The recommendation does not depend on it.""")
e("""  significantly affected" (Wang et al. 2017, PMID 28687610, abstract), which assigns nothing to an isoform; and mice
  without RGS6 show less cyclic AMP signalling, which the authors put to stronger Gαi action (Stewart et al. 2014,
  PMID 24421401, abstract), an effect through the alpha subunit and of the opposite sign.""",
"""  significantly affected" (Wang et al. 2017, PMID 28687610, abstract; licence: PubMed's copyright tool gives
  "© FASEB.", not open access; abstract sentence only), which assigns nothing to an isoform; and in mice without RGS6
  the abstract reports "decreased CREB phosphorylation in the hippocampus and cortex, implicating enhanced
  Gα(i)-dependent adenylyl cyclase inhibition as a possible causative factor" (Stewart et al. 2014, PMID 24421401,
  abstract, re-read in the fix round; licence: "© FASEB", not open access). The authors offer that as a possible
  cause and do not show it; if it holds, it is an effect through the alpha subunit and of the opposite sign.""")
e("""So the best evidence read says G beta 5 has no direct action on type I: a stated negative for the native complexes,
against a positive that exists only for an artificial dimer. That is what "contradicted" means in 9.97's family. The
edge is not removed, because the negative is a cell-free result held by an abstract, and the ruling of 2 November 2026
is that "transfected and reconstituted cases are too weak of evidence to stand alone". The sign is left as the source
has it because nothing read supports the other sign.""",
"""So the best evidence read says G beta 5 has no direct action on type I: a stated negative for two of the native
complexes, against a positive that exists only for a dimer made by cotransfection. The edge is not removed, because
the negative is a cell-free result held by an abstract, and the ruling of 2 November 2026 is that "transfected and
reconstituted cases are too weak of evidence to stand alone". The sign is left as the source has it because nothing
read supports the other sign.

**Why "contradicted", and why it is arguable (added in the fix round).** The positive and the negative are not about
one species: the positive is for cotransfected Gβ5γ2, the negative for purified RGS6/β5 and RGS7/β5. Row 9.97 names
the statuses "(supported, contradicted, unresolved, unsourced)" and counts one edge "weakly sourced". Each of the
last four can be argued here:

- **Contradicted (recommended).** The edge runs from the gene GNB5. In native brain the gene's product was found only
  in complexes with R7 RGS proteins (Witherow et al. 2000, No. 58), and for two of those complexes a second
  laboratory states no effect on type I. The positive is for a species no source reports in neurons. So for the
  state the graph models, the evidence that exists about the gene's product is a stated negative, which is more than
  the absence of a source.
- **Unresolved.** The negative covers two of the four R7 complexes (RGS9-2/Gβ5 and RGS11/Gβ5 were not tested on type
  I in anything read), is cell-free and held by an abstract, and a positive does exist. Neither is a native-tissue
  test. This is the closest alternative, and this pass would not call it wrong.
- **Unsourced.** The source row's sentence does not state the edge, and the one positive is in transfected cells. This
  follows only if the owner extends the transfected-cells lean to this edge, which is the owner's to say.
- **Weakly sourced.** If one transfected positive is taken to count for something and the negative, being about other
  species, is not set against it.

The sign and the keeping of the edge are the same under all four; only the prior differs.""")
e("""Whether "contradicted, kept" is the wanted treatment here, or removal as an explicit exception to the 2 November
ruling.""",
"""Which status the kept edge takes: "contradicted" (recommended), or "unresolved", "unsourced" or "weakly sourced" as
part 3 sets them out; or removal as an explicit exception to the 2 November ruling. And, separately, whether the
transfected-cells lean of row 9.97 reaches edges outside the four cyclases it was given for.""")

# ---- Nos. 178-180 note (finding 3) ----
e("""- **No. 180** (Bayewitch et al. 1998, FASEB J): no answer changes. It is transfected-cell evidence on AC5 and AC6;
  it could not support option (ii) of No. 58 under the owner's standard, and its abstract already reports inhibition.""",
"""- **No. 180** (Bayewitch et al. 1998, FASEB J): no answer changes. It is transfected-cell evidence on AC5 and AC6,
  and its abstract already reports inhibition, so it could not support option (ii) of No. 58, against which native
  tissue shows the opposite sign. (The first version said "under the owner's standard". The owner's lean on
  transfected cells was given for the edges into ADCY3, ADCY4, ADCY7 and ADCY8; reading it onto ADCY5 would be this
  pass's extension, and the point does not need it.)""")
for old,new in E:
    n=t.count(old)
    if n!=1: print('ANCHOR COUNT',n,'::',old[:80]); sys.exit(1)
for old,new in E: t=t.replace(old,new)
open(path,'w',encoding='utf-8').write(t); print('applied',len(E))
