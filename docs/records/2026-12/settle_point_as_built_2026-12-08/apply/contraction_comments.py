"""Correct the code comments that state the max-norm contraction without the entry-edge exception, and the one that
states item 40 (4)'s stability criterion as it stood before 7 December 2026. Run from the worktree root."""
import pathlib
import sys


def replace_once(path, old, new):
    path = pathlib.Path(path)
    text = path.read_text(encoding="utf-8")
    if text.count(old) != 1:
        sys.exit(f"{path}: expected one occurrence, found {text.count(old)}: {old[:90]!r}")
    path.write_text(text.replace(old, new), encoding="utf-8")


LRE = "mechanistic_pathway_learning/models/linear_response_encoder.py"
RF = "mechanistic_pathway_learning/models/root_finder.py"

# Module docstring: the statement every other comment points to.
replace_once(LRE,
    "gains are bounded by contraction < 1, so the transition is a contraction in the max norm, the fixed point is unique and\n"
    "the iteration converges to it from any start.\n",
    "gains are bounded by contraction < 1, so the transition is a contraction in the max norm, the fixed point is unique and\n"
    "the iteration converges to it from any start. That holds on a graph without entry nodes, or whose entry nodes receive no\n"
    "edge. An entry edge (below) is added outside the normalisation, with a gain in (0, 1) that the clamp does not bound, so a\n"
    "row that holds one can sum to more than the clamp; where an entry node also receives an edge (`sequesters` from a carrier,\n"
    "or the `clears` edges the v5 graph is to carry), a loop from the entry node through its targets back into it can carry\n"
    "more gain than the clamp allows, and the contraction no longer follows from these bounds (found 8 December 2026; not\n"
    "measured on a built graph). A column is still accepted only by its settle test, so a state that does not settle is\n"
    "reported, not returned as settled.\n")

replace_once(LRE,
    "The map is the same, and it is a contraction (the\n"
    "# module docstring), so the two reach the same fixed point;",
    "The map is the same, and it is a contraction (the\n"
    "# module docstring, which names the graphs where that does not follow), so the two reach the same fixed point;")

replace_once(LRE,
    "#     The guarantee: one undamped round contracts by at most q = 0.9 in the max norm while the gain clamp stands, so\n",
    "#     The guarantee: one undamped round contracts by at most q = 0.9 in the max norm while the gain clamp stands (on a\n"
    "#     graph whose entry nodes receive no edge: the module docstring), so\n")

replace_once(LRE,
    "With every row of sum_r |S_r| at most one and the gains under the 0.9 clamp,\n"
    "#     an undamped round contracts",
    "With every row of sum_r |S_r| at most one and the gains under the 0.9 clamp\n"
    "#     (and no entry node that receives an edge: the module docstring), an undamped round contracts")

replace_once(LRE,
    "        The update is a contraction by construction (the gains are bounded and the adjacency is normalised), so it has\n"
    "        one fixed point and the relaxation settles on it from any start:",
    "        The update is a contraction by construction (the gains are bounded and the adjacency is normalised; on a graph\n"
    "        whose entry nodes receive edges that does not follow, as the module docstring says), so it has one fixed point\n"
    "        and the relaxation settles on it from any start:")

replace_once(LRE,
    "fallback with it, and the plain relaxation settling is what item 40 (4) means by stable.",
    "fallback with it. Item 40 (4) first read stable as the plain relaxation settling; since 7 December 2026 it reads,\n"
    "        once its test is built, the continuous-time condition (every eigenvalue of the round's Jacobian with real part\n"
    "        below one), which a state the plain relaxation does not settle on can meet (a strong negative feedback loop).")

replace_once(RF,
    "Stability. Item 40 (4) reads only stable states (\"Stable means the relaxation settles on the state\"), and the\n"
    "prototype keeps",
    "Stability. Item 40 (4) reads only stable states (\"Stable means the relaxation settles on the state\"; since 7 December\n"
    "2026 its test, once built, reads the continuous-time condition, every eigenvalue's real part below one), and the\n"
    "prototype keeps")
replace_once(RF,
    "both kept in this build by 9.157 (b)), so\n"
    "its fixed point is unique and the relaxation settles on it from anywhere.",
    "both kept in this build by 9.157 (b)), so\n"
    "its fixed point is unique and the relaxation settles on it from anywhere. That holds on a graph whose entry nodes\n"
    "receive no edge: an entry edge is added outside the normalisation with a gain the clamp does not bound, so a loop\n"
    "through one can break the contraction (linear_response_encoder.py's module docstring; found 8 December 2026, not\n"
    "measured on a built graph). A column is still accepted only by its settle test.")
print("applied")
