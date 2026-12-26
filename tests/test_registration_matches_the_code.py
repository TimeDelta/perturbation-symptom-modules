"""Every registered rule, asserted against the implementation (the owner's diagnosis, 15 October 2026).

Why this exists. They observed that sessions "keep getting tripped up by stale things" and proposed overwriting the
registration rather than appending amendments, with the history generated from marked commits. Both help, and neither
catches the half of the problem that bit hardest: a rule changed in **code** with no amendment written leaves no trace
in the document at all. On 15 October the registration said the early-stopping validation set was "fold 0" while
`run_main_model.py` had long rotated it as `seed % num_validation_folds`, and it described reading
`configs/head_choice.json` when that file did not exist. No documentation standard finds those; a test does.

So `configs/registered_rules.json` holds each load-bearing rule once, and this module asserts each against the code it
names. A code change without a registration change fails here, and so does the reverse.

What it deliberately does not do: parse the registration's prose. Prose is where the staleness lives, and a parser
over it would be the fifth place the floor rule is stated. The JSON is the canonical statement and the prose refers to
it.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
REGISTERED_RULES_PATH = REPOSITORY_ROOT / "configs" / "registered_rules.json"
sys.path.insert(0, str(REPOSITORY_ROOT / "experiments"))


@pytest.fixture(scope="module")
def registered_rules() -> dict:
    return json.loads(REGISTERED_RULES_PATH.read_text())["rules"]


def argument_parser_default(module_name: str, flag: str):
    """The default of one command-line flag, read from the module's source with the AST.

    Not by calling the module's build_argument_parser: `score_confirmatory` imports **run_main_model's** parser under
    that name, to reconstruct the arguments a run should have had, and builds its own inline in main(). Calling it
    returns a real parser that is the wrong one, which this helper did on its first attempt and which is the same
    mistake-shape as every broken join in this project - an object that looks right because it has the right type.
    """
    import ast

    source = (REPOSITORY_ROOT / "experiments" / f"{module_name}.py").read_text()
    for node in ast.walk(ast.parse(source)):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "add_argument"):
            continue
        flags = [argument.value for argument in node.args if isinstance(argument, ast.Constant)]
        if flag not in flags:
            continue
        for keyword in node.keywords:
            if keyword.arg == "default":
                return ast.literal_eval(keyword.value)
        return None  # a flag declared with no default, which for a registered rule is itself a finding
    raise AssertionError(f"{module_name} declares no flag {flag}")


def test_every_rule_names_a_value_a_meaning_and_a_code_location(registered_rules):
    """A rule with no code_location cannot be checked, which is how a rule goes stale unnoticed."""
    for rule_id, rule in registered_rules.items():
        assert "value" in rule, f"{rule_id} states no value"
        assert rule.get("means"), f"{rule_id} states no meaning, so a reader cannot tell what it governs"
        assert rule.get("code_location"), f"{rule_id} names no code location, so nothing can check it"


def test_the_floor_rule_is_none(registered_rules):
    """Registered 15 October 2026: no magnitude floor, the paired interval carries the decision."""
    assert registered_rules["floor_rule"]["value"] == "none"
    assert argument_parser_default("score_confirmatory", "--floor-rule") == "none"


def test_alpha_is_one_sided_05(registered_rules):
    assert registered_rules["alpha_one_sided"]["value"] == 0.05
    assert argument_parser_default("score_confirmatory", "--alpha") == 0.05


def test_the_bootstrap_is_a_cluster_bootstrap_over_leakage_groups(registered_rules):
    assert registered_rules["bootstrap_unit"]["value"] == "group"
    assert argument_parser_default("score_confirmatory", "--bootstrap-unit") == "group"


def test_the_deciding_bootstrap_resamples_the_seeds_with_the_groups(registered_rules):
    """Registered 24 December 2026 by amendment item 55, the owner's "Do both: resample them and add the divisors".
    This assertion exists because bootstrap_unit names what is resampled and not how many levels, so from 15 October
    to 24 December 2026 the suite passed while docs/preregistration.md line 221 and lines 806 to 807 disagreed about
    whether the seeds are resampled. A rewrite that averages the seeds again now fails here."""
    assert registered_rules["bootstrap_level"]["value"] == "seed_and_row"
    assert argument_parser_default("score_confirmatory", "--bootstrap-level") == "seed_and_row"


def test_the_deciding_bootstrap_draws_four_thousand_resamples(registered_rules):
    assert registered_rules["num_bootstrap"]["value"] == 4000
    assert argument_parser_default("score_confirmatory", "--num-bootstrap") == 4000


def test_one_model_is_tested_and_the_head_choice_names_it(registered_rules):
    """One tested model from 22 October 2026: the message-passing encoder became a robustness reading (decision 9.77).

    The invariant this guards is that every configuration named in configs/head_choice.json is accounted for as
    either tested or robustness. A configuration that fell out of both would stop being scored with no trace in
    the registration, which is the failure the two-model equality assertion used to catch.
    """
    tested = registered_rules["tested_models"]["value"]
    robustness = registered_rules["robustness_models"]["value"]
    assert len(tested) == 1, "two-model arithmetic was superseded on 22 October 2026 by the robustness decision"
    assert not set(tested) & set(robustness), "a model cannot be both tested and a robustness reading"
    head_choice = json.loads((REPOSITORY_ROOT / "configs" / "head_choice.json").read_text())
    assert sorted(head_choice["chosen"].values()) == sorted(tested)
    assert sorted(head_choice["robustness"].values()) == sorted(robustness)
    assert all("noisy_or" in model for model in tested + robustness)
    assert sorted(head_choice["chosen"]) + sorted(head_choice["robustness"]) != [], "both keys must be populated"
    assert set(head_choice["chosen"]) | set(head_choice["robustness"]) == {"linear_response", "message_passing"}, \
        "both encoders stay accounted for; one of them is simply no longer tested"


def test_the_held_out_fraction_is_one_seventh(registered_rules):
    from mechanistic_pathway_learning.evaluation.target_held_out_split import REGISTERED_HELD_OUT_FRACTION

    assert registered_rules["held_out_fraction"]["value"] == pytest.approx(REGISTERED_HELD_OUT_FRACTION)
    assert REGISTERED_HELD_OUT_FRACTION == pytest.approx(1 / 7)


def test_the_minimum_positives_to_score_agree_between_the_rule_and_the_scorer(registered_rules):
    import importlib.util

    spec = importlib.util.spec_from_file_location("score_confirmatory", REPOSITORY_ROOT / "experiments" / "score_confirmatory.py")
    scorer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(scorer)
    assert registered_rules["minimum_positives_to_score"]["value"] == scorer.MINIMUM_POSITIVES_TO_SCORE


def test_the_membrane_potential_takes_the_pores_and_the_clamped_pools_in_the_rebuild(registered_rules):
    """Decisions 9.112 and 9.113, switched on 13 December 2026: `pores_and_clamped_pools`, a conductance edge from each
    conductive pore beside the pump-clamped cytosolic pools. From 26 October 2026 until then the registered build was
    amendment item 35's `computed_from_the_pools` (decision 9.87), and this test was named for it.

    The rule the registration lost before: item 13 registered `computed_beside_the_reactions` while the data layer
    built `learned_from_reactions`, and no rule named the build, so nothing here could see the drift (9.87). This
    asserts the registered value against the flag the data layer actually passes.
    """
    import re

    from mechanistic_pathway_learning.graph.reactome_import import MEMBRANE_POTENTIAL_BUILDS

    registered = registered_rules["membrane_potential_build"]["value"]
    assert registered == "pores_and_clamped_pools"
    assert registered in MEMBRANE_POTENTIAL_BUILDS
    assert "computed_from_the_pools" in " ".join(registered_rules["membrane_potential_build"]["superseded"])
    rebuild_script = (REPOSITORY_ROOT / "scripts" / "rebuild_data_layer.sh").read_text()
    builds_passed = re.findall(r"--membrane-potential\s+(\S+)", rebuild_script)
    assert set(builds_passed) == {registered}
    # every neuronal variant build takes the flag, or one of them silently keeps the module default. Counted over the
    # lines that actually invoke the script, which is a line running it with python, not every mention of its name: the
    # name is mentioned twice over in prose in that script and neither mention is a call. Both cases appeared on
    # 2 November 2026, each failing this test with nothing wrong in the data layer - a comment naming the script for the
    # preflight that watches the tables it reads, and a line of the brenda stage's message telling an operator which
    # graphs to delete - so a comment test and a "python " test are both needed.
    invocations = [line for line in rebuild_script.splitlines()
                   if re.search(r"python\s+experiments/build_neuronal_graph_variant\.py", line)
                   and not line.lstrip().startswith("#")]
    assert len(builds_passed) == len(invocations), invocations


def test_the_normalisation_is_the_per_seed_forward_cone_divisor(registered_rules):
    assert registered_rules["normalisation"]["value"] == "forward_cone"
    source = (REPOSITORY_ROOT / "experiments" / "run_main_model.py").read_text()
    assert '"--normalisation"' in source and 'default="forward_cone"' in source
    batch_source = (REPOSITORY_ROOT / "experiments" / "run_main_model_batch.py").read_text()
    assert '"--normalisation", "forward_cone",' in batch_source, "the v4 linear-response model states the registered normalisation"


def test_the_validation_fold_rotates_with_the_seed(registered_rules):
    """The registration said "fold 0" until 15 October 2026; the code has long rotated it. This is the case that
    motivated the whole module, so it is asserted against the source rather than trusted."""
    assert registered_rules["validation_fold_rule"]["value"] == "seed % num_validation_folds"
    source = (REPOSITORY_ROOT / "experiments" / "run_main_model.py").read_text()
    assert "arguments.seed % num_validation_folds" in source, (
        "the validation fold no longer rotates with the seed; the registered rule and configs/registered_rules.json "
        "both need changing, and folds 5 and 6 may now be reachable")


def test_the_relations_whose_coefficient_is_a_yield_agree_between_the_rule_and_the_encoder(registered_rules):
    """Decision 9.65, ruled 14 December 2026 as an erratum to amendment item 32b: a `product_of` edge's coefficient is
    how many copies of the product one turnover makes, so the bottleneck entry keeps demand 1 instead of dividing by
    it. Decision 9.189, ruled 24 December 2026, adds `coproduct_of`, the relation the encoder gives a carrier's
    `product_of` edge. The encoder names the exempt relations in one tuple and the rule holds the same list."""
    from mechanistic_pathway_learning.models import linear_response_encoder

    registered = tuple(registered_rules["stoichiometric_demand_yield_relations"]["value"])
    assert registered == linear_response_encoder.RELATIONS_WHOSE_STATED_COEFFICIENT_IS_A_YIELD, (
        "the relations whose stated coefficient is read as a yield differ between configs/registered_rules.json and "
        "the encoder; decisions 9.65 and 9.189 register product_of and coproduct_of")
    assert registered == (linear_response_encoder.PRODUCT_RELATION, linear_response_encoder.COPRODUCT_RELATION)


def test_the_registration_points_at_the_rule_file_rather_than_restating_the_rules():
    """The standard this file enforces: prose refers to the canonical values, it does not duplicate them."""
    registration = (REPOSITORY_ROOT / "docs" / "preregistration.md").read_text()
    assert "configs/registered_rules.json" in registration, (
        "docs/preregistration.md does not reference the machine-checked rule file, so a reader has no way to know "
        "which of its statements is canonical")


def test_the_labels_are_counted_once_under_the_positive_unlabelled_likelihood(registered_rules):
    """Decision 9.90: every pair counted once, at its code length; the weighted cross-entropy of amendment item 3 is the
    arm it replaced, kept by name."""
    assert registered_rules["label_likelihood"]["value"] == "positive_unlabelled"
    assert argument_parser_default("run_main_model", "--label-likelihood") == "positive_unlabelled"
    batch_source = (REPOSITORY_ROOT / "experiments" / "run_main_model_batch.py").read_text()
    assert '"--label-likelihood", "positive_unlabelled",' in batch_source, "the v4 model states the registered likelihood"
    from mechanistic_pathway_learning.models.positive_unlabelled_likelihood import DERIVED_PROPENSITY
    assert DERIVED_PROPENSITY == "derived", "the per-cell propensity w + (1 - w) r(t, s) the rule states"
    source = (REPOSITORY_ROOT / "experiments" / "run_main_model.py").read_text()
    assert 'type=propensity_or_derived, default=DERIVED_PROPENSITY' in source, "the propensity is derived per type and symptom by default"
    assert '"--false-report-rate", nargs="*", default=[]' in source, "the false-report rate is 0 for every type by default"
    assert argument_parser_default("run_main_model", "--negative-weight") == 0.2, "w, the propensity of rare labels"
    assert '"--negative-weight", "0.2",' in batch_source


def test_the_module_support_minimum_reach_is_two_for_the_tested_model(registered_rules):
    """Amendment item 39 (decision 9.150): no module of the tested model holds a node that fewer than 2 seed nodes of
    the training rows can reach. Asserted against the trainer's resolved default, which is 2 for the linear-response
    encoder with the noisy-OR head and 0 (the rule off) for the message-passing encoder and the sigmoid head, and
    against the registered flag list."""
    registered = registered_rules["module_support_minimum_reach"]["value"]
    assert registered == 2
    sys.path.insert(0, str(REPOSITORY_ROOT / "experiments"))
    from run_main_model import build_argument_parser, resolve_registered_defaults

    def resolved_minimum_reach(*flags: str) -> int:
        arguments = build_argument_parser().parse_args(["--graph-dir", "graph", "--evidence-dir", "evidence", *flags])
        resolve_registered_defaults(arguments)
        return arguments.module_support_minimum_reach

    assert resolved_minimum_reach("--encoder", "linear_response", "--head", "noisy_or") == registered
    assert resolved_minimum_reach("--encoder", "message_passing", "--head", "noisy_or") == 0
    assert resolved_minimum_reach("--encoder", "linear_response", "--head", "sigmoid") == 0
    assert resolved_minimum_reach("--encoder", "linear_response", "--head", "noisy_or", "--module-support-minimum-reach", "0") == 0, \
        "a run that names 0 keeps the rule off"
    batch_source = (REPOSITORY_ROOT / "experiments" / "run_main_model_batch.py").read_text()
    from run_main_model_batch import V4_LINEAR_RESPONSE_MODEL, V4_MESSAGE_PASSING_MODEL
    position = V4_LINEAR_RESPONSE_MODEL.index("--module-support-minimum-reach")
    assert V4_LINEAR_RESPONSE_MODEL[position + 1] == str(registered), "the v4 linear-response model states the registered minimum reach"
    assert "--module-support-minimum-reach" not in V4_MESSAGE_PASSING_MODEL, "the robustness model runs without the rule (item 39 g)"
    # The second copy of the value. models/module_growth.py holds the rule again as a constant, because growth
    # applies it when it builds its candidate mask and takes no argparse namespace. It was unbound by this test
    # until 26 December 2026, so the registered value and the growth constant could drift apart silently.
    from mechanistic_pathway_learning.models.module_growth import MINIMUM_REACHING_PERTURBATIONS
    assert MINIMUM_REACHING_PERTURBATIONS == registered, (
        "models/module_growth.MINIMUM_REACHING_PERTURBATIONS is the same registered rule as the trainer's flag "
        "(amendment item 39, decision 9.150) and has to carry the same value")
    assert '"--module-support-minimum-reach", "2"' in batch_source


def test_every_rule_names_code_that_exists(registered_rules):
    """`code_location` is the path a reader follows to see the value in force, so a location that names nothing is a
    dead end dressed as provenance. Added 27 October 2026 with docs/registered_core.md, which prints the same check."""
    from generate_registered_core import resolved_path

    missing = {name: resolved_path(rule["code_location"])[0] for name, rule in registered_rules.items()
               if not resolved_path(rule["code_location"])[1]}
    assert not missing, f"registered rules naming code that is not in the repository: {missing}"


def test_every_rule_names_decisions_and_items_that_exist(registered_rules):
    """CLAUDE.md: "A comment that names a symbol, flag, file or decision id names one that exists." The rule texts are
    where the registration's reasons are written, so a reference in one that resolves to nothing is the stale pointer
    the documentation process exists to stop. Added 27 October 2026."""
    from mechanistic_pathway_learning.documentation import (
        decision_ids_in_log,
        item_ids_in_registration,
        unresolved_decision_references,
        unresolved_item_references,
    )

    known_decision_ids = set(decision_ids_in_log((REPOSITORY_ROOT / "docs" / "open_decisions.md").read_text(encoding="utf-8")))
    known_items = item_ids_in_registration((REPOSITORY_ROOT / "docs" / "preregistration.md").read_text(encoding="utf-8"))
    dangling = {}
    for name, rule in registered_rules.items():
        decisions = unresolved_decision_references(rule["means"], known_decision_ids)
        items = unresolved_item_references(rule["means"], known_items)
        if decisions or items:
            dangling[name] = {"decisions": decisions, "items": items}
    assert not dangling, f"registered rules naming decisions or items that do not exist: {dangling}"
