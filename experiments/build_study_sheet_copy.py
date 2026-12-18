"""Write docs/study_sheet.md, the repository's copy of the owner's study sheet, from the doc's Markdown export.

The copy is the version the owner reads (the owner, 3 December 2026: "The repository copy is always the one I mean"),
so it is refreshed in the same turn as every change to the doc (CLAUDE.md, Documents). The doc's Markdown export
leaves every embedded widget out and writes a one-line placeholder in its place; this puts in its place the diagram's
PNG from docs/study_sheet_figures/ followed by its caption, matching placeholders to widgets through the view XML,
which lists the embeds in order with their captions and widget ids. A figure's name is its entry's "figure" in
configs/study_sheet_diagrams.json, so an embedded widget the registry does not name stops the build: register it,
save its source and render it first. The first paragraph says which doc revision the copy is from; the test
tests/test_study_sheet_copy_current.py compares that revision with the stamps.

The export has written that placeholder in two forms. Until December 2026 it was `&#91;embedded content:
<caption>\\]`, the caption alone. The export of revision 293, read from the connector on 18 December 2026, writes
`*<kind>: <title> (<caption>)*` instead: one italic line carrying the widget's kind ("Diagram" or "Chart"), its own
title, and its caption in parentheses, with Markdown escapes (`registered\\_rules.json`). This reads both forms and
holds each one to the caption of the embed it falls to, so a third form stops the build instead of dropping a
diagram out of the copy. An italic line of the prose shaped like the newer form ("Word: something (something)")
would be counted as a placeholder and stop the build on the count; no line of the sheet reads that way today.

Usage, after experiments/extract_study_sheet_reads.py has written the export and the view of one revision:
  PYTHONPATH=. python experiments/build_study_sheet_copy.py --export <export.md> --view <view.xml>

Adapted on 3 December 2026 from the scratch script that built every earlier copy, whose figure names were a table
in the script itself.
"""
from __future__ import annotations

import argparse
import datetime
import html
import json
import re
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
COPY_PATH = REPOSITORY_ROOT / "docs" / "study_sheet.md"
REGISTRY_PATH = REPOSITORY_ROOT / "configs" / "study_sheet_diagrams.json"
TITLE = "# Perturbation-symptom modules: study sheet"
EMBED = re.compile(r"<embed[^>]*caption='([^']*)'[^>]*ref='node/([^']*)'")
# The two forms the export has written for an embedded widget (above). The newer one is an italic line: a kind, a
# colon, the widget's title and its caption in parentheses, so it ends in `)*`.
CAPTION_PLACEHOLDER = re.compile(r"^&#91;embedded content: .*\\\]$", flags=re.M)
TITLED_PLACEHOLDER = re.compile(r"^\*[A-Z][A-Za-z -]{0,24}: .*\)\*$", flags=re.M)
VIEW_REVISION = re.compile(r"^<doc [^>]*\brev='(\d+)'")
# The export writes a link whose address holds parentheses as an autolink in angle brackets, `(<https://...(...)...>)`,
# which renders badly on GitHub; the copy percent-encodes the parentheses instead (the Cheng-Prusoff DOI).
ANGLE_LINK_WITH_PARENTHESES = re.compile(r"\(<(https?://[^>\s]*\([^>\s]*)>\)")


def provenance(doc_address: str, revision: int, date_text: str, figure_count: int) -> str:
    return (
        f"The owner's study sheet, exported from Claude Docs ({doc_address}). The doc is where the sheet is edited; this "
        "file is its Markdown copy, the version the owner reads, refreshed in the same turn as every change to the doc "
        f"(last from revision {revision}, {date_text}). The text is the doc's own Markdown export; the {figure_count} "
        "diagrams, which that export leaves out, are rendered as PNG images in "
        "[`study_sheet_figures/`](study_sheet_figures/), each followed by its caption. Each image is rendered from that "
        "diagram's own source in the doc, saved in [`study_sheet_figures/sources/`](study_sheet_figures/sources/), with a "
        "light palette that stands in for the doc's theme, so its colours can differ slightly from the doc while its text "
        "and shapes are the doc's; `tests/test_study_sheet_copy_current.py` fails while a registered diagram is missing "
        "here or was rendered from another source than the one last checked. From 27 October to 7 November 2026 the copy "
        "was a dated record, an export of revision 36 with an HTML page and 12 figures, filed under the date of that "
        "export; the owner asked on 7 November 2026 that the date be removed from the file names, and git holds that "
        "version.")


def placeholders_in(export: str) -> list:
    """Every placeholder the export writes for an embedded widget, in the order they stand, each with its form."""
    found = [(match.start(), match.group(0), "caption alone") for match in CAPTION_PLACEHOLDER.finditer(export)]
    found += [(match.start(), match.group(0), "kind, title and caption")
              for match in TITLED_PLACEHOLDER.finditer(export)]
    return [(placeholder, form) for _, placeholder, form in sorted(found)]


def states_caption(placeholder: str, form: str, caption: str) -> bool:
    """Whether a placeholder is the one that embed's caption belongs to; Markdown escapes go before comparing."""
    plain = placeholder.replace("\\", "")
    if form == "caption alone":
        return plain[len("&#91;embedded content: "):-1] == caption
    return plain[1:-1].endswith(f"({caption})")


def build_copy(export: str, view_xml: str, registry: dict, date_text: str) -> str:
    revision_match = VIEW_REVISION.match(view_xml)
    if not revision_match:
        raise ValueError("the view XML names no doc revision")
    figure_of_widget = {widget_id: entry.get("figure") for section in ("diagrams", "records")
                        for widget_id, entry in registry.get(section, {}).items()}
    embeds = EMBED.findall(view_xml)
    unregistered = [widget_id for _, widget_id in embeds if not figure_of_widget.get(widget_id)]
    if unregistered:
        raise ValueError(f"embedded in the doc but given no figure in {REGISTRY_PATH.name}: {' '.join(unregistered)}")
    placeholders = placeholders_in(export)
    if len(placeholders) != len(embeds):
        forms = ", ".join(sorted({form for _, form in placeholders})) or "none"
        raise ValueError(f"{len(placeholders)} placeholders in the export and {len(embeds)} embeds in the view "
                         f"(forms found: {forms}); if the export writes them in a form this does not read yet, "
                         "teach it that form here")
    for (placeholder, form), (caption, widget_id) in zip(placeholders, embeds):
        caption = html.unescape(caption)
        if not states_caption(placeholder, form, caption):
            raise ValueError(f"the export and the view disagree on a caption: the view has {caption!r} for widget "
                             f"{widget_id} and the export has {placeholder!r}")
        if export.count(placeholder) != 1:
            raise ValueError(f"placeholder found more than once: {placeholder}")
        figure = figure_of_widget[widget_id]
        export = export.replace(placeholder, f"![{caption}](study_sheet_figures/{figure}.png)\n\n*{caption}*")
    export = ANGLE_LINK_WITH_PARENTHESES.sub(
        lambda match: "(" + match.group(1).replace("(", "%28").replace(")", "%29") + ")", export)
    if not export.startswith(TITLE + "\n\n"):
        raise ValueError(f"the export does not open with {TITLE!r}")
    body = export[len(TITLE) + 2:]
    return TITLE + "\n\n" + provenance(registry["doc"], int(revision_match.group(1)), date_text, len(embeds)) + "\n\n" + body


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--export", type=Path, required=True, help="the doc's Markdown export, decoded")
    parser.add_argument("--view", type=Path, required=True, help="the view XML of the same revision")
    parser.add_argument("--date", help='the date to state, as "3 December 2026" (default: today, UTC)')
    arguments = parser.parse_args()
    today = datetime.datetime.now(datetime.timezone.utc).date()
    date_text = arguments.date or f"{today.day} {today.strftime('%B %Y')}"
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    copy = build_copy(arguments.export.read_text(encoding="utf-8"), arguments.view.read_text(encoding="utf-8"),
                      registry, date_text)
    COPY_PATH.write_text(copy, encoding="utf-8")
    print(f"wrote {COPY_PATH.relative_to(REPOSITORY_ROOT)} ({len(copy)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
