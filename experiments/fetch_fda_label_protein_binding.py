"""Cache the plasma-protein-binding sentences of each study drug's FDA label, with the label version that carries them.

Why this source. The carrier identity of a drug, which plasma protein holds it, reached only 27 of the 142 drugs of the
table docs/generated/fraction_unbound_coverage.md counts through the pinned fraction-unbound database, and the plasma
carriage edges of docs/generated/plasma_binder_graph.md need that identity per drug. A drug label states it when it matters clinically: methadone's
says "In plasma, methadone is predominantly bound to alpha-1-acid glycoprotein (85% to 90%)". Labels are a source
family this study already uses, because OnSIDES is built from them, and openFDA serves them with a `set_id` and an
`effective_time`, so the exact label version behind a sentence is recorded and the sentence can be quoted.

How a drug's labels are found. The search names are the drug's name in the evidence table and, when that name is not
an RxNorm ingredient name, the one RxNorm ingredient the OnSIDES identifier bridge unified with the drug's perturbation
id (data/raw/onsides/v3.1.1/ingredient_identifier_bridge.json, built from UniChem and RxNav; read by the rule of
experiments/label_review/build_drug_names.py). So a drug the evidence table names by a name no US label uses ("4-AP",
"deprenyl", "hydroxybutyrate", "retigabine") is also searched under its US ingredient name (dalfampridine, selegiline,
oxybate, ezogabine), with no name chosen by hand. A STITCH flat id collapses stereoisomers, so the bridge unifies one
perturbation id with a drug and its enantiomer (zopiclone and eszopiclone, citalopram and escitalopram); no name is
added when the evidence table's name is itself among the unified ingredients or when two or more are, so that no
stereoisomer, deuterated form or other compound is searched in a drug's place. Each added name is printed, so a run
can be checked. Each name is searched in openFDA's harmonised generic name (openfda.generic_name) first. Some labels carry no harmonised fields at all (daridorexant's, lumateperone's,
secobarbital's and zuranolone's, checked on 14 December 2026), so when no name finds a label there, each is searched in
the label's own product data (spl_product_data_elements, which lists the product, its active and its inactive
ingredients), and a label found that way is kept only when its principal display panel (the carton text) or the first
sentence of its Description section names the drug, so that a product holding the drug as an inactive ingredient is
not taken for its label. Either alone loses labels that are the drug's own: some cartons carry no name ("LabelGraphics1"
on procyclidine's, a stock number on thiopental's and pergolide's), and the barbiturate labels open the Description
with a sentence about the class; an inactive ingredient is listed later in the Description. Until 14 December 2026
only the evidence table's name was searched, and only in openfda.generic_name, so those labels were not found.

What this writes. One JSON per drug under --cache-dir, holding the search names, every query with the field it searched
and what it found, the field the kept labels were found by, the retrieval date, and per label its set_id,
effective_time and the sentences of its pharmacology sections that mention protein binding. Nothing is interpreted
here: which binder a sentence names is read by experiments/scope_label_plasma_binder_coverage.py, so a change to the
reading does not refetch. The cache is raw downloaded data, so it goes in its own directory and no code is run from it.

Idempotent and resumable: a drug whose cache file exists is skipped unless --refetch, or, with
--refetch-without-a-label, unless its cache file holds no label. Rate limited to openFDA's unauthenticated allowance.

Usage:
  python experiments/fetch_fda_label_protein_binding.py
"""
from __future__ import annotations

import argparse
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

import pandas as pd

from experiments.label_review.build_drug_names import rxnorm_names_by_perturbation

LABEL_ENDPOINT = "https://api.fda.gov/drug/label.json"
PHARMACOLOGY_SECTIONS = ("clinical_pharmacology", "pharmacokinetics", "description", "dosage_and_administration")
SENTENCE_BREAK = re.compile(r"(?<=[.;])\s+")
BINDING_WORDS = ("protein binding", "protein-binding", "bound to", "binds to", "glycoprotein", "albumin")
SECONDS_BETWEEN_REQUESTS = 0.34  # openFDA allows 240 unauthenticated requests a minute
RETRY_WAITS = (2, 4, 8, 16)
DEFAULT_ONSIDES_BRIDGE = Path("data/raw/onsides/v3.1.1/ingredient_identifier_bridge.json")


def binding_sentences(text: str) -> list[str]:
    """The sentences of one label section that say something about plasma protein binding."""
    kept = []
    for sentence in SENTENCE_BREAK.split(text):
        lowered = sentence.lower()
        if any(word in lowered for word in BINDING_WORDS) and ("protein" in lowered or "albumin" in lowered):
            kept.append(" ".join(sentence.split()))
    return kept


def rxnorm_names_of_each_drug(onsides_bridge: Path) -> dict[str, list[str]]:
    """perturbation_id -> the RxNorm ingredient names the OnSIDES identifier bridge unified with it, by the rule of
    experiments/label_review/build_drug_names.py. Empty when the bridge is absent (the caller says so)."""
    if not onsides_bridge.exists():
        return {}
    joined = rxnorm_names_by_perturbation(json.loads(onsides_bridge.read_text(encoding="utf-8")))
    return {perturbation_id: names.split(";") for perturbation_id, names in joined.items() if names}


def search_names_of(perturbation_id: str, perturbation_label: str, rxnorm_names: dict[str, list[str]]) -> list[str]:
    """The evidence table's name of the drug, then the one RxNorm ingredient unified with it when its own name is not
    an RxNorm ingredient name; no second name when two or more are unified, as for a drug and its enantiomer or
    deuterated form under one STITCH flat id (zopiclone and eszopiclone, tetrabenazine and deutetrabenazine), which are
    not synonyms (module docstring)."""
    unified = rxnorm_names.get(perturbation_id, [])
    if len(unified) == 1 and unified[0].lower() != perturbation_label.lower():
        return [perturbation_label, unified[0]]
    return [perturbation_label]


def search_labels(search: str, limit: int) -> tuple[str, dict]:
    """openFDA's labels for one search, or an empty payload when it has none; paced by SECONDS_BETWEEN_REQUESTS."""
    url = f"{LABEL_ENDPOINT}?search={urllib.parse.quote(search)}&limit={limit}"
    try:
        for attempt, wait in enumerate((0,) + RETRY_WAITS):
            if wait:
                time.sleep(wait)
            try:
                with urllib.request.urlopen(url, timeout=60) as response:
                    return url, json.loads(response.read())
            except urllib.error.HTTPError as error:
                if error.code == 404:  # openFDA answers a search with no match with 404
                    return url, {}
                if error.code not in (429, 500, 502, 503, 504) or attempt == len(RETRY_WAITS):
                    raise
            except (urllib.error.URLError, TimeoutError):
                if attempt == len(RETRY_WAITS):
                    raise
        return url, {}
    finally:
        time.sleep(SECONDS_BETWEEN_REQUESTS)


def names_the_drug_on_the_display_panel(result: dict, name: str) -> bool:
    """Whether a label's principal display panel (the carton text) names the drug, as a whole word."""
    panel = " ".join(result.get("package_label_principal_display_panel", [])).lower()
    return re.search(rf"\b{re.escape(name.lower())}\b", panel) is not None


def names_the_drug_first_in_the_description(result: dict, name: str) -> bool:
    """Whether the first sentence of a label's Description section names the drug, as a whole word."""
    description = " ".join(" ".join(result.get("description", [])).split())
    first_sentence = SENTENCE_BREAK.split(description, maxsplit=1)[0].lower()
    return re.search(rf"\b{re.escape(name.lower())}\b", first_sentence) is not None


def is_the_drug_s_own_label(result: dict, name: str) -> bool:
    """Whether a label found by its product data is the drug's own: its carton or its Description's first sentence
    names the drug (module docstring)."""
    return names_the_drug_on_the_display_panel(result, name) or names_the_drug_first_in_the_description(result, name)


def fetch_labels(names: list[str], limit: int) -> tuple[list[dict], list[dict], str]:
    """(every query made, the labels kept, the field they were found by) for one drug's search names: each name in
    openfda.generic_name, then, when none finds a label, each in spl_product_data_elements, keeping the labels that are
    the drug's own by is_the_drug_s_own_label (module docstring)."""
    queries = []
    for name in names:
        url, payload = search_labels(f'openfda.generic_name:"{name}"', limit)
        results = payload.get("results", [])
        queries.append({"url": url, "field": "openfda.generic_name", "name": name, "labels_found": len(results), "labels_kept": len(results)})
        if results:
            return queries, results, "openfda.generic_name"
    for name in names:
        url, payload = search_labels(f'spl_product_data_elements:"{name}"', limit)
        results = payload.get("results", [])
        kept = [result for result in results if is_the_drug_s_own_label(result, name)]
        queries.append({"url": url, "field": "spl_product_data_elements", "name": name, "labels_found": len(results), "labels_kept": len(kept)})
        if kept:
            return queries, kept, "spl_product_data_elements"
    return queries, [], ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--evidence-dir", type=Path, default=Path("data/processed/evidence_full_v3"))
    parser.add_argument("--cache-dir", type=Path, default=Path("data/raw/fda_labels"))
    parser.add_argument("--labels-per-drug", type=int, default=5)
    parser.add_argument("--refetch", action="store_true")
    parser.add_argument("--refetch-without-a-label", action="store_true",
                        help="refetch a drug whose cache file holds no label (a search made before 14 December 2026 found fewer labels)")
    parser.add_argument("--onsides-bridge", type=Path, default=DEFAULT_ONSIDES_BRIDGE)
    arguments = parser.parse_args()
    rxnorm_names = rxnorm_names_of_each_drug(arguments.onsides_bridge)
    if not rxnorm_names:
        print(f"no RxNorm names: {arguments.onsides_bridge} is absent, so each drug is searched under its evidence name alone")

    records = pd.read_parquet(arguments.evidence_dir / "evidence_records.parquet",
                              columns=["perturbation_id", "perturbation_type", "perturbation_label"])
    drugs = (records[records.perturbation_type == "drug"][["perturbation_id", "perturbation_label"]]
             .drop_duplicates().sort_values("perturbation_label"))
    arguments.cache_dir.mkdir(parents=True, exist_ok=True)
    fetched, skipped, without_a_label, failed = 0, 0, 0, []
    for row in drugs.itertuples(index=False):
        cache_path = arguments.cache_dir / f"{row.perturbation_id}.json"
        if cache_path.exists() and not arguments.refetch:
            if not (arguments.refetch_without_a_label and not json.loads(cache_path.read_text()).get("labels")):
                skipped += 1
                continue
        names = search_names_of(row.perturbation_id, row.perturbation_label, rxnorm_names)
        if len(names) > 1:
            print(f"{row.perturbation_label} ({row.perturbation_id}) is also searched as {names[1]}")
        try:
            queries, results, matched_by = fetch_labels(names, arguments.labels_per_drug)
        except Exception as error:  # noqa: BLE001 - the drug is recorded as unfetched and the loop goes on
            failed.append((row.perturbation_label, str(error)))
            continue
        labels = [{"set_id": result.get("set_id", ""), "effective_time": result.get("effective_time", ""),
                   "sentences": sorted({sentence for section in PHARMACOLOGY_SECTIONS
                                        for text in result.get(section, []) for sentence in binding_sentences(text)})}
                  for result in results]
        # "query" is the query the kept labels came from, or the last one made when none was kept, as in the cache
        # files written before 14 December 2026, which hold that field alone
        kept_by = [query for query in queries if query["labels_kept"]]
        cache_path.write_text(json.dumps({"perturbation_id": row.perturbation_id, "drug": row.perturbation_label,
                                          "search_names": names, "query": (kept_by or queries)[-1]["url"], "queries": queries,
                                          "matched_by": matched_by, "retrieved": date.today().isoformat(), "labels": labels}, indent=1))
        fetched += 1
        without_a_label += 0 if labels else 1
    print(f"drugs: {len(drugs)}; fetched {fetched}, already cached {skipped}, no openFDA label {without_a_label}")
    for drug, error in failed:
        print(f"unfetched: {drug}: {error}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
