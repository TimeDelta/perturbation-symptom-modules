"""Print a digest of a saved UniProt TSV answer (P2 pass; engineering). Usage: python uniprot_digest.py <tsv> <chars> [gene,gene]"""
import csv, sys, re
want = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
n = int(sys.argv[2])
for r in csv.DictReader(open(sys.argv[1]), delimiter="\t"):
    if want and r["Gene Names (primary)"] not in want: continue
    print("##", r["Entry"], r["Gene Names (primary)"], "v" + r.get("Entry version", ""))
    for k in ("Function [CC]", "Catalytic activity", "Subcellular location [CC]", "Tissue specificity"):
        t = re.sub(r"\{ECO[^}]*\}", "", r.get(k, "")); t = re.sub(r"Xref=[^;]*;", "", t); t = re.sub(r"Evidence=;?", "", t)
        print("  ", t[:n])
