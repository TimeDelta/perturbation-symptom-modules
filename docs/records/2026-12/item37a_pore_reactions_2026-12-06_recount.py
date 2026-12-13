"""Independent recount of the pore reactions of amendment item 37a (checker pass, 6 December 2026).

Written from the rule as read in mechanistic_pathway_learning/graph/reactome_import.py (import_reactome_layer) and
experiments/build_neuronal_graph_variant.py at commit 4fc91c9c; none of that loop is run or copied. The only repository
code imported is the registered mixed-class table, membrane_potential.mixed_pore_class_of_gene.

Inputs (all read only):
  graph   <S>/build/graph_full_neuronal_pores/{nodes,edges}.parquet   (the built graph; directions are after (c))
  base    <S>/build/graph_full_manganese/{nodes,edges}.parquet         (input graph: for reactions the build deleted)
  GO      <S>/raw/gene_ontology/{go-basic.obo,goa_human.gaf.gz}        (the files the build used)
  UniProt held copy uniprot_human_reviewed.tsv.gz (accession -> primary gene name, as the build maps the GAF)
  GTEx v10 median TPM (brain gate of Human-GEM reactions)
  Human-GEM.xml (raw; to cross-check the graph's Human-GEM ion participants)

Usage: python -I recount_pores.py <S>
"""
import collections
import gzip
import json
import re
import sys
from pathlib import Path

import pandas as pd

S = Path(sys.argv[1])
sys.path.insert(0, str(S / "wt"))
from mechanistic_pathway_learning.graph.membrane_potential import mixed_pore_class_of_gene  # noqa: E402  registered table

RAW = Path("/home/user/perturbation-symptom-modules/data/raw")
GRAPH = S / "build/graph_full_neuronal_pores"
BASE = S / "build/graph_full_manganese"
GO_OBO = S / "raw/gene_ontology/go-basic.obo"
GAF = S / "raw/gene_ontology/goa_human.gaf.gz"
UNIPROT = RAW / "_held_copies_2026-12-04/agent_ad1bb_raw/uniprot/uniprot_human_reviewed.tsv.gz"
GTEX = RAW / "gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz"
HUMAN_GEM_XML = RAW / "Human-GEM/model/Human-GEM.xml"
OUT = S / "recount"

# Tracked ions (experiments/build_neuronal_graph_variant.py INORGANIC_IONS, plus Reactome's chloride MAM02144, which
# the build adds to ion_bases and aliases to the chloride pool MAM01442, decision 9.75). Names after the alias.
INORGANIC = {"MAM02519": "Na+", "MAM02200": "K+", "MAM01413": "Ca2+", "MAM01442": "Cl-", "MAM02482": "Mg2+"}
TRACKED = {**INORGANIC, "MAM02144": "Cl-"}
IONS_WITH_A_TERM = ("Na+", "K+", "Cl-", "Ca2+")
ROOT = "GO:0005216"
ION_TERM = {"Na+": "GO:0005272", "K+": "GO:0005267", "Cl-": "GO:0005254", "Ca2+": "GO:0005262"}
BRAIN_TPM = 1.0
REORIENT_NOTE = "re-oriented to the pore's flux at rest"


# ---------------------------------------------------------------- GO (own parse)
def go_descendants(obo: Path, roots):
    children = collections.defaultdict(set)
    current, in_term = None, False
    with open(obo, encoding="utf-8") as handle:
        for line in handle:
            line = line.rstrip("\n")
            if line.startswith("["):
                in_term = line == "[Term]"
                current = None
                continue
            if not in_term:
                continue
            if line.startswith("id: "):
                current = line[4:].strip()
            elif current and line.startswith("is_a: "):
                children[line[6:].split()[0]].add(current)
            elif current and line.startswith("relationship: part_of "):
                children[line.split()[2]].add(current)
    out = {}
    for root in roots:
        seen, stack = {root}, [root]
        while stack:
            for child in children.get(stack.pop(), ()):
                if child not in seen:
                    seen.add(child)
                    stack.append(child)
        out[root] = seen
    return out


def go_gene_sets(terms):
    desc = go_descendants(GO_OBO, terms)
    uni = pd.read_csv(UNIPROT, sep="\t", usecols=["Entry", "Gene Names (primary)"])
    primary = {acc: str(g).split(";")[0].strip() for acc, g in zip(uni["Entry"], uni["Gene Names (primary)"]) if isinstance(g, str)}
    by_uniprot = {t: set() for t in terms}
    by_gaf_symbol = {t: set() for t in terms}
    with gzip.open(GAF, "rt", encoding="utf-8") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 9 or f[8] != "F" or f[3].startswith("NOT"):
                continue
            for t in terms:
                if f[4] in desc[t]:
                    by_gaf_symbol[t].add(f[2])
                    if f[1] in primary:
                        by_uniprot[t].add(primary[f[1]])
    return by_uniprot, by_gaf_symbol, {t: len(d) for t, d in desc.items()}


# ---------------------------------------------------------------- brain gate (own read of GTEx)
def brain_expressed_symbols():
    table = pd.read_csv(GTEX, sep="\t", skiprows=2)
    brain = [c for c in table.columns if c.startswith("Brain_")]
    mx = table[brain].max(axis=1)
    per_symbol = pd.Series(mx.values, index=table["Description"].astype(str)).groupby(level=0).max()
    return set(per_symbol[per_symbol >= BRAIN_TPM].index), per_symbol, len(brain)


# ---------------------------------------------------------------- graph helpers
def load(dirpath: Path):
    n = pd.read_parquet(dirpath / "nodes.parquet")
    e = pd.read_parquet(dirpath / "edges.parquet")
    return n, e


def participants_of(n: pd.DataFrame, e: pd.DataFrame, restore_written: bool):
    """reaction -> list of (role, base, letter, stoich, metabolite node). After (c) as the graph holds it, or with
    the swapped edges (those carrying the re-orientation note) turned back to the source's direction."""
    base = dict(zip(n.node_id, n.base_metabolite_id))
    letter = dict(zip(n.node_id, n.compartment.astype(str)))
    out = collections.defaultdict(list)
    sub = e[e.relation_type.isin(["substrate_of", "product_of"])]
    for s, t, rel, st, ev in zip(sub.source_id, sub.target_id, sub.relation_type, sub.stoichiometric_coefficient, sub.evidence_source):
        stoich = 1.0 if pd.isna(st) else float(st)
        if rel == "substrate_of":
            reaction, met, role = t, s, "in"
        else:
            reaction, met, role = s, t, "out"
        if restore_written and isinstance(ev, str) and REORIENT_NOTE in ev:
            role = "out" if role == "in" else "in"
        out[reaction].append((role, base.get(met), letter.get(met), stoich, met))
    return out


def moved_by_base(parts):
    """{base: net amount moved from e into c}, per tracked base, nonzero only."""
    moved = {}
    for b in sorted(TRACKED):
        amt = collections.Counter()
        for role, pb, pl, st, _ in parts:
            if pb == b:
                amt[(role, pl)] += st
        net = min(amt[("in", "e")], amt[("out", "c")]) - min(amt[("in", "c")], amt[("out", "e")])
        if net:
            moved[b] = net
    return moved


def catalyst_genes(n, e, build_time: bool):
    """reaction -> catalyst gene symbols. build_time drops the member_of and catalysis edges added after the pore pass
    (curated dead-end mechanisms, curated alternative members)."""
    mem = e[e.relation_type == "member_of"]
    if build_time:
        mem = mem[mem.evidence_source == "Reactome entity member"]
    members = collections.defaultdict(set)
    for s, t in zip(mem.source_id, mem.target_id):
        if s.startswith("GENE:"):
            members[t].add(s[5:])
    cat = e[e.relation_type.isin(["catalyzed_by", "catalyzes_reverse_transport"])]
    if build_time:
        cat = cat[~cat.evidence_source.astype(str).str.startswith("curated dead-end mechanism")]
    genes = collections.defaultdict(set)
    entities = collections.defaultdict(set)
    for s, t in zip(cat.source_id, cat.target_id):
        if s.startswith("GENE:"):
            genes[t].add(s[5:])
        else:
            entities[t].add(s)
            genes[t] |= members.get(s, set())
    return genes, entities, members


def source_of(node_id: str, subsystem) -> str:
    if node_id.startswith("RCT_"):
        return "Reactome"
    if re.fullmatch(r"MAR\d+", node_id):
        return "Human-GEM"
    if subsystem == "Curated neurotransmission":
        return "curated"
    return "other"


def human_gem_ion_participants():
    """Raw parse of Human-GEM.xml: reaction -> list of (role, base, letter, stoich) for reactions with an inorganic ion."""
    text = HUMAN_GEM_XML.read_text()
    out = {}
    for m in re.finditer(r'<reaction [^>]*?id="R_(\w+)"(.*?)</reaction>', text, re.DOTALL):
        body = m.group(2)
        react, _, prod = body.partition("listOfProducts")
        rows = []
        for role, part in (("in", react), ("out", prod)):
            for sp, st in re.findall(r'<speciesReference species="M_(\w+)" stoichiometry="([^"]+)"', part):
                rows.append((role, sp[:-1], sp[-1], float(st)))
        if any(b in INORGANIC for _, b, _, _ in rows):
            out[m.group(1)] = rows
    return out


def classify(genes, moved, root_set, ion_sets):
    """The rule: pore test, mixed class over sorted catalysts, single-ion with the ion-matched test (9.129 (2))."""
    if not moved or not (genes & root_set):
        return None, None, None
    pore_class = next((c for g in sorted(genes) if (c := mixed_pore_class_of_gene(g)) is not None), None)
    names = {TRACKED[b] for b in moved}
    single = next(iter(names)) if len(names) == 1 else None
    if single is not None and single not in IONS_WITH_A_TERM:
        single = None
    if pore_class is None and single is not None and not (genes & ion_sets.get(single, set())):
        return "carrier_excluded", None, single
    if pore_class is not None or single is not None:
        return "edge", pore_class or f"single ion ({single})", single
    return "unclassified", None, None


def fmt_moved(moved):
    return "; ".join(f"{b}({TRACKED[b]}) {v:+g}" for b, v in sorted(moved.items()))


def main():
    log = []
    terms = [ROOT, *ION_TERM.values()]
    by_uni, by_gaf, ndesc = go_gene_sets(terms)
    root_set = by_uni[ROOT]
    ion_sets = {ion: by_uni[t] for ion, t in ION_TERM.items()}
    log.append(f"GO descendants (incl. self): {ndesc}")
    log.append(f"GO gene sets (UniProt primary names): " + ", ".join(f"{t} {len(by_uni[t])}" for t in terms))
    log.append(f"GO gene sets (GAF symbol column):      " + ", ".join(f"{t} {len(by_gaf[t])}" for t in terms))
    brain, tpm_of_symbol, n_brain_cols = brain_expressed_symbols()
    log.append(f"GTEx brain columns {n_brain_cols}; symbols with max brain median TPM >= {BRAIN_TPM}: {len(brain)}")

    n, e = load(GRAPH)
    subsystem = dict(zip(n.node_id, n.subsystem))
    names = dict(zip(n.node_id, n.display_name))
    reversible = dict(zip(n.node_id, n.reversible))
    after_c = participants_of(n, e, restore_written=False)
    written = participants_of(n, e, restore_written=True)
    genes_bt, entities, members_bt = catalyst_genes(n, e, build_time=True)
    genes_graph, _, _ = catalyst_genes(n, e, build_time=False)
    reactions = n[n.node_type == "reaction"].node_id.tolist()

    hg_raw = human_gem_ion_participants()
    log.append(f"Human-GEM.xml reactions with an inorganic-ion participant: {len(hg_raw)}")

    rows = []
    for r in reactions:
        src = source_of(r, subsystem.get(r))
        mv_w = moved_by_base(written[r])
        mv_c = moved_by_base(after_c[r])
        g = genes_bt.get(r, set())
        gate = None
        if src == "Human-GEM":
            in_participants = r in hg_raw  # read_human_gem_participants keeps reactions with an inorganic-ion participant
            gate = bool(g & brain)
            tested = in_participants and gate
        elif src in ("Reactome", "curated"):
            tested = True
        else:
            tested = False
        outcome, klass, single = classify(g, mv_w, root_set, ion_sets) if tested else (None, None, None)
        # what the rule would say ignoring the gate / the source restriction (for the near-miss lists)
        outcome_ungated, klass_ungated, _ = classify(g, mv_w, root_set, ion_sets)
        # with the graph's catalyst genes (post-pass additions included)
        outcome_graph, klass_graph, _ = classify(genes_graph.get(r, set()), mv_w, root_set, ion_sets) if tested else (None, None, None)
        rows.append(dict(reaction_id=r, source=src, name=names.get(r), reversible=reversible.get(r), tested=tested,
                         brain_gate=gate, moved_written=fmt_moved(mv_w), moved_after_c=fmt_moved(mv_c),
                         n_moved=len(mv_w), outcome=outcome, pore_class=klass,
                         outcome_ignoring_gate=outcome_ungated, class_ignoring_gate=klass_ungated,
                         outcome_graph_catalysts=outcome_graph, class_graph_catalysts=klass_graph,
                         catalyst_genes=", ".join(sorted(g)), go_0005216=", ".join(sorted(g & root_set)),
                         n_catalysts=len(g)))
    table = pd.DataFrame(rows)
    table.to_csv(OUT / "recount_all_reactions.csv", index=False)

    # ------------------------------------------------ the deleted reactions (in the input graph, not in the output)
    bn, be = load(BASE)
    deleted = sorted(set(bn[bn.node_type == "reaction"].node_id) - set(n.node_id))
    b_parts = participants_of(bn, be, restore_written=False)
    b_genes, _, _ = catalyst_genes(bn, be, build_time=True)
    deleted_rows = []
    for r in deleted:
        mv = moved_by_base(b_parts[r])
        g = b_genes.get(r, set())
        outcome, klass, _ = classify(g, mv, root_set, ion_sets)
        deleted_rows.append(dict(reaction_id=r, name=dict(zip(bn.node_id, bn.display_name)).get(r), moved=fmt_moved(mv),
                                 catalysts=", ".join(sorted(g)), brain_gate=bool(g & brain), outcome=outcome, pore_class=klass))
    pd.DataFrame(deleted_rows).to_csv(OUT / "recount_deleted_reactions.csv", index=False)

    # ------------------------------------------------ cross-check: graph Human-GEM ion participants vs raw SBML
    hg_mismatch = []
    for r, raw_rows in hg_raw.items():
        if r not in written:
            continue
        raw_ion = sorted((ro, b, l, st) for ro, b, l, st in raw_rows if b in INORGANIC)
        g_ion = sorted((ro, b, l, st) for ro, b, l, st, _ in written[r] if b in INORGANIC)
        if raw_ion != g_ion:
            hg_mismatch.append((r, raw_ion, g_ion))
    log.append(f"Human-GEM reactions whose graph ion participants (as written) differ from the raw SBML: {len(hg_mismatch)}")
    for item in hg_mismatch[:20]:
        log.append(f"  {item}")

    # ------------------------------------------------ graph's own conductance edges
    df = e[(e.relation_type == "driving_force") & (e.target_id == "VM_c")]
    graph_pores = df[df.source_id.isin(set(reactions))]
    edges_of = {s: (sg, w, ev) for s, sg, w, ev in zip(graph_pores.source_id, graph_pores.sign, graph_pores.weight, graph_pores.evidence_source)}

    mine = table[table.outcome == "edge"]
    log.append(f"RECOUNT pore reactions (edge): {len(mine)}; by source {mine.source.value_counts().to_dict()}")
    log.append(f"RECOUNT by class {mine.pore_class.value_counts().to_dict()}")
    log.append(f"RECOUNT carriers_excluded: {(table.outcome == 'carrier_excluded').sum()}; unclassified: {(table.outcome == 'unclassified').sum()}")
    log.append(f"GRAPH driving_force edges from reactions into VM_c: {len(graph_pores)}")

    build = pd.read_csv(S / "pore_reactions.csv")
    carriers = pd.read_csv(S / "pore_carriers_excluded.csv")
    uncl = pd.read_csv(S / "pores_unclassified.csv")
    summary = json.loads((GRAPH / "neuronal_variant_summary.json").read_text())

    def ids_of(lines):
        return {line.split(" ")[0] for line in lines}

    sets = {
        "recount_edge": set(mine.reaction_id),
        "graph_edge": set(graph_pores.source_id),
        "csv_pore": set(build.reaction_id),
        "recount_carrier": set(table[table.outcome == "carrier_excluded"].reaction_id),
        "csv_carrier": set(carriers.reaction_id),
        "summary_carrier": ids_of(summary["excluded_by_the_ion_matched_test"]),
        "recount_unclassified": set(table[table.outcome == "unclassified"].reaction_id),
        "csv_unclassified": set(uncl.reaction_id),
        "summary_unclassified": ids_of(summary["pores_without_a_conductance_edge"]),
    }
    comparisons = {}
    for a, b in (("recount_edge", "csv_pore"), ("recount_edge", "graph_edge"), ("csv_pore", "graph_edge"),
                 ("recount_carrier", "csv_carrier"), ("recount_carrier", "summary_carrier"),
                 ("recount_unclassified", "csv_unclassified"), ("recount_unclassified", "summary_unclassified")):
        comparisons[f"{a} - {b}"] = sorted(sets[a] - sets[b])
        comparisons[f"{b} - {a}"] = sorted(sets[b] - sets[a])
    for k, v in comparisons.items():
        log.append(f"{k}: {v}")

    # class agreement with the CSV and with the graph edge evidence
    class_diff = []
    for r, k in zip(mine.reaction_id, mine.pore_class):
        brow = build[build.reaction_id == r]
        if len(brow) and brow.pore_class.iloc[0] != k:
            class_diff.append((r, k, brow.pore_class.iloc[0]))
    log.append(f"class disagreements recount vs CSV: {class_diff}")

    # reactions where the graph's catalysts (post-pass additions) would change the outcome
    changed = table[table.tested & (table.outcome.fillna("") != table.outcome_graph_catalysts.fillna(""))]
    log.append(f"tested reactions whose outcome changes with the graph's catalyst genes (post-pass members): {changed.reaction_id.tolist()}")
    diffgenes = [(r, sorted(genes_graph[r] - genes_bt.get(r, set()))) for r in genes_graph if genes_graph[r] != genes_bt.get(r, set())]
    log.append(f"reactions whose graph catalyst genes differ from build-time: {[d for d in diffgenes if d[1]]}")

    # near misses
    gated = table[(table.source == "Human-GEM") & ~table.tested & table.outcome_ignoring_gate.notna()]
    gated.to_csv(OUT / "recount_gated_out_human_gem.csv", index=False)
    log.append(f"Human-GEM reactions passing the GO:0005216 test but kept out of the pore test (no brain-expressed catalyst, or no inorganic ion in the SBML): {len(gated)}; outcome if they had been tested {gated.outcome_ignoring_gate.value_counts().to_dict()}")
    other = table[(table.source == "other") & table.outcome_ignoring_gate.notna()]
    log.append(f"reactions of no tested source that would pass: {other.reaction_id.tolist()}")

    # write the log and the sets
    (OUT / "recount_sets.json").write_text(json.dumps({k: sorted(v) for k, v in sets.items()} | {"comparisons": comparisons,
                                                       "class_disagreements": class_diff}, indent=1))
    (OUT / "recount_log.txt").write_text("\n".join(log) + "\n")
    print("\n".join(log))
    # carry the per-gene GO difference between the two symbol routes for the pore genes
    only_uni = sorted(by_uni[ROOT] - by_gaf[ROOT])
    only_gaf = sorted(by_gaf[ROOT] - by_uni[ROOT])
    print(f"GO:0005216 only via UniProt mapping: {only_uni}")
    print(f"GO:0005216 only via GAF symbol: {only_gaf}")
    json.dump({"edges_of": {k: list(v) for k, v in edges_of.items()}}, open(OUT / "graph_conductance_edges.json", "w"), indent=1)


if __name__ == "__main__":
    main()
