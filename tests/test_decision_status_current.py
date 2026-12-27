"""Every open decision has a class saying who it waits on, read from its row as the row now reads (the owner,
2 December 2026, choosing an SVG badge and asking that the open rows be sorted first: "1 svg, 2 sort them first").

The guard of experiments/check_decision_status.py. A commit that records, changes or closes a decision fails here
until the class in configs/decision_status.json is set, confirmed or removed:
`PYTHONPATH=. python experiments/check_decision_status.py --set ID CLASS "reason"`, `--stamp ID` or `--remove ID`.
"""
from __future__ import annotations

import datetime
import re

import pytest

from experiments import check_decision_status as decision_status

LOG_TEXT = decision_status.DECISION_LOG_PATH.read_text(encoding="utf-8")
STATUS = decision_status.read_status()
TODAY = datetime.date(2026, 12, 2)

LOG = """| | decision | what hangs on it |
| --- | --- | --- |
| 9.300 | **A question.** | the owner's: (a) or (b) |
| ~~9.301~~ | **Closed.** | closed |
| 9.302 | **Measured.** | **nothing owed**. recorded |
"""


def test_the_classes_are_the_four_the_file_describes():
    assert set(STATUS["classes"]) == set(decision_status.CLASSES)


def test_every_open_decision_is_sorted_against_its_row_as_it_now_reads():
    found = decision_status.problems(STATUS, LOG_TEXT)
    assert not found, ("the sort of the open decisions is out of date with docs/open_decisions.md: " + "; ".join(found))


def test_an_unsorted_open_row_is_reported():
    assert any(problem.startswith("9.300: open and not sorted") for problem in decision_status.problems({"decisions": {}}, LOG))


def test_a_changed_row_needs_its_class_confirmed():
    status = decision_status.set_class("9.300", "owner", "(a) or (b)", LOG, {"decisions": {}}, TODAY)
    status = decision_status.set_class("9.302", "record", "nothing owed", LOG, status, TODAY)
    assert decision_status.problems(status, LOG) == []
    changed = LOG.replace("the owner's: (a) or (b)", "ruled (a); the build is owed")
    assert any(problem.startswith("9.300: the row changed") for problem in decision_status.problems(status, changed))
    assert decision_status.problems(decision_status.stamp("9.300", changed, status, TODAY), changed) == []


def test_a_row_marked_nothing_owed_is_a_record():
    status = decision_status.set_class("9.300", "owner", "(a) or (b)", LOG, {"decisions": {}}, TODAY)
    status = decision_status.set_class("9.302", "owner", "misread", LOG, status, TODAY)
    assert any("9.302: its row opens with **nothing owed**" in problem for problem in decision_status.problems(status, LOG))


def test_a_closed_row_keeps_no_class():
    status = {"decisions": {"9.301": {"class": "owner", "reason": "x", "row_sha256": ""}}}
    assert any(problem.startswith("9.301: sorted but not open") for problem in decision_status.problems(status, LOG))
    with pytest.raises(SystemExit):
        decision_status.set_class("9.301", "owner", "x", LOG, {"decisions": {}}, TODAY)


def test_an_unknown_class_is_refused():
    with pytest.raises(SystemExit):
        decision_status.set_class("9.300", "maybe", "x", LOG, {"decisions": {}}, TODAY)


def test_the_status_page_counts_the_classes_it_is_given():
    grouped = decision_status.classes_of_open_decisions(LOG, {"decisions": {"9.300": {"class": "owner"}}})
    assert grouped["owner"] == ["9.300"] and grouped["unsorted"] == ["9.302"] and "9.301" not in sum(grouped.values(), [])


def test_the_badge_states_its_counts_in_text_for_a_screen_reader():
    from experiments.generate_status import render_decision_badge
    badge = render_decision_badge({"awaiting_owner": ["9.300"], "owed_by_a_session": [], "external": [], "owing_nothing": ["9.302"], "unsorted": [],
                                   "open": ["9.300", "9.302"], "closed": ["9.301"]})
    summary = "Decisions: 1 waiting on the owner, 0 owed by a session, 0 external, 1 nothing owed; 2 not closed and 1 closed"
    assert f'aria-label="{summary}"' in badge
    assert f"<title>{summary}</title>" in badge


@pytest.mark.parametrize("unsorted", [[], ["9.306"]])
def test_the_class_counts_drawn_on_the_badge_add_up_to_the_open_count(unsorted):
    """Until 27 December 2026 the badge left out the record and external classes, so its parts fell short of its total."""
    from experiments.generate_status import render_decision_badge
    classes = {"awaiting_owner": ["9.300"], "owed_by_a_session": ["9.301", "9.302"], "external": ["9.303"], "owing_nothing": ["9.304", "9.305"],
               "unsorted": unsorted}
    open_ids = sorted(sum(classes.values(), []))
    drawn = re.findall(r"<text [^>]*>([^<]*)</text>", render_decision_badge({**classes, "open": open_ids, "closed": ["9.307"]}))
    assert drawn[0] == "decisions" and drawn[-1] == f"{len(open_ids)} not closed, 1 closed"
    assert sum(int(text.split()[0]) for text in drawn[1:-1]) == len(open_ids)
