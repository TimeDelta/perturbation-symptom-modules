import sys
path=sys.argv[1]
t=open(path,encoding='utf-8').read()
E=[]
def e(old,new): E.append((old,new))

# ---- No. 59 (finding 5; finding 1 for Tang and Gilman) ----
e("""- Tang and Gilman 1991's abstract opens its result "In the presence of Gs alpha" (PMID 1962211, as the record quotes
  it; licence not verified, abstract sentence only).""",
"""- Tang and Gilman 1991's abstract puts all three of its outcomes under Gαs: "In the presence of Gs alpha, the alpha
  subunit of the G protein that activates adenylyl cyclase, one form of adenylyl cyclase was inhibited by beta gamma,
  some forms were activated by beta gamma, and some forms were not affected by beta gamma" (PMID 1962211, re-read in
  the fix round through the PubMed connector; the abstract names no type. Licence: none found. PubMed's copyright
  tool has no statement and Crossref's record has no licence field, saved `D_fix1_pages/235afca16427283e.txt`; the
  publisher's copyright by default; abstract sentence only).

**The answer's own sources sharpen this (added in the fix round).** The same laboratory showed which form is the
inhibited one, and under which activator: "Purified beta gamma inhibits Gs alpha-stimulated type I adenylylcyclase
directly" (Taussig, Quarmby and Gilman 1993, PMID 8416978, abstract; licence under No. 60). So in that laboratory's
hands, with Gαs driving the enzyme, type I is inhibited and some form is not affected; Gao and Gilman 1991 name the
unaffected form as type III. If that reading holds, the 1991 "unaffected" was measured under Gαs, the one activator
Diel et al. did not use, and the two results do not conflict: they are one enzyme under two stimuli. That is an
inference from two abstracts and one unreferenced sentence, not a reading of the 1991 test, which is why the order
in (b), read the test first, is the right one.""")
e("""native brain membranes G beta gamma inhibits the calmodulin- and forskolin-stimulated activity and potentiates the
Gs-stimulated activity, which is Diel's condition and the 1991 abstract's condition side by side. It is not a second
source for the ADCY3 rows: the bulb also holds type I, which calmodulin stimulates and G beta gamma inhibits, and the
abstract assigns nothing to type III ("likely acting on distinct isoforms").""",
"""native brain membranes G beta gamma inhibits the calmodulin- and forskolin-stimulated activity and potentiates the
Gs-stimulated activity, which is Diel's condition and the 1991 abstract's condition side by side. It is not a second
source for the ADCY3 rows: the abstract assigns the inhibition to no isoform ("likely acting on distinct isoforms").
The only isoforms it names are the two it ties to the stimulation: "RT-PCR analysis revealed the expression of mRNAs
encoding both type II and type IV adenylyl cyclase". Which calmodulin-stimulated isoform carries the inhibited
activity, type I, type III or type VIII, is not in the abstract. (Corrected in the fix round: the first version said
"the bulb also holds type I", for which this pass has no source.)

**A third statement of "unaffected", from transfected cells (added in the fix round; it was in the 8 November record
and the first version left it out).** One laboratory, COS-7 cells transfected with each isoform, at the level of a
Gi/o-coupled receptor and not of the subunit: "independently of the method used to activate specific adenylyl cyclase
isozymes, acute activation of the mu-opioid receptor inhibited the activity of adenylyl cyclases I, V, VI, and VIII,
while types II, IV, and VII were stimulated and type III was not affected" (Avidor-Reiss et al. 1997, PMID 9030567);
with D2 and m4 receptors, "types II, IV, and VII were stimulated and type III was not affected" (Nevo et al. 1998,
PMID 9687584); and, with cannabinoid receptors, "The inhibition of adenylyl cyclase type III by cannabinoids was
observed only when forskolin was used as stimulant" (Rhee et al. 1998, PMID 9751186). (All three abstracts re-read
in the fix round through the PubMed connector; all three are already in `docs/references.bib`. Licence: PubMed's
copyright tool has no statement for any of them; not looked for further; abstract sentences only.) It is weak
evidence by any reading (transfected cells, a receptor and not a named subunit, one laboratory), and it is not
counted here for or against the rows. It is recorded because it points the same way as the rest: where type III
responded at all, it was under forskolin, and under the other stimuli it did not.""")
e("""1991 "unaffected" was not defended; it does not say under which stimulus either result holds. A PubMed search for a
second test at the level of the subunit returned six records and no such test.""",
"""1991 "unaffected" was not defended; it does not say under which stimulus either result holds. A PubMed search for a
second test at the level of the subunit returned six records and no such test.

**A search that is still owed.** This pass planned a full-text search for a later paper that describes how the 1991
test of type III was done, and Europe PMC was failing when it was due. In the fix round one query ran (Europe PMC's
search, full text, for "type III", "adenylyl cyclase", "beta gamma", "Tang and Gilman" with "unaffected", "not
affected" or "insensitive"; 17:58 UTC, saved `D_fix1_pages/91663373b0e81363.txt`): two records, one of them relevant,
a historical review (Birnbaumer 2007, PMID 17258171, PMC1993906). The PubMed connector's full-text tool sent no text
for it ("PMC sent no full text for PMC1993906"), and a second query timed out. The verification met the same for
another review (Sadana and Dessauer 2009, PMC2790773). So no later description of the test has been read, and the
search is not finished: it is to be repeated when Europe PMC answers, and the two reviews are candidates the owner
could open.""")
e("""Two copies only the owner can supply or place: Science 254(5037):1500-3 (Tang and Gilman 1991), and the pinned PDF of
Sunahara et al. 1996 on a disk a session can read.""",
"""Two copies only the owner can supply or place: Science 254(5037):1500-3 (Tang and Gilman 1991), and the pinned PDF of
Sunahara et al. 1996 on a disk a session can read. (The full-text search named in part 3 is owed by a session, not
by the owner.)""")

# ---- No. 60 (findings 1, 10) ----
e("""  Gbeta3gamma2 and Gbeta4gamma2". Licence not verified; abstract sentence only.""",
"""  Gbeta3gamma2 and Gbeta4gamma2", and, of the dimer No. 64 is about, "while Gbeta5 (transfected with gamma2) had no
  effect" (re-read in the fix round through the PubMed connector). That last clause agrees with the answers to
  Nos. 58 and 64: on a third cyclase a cotransfected Gβ5γ2 did not behave as the conventional dimers do. Licence: no
  open licence found. PubMed's copyright tool has no statement; Crossref's record carries Elsevier's text-mining
  licence only (saved `D_fix1_pages/855dbd9d9a7e4d56.txt`). Abstract sentences only.""")
e("""inhibits Gs alpha-stimulated type I adenylylcyclase directly"; licence not verified, abstract only).""",
"""inhibits Gs alpha-stimulated type I adenylylcyclase directly"; abstract only. Licence: Crossref's licence field for
  10.1016/S0021-9258(18)54106-5 is `http://creativecommons.org/licenses/by/4.0/`, content version "vor", from
  14 October 2020, saved `D_verify1_pages/b0f2d2a3a97d8a39.txt` and re-read in the fix round; Crossref's record only;
  PubMed's copyright tool has no statement).""")
e("""- The stimulus present in Khanppnavar's Gβγ assay (its Fig. 1E, F) is in the figure, not in the text this pass
  searched; the record flagged the same. It bears on the status wording, not on the sign.""",
"""- The stimulus present in Khanppnavar's Gβγ assay (its Fig. 1E, F) is in the figure, not in the text this pass
  searched; the record flagged the same. What the text does give is the reaction mixture, which holds manganese: "2X
  reaction mixture containing 4 mM MgCl2, 10 mM MnCl2, 0.2 mM ATP" (the saved full text, re-read in the fix round).
  Mn2+ raises the activity of cyclases by itself, so the status should say the inhibition was measured in the
  presence of Mn2+ with the other stimulus not stated in the text. It bears on the status wording, not on the sign.""")
e("""**Accept**, with the status carrying three things: the system (purified enzyme, no native-tissue test found), the
potency (IC50 0.4 μM), and that the second source is transfected.""",
"""**Accept**, with the status carrying four things: the system (purified enzyme, no native-tissue test found), the
assay condition as far as the text gives it (Mn2+ in the reaction mixture; no other stimulus stated for the Gβγ
curve), the potency (IC50 0.4 μM), and that the second source is transfected.""")

# ---- No. 61 (findings 4, 1) ----
e("""**The effect is real, and this pass found it in native brain neurons, which the record did not have.**""",
"""**The effect is sourced cell-free by three groups. New in this pass: one study in native cortical neurons, held by
its abstract, in which a knockdown shows AC4 carrying a potentiation that the abstract puts to G beta gamma; how
G beta gamma's part was shown is unread.**""")
e("""vitro translated GS alpha" (Warner et al. 1995, abstract; licence not verified).""",
"""vitro translated GS alpha" (Warner et al. 1995, abstract. Licence: no open licence found; PubMed's copyright tool
  has no statement and Crossref's record carries Elsevier's text-mining licence only, saved
  `D_fix1_pages/18da0ffba3e3248a.txt`).""")
e("""  full text, which the publisher's site refused today (HTTP 403, respected), and the abstract names no subunit. A
  different laboratory from the three cell-free groups.""",
"""  full text, which the publisher's site refused today (HTTP 403, respected), and the abstract names no subunit. A
  different laboratory from the three cell-free groups. **What the abstract shows and what it only states:** the
  knockdown shows that AC4, and not AC2, carries the M1 potentiation of the D1 response; that the release of βγ is
  what does it is the abstract's statement, with the method unread. That is the same standing No. 62 gives the
  abstract of Jiang et al. 2013, and it is held to the same wording here.""")
e("""  (Belevych, Sims and Harvey 2001, PMID 11691864, abstract; the isoform is their inference from a Western blot).

So AC4 is conditionally stimulated by G beta gamma in a dish and, by one knockdown study, in cortical neurons. Leaving""",
"""  (Belevych, Sims and Harvey 2001, PMID 11691864, abstract; the isoform is their inference from a Western blot.
  Licence: PubMed's copyright tool gives "The Physiological Society 2001", not open access; abstract sentences only).

So AC4 is conditionally stimulated by G beta gamma in cell-free tests. In cortical neurons one knockdown study shows
AC4 carrying a Gq-coupled receptor's potentiation of a Gs response, which its abstract puts to released G beta gamma;
that is consistent with the cell-free result and is not, on an abstract, a demonstration of it in native cells. Leaving""")
e("""  come from how the gene was chosen, not from the enzymes. It is the error the standing uniform-method rule names:
  mixed methods "put a false difference between two nodes, which is itself a physiological error".""",
"""  come from how the gene was chosen, not from the enzymes. CLAUDE.md's uniform-method rule names that kind of error
  for measurements: mixed methods "put a false difference between two nodes, which is itself a physiological error".
  The rule is for "A quantity compared across populations"; using it for a choice of genes is this pass's extension
  by analogy and not the rule itself.""")
e("""  and of the 7 December rulings for AC5 and AC6, so it is the uniform choice across the cyclases. The uniform-method
  rule applies in its own terms: the choice of dimer is plausibly a common factor across the isoforms compared, since
  the conventional dimers act alike where they were compared.""",
"""  and of the 7 December rulings for AC5 and AC6, so it is the uniform choice across the cyclases. This too is the
  pass's extension of the uniform-method rule by analogy, not an application of it: the rule concerns one method for
  a measured quantity, and a choice of which genes carry an edge is not a measurement. The analogy is only this far:
  the conventional dimers act alike where they were compared, so naming the same dimer for every isoform keeps the
  choice of gene from putting a difference between the nodes.""")
e("""on membranes do not count, the effect still has the native knockdown study, held by its abstract; the owner would then
say whether one abstract carries an edge.""",
"""on membranes do not count, what is left is the native knockdown study, held by its abstract, in which G beta gamma's
part is stated and its method unread; the owner would then say whether that carries an edge, and this pass would not
recommend building one on it alone, as it does not for AC7 in No. 62.""")

# ---- No. 62 (findings 6, 1) ----
e("""accumbens, hippocampus and cerebral cortex". (Licence not verified; abstract sentence only.) So the edge is worth
  getting right and worth the one read.""",
"""accumbens, hippocampus and cerebral cortex". (Licence: PubMed's copyright tool gives "Copyright 1998 Elsevier
  Science B.V.", not open access; abstract sentence only.) So the edge is worth getting right and worth the one read.""")
e("""Routes tried today for the 2013 paper: the PubMed connector's full-text tool ("PMC sent no full text for PMC3583495");
Europe PMC's full-text service (HTTP 500 at 16:52 UTC, timeouts at 16:56 and 17:09 UTC; with the record's five
earlier failures that is eight). Not a refusal; the request is to be repeated.""",
"""Routes tried today for the 2013 paper, which fail for different reasons (corrected in the fix round; the first
version called both transient):

- The PubMed connector's full-text tool: "PMC sent no full text for PMC3583495 ... Some publishers do not let PMC give
  out their full text as XML". The same answer in every round today, again in the fix round. The tool gives a
  restriction by the publisher as the cause, so this is likely a standing limit of that route and repeating the
  request is unlikely to open the paper. It is not a refusal of the reader by a site.
- Europe PMC's full-text service: HTTP 500 at 16:52 UTC, timeouts at 16:56, 17:09, 17:41 (the verification) and
  17:57 UTC (the fix round); with the record's five earlier failures that is ten. Transient, not a refusal; that
  request is to be repeated. Whether Europe PMC holds the full text at all for this article is not known until it
  answers.

So the likelier way to the paper is the owner opening it (part 6).""")
e("""A page the owner can open if the service keeps failing: the article in PubMed Central, PMC3583495 (doi
10.1124/mol.112.082446). Otherwise nothing.""",
"""**A page the owner can open, which is now the likelier route and not only a fallback:** the article in PubMed
Central, PMC3583495 (doi 10.1124/mol.112.082446). What a session needs from it is the passage that says how
"regulation of cAMP by Gβγ" was established in the macrophages (a scavenger, an added subunit, or a Gi-coupled
ligand taken as a proxy). Otherwise nothing.""")
for old,new in E:
    n=t.count(old)
    if n!=1: print('ANCHOR COUNT',n,'::',old[:80]); sys.exit(1)
for old,new in E: t=t.replace(old,new)
open(path,'w',encoding='utf-8').write(t); print('applied',len(E))
