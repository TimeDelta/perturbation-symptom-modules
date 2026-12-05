#!/usr/bin/env python3
"""Hold a session's turn open while a study-sheet diagram it edited is not yet in the repository's copy on main.

The owner reads the repository's copy of the study sheet, docs/study_sheet.md with its figures (3 December 2026: "The
repository copy is always the one I mean"), and tests/test_study_sheet_copy_current.py checks that copy against the
sources stamped in configs/study_sheet_diagrams.json. What that test cannot see is the doc: a diagram edited in the doc
and never saved or stamped leaves the copy stale with every test passing. Counted from this project's transcripts on 3
December 2026, 11 of 54 editing sessions on registered diagrams between 22 November and 3 December had no stamp of
that diagram within 3 hours, layout fixes among them. Offered a hook for it, the owner answered "yes, add the hook
please" (3 December 2026).

Two hooks of .claude/settings.json run this script:
- `record` (PostToolUse on the docs connector's read, update and batch tools) appends to a log in the git common
  directory, shared by every worktree of the checkout: an "edit" for each study-sheet widget an update publishes (a
  registered widget's id as the update's node ref, with the answer's outcome "published"), a batch creates in the
  sheet (an ack's "minted" id) or a batch on the sheet names in an operation other than a create (a registered
  widget's id as the operation's node ref, counted whatever the connector answered: unlike an update, a refused batch
  or one that only stages a draft counts too, and holds the stop once with nothing to settle), and a "read" with the
  SHA-256 of the source each allowed widget read returns.
- `check` (Stop) takes the session's edits not yet settled and, for each widget, the last read after its last edit.
  An edit is settled when that read's source is the one main stamps for the widget (`source_sha256` in the registry
  on origin/main, fetched first), which tests/test_study_sheet_copy_current.py ties to the PNG and the copy. Settled
  edits are logged so a later turn does not check them again. While any is not settled the hook blocks the stop once,
  naming each widget and what is missing (read it again; save, render and stamp it; push); if the session stops again
  without settling them (stop_hook_active), the stop goes through with a warning to the owner instead, so a turn that
  has to wait (a commit waiting on the owner's confirmation) is never trapped.

The session's own edits are those whose transcript is the session's or one of its subagents' (<session>.jsonl and
<session>/subagents/agent-*.jsonl). Edits made outside these sessions, such as the owner's own edits in the Claude
app, reach no hook. The prose of the sheet is not checked here; CLAUDE.md (Documents) and the passages' revision
stamps cover it.

STUDY_SHEET_HOOK_LOG and STUDY_SHEET_HOOK_MAIN_REGISTRY (a JSON file standing in for main's registry) replace the log
and main's registry for tests/test_study_sheet_edit_hook.py, which also sets STUDY_SHEET_HOOK_NO_FETCH=1.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

REGISTRY_RELATIVE_PATH = "configs/study_sheet_diagrams.json"
LOG_NAME = "claude-study-sheet-edits.jsonl"
WIDGET_ID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}$")


def git(cwd: str, *arguments: str, timeout: float = 20) -> str:
    try:
        completed = subprocess.run(["git", "-C", cwd, *arguments], capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return completed.stdout if completed.returncode == 0 else ""


def log_path(cwd: str) -> Path | None:
    if os.environ.get("STUDY_SHEET_HOOK_LOG"):
        return Path(os.environ["STUDY_SHEET_HOOK_LOG"])
    common = git(cwd, "rev-parse", "--path-format=absolute", "--git-common-dir").strip()
    return Path(common) / LOG_NAME if common else None


def registries(cwd: str) -> tuple[dict, dict]:
    """(the checkout's registry, main's registry); either is {} when it cannot be read."""
    local: dict = {}
    try:
        local = json.loads((Path(cwd) / REGISTRY_RELATIVE_PATH).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    if os.environ.get("STUDY_SHEET_HOOK_MAIN_REGISTRY"):
        return local, json.loads(Path(os.environ["STUDY_SHEET_HOOK_MAIN_REGISTRY"]).read_text(encoding="utf-8"))
    try:
        main = json.loads(git(cwd, "show", f"refs/remotes/origin/main:{REGISTRY_RELATIVE_PATH}") or "{}")
    except ValueError:
        main = {}
    return local, main


def figure_widgets(registry: dict) -> dict[str, dict]:
    return {widget_id: entry for section in ("diagrams", "records")
            for widget_id, entry in (registry.get(section) or {}).items() if isinstance(entry, dict)}


def sheet_ids(registry: dict) -> set[str]:
    """The doc's artifact id, from the registry's "doc" address (https://claude.ai/artifact/<id>)."""
    address = registry.get("doc", "")
    return {address.rstrip("/").rsplit("/", 1)[-1]} if address else set()


def connector_answers(tool_response) -> list[dict]:
    """Every JSON answer of the docs connector inside a hook's tool_response, whatever its wrapping."""
    answers = []
    stack = [tool_response]
    while stack:
        item = stack.pop()
        if isinstance(item, dict):
            if "verdict" in item:
                answers.append(item)
            else:
                stack.extend(item.values())
        elif isinstance(item, list):
            stack.extend(item)
        elif isinstance(item, str):
            start = item.find('{"verdict"')
            if start >= 0:
                try:
                    answer, _ = json.JSONDecoder().raw_decode(item[start:])
                    answers.append(answer)
                except ValueError:
                    pass
    return answers


def events_of_call(hook_input: dict, registered: set[str], doc_ids: set[str]) -> list[dict]:
    """The "edit" and "read" events one docs-connector call gives, without time or transcript."""
    tool_name = hook_input.get("tool_name", "")
    tool_input = hook_input.get("tool_input") or {}
    answers = [answer for answer in connector_answers(hook_input.get("tool_response")) if answer.get("verdict") == "allow"]
    reference = tool_input.get("ref") or {}
    container = (tool_input.get("container") or {}).get("id")
    in_sheet = container in doc_ids or any((answer.get("frame") or {}).get("url", "").rstrip("/").rsplit("/", 1)[-1]
                                           in doc_ids for answer in answers)
    events = []
    if tool_name.endswith("__read") and tool_input.get("engine") == "widget" and reference.get("object") == "node":
        widget_id = reference.get("id")
        if widget_id in registered or in_sheet:
            for answer in answers:
                code = (answer.get("value") or {}).get("code")
                if code:
                    events.append({"event": "read", "widget": widget_id,
                                   "sha256": hashlib.sha256(code.encode("utf-8")).hexdigest()})
    elif tool_name.endswith("__update") and reference.get("object") == "node" and reference.get("id") in registered:
        if any(answer.get("outcome") == "published" for answer in answers):
            events.append({"event": "edit", "widget": reference["id"]})
    elif tool_name.endswith("__batch") and in_sheet:
        creates_widget = any(isinstance(operation, dict) and operation.get("engine") == "widget"
                             and operation.get("verb") == "create" for operation in tool_input.get("batch") or [])
        for answer in answers:
            for acknowledgement in answer.get("acks") or []:
                minted = acknowledgement.get("minted") if isinstance(acknowledgement, dict) else None
                if creates_widget and minted and WIDGET_ID.match(minted):
                    events.append({"event": "edit", "widget": minted})
        for operation in tool_input.get("batch") or []:
            target = (operation.get("ref") or {}) if isinstance(operation, dict) else {}
            if target.get("object") == "node" and target.get("id") in registered and operation.get("verb") != "create":
                events.append({"event": "edit", "widget": target["id"]})
    return events


def record(hook_input: dict) -> None:
    cwd = hook_input.get("cwd") or os.getcwd()
    local, main = registries(cwd)
    registered = set(figure_widgets(local)) | set(figure_widgets(main))
    events = events_of_call(hook_input, registered, sheet_ids(local) | sheet_ids(main))
    path = log_path(cwd)
    if not events or path is None:
        return
    with path.open("a", encoding="utf-8") as log:
        for event in events:
            event.update(time=time.time(), transcript=hook_input.get("transcript_path", ""),
                         session=hook_input.get("session_id", ""))
            log.write(json.dumps(event) + "\n")


def session_events(path: Path, transcript_path: str) -> list[dict]:
    """The log's events from this session and its subagents, in order."""
    prefix = transcript_path[:-len(".jsonl")] if transcript_path.endswith(".jsonl") else transcript_path
    events = []
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if prefix and str(event.get("transcript", "")).startswith(prefix):
                events.append(event)
    return sorted(events, key=lambda event: event.get("time", 0))


def unsettled(events: list[dict], main: dict) -> dict[str, str]:
    """{widget id: what is missing} for every widget edited since it last settled."""
    stamped = figure_widgets(main)
    last_edit: dict[str, float] = {}
    last_settled: dict[str, float] = {}
    for event in events:
        if event["event"] == "edit":
            last_edit[event["widget"]] = event["time"]
        elif event["event"] == "settled":
            last_settled[event["widget"]] = event["time"]
    missing = {}
    for widget_id, edited_at in last_edit.items():
        if last_settled.get(widget_id, -1) >= edited_at:
            continue
        reads = [event for event in events if event["event"] == "read" and event["widget"] == widget_id
                 and event["time"] >= edited_at]
        entry = stamped.get(widget_id)
        if not reads:
            missing[widget_id] = "not read since the edit: read it again, then save its source"
        elif not entry:
            missing[widget_id] = "not registered on main: register it with a figure, save, render, stamp and push"
        elif entry.get("source_sha256") != reads[-1]["sha256"]:
            missing[widget_id] = (f"its source as the doc holds it is not the one main stamps ({entry.get('figure')}): save, "
                                  "render, stamp and push it")
    return missing


def check(hook_input: dict) -> dict | None:
    cwd = hook_input.get("cwd") or os.getcwd()
    path = log_path(cwd)
    if path is None:
        return None
    events = session_events(path, hook_input.get("transcript_path", ""))
    if not any(event["event"] == "edit" for event in events):
        return None
    if not os.environ.get("STUDY_SHEET_HOOK_NO_FETCH"):
        git(cwd, "fetch", "-q", "origin", "main", timeout=30)
    _, main = registries(cwd)
    missing = unsettled(events, main)
    open_before = set(unsettled(events, {}))  # every widget edited since it last settled, settled or not by main
    now = time.time()
    with path.open("a", encoding="utf-8") as log:
        for widget_id in sorted(open_before - set(missing)):
            log.write(json.dumps({"event": "settled", "widget": widget_id, "time": now,
                                  "transcript": hook_input.get("transcript_path", ""),
                                  "session": hook_input.get("session_id", "")}) + "\n")
    if not missing:
        return None
    listing = "; ".join(f"{widget_id}: {reason}" for widget_id, reason in sorted(missing.items()))
    steps = ("The owner reads the repository's copy (CLAUDE.md, Documents), so a diagram edited in the doc is finished "
             "only when main carries it: experiments/extract_study_sheet_reads.py, node "
             "scripts/study_sheet/render_figures.mjs, experiments/build_study_sheet_copy.py, then "
             "experiments/check_study_sheet_diagrams.py --stamp ID --revision N, the full suite and a push "
             "(docs/documentation_process.md).")
    if hook_input.get("stop_hook_active"):
        return {"systemMessage": f"Study-sheet diagrams edited this session are not yet in the repository copy on main: "
                                 f"{listing}."}
    return {"decision": "block", "reason": f"Study-sheet diagrams edited in this session are not yet in the repository "
                                           f"copy on main: {listing}. {steps} If they cannot land in this turn, say "
                                           "so to the owner and why."}


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        hook_input = json.load(sys.stdin)
    except ValueError:
        return 0
    if mode == "record":
        record(hook_input)
    elif mode == "check":
        result = check(hook_input)
        if result:
            print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
