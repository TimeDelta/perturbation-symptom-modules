from pathlib import Path
D = Path("/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/clearing_enzyme_coverage_2026-12-08")
f = D / "second_sources_round2.txt"; L = f.read_text().split("\n")
def idx(key):
    hits = [i for i, l in enumerate(L) if l.startswith(key + " |")]; assert len(hits) == 1, key; return hits[0]
del L[idx("deprenyl | CYP2C19")]
L[idx("diazepam | CYP2C19")] = ('diazepam | CYP2C19 | Ono et al. 1996, Xenobiotica 26(11):1155-1166 (PMID 8948091): in vitro, cDNA-expressed enzymes, demethylation '
  '"by CYP2B6, 2C9, 2C19, 3A4 and 3A5, with 2C19 exhibiting the highest rate at concentrations < 0.1 mM"; Inomata et al. 2005, Clin Pharmacol Ther 78(6):647-655 (PMID 16338280): '
  'in vivo, 63 patients genotyped, "The PM subjects showed a larger area under the curve ... lower clearance of diazepam"; abstracts (corrected in round 4: the round-2 line cited PMID 11717184, whose abstract does not name CYP2C19)')
L[idx("donepezil | CYP2D6")] = ('donepezil | CYP2D6 | Barner and Gray 1998, Ann Pharmacother 32(1):70-77 (PMID 9475825), a review (secondary source): "metabolized by hepatic isoenzymes CYP2D6 and CYP3A4 and undergoes glucuronidation"; '
  'no primary paper was taken as a second source in this pass (round 4 removed PMID 23503455 from this line: it is a galantamine paper)')
L[idx("galantamine | CYP2D6")] = ('galantamine | CYP2D6 | Noetzli et al. 2013, Ther Drug Monit 35(2):270-275 (PMID 23503455): in vivo, patients genotyped for CYP2D6, CYP3A4/5, POR and ABCB1 with steady-state plasma concentrations; '
  '"extensively metabolized by the enzymes cytochrome P450 (CYP) 2D6 and CYP3A"; Lilienfeld 2002, CNS Drug Rev 8(2):159-176 (PMID 12177686), a review (secondary source): "mainly in the liver via cytochrome P450 enzymes CYP2D6 and CYP3A4"; '
  'Farlow 2003 (PMID 14674789), a review, as round 2 wrote it; abstracts')
L[idx("istradefylline | CYP3A4")] = ('istradefylline | CYP3A4 | Mukai et al. 2018, J Clin Pharmacol 58(2):193-201 (PMID 28881378, PMC5811788): in vivo induction study, 20 healthy subjects; rifampin, "a potent cytochrome P450 (CYP) 3A4 inducer", '
  '"reduced istradefylline exposure ... AUC inf , 0.19 (90%CI, 0.18-0.20)"; "mean CL/F was increased from 4.0 to 20.6 L/h"; abstract (rewritten in round 4: the round-2 line gave a figure that is not in this abstract)')
f.write_text("\n".join(L))
(D / "curation_batch9.txt").write_text(
"# P5 curation, batch 9 (round 4, 8 Dec 2026, on Fable): rows added from the round-2 and round-4 literature searches. Same format as curation_batch1.txt.\n"
'deprenyl | CYP2C19 | contributing | in vitro (cDNA-expressed enzymes scaled to liver): "The highest contribution to the hepatic clearance of selegiline was calculated to be exerted by CYP2B6 (124 l/h) CYP2C19 (82 l/h), whereas CYP3A4 (27 l/h) and CYP1A2 (21 l/h) were of less importance" | - | '
'Hidestrand et al. 2001, Drug Metab Dispos 29(11):1480-1484 (PMID 11602525); Salonen et al. 2003, Drug Metab Dispos 31(9):1093-1102 (PMID 12920164): "suggested the involvement of CYP1A2, CYP2C8, and CYP2C19"; the two papers share authors (one group), so one source; the FDA label read (transdermal) does not name CYP2C19: a disagreement between the label and the literature, recorded here and not settled\n')
