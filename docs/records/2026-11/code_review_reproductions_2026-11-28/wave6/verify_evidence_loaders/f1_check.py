from pathlib import Path
from mechanistic_pathway_learning.evidence.clinical_trial_adverse_events import read_lowest_level_to_preferred_term, symptom_of_term
mapping = read_lowest_level_to_preferred_term(Path("data/raw/sider_4.1"))
print("entries", len(mapping))
print("entries where lowest != preferred", sum(1 for k, v in mapping.items() if k != v))
for name in ["abdominal cramps", "anorexia", "anxiety attack", "bad dreams", "acute depression", "chronic insomnia", "aggressive reaction"]:
    print(repr(name), "->", mapping.get(name))
