"""The cost measurement of the settled-sign bottleneck runs end to end on a tiny synthetic graph and reports both rules."""
import json
import sys

from experiments import measure_settled_sign_bottleneck_cost


def test_the_measurement_reports_both_rules_and_with_no_zero_class_weight_the_settled_sign_rule_zeroes_nothing(tmp_path, monkeypatch):
    """The settled-sign rule does zero a response the unsigned rule leaves nonzero where every route of the response's
    own sign crosses a node a class does not express: that is decision 4.12's purpose, and the script reports the count
    as response_entries_zeroed_by_settled_sign. With --zero-weight-share 0 every class weight is above 0 (a draw from
    [0, 1)), so wherever the response is nonzero a route of its sign reached the node with a bottleneck above 0, and a
    zero there would be a sign-bookkeeping error, as in test_with_every_weight_one_no_sign_bookkeeping_error_can_zero_a_
    response of tests/test_settled_sign_bottleneck.py."""
    output = tmp_path / "cost.json"
    monkeypatch.setattr(sys, "argv", ["measure", "--nodes", "60", "--edges", "200", "--classes", "3", "--single-seed-perturbations", "4",
                                      "--mixed-perturbations", "2", "--repeats", "1", "--zero-weight-share", "0", "--output", str(output)])
    measure_settled_sign_bottleneck_cost.main()
    result = json.loads(output.read_text())
    assert set(result["rules"]) == {"unsigned", "settled_sign"}
    assert result["graph"].startswith("synthetic")
    # a knockout of a seed is its own key in the signed cache and shares the unsigned cache's entry
    assert result["rules"]["settled_sign"]["cache_entries"] > result["rules"]["unsigned"]["cache_entries"]
    assert result["response_entries_nonzero_under_unsigned"] > 0
    assert result["response_entries_zeroed_by_settled_sign"] == 0
