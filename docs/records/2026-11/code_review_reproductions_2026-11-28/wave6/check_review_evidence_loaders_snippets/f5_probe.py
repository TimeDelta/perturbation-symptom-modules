"""Probe the new DOI pattern against the bibliography and edge cases (read only)."""
import re, sys
from mechanistic_pathway_learning.evidence import record_identifiers as ri

bib = open(sys.argv[1]).read()
dois = re.findall(r"^\s*doi\s*=\s*[{\"]([^}\"]+)[}\"]", bib, flags=re.M | re.I)
print("bib DOIs", len(dois))
old = re.compile(r"\b(10\.\d{4,9}/[^\s;,)\]}<>\"']+)")
cut_old = [d for d in dois if [ri.normalise_doi(m.group(1)) for m in old.finditer(d)] != [ri.normalise_doi(d)]]
cut_new = [d for d in dois if [i.value for i in ri.parse_record_identifiers(d)] != [ri.normalise_doi(d)]]
print("cut by old", len(cut_old), "cut by new", len(cut_new), cut_new[:10])
# trailing-punctuation endings of real DOIs
print("bib DOIs ending in a char that TRAILING_PUNCTUATION strips:", [d for d in dois if d[-1] in ri.TRAILING_PUNCTUATION])
cases = [
    "doi:10.1038/nature12345<br/>PMID:123",
    "<i>doi:10.1038/nature12345</i> PMID:5",
    "10.1175/1520-0442(2000)013<0039:TWSOTN>2.0.CO;2",
    "10.1038/abc (PMID:5)",
    "10.1038/abc(PMID:5)",
    "see (10.1038/abc; PMID 7)",
    "[10.1016/s0022-2275(20)40768-0]",
    "10.1016/s0022-2275(20)40768-0.",
    "10.1002/(sici)1520-6394(1997)6:1<26::aid-da4>3.0.co;2-3;PMID:9",
    "10.1000/xyz(2)",
    "10.1038/a;1-b",
    "PMID:1;10.1/abc;2-3",
]
for case in cases:
    print(repr(case), "->", [str(i) for i in ri.parse_record_identifiers(case)], " old:", [m.group(1) for m in old.finditer(case)])
import time
s = "10.1234/" + "(" * 5000 + "x"
t = time.time(); ri.parse_record_identifiers(s); print("5000 open brackets", round(time.time() - t, 3), "s")
s = "10.1234/" + "<" + "a" * 20000
t = time.time(); ri.parse_record_identifiers(s); print("long unclosed angle", round(time.time() - t, 3), "s")
s = "10.1234/" + "(a" * 5000
t = time.time(); ri.parse_record_identifiers(s); print("alternating", round(time.time() - t, 3), "s")
