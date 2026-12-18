"""The repository's copy of the study sheet holds every diagram as last checked (the owner, 3 December 2026).

The owner reads docs/study_sheet.md, not the Claude Docs doc ("The repository copy is always the one I mean"), after
four diagrams drawn or changed in the doc on 2 and 3 December were registered and stamped while the copy still lacked
them; "add the guard test please". The checks are experiments/check_study_sheet_diagrams.py's copy_problems: every
registered diagram and record has its PNG in docs/study_sheet_figures/, shown once in the copy, rendered from the
source saved in docs/study_sheet_figures/sources/ (scripts/study_sheet/render_figures.mjs records which source in
rendered_from.json), that source is the one stamped, nothing in the figures or sources belongs to no entry, and the copy
was exported at or after the doc revision of every stamp. What none of this can see is the doc itself: a diagram a
session edits there is held to the copy by the Stop hook .claude/hooks/study_sheet_edit_guard.py
(tests/test_study_sheet_edit_hook.py), and an edit made outside these sessions only by the rule in CLAUDE.md.
"""
from __future__ import annotations

import hashlib
import json

import pytest

from experiments import build_study_sheet_copy as builder
from experiments import check_study_sheet_diagrams as diagrams

REGISTRY = diagrams.read_registry()
FIX = ("To refresh it: read the changed widgets and export the doc, then run experiments/extract_study_sheet_reads.py, "
       "node scripts/study_sheet/render_figures.mjs, experiments/build_study_sheet_copy.py and "
       "experiments/check_study_sheet_diagrams.py --stamp ID --revision N (docs/documentation_process.md)")


def test_the_copy_holds_every_diagram_as_last_checked():
    problems = diagrams.copy_problems(REGISTRY)
    assert not problems, "the repository's copy of the study sheet is behind the doc:\n" + "\n".join(problems) + "\n" + FIX


def test_every_diagram_and_record_names_a_figure_of_its_own():
    figures = [entry.get("figure") for _, _, entry in diagrams.figure_entries(REGISTRY)]
    assert all(figures) and len(set(figures)) == len(figures)


# A small world for the checks: one diagram, its source, its rendered PNG and a copy that shows it.
SOURCE = "export default () => <svg viewBox='0 0 10 10'/>;"
PNG = b"\x89PNG not really"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_world(tmp_path, *, copy_revision=230, stamped_revision=229, rendered_source=SOURCE, saved_source=SOURCE,
                extra_png=False, copy_figures=("01_example",)):
    figures_directory = tmp_path / "study_sheet_figures"
    (figures_directory / "sources").mkdir(parents=True)
    (figures_directory / "sources" / "w-1.jsx").write_text(saved_source, encoding="utf-8")
    (figures_directory / "01_example.png").write_bytes(PNG)
    if extra_png:
        (figures_directory / "99_orphan.png").write_bytes(PNG)
    rendered_from = {"01_example": {"widget": "w-1", "source_sha256": sha256(rendered_source.encode()),
                                    "png_sha256": sha256(PNG), "rendered": "2026-12-03"}}
    (figures_directory / "rendered_from.json").write_text(json.dumps(rendered_from), encoding="utf-8")
    links = "\n\n".join(f"![a caption](study_sheet_figures/{figure}.png)" for figure in copy_figures)
    copy_path = tmp_path / "study_sheet.md"
    copy_path.write_text(f"# Title\n\nA copy (last from revision {copy_revision}, 3 December 2026).\n\n{links}\n",
                         encoding="utf-8")
    registry = {"diagrams": {"w-1": {"title": "an example", "figure": "01_example",
                                     "source_sha256": sha256(SOURCE.encode()), "revision": stamped_revision}},
                "records": {}, "passages": {"p.1": {"title": "a passage", "revision": stamped_revision}}}
    return registry, figures_directory, copy_path


def problems_in(tmp_path, **world):
    registry, figures_directory, copy_path = write_world(tmp_path, **world)
    return diagrams.copy_problems(registry, figures_directory=figures_directory, copy_path=copy_path)


def test_a_current_copy_passes(tmp_path):
    assert problems_in(tmp_path) == []


def test_a_diagram_stamped_after_the_copy_was_exported_fails(tmp_path):
    problems = problems_in(tmp_path, copy_revision=228, stamped_revision=229)
    assert any("w-1" in problem and "export again" in problem for problem in problems)
    assert any("p.1" in problem and "export again" in problem for problem in problems)


def test_a_figure_rendered_from_an_older_source_fails(tmp_path):
    problems = problems_in(tmp_path, rendered_source="export default () => <svg/>;")
    assert any("render it again" in problem for problem in problems)


def test_a_source_saved_but_not_stamped_fails(tmp_path):
    problems = problems_in(tmp_path, saved_source=SOURCE + " // relabelled")
    assert any("stamp it again" in problem for problem in problems)


def test_a_diagram_missing_from_the_copy_fails(tmp_path):
    problems = problems_in(tmp_path, copy_figures=())
    assert any("0 times" in problem for problem in problems)


def test_a_figure_of_no_entry_fails(tmp_path):
    problems = problems_in(tmp_path, extra_png=True, copy_figures=("01_example", "99_orphan"))
    assert any("99_orphan.png belongs to no" in problem for problem in problems)
    assert any("shows 99_orphan.png" in problem for problem in problems)


def test_a_png_changed_after_rendering_fails(tmp_path):
    registry, figures_directory, copy_path = write_world(tmp_path)
    (figures_directory / "01_example.png").write_bytes(PNG + b" edited")
    problems = diagrams.copy_problems(registry, figures_directory=figures_directory, copy_path=copy_path)
    assert any("not the image rendered_from.json records" in problem for problem in problems)


def test_the_copy_names_its_revision():
    assert diagrams.copy_revision("A copy (last from revision 228, 3 December 2026).") == 228
    assert diagrams.copy_revision("A copy with no revision.") is None


VIEW = ("<doc node='d' rev='230' outline='true'><embed id='.1' h='x' caption='first &amp; only' ref='node/w-1'/>"
        "</doc>")
EXPORT = ("# Perturbation-symptom modules: study sheet\n\nText (<https://doi.org/10.1/x(73)y>).\n\n"
          "&#91;embedded content: first & only\\]\n\nMore text.\n")


def test_the_builder_puts_each_figure_in_its_placeholder():
    registry = {"doc": "https://example.org/doc", "diagrams": {"w-1": {"figure": "01_example"}}, "records": {}}
    copy = builder.build_copy(EXPORT, VIEW, registry, "3 December 2026")
    assert "![first & only](study_sheet_figures/01_example.png)\n\n*first & only*" in copy
    assert "(https://doi.org/10.1/x%2873%29y)" in copy
    assert diagrams.copy_revision(copy) == 230


def test_the_builder_refuses_an_unregistered_widget():
    registry = {"doc": "https://example.org/doc", "diagrams": {}, "records": {}}
    with pytest.raises(ValueError, match="given no figure"):
        builder.build_copy(EXPORT, VIEW, registry, "3 December 2026")


# Since December 2026 the export writes a placeholder of its own shape: one italic line carrying the widget's kind,
# its title and its caption in parentheses, with Markdown escapes (experiments/build_study_sheet_copy.py).
TITLED_VIEW = ("<doc node='d' rev='230' outline='true'>"
               "<embed id='.1' h='x' caption='run_main_model.py, as built' ref='node/w-1'/></doc>")
TITLED_EXPORT = ("# Perturbation-symptom modules: study sheet\n\nText.\n\n"
                 "*Diagram: How the model is fit (run\\_main\\_model.py, as built)*\n\nMore text.\n")
REGISTRY_OF_ONE = {"doc": "https://example.org/doc", "diagrams": {"w-1": {"figure": "01_example"}}, "records": {}}


def test_the_builder_puts_each_figure_in_the_newer_placeholder():
    copy = builder.build_copy(TITLED_EXPORT, TITLED_VIEW, REGISTRY_OF_ONE, "17 December 2026")
    assert "![run_main_model.py, as built](study_sheet_figures/01_example.png)\n\n*run_main_model.py, as built*" in copy
    assert "*Diagram:" not in copy


def test_the_builder_refuses_a_placeholder_that_is_not_the_embeds():
    export = TITLED_EXPORT.replace(r"run\_main\_model.py, as built", "a diagram of something else")
    with pytest.raises(ValueError, match="disagree on a caption"):
        builder.build_copy(export, TITLED_VIEW, REGISTRY_OF_ONE, "17 December 2026")


def test_the_builder_names_the_placeholder_forms_it_found():
    export = TITLED_EXPORT.replace(r"*Diagram: How the model is fit (run\_main\_model.py, as built)*", "No diagram.")
    with pytest.raises(ValueError, match="forms found: none"):
        builder.build_copy(export, TITLED_VIEW, REGISTRY_OF_ONE, "17 December 2026")


def test_an_italic_line_of_prose_is_not_taken_for_a_placeholder():
    assert builder.placeholders_in("*an aside, in italics*\n\n*Diagram: a title (a caption)*\n") == [
        (r"*Diagram: a title (a caption)*", "kind, title and caption")]
