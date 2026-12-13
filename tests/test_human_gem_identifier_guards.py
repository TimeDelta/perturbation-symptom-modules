"""Guards on Human-GEM's metabolite identifiers and corrected reactions, read after configs/human_gem_corrections.csv is
applied (rulings Q2 and Q5c of 20 November 2026, docs/item37_rulings_draft_2026-11-13.md section 21; Q5d, the
15(R)-HEPE repair, NAAA's other reactions and the palmitoylethanolamide transport of the same day, section 22).

Q2: no metChEBIID may resolve to an isotopically labelled ChEBI record, or be absent from the pinned ChEBI release
(data/raw/chebi/chebi_core.obo.gz: release 257 when the guard was written; the expectations below for Human-GEM
v2.1.1 were measured on 4 December 2026 against release 258, fetched that day). A pass of 20 November 2026 found six
metabolites (ten compartment rows of v2.0.1) annotated with a deuterated internal standard in place of the compound,
diazepam-d8 for diazepam among them; the corrections table repairs the four that v2.1.1 still carries, and the fifth
and sixth are upstream's own repairs: MAM01511's id is blank in v2.1.1, and MAM03787 is merged into MAM02387,
linoleate, whose ChEBI id is unlabelled (its row was dropped on 5 December 2026, decision 9.151 (3)). A record counts
as labelled on any of the three signals that pass used: an isotopic layer in its InChI, an isotope atom in its SMILES,
or descent by is_a from CHEBI:139358 "isotopically modified compound" (which holds the deuterated and tritiated
classes).

Q5c: the compartment rows that share one metsNoComp must agree on the first block of the InChIKey of their own InChI
and on their model name (the SBML name). In v2.0.1 both cases of ruling Q5 failed it (MAM03652's cytosolic row was
palmitoylethanolamide, a different key, and MAM20077's two rows carried the names of two unrelated compounds), as did
MAM00373 and MAM02766; v2.1.1 holds upstream's repair of all four, and the guard finds no case in it.

The pinned release is Human-GEM v2.1.1 since 4 December 2026 (decision 9.151 (1) and (2); PINNED_HUMAN_GEM_RELEASE in
graph/human_gem_corrections.py, which test_the_fetch_script_pins_the_release_the_corrections_are_written_against ties
to scripts/fetch_raw_sources.sh). The guards on the files run only on that release: files of another release on disk
(v2.0.1, in a checkout that has not fetched again) skip them, since the corrections are written against v2.1.1. From 4
to 5 December 2026 five rows of the corrections table whose target v2.1.1 changed or no longer had were held out of
the guards' reading, and a test checked that the full table stopped exactly at them; the adjudication of decision
9.151 (3) re-anchored or dropped all five on 5 December 2026, so the guards read the model through the whole table and
test_every_correction_finds_its_row_in_the_pinned_files checks that every row applies.

Q5d, 15(R)-HEPE, NAAA's other reactions and the transport: the corrected reactions are what the rulings say (MAR20093
to MAR20097 wholly in the lysosome, MAR20096 and MAR20097 with ASAH1 beside NAAA, MAR05339 without NAAA; MAR02560 and
MAR02571 the one-way glutathione-dependent reduction with the glutathione peroxidases; the added MAR90001 a reversible,
gene-free palmitoylethanolamide transport from cytosol to lysosome; since 13 December 2026 MAR07634 the
5-hydroxy-L-tryptophan and leucine exchange, MAR09886 and MAR09873 one-way, and methylcobalamin, MAM03322c, restored
with MAR03138 as v2.0.1 held them, decision 9.151), every reaction the corrections touch or add balances in elements
and charge but the one restored as held (RESTORED_AS_HELD, below), and no reaction of the model is less balanced in
charge than the pinned one is. Decision 9.151 (sheet No. 21) keeps MAR07629 removed as v2.1.1 removed it, with the
five SERCA and SPCA rows of HUMAN_GEM_CATALYSIS_REMOVED that went with it on 5 December 2026, and a guard checks that
no SERCA or SPCA gene is on a plasma-membrane calcium reaction.

The cases these guards find that no ruling has repaired yet are listed below by name, each with its reason, so the
tests pass now and fail on any new case. A listed case that no longer occurs fails as well, so the list is shortened
when its ruling lands rather than left stale. One case is listed while Human-GEM annotates H+ as CHEBI:24636 rather
than until a ruling lands (LABELLED_LEFT_AS_HUMAN_GEM_GIVES_IT, below): ruling Q4 merges the duplicate node that
annotation caused, where Reactome is imported, and leaving the annotation itself as Human-GEM gives it is a choice of
the session that first built the merge, on 4 December 2026, kept on main, not a ruling. A pinned release that
annotates H+ otherwise makes the listed case disappear, and the test then fails until the list is shortened.

The tests read gitignored raw data and skip when it is not on disk (scripts/fetch_raw_sources.sh fetches it).
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import html
import re
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import pandas as pd
import pytest

from mechanistic_pathway_learning.evidence.laboratory_abnormality_labels import human_gem_metabolites_by_chebi, read_chebi_relations
from mechanistic_pathway_learning.graph.human_gem_corrections import (
    DEFAULT_CORRECTIONS_PATH,
    PINNED_HUMAN_GEM_RELEASE,
    PINNED_HUMAN_GEM_SHA256,
    correct_metabolites_table,
    correct_sbml_text,
    corrections_without_their_row,
    parse_corrections,
    read_human_gem_corrections,
    read_human_gem_metabolites,
)

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
HUMAN_GEM_DIRECTORY = Path("data/raw/Human-GEM/model")
METABOLITES_PATH = HUMAN_GEM_DIRECTORY / "metabolites.tsv"
SBML_PATH = HUMAN_GEM_DIRECTORY / "Human-GEM.xml"
YAML_PATH = HUMAN_GEM_DIRECTORY / "Human-GEM.yml"
CHEBI_PATH = Path("data/raw/chebi/chebi_core.obo.gz")
ISOTOPICALLY_MODIFIED_COMPOUND = "CHEBI:139358"
SMILES_ISOTOPE_ATOM = re.compile(r"\[\d+[A-Za-z]")

# Q2. Metabolites whose metChEBIID is in no record of the ChEBI release on disk. Empty on v2.1.1 (measured 4 December
# 2026 against ChEBI 258). On v2.0.1 the pass of 20 November 2026 found 17 against ChEBI 257 (human_gem_chebi_audit.csv
# of that pass), and ruling Q3 is that each takes upstream Human-GEM's replacement, checked one by one. v2.1.1 holds
# upstream's replacement of 16 of them, and the 17th, MAM03569 (cis,cis-11,14-eicosadienoic acid), is no longer a base
# id: upstream merged it into MAM00008, (11Z,14Z)-eicosadienoic acid (PR #1090). The check of each one by one was made
# on 4 December 2026 against ChEBI 258 by structure, name, formula and charge, with KEGG as the second source where the
# row has a KEGG id: all 16 replacements name the model's compound and the merge holds, four of the 16 on ChEBI alone
# (MAM00664, MAM01315, MAM03630, MAM03813; docs/records/2026-12/human_gem_v2_1_1_adjudication_2026-12-04.md,
# section 5). So nothing absent from ChEBI awaits adjudication.
ABSENT_FROM_CHEBI_NOT_YET_ADJUDICATED: dict[tuple[str, str], str] = {}
# Q2. H+ is annotated as CHEBI:24636 "proton", the 1H ion, whose InChI and SMILES are isotopic by construction, where
# Reactome uses hydron, CHEBI:15378. Ruling Q4 (amendment item 37o) is that the duplicate proton is merged into one
# node per compartment, and since 4 December 2026 the merge is built where Reactome is imported
# (REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM in experiments/build_neuronal_graph_variant.py; on main since 6 December 2026),
# not by changing this annotation: no row of configs/human_gem_corrections.csv gives MAM02039 another ChEBI id, which
# would be a curated identifier, so the guard still finds the proton and exempts it here. Leaving the annotation is a
# choice of the session that first built the merge (4 December 2026), not part of the ruling.
LABELLED_LEFT_AS_HUMAN_GEM_GIVES_IT = {
    ("MAM02039", "CHEBI:24636"): "H+ annotated as proton rather than hydron; the duplicate node it caused is merged in the Reactome "
                                 "import (Q4, item 37o)",
}
# Q5c. Disagreements the guard finds in the corrected model that are not yet adjudicated. Empty since 20 November 2026:
# the two the guard found that day beyond ruling Q5, the c, n, r and x structure of MAM00373 (15(R)-HEPE) and the name
# of MAM02766r, were repaired in configs/human_gem_corrections.csv when the owner accepted them ("MAM00373 and MAM02766
# suggestions accepted"); since 4 December 2026 v2.1.1 holds those repairs itself.
INCHIKEY_DISAGREEMENTS_NOT_YET_ADJUDICATED: dict[str, str] = {}
NAME_DISAGREEMENTS_NOT_YET_ADJUDICATED: dict[str, str] = {}
# Decision 9.151 (2) and (3). From 4 to 5 December 2026 this file listed, as ROWS_PENDING_ADJUDICATION, the five rows of
# configs/human_gem_corrections.csv whose target Human-GEM v2.1.1 changed or no longer had (MAM03787c's ChEBI id, the
# added MAM20076l and MAR20096's substrate, written against MAM20076n, and the gene rules of MAR20096 and MAR20097,
# written against NAAA alone), read the model through the table without them, and checked that the full table stopped
# exactly at them. The adjudication of 5 December 2026 dropped the first and re-anchored the other four
# (docs/records/2026-12/human_gem_v2_1_1_adjudication_2026-12-04.md, section 1), and the list went with it. The two
# gene-rule rows (lines 74 and 79 of the table on v2.0.1), which the record holds settled by the standing ruling, their
# effect on v2.1.1 now a removal of ASAH2 and ACER2, were confirmed by the owner on 7 December 2026 (decision 9.151,
# step (3)).
# 15(R)-HEPE. The nuclear and peroxisomal copies of "15(R)-HEPE hydrolysis", off by +2 in charge as MAR02560 and
# MAR02571 were; the owner, 20 November 2026: they stay as pinned and are "flagged for follow-up". The model has no
# GSSG in either compartment, so the rewrite of the other two would need species there.
LEFT_AS_PINNED_FLAGGED_FOR_FOLLOW_UP = {
    "MAR02567": "15(R)-HEPE hydrolysis, nucleus: left as pinned, flagged for follow-up (the owner, 20 November 2026); unadjudicated",
    "MAR02577": "15(R)-HEPE hydrolysis, peroxisome: left as pinned, flagged for follow-up (the owner, 20 November 2026); unadjudicated",
}
# Species in no reaction after the corrections; the pinned model has none. Each is the cytosolic substrate of one of
# NAAA's reactions, which was its only reaction and moved to the lysosome (the owner, 20 November 2026: "accept the
# five NAAA verdicts"). Whether the rows should stay is not ruled, so they stay and are listed. MAM03885c, the
# cytosolic palmitoylethanolamide row ruling Q5a gave MAM03652c, was listed here until the transport MAR90001 (the
# owner, 20 November 2026: "yes, option 1 as long as it passes the check") put it in a reaction again. MAR20096's
# substrate was listed here as MAM20076n on v2.0.1; from 4 to 5 December 2026, while MAR20096's move waited for
# adjudication on v2.1.1, it stayed in its reaction and was not listed; since the move was re-anchored (5 December
# 2026) it is listed again, as MAM20076c, its v2.1.1 id.
SPECIES_IN_NO_REACTION_NOT_YET_ADJUDICATED = {
    "MAM03550c": "cytosolic N-dodecanoylethanolamine, whose only reaction MAR20094 moved to the lysosome; unadjudicated",
    "MAM03977c": "cytosolic N-tetradecanoylethanolamine, whose only reaction MAR20095 moved to the lysosome; unadjudicated",
    "MAM20075c": "cytosolic N-dodecanoylsphingosine, whose only reaction MAR20097 moved to the lysosome; unadjudicated",
    "MAM20076c": "cytosolic N-hexadecanoylsphingosine, whose only reaction MAR20096 moved to the lysosome; unadjudicated",
}
# Methylcobalamin (decision 9.151, step (3), ruled 7 December 2026: "option c", restored as v2.0.1 held it, the owner
# answering "yes" to restoring its reaction): MAR03138, SAM (+1) and cob(II)alamin (0) to SAH (0) and methylcobalamin
# (-1), balances in elements and is off by -2 in charge, as v2.0.1 held it; restoring it as held is the ruling.
RESTORED_AS_HELD = {"MAR03138": -2.0}
NAAA, ASAH1, ACER2, ASAH2 = "ENSG00000138744", "ENSG00000104763", "ENSG00000177076", "ENSG00000188611"
# The calcium ATPases by family (Human-GEM v2.1.1's genes.tsv): SERCA (ATP2A1 to ATP2A3), SPCA (ATP2C1, ATP2C2), PMCA
# (ATP2B1 to ATP2B4)
SERCA_GENES = {"ENSG00000196296", "ENSG00000174437", "ENSG00000074370"}
SPCA_GENES = {"ENSG00000017260", "ENSG00000064270"}
PMCA_GENES = {"ENSG00000070961", "ENSG00000157087", "ENSG00000067842", "ENSG00000058668"}
GLUTATHIONE_PEROXIDASES = {"ENSG00000116157", "ENSG00000117592", "ENSG00000164294", "ENSG00000167468", "ENSG00000176153",
                           "ENSG00000198704", "ENSG00000211445", "ENSG00000224586", "ENSG00000233276"}


def read_chebi_records(path: Path) -> tuple[dict[str, dict], dict[str, str]]:
    """(record by primary id, primary id by secondary id) from chebi_core.obo(.gz). A record holds name, inchi,
    smiles, is_a (a list) and obsolete."""
    opener = gzip.open if str(path).endswith(".gz") else open
    records: dict[str, dict] = {}
    primary_of: dict[str, str] = {}
    current = None
    with opener(path, "rt", encoding="utf-8") as handle:
        for line in handle:
            line = line.rstrip("\n")
            if line in ("[Term]", "[Typedef]"):
                current = None
            elif line.startswith("id: CHEBI:"):
                current = records.setdefault(line[4:], {"id": line[4:], "is_a": [], "obsolete": False})
            elif current is None:
                continue
            elif line.startswith("name: "):
                current["name"] = line[6:]
            elif line.startswith("alt_id: "):
                primary_of[line[8:]] = current["id"]
            elif line.startswith("is_a: CHEBI:"):
                current["is_a"].append(line[6:].split()[0])
            elif line.startswith("is_obsolete: true"):
                current["obsolete"] = True
            elif "chemrof:inchi_string" in line:
                current["inchi"] = line.split('"')[1]
            elif "chemrof:smiles_string" in line:
                current["smiles"] = line.split('"')[1]
    return records, primary_of


def descendants(root: str, records: dict[str, dict]) -> set[str]:
    """root and every record below it by is_a."""
    children: dict[str, set[str]] = defaultdict(set)
    for identifier, record in records.items():
        for parent in record["is_a"]:
            children[parent].add(identifier)
    found, stack = set(), [root]
    while stack:
        identifier = stack.pop()
        if identifier not in found:
            found.add(identifier)
            stack.extend(children[identifier])
    return found


def isotope_signals(record: dict, labelled_classes: set[str]) -> list[str]:
    """Which of the three isotope signals a ChEBI record carries; empty when it carries none."""
    signals = []
    inchi_layers = record.get("inchi", "").split("/")[1:]
    if any(layer.startswith("i") for layer in inchi_layers):
        signals.append("InChI isotopic layer")
    if SMILES_ISOTOPE_ATOM.search(record.get("smiles", "")):
        signals.append("SMILES isotope atom")
    if record["id"] in labelled_classes and record["id"] != ISOTOPICALLY_MODIFIED_COMPOUND:
        signals.append(f"descends from {ISOTOPICALLY_MODIFIED_COMPOUND}")
    return signals


def chebi_problems(metabolites: pd.DataFrame, records: dict[str, dict], primary_of: dict[str, str]) -> tuple[dict, dict]:
    """({(metsNoComp, ChEBI id): reason} absent from the release, {(metsNoComp, ChEBI id): signals} labelled)."""
    labelled_classes = descendants(ISOTOPICALLY_MODIFIED_COMPOUND, records)
    absent, labelled = {}, {}
    for base, cell in zip(metabolites["metsNoComp"], metabolites["metChEBIID"]):
        for chebi_id in (part.strip() for part in str(cell).split(";")):
            if not chebi_id:
                continue
            record = records.get(primary_of.get(chebi_id, chebi_id))
            if record is None:
                absent[(base, chebi_id)] = "not in the pinned ChEBI release"
            elif signals := isotope_signals(record, labelled_classes):
                labelled[(base, chebi_id)] = "; ".join(signals)
    return absent, labelled


def model_names(sbml_text: str) -> dict[str, str]:
    """Species id (without M_) -> its SBML name."""
    names = {}
    for tag in re.finditer(r"<species [^>]*>", sbml_text):
        attributes = dict(re.findall(r'([\w:]+)="([^"]*)"', tag.group(0)))
        if attributes.get("id", "").startswith("M_"):
            names[attributes["id"][2:]] = html.unescape(attributes.get("name", ""))
    return names


def compartment_disagreements(metabolites: pd.DataFrame, names: dict[str, str], inchikey_of) -> tuple[dict, dict]:
    """({metsNoComp: {species: key block}} where the rows disagree on the first InChIKey block of their own InChI,
    {metsNoComp: {species: name}} where they disagree on the model name). A row without an InChI takes no part in the
    first."""
    keys: dict[str, dict[str, str]] = defaultdict(dict)
    labels: dict[str, dict[str, str]] = defaultdict(dict)
    for species, base, inchi_text in zip(metabolites["mets"], metabolites["metsNoComp"], metabolites["metInChI"]):
        labels[base][species] = names.get(species, "")
        if inchi_text.strip():
            key = inchikey_of(inchi_text.strip())
            keys[base][species] = key.split("-")[0] if key else "<no key>"
    return ({base: by_row for base, by_row in keys.items() if len(set(by_row.values())) > 1},
            {base: by_row for base, by_row in labels.items() if len(set(by_row.values())) > 1})


def compare_with_known(found: dict, known: dict, what: str) -> None:
    new = {case: found[case] for case in found if case not in known}
    gone = sorted(case for case in known if case not in found)
    assert not new, f"{what}, a case no ruling covers: {new}"
    assert not gone, f"{what}: listed as known but no longer found, so remove it from the list here: {gone}"


# Unit tests of the guards' own logic, on records written here (no raw data needed).

def test_each_isotope_signal_is_read_and_an_unlabelled_record_carries_none():
    records = {
        "CHEBI:139358": {"id": "CHEBI:139358", "is_a": [], "obsolete": False},
        "CHEBI:76107": {"id": "CHEBI:76107", "is_a": ["CHEBI:139358"], "obsolete": False},
        "CHEBI:1": {"id": "CHEBI:1", "is_a": ["CHEBI:76107"], "obsolete": False, "inchi": "InChI=1S/C2H6O/c1-2-3/h3H,2H2,1H3/i1D3"},
        "CHEBI:2": {"id": "CHEBI:2", "is_a": [], "obsolete": False, "smiles": "[13CH3]O"},
        "CHEBI:3": {"id": "CHEBI:3", "is_a": [], "obsolete": False, "inchi": "InChI=1S/CH4O/c1-2/h2H,1H3", "smiles": "CO"},
    }
    classes = descendants("CHEBI:139358", records)
    assert isotope_signals(records["CHEBI:1"], classes) == ["InChI isotopic layer", "descends from CHEBI:139358"]
    assert isotope_signals(records["CHEBI:2"], classes) == ["SMILES isotope atom"]
    assert isotope_signals(records["CHEBI:3"], classes) == []
    # a stereo layer (/t, /b) or a protonation layer (/p) is not isotopic; an explicit-hydrogen SMILES atom [H] is not an isotope
    assert isotope_signals({"id": "CHEBI:4", "is_a": [], "inchi": "InChI=1S/C3H7NO2/c1-2(4)3(5)6/h2H,4H2,1H3,(H,5,6)/p-1/t2-/m0/s1",
                            "smiles": "[H][C@](C)(N)C([O-])=O"}, classes) == []


def test_the_problems_resolve_secondary_ids_and_split_cells():
    records = {"CHEBI:10": {"id": "CHEBI:10", "is_a": [], "obsolete": False, "inchi": "InChI=1S/CH4/h1H4"},
               "CHEBI:11": {"id": "CHEBI:11", "is_a": [], "obsolete": False, "inchi": "InChI=1S/CH4/h1H4/i1+1"}}
    table = pd.DataFrame({"metsNoComp": ["MAM1", "MAM2", "MAM3"], "metChEBIID": ["CHEBI:99", "CHEBI:10;CHEBI:12", ""]})
    absent, labelled = chebi_problems(table, records, {"CHEBI:99": "CHEBI:10", "CHEBI:12": "CHEBI:11"})
    assert absent == {}
    assert labelled == {("MAM2", "CHEBI:12"): "InChI isotopic layer"}
    absent, _ = chebi_problems(pd.DataFrame({"metsNoComp": ["MAM4"], "metChEBIID": ["CHEBI:77"]}), records, {})
    assert absent == {("MAM4", "CHEBI:77"): "not in the pinned ChEBI release"}


def test_compartment_rows_are_compared_on_key_block_and_name():
    table = pd.DataFrame({"mets": ["MAM1c", "MAM1e", "MAM2c", "MAM2m"], "metsNoComp": ["MAM1", "MAM1", "MAM2", "MAM2"],
                          "metInChI": ["InChI=A", "InChI=B", "InChI=A", ""]})
    keys = {"InChI=A": "AAAA-BBBB-N", "InChI=B": "CCCC-BBBB-N"}
    key_disagreements, name_disagreements = compartment_disagreements(
        table, {"MAM1c": "x", "MAM1e": "x", "MAM2c": "y", "MAM2m": "z"}, keys.get)
    assert key_disagreements == {"MAM1": {"MAM1c": "AAAA", "MAM1e": "CCCC"}}
    assert name_disagreements == {"MAM2": {"MAM2c": "y", "MAM2m": "z"}}
    with pytest.raises(AssertionError, match="no ruling covers"):
        compare_with_known(key_disagreements, {}, "InChIKey")
    with pytest.raises(AssertionError, match="no longer found"):
        compare_with_known({}, {"MAM9": "fixed"}, "InChIKey")


# The guards on the pinned files.

@lru_cache(maxsize=None)
def is_the_pinned_release(path: Path) -> bool:
    """Whether path holds the file of the pinned Human-GEM release (PINNED_HUMAN_GEM_SHA256)."""
    return path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == PINNED_HUMAN_GEM_SHA256[path.name]


needs_model = pytest.mark.skipif(
    not (is_the_pinned_release(METABOLITES_PATH) and is_the_pinned_release(SBML_PATH)),
    reason=f"data/raw/Human-GEM/model does not hold the pinned Human-GEM {PINNED_HUMAN_GEM_RELEASE} (scripts/fetch_raw_sources.sh fetches it)")
needs_chebi = pytest.mark.skipif(not CHEBI_PATH.exists(), reason="the pinned ChEBI ontology is not present")


def correction_rows() -> list[dict[str, str]]:
    with open(DEFAULT_CORRECTIONS_PATH, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


@pytest.fixture(scope="module")
def corrected_metabolites() -> pd.DataFrame:
    pinned = pd.read_csv(METABOLITES_PATH, sep="\t", dtype=str, keep_default_na=False)
    return correct_metabolites_table(pinned, read_human_gem_corrections(), "")


@pytest.fixture(scope="module")
def corrected_sbml_text() -> str:
    return correct_sbml_text(SBML_PATH.read_text(), read_human_gem_corrections())


def test_the_fetch_script_pins_the_release_the_corrections_are_written_against():
    """Decision 9.151 (1): scripts/fetch_raw_sources.sh fetches the tag and checks the hashes this module's guards and
    the corrections table are written against."""
    script = (REPOSITORY_ROOT / "scripts" / "fetch_raw_sources.sh").read_text()
    assert f'human_gem_tag="{PINNED_HUMAN_GEM_RELEASE}"' in script
    for name, digest in PINNED_HUMAN_GEM_SHA256.items():
        assert f"[{name}]={digest}" in script, f"scripts/fetch_raw_sources.sh does not pin {name} at {digest}"


@needs_model
def test_every_correction_finds_its_row_in_the_pinned_files(corrected_sbml_text):
    """Decision 9.151 (2) and (3): every row of the table finds its target in the pinned release, and every reaction row
    applies on its own (a row whose pinned value the release no longer holds raises), so a move of the pin cannot leave
    a row silently skipped. The fixture applies the whole table."""
    pinned = pd.read_csv(METABOLITES_PATH, sep="\t", dtype=str, keep_default_na=False)
    sbml_text = SBML_PATH.read_text()
    assert corrections_without_their_row(pinned, sbml_text, read_human_gem_corrections()) == []
    rows = correction_rows()
    # a restored species goes with the added reaction it was restored for, which these per-reaction tables leave out
    species_rows = [row for row in rows if not row["kind"].startswith("reaction_") and row["kind"] != "species_restored"]
    for reaction in sorted({row["row_id"] for row in rows if row["kind"].startswith("reaction_") and row["kind"] != "reaction_added"}):
        # a reaction's participant moves go together and may name an added species, so each reaction's rows are applied
        # with the species rows and without the other reactions'
        correct_sbml_text(sbml_text, parse_corrections(species_rows + [row for row in rows if row["row_id"] == reaction]))
    # the five rows written against v2.0.1 and adjudicated on 5 December 2026, as v2.1.1 holds them
    by_key = {(row["kind"], row["row_id"], row["column"]): row for row in rows}
    assert not any(row["row_id"].startswith("MAM03787") for row in rows), "MAM03787 is merged into MAM02387 in v2.1.1"
    assert by_key[("species_added", "MAM20076l", "copy_of")]["corrected_value"] == "MAM20076c"
    assert by_key[("reaction_species", "MAR20096", "MAM20076c")]["pinned_value"] == "MAM20076c"
    for reaction in ("MAR20096", "MAR20097"):
        row = by_key[("reaction_gene_rule", reaction, "gene_reaction_rule")]
        assert row["pinned_value"] == f"{ASAH1} or {NAAA} or {ACER2} or {ASAH2}" and row["corrected_value"] == f"{ASAH1} or {NAAA}"


@needs_model
def test_the_added_ids_are_unused_in_the_pinned_files():
    corrections = read_human_gem_corrections()
    texts = [path.read_text() for path in (METABOLITES_PATH, SBML_PATH, YAML_PATH) if path.exists()]
    for new in list(corrections.species_ids.values()) + list(corrections.species_added) + list(corrections.reactions_added):
        assert all(new not in text for text in texts), f"{new} is already in a pinned Human-GEM file"
    for restored in corrections.species_restored:  # a restored metabolite is in no compartment of the pinned files
        assert all(restored[:-1] not in text for text in texts), f"{restored[:-1]} is already in a pinned Human-GEM file"


@needs_model
def test_the_pinned_release_holds_the_two_renames_of_rulings_q5a_and_q5b(corrected_metabolites, corrected_sbml_text):
    """On v2.0.1 the table renamed MAM03652c to MAM03885c and MAM20077m to MAM20089m; v2.1.1 holds both itself
    (upstream's own repair in 2.1.0), so the rows were dropped on 4 December 2026 and the table renames nothing."""
    assert read_human_gem_corrections().species_ids == {}
    rows = corrected_metabolites.set_index("mets")
    assert rows.at["MAM03885c", "metsNoComp"] == "MAM03885" and rows.at["MAM03885c", "metChEBIID"] == "CHEBI:71464"
    assert rows.at["MAM20089m", "metsNoComp"] == "MAM20089" and rows.at["MAM20089m", "metChEBIID"] == "CHEBI:29144"
    assert "MAM03652c" not in rows.index and "MAM20077m" not in rows.index
    names = model_names(corrected_sbml_text)
    assert names["MAM03885c"] == "Palmitoylethanolamide" and "MAM03652c" not in names and "MAM20077m" not in names
    assert 'species="M_MAM20089m"' in corrected_sbml_text and 'species="M_MAM03885l"' in corrected_sbml_text
    # MAM03885c's only reaction, MAR20093, moved to the lysosome (Q5d); it is in the added transport MAR90001 alone
    assert 'species="M_MAM03652c"' not in corrected_sbml_text and 'species="M_MAM20077m"' not in corrected_sbml_text
    assert reactions_of(corrected_sbml_text, "MAM03885c") == {"MAR90001"} and 'id="M_MAM03885c"' in corrected_sbml_text


@needs_model
@needs_chebi
def test_no_chebi_id_is_isotopically_labelled_or_absent_from_the_pinned_release(corrected_metabolites):
    """Ruling Q2: would have caught the six deuterated annotations and the 17 absent ids."""
    records, primary_of = read_chebi_records(CHEBI_PATH)
    absent, labelled = chebi_problems(corrected_metabolites, records, primary_of)
    compare_with_known(absent, ABSENT_FROM_CHEBI_NOT_YET_ADJUDICATED, "a metChEBIID absent from the ChEBI release on disk")
    compare_with_known(labelled, LABELLED_LEFT_AS_HUMAN_GEM_GIVES_IT, "a metChEBIID that is an isotopically labelled ChEBI record")


@needs_model
@needs_chebi
def test_the_guard_catches_the_deuterated_annotations_in_the_pinned_table():
    """The guard checked against the defect it was written for: without the corrections it finds the four of the six
    that v2.1.1 still carries (on v2.0.1 it found all six; upstream blanked MAM01511's and has no MAM03787)."""
    records, primary_of = read_chebi_records(CHEBI_PATH)
    pinned = pd.read_csv(METABOLITES_PATH, sep="\t", dtype=str, keep_default_na=False)
    _, labelled = chebi_problems(pinned, records, primary_of)
    assert set(labelled) - set(LABELLED_LEFT_AS_HUMAN_GEM_GIVES_IT) == {
        ("MAM03323", "CHEBI:194180"), ("MAM02505", "CHEBI:145118"), ("MAM02973", "CHEBI:192250"), ("MAM03796", "CHEBI:230390")}


def test_the_reactome_mapper_takes_the_merges_of_ruling_q4_before_the_bridge():
    """Ruling Q4 (amendment item 37o): Reactome's hydron, 3-methoxytyramine and coenzyme A take Human-GEM's H+,
    3-methoxytyramine and CoA whatever the bridge would give, another id still goes through the bridge, and a release
    without a target stops the build."""
    from experiments.build_neuronal_graph_variant import REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM, reactome_small_molecule_mapper

    assert REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM == {"CHEBI:15378": "MAM02039", "CHEBI:1582": "MAM00821", "CHEBI:57287": "MAM01597"}
    targets = set(REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM.values())
    mapper = reactome_small_molecule_mapper({}, {}, {}, {"CHEBI:15378": {"MAM99998"}, "CHEBI:16236": {"MAM99999"}}, targets | {"MAM99998", "MAM99999"})
    assert {chebi: mapper(chebi) for chebi in REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM} == REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM
    assert mapper("CHEBI:16236") == "MAM99999" and mapper("CHEBI:1") is None
    with pytest.raises(ValueError, match="MAM00821"):
        reactome_small_molecule_mapper({}, {}, {}, {}, targets - {"MAM00821"})


@needs_model
@needs_chebi
def test_on_the_pinned_release_hydron_needs_its_merge_and_each_target_is_one_species(corrected_metabolites):
    """Why the hydron row is there: on the pinned release the bridge alone leaves CHEBI:15378 unmapped, since Human-GEM's
    H+ is CHEBI:24636, while v2.1.1's own ids carry 3-methoxytyramine and coenzyme A to their nodes. Each target is the
    one base id holding its KEGG id, so the merge joins one species and not a class of them."""
    from experiments.build_neuronal_graph_variant import REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM, reactome_small_molecule_mapper

    names, neighbours, children = read_chebi_relations(CHEBI_PATH)
    by_chebi = human_gem_metabolites_by_chebi(corrected_metabolites)
    bases = set(corrected_metabolites.metsNoComp)
    bridge = reactome_small_molecule_mapper(names, neighbours, children, by_chebi, bases, merges={})
    assert {chebi: bridge(chebi) for chebi in REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM} == {
        "CHEBI:15378": None, "CHEBI:1582": "MAM00821", "CHEBI:57287": "MAM01597"}
    merged = reactome_small_molecule_mapper(names, neighbours, children, by_chebi, bases)
    assert {chebi: merged(chebi) for chebi in REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM} == REACTOME_CHEBI_MERGED_INTO_HUMAN_GEM
    for base, kegg in {"MAM02039": "C00080", "MAM00821": "C05587", "MAM01597": "C00010"}.items():
        assert set(corrected_metabolites.metsNoComp[corrected_metabolites.metKEGGID == kegg]) == {base}


def inchikey_reader():
    rdkit_inchi = pytest.importorskip("rdkit.Chem.inchi")
    from rdkit import RDLogger

    RDLogger.DisableLog("rdApp.*")
    return rdkit_inchi.InchiToInchiKey


@needs_model
def test_compartment_rows_of_one_metabolite_agree_on_structure_and_name(corrected_metabolites, corrected_sbml_text):
    """Ruling Q5c."""
    key_disagreements, name_disagreements = compartment_disagreements(corrected_metabolites, model_names(corrected_sbml_text), inchikey_reader())
    compare_with_known(key_disagreements, INCHIKEY_DISAGREEMENTS_NOT_YET_ADJUDICATED, "compartment rows of one metsNoComp with different InChIKey first blocks")
    compare_with_known(name_disagreements, NAME_DISAGREEMENTS_NOT_YET_ADJUDICATED, "compartment rows of one metsNoComp with different model names")


@needs_model
def test_the_compartment_guard_finds_no_case_in_the_pinned_files():
    """On v2.0.1 the guard found, without the corrections, the two cases of ruling Q5 (MAM03652, MAM20077) and the two
    it found itself on 20 November 2026 (MAM00373, MAM02766), and nothing else. v2.1.1 holds upstream's repair of all
    four, so without the corrections it finds none; its logic is checked on written records by
    test_compartment_rows_are_compared_on_key_block_and_name."""
    pinned = pd.read_csv(METABOLITES_PATH, sep="\t", dtype=str, keep_default_na=False)
    key_disagreements, name_disagreements = compartment_disagreements(pinned, model_names(SBML_PATH.read_text()), inchikey_reader())
    assert set(key_disagreements) - set(INCHIKEY_DISAGREEMENTS_NOT_YET_ADJUDICATED) == set()
    assert set(name_disagreements) - set(NAME_DISAGREEMENTS_NOT_YET_ADJUDICATED) == set()


def species_properties(sbml_text: str) -> dict[str, tuple[int | None, str]]:
    """Species id (without M_) -> (charge, formula) from the SBML."""
    properties = {}
    for tag in re.finditer(r"<species [^>]*>", sbml_text):
        attributes = dict(re.findall(r'([\w:]+)="([^"]*)"', tag.group(0)))
        charge = attributes.get("fbc:charge")
        properties[attributes["id"][2:]] = (int(charge) if charge is not None else None, attributes.get("fbc:chemicalFormula", ""))
    return properties


def reaction_participants(sbml_text: str) -> dict[str, dict[str, float]]:
    """Reaction id (without R_) -> {species id: signed stoichiometry, negative for a reactant}."""
    reactions = {}
    for match in re.finditer(r'<reaction [^>]*?\bid="R_(\w+)"(.*?)</reaction>', sbml_text, re.DOTALL):
        reactants, _, products = match.group(2).partition("listOfProducts")
        participants: dict[str, float] = {}
        for part, sign in ((reactants, -1.0), (products, 1.0)):
            for species, amount in re.findall(r'<speciesReference species="M_([^"]+)" stoichiometry="([^"]+)"', part):
                participants[species] = participants.get(species, 0.0) + sign * float(amount)
        reactions[match.group(1)] = participants
    return reactions


def imbalance(participants: dict[str, float], properties: dict) -> tuple[float | None, dict[str, float]]:
    """(charge imbalance, None when a participant has no charge; {element: imbalance} for the elements that do not balance)."""
    charge, elements = 0.0, {}
    for species, amount in participants.items():
        species_charge, formula = properties[species]
        charge = None if charge is None or species_charge is None else charge + amount * species_charge
        for element, count in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
            elements[element] = elements.get(element, 0.0) + amount * (int(count) if count else 1)
    return charge, {element: value for element, value in elements.items() if abs(value) > 1e-9}


def reactions_of(sbml_text: str, species: str) -> set[str]:
    return {reaction for reaction, participants in reaction_participants(sbml_text).items() if species in participants}


def reaction_opening(sbml_text: str, reaction: str) -> str:
    return re.search(rf'<reaction [^>]*\bid="R_{reaction}"[^>]*>', sbml_text).group(0)


def reaction_genes(sbml_text: str, reaction: str) -> set[str]:
    block = re.search(rf'<reaction [^>]*\bid="R_{reaction}".*?</reaction>', sbml_text, re.DOTALL).group(0)
    return set(re.findall(r'fbc:geneProduct="G_([^"]+)"', block))


@needs_model
def test_the_corrected_reactions_are_what_the_rulings_say(corrected_sbml_text, corrected_metabolites):
    """Q5d, 15(R)-HEPE and NAAA's other reactions, read from the corrected SBML (cobra reads the same model:
    tests/test_human_gem_corrections.py), the whole table applied."""
    reactions = reaction_participants(corrected_sbml_text)
    assert reactions["MAR20093"] == {"MAM02040l": -1.0, "MAM03885l": -1.0, "MAM01797l": 1.0, "MAM02674l": 1.0}
    assert reaction_genes(corrected_sbml_text, "MAR20093") == {"ENSG00000138744"}, "NAAA alone, as pinned"
    assert 'fbc:lowerFluxBound="cobra_0_bound"' in reaction_opening(corrected_sbml_text, "MAR20093")
    for reaction, letter in (("MAR02560", "c"), ("MAR02571", "r")):
        assert reactions[reaction] == {f"MAM00375{letter}": -1.0, f"MAM02026{letter}": -2.0, f"MAM00373{letter}": 1.0,
                                       f"MAM02027{letter}": 1.0, f"MAM02040{letter}": 1.0}
        opening = reaction_opening(corrected_sbml_text, reaction)
        assert 'reversible="false"' in opening and 'fbc:lowerFluxBound="cobra_0_bound"' in opening and 'fbc:upperFluxBound="cobra_default_ub"' in opening
        assert 'name="Glutathione: 15(R)-HpEPE oxidoreductase"' in opening
        assert reaction_genes(corrected_sbml_text, reaction) == GLUTATHIONE_PEROXIDASES == reaction_genes(corrected_sbml_text, "MAR00988")
    names = model_names(corrected_sbml_text)
    assert names["MAM03885l"] == "Palmitoylethanolamide" and names["MAM01797l"] == "ethanolamine"
    rows = corrected_metabolites.set_index("mets")
    assert rows.at["MAM03885l", "metChEBIID"] == "CHEBI:71464" and rows.at["MAM01797l", "metChEBIID"] == "CHEBI:16000"
    assert rows.at["MAM03885l", "metHMR2ID"] == "" and rows.at["MAM01797l", "metRetired"] == ""
    # NAAA's other reactions: each wholly in the lysosome, on the added species, every coefficient as pinned. The ceramide
    # hydrolyses MAR20096 and MAR20097 take ASAH1 or NAAA, which on v2.1.1 removes ASAH2 and ACER2 from upstream's rule
    # (re-anchored 5 December 2026, decision 9.151 (3); the owner confirmed the two rows on 7 December 2026); ASAH2
    # and ACER2 keep the generic ceramidase reactions
    pinned_text = SBML_PATH.read_text()
    pinned = reaction_participants(pinned_text)
    assert reactions["MAR20094"] == {"MAM02040l": -1.0, "MAM03550l": -1.0, "MAM01797l": 1.0, "MAM02344l": 1.0}
    assert reactions["MAR20095"] == {"MAM02040l": -1.0, "MAM03977l": -1.0, "MAM01797l": 1.0, "MAM02494l": 1.0}
    assert pinned["MAR20096"] == {"MAM02040c": -1.0, "MAM20076c": -1.0, "MAM02674c": 1.0, "MAM02929c": 1.0}
    assert reactions["MAR20096"] == {"MAM02040l": -1.0, "MAM20076l": -1.0, "MAM02674l": 1.0, "MAM02929l": 1.0}
    assert reactions["MAR20097"] == {"MAM02040l": -1.0, "MAM20075l": -1.0, "MAM02344l": 1.0, "MAM02929l": 1.0}
    for reaction in ("MAR20094", "MAR20095"):
        assert reaction_genes(corrected_sbml_text, reaction) == {NAAA}
    for reaction in ("MAR20096", "MAR20097"):
        assert reaction_genes(pinned_text, reaction) == {ASAH1, NAAA, ACER2, ASAH2}
        assert reaction_genes(corrected_sbml_text, reaction) == {ASAH1, NAAA}
    for reaction in ("MAR00716", "MAR00753"):
        assert {ACER2, ASAH2} <= reaction_genes(corrected_sbml_text, reaction) == reaction_genes(pinned_text, reaction)
    for reaction in ("MAR20093", "MAR20094", "MAR20095", "MAR20096", "MAR20097"):
        assert 'fbc:lowerFluxBound="cobra_0_bound"' in reaction_opening(corrected_sbml_text, reaction)
    assert reaction_genes(corrected_sbml_text, "MAR05339") == reaction_genes(pinned_text, "MAR05339") - {NAAA}
    assert len(reaction_genes(corrected_sbml_text, "MAR05339")) == 11
    # the palmitoylethanolamide transport, added
    assert reactions["MAR90001"] == {"MAM03885c": -1.0, "MAM03885l": 1.0} and reaction_genes(corrected_sbml_text, "MAR90001") == set()
    opening = reaction_opening(corrected_sbml_text, "MAR90001")
    assert 'reversible="true"' in opening and 'fbc:lowerFluxBound="cobra_default_lb"' in opening and 'fbc:upperFluxBound="cobra_default_ub"' in opening
    assert 'name="transport of palmitoylethanolamide (cytosol to lysosome)"' in opening
    assert names["MAM03550l"] == "C12:0-Ethanolamide, Didecanoyl Ethanolamide" and rows.at["MAM03550l", "metsNoComp"] == "MAM03550"
    assert re.search(r'<species [^>]*id="M_MAM03550l"[^>]*compartment="l"', corrected_sbml_text)
    assert names["MAM20076l"] == names["MAM20076c"] and rows.at["MAM20076l", "metsNoComp"] == "MAM20076"
    assert rows.at["MAM20076l", "metChEBIID"] == rows.at["MAM20076c", "metChEBIID"] == "CHEBI:72959"
    assert re.search(r'<species [^>]*id="M_MAM20076l"[^>]*compartment="l"', corrected_sbml_text)
    assert "MAM20076n" not in rows.index and "MAM20076n" not in names, "v2.1.1 holds the species as MAM20076c (upstream PR #1088)"
    for reaction in LEFT_AS_PINNED_FLAGGED_FOR_FOLLOW_UP:
        assert reactions[reaction] == pinned[reaction], f"{reaction} is to stay as pinned"
        assert reaction not in read_human_gem_corrections().corrected_reactions()
    # decision 9.151, sheet Nos. 14 to 16 (rows added 13 December 2026): MAR07634 the 5-HTP and leucine exchange,
    # reversible and gene-free; MAR09886 (GABA) and MAR09873 (betaine) BGT-1's 3 Na+ : 2 Cl- : 1, now one-way, SLC6A12
    assert pinned["MAR07634"] == {"MAM01107c": -3.0, "MAM01371c": -2.0, "MAM02040c": -2.0, "MAM01107e": 3.0, "MAM01285c": 2.0,
                                  "MAM02039c": 2.0, "MAM02751c": 2.0}
    assert reactions["MAR07634"] == {"MAM01107e": -1.0, "MAM02360c": -1.0, "MAM01107c": 1.0, "MAM02360e": 1.0}
    assert reaction_genes(corrected_sbml_text, "MAR07634") == set() == reaction_genes(pinned_text, "MAR07634")
    assert 'fbc:lowerFluxBound="cobra_default_lb"' in reaction_opening(corrected_sbml_text, "MAR07634")
    for reaction, substrate in (("MAR09886", "MAM00970"), ("MAR09873", "MAM01393")):
        assert reactions[reaction] == pinned[reaction] == {f"{substrate}e": -1.0, "MAM01442e": -2.0, "MAM02519e": -3.0,
                                                           f"{substrate}c": 1.0, "MAM01442c": 2.0, "MAM02519c": 3.0}
        assert 'fbc:lowerFluxBound="cobra_0_bound"' in reaction_opening(corrected_sbml_text, reaction)
        assert 'fbc:lowerFluxBound="cobra_default_lb"' in reaction_opening(pinned_text, reaction)
        assert reaction_genes(corrected_sbml_text, reaction) == reaction_genes(pinned_text, reaction) == {"ENSG00000111181"}
    # methylcobalamin (decision 9.151, step (3), ruled 7 December 2026): MAM03322c and MAR03138 as v2.0.1 held them
    assert "MAM03322c" in names and names["MAM03322c"] == "Methylcobalamin" and "MAM03322c" not in model_names(pinned_text)
    assert rows.at["MAM03322c", "metsNoComp"] == "MAM03322" and rows.at["MAM03322c", "metKEGGID"] == "C06453"
    assert rows.at["MAM03322c", "metChEBIID"] == "" and rows.at["MAM03322c", "metRetired"] == "C06453_c"
    assert species_properties(corrected_sbml_text)["MAM03322c"] == (-1, "C63CoH91N13O14P")
    assert reactions["MAR03138"] == {"MAM01599c": -1.0, "MAM02877c": -1.0, "MAM02871c": 1.0, "MAM03322c": 1.0}
    assert reactions_of(corrected_sbml_text, "MAM03322c") == {"MAR03138"} and reaction_genes(corrected_sbml_text, "MAR03138") == set()
    opening = reaction_opening(corrected_sbml_text, "MAR03138")
    assert 'reversible="false"' in opening and 'name="Methionine Synthase"' in opening and 'fbc:lowerFluxBound="cobra_0_bound"' in opening
    assert "identifiers.org/ec-code/2.1.1.13" in re.search(r'<reaction [^>]*id="R_MAR03138".*?</reaction>', corrected_sbml_text, re.DOTALL).group(0)
    from mechanistic_pathway_learning.evidence.laboratory_abnormality_labels import MANUAL_HUMAN_GEM_MAPPINGS
    assert MANUAL_HUMAN_GEM_MAPPINGS["CHEBI:28115"] == frozenset({"MAM03322"}), "the label keeps its mapping to MAM03322"


@needs_model
def test_no_reaction_is_less_balanced_in_charge_after_the_corrections(corrected_sbml_text):
    """Every reaction the corrections touch or add balances in elements and charge, but MAR03138, restored as v2.0.1
    held it and off by -2 in charge (RESTORED_AS_HELD); no other reaction's charge balance changes. The two copies of
    15(R)-HEPE hydrolysis left as pinned keep their +2, listed with the owner's reason."""
    pinned_text = SBML_PATH.read_text()
    pinned, corrected = reaction_participants(pinned_text), reaction_participants(corrected_sbml_text)
    pinned_properties, corrected_properties = species_properties(pinned_text), species_properties(corrected_sbml_text)
    applied = read_human_gem_corrections()
    added = set(applied.reactions_added)
    assert set(corrected) == set(pinned) | added and not set(pinned) & added
    touched = applied.corrected_reactions() | added
    for reaction in sorted(touched):
        charge, elements = imbalance(corrected[reaction], corrected_properties)
        assert charge == RESTORED_AS_HELD.get(reaction, 0) and elements == {}, (
            f"{reaction} does not balance after its correction: charge {charge}, elements {elements}")
    for reaction in pinned:
        before = imbalance(pinned[reaction], pinned_properties)[0]
        after = imbalance(corrected[reaction], corrected_properties)[0]
        if reaction not in touched:
            assert before == after, f"{reaction}: its charge balance moved from {before} to {after}, and no correction names it"
        elif before is not None and after is not None:
            assert abs(after) <= abs(before), f"{reaction}: less balanced in charge after its correction"
    for reaction in LEFT_AS_PINNED_FLAGGED_FOR_FOLLOW_UP:
        assert imbalance(corrected[reaction], corrected_properties)[0] == 2.0


@needs_model
def test_no_serca_or_spca_gene_is_on_a_plasma_membrane_calcium_reaction(corrected_sbml_text):
    """Decision 9.75 removed the five (gene, MAR07629) pairs, SERCA's ATP2A1 to ATP2A3 and SPCA's ATP2C1 and ATP2C2, from
    the plasma-membrane calcium ATPase reaction MAR07629 on Human-GEM v2.0.1; v2.1.1 deprecated MAR07629 into MAR00119,
    the PMCA reaction, so the five rows of HUMAN_GEM_CATALYSIS_REMOVED went on 5 December 2026, and the owner kept
    MAR07629 removed on 8 December 2026 (decision 9.151, sheet No. 21). So no corrected reaction is MAR07629, and the
    SERCA and SPCA genes catalyse only their store reactions, MAR20212 and MAR20213 (SERCA) and MAR20214 (SPCA), none of
    which crosses the plasma membrane; MAR00119 keeps the PMCA genes alone."""
    reactions = reaction_participants(corrected_sbml_text)
    assert "MAR07629" not in reactions
    genes_of = {reaction: reaction_genes(corrected_sbml_text, reaction) for reaction in reactions}
    assert {reaction for reaction, genes in genes_of.items() if genes & SERCA_GENES} == {"MAR20212", "MAR20213"}
    assert {reaction for reaction, genes in genes_of.items() if genes & SPCA_GENES} == {"MAR20214"}
    for reaction in ("MAR20212", "MAR20213", "MAR20214"):
        assert not {species[-1] for species in reactions[reaction]} & {"e"}, f"{reaction} crosses the plasma membrane"
    assert genes_of["MAR00119"] == PMCA_GENES


@needs_model
def test_every_species_is_in_a_reaction_but_the_listed_ones(corrected_sbml_text):
    referenced = set(re.findall(r'<speciesReference species="M_([^"]+)"', corrected_sbml_text))
    pinned_text = SBML_PATH.read_text()
    assert set(species_properties(pinned_text)) <= set(re.findall(r'<speciesReference species="M_([^"]+)"', pinned_text)), "the pinned model has none"
    unreferenced = {species: "in no reaction" for species in species_properties(corrected_sbml_text) if species not in referenced}
    compare_with_known(unreferenced, SPECIES_IN_NO_REACTION_NOT_YET_ADJUDICATED, "a species in no reaction")


@needs_model
def test_both_readers_of_metchebiid_split_the_two_id_cell_of_pristanic_acid():
    """MAM02766 carries "CHEBI:761004;CHEBI:77268" (the owner, 20 November 2026: "Pristanic acid accept"). Every reader of
    the column goes through one of these two, and each id reaches the base."""
    from mechanistic_pathway_learning.graph.chembl_activity_negatives import chebi_of_base

    table = read_human_gem_metabolites(METABOLITES_PATH)
    by_chebi = human_gem_metabolites_by_chebi(table)
    assert "MAM02766" in by_chebi["CHEBI:761004"] and "MAM02766" in by_chebi["CHEBI:77268"]
    assert chebi_of_base(read_human_gem_metabolites(METABOLITES_PATH, usecols=["metsNoComp", "metChEBIID"]))["MAM02766"] == {"CHEBI:761004", "CHEBI:77268"}
