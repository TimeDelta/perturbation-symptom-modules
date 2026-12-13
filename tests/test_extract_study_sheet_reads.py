"""experiments/extract_study_sheet_reads.py reads the docs connector's answers as they now arrive (13 December 2026):
an answer whose JSON opens with another key before "verdict", and a Markdown export the harness saved to a file of its
own, leaving a placeholder where the base64 was."""
from __future__ import annotations

import base64
import json

from experiments import extract_study_sheet_reads as extractor


def test_an_answer_whose_verdict_is_not_its_first_key_is_read():
    answer = json.dumps({"notesForClaude": ["a note"], "verdict": "allow", "rev": 280})
    payload = extractor.connector_payload(["<artifact-content-authored-by-others/>", answer])
    assert payload is not None and payload["rev"] == 280


def test_a_text_that_is_not_an_answer_is_passed_over():
    assert extractor.connector_payload(["{not json", json.dumps({"no": "verdict"})]) is None


def test_an_export_carried_as_base64_is_decoded():
    markdown = "# Study sheet\n"
    data = {"bytes_b64": base64.b64encode(markdown.encode()).decode(), "bytes": len(markdown)}
    assert extractor.export_markdown(data, []) == markdown


def test_an_export_saved_as_a_resource_is_read_from_its_file(tmp_path):
    markdown = "# Study sheet\n\nOne model is tested.\n"
    saved = tmp_path / "export.md"
    saved.write_text(markdown, encoding="utf-8")
    notice = f"[Resource from Claude_Docs at file:///sheet.md] Binary content (text/markdown, 0.1KB) saved to {saved}"
    data = {"bytes_b64": "<the resource content block of this result>", "bytes": len(markdown.encode())}
    assert extractor.export_markdown(data, [notice]) == markdown


def test_a_saved_export_of_another_length_is_refused(tmp_path):
    saved = tmp_path / "export.md"
    saved.write_text("# A shorter file\n", encoding="utf-8")
    notice = f"Binary content (text/markdown, 0.1KB) saved to {saved}"
    assert extractor.export_markdown({"bytes_b64": "<placeholder>", "bytes": 9999}, [notice]) is None
