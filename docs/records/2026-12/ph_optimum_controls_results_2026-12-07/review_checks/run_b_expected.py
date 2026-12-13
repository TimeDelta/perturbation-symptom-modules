"""Review of 7 December 2026: run only control 3's world B fits on the planted probabilities (edge gates off and on), added
in d3189131, into the same parts directory as the main control 3 run of 185088ff, whose task list predates them. The
main CLI then assembles every part into control3.json. Arguments: parts directory, output JSON, jobs."""
import json
import sys
import time
from pathlib import Path

import experiments.ph_optimum_planted_controls as m


def main() -> None:
    parts, output, jobs = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3])
    tasks = [task for task in m.control3_tasks([0, 1, 2], 300, 0.05, 0.02, 0.25) if task["world"] == "B" and task["labels"] == "expected"]
    print(len(tasks), "tasks", flush=True)
    started = time.time()
    result = m.run_control3(tasks, jobs, parts_directory=parts)
    output.write_text(json.dumps({"code_version": m.code_version(), "control": 3, **result, "seconds": round(time.time() - started, 1)},
                                 default=float) + "\n")


if __name__ == "__main__":  # the spawn workers import this file again as __mp_main__
    main()
