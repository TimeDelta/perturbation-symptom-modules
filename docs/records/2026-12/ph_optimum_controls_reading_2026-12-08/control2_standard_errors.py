"""The distribution of control 2's Cramer-Rao standard error of the centre over proteins, pooled over the three
planted worlds and the three seeds of the centre, by head, arm family and which parameters are free (decision 9.135;
Fable reading of 8 December 2026). One Bernoulli label per (perturbation, symptom) is assumed by the build; with n
replicates of every label the error is smaller by sqrt(n), so the replicates needed for an error of 0.5 pH is
(error / 0.5)^2. Planted worlds only.

Usage: python -I control2_standard_errors.py <control2.json>
"""
import json
import sys

KINDS = ("width_fixed", "width_free", "width_and_gates_free", "width_gates_and_sensitivities_free")
FAMILIES = (("live arms (6)", lambda arm: "/live/" in arm), ("raw inert arms (3)", lambda arm: "raw/inert" in arm),
            ("normalised inert arms (3)", lambda arm: "normalised/inert" in arm))
GROUPS = {1: "one", 2: "two", 3: "three or more"}
data = json.load(open(sys.argv[1]))
print("head | arms | group | free | proteins x seeds x worlds | smallest | 5th centile | median | below 0.5 pH | below 1 pH | below 5 pH | 1e12 or more, or infinite")
for head in ("untrained", "planted"):
    for family, chosen in FAMILIES:
        for group in (1, 2, 3, None):
            for kind in KINDS:
                values = sorted(protein["centre_standard_error"][kind] for configuration in data["configurations"]
                                if configuration["head"] == head and chosen(configuration["arm"])
                                for protein in configuration["proteins"] if group in (None, protein["group"]))
                count = len(values)
                print(f"{head} | {family} | {GROUPS.get(group, 'all')} | {kind} | {count} | {values[0]:.3g} | {values[count // 20]:.3g} | "
                      f"{values[count // 2]:.3g} | {sum(v < 0.5 for v in values)} | {sum(v < 1 for v in values)} | "
                      f"{sum(v < 5 for v in values)} | {sum(v >= 1e12 for v in values)}")
