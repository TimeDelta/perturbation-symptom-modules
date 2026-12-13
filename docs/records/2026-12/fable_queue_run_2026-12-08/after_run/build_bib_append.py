"""Build the docs/references.bib append for the Fable queue records of 7 and 8 December 2026.

Run from the worktree root. Prints a report; with --write appends to docs/references.bib.
"""
import re
import sys
import unicodedata
from pathlib import Path

RECORDS_DIRECTORY = Path("docs/records/2026-12")
SETTLED_NINE = Path(
    "/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/"
    "fable_queue_1208/after_run/bib_settled_nine.bib")
MAIN_BIBLIOGRAPHY = Path("docs/references.bib")

# (draft bibliography, record it serves, sourcing sentence for the section header)
DRAFTS = [
    ("mar11311_calcium_channels_2026-12-08_bib_drafts.bib", "mar11311_calcium_channels_2026-12-08.md",
     "Every field was read from the work's PubMed record (PubMed connector, 8 December 2026) and confirmed against Europe\n"
     "% PMC (REST search, saved beside the record in mar11311_calcium_channels_pages/europepmc/)."),
    ("cyclase_gnb5_and_ac3478_2026-12-08_bib_drafts.bib", "cyclase_gnb5_and_ac3478_2026-12-08.md",
     "Every entry's author list, journal, year, volume, issue and pages agree between the PubMed record and Europe PMC's\n"
     "% record (search by PMID, 24 of 24 found, read 8 December 2026)."),
    ("golgi_calcium_pair_2026-12-08_bib_drafts.bib", "golgi_calcium_pair_2026-12-08.md",
     "Fields were read from each paper's PubMed record (PubMed connector, 8 December 2026) and agree, for all eleven, with\n"
     "% Europe PMC's record (REST search by PMID or DOI, read 8 December 2026, saved in golgi_calcium_pair_2026-12-08_pages/)."),
    ("ph_optimum_curation_9135_2026-12-08_bib_drafts.bib", "ph_optimum_curation_9135_2026-12-08.md",
     "Every field was read from Europe PMC's record (REST search, 8 December 2026, saved in\n"
     "% ph_optimum_curation_9135_2026-12-08_pages/) and confirmed against the paper's PubMed record (PubMed connector,\n"
     "% 8 December 2026). Most entries hold the abstract or only BRENDA's reading, as each note says."),
    ("ph_optimum_compartment_tracking_2026-12-07.bib", "ph_optimum_compartment_tracking_2026-12-07.md",
     "29 are held by PubMed (fields from the PubMed record, confirmed against Europe PMC); gado2025machine is not\n"
     "% (fields from Crossref, confirmed against OpenAlex). Of undetermined peer review and never cited alone:\n"
     "% garciamoreno2009adaptations, qiu2026response, rogers1966mevalonate."),
    ("ph_optimum_isozymes_and_brenda_2026-12-07.bib", "ph_optimum_isozymes_and_brenda_2026-12-07.md",
     "Fields of the PubMed-held works were read from the PubMed record (PubMed connector) and compared by script with the\n"
     "% Europe PMC record; the two others take Crossref confirmed against OpenAlex. Each note says what is held."),
    ("ph_optimum_predictors_2026-12-07.bib", "ph_optimum_predictors_2026-12-07.md",
     "21 works are held by PubMed (fields from the PubMed record, confirmed against the Europe PMC core record,\n"
     "% 7 December 2026); four are not (fields from Crossref, confirmed against OpenAlex); two are recent preprints,\n"
     "% cited with \"not peer reviewed\" and marked for follow-up in their notes. Of undetermined peer review and never\n"
     "% cited alone: zhou2026caution, qiu2026response, zhou2026leveraging, yan2019predicting, song2026asphopt,\n"
     "% wang2025deepph."),
    ("ph_optimum_identifiability_controls_2026-12-07.bib", "ph_optimum_identifiability_controls_2026-12-07.md",
     "14 are held by PubMed (fields from the PubMed record, compared with Europe PMC's core record, 7 December 2026);\n"
     "% 5 are not (fields from Crossref, confirmed against OpenAlex). Reused and not repeated: ref32_kacser1973 and\n"
     "% ref33_heinrich1974. Of undetermined peer review and relied on by nothing: sheikholeslami2025utilizing."),
    ("treatment_data_posted_item_results_2026-12-07_bib_drafts.bib", "treatment_data_posted_item_results_2026-12-07.md",
     "Every author list, title, journal, year, volume, issue and page range was read from the work's PubMed record\n"
     "% (PubMed connector) and confirmed against its Europe PMC record (REST search, 8 December 2026, saved in\n"
     "% treatment_data_g3_check_recheck_2026-12-08_pages/bib_epmc/). Where the two disagree the note says on what."),
    ("treatment_data_precedent_and_sufficiency_2026-12-07_bib_drafts.bib",
     "treatment_data_precedent_and_sufficiency_2026-12-07.md",
     "Every author list, title, journal, year, volume, issue and page range was read from the work's PubMed record\n"
     "% (PubMed connector) and confirmed against its Europe PMC record (REST search, 8 December 2026, saved in\n"
     "% treatment_data_g3_check_recheck_2026-12-08_pages/bib_epmc/). Where the two disagree the note says on what."),
]

ENTRY_PATTERN = re.compile(r"^@(\w+)\s*\{\s*([^,\s]+)\s*,.*?^\}\s*$", re.S | re.M)


def entries_of(text):
    return [(match.group(2), match.group(0).strip()) for match in ENTRY_PATTERN.finditer(text)]


def field_of(entry_text, field_name):
    match = re.search(r"^\s*" + field_name + r"\s*=\s*\{(.*?)\},?\s*$", entry_text, re.M)
    return match.group(1).strip() if match else None


TEX_ACCENT_BY_COMBINING_MARK = {"́": "'", "̀": "`", "̈": '"', "̂": "^", "̃": "~",
                                "̌": "v", "̧": "c", "̄": "="}
TEX_LETTER = {"ß": "{\\ss}", "ø": "{\\o}", "Ø": "{\\O}", "ł": "{\\l}", "Ł": "{\\L}", "æ": "{\\ae}", "å": "{\\aa}",
              "Å": "{\\AA}"}


def tex_escaped_name_list(author_field):
    """Write accented Latin letters in an author list as TeX escapes, the form docs/references.bib uses."""
    written = []
    for character in author_field:
        if ord(character) < 128:
            written.append(character)
            continue
        if character in TEX_LETTER:
            written.append(TEX_LETTER[character])
            continue
        decomposed = unicodedata.normalize("NFD", character)
        base, marks = decomposed[0], decomposed[1:]
        if len(marks) == 1 and marks in TEX_ACCENT_BY_COMBINING_MARK and ord(base) < 128:
            written.append("{\\" + TEX_ACCENT_BY_COMBINING_MARK[marks] + base + "}")
        else:
            raise ValueError(f"no TeX escape for {character!r} in {author_field!r}")
    return "".join(written)


def with_author_escaped(entry_text):
    def replace(match):
        return match.group(1) + tex_escaped_name_list(match.group(2)) + match.group(3)
    return re.sub(r"^(\s*author\s*=\s*\{)(.*?)(\},?\s*)$", replace, entry_text, count=1, flags=re.M)


def main():
    write = "--write" in sys.argv
    main_text = MAIN_BIBLIOGRAPHY.read_text(encoding="utf-8")
    main_entries = entries_of(main_text)
    main_keys = {key for key, _ in main_entries}
    main_dois = {(field_of(text, "doi") or "").lower(): key for key, text in main_entries if field_of(text, "doi")}
    settled = dict(entries_of(SETTLED_NINE.read_text(encoding="utf-8")))
    assert len(settled) == 9, settled.keys()

    placed = {}  # key -> record that carries it in the append
    texts = {}
    sections = []
    problems = []
    for draft_name, record_name, sourcing in DRAFTS:
        draft_entries = entries_of((RECORDS_DIRECTORY / draft_name).read_text(encoding="utf-8"))
        section_entries = []
        shared_with_earlier = []
        for key, text in draft_entries:
            if key.startswith("clearing_"):
                problems.append(f"{draft_name}: {key} skipped (clearing_ prefix)")
                continue
            chosen = settled.get(key, text)
            if key in main_keys:
                problems.append(f"{draft_name}: {key} ALREADY IN MAIN")
                continue
            if key in placed:
                if key not in settled and texts[key] != chosen:
                    problems.append(f"{draft_name}: {key} DIFFERS from the copy in {placed[key]}")
                shared_with_earlier.append(key)
                continue
            doi = (field_of(chosen, "doi") or "").lower()
            if doi and doi in main_dois:
                problems.append(f"{draft_name}: {key} DOI {doi} already in main as {main_dois[doi]}")
                continue
            if doi and not re.fullmatch(r"10\.\d{4,9}/\S+", doi):
                problems.append(f"{draft_name}: {key} DOI shape {doi}")
            if not any(field_of(chosen, field) for field in ("doi", "eprint", "isbn", "url", "howpublished")):
                pmid = field_of(chosen, "pmid")
                if pmid:
                    # the form docs/references.bib already uses for a PubMed record with no DOI
                    chosen = re.sub(r"^(\s*pmid\s*=\s*\{" + pmid + r"\},)$",
                                    lambda m: m.group(1) + "\n  url     = {https://pubmed.ncbi.nlm.nih.gov/" + pmid + "/},",
                                    chosen, count=1, flags=re.M)
                    problems.append(f"{draft_name}: {key} had no locator; PubMed address added as url")
                else:
                    problems.append(f"{draft_name}: {key} has no locator")
            chosen = with_author_escaped(chosen)
            placed[key] = record_name
            texts[key] = settled.get(key, text)
            section_entries.append(chosen)
        header = [
            f"% Entries for docs/references.bib, for the works cited by docs/records/2026-12/{record_name}",
            f"% (drafts in docs/records/2026-12/{draft_name}, checked on Fable, appended 8 December 2026).",
            "% " + sourcing,
        ]
        if shared_with_earlier:
            header.append("% Also cited by this record and entered above under an earlier record: "
                          + ", ".join(shared_with_earlier) + ".")
        settled_here = [key for key, _ in draft_entries if key in settled and placed.get(key) == record_name]
        if settled_here:
            header.append("% Settled on Fable on 8 December 2026 from two drafts that held the key with different text: "
                          + ", ".join(settled_here) + ".")
        sections.append((header, section_entries))

    # one DOI under two new keys?
    new_dois = {}
    for key, text in texts.items():
        doi = (field_of(text, "doi") or "").lower()
        if doi:
            new_dois.setdefault(doi, []).append(key)
    for doi, keys in new_dois.items():
        if len(keys) > 1:
            problems.append(f"DOI {doi} under {keys}")

    print(f"{len(placed)} new entries; problems: {len(problems)}")
    for problem in problems:
        print("  ", problem)
    for (header, entries) in sections:
        print(header[0].split("/")[-1], len(entries))
    if write:
        wrapped_header_lines = []
        block = []
        for header, entries in sections:
            block.append("\n".join(header) + "\n\n" + "\n\n".join(entries))
        appended = "\n\n" + "\n\n\n".join(block) + "\n"
        MAIN_BIBLIOGRAPHY.write_text(main_text.rstrip("\n") + "\n" + appended, encoding="utf-8")
        print("written")


if __name__ == "__main__":
    main()
