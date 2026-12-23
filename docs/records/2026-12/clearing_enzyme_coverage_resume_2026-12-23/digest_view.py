"""Print a compact view of `epmc_wide_digest.txt` for one or more medications, for reading (restart of 23 Dec 2026).

It decides nothing. Per paper it prints the PubMed id, the first author, the title, the journal and year, every
sentence the digest marks `-` (it names the medication and an enzyme token), and those marked `~` (an enzyme token
only) that carry a member-level token (a CYP, UGT, CES, AKR, FMO, SULT, NAT, MAO-A/B, BCHE or PON name), since a
sentence with a family word alone cannot name a gene. Usage: python digest_view.py <medication> [...]
"""
import re, sys
from pathlib import Path
D = Path(__file__).resolve().parent / "epmc_wide_digest.txt"
MEM = re.compile(r"CYP ?\d|P-?450 ?\d|P450 ?I|UGT ?\d|CES-?\d|hCE|AKR\d|FMO\d|SULT\d|NAT[12]\b|MAO-?[AB]|BCHE|BChE|butyrylcholin|"
                 r"pseudocholin|PON\d|paraoxonase|AOX1|CBR\d|carboxylesterase|type [AB]\b", re.I)
want = set(sys.argv[1:]); on = False
for line in D.read_text().splitlines():
    if line.startswith("### "):
        on = line.split()[1] in want
        if on: print(line.replace("| read True status 200 ", ""))
        continue
    if not on: continue
    if line.startswith("  PMID"):
        p = [x.strip() for x in line.split(" | ")]
        print(f" {p[0]} | {p[3].split(',')[0][:22]} | {p[4][:150]} | {p[5] if len(p) > 5 else ''}")
    elif line.startswith("      - "):
        print("   -", line[8:][:330])
    elif line.startswith("      ~ ") and MEM.search(line):
        print("   ~", line[8:][:230])
    elif line.startswith("  hitCount"):
        print(line)
