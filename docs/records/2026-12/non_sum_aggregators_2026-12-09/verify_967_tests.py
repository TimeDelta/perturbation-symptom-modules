"""Re-run tests/test_decision_log_integrity.py's three row checks on the draft rows 9.167 v3 and 9.168, and the
9.81 pointer, without touching the repository (read only). Also: the word the owner asked not to be used, the owner's
quotations against their messages of 9 December 2026 (as relayed in the brief), and every other quoted fragment
against the repository's text.

Run: python -I verify_967_tests.py <worktree root> <scratch dir>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
SCRATCH = Path(sys.argv[2])

# Copied from tests/test_decision_log_integrity.py at 8b0bd2ed.
LINE_LENGTH_CEILING = 19_000
INLINE_CODE = re.compile(r"`[^`]*`")
EXPONENT_OPERATOR = re.compile(r"\s\*\*\s")
ROW = re.compile(r"^\|\s*(~~)?(?P<id>\d+\.\d+[a-z]?)(~~)?\s*\|")
UNESCAPED_PIPE = re.compile(r"(?<!\\)\|")


def emphasis_marker_count(line: str) -> int:
    return EXPONENT_OPERATOR.sub(" ", INLINE_CODE.sub("x", line)).count("**")


def cells(line: str) -> int:
    return len(UNESCAPED_PIPE.split(line.strip().strip("|")))


def check(name: str, line: str) -> None:
    m = ROW.match(line)
    markers = emphasis_marker_count(line)
    print(f"{name}: row-regex id={m.group('id') if m else None}; length={len(line)} "
          f"(ceiling {LINE_LENGTH_CEILING}: {'ok' if len(line) <= LINE_LENGTH_CEILING else 'OVER'}); "
          f"markers={markers} ({'paired' if markers % 2 == 0 else 'UNPAIRED'}); cells={cells(line)} "
          f"({'ok' if cells(line) == 3 else 'WRONG'})")


draft167_lines = (SCRATCH / "draft_row_9_167_v3.txt").read_text(encoding="utf-8").splitlines()
row167 = draft167_lines[0]
row168 = (SCRATCH / "draft_row_9_168.txt").read_text(encoding="utf-8").splitlines()[0]
pointer_new_tail = draft167_lines[3]

print("== 1. The test's three checks")
check("9.167 v3", row167)
check("9.168", row168)

log_text = (ROOT / "docs" / "open_decisions.md").read_text(encoding="utf-8")
log_lines = log_text.splitlines()
row981 = next(line for line in log_lines if ROW.match(line) and ROW.match(line).group("id") == "9.81")
anchor = "moves the withdrawal to the commit that puts saturation inside the loop. |"
print(f"9.81 anchor occurrences in docs/open_decisions.md: {log_text.count(anchor)}; in row 9.81: {row981.count(anchor)}; "
      f"row 9.81 ends with it: {row981.endswith(anchor)}")
new981 = row981.replace(anchor, pointer_new_tail)
check("9.81 now", row981)
check("9.81 with pointer", new981)
print(f"  headroom under the ceiling after the pointer: {LINE_LENGTH_CEILING - len(new981)}")
markers_tail = emphasis_marker_count(pointer_new_tail)
print(f"  pointer tail markers={markers_tail}")

# The highest id held on main (the brief: worktree = origin/main); other branches are not read (read only, no fetch).
ids = sorted({tuple(int(p) for p in re.match(r"(\d+)\.(\d+)", ROW.match(line).group("id")).groups())
              for line in log_lines if ROW.match(line)})
print(f"highest decision id on this checkout: {ids[-1][0]}.{ids[-1][1]}")

print("\n== 2. The word the owner asked not to be used (case-insensitive, whole word or prefix)")
for name, text in (("9.167 v3", row167), ("9.168", row168), ("9.81 pointer", pointer_new_tail)):
    hits = re.findall(r"(?i)\bdrug\w*", text)
    print(f"{name}: {hits if hits else 'absent'}")

print("\n== 3. The owner's quotations against their messages of 9 December 2026")
OWNER = [
    "Per edge saturation and no saturation at integrator nodes makes sense. Those are accepted. So what about letting those errant aggregators be non-sum-based (multiply, divide, etc)?",
    "It can't be a separate param per edge though obviously",
    "I meant no learned per edge",
    "The edges could be grouped or something with learned params",
    "Right. I wasn't suggesting to LEARN the aggregation operator. Just specifying it by type",
    "also, for the future, i'm not going to be suggesting learning that many extra things in an already data-sparse setting",
    "yes please",
    "i'm worried though about the extra params needed to learn per-edge saturation",
    "but i mean the exact constants in the saturation function would be different per edge, physiologically",
    "yes please",
]


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("\\|", "|")).strip()


REPO_TEXTS = {
    "docs/open_decisions.md": norm(log_text),
    "docs/preregistration.md": norm((ROOT / "docs" / "preregistration.md").read_text(encoding="utf-8")),
    "docs/study_sheet.md": norm((ROOT / "docs" / "study_sheet.md").read_text(encoding="utf-8")),
    "CLAUDE.md": norm((ROOT / "CLAUDE.md").read_text(encoding="utf-8")),
}
QUOTE = re.compile(r'"([^"]+)"')
for name, text in (("9.167 v3", row167), ("9.168", row168), ("9.81 pointer", pointer_new_tail)):
    print(f"-- {name}")
    for q in QUOTE.findall(text):
        qn = norm(q)
        in_owner = [i + 1 for i, msg in enumerate(OWNER) if qn in msg]
        in_repo = [path for path, body in REPO_TEXTS.items() if qn in body]
        verdict = (f"owner message(s) {in_owner}" if in_owner else "") + (
            ("; " if in_owner and in_repo else "") + (f"repository: {in_repo}" if in_repo else ""))
        print(f"  \"{q[:90]}{'...' if len(q) > 90 else ''}\" -> {verdict if verdict else 'NOT FOUND (owner or repository)'}")

print("\n== 4. Owner messages of 9 December quoted or not, per row")
for i, msg in enumerate(OWNER, start=1):
    parts = [p.strip() for p in re.split(r"(?<=[.?])\s+", msg) if p.strip()]
    for name, text in (("9.167", row167), ("9.168", row168)):
        found = [p for p in parts if norm(p) in norm(text)]
        if found:
            print(f"message {i} in {name}: {len(found)}/{len(parts)} sentence(s)")

print("\n== 5. Code spans and named files/symbols: does each exist?")
for name, text in (("9.167 v3", row167), ("9.168", row168)):
    for span in sorted(set(INLINE_CODE.findall(text))):
        s = span.strip("`")
        if "/" in s or s.endswith(".py") or s.endswith(".md"):
            print(f"  {name}: {span} -> {'exists' if (ROOT / s).exists() else 'MISSING'}")
        else:
            rr = (ROOT / "configs" / "registered_rules.json").read_text(encoding="utf-8")
            code_hit = any(s in p.read_text(encoding='utf-8', errors='ignore')
                           for p in (ROOT / "mechanistic_pathway_learning").rglob("*.py"))
            print(f"  {name}: {span} -> registered_rules.json: {s in rr}; package code: {code_hit}")

print("\n== 6. Terms a reader of 9.167 meets: where each is defined")
for term in ("factor edge", "sum edge", "integrator", "settle-point", "two-node device", "gain range", "bends",
             "consumption in-edge", "currency nodes", "class median", "group value"):
    print(f"  '{term}': 9.167 x{row167.count(term)}, 9.168 x{row168.count(term)}, log x{log_text.count(term)}")
