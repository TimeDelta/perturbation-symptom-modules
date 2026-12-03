"""Keep the study sheet's diagrams current with the decisions and the code they depict (the owner, 5 November 2026).

The owner's study sheet is a Claude Docs document outside the repository, so nothing here reads it. What the
repository holds is configs/study_sheet_diagrams.json: one entry per diagram, with the decision rows of
docs/open_decisions.md and the code files it depicts, and a SHA-256 of each, taken when a session last checked the
diagram against them. tests/test_study_sheet_diagrams_current.py fails while any of those has changed since, so a
commit that changes a depicted decision or file does not pass the suite until the diagram is checked, corrected in the
doc where it is wrong, and re-stamped here.

Each diagram shows one of two states, as the owner asked ("there has to be two versions. The most recently built and
according to set decisions"): "built", the code and graph as last built, or "decided", the architecture once every
ruled decision is built. Where the two agree, or where one diagram draws the decided changes over the built picture
(dashed, and said so in its key), that diagram is "built_and_decided"; otherwise the diagram has a partner of the other
state, named in "partner". Diagrams that are dated records (a plan of one day, a measurement on a named graph) are
listed under "records" with the date they stand for; they are not checked against the decisions, since a record is
not revised to match a later one.

A fingerprint says that something changed, not that the diagram is wrong: a dated addition to a row changes its hash.
Re-stamping is the record that a session looked and found the diagram right, or corrected it first.

Since 24 November 2026 the guard has two more kinds of entry and one more kind of depicted thing, because the guard
had missed the pipeline diagrams: they drew the encoder but declared none of the encoder's decisions, so item 37f
changed what they show and nothing flagged them (the owner: "the first architecture diagram shows it so it's not
just the prose and the existing test failed"). The guard checks only what an entry declares, so an entry lists
everything its diagram or passage depicts.
- "passages": prose of the study sheet that describes the architecture, keyed by the block id of its paragraph,
  table or list, checked and stamped like a diagram (the owner, 24 November 2026, extending the rule to the prose:
  "2 yes"). A passage has no state or partner: prose says in its own words which state it describes.
- "items" in `depicts`: amendment items of docs/preregistration.md by id ("37f", "38"), fingerprinted by the
  item's own text, so a diagram can depict one registered ruling without going stale at every amendment, as
  depicting the whole file does.

Since 3 December 2026 the guard also checks the repository's copy of the sheet, docs/study_sheet.md with its figures
in docs/study_sheet_figures/, because the copy is the one the owner reads ("The repository copy is always the one I
mean", after diagrams drawn in the doc on 2 and 3 December were missing from it; "add the guard test please"). Every
diagram and record carries the name of its figure, the SHA-256 of its source as saved in
docs/study_sheet_figures/sources/<widget id>.jsx when it was stamped, and the doc revision it was stamped at; every
passage carries that revision. tests/test_study_sheet_copy_current.py fails while a registered diagram has no figure in
the copy, a figure was rendered from another source than the one stamped (docs/study_sheet_figures/rendered_from.json
records what each PNG was rendered from), the saved source differs from the one stamped, a figure or source belongs to
no entry, or the copy was exported at a revision older than an entry's stamp. What the test cannot see is the doc
itself: a diagram a session edits in the doc is held to the copy by the Stop hook
.claude/hooks/study_sheet_edit_guard.py, and an edit made outside these sessions only by the rule in CLAUDE.md
(Documents).

Usage:
  PYTHONPATH=. python experiments/check_study_sheet_diagrams.py                          # report what is out of date
  PYTHONPATH=. python experiments/check_study_sheet_diagrams.py --stamp ID --revision N  # after checking diagram,
      # record or passage ID (widget or block id) at doc revision N; a diagram or record's source must be saved first
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = REPOSITORY_ROOT / "configs" / "study_sheet_diagrams.json"
DECISION_LOG_PATH = REPOSITORY_ROOT / "docs" / "open_decisions.md"
REGISTRATION_PATH = REPOSITORY_ROOT / "docs" / "preregistration.md"
ENTRY_SECTIONS = ("diagrams", "passages")
# The repository's copy of the sheet, which the owner reads (3 December 2026), and what each figure was rendered from.
STUDY_SHEET_COPY_PATH = REPOSITORY_ROOT / "docs" / "study_sheet.md"
FIGURES_DIRECTORY = REPOSITORY_ROOT / "docs" / "study_sheet_figures"
SOURCES_DIRECTORY = FIGURES_DIRECTORY / "sources"
RENDERED_FROM_PATH = FIGURES_DIRECTORY / "rendered_from.json"
# Sections whose entries are drawn as a figure in the copy: the checked diagrams and the dated records.
FIGURE_SECTIONS = ("diagrams", "records")
# The copy's first paragraph names the revision it was exported from: "(last from revision 228, 3 December 2026)".
COPY_REVISION = re.compile(r"last from revision (\d+),")
FIGURE_LINK = re.compile(r"\]\(study_sheet_figures/([^)/]+)\.png\)")
# An amendment item's heading, `**37f. ...` or, for a sub-item added later inside a bullet, `- **23a. ...`, the form
# mechanistic_pathway_learning.documentation.item_ids_in_registration reads.
ITEM_HEADING = re.compile(r"^(?:- )?\*\*(?P<id>\d+[a-z]?)\.\s")
# What ends an item besides the next item's heading: the next amendment's date line, or the file's closing paragraph.
ITEM_END = re.compile(r"^(?:Amendment, |To fill in:)")
STATES = ("built", "decided", "built_and_decided")


def sha256_of_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def decision_row_text(decision_id: str, log_text: str | None = None) -> str:
    """The one physical line of the decision log that holds this decision's row, struck through or not."""
    log_text = DECISION_LOG_PATH.read_text(encoding="utf-8") if log_text is None else log_text
    row_pattern = re.compile(rf"^\| (?:~~)?{re.escape(decision_id)}(?:~~)? \|")
    rows = [line for line in log_text.splitlines() if row_pattern.match(line)]
    if len(rows) != 1:
        raise ValueError(f"decision {decision_id}: {len(rows)} rows in {DECISION_LOG_PATH.name}, expected 1")
    return rows[0]


def registration_item_text(item_id: str, registration_text: str | None = None) -> str:
    """An amendment item's text, from its heading line to the next item's heading, the next amendment's date line or
    the file's closing paragraph. Item 37's own text is its preamble; 37a to 37o are items of their own."""
    registration_text = REGISTRATION_PATH.read_text(encoding="utf-8") if registration_text is None else registration_text
    lines = registration_text.splitlines()
    starts = [index for index, line in enumerate(lines) if (match := ITEM_HEADING.match(line)) and match.group("id") == item_id]
    if len(starts) != 1:
        raise ValueError(f"amendment item {item_id}: {len(starts)} headings in {REGISTRATION_PATH.name}, expected 1")
    end = len(lines)
    for index in range(starts[0] + 1, len(lines)):
        if ITEM_HEADING.match(lines[index]) or ITEM_END.match(lines[index]):
            end = index
            break
    return "\n".join(lines[starts[0]:end])


def current_fingerprints(depicts: dict) -> dict[str, str]:
    """{"decision:9.112": sha256, "item:37f": sha256, "file:path": sha256} for what a diagram or passage depicts, as
    the working tree holds it."""
    log_text = DECISION_LOG_PATH.read_text(encoding="utf-8")
    fingerprints = {}
    for decision_id in depicts.get("decisions", []):
        fingerprints[f"decision:{decision_id}"] = sha256_of_text(decision_row_text(decision_id, log_text))
    if depicts.get("items"):
        registration_text = REGISTRATION_PATH.read_text(encoding="utf-8")
        for item_id in depicts["items"]:
            fingerprints[f"item:{item_id}"] = sha256_of_text(registration_item_text(item_id, registration_text))
    for relative_path in depicts.get("files", []):
        path = REPOSITORY_ROOT / relative_path
        if not path.is_file():
            raise FileNotFoundError(f"{relative_path} is named by configs/study_sheet_diagrams.json and does not exist")
        fingerprints[f"file:{relative_path}"] = hashlib.sha256(path.read_bytes()).hexdigest()
    return fingerprints


def read_registry() -> dict:
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def registry_problems(registry: dict) -> list[str]:
    """Shape errors: a state that is not one of STATES, a partner missing or not pointing back, a differing pair."""
    problems = []
    diagrams = registry["diagrams"]
    for widget_id, entry in diagrams.items():
        state = entry.get("state")
        if state not in STATES:
            problems.append(f"{widget_id}: state {state!r} is not one of {STATES}")
        partner = entry.get("partner")
        if state == "built_and_decided":
            if partner:
                problems.append(f"{widget_id}: a diagram showing both states has no partner, but names {partner}")
            continue
        if not partner:
            problems.append(f"{widget_id}: a {state} diagram needs its partner of the other state")
        elif partner not in diagrams:
            problems.append(f"{widget_id}: partner {partner} is not in the registry")
        else:
            other = diagrams[partner]
            if other.get("partner") != widget_id:
                problems.append(f"{widget_id}: partner {partner} does not name it back")
            if {state, other.get("state")} != {"built", "decided"}:
                problems.append(f"{widget_id}: a pair is one built and one decided diagram, not {state} and {other.get('state')}")
    for block_id, entry in registry.get("passages", {}).items():
        if "state" in entry or "partner" in entry:
            problems.append(f"{block_id}: a passage says in its own words which state it describes, so it has no state or partner")
        if not any(entry.get("depicts", {}).get(kind) for kind in ("decisions", "items", "files")):
            problems.append(f"{block_id}: a passage depicts at least one decision, amendment item or file")
    shared = set(registry["diagrams"]) & set(registry.get("passages", {}))
    problems += [f"{entry_id}: listed both as a diagram and as a passage" for entry_id in sorted(shared)]
    shared_with_records = set(registry["diagrams"]) & set(registry.get("records", {}))
    problems += [f"{entry_id}: listed both as a diagram and as a record" for entry_id in sorted(shared_with_records)]
    for widget_id, entry in registry.get("records", {}).items():
        if not isinstance(entry, dict) or not entry.get("title"):
            problems.append(f"{widget_id}: a record is an object with a title (the date it stands for)")
    return problems


def stale_items(entry: dict) -> list[str]:
    """What a diagram depicts that changed since it was stamped (or was never stamped)."""
    recorded = entry.get("fingerprints", {})
    now = current_fingerprints(entry.get("depicts", {}))
    changed = [key for key, value in now.items() if recorded.get(key) != value]
    dropped = [key for key in recorded if key not in now]
    return changed + [f"{key} (no longer depicted; stamp again)" for key in dropped]


def head_commit() -> str:
    completed = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPOSITORY_ROOT, capture_output=True, text=True)
    return completed.stdout.strip() or "unknown"


def entries(registry: dict):
    """(section, id, entry) for every checked diagram and passage."""
    for section in ENTRY_SECTIONS:
        for entry_id, entry in registry.get(section, {}).items():
            yield section, entry_id, entry


def sha256_of_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def figure_entries(registry: dict):
    """(section, widget id, entry) for every diagram and record, each drawn as one figure in the copy."""
    for section in FIGURE_SECTIONS:
        for widget_id, entry in registry.get(section, {}).items():
            yield section, widget_id, entry


def copy_revision(copy_text: str) -> int | None:
    """The doc revision the copy says it was exported from, or None if its first paragraph names none."""
    match = COPY_REVISION.search(copy_text)
    return int(match.group(1)) if match else None


def copy_problems(registry: dict, figures_directory: Path = FIGURES_DIRECTORY,
                  copy_path: Path = STUDY_SHEET_COPY_PATH) -> list[str]:
    """Where the repository's copy of the sheet does not hold what the registry says was stamped (3 December 2026)."""
    problems = []
    sources_directory = figures_directory / "sources"
    rendered_from_path = figures_directory / "rendered_from.json"
    rendered_from = json.loads(rendered_from_path.read_text(encoding="utf-8")) if rendered_from_path.is_file() else {}
    copy_text = copy_path.read_text(encoding="utf-8") if copy_path.is_file() else ""
    exported_at = copy_revision(copy_text)
    if exported_at is None:
        problems.append(f"{copy_path.name} names no doc revision in its first paragraph (\"last from revision N, ...\")")
    linked_figures = FIGURE_LINK.findall(copy_text)
    figure_owner: dict[str, str] = {}
    for section, widget_id, entry in figure_entries(registry):
        label = f"{widget_id} ({entry.get('title', '')})"
        figure = entry.get("figure")
        if not figure:
            problems.append(f"{label}: no figure named; render it into the copy and name it in the registry")
            continue
        if figure in figure_owner:
            problems.append(f"{label}: figure {figure} is also {figure_owner[figure]}'s")
        figure_owner[figure] = widget_id
        source_path = sources_directory / f"{widget_id}.jsx"
        stamped_source = entry.get("source_sha256")
        if not source_path.is_file():
            problems.append(f"{label}: its source is not saved at {source_path.relative_to(figures_directory.parent.parent)}")
        elif sha256_of_file(source_path) != stamped_source:
            problems.append(f"{label}: the saved source is not the one stamped; check the diagram, then stamp it again")
        rendered = rendered_from.get(figure)
        png_path = figures_directory / f"{figure}.png"
        if not png_path.is_file():
            problems.append(f"{label}: {figure}.png is missing from the copy")
        elif not rendered or rendered.get("widget") != widget_id or rendered.get("source_sha256") != stamped_source:
            problems.append(f"{label}: {figure}.png was not rendered from the source stamped; render it again")
        elif rendered.get("png_sha256") != sha256_of_file(png_path):
            problems.append(f"{label}: {figure}.png is not the image rendered_from.json records; render it again")
        if linked_figures.count(figure) != 1:
            problems.append(f"{label}: {copy_path.name} shows {figure}.png {linked_figures.count(figure)} times, not once")
        revision = entry.get("revision")
        if not isinstance(revision, int):
            problems.append(f"{label}: no doc revision stamped")
        elif exported_at is not None and revision > exported_at:
            problems.append(f"{label}: stamped at doc revision {revision}, after the copy's export at {exported_at}; export again")
    for block_id, entry in registry.get("passages", {}).items():
        revision = entry.get("revision")
        if not isinstance(revision, int):
            problems.append(f"{block_id} ({entry.get('title', '')}): no doc revision stamped")
        elif exported_at is not None and revision > exported_at:
            problems.append(f"{block_id} ({entry.get('title', '')}): stamped at doc revision {revision}, after the copy's "
                            f"export at {exported_at}; export again")
    for figure in sorted(set(linked_figures) - set(figure_owner)):
        problems.append(f"{copy_path.name} shows {figure}.png, which no diagram or record of the registry names")
    for png_path in sorted(figures_directory.glob("*.png")):
        if png_path.stem not in figure_owner:
            problems.append(f"{png_path.name} belongs to no diagram or record of the registry")
    registered_widgets = {widget_id for _, widget_id, _ in figure_entries(registry)}
    for source_path in sorted(sources_directory.glob("*")) if sources_directory.is_dir() else []:
        if source_path.suffix != ".jsx" or source_path.stem not in registered_widgets:
            problems.append(f"sources/{source_path.name} belongs to no diagram or record of the registry")
    for figure in sorted(set(rendered_from) - set(figure_owner)):
        problems.append(f"rendered_from.json records {figure}, which no diagram or record of the registry names")
    return problems


def stamp(widget_id: str, revision: int) -> None:
    """Record that the diagram or record (by widget id) or passage (by block id) was checked, at doc revision
    `revision`, against what it depicts now; for a diagram or record, also the SHA-256 of its source as saved in
    docs/study_sheet_figures/sources/. A record depicts nothing, so it gets no fingerprints."""
    registry = read_registry()
    sections = [section for section in ENTRY_SECTIONS + ("records",) if widget_id in registry.get(section, {})]
    if not sections:
        raise SystemExit(f"{widget_id} is not in {REGISTRY_PATH.relative_to(REPOSITORY_ROOT)}")
    section = sections[0]
    entry = registry[section][widget_id]
    if section in FIGURE_SECTIONS:
        source_path = SOURCES_DIRECTORY / f"{widget_id}.jsx"
        if not source_path.is_file():
            raise SystemExit(f"save the diagram's current source at {source_path.relative_to(REPOSITORY_ROOT)} first "
                             "(experiments/extract_study_sheet_reads.py)")
        entry["source_sha256"] = sha256_of_file(source_path)
    if section in ENTRY_SECTIONS:
        entry["fingerprints"] = current_fingerprints(entry.get("depicts", {}))
    entry["revision"] = revision
    entry["checked"] = datetime.date.today().isoformat()
    entry["checked_at_commit"] = head_commit()
    REGISTRY_PATH.write_text(json.dumps(registry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"stamped {widget_id} ({entry.get('title', '')}) at {entry['checked_at_commit']}, doc revision {revision}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--stamp", metavar="ID", help="record that this diagram or record (widget id) or passage (block "
                                                     "id) was checked against what it depicts now")
    parser.add_argument("--revision", type=int, help="with --stamp: the doc revision the entry was checked at")
    arguments = parser.parse_args()
    if arguments.stamp:
        if arguments.revision is None:
            parser.error("--stamp needs --revision, the doc revision the entry was checked at")
        stamp(arguments.stamp, arguments.revision)
        return 0
    registry = read_registry()
    problems = registry_problems(registry)
    for section, entry_id, entry in entries(registry):
        for item in stale_items(entry):
            problems.append(f"{entry_id} ({entry.get('title', '')}): {item} changed since it was checked")
    problems += copy_problems(registry)
    print("\n".join(problems) if problems else "every study-sheet diagram and passage is current with what it depicts, "
                                                "and the repository's copy holds them")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
