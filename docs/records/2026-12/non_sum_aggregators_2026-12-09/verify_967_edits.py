"""Proposed edits to draft rows 9.167 v3 and 9.168 and the 9.81 pointer, as exact old/new pairs. Each old fragment
must occur exactly once in the draft as it stands; the edits are applied in order to copies in this scratch folder
(verify_967_applied_*.txt), never to the drafts or the repository, and the result is put through the three checks of
tests/test_decision_log_integrity.py.

Run: python -I verify_967_edits.py <worktree root> <scratch dir>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
SCRATCH = Path(sys.argv[2])

LINE_LENGTH_CEILING = 19_000
INLINE_CODE = re.compile(r"`[^`]*`")
EXPONENT_OPERATOR = re.compile(r"\s\*\*\s")
UNESCAPED_PIPE = re.compile(r"(?<!\\)\|")


def markers(line: str) -> int:
    return EXPONENT_OPERATOR.sub(" ", INLINE_CODE.sub("x", line)).count("**")


def cells(line: str) -> int:
    return len(UNESCAPED_PIPE.split(line.strip().strip("|")))


EDITS_167 = [
    # E1: (2)'s "narrows 37f (4)" made conditional and marked as the session's.
    ("E1a",
     "37f (1) does not ask for saturation at every node, so this is within it, but it narrows 37f (4), whose \"none where no ceiling exists\" is for nodes whose measurements show none: a node with nothing sourced would otherwise take the learned fallback.",
     "(2) fits 37f (1), which does not ask for saturation at every node. If 37f (4) stays (asked above), (2) narrows it, on the session's reading: 37f (4)'s \"none where no ceiling exists\" is for nodes whose measurements show none, so an integrator node with nothing sourced would otherwise take the learned fallback."),
    # E1: the Related sentence no longer claims what (2) and the plan contradict.
    ("E1b",
     "37f and item 40 (6), which restates 37f (1) to (6), read without changing a registered sentence;",
     "37f and item 40 (6), which restates 37f (1) to (6): this row changes no registered sentence, but once built, (2)'s narrowing of 37f (4), if 37f (4) stays, and the plan's constant per edge, which 37f does not register (its `[P 13]` is the headroom of each node), may need an amendment (the session's reading; open);"),
    # E2: what (2) means for a pool, and the floor, marked as the session's readings.
    ("E2",
     "For a pool, no saturating map sits on the flux edges into it, while its edges into its consumers keep theirs.",
     "If a pool is what the owner meant, the session reads (2) as no saturating map on the flux edges into it, while its edges into its consumers keep theirs."),
    ("E2b",
     "The floor at -1 still applies at these nodes.",
     "The session reads 37f (2)'s floor at -1 as not a saturation, so it still applies at these nodes."),
    # E4: the factor-edge sentence leaves 9.167 (it concerns 9.168's unruled operator; it moves there, edit F2).
    ("E4",
     " At a factor edge e is also the slope at rest, so the same sourcing gives the physiological weight there (\"a steady-state gain is an elasticity times a flux share\", `docs/study_sheet.md`).",
     ""),
    # E5: the status cell in the form of 9.160 to 9.166, with the owed work and the open choices the body names.
    ("E5",
     "| ruled 9 December 2026 (the owner), not built: (1) saturation on the edge; (2) none at integrator nodes. (1)'s constants sourced and not learned, by the plan in this row. Open for the owner: what a node's headroom does, and so whether 37f (4) stays; the class for a median Km; (2)'s meaning of an integrator node, and whether it covers the gain range |",
     "| ruled 9 December 2026, not built: (1) saturation on the edge; (2) none at integrator nodes; and, accepted the same day, the plan for (1)'s constants: sourced, not learned; owed by the plan: the Km extraction (engineering), its mapping to edges, resting concentrations per node, and whether a class median predicts Km and which edges are single binding steps (Fable passes); open for the owner: what a node's headroom does, and so whether 37f (4) stays; the class for a median Km; whether an edge with no sourced S0 takes a group value or stays linear; which nodes (2)'s integrator nodes are, and whether the acceptance covers the loop gain reaching one; whether the plan and (2) need an amendment of 37f |"),
    # E6: the session's readings restated against the plan, numbered, in plainer words.
    ("E6",
     "37f (3)'s sourced headroom per node no longer bends the node's sum, so either it constrains the constants of the node's saturable in-edges (exactly, e = H / (1 + H), only for a node whose one rising input is a Michaelis-Menten edge with the gain inside the map) or it is kept as a ceiling on the node beside the edge maps; under the plan below no learned constant sits on an edge, so 37f (4)'s learned fallback per relation type does not attach to edges, and whether it stays turns on whether the node keeps a ceiling; and 9.81's owed count 2 (the pairs at which each operator fires) then counts the ceiling on edges, not on nodes (`experiments/measure_saturation_counts.py`).",
     "(i) 37f (3)'s sourced headroom per node is no longer a map on the node's summed input. Either it ties to the constant of the node's saturating in-edge (exactly e = H / (1 + H), but only where the node's one rising input is a Michaelis-Menten edge with its gain inside the map), and since the plan below sources that constant from K and S0, the headroom would then check it; or it stays as a ceiling on the node beside the edge maps. (ii) Under the plan below no learned constant sits on an edge, so 37f (4)'s learned fallback per relation type cannot move to the edges, and whether it stays turns on whether the node keeps a ceiling. (iii) 9.81's owed count 2 (the pairs at which each operator fires; `experiments/measure_saturation_counts.py` counts the floor and the ceiling at nodes) would count the edge maps at edges, and the ceiling at nodes only if the node keeps one."),
    # E7: note (3)'s line about unannotated edges taken out of the "Not ruled" list.
    ("E7",
     "`targets` and `binds` already saturated through occupancy at the input), and its line that unannotated edges keep the relation's shared linear gain, which the plan below keeps for an edge whose S0 is not sourced.",
     "`targets` and `binds` already saturated through occupancy at the input). Note (3)'s line that unannotated edges keep the relation's shared linear gain is taken up by the plan below for an edge whose S0 is not sourced; an edge whose K alone is missing takes a class median instead."),
    # E8: the headline names the third thing the row records as accepted.
    ("E8",
     "two choices that 37f's saturation left open (the owner, 9 December 2026).**",
     "two choices that 37f's saturation left open; and an edge's saturation constant is sourced, not learned (the owner, 9 December 2026).**"),
    # E9: K named as 9.81 note (3) names it.
    ("E9",
     "splits into K, the binding constant of one ligand at one protein,",
     "splits into K, the saturation constant (Km, Ka or Ki) of one ligand at one protein,"),
    # E10, E11: the class median tied to its owed check; the S0 group value in plainer words.
    ("E10",
     "Where K is not sourced, a sourced class median stands in, 37h's pattern without its learned per-pair offset, the class not yet defined; where S0 is not sourced, the edge stays linear unless the owner rules a group value, with the error of the spread within the group stated.",
     "Where K is not sourced, a sourced class median stands in (37h's pattern without its learned per-pair offset); the class is not yet defined, and whether a median predicts Km well enough is owed below. Where S0 is not sourced, the edge stays linear, unless the owner rules a value for a group, stated with how far the sourced values within the group spread."),
    # E12: the gain-range sentence.
    ("E12",
     "**Not read in either way:** exact adaptation also needs the loop's gains to reach one; the owner's words name the integrator half and not that gain range, which the analysis's summary joined to it, and whether the acceptance covers it is asked.",
     "**Left open, and not read in:** exact adaptation needs, besides an integrator, a loop gain that reaches one. The analysis's summary put the two together; the owner's words accept the integrator half and do not mention the gain, and whether their acceptance covers the gain is asked."),
    # E13: the three kinds of integrator in plainer words.
    ("E13",
     "the repository's words fit three kinds of node: a node on a loop of gain one (the analysis's two-node device); a pool whose every sink is in the graph (typed candidates: metabolite-kind nodes with a consumption in-edge, currency nodes excluded;",
     "the repository's words and the analysis's fit three kinds of node: a node on a feedback loop whose gain is exactly one (the analysis's two-node example); a pool whose every sink is in the graph (typed candidates: metabolite-kind nodes with an in-edge that consumes them, such as `depletes_substrate`, currency nodes excluded;"),
    # E14: the session's proposal of message 8 in full, with "factor edges" glossed and the gain's index as the study sheet has it.
    ("E14",
     "after the session proposed reading the existing gain per relation and cell class as the constant at factor edges:",
     "after the session proposed sourced constants where they exist and, elsewhere, the existing gain per relation and channel read as the constant at the edges a product multiplies (9.168's factor edges):"),
    # E15: where the analysis is.
    ("E15",
     "the session's settle-point analysis of 8 December 2026:",
     "the session's settle-point analysis of 8 December 2026 (scratch reports, not in the repository):"),
]

EDITS_168 = [
    # F1: the group-learned framing qualified by 9.167's later plan (body and status).
    ("F1a",
     "a constant sourced for one edge may be held on that edge, and an unsourced one is learned once for a group of edges.",
     "a constant sourced for one edge may be held on that edge, and an unsourced one could be learned once for a group of edges. (Later the same day, for the saturation constants of 9.167's edge maps, which are the factors here, the owner accepted a plan that learns none: see 9.167.)"),
    ("F1b",
     "group-learned values are allowed.",
     "group-learned values are allowed, but not for the saturation constants, which 9.167's plan sources."),
    # F2: the session's option B, which the owner answered, replaced by the factor-edge sentence moved from 9.167.
    ("F2",
     "Read as each factor edge's elasticity, the existing gain per relation and channel needs no second parameter there.",
     "A factor's slope at rest is its edge's elasticity e, which 9.167's plan sources per edge, so where e is sourced the factor needs no learned parameter (the session's earlier reading, the existing gain per relation and channel as e, is the one the owner answered in 9.167); e is the elasticity half of the study sheet's \"a steady-state gain is an elasticity times a flux share\" (`docs/study_sheet.md`)."),
    # F3: the session's reading of "by type" taken out of the owner's framing.
    ("F3",
     "each node's operator is specified by type, read from the node's kind and the relation types of its in-edges, and is not learned;",
     "each node's operator is specified by type (on the session's reading, from the node's kind and the relation types of its in-edges) and is not learned;"),
    # F4: the analysis's labels named as such.
    ("F4",
     "open choices O4 (physiological edge weights) and O6 (absolute occupancy), which come first;",
     "the settle-point analysis's open choices O4 (physiological edge weights) and O6 (absolute occupancy), which come first;"),
    # F5: the order of the messages.
    ("F5",
     "After ruling 9.167 the owner asked:",
     "In the message that accepted 9.167 (1) and (2), the owner asked:"),
    # F6: the overlap with 9.167's owed passes.
    ("F6",
     "each edge's Km and S0, and how far",
     "each edge's Km and S0 (owed under 9.167's plan), and how far"),
    # F7: plainer word for "bends".
    ("F7",
     "adds its inputs and then bends the sum,",
     "adds its inputs and then applies one saturating map to the sum,"),
]

POINTER_OLD = "saturation on the edge and none at integrator nodes, ruled by the owner; recorded as 9.167. |"
POINTER_NEW = ("saturation on the edge and none at integrator nodes, ruled by the owner, with a plan for each edge's "
               "constant (sourced, not learned) that takes up note (3)'s per-edge list; recorded as 9.167. |")


def apply(name: str, line: str, edits) -> str:
    for tag, old, new in edits:
        count = line.count(old)
        print(f"  {name} {tag}: old fragment occurs {count} time(s){'' if count == 1 else '  <-- NOT UNIQUE/MISSING'}")
        if count == 1:
            line = line.replace(old, new)
    return line


def report(name: str, line: str) -> None:
    m = markers(line)
    print(f"  {name}: length {len(line)} ({'ok' if len(line) <= LINE_LENGTH_CEILING else 'OVER'}), markers {m} "
          f"({'paired' if m % 2 == 0 else 'UNPAIRED'}), cells {cells(line)} ({'ok' if cells(line) == 3 else 'WRONG'}), "
          f"the word: {re.findall(r'(?i)drug', line) or 'absent'}")


d167 = (SCRATCH / "draft_row_9_167_v3.txt").read_text(encoding="utf-8").splitlines()
row167, pointer_tail = d167[0], d167[3]
row168 = (SCRATCH / "draft_row_9_168.txt").read_text(encoding="utf-8").splitlines()[0]

print("== 9.167 v3")
new167 = apply("9.167", row167, EDITS_167)
report("9.167 applied", new167)
print("== 9.168")
new168 = apply("9.168", row168, EDITS_168)
report("9.168 applied", new168)

print("== 9.81 pointer")
log = (ROOT / "docs" / "open_decisions.md").read_text(encoding="utf-8")
row981 = next(l for l in log.splitlines() if l.startswith("| 9.81 |"))
anchor = "moves the withdrawal to the commit that puts saturation inside the loop. |"
new_tail = pointer_tail.replace(POINTER_OLD, POINTER_NEW)
print(f"  pointer old fragment occurs {pointer_tail.count(POINTER_OLD)} time(s) in the draft pointer")
report("9.81 with the longer pointer", row981.replace(anchor, new_tail))

(SCRATCH / "verify_967_applied_9_167.txt").write_text(new167 + "\n", encoding="utf-8")
(SCRATCH / "verify_967_applied_9_168.txt").write_text(new168 + "\n", encoding="utf-8")
(SCRATCH / "verify_967_applied_9_81_pointer.txt").write_text(new_tail + "\n", encoding="utf-8")
