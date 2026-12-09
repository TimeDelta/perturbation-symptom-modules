"""P5 pass tool (round 4, 8 Dec 2026, on Fable): write second-source lines into second_sources_round2.txt from the saved Europe PMC
responses. The pass supplies, per row, the PMID, the kind of study and the sentence(s) it read; the script takes the citation
fields from the saved record and REFUSES a quotation that is not literally in the saved abstract. A line for a key that the file
already holds is replaced (said in the line). Run: python add_second_sources_round4.py"""
import glob, json, re
from pathlib import Path
HERE = Path(__file__).parent
REC = {}
for f in glob.glob(str(HERE / "pages/*.txt")):
    try: d = json.load(open(f))
    except Exception: continue
    if isinstance(d, dict):
        for r in d.get("resultList", {}).get("result", []):
            if r.get("pmid"): REC.setdefault(r["pmid"], (Path(f).name, r))
norm = lambda s: " ".join(re.sub(r"<[^>]+>", " ", s).split())
def cite(pmid, kind, quotes):
    page, r = REC[pmid]; ab = norm(r.get("abstractText") or "")
    for q in quotes: assert norm(q) in ab, (pmid, q)
    au = [a.strip() for a in r["authorString"].rstrip(".").split(",")]
    sur = [" ".join(a.split()[:-1]) for a in au]
    who = sur[0] if len(sur) == 1 else f"{sur[0]} and {sur[1]}" if len(sur) == 2 else f"{sur[0]} et al."
    j = r["journalInfo"]; pmc = f", {r['pmcid']}" if r.get("pmcid") else ""
    rev = ", a review (secondary source)" if "Review" in (r.get("pubTypeList", {}).get("pubType") or []) else ""
    return (f"{who} {j['yearOfPublication']}, {j['journal']['isoabbreviation']} {j.get('volume')}({j.get('issue')}):{r.get('pageInfo')} (PMID {pmid}{pmc}){rev}: {kind}; "
            + "; ".join(f'"{norm(q)}"' for q in quotes) + f" [abstract, saved page {page}]")
SPEC = [
 ("oxycodone", "CYP3A4", [("15039299", "in vitro, human liver and intestinal microsomes and expressed enzymes", ["CYP3A4 and CYP3A5 displayed the highest activity for oxycodone N-demethylation"]),
                          ("20857093", "in vivo inhibition study, 12 participants", ["Pre-treatment with ketoconazole increased the AUC for oxycodone 2- to 3-fold compared with placebo or paroxetine."])], ""),
 ("riluzole", "CYP1A2", [("9316860", "in vitro", ["riluzole is predominantly metabolized by CYP1A2 in human hepatic microsomes"]),
                         ("15752377", "in vivo, patients, caffeine probe of CYP1A2 activity", ["Riluzole clearance and the serum paraxanthine : caffeine (P/C) ratio showed a positive correlation (r = 0.693; P = 0.0002)."])], ""),
 ("rizatriptan", "MAOA", [("10417495", "in vivo inhibition study with moclobemide, a MAO-A inhibitor", ["Its primary route of metabolism is via monoamine oxidase-A (MAO-A)."])], "the abstract gives a 2.2-fold rise of the area under the curve with moclobemide"),
 ("ropinirole", "CYP1A2", [("9224778", "in vitro", ["Multivariate correlation data were consistent with the involvement of the cytochrome P450 enzymes 1A2 and 3A in the metabolism of ropinirole."])], ""),
 ("ropivacaine", "CYP1A2", [("9834040", "in vivo inhibition study, 12 healthy subjects", ["Coadministration with fluvoxamine decreased the mean total plasma clearance of ropivacaine from 354 to 112 mL/min (68%), whereas ketoconazole decreased plasma clearance to 302 mL/min (15%)."])],
  "the in-vivo split (68% of clearance lost with a CYP1A2 inhibitor, 15% with a CYP3A4 inhibitor) is an inhibition-study figure, method recorded"),
 ("sumatriptan", "MAOA", [("8161354", "in vitro, human liver", ["the enzyme MAO-A is the major enzyme responsible for the metabolism of sumatriptan in human liver"])], ""),
 ("suvorexant", "CYP3A4", [("26864332", "in vitro and human mass balance", ["CYP3A was determined to be the predominant enzyme mediating suvorexant oxidation."])], "names the subfamily CYP3A, not CYP3A4 alone"),
 ("tetrabenazine", "CBR1", [("22014129", "review", ["TBZ is rapidly metabolized in the liver by carbonyl reductase to stereoisomers of hydrotetrabenazine"])], "a review only: no primary paper found by the search; names the enzyme class, not the gene"),
 ("tiagabine", "CYP3A4", [("9825084", "review", ["metabolism via hepatic cytochrome P450 enzymes (CYP3A subfamily)"])], "a review only: no primary paper found by the search; names the subfamily"),
 ("trazodone", "CYP3A4", [("9616194", "in vitro, expressed enzymes", ["Only incubations with CYP3A4 resulted in mCPP formation."])], "covers the formation of one metabolite (mCPP), not total clearance"),
 ("ubrogepant", "CYP3A4", [("41562504", "human mass balance with in vitro phenotyping", ["In vitro assays showed that ubrogepant metabolism occurs predominantly via CYP3A4."])], ""),
 ("venlafaxine", "CYP3A4", [("10192828", "in vitro, human liver microsomes and expressed enzymes", ["Ketoconazole was a potent inhibitor of NDV production, although its inhibitory activity was not as great as observed with pure 3A substrates.", "CYP2D6 was dominant with the lowest K(m), 23.2 microM, and highest intrinsic clearance (Vmax/K(m) ratio)."])],
  "RANK DISAGREEMENT, recorded and not settled: the label calls CYP2D6 and CYP3A4 both \"the primary metabolizing enzymes\"; this paper finds CYP2D6 dominant and ties CYP3A to N-demethylation, the smaller route"),
 ("vilazodone", "CYP3A4", [("25236915", "in vivo inhibition and induction studies", ["mean vilazodone AUC increased 42% and 51%, respectively, in the presence of ketoconazole"])], ""),
 ("ziprasidone", "AOX1", [("22559212", "in vitro, human liver fractions", ["supporting a role for aldehyde oxidase in this reaction"]),
                          ("12826984", "review", ["aldehyde oxidase, catalyzes the predominant reductive pathway"])], ""),
 ("pimozide", "CYP3A4", [("9580580", "in vitro, nine human livers and expressed enzymes", ["correlated significantly with the catalytic activity of CYP3A (Spearman r = 0.79, P = .028), but not with other isoforms"])], ""),
 ("quetiapine", "CYP3A4", [("16390352", "in vivo inhibition study", ["decreased its clearance (Cl/F) by 84%"])], "the 84% fall of oral clearance with ketoconazole is an inhibition-study figure, method recorded"),
 ("fluoxetine", "CYP2D6", [("8941024", "in vivo, poor against extensive metabolisers of debrisoquin", ["Poor metabolizers had significantly greater fluoxetine peak plasma concentrations"]),
                           ("10997938", "in vitro, expressed enzymes scaled to liver", ["CYP2D6, CYP2C9, and CYP3A4 contribute the greatest amount of fluoxetine N-demethylation in human liver microsomes"])],
  "replaces the round-2 line, which cited Otton et al. 1993 (PMID 8477556), a paper on inhibition of the enzyme and not on clearance; Margolis also names CYP2C9 and CYP3A4, which the label's sentence does not"),
("citalopram", "CYP3A4", [("9023308", "in vitro, expressed enzymes and a relative activity factor", ["cDNA-expressed CYP3A4 and CYP2C19 catalyzed CIT N-demethylation, whereas no appreciable activities were observed for CYP1A2, CYP2A6, CYP2B6, CYP2C9, CYP2D6 and CYP2E1."])],
  "the abstract estimates CYP3A4 at 70% and CYP2C19 at 7% of N-demethylation in microsomes from extensive metabolisers (in vitro figure, method recorded); the rank disagreement with the label is on the CYP2C19 row"),
 ("clobazam", "CYP3A4", [("15483195", "in vitro, 13 expressed enzymes", ["CLB was mainly demethylated by CYP3A4, CYP2C19, and CYP2B6"])], ""),
 ("diazepam", "CYP3A4", [("8948091", "in vitro, cDNA-expressed enzymes", ["diazepam was significantly demethylated by CYP2B6, 2C9, 2C19, 3A4 and 3A5"])], ""),
 ("galantamine", "CYP3A4", [("23503455", "in vivo, patients genotyped", ["extensively metabolized by the enzymes cytochrome P450 (CYP) 2D6 and CYP3A"])], "names the subfamily CYP3A"),
 ("meperidine", "CYP3A4", [("15319333", "in vitro, expressed enzymes normalised by abundance in liver microsomes", ["CYP2B6, CYP3A4, and CYP2C19 accounted for 57, 28, and 15% of the total intrinsic clearance of meperidine."])], "fractions are in vitro (abundance-normalised intrinsic clearance), method recorded"),
 ("deprenyl", "CYP3A4", [("11602525", "in vitro, cDNA-expressed enzymes scaled to liver", ["whereas CYP3A4 (27 l/h) and CYP1A2 (21 l/h) were of less importance"])],
  "RANK DISAGREEMENT, recorded and not settled: the label read names CYP3A4/5 among the main enzymes; this paper ranks CYP3A4 below CYP2B6 and CYP2C19"),
]
f = HERE / "second_sources_round2.txt"; L = f.read_text().rstrip("\n").split("\n")
for drug, gene, papers, note in SPEC:
    line = f"{drug} | {gene} | " + "; ".join(cite(*p) for p in papers) + (f"; note: {note}" if note else "") + " (round 4)"
    L = [l for l in L if not l.startswith(f"{drug} | {gene} |")] + [line]
f.write_text("\n".join(L) + "\n"); print("lines", sum(1 for l in L if l and not l.startswith("#")))
