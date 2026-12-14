"""The carrier a compound takes from another agency's documents when openFDA serves it no label (decision 9.176).

experiments/scope_label_plasma_binder_coverage.py reads configs/second_agency_binding_sentences.csv, the verbatim
binding sentences the research passes of 14 December 2026 collected, with the same reader as the US labels. The owner's
rulings of that day: the sentences are quoted ("Quote the sentences"), the five carriers the labels name are taken
("All five"), and agomelatine, whose labels name no carrier, takes the one its EMA and TGA assessment reports name
("Reports may be read").
"""
import json
import sys

import pandas as pd

from experiments.scope_label_plasma_binder_coverage import (SECOND_AGENCY_ASSESSMENT_REPORT, SECOND_AGENCY_LABEL,
                                                             carrier_table, main, second_agency_reading, sources_agree)

SENTENCE_TABLE = "configs/second_agency_binding_sentences.csv"


def sentence_rows(*rows: tuple[str, str, str, str]) -> pd.DataFrame:
    """(agency, document identifier, document kind, sentence) for one compound."""
    return pd.DataFrame([{"agency": agency, "document_identifier": identifier, "document_date": "2020-01-01",
                          "document_kind": kind, "sentence": sentence} for agency, identifier, kind, sentence in rows])


def test_a_label_sentence_of_another_agency_names_the_carrier_and_its_agencies():
    rows = sentence_rows(("HPRA (Ireland)", "PA1", SECOND_AGENCY_LABEL, "Moclobemide is about 50% bound to plasma proteins, mainly albumin."),
                         ("Medsafe (New Zealand)", "data sheet", SECOND_AGENCY_LABEL, "Moclobemide is bound to albumin."),
                         ("Health Canada", "monograph", SECOND_AGENCY_LABEL, "Moclobemide is 50% bound."))
    reading = second_agency_reading("moclobemide", "CID1", rows)
    assert reading["carrier"] == "albumin"
    assert reading["label_source"] == "second-agency label (HPRA (Ireland); Medsafe (New Zealand))"
    assert reading["set_id"] in {"HPRA (Ireland): PA1", "Medsafe (New Zealand): data sheet"}
    assert reading["second_agency_documents"] == 3


def test_an_assessment_report_is_read_only_when_no_label_sentence_names_a_carrier():
    report = ("EMA", "assessment report", SECOND_AGENCY_ASSESSMENT_REPORT,
              "Agomelatine was mainly bound to two major plasma proteins, albumin and α1-acid glycoprotein.")
    silent_label = ("EMA", "SmPC", SECOND_AGENCY_LABEL, "Plasma protein binding is 95%.")
    speaking_label = ("EMA", "SmPC", SECOND_AGENCY_LABEL, "Agomelatine is bound to albumin.")
    from_the_report = second_agency_reading("agomelatine", "CID2", sentence_rows(silent_label, report))
    assert from_the_report["carrier"] == "both"
    assert from_the_report["label_source"] == "second-agency assessment report (EMA)"
    from_the_label = second_agency_reading("agomelatine", "CID2", sentence_rows(speaking_label, report))
    assert from_the_label["carrier"] == "albumin"
    assert from_the_label["label_source"] == "second-agency label (EMA)"


def test_rows_without_a_sentence_give_no_reading():
    rows = sentence_rows(("MHRA (United Kingdom)", "", SECOND_AGENCY_LABEL, ""), ("none", "", SECOND_AGENCY_LABEL, "  "))
    assert second_agency_reading("benperidol", "RXCUI:1", rows) is None


def test_the_carrier_table_names_the_other_agency_as_the_source():
    readings = pd.DataFrame([
        {"perturbation_id": "CID1", "drug": "moclobemide", "carrier": "albumin", "measured_carrier": "albumin",
         "names_the_drug": True, "set_id": "HPRA (Ireland): PA1", "effective_time": "2020-01-01",
         "sentence": "Moclobemide is bound to albumin.", "label_source": "second-agency label (HPRA (Ireland))"},
        {"perturbation_id": "CID3", "drug": "sertraline", "carrier": "albumin", "measured_carrier": "",
         "names_the_drug": True, "set_id": "0123456789", "effective_time": "20250101",
         "sentence": "Sertraline is bound to albumin.", "label_source": ""}])
    table = carrier_table(readings).set_index("drug")
    assert table.loc["moclobemide", "source"] == "second-agency label (HPRA (Ireland)) and database"
    assert table.loc["moclobemide", "label_set_id"] == "HPRA (Ireland): PA1"
    assert table.loc["sertraline", "source"] == "label"


def test_other_agencies_are_read_only_for_a_compound_openfda_serves_no_label(tmp_path, monkeypatch):
    cache = tmp_path / "fda_labels"
    cache.mkdir()
    (cache / "one.json").write_text(json.dumps({"drug": "labelledine", "perturbation_id": "CID10", "labels": [
        {"set_id": "abcdef0123", "effective_time": "20250101", "sentences": ["Labelledine is bound to albumin."]}]}))
    (cache / "two.json").write_text(json.dumps({"drug": "unlabelledine", "perturbation_id": "CID20", "labels": []}))
    sentences = tmp_path / "second_agency.csv"
    pd.DataFrame([
        {"compound": "labelledine", "perturbation_id": "CID10", "agency": "HPRA (Ireland)", "document_kind": SECOND_AGENCY_LABEL,
         "document_identifier": "PA10", "document_date": "2020", "sentence": "Labelledine is bound to alpha-1-acid glycoprotein."},
        {"compound": "unlabelledine", "perturbation_id": "CID20", "agency": "Medsafe (New Zealand)", "document_kind": SECOND_AGENCY_LABEL,
         "document_identifier": "data sheet", "document_date": "2021", "sentence": "Unlabelledine is mainly bound to albumin."},
    ]).to_csv(sentences, index=False)
    carriers, document = tmp_path / "carriers.csv", tmp_path / "page.md"
    monkeypatch.setattr(sys, "argv", ["scope", "--cache-dir", str(cache), "--fraction-unbound-database", str(tmp_path / "absent.xlsx"),
                                      "--carrier-table", str(carriers), "--document", str(document),
                                      "--second-agency-sentences", str(sentences)])
    assert main() == 0
    table = pd.read_csv(carriers, dtype=str).fillna("").set_index("drug")
    assert table.loc["labelledine", ["carrier", "source", "label_set_id"]].tolist() == ["albumin", "label", "abcdef0123"]
    assert table.loc["unlabelledine", ["carrier", "source", "label_set_id"]].tolist() == [
        "albumin", "second-agency label (Medsafe (New Zealand))", "Medsafe (New Zealand): data sheet"]
    page = document.read_text()
    assert "drugs openFDA serves a label for: **1**" in page
    assert "read from another agency's documents" in page and "**1**, of which **1** name a carrier" in page


def test_the_committed_sentences_give_the_carriers_the_owner_ruled_on():
    """The six compounds and carriers of 14 December 2026, and no other: the five the labels name ("All five") and
    agomelatine from its assessment reports ("Reports may be read")."""
    rows = pd.read_csv(SENTENCE_TABLE, dtype=str).fillna("")
    assert set(rows.document_kind) == {SECOND_AGENCY_LABEL, SECOND_AGENCY_ASSESSMENT_REPORT}
    read = {}
    for (compound, perturbation_id), of_the_compound in rows.groupby(["compound", "perturbation_id"]):
        reading = second_agency_reading(compound, perturbation_id, of_the_compound)
        if reading is not None and reading["carrier"]:
            read[compound] = (reading["carrier"], reading["label_source"].split(" (")[0])
    assert read == {"moclobemide": ("albumin", "second-agency label"), "lormetazepam": ("albumin", "second-agency label"),
                    "reboxetine": ("both", "second-agency label"), "sertindole": ("both", "second-agency label"),
                    "bromazepam": ("both", "second-agency label"),
                    "agomelatine": ("both", "second-agency assessment report")}


def test_every_committed_sentence_names_its_saved_copy():
    """A quoted sentence carries where it was read: the address, the saved copy and its SHA-256."""
    rows = pd.read_csv(SENTENCE_TABLE, dtype=str).fillna("")
    quoted = rows[rows.sentence.str.strip() != ""]
    assert len(quoted) > 0
    for column in ("agency", "host", "address", "saved_copy", "document_identifier"):
        assert (quoted[column] != "").all(), column
    assert quoted.sha256.str.fullmatch(r"[0-9a-f]{64}").all()


def test_a_label_naming_both_proteins_agrees_with_a_database_naming_one():
    """The owner, 14 December 2026, "Both", for reboxetine: its labels name both proteins, orosomucoid's affinity
    "markedly higher", and its database row names orosomucoid. A label naming one protein against a database naming
    both was not ruled on and stays a disagreement."""
    assert sources_agree("both", "orosomucoid") and sources_agree("both", "albumin") and sources_agree("albumin", "albumin")
    assert not sources_agree("albumin", "orosomucoid") and not sources_agree("albumin", "both")
    readings = pd.DataFrame([
        {"perturbation_id": pid, "drug": drug, "carrier": label, "measured_carrier": database, "names_the_drug": True,
         "set_id": "HPRA (Ireland): PA1", "effective_time": "2020", "sentence": "s", "label_source": "second-agency label (HPRA (Ireland))"}
        for pid, drug, label, database in [("CID1", "reboxetine", "both", "orosomucoid"), ("CID2", "one", "albumin", "orosomucoid"),
                                           ("CID3", "two", "albumin", "both")]])
    table = carrier_table(readings).set_index("drug")
    assert list(table.index) == ["reboxetine"]
    assert table.loc["reboxetine", ["carrier", "source", "label_carrier", "database_carrier"]].tolist() == [
        "both", "second-agency label (HPRA (Ireland)) and database", "both", "orosomucoid"]
