"""Independent check of F2 on the raw pinned IMPC statistical results (SLW procedure only)."""
from collections import Counter
from pathlib import Path
from mechanistic_pathway_learning.evidence import impc_knockout_phenotypes as impc

crosswalk = impc.read_crosswalk()
sleep_rows = [row for row in crosswalk if "SLW" in row.negative_procedure_codes]
print("crosswalk rows reading SLW:", [(row.symptom, row.mp_term_ids, row.validity) for row in sleep_rows])
tests = impc.collect_tests(impc.read_statistical_results(Path("data/raw/impc/statistical-results-ALL.csv.gz"), {"SLW"}))
significant = {key: record for key, record in tests.items() if record.significant_terms}
print("SLW (gene, zygosity) tests:", len(tests), "with a significant call:", len(significant))
print("terms:", Counter(term for record in significant.values() for term in record.significant_terms))
mouse_to_human = impc.mouse_to_human_symbols(Path("data/raw/hgnc/hgnc_complete_set.txt"))
node_of_symbol = {symbol: f"gene:{symbol}" for symbol in mouse_to_human.values()}
rows, counts = impc.build_reports({}, tests, mouse_to_human, node_of_symbol, crosswalk)
print("counts:", counts)
emitted_for_significant = [row for row in rows if tests[(row["source_record_id"], "SLW", row["report_id"].rsplit("|", 1)[1])].significant_terms]
print("sleep negatives emitted:", len(rows), "for knockouts with a significant SLW call:", len(emitted_for_significant))
example = next(row for row in emitted_for_significant if row["perturbation_id"] == "LCP1") if any(row["perturbation_id"] == "LCP1" for row in emitted_for_significant) else emitted_for_significant[0]
print(example["report_id"], "|", example["report_value"], "|", example["model_description"][:220])
# the fine crosswalk
fine = impc.read_crosswalk(Path("configs/impc_symptom_crosswalk_fine.csv"))
rows_fine, counts_fine = impc.build_reports({}, tests, mouse_to_human, node_of_symbol, fine)
print("fine crosswalk: negatives", counts_fine["negatives"], "blocked", counts_fine["negatives_blocked_by_a_hit"])
