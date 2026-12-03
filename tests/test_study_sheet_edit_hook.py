"""The Stop hook that holds a turn open while a study-sheet diagram it edited is not in the copy on main (3 December 2026).

.claude/hooks/study_sheet_edit_guard.py, added when the owner answered "yes, add the hook please" to closing the gap
tests/test_study_sheet_copy_current.py cannot see: a diagram edited in the doc and never saved or stamped. These tests
feed the hook synthetic docs-connector calls, with its log and main's registry replaced by files in tmp_path.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
HOOK_PATH = REPOSITORY_ROOT / ".claude" / "hooks" / "study_sheet_edit_guard.py"
SPECIFICATION = importlib.util.spec_from_file_location("study_sheet_edit_guard", HOOK_PATH)
guard = importlib.util.module_from_spec(SPECIFICATION)
SPECIFICATION.loader.exec_module(guard)

SHEET = "RzVm4LjdeHmzzdSyzJ5j65"
OLD_SOURCE = "export default () => <svg/>;"
NEW_SOURCE = "export default () => <svg viewBox='0 0 1 1'/>;"
MAIN_TRANSCRIPT = "/projects/p/session-1.jsonl"
SUBAGENT_TRANSCRIPT = "/projects/p/session-1/subagents/agent-a.jsonl"
OTHER_SESSION = "/projects/p/session-2.jsonl"


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@pytest.fixture
def world(tmp_path, monkeypatch):
    """A checkout whose registry, and main's, stamp widget w-1 (as 0123abcd-0001) at OLD_SOURCE."""
    registry = {"doc": f"https://claude.ai/artifact/{SHEET}",
                "diagrams": {"0123abcd-0001": {"figure": "01_example", "source_sha256": sha256(OLD_SOURCE)}},
                "records": {}}
    (tmp_path / "configs").mkdir()
    (tmp_path / "configs" / "study_sheet_diagrams.json").write_text(json.dumps(registry), encoding="utf-8")
    main_registry = tmp_path / "main_registry.json"
    main_registry.write_text(json.dumps(registry), encoding="utf-8")
    monkeypatch.setenv("STUDY_SHEET_HOOK_LOG", str(tmp_path / "log.jsonl"))
    monkeypatch.setenv("STUDY_SHEET_HOOK_MAIN_REGISTRY", str(main_registry))
    monkeypatch.setenv("STUDY_SHEET_HOOK_NO_FETCH", "1")
    return tmp_path, registry, main_registry


def answer(payload: dict) -> list:
    return [{"type": "text", "text": "<artifact-content-authored-by-others/>"}, {"type": "text", "text": json.dumps(payload)}]


def edit(cwd, widget_id="0123abcd-0001", transcript=MAIN_TRANSCRIPT, outcome="published"):
    guard.record({"tool_name": "mcp__Claude_Docs__update", "cwd": str(cwd), "transcript_path": transcript,
                  "tool_input": {"ref": {"object": "node", "id": widget_id}, "engine": "widget",
                                 "container": {"kind": "project", "id": SHEET}, "payload": {"kind": "text"}},
                  "tool_response": answer({"verdict": "allow", "outcome": outcome})})


def read(cwd, code, widget_id="0123abcd-0001", transcript=MAIN_TRANSCRIPT):
    guard.record({"tool_name": "mcp__Claude_Docs__read", "cwd": str(cwd), "transcript_path": transcript,
                  "tool_input": {"ref": {"object": "node", "id": widget_id}, "engine": "widget",
                                 "container": {"kind": "project", "id": SHEET}},
                  "tool_response": answer({"verdict": "allow", "value": {"code": code}})})


def stop(cwd, active=False, transcript=MAIN_TRANSCRIPT):
    return guard.check({"cwd": str(cwd), "transcript_path": transcript, "stop_hook_active": active})


def test_a_turn_without_edits_stops_freely(world):
    cwd, _, _ = world
    read(cwd, OLD_SOURCE)
    assert stop(cwd) is None


def test_an_edit_not_read_again_blocks_the_stop_once(world):
    cwd, _, _ = world
    edit(cwd)
    blocked = stop(cwd)
    assert blocked["decision"] == "block" and "not read since the edit" in blocked["reason"]
    warned = stop(cwd, active=True)
    assert "decision" not in warned and "0123abcd-0001" in warned["systemMessage"]


def test_an_edit_whose_new_source_main_does_not_stamp_blocks(world):
    cwd, _, _ = world
    edit(cwd)
    read(cwd, NEW_SOURCE)
    blocked = stop(cwd)
    assert blocked["decision"] == "block" and "not the one main stamps" in blocked["reason"]


def test_an_edit_settles_once_main_stamps_the_source_read_after_it(world):
    cwd, registry, main_registry = world
    edit(cwd)
    read(cwd, NEW_SOURCE, transcript=SUBAGENT_TRANSCRIPT)
    registry["diagrams"]["0123abcd-0001"]["source_sha256"] = sha256(NEW_SOURCE)
    main_registry.write_text(json.dumps(registry), encoding="utf-8")
    assert stop(cwd) is None
    log = [json.loads(line) for line in (cwd / "log.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [event["event"] for event in log] == ["edit", "read", "settled"]
    assert stop(cwd) is None and len((cwd / "log.jsonl").read_text(encoding="utf-8").splitlines()) == 3


def test_a_read_before_the_edit_does_not_count(world):
    cwd, _, _ = world
    read(cwd, OLD_SOURCE)
    edit(cwd)
    assert "not read since the edit" in stop(cwd)["reason"]


def test_another_sessions_edit_is_not_this_sessions(world):
    cwd, _, _ = world
    edit(cwd, transcript=OTHER_SESSION)
    assert stop(cwd) is None


def test_a_staged_draft_is_not_an_edit(world):
    cwd, _, _ = world
    edit(cwd, outcome=None)
    assert stop(cwd) is None


def test_a_widget_created_in_the_sheet_must_be_registered_on_main(world):
    cwd, _, _ = world
    guard.record({"tool_name": "mcp__Claude_Docs__batch", "cwd": str(cwd), "transcript_path": MAIN_TRANSCRIPT,
                  "tool_input": {"container": {"kind": "project", "id": SHEET},
                                 "batch": [{"$lid": "w", "verb": "create", "object": "node", "engine": "widget",
                                            "payload": {"code": NEW_SOURCE}}]},
                  "tool_response": answer({"verdict": "allow", "acks": [{"verdict": "allow", "outcome": "published",
                                                                         "minted": "fedc9876-0002"}]})})
    read(cwd, NEW_SOURCE, widget_id="fedc9876-0002")
    assert "not registered on main" in stop(cwd)["reason"]


def test_a_widget_of_another_doc_is_not_recorded(world):
    cwd, _, _ = world
    guard.record({"tool_name": "mcp__Claude_Docs__batch", "cwd": str(cwd), "transcript_path": MAIN_TRANSCRIPT,
                  "tool_input": {"container": {"kind": "project", "id": "another-doc"},
                                 "batch": [{"verb": "create", "object": "node", "engine": "widget"}]},
                  "tool_response": answer({"verdict": "allow", "acks": [{"minted": "aaaa1111-2222"}]})})
    assert stop(cwd) is None


def test_the_hook_runs_as_a_command(world):
    cwd, _, _ = world
    edit(cwd)
    completed = subprocess.run([sys.executable, str(HOOK_PATH), "check"], input=json.dumps(
        {"cwd": str(cwd), "transcript_path": MAIN_TRANSCRIPT, "stop_hook_active": False}), capture_output=True, text=True)
    assert completed.returncode == 0 and json.loads(completed.stdout)["decision"] == "block"


def test_the_settings_wire_the_hook_to_the_docs_tools_and_to_stop():
    settings = json.loads((REPOSITORY_ROOT / ".claude" / "settings.json").read_text(encoding="utf-8"))
    commands = {event: [hook["command"] for group in settings["hooks"].get(event, []) for hook in group["hooks"]]
                for event in ("PostToolUse", "Stop")}
    assert any("study_sheet_edit_guard.py\" record" in command for command in commands["PostToolUse"])
    assert any("study_sheet_edit_guard.py\" check" in command for command in commands["Stop"])
    matchers = [group.get("matcher", "") for group in settings["hooks"]["PostToolUse"]
                if any("study_sheet_edit_guard" in hook["command"] for hook in group["hooks"])]
    import re
    assert all(re.search(matchers[0], name) for name in ("mcp__Claude_Docs__read", "mcp__Claude_Docs__update",
                                                          "mcp__Claude_Docs__batch"))
