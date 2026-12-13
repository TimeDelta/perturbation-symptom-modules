"""Save, byte-exact, what the docs connector returned for the owner's study sheet, from Claude Code session transcripts.

The repository's copy of the study sheet (docs/study_sheet.md, with its figures in docs/study_sheet_figures/) is the
one the owner reads (the owner, 3 December 2026: "The repository copy is always the one I mean"). Nothing in the
repository can read the Claude Docs doc itself: a session reads it through the docs connector, and the connector's
answers land in the session's transcript. This script takes them from there, so that a widget's source reaches the
repository exactly as the doc holds it, which the SHA-256 checks of experiments/check_study_sheet_diagrams.py need:

- each widget read (`mcp__Claude_Docs__read` with engine "widget" and a node ref) becomes
  docs/study_sheet_figures/sources/<widget id>.jsx, the latest allowed read of each widget winning;
- the latest view read of the sheet's prose node (payload kind "view") becomes the file given by --view-out, the
  XML that orders the embeds and names the doc revision;
- the latest Markdown export (`mcp__Claude_Docs__export`, format "markdown") becomes the file given by
  --export-out, decoded; an export too large for the transcript is read from the file the harness saved it to. Since
  December 2026 the connector's answer carries the Markdown as a resource that the harness saves to a file of its own
  (the result says "Binary content (...) saved to <path>") and leaves a placeholder where the base64 was, so the
  export is then read from that file, and refused unless its length is the byte count the answer states.

The export and the view must come from the same doc revision, or the script refuses to write either. Transcripts are
the main session's `<session>.jsonl` and its subagents' `agent-*.jsonl`; by default every transcript under
~/.claude/projects/ written to since --since (default: the start of today, UTC) is read.

Usage, after the reads and the export in the session:
  PYTHONPATH=. python experiments/extract_study_sheet_reads.py --sources ID [ID ...] \\
      --view-out <scratch>/view.xml --export-out <scratch>/export.md
then experiments/build_study_sheet_copy.py and scripts/study_sheet/render_figures.mjs (docs/documentation_process.md).
"""
from __future__ import annotations

import argparse
import base64
import binascii
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SOURCES_DIRECTORY = REPOSITORY_ROOT / "docs" / "study_sheet_figures" / "sources"
TRANSCRIPTS_ROOT = Path.home() / ".claude" / "projects"
SAVED_OUTPUT = re.compile(r"Output has been saved to (\S+?\.txt)")
SAVED_RESOURCE = re.compile(r"Binary content \([^)]*\) saved to (\S+)")
VIEW_REVISION = re.compile(r"^<doc [^>]*\brev='(\d+)'")


def transcripts_since(since: datetime.datetime) -> list[Path]:
    """Every session and subagent transcript under ~/.claude/projects/ modified since `since`."""
    candidates = list(TRANSCRIPTS_ROOT.glob("*/*.jsonl")) + list(TRANSCRIPTS_ROOT.glob("*/*/subagents/agent-*.jsonl"))
    return sorted(path for path in candidates if datetime.datetime.fromtimestamp(path.stat().st_mtime, datetime.timezone.utc) >= since)


def result_texts(block: dict) -> list[str]:
    inner = block.get("content")
    if isinstance(inner, list):
        return [part.get("text", "") for part in inner if part.get("type") == "text"]
    return [inner] if isinstance(inner, str) else []


def connector_payload(texts: list[str]) -> dict | None:
    """The connector's JSON answer inside a tool result, read from the saved file when the harness moved it there."""
    for text in texts:
        saved = SAVED_OUTPUT.search(text)
        if saved and Path(saved.group(1)).is_file():
            return connector_payload(result_texts({"content": json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))}))
        stripped = text.strip()
        if stripped.startswith("{"):
            # The answer's keys are not always in one order: since December 2026 a saved answer can open with
            # "notesForClaude" before "verdict", so the object is decoded and then asked for its verdict.
            try:
                payload, _ = json.JSONDecoder().raw_decode(stripped)
            except json.JSONDecodeError:
                continue
            if isinstance(payload, dict) and "verdict" in payload:
                return payload
    return None


def export_markdown(data: dict, texts: list[str]) -> str | None:
    """The Markdown of an export answer: decoded from its base64 when the answer carries it, else read from the file the
    harness saved the resource to, provided that file holds the byte count the answer states."""
    try:
        return base64.b64decode(data.get("bytes_b64", ""), validate=True).decode("utf-8") or None
    except (binascii.Error, ValueError):
        pass
    for text in texts:
        saved = SAVED_RESOURCE.search(text)
        if saved and Path(saved.group(1)).is_file():
            content = Path(saved.group(1)).read_bytes()
            if data.get("bytes") is not None and len(content) != int(data["bytes"]):
                return None
            return content.decode("utf-8")
    return None


def latest_reads(transcripts: list[Path], since_text: str) -> tuple[dict, tuple | None, tuple | None]:
    """{widget id: (timestamp, code)}, (timestamp, revision, view xml) and (timestamp, revision, export markdown)."""
    widget_code: dict[str, tuple[str, str]] = {}
    view = export = None
    for transcript in transcripts:
        calls: dict[str, tuple[str, str | None]] = {}
        for line in transcript.open(encoding="utf-8"):
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            timestamp = record.get("timestamp", "")
            content = (record.get("message") or {}).get("content")
            if timestamp < since_text or not isinstance(content, list):
                continue
            for block in content:
                if block.get("type") == "tool_use":
                    arguments = block.get("input", {})
                    reference = arguments.get("ref", {})
                    if block.get("name") == "mcp__Claude_Docs__read":
                        if arguments.get("engine") == "widget" and reference.get("object") == "node":
                            calls[block["id"]] = ("widget", reference["id"])
                        elif isinstance(arguments.get("payload"), dict) and arguments["payload"].get("kind") == "view":
                            calls[block["id"]] = ("view", None)
                    elif block.get("name") == "mcp__Claude_Docs__export" and arguments.get("format") == "markdown":
                        calls[block["id"]] = ("export", None)
                elif block.get("type") == "tool_result" and block.get("tool_use_id") in calls:
                    kind, widget_id = calls[block["tool_use_id"]]
                    payload = connector_payload(result_texts(block))
                    if not payload or payload.get("verdict") != "allow":
                        continue
                    if kind == "widget":
                        code = (payload.get("value") or {}).get("code")
                        if code and (widget_id not in widget_code or widget_code[widget_id][0] <= timestamp):
                            widget_code[widget_id] = (timestamp, code)
                    elif kind == "view":
                        xml = (payload.get("data") or {}).get("xml", "")
                        match = VIEW_REVISION.match(xml)
                        if match and (view is None or view[0] <= timestamp):
                            view = (timestamp, int(match.group(1)), xml)
                    else:
                        markdown = export_markdown(payload.get("data") or {}, result_texts(block))
                        if markdown is not None and (export is None or export[0] <= timestamp):
                            export = (timestamp, int(payload.get("rev", -1)), markdown)
    return widget_code, view, export


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--sources", nargs="*", default=[], metavar="ID", help="widget ids whose source to save")
    parser.add_argument("--view-out", type=Path, help="where to write the latest view XML")
    parser.add_argument("--export-out", type=Path, help="where to write the latest Markdown export, decoded")
    parser.add_argument("--transcripts", nargs="*", type=Path, help="transcripts to read (default: every one since --since)")
    parser.add_argument("--since", help="ISO time; reads before it are ignored (default: the start of today, UTC)")
    arguments = parser.parse_args()
    since = (datetime.datetime.fromisoformat(arguments.since) if arguments.since else
             datetime.datetime.now(datetime.timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0))
    if since.tzinfo is None:
        since = since.replace(tzinfo=datetime.timezone.utc)
    since_text = since.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    transcripts = arguments.transcripts or transcripts_since(since)
    widget_code, view, export = latest_reads(transcripts, since_text)
    missing = [widget_id for widget_id in arguments.sources if widget_id not in widget_code]
    if missing:
        print(f"no allowed widget read since {since_text} for: {' '.join(missing)}")
        return 1
    if (arguments.view_out or arguments.export_out) and (view is None or (arguments.export_out and export is None)):
        print(f"no allowed {'view read' if view is None else 'Markdown export'} since {since_text}")
        return 1
    if arguments.view_out and arguments.export_out and view[1] != export[1]:
        print(f"the view is of revision {view[1]} and the export of revision {export[1]}; read or export again")
        return 1
    SOURCES_DIRECTORY.mkdir(parents=True, exist_ok=True)
    for widget_id in arguments.sources:
        timestamp, code = widget_code[widget_id]
        path = SOURCES_DIRECTORY / f"{widget_id}.jsx"
        before = path.read_text(encoding="utf-8") if path.is_file() else None
        path.write_text(code, encoding="utf-8")
        state = "new" if before is None else ("same" if before == code else "changed")
        print(f"{widget_id}  read {timestamp}  {len(code)} characters  sha256 {hashlib.sha256(code.encode()).hexdigest()[:12]}  {state}")
    if arguments.view_out:
        arguments.view_out.write_text(view[2], encoding="utf-8")
        print(f"view of revision {view[1]} (read {view[0]}) -> {arguments.view_out}")
    if arguments.export_out:
        arguments.export_out.write_text(export[2], encoding="utf-8")
        print(f"export of revision {export[1]} (read {export[0]}) -> {arguments.export_out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
