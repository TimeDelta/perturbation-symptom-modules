"""Extend item 38(g)'s 54 held-back gene endpoints with their HGNC long-form synonyms.

`[P 21]` searches a gene whose symbol is an ordinary English word, or one or two characters long, by
its approved name alone. An approved name is rarely written out in a title or an abstract, so those
54 count far below the rest. This adds each symbol's `alias_name` and `prev_name` from the pinned
HGNC set, which are long forms like the approved name and so need no common-word test, and leaves
`alias_symbol` and `prev_symbol` out, which would.
"""
import csv, json
from pathlib import Path

HGNC_PATH = Path('data/raw/hgnc/hgnc_complete_set.txt')
ENDPOINT_LIST = Path('runs/study_volume_38g/endpoint_list.csv')
EXTENDED_LIST = Path('runs/study_volume_38g/endpoint_list_2026-12-25.csv')
SUBSET_FOR_QUERY = Path('/tmp/claude-0/s/913315976081/scratchpad/synonym_repair_1225/endpoints_54.csv')
SUMMARY = Path('/tmp/claude-0/s/913315976081/scratchpad/synonym_repair_1225/extension_summary.json')

long_forms_by_symbol = {}
with HGNC_PATH.open(encoding='utf-8', newline='') as handle:
    for row in csv.DictReader(handle, delimiter='\t'):
        names = []
        for column in ('alias_name', 'prev_name'):
            raw = (row.get(column) or '').strip().strip('"')
            names += [part.strip().strip('"') for part in raw.split('|') if part.strip()]
        long_forms_by_symbol[row['symbol']] = names

endpoints = list(csv.DictReader(ENDPOINT_LIST.open(encoding='utf-8', newline='')))
fieldnames = list(endpoints[0].keys())
extended, not_in_hgnc, no_synonyms = [], [], []

for row in endpoints:
    terms = row['query_terms'].split('|')
    if row['endpoint_kind'] != 'gene' or row['endpoint_id'] in terms:
        continue
    symbol = row['endpoint_id']
    if symbol not in long_forms_by_symbol:
        not_in_hgnc.append(symbol)
        continue
    added = [name for name in long_forms_by_symbol[symbol] if name not in terms]
    if not added:
        no_synonyms.append(symbol)
        continue
    row['query_terms'] = '|'.join(terms + added)
    extended.append({'symbol': symbol, 'terms_before': terms, 'terms_added': added})

with EXTENDED_LIST.open('w', encoding='utf-8', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(endpoints)

extended_symbols = {entry['symbol'] for entry in extended}
with SUBSET_FOR_QUERY.open('w', encoding='utf-8', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows([row for row in endpoints if row['endpoint_id'] in extended_symbols])

SUMMARY.write_text(json.dumps({'extended': extended, 'not_in_hgnc': not_in_hgnc,
                               'no_long_form_synonyms': no_synonyms}, indent=1))
print(f"held-back endpoints extended: {len(extended)}")
print(f"  not found in the pinned HGNC set: {not_in_hgnc or 'none'}")
print(f"  found but with no long-form synonym: {no_synonyms or 'none'}")
for entry in extended[:6]:
    print(f"  {entry['symbol']:9s} + {len(entry['terms_added'])}: {entry['terms_added'][:3]}")
