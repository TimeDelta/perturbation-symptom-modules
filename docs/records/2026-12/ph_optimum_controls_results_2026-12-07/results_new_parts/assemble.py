"""Assemble results.md after the review of 7 December 2026 from the parts in this directory, the summary tables and the
M4 table. Arguments: the old results.md (for the header, naming and criteria), the control 2 tables, the control 3
tables, the M4 table, the output path. Placeholders left in a part are reported, not filled."""
import re
import sys
from pathlib import Path

here = Path(__file__).parent
old, tables2, tables3, m4, output = (Path(argument) for argument in sys.argv[1:6])
text = old.read_text()
head = text[: text.index("## Code and runs")]
head = head.replace(
    "Engineering pass, 7 December 2026. Criteria committed before the first run in `eb838355`.",
    "Engineering pass, 7 December 2026, with an adversarial review the same day whose fixes were run again (the section\n"
    "\"Review of 7 December 2026\", below the criteria). Criteria committed before the first run in `eb838355`.")
head = head.replace(
    "and the facts listed under each control say where a column's level is set by construction.",
    "and the facts listed under each control say where a column's level is set by construction. Since the review the same\n"
    "columns are also read at other rank tolerances and beside the second solution, and those readings are not the\n"
    "criteria either.")
parts = [head.rstrip("\n") + "\n", (here / "review.md").read_text(), (here / "code.md").read_text(), (here / "worlds.md").read_text(),
         (here / "deviations.md").read_text(), (here / "control2_head.md").read_text(), tables2.read_text(),
         (here / "control3_head.md").read_text(), m4.read_text(), tables3.read_text()]
result = "\n".join(part.rstrip("\n") + "\n" for part in parts)
output.write_text(result)
left = sorted(set(re.findall(r"\b(?:C2|C3|C3B|TESTS|LOAD)_[A-Z_]+\b", result)))
print("written", output, len(result), "characters; placeholders left:", left)
