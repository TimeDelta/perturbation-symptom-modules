"""How experiments/fetch_fda_label_protein_binding.py finds a drug's openFDA labels.

The names searched: the evidence table's name and, only where the OnSIDES identifier bridge unifies exactly one RxNorm
ingredient of another name with the drug, that name too, so that a STITCH flat id holding a drug and its enantiomer
(zopiclone and eszopiclone) never has the enantiomer's labels taken for its own. And the fallback for labels that carry
no harmonised openfda fields, which keeps a label only when its carton text or the first sentence of its Description
names the drug.
"""
import json

from experiments import fetch_fda_label_protein_binding as fetch


def test_an_rxnorm_synonym_is_added_and_a_stereoisomer_is_not():
    unified = {"CID100001727": ["dalfampridine"], "CID100005735": ["eszopiclone", "zopiclone"],
               "CID100002771": ["citalopram", "escitalopram"], "CID100000001": ["valproate"]}
    assert fetch.search_names_of("CID100001727", "4-AP", unified) == ["4-AP", "dalfampridine"]
    # the evidence name is itself an RxNorm ingredient: nothing is added, whatever else is unified
    assert fetch.search_names_of("CID100005735", "zopiclone", unified) == ["zopiclone"]
    assert fetch.search_names_of("CID100000001", "Valproate", unified) == ["Valproate"]
    # two or more unified and the evidence name among neither: no name is chosen between them
    assert fetch.search_names_of("CID100002771", "racemic citalopram", unified) == ["racemic citalopram"]
    assert fetch.search_names_of("CID199999999", "unbridged", unified) == ["unbridged"]


def test_only_ingredients_the_bridge_unified_with_a_drug_give_it_a_name(tmp_path):
    bridge = tmp_path / "bridge.json"
    bridge.write_text(json.dumps({"ingredients": {
        "897018": {"ingredient_name": "dalfampridine", "perturbation_id": "CID100001727", "unified_with_sider": True},
        "1": {"ingredient_name": "not unified", "perturbation_id": "CID100001727", "unified_with_sider": False}}}))
    assert fetch.rxnorm_names_of_each_drug(bridge) == {"CID100001727": ["dalfampridine"]}
    assert fetch.rxnorm_names_of_each_drug(tmp_path / "absent.json") == {}


def test_the_display_panel_must_name_the_drug_as_a_whole_word():
    panel = {"package_label_principal_display_panel": ["NDC 0000 ZURZUVAE (zuranolone) capsules 50 mg"]}
    assert fetch.names_the_drug_on_the_display_panel(panel, "Zuranolone")
    assert not fetch.names_the_drug_on_the_display_panel(panel, "zuran")
    assert not fetch.names_the_drug_on_the_display_panel({}, "zuranolone")


def test_a_label_whose_carton_carries_no_name_is_kept_by_its_description():
    # procyclidine's label (set_id 4cfdbdbe, read 14 December 2026): the carton text is image placeholders
    kemadrin = {"package_label_principal_display_panel": ["LabelGraphics1 LabelGraphics1"],
                "description": ["DESCRIPTION KEMADRIN (procyclidine hydrochloride) is a synthetic antispasmodic compound. "
                                "Inactive ingredients: lactose, magnesium stearate."]}
    assert fetch.is_the_drug_s_own_label(kemadrin, "procyclidine")
    # an ingredient listed after the first sentence does not make the label that ingredient's
    assert not fetch.is_the_drug_s_own_label(kemadrin, "lactose")
    # the barbiturate labels open the Description with the class, and their carton names the drug
    seconal = {"package_label_principal_display_panel": ["SECONAL SODIUM (Secobarbital Sodium) Capsules, USP 100 mg"],
               "description": ["DESCRIPTION The barbiturates are nonselective central nervous system (CNS) depressants."]}
    assert fetch.is_the_drug_s_own_label(seconal, "secobarbital")
    assert not fetch.is_the_drug_s_own_label({}, "secobarbital")


def test_a_label_without_harmonised_fields_is_found_by_its_product_data(monkeypatch):
    # openfda.generic_name finds nothing; spl_product_data_elements finds the drug's own label and a product that
    # lists the drug's name among its ingredients, and only the label whose carton names the drug is kept
    own_label = {"set_id": "own", "package_label_principal_display_panel": ["QUVIVIQ (daridorexant) tablets"]}
    other_product = {"set_id": "other", "package_label_principal_display_panel": ["Another product 10 mg"]}
    searches = []

    def answer(search, limit):
        searches.append(search)
        found = [own_label, other_product] if search.startswith("spl_product_data_elements") else []
        return f"https://api.fda.gov/drug/label.json?search={search}", {"results": found} if found else {}

    monkeypatch.setattr(fetch, "search_labels", answer)
    queries, kept, matched_by = fetch.fetch_labels(["daridorexant"], 5)
    assert [label["set_id"] for label in kept] == ["own"]
    assert matched_by == "spl_product_data_elements"
    assert searches == ['openfda.generic_name:"daridorexant"', 'spl_product_data_elements:"daridorexant"']
    assert [(query["field"], query["labels_found"], query["labels_kept"]) for query in queries] == [
        ("openfda.generic_name", 0, 0), ("spl_product_data_elements", 2, 1)]


def test_a_harmonised_match_on_any_name_ends_the_search(monkeypatch):
    searches = []

    def answer(search, limit):
        searches.append(search)
        return "address", {"results": [{"set_id": "s"}]} if "dalfampridine" in search else {}

    monkeypatch.setattr(fetch, "search_labels", answer)
    _, kept, matched_by = fetch.fetch_labels(["4-AP", "dalfampridine"], 5)
    assert (len(kept), matched_by) == (1, "openfda.generic_name")
    assert searches == ['openfda.generic_name:"4-AP"', 'openfda.generic_name:"dalfampridine"']
