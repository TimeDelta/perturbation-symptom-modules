"""Generate docs/status.md, the one page that says what is current, from things that cannot be stale by construction:
the release manifests, configs/registered_rules.json, the git history of the decision log, the document register and
the git log (docs/documentation_process.md). It also renders the release counts into the block README.md carries
between `<!-- generated:release_counts -->` markers, so the README restates no number by hand, and writes docs/README.md,
the landing page of the docs directory (experiments/generate_docs_index.py), so a document added or retitled reaches the
landing page in the same step. Since 2 December 2026 it also draws docs/generated/decisions_badge.svg, the badge README.md
shows, from the sort of the open decisions in configs/decision_status.json (experiments/check_decision_status.py).

What goes in and what stays out. In: the data releases and their counts, the registered rules and their amendments,
the decisions open and closed, the state of the documents (which are generated and when, which living documents are
due for review, which refer to files that changed after they were last reviewed). Out, deliberately: anything about a
container, a session or a running job. That state lives on a machine's disk (`bash scripts/resume_jobs.sh --status`)
and the day it was written into a committed document it was already wrong somewhere else (decision 9.47).

Usage:
  python experiments/generate_status.py            # writes docs/status.md, the README block, docs/README.md and the badge
  python experiments/generate_status.py --check    # fails if any of them is out of date against the sources
  python experiments/generate_status.py --review   # the review diagnostics, which depend on today and on HEAD and are never committed
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

from experiments.check_decision_status import CLASSES, classes_of_open_decisions, read_status
from experiments.generate_decision_history import read_history, sort_key
from experiments.generate_docs_index import INDEX_PATH as DOCS_INDEX_PATH
from experiments.generate_docs_index import index_is_current, rendered_index
from mechanistic_pathway_learning.documentation import (
    refuse_on_shallow_history,
    REPOSITORY_ROOT,
    STAMP_POLICY_DATE,
    DECISION_LOG_PATH,
    dangling_paths,
    head_commit,
    last_change_dates,
    load_registry,
    newest_content_changes,
    parse_stamp,
    provenance_stamp,
    referenced_repository_paths,
    sha256_of,
    unregistered_and_missing,
    without_stamp,
    write_generated_page,
)

LATEST_DECISIONS_PREFIX = "Most recently recorded: "
DEFAULT_OUTPUT_PATH = REPOSITORY_ROOT / "docs" / "status.md"
README_PATH = REPOSITORY_ROOT / "README.md"
RELEASES_ROOT = REPOSITORY_ROOT / "data" / "releases"
REGISTERED_RULES_PATH = REPOSITORY_ROOT / "configs" / "registered_rules.json"
AMENDMENT_HISTORY_PATH = REPOSITORY_ROOT / "docs" / "amendment_history.md"
README_BLOCK_START = "<!-- generated:release_counts -->"
README_BLOCK_END = "<!-- /generated:release_counts -->"
BADGE_PATH = REPOSITORY_ROOT / "docs" / "generated" / "decisions_badge.svg"
DECISION_STATUS_PATH = REPOSITORY_ROOT / "configs" / "decision_status.json"
REVIEW_INTERVAL_DAYS = 60


def thousands(value) -> str:
    return f"{value:,}" if isinstance(value, int) else str(value)


# ----------------------------------------------------------------------------------------------------------------------
# sources


def release_summaries() -> list[dict]:
    summaries = []
    for release_dir in sorted(RELEASES_ROOT.glob("v*")):
        manifest_path = release_dir / "MANIFEST.json"
        if not manifest_path.exists():
            continue
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        tables = {}
        for relative_path, record in manifest.get("files", {}).items():
            if relative_path.endswith(".parquet") and record.get("rows") is not None:
                tables[relative_path[: -len(".parquet")]] = record["rows"]
        graph = {}
        for graph_name in ("graph_full", "graph"):
            summary_path = release_dir / graph_name / "graph_summary.json"
            if summary_path.exists():
                summary = json.loads(summary_path.read_text(encoding="utf-8"))
                graph[graph_name] = {"nodes": sum(summary.get("nodes_by_type", {}).values()), "edges": sum(summary.get("edges_by_relation", {}).values())}
        evidence = {}
        for evidence_name in ("evidence_full", "evidence_slice_sweeps", "evidence_two_entries"):
            summary_path = release_dir / evidence_name / "evidence_summary.json"
            if summary_path.exists():
                summary = json.loads(summary_path.read_text(encoding="utf-8"))
                evidence[evidence_name] = {"observations": summary.get("observations"), "perturbations": summary.get("distinct_perturbations"),
                                           "symptoms": len(summary.get("by_symptom", {}))}
        summaries.append({"version": manifest.get("version", release_dir.name), "created": manifest.get("created"), "git_commit": manifest.get("git_commit", "")[:7],
                          "files": len(manifest.get("files", {})), "amendments": len(manifest.get("amendments", [])), "tables": tables, "graph": graph, "evidence": evidence})
    return summaries


def registered_rules() -> dict:
    registry = json.loads(REGISTERED_RULES_PATH.read_text(encoding="utf-8"))
    # the rules sit under the "rules" key beside the "_"-prefixed notes; a file without that key holds them at the top
    rules = registry.get("rules", registry)
    ids = [key for key in rules if not key.startswith("_")]
    amendments = 0
    if AMENDMENT_HISTORY_PATH.exists():
        text = AMENDMENT_HISTORY_PATH.read_text(encoding="utf-8")
        amendments = len(re.findall(r"^### ", text, flags=re.MULTILINE))
    return {"count": len(ids), "ids": ids, "amendments": amendments}


def decisions() -> dict:
    history = read_history()
    timelines = sorted(history.timelines.values(), key=lambda timeline: sort_key(timeline.identifier))
    open_ids = [timeline.identifier for timeline in timelines if timeline.status == "open"]
    log_text = DECISION_LOG_PATH.read_text(encoding="utf-8") if DECISION_LOG_PATH.exists() else ""
    # Who each open row waits on is the sort of configs/decision_status.json (2 December 2026). Before it, every open
    # row without the **nothing owed** marker was listed as waiting on the owner, which counted rows waiting on a build.
    sorted_ids = classes_of_open_decisions(log_text, read_status(DECISION_STATUS_PATH) if DECISION_STATUS_PATH.exists() else {})
    by_class = {name: [identifier for identifier in open_ids if identifier in set(members)] for name, members in sorted_ids.items()}
    classified = {identifier for name in CLASSES for identifier in sorted_ids[name]}
    closed_ids = [timeline.identifier for timeline in timelines if timeline.status == "closed"]
    latest = sorted(timelines, key=lambda timeline: (timeline.recorded_date, timeline.identifier))[-5:]
    return {"open": open_ids, "awaiting_owner": by_class["owner"], "owed_by_a_session": by_class["session"], "external": by_class["external"],
            "owing_nothing": by_class["record"], "unsorted": [identifier for identifier in open_ids if identifier not in classified],
            "closed": closed_ids, "dropped": [timeline.identifier for timeline in timelines if timeline.status == "dropped"],
            "latest": [(timeline.identifier, timeline.recorded_date, timeline.status) for timeline in latest],
            "duplicated": history.duplicated_now, "literal_newlines": history.literal_newlines_now}


def commits_touching_since(paths: set[str], since_commit: str, root: Path = REPOSITORY_ROOT) -> list[str]:
    """Paths whose text changed in a commit after `since_commit`. A commit that only moved a file (git's R100, as the
    docs/ reorganization of 20 November 2026 did) is not a change to it, and the file's history is followed back
    through the move, so a living document that names a moved file is not reported as due for that reason."""
    present = sorted(path for path in paths if (root / path).exists())
    if not present:
        return []
    try:
        changed = newest_content_changes(present, root, since=since_commit)
    except subprocess.CalledProcessError:  # an as_of_commit the log no longer holds, after a rebase
        return [f"{path} (as_of_commit {since_commit} is not in the log)" for path in present]
    return [path for path in present if path in changed]


def documents(today: date, with_review: bool = True) -> dict:
    """What the register says of every document. `with_review` adds which files each living document names changed
    since its review; only --review prints that, so the page is written without it."""
    registry = load_registry()
    unregistered, missing = unregistered_and_missing(registry)
    by_class: dict[str, list[str]] = {}
    for path, entry in registry.items():
        by_class.setdefault(entry.document_class, []).append(path)
    unstamped, stamped = [], []
    changed_on = last_change_dates(by_class.get("generated", []))
    for path in by_class.get("generated", []):
        file_path = REPOSITORY_ROOT / path
        if not file_path.exists():
            continue
        stamp = parse_stamp(file_path.read_text(encoding="utf-8", errors="replace"))
        changed = changed_on[path]
        (stamped if stamp else unstamped).append((path, changed.isoformat() if changed else "?", stamp))
    unstamped.sort(key=lambda item: item[1])
    living_rows = []
    for path in by_class.get("living", []):
        entry = registry[path].fields
        reviewed = entry.get("reviewed")
        reviewed_date = date.fromisoformat(reviewed) if reviewed else None
        overdue = reviewed_date is not None and (today - reviewed_date).days > REVIEW_INTERVAL_DAYS
        text = (REPOSITORY_ROOT / path).read_text(encoding="utf-8", errors="replace") if (REPOSITORY_ROOT / path).exists() else ""
        changed_since = (commits_touching_since(referenced_repository_paths(text), entry["as_of_commit"])
                         if with_review and entry.get("as_of_commit") else [])
        living_rows.append({"path": path, "reviewed": reviewed or "?", "as_of_commit": entry.get("as_of_commit", "?"), "overdue": overdue,
                            "changed_since": changed_since,
                            # an absent path the register explains (names_absent_paths, with its reason) is not reported,
                            # the rule tests/test_documentation_process.py holds the documents to; before 27 November 2026
                            # this diagnostic reported those too, so it named five deliberate mentions as dangling
                            "dangling": [missing for missing in dangling_paths(text) if missing not in entry.get("names_absent_paths", {})]})
    frozen_rows = []
    for path in by_class.get("frozen", []):
        entry = registry[path].fields
        actual = sha256_of(REPOSITORY_ROOT / path) if (REPOSITORY_ROOT / path).exists() else ""
        frozen_rows.append({"path": path, "intact": actual == entry.get("sha256"), "sha256": actual[:16]})
    return {"counts": {name: len(paths) for name, paths in sorted(by_class.items())}, "unregistered": unregistered, "missing": missing,
            "unstamped": unstamped, "stamped": len(stamped), "living": living_rows, "frozen": frozen_rows,
            "drafts": by_class.get("draft", []), "records": len(by_class.get("record", []))}


# ----------------------------------------------------------------------------------------------------------------------
# rendering


def render_release_counts(summaries: list[dict]) -> list[str]:
    lines = []
    for summary in summaries:
        parts = []
        for graph_name, counts in summary["graph"].items():
            parts.append(f"`{graph_name}` {thousands(counts['nodes'])} nodes and {thousands(counts['edges'])} edges")
        for evidence_name, counts in summary["evidence"].items():
            parts.append(f"`{evidence_name}` {thousands(counts['observations'])} observations over {thousands(counts['perturbations'])} perturbations and {counts['symptoms']} symptoms")
        lines.append(f"- `data/releases/{summary['version']}` (created {summary['created']}, commit {summary['git_commit']}, {summary['files']} files, "
                     f"{summary['amendments']} manifest amendment{'s' if summary['amendments'] != 1 else ''}): " + "; ".join(parts) + ".")
    return lines


def render(stamp: str, summaries: list[dict], rules: dict, decided: dict, docs: dict, today: date) -> str:
    lines = ["# Status (generated by experiments/generate_status.py — do not edit by hand)", "", stamp, "",
             "What is current in this repository, read from the release manifests, `configs/registered_rules.json`, the git history of the decision log "
             "and the document register. Nothing here describes a container, a session or a running job: that state is on a machine's disk "
             "(`bash scripts/resume_jobs.sh --status`), and a committed statement about it is stale the moment another machine reads it. The stamp "
             "above names the run that last changed this page: a later run that finds nothing else to change leaves the page as it is, so the stamp may be "
             "older than the last check. `git log -1` says where the code is now.", "",
             "## Data releases", "", *render_release_counts(summaries), ""]
    for summary in summaries:
        lines.append(f"Tables of `{summary['version']}` by row count: " + ", ".join(f"{name} {thousands(rows)}" for name, rows in sorted(summary["tables"].items())) + ".")
    lines.extend(["", "## Registration", "",
                  f"{rules['count']} registered rules in `configs/registered_rules.json` ({', '.join(rules['ids'])}), asserted against the code by "
                  f"`tests/test_registration_matches_the_code.py`; {rules['amendments']} amendment{'s' if rules['amendments'] != 1 else ''} since the baseline in "
                  "`docs/amendment_history.md`.", "",
                  "## Decisions", "",
                  f"{len(decided['open'])} not closed and {len(decided['closed'])} closed in `docs/open_decisions.md` (timeline in `docs/decision_history.md`). "
                  "Not closed says only that the row's id is not struck through: many of these are ruled on already and stay for a build or as a record. "
                  "Who each of them waits on is read from the row and kept in `configs/decision_status.json`, with the reason for each "
                  "(`experiments/check_decision_status.py`).", "",
                  f"- Waiting on the owner ({len(decided['awaiting_owner'])}): {', '.join(decided['awaiting_owner']) or 'none'}.",
                  f"- Owed by a session first, a build, a measurement, an amendment or a Fable pass ({len(decided['owed_by_a_session'])}): "
                  f"{', '.join(decided['owed_by_a_session']) or 'none'}.",
                  f"- Waiting on someone outside the project ({len(decided['external'])}): {', '.join(decided['external']) or 'none'}.",
                  f"- Nothing owed on the row, kept as a record ({len(decided['owing_nothing'])}): {', '.join(decided['owing_nothing']) or 'none'}.",
                  *([f"- Not yet sorted ({len(decided['unsorted'])}): {', '.join(decided['unsorted'])}."] if decided["unsorted"] else []), ""])
    lines.append(LATEST_DECISIONS_PREFIX + "; ".join(f"{identifier} ({recorded}, {status})" for identifier, recorded, status in decided["latest"]) + ".")
    log_defects = []
    if decided["duplicated"]:
        log_defects.append(f"ids used twice: {', '.join(decided['duplicated'])}")
    if decided["dropped"]:
        log_defects.append(f"ids dropped from the log: {', '.join(decided['dropped'])}")
    if decided["literal_newlines"]:
        log_defects.append(f"literal `\\n` on line{'s' if len(decided['literal_newlines']) > 1 else ''} {', '.join(map(str, decided['literal_newlines']))}")
    lines.extend(["", "Log defects: " + ("; ".join(log_defects) + "." if log_defects else "none."), ""])
    lines.extend(["## Documents", "",
                  "By class (`configs/documentation_registry.json`): " + ", ".join(f"{name} {count}" for name, count in docs["counts"].items()) + ".", ""])
    if docs["unregistered"] or docs["missing"]:
        lines.append("Register defects: " + "; ".join(filter(None, [f"unregistered {', '.join(docs['unregistered'])}" if docs["unregistered"] else "",
                                                                     f"registered but untracked {', '.join(docs['missing'])}" if docs["missing"] else ""])) + ".")
        lines.append("")
    for row in docs["frozen"]:
        lines.append(f"Frozen: `{row['path']}` {'intact' if row['intact'] else 'CHANGED'} (sha256 {row['sha256']}...).")
    lines.extend(["", f"Generated documents: {docs['stamped']} carry a provenance stamp (script, date, commit); {len(docs['unstamped'])} were generated before the "
                  f"stamp existed ({STAMP_POLICY_DATE.isoformat()}) and say only which script wrote them. Their last change in git is the only date they have; "
                  "the oldest describe runs or tables that live on the disk of the container that made them (every container of this project is kept), "
                  "not in this repository:", ""])
    for path, changed, _ in docs["unstamped"][:12]:
        lines.append(f"- `{path}` last changed {changed}")
    if len(docs["unstamped"]) > 12:
        lines.append(f"- and {len(docs['unstamped']) - 12} more; `python experiments/register_documents.py --report` lists every one")
    lines.extend(["", "Living documents (reviewed = last read against the repository, at the commit named). Whether a review is due depends on "
                  f"today's date ({REVIEW_INTERVAL_DAYS} days) and on what changed after that commit, so it is not written here, where it would be stale "
                  "the next day; `python experiments/generate_status.py --review` prints it.", "",
                  "| document | reviewed | as of |", "| --- | --- | --- |"])
    for row in docs["living"]:
        lines.append(f"| `{row['path']}` | {row['reviewed']} | {row['as_of_commit']} |")
    lines.extend(["", f"Records: {docs['records']} dated documents that are corrected by a dated addition rather than an edit. Drafts awaiting the owner: "
                  + (", ".join(f"`{path}`" for path in docs["drafts"]) if docs["drafts"] else "none") + ".", ""])
    return "\n".join(lines)


def render_review(docs: dict, today: date) -> str:
    """The diagnostics that depend on today and on HEAD: which living documents are due for a review and why. Printed,
    never committed, because a committed copy is wrong by the next commit or the next day."""
    lines = [f"Review diagnostics as of {today.isoformat()} at commit {head_commit()} (a review is due after {REVIEW_INTERVAL_DAYS} days, "
             "or when a file the document names changed after its as_of_commit):", ""]
    for row in docs["living"]:
        due = "overdue" if row["overdue"] else ("due" if row["changed_since"] else "current")
        changed = ", ".join(row["changed_since"][:8]) + (f" and {len(row['changed_since']) - 8} more" if len(row["changed_since"]) > 8 else "")
        lines.append(f"  {due:8s} {row['path']}  (reviewed {row['reviewed']} at {row['as_of_commit']})" + (f": changed since: {changed}" if changed else ""))
        if row["dangling"]:
            lines.append(f"           names paths not in the tree, unexplained in the register: {', '.join(row['dangling'])}")
    return "\n".join(lines)


def only_pending_decisions_dated(committed: str, rendered: str) -> bool:
    """True when the committed page differs from the rendering only in the line naming the latest decisions, where a
    decision the committed page called uncommitted now carries the date of the commit that holds it. The page is
    generated before the commit that records a decision exists, so that one-commit lag is the mechanism working as
    designed (the same tolerance as experiments/generate_decision_history.py); any other difference is stale."""
    committed_lines, rendered_lines = without_stamp(committed).splitlines(), without_stamp(rendered).splitlines()
    if len(committed_lines) != len(rendered_lines):
        return False
    for committed_line, rendered_line in zip(committed_lines, rendered_lines):
        if committed_line == rendered_line:
            continue
        if not (committed_line.startswith(LATEST_DECISIONS_PREFIX) and rendered_line.startswith(LATEST_DECISIONS_PREFIX) and "(uncommitted," in committed_line
                and "(uncommitted," not in rendered_line):
            return False
    return True


def readme_with_block(readme_text: str, block_lines: list[str]) -> str:
    if README_BLOCK_START not in readme_text or README_BLOCK_END not in readme_text:
        raise ValueError(f"README.md has no {README_BLOCK_START} ... {README_BLOCK_END} block")
    before, rest = readme_text.split(README_BLOCK_START, 1)
    _, after = rest.split(README_BLOCK_END, 1)
    return before + README_BLOCK_START + "\n" + "\n".join(block_lines) + "\n" + README_BLOCK_END + after


# Widths of Verdana at 11 px, the face badges are set in, for the characters the badge uses; anything else counts as
# 7 px. They only size the segments: each text carries textLength, so a renderer with another face scales the text to
# the width computed here rather than overflowing it.
BADGE_CHARACTER_WIDTHS = {**{digit: 7.0 for digit in "0123456789"}, " ": 3.9, ",": 4.0, "a": 6.7, "b": 6.9, "c": 5.8, "d": 6.9,
                          "e": 6.6, "f": 3.9, "g": 6.9, "h": 7.0, "i": 3.0, "k": 6.5, "l": 3.0, "m": 10.7, "n": 7.0, "o": 6.7,
                          "p": 6.9, "r": 4.7, "s": 5.8, "t": 4.3, "u": 7.0, "v": 6.5, "w": 9.0, "y": 6.5}
BADGE_PADDING = 6
# Each fill keeps white text at a contrast ratio of at least 5:1 (WCAG AA asks 4.5:1 for small text).
BADGE_FILLS = {"label": "#555555", "owner": "#a84d00", "session": "#0a5ea8", "external": "#7a3e9d", "record": "#2e6b3e",
               "unsorted": "#b3261e", "total": "#4b5563"}


def badge_text_width(text: str) -> float:
    return round(sum(BADGE_CHARACTER_WIDTHS.get(character, 7.0) for character in text), 1)


def render_decision_badge(decided: dict) -> str:
    """docs/generated/decisions_badge.svg: what README.md shows of the decision log. Every class of the open rows, then
    their total and the closed rows, all from decisions(), so the class counts add up to that total: until 27 December
    2026 the badge drew only the owner's and the sessions' rows beside a total that also held the other two classes. The
    total is labelled "not closed" and not "open" because it holds rows ruled on already (the owner, 27 December 2026).
    Rows not sorted yet are drawn only when there are any, as on docs/status.md."""
    class_counts = [(f"{len(decided['awaiting_owner'])} waiting on the owner", BADGE_FILLS["owner"]),
                    (f"{len(decided['owed_by_a_session'])} owed by a session", BADGE_FILLS["session"]),
                    (f"{len(decided['external'])} external", BADGE_FILLS["external"]),
                    (f"{len(decided['owing_nothing'])} nothing owed", BADGE_FILLS["record"])]
    if decided["unsorted"]:
        class_counts.append((f"{len(decided['unsorted'])} not yet sorted", BADGE_FILLS["unsorted"]))
    open_count, closed_count = len(decided["open"]), len(decided["closed"])
    segments = [("decisions", BADGE_FILLS["label"]), *class_counts, (f"{open_count} not closed, {closed_count} closed", BADGE_FILLS["total"])]
    summary = "Decisions: " + ", ".join(text for text, _ in class_counts) + f"; {open_count} not closed and {closed_count} closed"
    widths = [badge_text_width(text) + 2 * BADGE_PADDING for text, _ in segments]
    total_width = round(sum(widths), 1)
    rectangles, texts, left = [], [], 0.0
    for (text, fill), width in zip(segments, widths):
        rectangles.append(f'<rect x="{left:g}" width="{width:g}" height="20" fill="{fill}"/>')
        middle = left + width / 2
        texts.append(f'<text x="{middle:g}" y="14" textLength="{width - 2 * BADGE_PADDING:g}" lengthAdjust="spacingAndGlyphs">{text}</text>')
        left = round(left + width, 1)
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_width:g}" height="20" role="img" aria-label="{summary}">',
        "<!-- Generated by experiments/generate_status.py from docs/open_decisions.md and configs/decision_status.json; do not edit by hand. -->",
        f"<title>{summary}</title>",
        '<clipPath id="rounded"><rect width="100%" height="20" rx="3"/></clipPath>',
        '<g clip-path="url(#rounded)">', *rectangles, "</g>",
        '<g fill="#ffffff" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11">', *texts, "</g>",
        "</svg>", ""])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT_PATH)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--review", action="store_true", help="print the review diagnostics (due reviews, files changed since) and write nothing")
    parser.add_argument("--allow-shallow", action="store_true",
                        help="write the page even from a shallow clone, whose truncated history makes it wrong")
    arguments = parser.parse_args()
    refuse_on_shallow_history("experiments/generate_status.py", arguments.allow_shallow)
    today = date.today()
    if arguments.review:
        print(render_review(documents(today), today))
        return 0
    summaries = release_summaries()
    rendered = render(provenance_stamp("experiments/generate_status.py", ["data/releases/*/MANIFEST.json", "configs/registered_rules.json",
                                                                          "configs/documentation_registry.json", "the git log"]),
                      summaries, registered_rules(), decided := decisions(), documents(today, with_review=False), today)
    badge = render_decision_badge(decided)
    readme_text = README_PATH.read_text(encoding="utf-8")
    readme_rendered = readme_with_block(readme_text, render_release_counts(summaries))
    docs_index = rendered_index()
    if arguments.check:
        stale = []
        if not arguments.output.exists() or not only_pending_decisions_dated(arguments.output.read_text(encoding="utf-8"), rendered):
            stale.append(str(arguments.output))
        if readme_rendered != readme_text:
            stale.append("README.md release_counts block")
        if not DOCS_INDEX_PATH.exists() or not index_is_current(DOCS_INDEX_PATH.read_text(encoding="utf-8"), docs_index):
            stale.append("docs/README.md")
        if not BADGE_PATH.exists() or BADGE_PATH.read_text(encoding="utf-8") != badge:
            stale.append(str(BADGE_PATH.relative_to(REPOSITORY_ROOT)))
        if stale:
            print("out of date: " + ", ".join(stale) + "; run experiments/generate_status.py")
            return 1
        print("docs/status.md, the README block, docs/README.md and the decisions badge are current")
        return 0
    written = write_generated_page(arguments.output, rendered)
    write_generated_page(DOCS_INDEX_PATH, docs_index)
    BADGE_PATH.write_text(badge, encoding="utf-8")
    if readme_rendered != readme_text:
        README_PATH.write_text(readme_rendered, encoding="utf-8")
        print("updated the README release_counts block")
    print(f"{'wrote' if written else 'unchanged:'} {arguments.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
