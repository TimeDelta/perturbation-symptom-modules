"""Read the carrier identity out of the cached FDA label sentences, and check it against the pinned measurements.

The plasma carriage edges of docs/generated/plasma_binder_graph.md need to know which plasma protein holds a drug. The pinned
fraction-unbound database gives that for 27 of the 142 drugs of the table docs/generated/fraction_unbound_coverage.md
counts and names orosomucoid for 11 of them; the page this script writes counts it for the table it reads. This script
asks how much further the drug labels reach, and whether they agree with the database where both speak, which is the
only check available on a new source of the same fact.

A drug is assigned a carrier only when its label sentences name exactly one of albumin and orosomucoid, outside a
negation. Sentences that name both are reported as "both" rather than resolved, and every assignment carries the
sentence and the label's set_id so a reader can check the claim rather than take it.

A drug openFDA serves no label for is read, with --second-agency-sentences, from the plasma-protein-binding sentences
of another English-language medicines agency's label (Health Canada, EMA, HPRA, MHRA, Medsafe, the TGA's product
information), collected verbatim by the research passes of 14 December 2026 (configs/second_agency_binding_sentences.csv;
decision 9.176). The same reader reads them, so one carrier is read one way whichever agency's label states it
(CLAUDE.md, the uniform-method rule). An agency's assessment report is read only when none of that drug's label
sentences names a carrier (the owner's ruling of 14 December 2026, decision 9.176), and the table's source column says
which kind of text the carrier rests on. A row with no sentence records a document that was not read or holds no binding
sentence, and is not read.

Reads the cache of experiments/fetch_fda_label_protein_binding.py and the pinned database. Writes
docs/generated/label_plasma_binders.md and configs/drug_plasma_carriers.csv, the same readings as a table a graph build can
read (experiments/build_drug_entry_node_variant.py): one row per drug either source names a carrier for, with the
carrier each source gives, the label version and the sentence. A drug the two sources disagree on is left out of the
table and listed in the document (docs/research_summary.md, 10 October 2026), with one rule since 14 December 2026: a
label that names both proteins and a database that names one of them agree, and the carrier is both (sources_agree;
the owner's ruling for reboxetine, decision 9.176). Adds no edge and changes no graph.

Usage:
  python experiments/scope_label_plasma_binder_coverage.py --evidence-dir data/processed/evidence_full_v3_parkinsonism
  python experiments/scope_label_plasma_binder_coverage.py --evidence-dir data/processed/evidence_full_v4 \
      --carrier-table configs/drug_plasma_carriers_v4.csv --document docs/generated/label_plasma_binders_v4.md
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pandas as pd

from mechanistic_pathway_learning.documentation import provenance_stamp

# The spellings a label uses for orosomucoid. "acid glycoprotein" covers "alpha-1-acid", "α 1 -acid" and the OCR
# variant "alpha-l-acid" with a letter l for the digit 1; some labels drop "acid" and write "α1-glycoprotein"; the
# acronyms are matched at a word boundary so they do not fire inside another word.
OROSOMUCOID_PATTERN = re.compile(r"acid glycoprotein|orosomucoid|(alpha|α)\s?-?\s?1?\s?-?\s?glycoprotein|\b(aag|agp)\b")
# "albumin" at a word boundary, so the disease name "hypoalbuminemia" is not read as naming the carrier: a label
# saying the free fraction rises in hypoalbuminemia is a dosing instruction, and every phenytoin sentence that
# mentions albumin at all is of that kind
ALBUMIN_PATTERN = re.compile(r"\balbumin")
BINDING_WORD = re.compile(r"\b(?:bind|binds|bound|binding)\b")
# what a sentence must hold to be read for a carrier at all; "unbound" counts, as in valproate's "decreased albumin
# concentrations and larger unbound fractions"
STATES_BINDING = re.compile(r"\b(?:un)?(?:bind|binds|bound|binding)\b")
# a negated binding or displacement claim is evidence against a carrier rather than for it: oxcarbazepine's label
# says "Oxcarbazepine and MHD do not bind to alpha-1-acid glycoprotein", and the only albumin sentence in triazolam's
# says it does "not displace bilirubin bound to human serum albumin"
NEGATED_BINDING = re.compile(r"\bnot\b[^.;]{0,40}?\b(?:bind|binds|bound|binding|displace|displaces|displaced)\b")
NEGATIONS = ("no binding", "independent of")
# the subject of a binding clause, which catches a sentence stating another drug's binding inside this drug's label:
# prilocaine's says "lidocaine is approximately 70% bound to plasma proteins, primarily alpha-1-acid glycoprotein",
# which is lidocaine's carrier and not prilocaine's
BINDING_SUBJECT = re.compile(r"\b([a-z][a-z-]{3,})\s+(?:is|was|are|were)\s+[^.;]{0,30}?bound\b")
# The same other-drug attribution error in its other phrasing, found 14 October 2026 (the owner: "if it COULD give
# a wrong carrier, it needs fixed anyways regardless of whether an existing example is present"). BINDING_SUBJECT
# sees "naloxone is approximately 45% protein bound, primarily to albumin" and rejects it, but could not see "the
# unbound fraction of naloxone is determined by albumin concentration", which gave buprenorphine an albumin
# carrier. The subject of an unbound-fraction phrase now feeds the same check, so both phrasings are guarded.
# The gap before "of" is bounded at 40 characters because valproate's own sentence has a parenthesis in it:
# "larger unbound fractions (2 to 2.6 fold increase) of valproate".
UNBOUND_SUBJECT = re.compile(r"\bunbound\s+(?:fractions?|concentrations?|levels?)?[^.;]{0,40}?\bof\s+([a-z][a-z-]{3,})\b"
                             r"|\bunbound\s+([a-z][a-z-]{3,})\b")
# Endogenous ligands a label discusses as competing for a carrier. An unbound figure for one of these is about the
# ligand and not about the drug, and no study drug is named among them, so the other-drug check cannot catch them.
ENDOGENOUS_CARRIER_LIGANDS = frozenset({"bilirubin", "tryptophan", "thyroxine", "cortisol", "fatty"})
# a sentence saying the drug does not change another drug's binding is about the other drug's carrier, not this one's
ANOTHER_DRUG_S_BINDING = ("affect the binding of", "affected the binding of", "alter the binding of",
                          "altered the binding of", "displace the binding of")
# the other active ingredients of combination products among the cached labels. They are not study drugs, so the
# study's own names do not catch them: buprenorphine's label says "Naloxone is approximately 45% protein bound,
# primarily to albumin", which is naloxone's carrier (found on 11 October 2026 when labels were fetched for the
# drugs with up to three targets)
COMBINATION_PARTNERS = frozenset({"naloxone", "acetaminophen", "carbidopa", "butalbital", "samidorphan", "benazepril", "naproxen"})
OUTPUT_DOCUMENT = Path("docs/generated/label_plasma_binders.md")
CARRIER_TABLE = Path("configs/drug_plasma_carriers.csv")
CARRIER_TABLE_COLUMNS = ["perturbation_id", "drug", "carrier", "source", "label_carrier", "database_carrier", "label_names_the_drug",
                         "label_set_id", "label_effective_time", "label_sentence"]
FRACTION_UNBOUND_SHEET_BINDERS = {"hsa": "albumin", "aag": "orosomucoid", "both": "both"}


def binders_named(sentence: str, drug: str = "", other_drugs: frozenset[str] = frozenset(), also_named: tuple[str, ...] = ()) -> set[str]:
    """Which plasma carriers one sentence names, empty when it names none, negates the binding or is about another drug.

    also_named: the drug's other search names (the RxNorm ingredient name its labels were also searched under,
    experiments/fetch_fda_label_protein_binding.py), which count as the drug's own name in the subject checks."""
    lowered = sentence.lower()
    own_names = {name.lower() for name in (drug, *also_named) if name}
    if any(negation in lowered for negation in NEGATIONS) or any(phrase in lowered for phrase in ANOTHER_DRUG_S_BINDING):
        return set()
    if NEGATED_BINDING.search(lowered):
        return set()
    subjects = {match.group(1) for match in BINDING_SUBJECT.finditer(lowered)}
    for match in UNBOUND_SUBJECT.finditer(lowered):
        subjects.add(match.group(1) or match.group(2))
    if subjects & other_drugs and not own_names & subjects:
        return set()
    if subjects & ENDOGENOUS_CARRIER_LIGANDS and not own_names & subjects:
        return set()
    if not STATES_BINDING.search(lowered):
        # a sentence that names a protein without a word for binding states no carrier: a dose-modification rule that
        # reads "Serum albumin less than 30 g/L" had given a radioligand an albumin carrier (11 October 2026)
        return set()
    named = set()
    if OROSOMUCOID_PATTERN.search(lowered):
        named.add("orosomucoid")
    if ALBUMIN_PATTERN.search(lowered):
        named.add("albumin")
    return named


def search_names_of(cached: dict) -> list[str]:
    """The names a drug's labels were searched under: the evidence table's name, then an RxNorm ingredient name where
    the fetch added one. A cache file written before 14 December 2026 holds the evidence table's name alone."""
    return [name for name in cached.get("search_names") or [cached.get("drug", "")] if name]


def carrier_of_drug(cached: dict, other_drugs: frozenset[str] = frozenset()) -> dict:
    """One drug's carrier reading from its cached label sentences. A sentence names the drug when it holds any of the
    drug's search names, so selegiline's label names deprenyl's carrier."""
    drug = cached.get("drug", "")
    names = search_names_of(cached)
    named_by_sentence = []
    for label in cached.get("labels", []):
        for sentence in label.get("sentences", []):
            named = binders_named(sentence, drug, other_drugs, tuple(names[1:]))
            if named:
                names_the_drug = any(name.lower() in sentence.lower() for name in names)
                named_by_sentence.append((sorted(named), sentence, label.get("set_id", ""),
                                          label.get("effective_time", ""), names_the_drug,
                                          bool(BINDING_WORD.search(sentence.lower()))))
    naming_the_drug = [entry for entry in named_by_sentence if entry[4]]
    # a sentence that names the drug is about this drug's binding; one that does not may be about a class, a
    # metabolite or another drug, so it is reported separately rather than mixed in
    used = naming_the_drug or named_by_sentence
    carriers = {binder for entry in used for binder in entry[0]}
    reading = {"drug": drug, "perturbation_id": cached.get("perturbation_id", ""), "also_searched_as": "; ".join(names[1:]),
               "labels": len(cached.get("labels", [])), "sentences_naming_a_carrier": len(named_by_sentence),
               "names_the_drug": bool(naming_the_drug),
               "carrier": "both" if len(carriers) > 1 else (next(iter(carriers)) if carriers else "")}
    if used:
        # the sentence the reading rests on: one that names the drug, then one that states a binding rather than
        # merely mentioning a protein, then the one covering most of the carriers assigned, then the shortest, because
        # the long candidates are run-together label tables
        preferred = sorted(used, key=lambda item: (not item[4], not item[5], -len(item[0]), len(item[1])))[0]
        reading.update({"sentence": preferred[1], "set_id": preferred[2], "effective_time": preferred[3]})
    return reading


SECOND_AGENCY_LABEL = "label"
SECOND_AGENCY_ASSESSMENT_REPORT = "assessment report"


def second_agency_reading(drug: str, perturbation_id: str, sentence_rows: pd.DataFrame,
                          other_drugs: frozenset[str] = frozenset()) -> dict | None:
    """One drug's carrier reading from another agency's documents (module docstring), or None when no row holds a
    sentence. Each document is one label for carrier_of_drug, its set_id "agency: identifier" and its effective time
    the document's date. The label sentences are read first; the assessment-report sentences only when those name no
    carrier. The reading's label_source says which, with the agencies whose documents name the carrier read."""
    with_a_sentence = sentence_rows[sentence_rows.sentence.fillna("").str.strip() != ""]
    if with_a_sentence.empty:
        return None
    reading = None
    for kind in (SECOND_AGENCY_LABEL, SECOND_AGENCY_ASSESSMENT_REPORT):
        of_kind = with_a_sentence[with_a_sentence.document_kind == kind]
        documents = [{"set_id": f"{agency}: {identifier}", "effective_time": date, "sentences": list(group.sentence)}
                     for (agency, identifier, date), group in of_kind.groupby(["agency", "document_identifier", "document_date"], sort=True)]
        if not documents:
            continue
        cached = {"drug": drug, "perturbation_id": perturbation_id, "labels": documents}
        reading = carrier_of_drug(cached, other_drugs)
        if reading["carrier"]:
            naming = sorted({document["set_id"].split(":")[0] for document in documents
                             if carrier_of_drug({**cached, "labels": [document]}, other_drugs)["carrier"]})
            reading["label_source"] = f"second-agency {kind} ({'; '.join(naming)})"
            reading["second_agency_documents"] = len(documents)
            return reading
    return reading


def label_version(set_id: str) -> str:
    """How the page names a label: an openFDA set_id by its first eight characters, another agency's document
    ("agency: identifier", second_agency_reading) in full."""
    return set_id if ":" in set_id else set_id[:8]


def quoted(sentence: str, width: int = 240) -> str:
    """The sentence, shortened around the carrier it names so the quote carries the claim it rests on.

    A few labels run a whole pharmacokinetic table together as one sentence, and riluzole's names its carrier 300
    characters in, so a quote cut from the start would show a reader the dose proportionality and not the binding.
    """
    if len(sentence) <= width:
        return sentence
    match = OROSOMUCOID_PATTERN.search(sentence.lower()) or ALBUMIN_PATTERN.search(sentence.lower())
    middle = match.start() if match else 0
    start = max(0, min(middle - width // 3, len(sentence) - width))
    excerpt = sentence[start:start + width]
    return ("..." if start else "") + excerpt + ("..." if start + width < len(sentence) else "")


def measured_carriers(database_path: Path) -> dict[str, str]:
    """The major binding protein of each drug in the pinned fraction-unbound database, lower-cased drug names."""
    sheets = pd.read_excel(database_path, sheet_name=None)
    carriers: dict[str, set[str]] = {}
    for name, frame in sheets.items():
        if not name[0].isdigit() or "Major Binding Protein" not in frame.columns:
            continue
        named = frame.rename(columns={"Major Binding Protein": "binder", "Drug": "drug"})
        for binder_cell, drug_cell in zip(named.binder, named.drug):
            binder = FRACTION_UNBOUND_SHEET_BINDERS.get(str(binder_cell).strip().lower())
            drug = str(drug_cell).strip().lower()
            if binder and drug and drug != "nan":
                carriers.setdefault(drug, set()).add(binder)
    return {drug: ("both" if len(binders) > 1 or "both" in binders else next(iter(binders)))
            for drug, binders in carriers.items()}


def sources_agree(label_carrier: str, database_carrier: str) -> bool:
    """Whether the label's carrier and the database's agree, both being named. They agree when they are the same, and
    when the label names both proteins and the database one of them (the owner, 14 December 2026, "Both", for
    reboxetine, whose labels name both proteins with orosomucoid's affinity "markedly higher" and whose database row
    names orosomucoid; decision 9.176). A label naming one protein against a database naming both is not ruled on and
    stays a disagreement."""
    return label_carrier == database_carrier or (label_carrier == "both" and database_carrier in ("albumin", "orosomucoid"))


def carrier_table(readings: pd.DataFrame) -> pd.DataFrame:
    """One row per drug with a carrier from the label, the database or both, the two agreeing where both speak.

    readings: the per-drug label readings with measured_carrier joined. The carrier column is what a carriage edge
    takes; source says which of the two it rests on, and a drug the sources disagree on (sources_agree) has no row.
    Where the label reads both and the database one of the two, the carrier is both. A reading's label_source names the
    label it rests on when that is not the US label (second_agency_reading)."""
    rows = []
    for reading in readings.sort_values("perturbation_id").itertuples(index=False):
        label_carrier, database_carrier = reading.carrier, reading.measured_carrier
        if not label_carrier and not database_carrier:
            continue
        if label_carrier and database_carrier and not sources_agree(label_carrier, database_carrier):
            continue
        sentence = getattr(reading, "sentence", "")
        label = getattr(reading, "label_source", "") or "label"
        rows.append({"perturbation_id": reading.perturbation_id, "drug": reading.drug, "carrier": label_carrier or database_carrier,
                     "source": f"{label} and database" if label_carrier and database_carrier else (label if label_carrier else "database"),
                     "label_carrier": label_carrier, "database_carrier": database_carrier,
                     "label_names_the_drug": bool(reading.names_the_drug) if label_carrier else "",
                     "label_set_id": getattr(reading, "set_id", "") if label_carrier else "",
                     "label_effective_time": getattr(reading, "effective_time", "") if label_carrier else "",
                     "label_sentence": " ".join(str(sentence).split()) if label_carrier and isinstance(sentence, str) else ""})
    return pd.DataFrame(rows, columns=CARRIER_TABLE_COLUMNS)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--carrier-table", type=Path, default=CARRIER_TABLE, help="where the per-drug carrier table is written")
    parser.add_argument("--cache-dir", type=Path, default=Path("data/raw/fda_labels"))
    parser.add_argument("--fraction-unbound-database", type=Path,
                        default=Path("data/raw/plasma_protein_binding/fraction_unbound_database.xlsx"))
    parser.add_argument("--evidence-dir", type=Path, default=None,
                        help="read the cached labels of this evidence table's drugs only. Without it every cached label is read, and the cache "
                             "grows whenever labels are fetched for a wider table, so a table is reproducible only with this set")
    parser.add_argument("--document", type=Path, default=OUTPUT_DOCUMENT, help="where the report is written")
    parser.add_argument("--second-agency-sentences", type=Path, default=None,
                        help="another agency's binding sentences (configs/second_agency_binding_sentences.csv), read for a drug "
                             "openFDA serves no label for (module docstring); without it such a drug is read from the database alone")
    arguments = parser.parse_args()

    cached_labels = [json.loads(path.read_text()) for path in sorted(arguments.cache_dir.glob("*.json"))]
    if arguments.evidence_dir is not None:
        records = pd.read_parquet(arguments.evidence_dir / "evidence_records.parquet", columns=["perturbation_id", "perturbation_type"])
        drugs_of_the_table = set(records[records.perturbation_type == "drug"].perturbation_id)
        cached_labels = [cached for cached in cached_labels if cached.get("perturbation_id") in drugs_of_the_table]
    # every study drug's search names, so a sentence about another study drug under its US name is caught as well
    drug_names = frozenset(name.lower() for cached in cached_labels for name in search_names_of(cached))
    readings = [carrier_of_drug(cached, (drug_names | COMBINATION_PARTNERS) - {name.lower() for name in search_names_of(cached)})
                for cached in cached_labels]
    second_agency_rows = (pd.read_csv(arguments.second_agency_sentences, dtype=str).fillna("")
                          if arguments.second_agency_sentences is not None else pd.DataFrame(columns=["perturbation_id"]))
    read_elsewhere = []
    for position, (cached, reading) in enumerate(zip(cached_labels, readings)):
        rows_of_the_drug = second_agency_rows[second_agency_rows.perturbation_id == cached.get("perturbation_id")]
        if reading["labels"] or rows_of_the_drug.empty:
            continue
        other = second_agency_reading(reading["drug"], reading["perturbation_id"], rows_of_the_drug,
                                      (drug_names | COMBINATION_PARTNERS) - {name.lower() for name in search_names_of(cached)})
        read_elsewhere.append(reading["drug"])
        if other is not None:
            # "labels" keeps counting the US labels openFDA serves; the other agency's documents are counted apart
            readings[position] = {**other, "labels": 0, "also_searched_as": reading["also_searched_as"]}
    table = pd.DataFrame(readings).sort_values("drug")
    if "label_source" not in table.columns:
        table["label_source"] = ""
    table["label_source"] = table.label_source.fillna("")
    measured = measured_carriers(arguments.fraction_unbound_database) if arguments.fraction_unbound_database.exists() else {}
    # the database is read by the drug's search names too, the evidence table's name first
    table["measured_carrier"] = [next((measured[name] for name in [drug.lower(), *[other.lower() for other in also.split("; ") if other]]
                                       if name in measured), "")
                                 for drug, also in zip(table.drug, table.also_searched_as)]
    also_searched = table[table.also_searched_as != ""]
    carried_elsewhere = table[(table.label_source != "") & (table.carrier != "")]
    with_a_carrier = table[table.carrier != ""]
    both_sources = with_a_carrier[with_a_carrier.measured_carrier != ""]
    # a boolean Series, so that an empty frame is indexed by rows and not read as an empty list of columns
    agreement = pd.Series([sources_agree(label, database) for label, database in zip(both_sources.carrier, both_sources.measured_carrier)],
                          index=both_sources.index, dtype=bool)
    agreeing = both_sources[agreement]
    agreeing_as_both = agreeing[agreeing.carrier != agreeing.measured_carrier]
    new_to_the_study = with_a_carrier[with_a_carrier.measured_carrier == ""]
    orosomucoid = with_a_carrier[with_a_carrier.carrier == "orosomucoid"]

    lines = [
        "# What the drug labels say about the plasma carrier, and how far it reaches",
        "",
        # the provenance stamp every generated page carries (tests/test_documentation_process.py); the pages written
        # before 14 December 2026 (label_plasma_binders.md and _v4.md) carry the bare line this replaced until they are
        # written again
        provenance_stamp("experiments/scope_label_plasma_binder_coverage.py",
                         [f"the cached openFDA labels ({arguments.cache_dir})", str(arguments.fraction_unbound_database)]
                         + ([str(arguments.evidence_dir)] if arguments.evidence_dir is not None else [])
                         + ([str(arguments.second_agency_sentences)] if arguments.second_agency_sentences is not None else [])),
        "",
        "The user, 9 October 2026: \"i just want better coverage and i think it's possible to obtain in a valid way\". "
        f"The pinned fraction-unbound database gives the carrier identity for {int((table.measured_carrier != '').sum())} of "
        f"this table's {len(table)} drugs. This is the "
        "second source of the same fact: the plasma-protein-binding sentences of each drug's FDA label, served by "
        "openFDA with the `set_id` and `effective_time` of the label version that carries them. A drug is assigned a "
        "carrier only when its sentences name exactly one of albumin and orosomucoid outside a negation. Labels are "
        "searched under the drug's name and, where the OnSIDES identifier bridge unifies exactly one RxNorm ingredient "
        "of another name with it, under that name as well (experiments/fetch_fda_label_protein_binding.py), and a "
        "sentence naming either name names the drug.",
        "",
        f"- drugs queried: **{len(table)}**; drugs openFDA serves a label for: **{int((table.labels > 0).sum())}**",
        f"- drugs also searched under an RxNorm ingredient name: **{len(also_searched)}**"
        + ("" if also_searched.empty else " (" + ", ".join(f"{row.drug} as {row.also_searched_as}" for row in also_searched.itertuples(index=False)) + ")"),
        *([] if arguments.second_agency_sentences is None else [
            f"- drugs with no openFDA label read from another agency's documents "
            f"({arguments.second_agency_sentences}): **{len(read_elsewhere)}**, of which **{len(carried_elsewhere)}** name a carrier"
            + ("" if carried_elsewhere.empty else " (" + ", ".join(f"{row.drug}, {row.carrier}, from the {row.label_source}"
                                                                  for row in carried_elsewhere.itertuples(index=False)) + ")")]),
        f"- drugs whose carrier sentence names the drug itself: **{int(with_a_carrier.names_the_drug.sum())}** of "
        f"{len(with_a_carrier)}; the others rest on a sentence about a class or a metabolite and are marked below",
        f"- drugs whose label names a carrier: **{len(with_a_carrier)}** "
        f"({len(orosomucoid)} orosomucoid, {int((with_a_carrier.carrier == 'albumin').sum())} albumin, "
        f"{int((with_a_carrier.carrier == 'both').sum())} both)",
        f"- of those, drugs the fraction-unbound database does not hold: **{len(new_to_the_study)}**",
        f"- drugs both sources name: **{len(both_sources)}**, agreeing on **{len(agreeing)}**"
        + ("" if agreeing_as_both.empty else
           f", {len(agreeing_as_both)} of them because the label names both proteins and the database one of them, which "
           "counts as agreement with the carrier both (decision 9.176: "
           + ", ".join(f"{row.drug}, database {row.measured_carrier}" for row in agreeing_as_both.itertuples(index=False)) + ")"),
        "",
        "## Where the two sources disagree",
        "",
    ]
    disagreeing = both_sources[~agreement]
    if len(disagreeing):
        lines += ["| drug | label says | database says | the label sentence |", "| --- | --- | --- | --- |"]
        for row in disagreeing.itertuples(index=False):
            lines.append(f"| {row.drug} | {row.carrier} | {row.measured_carrier} | {quoted(getattr(row, 'sentence', ''))} |")
    else:
        lines.append("Nowhere: every drug both sources name takes the same carrier from each, or the label names both proteins "
                     "and the database one of them (sources_agree).")
    lines += ["", "## The carrier each label names", "",
              "| drug | carrier | database | names the drug | label (openFDA set_id, or agency: document) | effective | sentence |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
    for row in with_a_carrier.itertuples(index=False):
        lines.append(f"| {row.drug} | {row.carrier} | {row.measured_carrier or '-'} | "
                     f"{'yes' if row.names_the_drug else 'NO'} | `{label_version(getattr(row, 'set_id', ''))}` | "
                     f"{getattr(row, 'effective_time', '')} | {quoted(getattr(row, 'sentence', ''))} |")
    silent = table[table.carrier == ""]
    lines += ["", "## The drugs whose labels name no carrier", "",
              f"{len(silent)} drugs: " + ", ".join(sorted(silent.drug)) + ".", "",
              "A label states the carrier when it matters clinically, which is why the drugs it names are not a random "
              "sample of the study's drugs and why this source cannot be read as a measurement of how many drugs "
              "orosomucoid carries. It is a per-drug statement of carrier identity, which is what a carriage edge "
              "needs, and nothing here is a free fraction.", "",
              "Four kinds of sentence are refused rather than read, each because an earlier pass of this script read "
              "one of them wrongly: a negated claim (\"Oxcarbazepine and MHD do not bind to alpha-1-acid "
              "glycoprotein\" had made oxcarbazepine an orosomucoid drug, and its albumin sentence names only the "
              "metabolite, so it now reads albumin without naming the drug); a negated displacement (triazolam's only "
              "albumin sentence says it does not displace bilirubin from albumin, which is not a statement of "
              "triazolam's carrier, so triazolam now takes its carrier from the database alone); a binding clause "
              "whose subject is another drug in this study (prilocaine's label states lidocaine's binding, not "
              "prilocaine's); and the disease name hypoalbuminemia, which carried every phenytoin sentence and names "
              "a dosing adjustment rather than a carrier."]
    arguments.document.write_text("\n".join(lines) + "\n")
    print(f"wrote {arguments.document}")
    carriers = carrier_table(table.fillna(""))
    arguments.carrier_table.parent.mkdir(parents=True, exist_ok=True)
    carriers.to_csv(arguments.carrier_table, index=False)
    print(f"wrote {arguments.carrier_table}: {len(carriers)} drugs ({carriers.carrier.value_counts().to_dict()}; by source {carriers.source.value_counts().to_dict()})")
    print(f"cached drugs {len(table)}; carrier named for {len(with_a_carrier)} "
          f"({len(orosomucoid)} orosomucoid); new to the study {len(new_to_the_study)}; "
          f"both sources {len(both_sources)} agreeing {len(agreeing)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
