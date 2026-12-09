"""Apply the F3 precision edit (docstring and test) to the tree given."""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
trainer = tree / "experiments/run_main_model.py"
text = trainer.read_text()
old = ("    the constant f that minimises the summed code length at the propensity's starting value (constant_optimum). With no\n"
       "    false reports and no evidenced negatives a type's own optimum is r / pi_0, r its labelled share of the symptom: under\n"
       "    the derived propensity (pi_0 = w + (1 - w) r(t, s)) that is the type's weighted optimum r / (r + w (1 - r)) for every\n"
       "    symptom, and under derived_by_type it is the weighted optimum for each type's most-labelled symptom and below it for\n"
       "    the others. The one constant of a symptom lies between its types' own optima.\"\"\"\n")
new = ("    the constant f that minimises the summed code length at the propensity's starting value (constant_optimum). With no\n"
       "    false reports and no evidenced negatives a type's own optimum is r_w / pi_0, r_w the weighted share of the type's\n"
       "    counted pairs of the symptom that are labelled. Where those pairs weigh the same, as gene rows do and drug rows do\n"
       "    under --no-equal-drug-shares, r_w is the labelled share r(t, s): under the derived propensity\n"
       "    (pi_0 = w + (1 - w) r(t, s)) the type's own optimum is then its weighted optimum r / (r + w (1 - r)) for every\n"
       "    symptom, and under derived_by_type it is the weighted optimum for each type's most-labelled symptom and below it for\n"
       "    the others. Under --equal-drug-shares, which the registered model passes (run_main_model_batch.V4_SHARED_MODEL),\n"
       "    the drug rows weigh unequally, so the drugs' r_w and own optimum differ from r(t, s) and the weighted optimum. The\n"
       "    one constant of a symptom lies between its types' own optima.\"\"\"\n")
assert text.count(old) == 1
trainer.write_text(text.replace(old, new))

test = tree / "tests/test_positive_unlabelled_likelihood.py"
text = test.read_text()
replacements = [
    ("    \"\"\"Under 'derived' a type's start is its weighted optimum r / (r + w (1 - r)) for every symptom; under\n"
     "    'derived_by_type' only for its most-labelled symptom, the others starting below it; with two types the one constant\n"
     "    of a symptom lies between the types' own optima. Until 28 November 2026 the docstring gave derived_by_type's\n",
     "    \"\"\"Under 'derived' a type's start is its weighted optimum r / (r + w (1 - r)) for every symptom; under\n"
     "    'derived_by_type' only for its most-labelled symptom, the others starting below it; under --equal-drug-shares a\n"
     "    drug type's start is its weighted labelled share over pi_0 instead; with two types the one constant of a symptom\n"
     "    lies between the types' own optima. Until 28 November 2026 the docstring gave derived_by_type's\n"),
    ("    assert (start[\"derived_by_type\"][less_labelled] < weighted_optimum[less_labelled] - 1e-3).all()\n",
     "    assert (start[\"derived_by_type\"][less_labelled] < weighted_optimum[less_labelled] - 1e-3).all()\n"
     "\n"
     "    arguments = likelihood_arguments(start_at_weighted_optimum=True, head=\"noisy_or\", labelling_propensity=\"derived\",\n"
     "                                     negative_weight=negative_weight, equal_drug_shares=True)\n"
     "    labels, _, _ = label_likelihood_labels(one_type, None, arguments, np.arange(10))\n"
     "    start_with_drug_shares = weighted_constant_optimum(one_type, np.arange(10), None, arguments, labels)\n"
     "    pair_weights = loss_pair_weights(one_type, None, arguments, np.arange(10))\n"
     "    weighted_share = (pair_weights * (one_type.outcomes > 0)).sum(axis=0) / pair_weights.sum(axis=0)\n"
     "    derived_anchor = negative_weight + (1 - negative_weight) * shares\n"
     "    assert np.allclose(start_with_drug_shares, weighted_share / derived_anchor, atol=1e-5)\n"
     "    assert not np.allclose(start_with_drug_shares, weighted_optimum, atol=1e-3)  # 0.932 against 0.882 on the first\n"),
    ("    assert \"under derived_by_type it is the weighted optimum for each type's most-labelled symptom\" in statement\n",
     "    assert \"under derived_by_type it is the weighted optimum for each type's most-labelled symptom\" in statement\n"
     "    assert \"Under --equal-drug-shares\" in statement\n"),
]
for old, new in replacements:
    assert text.count(old) == 1, old[:70]
    text = text.replace(old, new)
test.write_text(text)
