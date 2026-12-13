import sys
path=sys.argv[1]
t=open(path,encoding='utf-8').read()
E=[]
def e(old,new): E.append((old,new))
e("""and it did block four closed
papers in the record's rounds.""","""and it did block four
papers in the record's rounds (Tang and Gilman 1991, Bayewitch et al. 1998, Thomas and Hoffman 1996, Warner et al.
1995).""")
e("""the paper has no PMC record". That was done before the Crossref licence field of these papers was looked at, and it
  is practice, not a ruling on this route.""","""the paper has no PMC record". That is practice, not a ruling on this route.""")
e("""- **Transient failures (not refusals; to be requested again):** Europe PMC's full-text service for PMC3583495 (500,
  then two timeouts), PMC6826009 (timeout) and PMC3115457 (500); Europe PMC's search service until 17:02 UTC (it
  answered from 17:08 UTC); Crossref's robots file answered 429 three times and the requests were read on a later
  try.""",
"""- **Transient failures (not refusals; to be requested again):** Europe PMC's full-text service for PMC3583495 (500,
  then two timeouts; a third timeout at 17:57 UTC in the fix round), PMC6826009 (timeout) and PMC3115457 (500);
  Europe PMC's search service until 17:02 UTC (it answered from 17:08 UTC; in the fix round one query answered at
  17:58 UTC and the next timed out); Crossref's robots file answered 429 three times and the requests were read on a
  later try (in the fix round twice more, for two records, both read on a later try).
- **A limit of a route, which is neither a refusal of the reader nor transient:** the PubMed connector's full-text
  tool returned no text for PMC3583495 (Jiang et al. 2013), PMC2516994 (Jiang et al. 2008), PMC52891 (Gao and Gilman
  1991) and PMC1993906 (Birnbaumer 2007), each time with "Some publishers do not let PMC give out their full text as
  XML". Repeating those requests is not expected to open the papers.
- **A search still owed:** the full-text search for a later description of the 1991 test of type III (No. 59).""")
e("""- **Abstract only:** every paper this pass adds (Olianas et al. 2013 and 1998, Iñiguez-Lluhi et al. 1992, Ueda et al.
  1994, Li et al. 2013, Boran et al. 2011, Mons et al. 1998, Belevych et al. 2001, Wang et al. 2017, Stewart et al.
  2014, Taussig et al. 1993). None was read in full.""",
"""- **Abstract only:** every paper this pass adds (Olianas et al. 2013 and 1998, Iñiguez-Lluhi et al. 1992, Ueda et al.
  1994, Li et al. 2013, Boran et al. 2011, Mons et al. 1998, Belevych et al. 2001, Wang et al. 2017, Stewart et al.
  2014, Taussig et al. 1993). None was read in full. PubMed Central holds records for Belevych et al. 2001
  (PMC2278900), Wang et al. 2017 (PMC5636707) and Stewart et al. 2014 (PMC3963013), which were not requested: the
  answers take one abstract sentence from each and rest nothing on them.
- **Licences of the sources this pass added, completed in the fix round** (each is stated where the source is quoted
  and in `D_cyclase.bib`): Taussig et al. 1993, CC BY 4.0 on Crossref's record only; Mons et al. 1998, Belevych et
  al. 2001, Wang et al. 2017, Stewart et al. 2014 and Baker et al. 1999, the publisher's or society's copyright by
  PubMed's copyright tool, not open access. Of the sources carried from the record with "not verified": Posner et
  al. 1999, CC BY 4.0 on Crossref's record only; Tang and Gilman 1991, no licence field on Crossref and no statement
  in PubMed; Steiner et al. 2006 and Warner et al. 1995, Elsevier's text-mining licence only on Crossref and no
  statement in PubMed, so no open licence found. Only abstract sentences are quoted from any of them.""")
e("""- **Quoted from the record and not re-read at source by this pass:** Witherow et al. 2000, Posner et al. 1999,
  Bayewitch et al. 1998 (both), Steiner et al. 2006, Gao and Gilman 1991, Zimmermann and Taussig 1996, Warner et al.
  1995, Federman et al. 1992, Jiang et al. 2008, and the page quotations of Sunahara et al. 1996 and Dessauer et al.
  2017 (from `origin/main`). The record's check and recheck verified them.""",
"""- **Quoted from the record and not re-read at source by this pass:** Witherow et al. 2000, Bayewitch et al. 1998
  (both), Gao and Gilman 1991, Zimmermann and Taussig 1996, Warner et al. 1995, Federman et al. 1992, Jiang et al.
  2008, and the page quotations of Sunahara et al. 1996 and Dessauer et al. 2017 (from `origin/main`). The record's
  check and recheck verified them, and the verification of this file re-read the abstracts among them through the
  PubMed connector. Re-read at source in the fix round, through the PubMed connector: the abstracts of Posner et al.
  1999, Steiner et al. 2006, Tang and Gilman 1991, Taussig et al. 1993, Olianas et al. 2013 and 1998, Stewart et al.
  2014, Jiang et al. 2013, Avidor-Reiss et al. 1997, Nevo et al. 1998 and Rhee et al. 1998.""")
# summary table
e("""| 2 | Cyclase record: question 8 | The v5 rebuild does not wait; unruled edges take the next build, and any of Nos. 58, 60, 61, 64 confirmed in time ride with the 9.97 branch. No wrong sign enters v5 either way. Timing is the owner's to confirm | High on the facts; moderate on the timing |""",
"""| 2 | Cyclase record: question 8 | The v5 rebuild does not wait; unruled edges take the next build, and any of Nos. 58, 60, 61, 64 confirmed in time may ride with the 9.97 branch where the branch takes them without new code (not established; to be confirmed by whoever lands it). No wrong sign enters v5 either way. Timing is the owner's to confirm | High on the facts; moderate on the timing |""")
e("""one-laboratory status; add RGS9 into ADCY5 `inhibits`. Fallback (iii) if no new edge on one laboratory | High on sign; moderate on (v) over (iii) |""",
"""one-laboratory status, with Posner et al. 1999's negative for RGS6/β5 and RGS7/β5 on type V recorded on the row; add RGS9 into ADCY5 `inhibits`. Fallback (iii) if no new edge on one laboratory | High on sign; moderate on (v) over (iii) |""")
e("""| 59 | Cyclase record: question 2 | Option (b): hold the ADCY3 rows out of v5 until the 1991 type III test is read (Sunahara 1996 Table 2 first, then Tang and Gilman 1991); else (c) | Moderate |""",
"""| 59 | Cyclase record: question 2 | Option (b): hold the ADCY3 rows out of v5 until the 1991 type III test is read (Sunahara 1996 Table 2 first, then Tang and Gilman 1991); else (c). A full-text search for a later description of that test is still owed | Moderate |""")
e("""| 60 | Cyclase record: question 3 | Accept GNB1 and GNG2 into ADCY8 `inhibits`, status carrying purified enzyme, IC50 0.4 μM, no native test | Moderate to high |""",
"""| 60 | Cyclase record: question 3 | Accept GNB1 and GNG2 into ADCY8 `inhibits`, status carrying purified enzyme, Mn2+ in the assay with no other stimulus stated, IC50 0.4 μM, no native test, second source transfected | Moderate to high |""")
e("""| 61 | Cyclase record: question 4 | Option (c): GNB1 and GNG2 into ADCY4, conditional stimulation, labelled gene by analogy; (a) if the owner keeps "genes only where a source names them" | High on the effect; low to moderate on the genes |""",
"""| 61 | Cyclase record: question 4 | Option (c): GNB1 and GNG2 into ADCY4, conditional stimulation, labelled gene by analogy; (a) if the owner keeps "genes only where a source names them". The effect is sourced cell-free; the one native study is held by its abstract and G beta gamma's part in it is stated, method unread | High on the effect (cell-free); low to moderate on the genes |""")
e("""| 62 | Cyclase record: question 5 | Option (c): wait for Jiang et al. 2013 in full; no edge until then | High |""",
"""| 62 | Cyclase record: question 5 | Option (c): wait for Jiang et al. 2013 in full; no edge until then. The connector's route to it is closed by a limit, so the owner opening PMC3583495 is the likelier route | High |""")
e("""| 64 | Cyclase record: question 7 | Keep GNB5 into ADCY1 `inhibits`, out of the G beta gamma class, status "contradicted" with a low prior; not removed, not re-sourced | Moderate |""",
"""| 64 | Cyclase record: question 7 | Keep GNB5 into ADCY1 `inhibits`, out of the G beta gamma class, status "contradicted" with a low prior ("unresolved" is the closest alternative; "unsourced" and "weakly sourced" are set out); not removed, not re-sourced | Moderate |""")
e("""| 65 | Cyclase record: question 9 | Option (b), plus: a Consensus quotation is marked and checked against a second rendering. The owner sets the rule | Low to moderate |""",
"""| 65 | Cyclase record: question 9 | Option (b), plus: a Consensus quotation is marked and checked against a second rendering. (b) has two readings, by the copy's origin or by the article's licence; the lean is to the licence reading with the session verifying the licence. For Diel 2006, Gao 2007 and Zimmermann and Taussig 1996 (CC BY 4.0 on Crossref's record only) the outcome under (b) is undetermined until the owner says which reading. The owner sets the rule | Low to moderate; low on the reading |""")
for old,new in E:
    n=t.count(old)
    if n!=1: print('ANCHOR COUNT',n,'::',old[:80]); sys.exit(1)
for old,new in E: t=t.replace(old,new)
t=t.rstrip('\n')+"\n"
open(path,'w',encoding='utf-8').write(t); print('applied',len(E))
