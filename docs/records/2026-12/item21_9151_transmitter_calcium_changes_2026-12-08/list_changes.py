"""List the Human-GEM reactions that differ between the pin (v2.0.1) and v2.1.1, for decision 9.151 step (3).

Written 8 December 2026 by the P2 Fable pass (engineering; the reading of its output is in the record beside it).
Reads the two releases' model/Human-GEM.yml and v2.1.1's model/reactions.tsv (the rxnRetired column), and writes:
  removed.tsv   every reaction id in v2.0.1 and not in v2.1.1, with its equation, gene rule, the name-list hits and
                the v2.1.1 reaction(s) whose rxnRetired names it (its "twin"), each with equation and gene rule
  changed.tsv   every reaction in both whose participants, bounds or gene rule differ AND that touches a name list
  added.tsv     every reaction new in v2.1.1 that touches a name list
  counts.txt    the counts under the transmitter list and under each ion separately
The two name lists are those of row 9.151 / brief P2: NEVER_CURRENCY_NAMES matched by normalised_names
(mechanistic_pathway_learning/graph/tag_currency_metabolites.py) on the metabolite's display name, and the ions of
IONS_WITH_A_CONDUCTANCE_TERM by Human-GEM base id (MAM02144, v2.0.1's second chloride, is reported separately).
Usage: PYTHONPATH=. python list_changes.py <v2.0.1 model dir> <v2.1.1 model dir> <out dir>
"""
import csv
import re
import sys
from collections import OrderedDict
from pathlib import Path

from mechanistic_pathway_learning.graph.tag_currency_metabolites import NEVER_CURRENCY_NAMES, normalised_names

ION_BASE_IDS = {"MAM02519": "Na+", "MAM02200": "K+", "MAM01413": "Ca2+", "MAM01442": "Cl-", "MAM02144": "Cl- (MAM02144)"}


def read_model(path):
    """A line parser for Human-GEM.yml's two lists; returns (metabolite name by id, reaction dict by id)."""
    mets, rxns = {}, OrderedDict()
    section, cur, in_mets, in_list = None, None, False, None
    for line in Path(path).read_text().splitlines():
        if re.match(r"^- (\w+):", line):
            section = re.match(r"^- (\w+):", line).group(1)
            cur = None
            continue
        if section not in ("metabolites", "reactions"):
            continue
        if line.startswith("  - !!omap"):
            cur = {"metabolites": OrderedDict(), "subsystem": []}
            in_mets, in_list = False, None
            continue
        if cur is None:
            continue
        m = re.match(r"^    - (\w+):\s?(.*)$", line)
        if m:
            key, value = m.group(1), m.group(2).strip()
            in_mets, in_list = (key == "metabolites"), (key if value == "" and key != "metabolites" else None)
            if key == "id":
                cur["id"] = value
                (mets if section == "metabolites" else rxns)[value] = cur
            elif key not in ("metabolites",) and value != "":
                cur[key] = value.strip('"')
            continue
        m = re.match(r"^      - (\S+): (\S+)$", line)
        if m and in_mets:
            cur["metabolites"][m.group(1)] = float(m.group(2))
            continue
        m = re.match(r"^      - (.*)$", line)
        if m and in_list:
            cur.setdefault(in_list, [])
            if isinstance(cur[in_list], list):
                cur[in_list].append(m.group(1))
    return {i: d.get("name", "") for i, d in mets.items()}, rxns


def equation(rxn, names):
    def side(sign):
        parts = []
        for met, coef in rxn["metabolites"].items():
            if coef * sign > 0:
                c = abs(coef)
                parts.append(("" if c == 1 else f"{c:g} ") + f"{names.get(met, met)}[{met[-1]}]")
        return " + ".join(parts)
    lb, ub = float(rxn.get("lower_bound", 0)), float(rxn.get("upper_bound", 0))
    arrow = "<=>" if lb < 0 < ub else ("->" if ub > 0 else ("<-" if lb < 0 else "(blocked)"))
    return f"{side(-1)} {arrow} {side(1)}"


def hits(rxn, names):
    out = set()
    for met in rxn["metabolites"]:
        if normalised_names(names.get(met, "")) & NEVER_CURRENCY_NAMES:
            out.add("T:" + names[met])
        if met[:-1] in ION_BASE_IDS:
            out.add("I:" + ION_BASE_IDS[met[:-1]])
    return sorted(out)


def main(old_dir, new_dir, out_dir):
    out = Path(out_dir)
    old_names, old = read_model(Path(old_dir) / "Human-GEM.yml")
    new_names, new = read_model(Path(new_dir) / "Human-GEM.yml")
    retired_into = {}
    with open(Path(new_dir) / "reactions.tsv") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            for token in re.split(r"[;,\s]+", row.get("rxnRetired") or ""):
                token = token.strip()
                if token:
                    retired_into.setdefault(token, []).append(row["rxns"])
    removed = [i for i in old if i not in new]
    added = [i for i in new if i not in old]

    def twins(rid):
        return sorted(set(retired_into.get(rid, []) + retired_into.get(rid.replace("MAR", "HMR_"), [])) - {rid})

    with open(out / "removed.tsv", "w", newline="") as handle:
        w = csv.writer(handle, delimiter="\t")
        w.writerow(["id", "name", "hits", "equation_v2.0.1", "genes_v2.0.1", "subsystem", "rxnFrom", "twins",
                    "twin_equations_v2.1.1", "twin_genes_v2.1.1", "twin_existed_in_v2.0.1", "twin_changed"])
        for rid in removed:
            r, tw = old[rid], twins(rid)
            w.writerow([rid, r.get("name", ""), ";".join(hits(r, old_names)), equation(r, old_names),
                        r.get("gene_reaction_rule", ""), ";".join(r.get("subsystem", [])), r.get("rxnFrom", ""),
                        ";".join(tw),
                        " || ".join(equation(new[t], new_names) for t in tw if t in new),
                        " || ".join(new[t].get("gene_reaction_rule", "") for t in tw if t in new),
                        ";".join(str(t in old) for t in tw),
                        ";".join(str(t in old and differs(old[t], new[t])) for t in tw if t in new)])
    changed_rows = []
    for rid in old:
        if rid in new and differs(old[rid], new[rid]):
            h = sorted(set(hits(old[rid], old_names)) | set(hits(new[rid], new_names)))
            if h:
                what = []
                if old[rid]["metabolites"] != new[rid]["metabolites"]:
                    what.append("participants")
                if (old[rid].get("lower_bound"), old[rid].get("upper_bound")) != (new[rid].get("lower_bound"), new[rid].get("upper_bound")):
                    what.append("bounds")
                if old[rid].get("gene_reaction_rule", "") != new[rid].get("gene_reaction_rule", ""):
                    what.append("genes")
                changed_rows.append([rid, old[rid].get("name", ""), ";".join(h), "+".join(what),
                                     equation(old[rid], old_names), equation(new[rid], new_names),
                                     old[rid].get("gene_reaction_rule", ""), new[rid].get("gene_reaction_rule", ""),
                                     ";".join(retired_absorbed(rid, new_dir))])
    with open(out / "changed.tsv", "w", newline="") as handle:
        w = csv.writer(handle, delimiter="\t")
        w.writerow(["id", "name", "hits", "what", "equation_v2.0.1", "equation_v2.1.1", "genes_v2.0.1", "genes_v2.1.1", "absorbs"])
        w.writerows(changed_rows)
    added_rows = [[rid, new[rid].get("name", ""), ";".join(hits(new[rid], new_names)), equation(new[rid], new_names),
                   new[rid].get("gene_reaction_rule", "")] for rid in added if hits(new[rid], new_names)]
    with open(out / "added.tsv", "w", newline="") as handle:
        w = csv.writer(handle, delimiter="\t")
        w.writerow(["id", "name", "hits", "equation_v2.1.1", "genes_v2.1.1"])
        w.writerows(added_rows)

    def tally(rows_hits):
        t = {}
        for h in rows_hits:
            keys = set("transmitter (any)" if x.startswith("T:") else x[2:] for x in h)
            for k in keys:
                t[k] = t.get(k, 0) + 1
            t["any list"] = t.get("any list", 0) + (1 if keys else 0)
        return t
    lines = [f"v2.0.1 reactions {len(old)}, v2.1.1 reactions {len(new)}",
             f"removed (in v2.0.1, not in v2.1.1): {len(removed)}; with a twin by rxnRetired: {sum(1 for r in removed if twins(r))}",
             f"added (in v2.1.1 only): {len(added)}",
             f"changed (participants, bounds or gene rule), all: {sum(1 for r in old if r in new and differs(old[r], new[r]))}",
             "removed, by list: " + repr(sorted(tally([hits(old[r], old_names) for r in removed]).items())),
             "changed, by list: " + repr(sorted(tally([row[2].split(';') for row in changed_rows]).items())),
             "added, by list: " + repr(sorted(tally([row[2].split(';') for row in added_rows]).items()))]
    (out / "counts.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


_ABSORB = {}


def retired_absorbed(rid, new_dir):
    if not _ABSORB:
        with open(Path(new_dir) / "reactions.tsv") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                _ABSORB[row["rxns"]] = [t for t in re.split(r"[;,\s]+", row.get("rxnRetired") or "") if t and t.replace("HMR_", "MAR") != row["rxns"]]
    return _ABSORB.get(rid, [])


def differs(a, b):
    return (a["metabolites"] != b["metabolites"] or a.get("lower_bound") != b.get("lower_bound")
            or a.get("upper_bound") != b.get("upper_bound") or a.get("gene_reaction_rule", "") != b.get("gene_reaction_rule", ""))


if __name__ == "__main__":
    main(*sys.argv[1:4])
