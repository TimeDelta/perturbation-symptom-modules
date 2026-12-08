"""Print reactants, products, modifiers and notes of named Reactome reactions from SBML exports (P2 pass, 8 Dec 2026).
Usage: python read_reactome_reactions.py <dir of *.sbml> <numeric id> [...]"""
import glob, re, sys
import xml.etree.ElementTree as ET
NS = "{http://www.sbml.org/sbml/level3/version1/core}"
want, done = set(sys.argv[2:]), set()
for f in sorted(glob.glob(sys.argv[1] + "/*.sbml")):
    root = ET.parse(f).getroot()
    sp = {s.get("id"): s.get("name") for s in root.iter(NS + "species")}
    for r in root.iter(NS + "reaction"):
        m = re.search(r"(\d+)$", r.get("id"))
        if m and m.group(1) in want and m.group(1) not in done:
            done.add(m.group(1))
            print("==", f.split("/")[-1], r.get("id"), "|", r.get("name"), "| reversible", r.get("reversible"))
            for tag in ("listOfReactants", "listOfProducts", "listOfModifiers"):
                l = r.find(NS + tag)
                for x in (l if l is not None else []):
                    print("   ", tag[6:], x.get("stoichiometry"), sp.get(x.get("species")), x.get("species"), x.get("id"))
            notes = r.find(NS + "notes")
            if notes is not None:
                print("    notes:", " ".join("".join(notes.itertext()).split()))
