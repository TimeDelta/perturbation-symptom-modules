"""The cost measurement of the settled-sign bottleneck runs end to end on a tiny synthetic graph and reports both rules."""
import json
import sys

from experiments import measure_settled_sign_bottleneck_cost


def test_the_measurement_reports_both_rules_and_zeroes_no_response(tmp_path, monkeypatch):
    output = tmp_path / "cost.json"
    monkeypatch.setattr(sys, "argv", ["measure", "--nodes", "60", "--edges", "200", "--classes", "3", "--single-seed-perturbations", "4",
                                      "--mixed-perturbations", "2", "--repeats", "1", "--output", str(output)])
    measure_settled_sign_bottleneck_cost.main()
    result = json.loads(output.read_text())
    assert set(result["rules"]) == {"unsigned", "settled_sign"}
    assert result["graph"].startswith("synthetic")
    # a knockout of a seed is its own key in the signed cache and shares the unsigned cache's entry
    assert result["rules"]["settled_sign"]["cache_entries"] > result["rules"]["unsigned"]["cache_entries"]
    assert result["response_entries_zeroed_by_settled_sign"] == 0
