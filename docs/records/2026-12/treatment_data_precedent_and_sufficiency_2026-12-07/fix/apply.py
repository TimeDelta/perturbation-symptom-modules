# Apply uniquely-anchored replacements: argv[1] = target file, argv[2] = python file defining EDITS = [(old, new), ...].
import sys, runpy
target, edits = sys.argv[1], runpy.run_path(sys.argv[2])["EDITS"]
text = open(target, encoding="utf-8").read()
for i, (old, new) in enumerate(edits):
    n = text.count(old)
    if n != 1:
        sys.exit(f"edit {i}: anchor occurs {n} times, nothing written: {old[:80]!r}")
    text = text.replace(old, new)
open(target, "w", encoding="utf-8").write(text)
print(len(edits), "edits applied to", target)
