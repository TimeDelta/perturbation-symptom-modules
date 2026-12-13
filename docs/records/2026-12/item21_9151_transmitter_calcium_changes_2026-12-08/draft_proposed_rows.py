"""Draft the corrections rows behind the options of this record that state a form other than upstream's v2.1.1 one
(P2, round 2, 8 December 2026). Every ruling cell reads "PROPOSED 2026-12-08, not ruled". pinned_value is the v2.1.1
value (the pin the rows would correct once it moves). A plain "restore" of a removed reaction is NOT drafted row by
row: it is the three reaction_added rows of the v2.0.1 reaction, which the session can generate from removed.tsv for
whichever removals the owner chooses to restore.
Usage: PYTHONPATH=. python draft_proposed_rows.py <v2.1.1 model dir> <out csv>"""
import csv, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from list_changes import read_model
d = Path(sys.argv[1]); names, rx = read_model(d / "Human-GEM.yml")
ens = {r["geneSymbols"]: r["genes"] for r in csv.DictReader(open(d / "genes.tsv"), delimiter="\t")}
def raw_eq(r, override=None):
    mets = dict(r["metabolites"]); mets.update(override or {})
    side = lambda s: " + ".join((("" if abs(c) == 1 else f"{abs(c):g} ") + m) for m, c in mets.items() if c * s > 0)
    lb, ub = float(r.get("lower_bound", 0)), float(r.get("upper_bound", 0))
    return side(-1) + (" <=> " if lb < 0 < ub else " -> ") + side(1)
def rule(symbols_expr):
    return re.sub(r"[A-Z][A-Z0-9]+", lambda m: ens[m.group(0)] if m.group(0) in ens else m.group(0), symbols_expr)
P = "PROPOSED 2026-12-08, not ruled"
rows = []
r = rx["MAR09886"]; cl = [m for m in r["metabolites"] if m.startswith("MAM01442")]
rows.append(("reaction_equation", "MAR09886", "equation", raw_eq(r), raw_eq(r, {m: (1.0 if r["metabolites"][m] > 0 else -1.0) for m in cl}),
             "UniProt P48065 (SLC6A12, entry version 197, read 8 December 2026): '4-aminobutanoate(out) + chloride(out) + 3 Na(+)(out) = 4-aminobutanoate(in) + chloride(in) + 3 Na(+)(in)' (RHEA:70731)",
             "Matskevitch et al. 1999, PMID 10358010 (abstract): 'a coupling ratio of Na+/Cl-/organic substrate of 3:1:1 or 3:2:1' (does not choose); AGAINST: Rasola et al. 1995, PMID 7589472 (abstract): '3 Na+:2 Cl-:1 GABA', and Reactome R-HSA-352029 (2 Cl-)",
             P, "option R9 (iii), record sections 3.2 and 14.1; only if the owner prefers UniProt's line; option R9 (iv) (one node with Reactome 352029) would instead delete this reaction in the build"))
for rid, sec, opt in (("MAR10103", "15.4", "R29 (ii)"), ("MAR10101", "15.4", "R30 (ii)")):
    rows.append(("reaction_gene_rule", rid, "gene_reaction_rule", rx[rid].get("gene_reaction_rule", ""), rule("ABCB11 or ABCC3"),
                 "UniProt O95342 (ABCB11, version 216): 'Catalyzes the transport of the major hydrophobic bile salts ... in an ATP-dependent manner'",
                 "UniProt Q92887 (ABCC2, version 229) names only 'substrates conjugated with glucuronate, glutathione or sulfate' in the lines read; row rests on the absence of a source for ABCC2, second sources tried: the reactions' own citations (PMID 25210150, 26579438, 17404808, 19498215) were not read",
                 P, f"option {opt}, record section {sec}: keep the twin's v2.0.1 gene rule instead of the union with ABCC2"))
rows.append(("reaction_gene_rule", "MAR01611", "gene_reaction_rule", rx["MAR01611"].get("gene_reaction_rule", ""), rule("ALDH3A1 or ALDH9A1"),
             "UniProt P30838 (ALDH3A1, version 219): 'an aldehyde + NAD(+) + H2O = a carboxylate + NADH + 2 H(+)', cytosol (generic activity only)",
             "none found: upstream pull request 1105 removed both genes as 'without evidence'; one source, generic", P, "option R91 (iii), record section 17.1"))
rows.append(("reaction_gene_rule", "MAR00826", "gene_reaction_rule", rx["MAR00826"].get("gene_reaction_rule", ""), rule("(CTSA and GLB1 and NEU1) or NEU2 or NEU3 or NEU4"),
             "UniProt Q99519 (NEU1, version 235): 'To be active, it is strictly dependent on its presence in' the lysosomal multienzyme complex (line cut in the digest; read the entry before relying on the partner list)",
             "none read for GALNS as a partner (left out of the proposed rule); one source", P, "option R124 (iii), record section 17.4"))
rows.append(("reaction_gene_rule", "MAR03838", "gene_reaction_rule", rx["MAR03838"].get("gene_reaction_rule", ""), rule("PRODH or PRODH2"),
             "UniProt Q9UF12 (PRODH2, version 153): 'Can also use proline as a substrate but with a very much lower efficiency'; activity 'L-proline + a quinone = (S)-1-pyrroline-5-carboxylate + a quinol' (EC 1.5.5.2, PubMed 25697095)",
             "AGAINST: upstream pull request 1081, 'a turnover on proline too low to carry physiological flux' (PMID 25697095, not read here)", P, "option R150 (iii), record section 17.9"))
rows.append(("reaction_gene_rule", "MAR03848", "gene_reaction_rule", rx["MAR03848"].get("gene_reaction_rule", ""), "",
             "Rokka et al. 2009, PMID 19352492 (abstract): loss of Pxmp2 'leads to partial restriction of peroxisomal membrane permeability' (partial, so not the only route)",
             "UniProt Q9NR77 (PXMP2, version 172): 'may contribute to the unspecific permeability of the peroxisomal membrane'", P, "option C6 (ii), record section 13.3: leave glycine's peroxisomal transport uncatalysed"))
rows.append(("reaction_gene_rule", "MAR12035", "gene_reaction_rule", rx["MAR12035"].get("gene_reaction_rule", ""), rule("GLB1 or LCT"),
             "UniProt P09848 (LCT, version 221): 'a beta-D-galactosyl-N-acylsphingosine + H2O = a ceramide + beta-D-galactose' (EC 3.2.1.62), apical cell membrane",
             "none read for lactosylceramide as an LCT substrate in vivo; one source", P, "option R115 (iii), record section 17.4"))
with open(sys.argv[2], "w", newline="") as f:
    w = csv.writer(f); w.writerow(["kind", "row_id", "column", "pinned_value", "corrected_value", "source_1", "source_2", "ruling", "note"]); w.writerows(rows)
print(len(rows), "rows")
for x in rows: print(x[0], x[1], "|", x[3][:90], "=>", x[4][:90])
