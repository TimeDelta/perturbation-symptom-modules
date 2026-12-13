import sys
pairs = [
 ("docs/open_decisions.md","Owed besides: the three edges on the branch, two Fable passes (GNB5 into ADCY5; the four cyclases), and bibliography entries for Federman et al. 1992 and Bayewitch et al. 1998, which the 7 December rulings cite (Fable)."),
 ("docs/open_decisions.md","owed before the build: the curation pass on Fable (measured optima, localisations and pH-curve widths per protein);"),
 ("docs/open_decisions.md","Not established: the access terms of CAN-BIND, GENDEP, iSPOT-D, YODA and UK Biobank, several refused by robots files or a human check and respected."),
 ("docs/open_decisions.md","the build's reading on Fable owed;"),
 ("docs/open_decisions.md","tests 2 and 3 being sourced |"),
 ("docs/open_decisions.md","the justification's counts reworded on 8 December 2026 (recounted on Opus) are owed a Fable check before they are relied on"),
 ("CLAUDE.md","it is recorded, as 9.68 is."),
]
for f, s in pairs:
    t = open(f, encoding="utf-8").read()
    n = t.count(s)
    lines = [i+1 for i,l in enumerate(t.split("\n")) if s in l]
    print(n, f, lines, s[:60])
