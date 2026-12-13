"""Does crosswalk_term_map reach one MP term twice inside one crosswalk row, and does build_reports then emit duplicate rows?"""
from collections import Counter
from pathlib import Path
from mechanistic_pathway_learning.evidence import mgi_mouse_phenotypes as mgi
from mechanistic_pathway_learning.evidence import impc_knockout_phenotypes as impc

names, children = mgi.read_mp_ontology(Path("data/raw/mgi/mp.obo"))
crosswalk = impc.read_crosswalk(Path("configs/impc_symptom_crosswalk_fine.csv"))
exclusions = mgi.read_descendant_exclusions()
term_map, _ = mgi.crosswalk_term_map(crosswalk, impc.VALIDITY_READ_BY_DEFAULT, children, exclusions)
repeated = {term: Counter((row.symptom, row.relation) for row, _ in entries) for term, entries in term_map.items()}
repeated = {term: {key: n for key, n in counter.items() if n > 1} for term, counter in repeated.items()}
repeated = {term: value for term, value in repeated.items() if value}
print("terms reached more than once by one crosswalk row:", len(repeated))
for term, value in list(repeated.items())[:8]:
    print("  ", term, names.get(term), value, [crosswalk_term for _, crosswalk_term in term_map[term]])
# end to end on the MGI files
alleles = mgi.read_alleles(Path("data/raw/mgi/MGI_PhenotypicAllele.rpt"))
mouse_to_human = impc.mouse_to_human_symbols(Path("data/raw/hgnc/hgnc_complete_set.txt"))
node_of_symbol = {symbol: f"gene:{symbol}" for symbol in mouse_to_human.values()}
loads = mgi.read_screen_loads()
for origin in ("literature", "screen"):
    rows, _, counts = mgi.build_reports(mgi.read_genotype_annotations(Path("data/raw/mgi/MGI_PhenoGenoMP.rpt")), alleles, mouse_to_human, node_of_symbol, crosswalk,
                                        children, exclusions, names, loads, origin)
    ids = Counter(row["report_id"] for row in rows)
    duplicated = {report_id: n for report_id, n in ids.items() if n > 1}
    print(origin, "rows:", len(rows), "distinct report ids:", len(ids), "ids carried by more than one row:", len(duplicated), "extra rows:", sum(n - 1 for n in duplicated.values()))
    print("   example:", next(iter(duplicated), None))
