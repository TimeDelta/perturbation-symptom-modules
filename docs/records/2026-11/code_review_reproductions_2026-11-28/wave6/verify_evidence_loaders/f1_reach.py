from pathlib import Path
from mechanistic_pathway_learning.evidence.clinical_trial_adverse_events import read_lowest_level_to_preferred_term, symptom_of_term
from mechanistic_pathway_learning.evidence.load_onsides_label_events import sider_lower_level_to_preferred_terms
import mechanistic_pathway_learning.evidence.clinical_trial_adverse_events as module
import experiments.fetch_clinicaltrials_adverse_events as fetch_script
preferred_term_to_symptom = fetch_script.read_preferred_term_to_target_symptom(Path("docs/symptom_crosswalk.csv"))
current_map = read_lowest_level_to_preferred_term(Path("data/raw/sider_4.1"))
column_three_pairing = sider_lower_level_to_preferred_terms(Path("data/raw/sider_4.1"))
reached_only_by_column_three = {}
ambiguous = {}
for lowest_name, preferred_names in column_three_pairing.items():
    if lowest_name in preferred_term_to_symptom:
        continue
    symptoms = {preferred_term_to_symptom[p] for p in preferred_names if p in preferred_term_to_symptom}
    if symptoms and symptom_of_term(lowest_name, preferred_term_to_symptom, current_map) is None:
        reached_only_by_column_three[lowest_name] = symptoms
        if len(symptoms) > 1:
            ambiguous[lowest_name] = symptoms
print("LLT names reaching a symptom via column-3 pairing but None now:", len(reached_only_by_column_three))
print("of them reaching >1 symptom:", len(ambiguous), sorted(ambiguous.items())[:10])
for name in ["anxiety attack", "bad dreams", "acute depression", "chronic insomnia", "aggressive reaction"]:
    print(name, reached_only_by_column_three.get(name))
