"""Compare the PubMed fields of each work against its saved Europe PMC core record.

CLAUDE.md asks that a docs/references.bib entry take its fields from the PubMed record and confirm them against
Europe PMC, "by a script that compares them where one can". This is that script. It prints, for every work, each
field where the two indexes agree and each where they differ, so that a difference is recorded beside the entry
instead of being settled silently.
"""
import json, pathlib, re, sys

saved_europe_pmc_record_by_pubmed_id = {
    "42392224": "d7278a32457e1d89", "23333322": "91a7f32c44f73de6", "23018445": "0beee1e6a61df9ed",
    "24492587": "c623b4f5536d76c1", "24590313": "fc62423e8148cebf", "24372004": "4751a56d9b6ce0f3",
    "30789308": "935f660b116d6d7a", "12642466": "9bceb194343e806a", "15762767": "5b41ec0066435178",
}
pubmed_fields_by_pubmed_id = json.loads(pathlib.Path('/tmp/bibwork/pubmed_fields.json').read_text())

def normalise_page_range(page_range):
    """PubMed abbreviates an end page ("103-41") where Europe PMC spells it out ("103-141"); expand the short form."""
    if not page_range or '-' not in page_range:
        return page_range
    first_page, last_page = page_range.split('-', 1)
    if first_page.isdigit() and last_page.isdigit() and len(last_page) < len(first_page):
        last_page = first_page[:len(first_page) - len(last_page)] + last_page
    return f'{first_page}-{last_page}'

def strip_trailing_full_stop(text):
    return (text or '').rstrip('.').strip()

for pubmed_id, pubmed_fields in pubmed_fields_by_pubmed_id.items():
    europe_pmc_path = pathlib.Path('data/raw/public_pages') / f'{saved_europe_pmc_record_by_pubmed_id[pubmed_id]}.txt'
    europe_pmc_record = json.loads(europe_pmc_path.read_text())['resultList']['result'][0]
    journal_info = europe_pmc_record.get('journalInfo', {})
    comparisons = {
        'title': (strip_trailing_full_stop(pubmed_fields['title']), strip_trailing_full_stop(europe_pmc_record.get('title'))),
        'journal': (pubmed_fields['journal'].lower(), (journal_info.get('journal', {}).get('title') or '').lower()),
        'year': (str(pubmed_fields['year']), str(europe_pmc_record.get('pubYear'))),
        'volume': (str(pubmed_fields['volume']), str(journal_info.get('volume'))),
        'issue': (str(pubmed_fields['issue']), str(journal_info.get('issue'))),
        'pages': (normalise_page_range(pubmed_fields['pages']), normalise_page_range(europe_pmc_record.get('pageInfo'))),
        'doi': (pubmed_fields['doi'], europe_pmc_record.get('doi')),
        'author count': (str(len(pubmed_fields['authors'])), str(len(europe_pmc_record.get('authorList', {}).get('author', [])))),
    }
    europe_pmc_authors = europe_pmc_record.get('authorList', {}).get('author', [])
    author_differences = []
    for index, (family_name, given_names) in enumerate(pubmed_fields['authors']):
        if index >= len(europe_pmc_authors):
            author_differences.append(f'author {index + 1} ({family_name}) missing from Europe PMC')
            continue
        europe_pmc_author = europe_pmc_authors[index]
        if strip_trailing_full_stop(europe_pmc_author.get('lastName')) != strip_trailing_full_stop(family_name):
            author_differences.append(f"author {index + 1}: PubMed '{family_name}' against Europe PMC '{europe_pmc_author.get('lastName')}'")
    agreeing = [name for name, (a, b) in comparisons.items() if a == b]
    differing = {name: (a, b) for name, (a, b) in comparisons.items() if a != b}
    print(f'--- PMID {pubmed_id} ---')
    print('  agree on:', ', '.join(agreeing) if agreeing else 'nothing')
    for name, (from_pubmed, from_europe_pmc) in differing.items():
        print(f'  DIFFER {name}: PubMed {from_pubmed!r} against Europe PMC {from_europe_pmc!r}')
    for difference in author_differences:
        print('  DIFFER', difference)
    if not differing and not author_differences:
        print('  every field compared agrees')
    print('  Europe PMC licence field:', europe_pmc_record.get('license'), '| open access:', europe_pmc_record.get('isOpenAccess'), '| PMCID:', europe_pmc_record.get('pmcid'))
