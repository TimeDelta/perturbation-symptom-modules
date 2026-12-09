"""Do IMPC sleep-wake (SLW) negatives get emitted for knockouts with a significant SLW call?"""
import sys
from collections import Counter
from pathlib import Path
from mechanistic_pathway_learning.evidence import impc_knockout_phenotypes as impc

extract = Path(sys.argv[1])
crosswalk = impc.read_crosswalk()
codes = {code for row in crosswalk for code in row.negative_procedure_codes}
tests = impc.collect_tests(impc.read_statistical_results(extract, codes))
slw = {key: record for key, record in tests.items() if key[1] == "SLW"}
significant_slw = {key: record for key, record in slw.items() if record.significant_terms}
print("SLW (gene, zygosity) tests:", len(slw), "with a significant SLW call:", len(significant_slw))
print("terms of those calls:", Counter(term for record in significant_slw.values() for term in record.significant_terms).most_common(5))
mouse_to_human = impc.mouse_to_human_symbols(Path("data/raw/hgnc/hgnc_complete_set.txt"))
node_of_symbol = {symbol: f"gene:{symbol}" for symbol in mouse_to_human.values()}  # every human gene on the graph, to isolate the rule
rows, counts = impc.build_reports({}, tests, mouse_to_human, node_of_symbol, crosswalk)
sleep_negatives = [row for row in rows if row["symptom"] in ("insomnia", "somnolence_or_hypersomnia")]
flagged = [row for row in sleep_negatives if tests[(row["source_record_id"], "SLW", row["report_id"].rsplit("|", 1)[1])].significant_terms]
print("sleep negatives emitted:", len(sleep_negatives), "of them for a knockout with a significant SLW call:", len(flagged))
print("example:", flagged[0]["report_id"] if flagged else None, flagged[0]["model_description"][:200] if flagged else None)
