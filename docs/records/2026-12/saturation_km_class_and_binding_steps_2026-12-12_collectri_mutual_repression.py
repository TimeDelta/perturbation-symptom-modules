"""Mutually repressing gene pairs in the pinned CollecTRI input, read with the build's own sign rule (pass SAT-C).

This counts an INPUT file, not a graph: no v5 graph exists on this machine (12 December 2026), and the build later
drops factors the expression sources place nowhere (decision 9.76) and may change edges in other ways. Read-only.
Run from the worktree root: PYTHONPATH=. python <this file> <path to collectri_interactions.tsv>
"""
import csv
import hashlib
import sys

from mechanistic_pathway_learning.graph.build_physiology_graph import expand_complex, interaction_sign

path = sys.argv[1]
print("file", path, "sha256", hashlib.sha256(open(path, "rb").read()).hexdigest())
sign_of: dict[tuple[str, str], set[float]] = {}
with open(path, encoding="utf-8") as handle:
    for row in csv.DictReader(handle, delimiter="\t"):
        _, sign = interaction_sign(row)
        sign = sign if sign != 0.0 else 1.0  # as build_transcription_layer does
        for source in expand_complex(row["source_genesymbol"]):
            for target in expand_complex(row["target_genesymbol"]):
                if source != target:
                    sign_of.setdefault((source, target), set()).add(sign)
edges = len(sign_of)
negative = {pair for pair, signs in sign_of.items() if signs == {-1.0}}
mixed = sum(1 for signs in sign_of.values() if len(signs) > 1)
both_ways = {tuple(sorted(pair)) for pair in sign_of if (pair[1], pair[0]) in sign_of}
mutual = sorted({tuple(sorted(pair)) for pair in negative if (pair[1], pair[0]) in negative})
print("directed gene pairs", edges, "| only negative", len(negative), "| both signs recorded", mixed)
print("pairs regulated in both directions", len(both_ways), "| mutually negative pairs", len(mutual))
for a, b in mutual:
    print("  ", a, "<-|->", b)
