"""Count report ids carried by more than one row in each cross-species builder, every human gene on the graph."""
from collections import Counter
from pathlib import Path
from mechanistic_pathway_learning.evidence import cross_species_reports as species
from mechanistic_pathway_learning.evidence import mgi_mouse_phenotypes as mgi
from mechanistic_pathway_learning.evidence.impc_knockout_phenotypes import VALIDITY_READ_BY_DEFAULT, VALIDITY_READ_WITH_WEAK, read_crosswalk

raw = Path("data/raw")
orthology = raw / "alliance/ORTHOLOGY-ALLIANCE_COMBINED.tsv.gz"
crosswalk = species.read_species_crosswalk()
validities = VALIDITY_READ_WITH_WEAK + species.SEPARATE_VALIDITY_CLASSES

def report(name, rows):
    ids = Counter(row["report_id"] for row in rows)
    duplicated = {report_id: n for report_id, n in ids.items() if n > 1}
    conflicting = 0
    by_id = {}
    for row in rows:
        by_id.setdefault(row["report_id"], set()).add(row["report_value"])
    conflicting = sum(1 for values in by_id.values() if len(values) > 1)
    print(f"{name}: rows {len(rows)}, ids {len(ids)}, duplicated ids {len(duplicated)}, extra rows {sum(n - 1 for n in duplicated.values())}, ids with both values {conflicting}; e.g. {next(iter(duplicated), None)}")

rat = species.read_one_to_one_orthologs(orthology, "rat")
node_of_symbol = {human: f"gene:{human}" for _, (_, _, human) in rat.items()}
names, children = mgi.read_mp_ontology(raw / "mgi/mp.obo")
rows, _ = species.build_rgd_rat(raw / "rgd/rattus_genes_mp", rat, node_of_symbol, read_crosswalk(Path("configs/impc_symptom_crosswalk_fine.csv")), children,
                                mgi.read_descendant_exclusions(), names, VALIDITY_READ_BY_DEFAULT)
report("RGD-rat", rows)
fish = species.read_one_to_one_orthologs(orthology, "zebrafish")
node_of_symbol = {human: f"gene:{human}" for _, (_, _, human) in fish.items()}
rows, _ = species.build_zfin(raw / "zfin/phenotype_fish.txt", species.read_fish_components(raw / "zfin/fish_components_fish.txt"), fish, node_of_symbol, crosswalk, validities)
for source in ("ZFIN-mutant", "ZFIN-morpholino"):
    report(source, [row for row in rows if row["source"] == source])
worm = species.read_one_to_one_orthologs(orthology, "worm")
node_of_symbol = {human: f"gene:{human}" for _, (_, _, human) in worm.items()}
rows, _ = species.build_wormbase(raw / "wormbase/phenotype_association.WS298.wb", worm, node_of_symbol, crosswalk, validities)
for source in ("WormBase-variation", "WormBase-RNAi"):
    report(source, [row for row in rows if row["source"] == source])
fly = species.read_one_to_one_orthologs(orthology, "fly")
node_of_symbol = {human: f"gene:{human}" for _, (_, _, human) in fly.items()}
rows, _ = species.build_flybase(raw / "flybase/genotype_phenotype_data_fb_2026_03.tsv.gz", fly, node_of_symbol, crosswalk, species.read_drivers(), validities)
for source in ("FlyBase-classical", "FlyBase-RNAi"):
    report(source, [row for row in rows if row["source"] == source])
