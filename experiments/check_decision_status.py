"""Who each open decision waits on, kept current with the rows of docs/open_decisions.md (the owner, 2 December 2026).

Asked how many open decisions are left and whether the repository could show the count, the owner chose an SVG badge
generated in the repository, and asked that the open rows be sorted first ("1 svg, 2 sort them first"), because "open"
in the log means only that an id is not struck through: a row can be open while it waits on a build, or while it owes
nothing at all. The sort is configs/decision_status.json. Each open decision has one class:

- "owner": waits on the owner now, for a ruling, an answer or an action only the owner can take.
- "session": owed by a session first, a build, a measurement, an amendment or a Fable pass; a ruling of the owner may
  follow it, and the reason says so.
- "external": waits on someone outside the project, such as a reply to a permission request.
- "record": nothing owed on this row: kept as a record, ruled and fully built, deferred, or with its open question
  counted under another row, which the reason names.

A row whose last cell opens with the **nothing owed** marker (NOTHING_OWED_PATTERN in
mechanistic_pathway_learning/documentation.py) is always "record". experiments/generate_status.py counts the classes
on docs/status.md and draws them on docs/generated/decisions_badge.svg, which README.md shows.

The class is a reading of the row, so it goes stale when the row changes. Each entry carries the SHA-256 of its row as
it was when a session last read the row and set or confirmed the class, the same guard as
experiments/check_study_sheet_diagrams.py; tests/test_decision_status_current.py fails while a row has changed since,
while an open row has no class and while a closed row still has one. A commit that records or changes a decision
therefore sets or confirms its class in the same commit, before the regenerated pages are committed.

Usage:
  PYTHONPATH=. python experiments/check_decision_status.py                          # report what is missing or stale
  PYTHONPATH=. python experiments/check_decision_status.py --stamp ID               # the row changed, the class still holds
  PYTHONPATH=. python experiments/check_decision_status.py --set ID CLASS "reason"  # a new row, or a class that changed
  PYTHONPATH=. python experiments/check_decision_status.py --remove ID              # the row was closed (struck)
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

from mechanistic_pathway_learning.documentation import closed_decision_ids, decision_ids_in_log, decision_ids_owing_nothing

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
STATUS_PATH = REPOSITORY_ROOT / "configs" / "decision_status.json"
DECISION_LOG_PATH = REPOSITORY_ROOT / "docs" / "open_decisions.md"
CLASSES = ("owner", "session", "external", "record")


def decision_row_text(decision_id: str, log_text: str) -> str:
    """The one physical line of the decision log that holds this decision's row, struck through or not (the same
    reading as experiments/check_study_sheet_diagrams.py)."""
    row_pattern = re.compile(rf"^\| (?:~~)?{re.escape(decision_id)}(?:~~)? \|")
    rows = [line for line in log_text.splitlines() if row_pattern.match(line)]
    if len(rows) != 1:
        raise ValueError(f"decision {decision_id}: {len(rows)} rows in {DECISION_LOG_PATH.name}, expected 1")
    return rows[0]


def row_fingerprint(decision_id: str, log_text: str) -> str:
    return hashlib.sha256(decision_row_text(decision_id, log_text).encode("utf-8")).hexdigest()


def open_decision_ids(log_text: str) -> list[str]:
    """Ids in the log that are not struck through, in file order. The status page counts open decisions from the git
    history of the log; the two agree whenever the log has no dropped or duplicated id, which the documentation tests
    already require."""
    closed = closed_decision_ids(log_text)
    return [identifier for identifier in decision_ids_in_log(log_text) if identifier not in closed]


def read_status(path: Path = STATUS_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_status(status: dict, path: Path = STATUS_PATH) -> None:
    path.write_text(json.dumps(status, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def problems(status: dict, log_text: str) -> list[str]:
    """Every way the sort disagrees with the log: an open row with no class, a closed or unknown id with one, a class
    outside CLASSES, a **nothing owed** row not sorted as "record", and a row changed since its class was set."""
    found = []
    entries = status.get("decisions", {})
    open_ids = open_decision_ids(log_text)
    owing_nothing = decision_ids_owing_nothing(log_text)
    for identifier in open_ids:
        entry = entries.get(identifier)
        if entry is None:
            found.append(f"{identifier}: open and not sorted; read the row, then --set {identifier} CLASS \"reason\"")
            continue
        if entry.get("class") not in CLASSES:
            found.append(f"{identifier}: class {entry.get('class')!r} is not one of {CLASSES}")
        if not entry.get("reason"):
            found.append(f"{identifier}: no reason given for its class")
        if identifier in owing_nothing and entry.get("class") != "record":
            found.append(f"{identifier}: its row opens with **nothing owed**, so its class is \"record\", not {entry.get('class')!r}")
        if entry.get("row_sha256") != row_fingerprint(identifier, log_text):
            found.append(f"{identifier}: the row changed since its class ({entry.get('class')}) was set; read it, then "
                         f"--stamp {identifier} if the class holds or --set {identifier} CLASS \"reason\" if it does not")
    for identifier in sorted(set(entries) - set(open_ids)):
        found.append(f"{identifier}: sorted but not open in the log (closed, or no such row); --remove {identifier}")
    return found


def classes_of_open_decisions(log_text: str, status: dict) -> dict[str, list[str]]:
    """{class: [ids in log order]} for every open decision, with "unsorted" for an open row the file does not hold or
    holds with a class outside CLASSES."""
    entries = status.get("decisions", {})
    grouped: dict[str, list[str]] = {name: [] for name in (*CLASSES, "unsorted")}
    for identifier in open_decision_ids(log_text):
        class_name = entries.get(identifier, {}).get("class")
        grouped[class_name if class_name in CLASSES else "unsorted"].append(identifier)
    return grouped


def set_class(identifier: str, class_name: str, reason: str, log_text: str, status: dict, today: datetime.date) -> dict:
    if class_name not in CLASSES:
        raise SystemExit(f"{class_name!r} is not one of {CLASSES}")
    if identifier not in open_decision_ids(log_text):
        raise SystemExit(f"{identifier} is not an open row of {DECISION_LOG_PATH.relative_to(REPOSITORY_ROOT)}")
    entries = dict(status.get("decisions", {}))
    entries[identifier] = {"class": class_name, "reason": reason, "row_sha256": row_fingerprint(identifier, log_text),
                           "checked": today.isoformat()}
    return {**status, "decisions": dict(sorted(entries.items(), key=lambda item: decision_sort_key(item[0])))}


def stamp(identifier: str, log_text: str, status: dict, today: datetime.date) -> dict:
    entry = status.get("decisions", {}).get(identifier)
    if entry is None:
        raise SystemExit(f"{identifier} has no class yet; use --set {identifier} CLASS \"reason\"")
    return set_class(identifier, entry["class"], entry["reason"], log_text, status, today)


def remove(identifier: str, status: dict) -> dict:
    entries = dict(status.get("decisions", {}))
    if entries.pop(identifier, None) is None:
        raise SystemExit(f"{identifier} is not in {STATUS_PATH.relative_to(REPOSITORY_ROOT)}")
    return {**status, "decisions": entries}


def decision_sort_key(identifier: str) -> tuple[int, int, str]:
    match = re.match(r"^(\d+)\.(\d+)([a-z]?)$", identifier)
    return (int(match.group(1)), int(match.group(2)), match.group(3)) if match else (10**6, 0, identifier)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--stamp", metavar="ID", help="the row changed and its class still holds")
    action.add_argument("--set", nargs=3, metavar=("ID", "CLASS", "REASON"), help=f"set the class, one of {', '.join(CLASSES)}")
    action.add_argument("--remove", metavar="ID", help="drop the entry of a row that was closed")
    arguments = parser.parse_args()
    log_text = DECISION_LOG_PATH.read_text(encoding="utf-8")
    status = read_status()
    today = datetime.date.today()
    if arguments.stamp:
        write_status(stamp(arguments.stamp, log_text, status, today))
        print(f"confirmed {arguments.stamp} as {status['decisions'][arguments.stamp]['class']}")
        return 0
    if arguments.set:
        identifier, class_name, reason = arguments.set
        write_status(set_class(identifier, class_name, reason, log_text, status, today))
        print(f"set {identifier} to {class_name}")
        return 0
    if arguments.remove:
        write_status(remove(arguments.remove, status))
        print(f"removed {arguments.remove}")
        return 0
    found = problems(status, log_text)
    print("\n".join(found) if found else "every open decision is sorted, against its row as it now reads")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
