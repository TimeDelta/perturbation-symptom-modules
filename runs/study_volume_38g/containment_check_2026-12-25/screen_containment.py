"""Screen item 38(g)'s searched gene terms for the fault the classification pass of 25 December found:
a phrase that Europe PMC matches inside another gene's longer name.

A `TITLE_ABS:"<phrase>"` match catches the phrase wherever it occurs, including inside a longer
phrase, so a term that is a whole-word run inside another gene's name returns that other gene's
records. The pass found this for NSF ("N-ethylmaleimide-sensitive factor" inside "... attachment
protein receptor"), TH and REL among the 54 held-back symbols. The owner asked on 25 December 2026
whether the same check should run against the 2,426 gene endpoints whose own terms were never
examined: "Yes".

This is the offline half, over the pinned HGNC set alone: for every term searched for a gene, is that
term a whole-word run inside the approved name, an alias name or a previous name of a different gene?
It names candidates; it does not say which meaning the literature carries, which needs the records.
"""
import csv, json, re
from collections import defaultdict
from pathlib import Path

HGNC = Path('data/raw/hgnc/hgnc_complete_set.txt')
ENDPOINTS = Path('runs/study_volume_38g/endpoint_list.csv')
OUTPUT = Path('/tmp/claude-0/s/913315976081/scratchpad/containment_1225/containment_candidates.json')

def tokens(text: str) -> list[str]:
    """Words as a phrase search sees them: letters and digits, case folded."""
    return re.findall(r'[a-z0-9]+', text.lower())

names_by_gene = {}
with HGNC.open(encoding='utf-8', newline='') as handle:
    for row in csv.DictReader(handle, delimiter='\t'):
        names = [row['name']] if row.get('name') else []
        for column in ('alias_name', 'prev_name'):
            raw = (row.get(column) or '').strip().strip('"')
            names += [part.strip().strip('"') for part in raw.split('|') if part.strip()]
        names_by_gene[row['symbol']] = names

# Index every HGNC name by the token runs it contains, so containment is a lookup and not 10^9 compares.
owners_of_run = defaultdict(set)
for symbol, names in names_by_gene.items():
    for name in names:
        word_list = tokens(name)
        for start in range(len(word_list)):
            for end in range(start + 1, len(word_list) + 1):
                owners_of_run[' '.join(word_list[start:end])].add(symbol)

endpoints = [row for row in csv.DictReader(ENDPOINTS.open(encoding='utf-8', newline=''))
             if row['endpoint_kind'] == 'gene']
held_back = {row['endpoint_id'] for row in endpoints if row['endpoint_id'] not in row['query_terms'].split('|')}
print(f"gene endpoints: {len(endpoints)}; held back by [P 21]: {len(held_back)};"
      f" never examined: {len(endpoints) - len(held_back)}")

candidates = []
for row in endpoints:
    if row['endpoint_id'] in held_back:
        continue
    for term in row['query_terms'].split('|'):
        run = ' '.join(tokens(term))
        if not run:
            continue
        others = sorted(owners_of_run.get(run, set()) - {row['endpoint_id']})
        if not others:
            continue
        # Only a strictly longer name of another gene can swallow the phrase; an exact duplicate name
        # is a different fault and is recorded apart.
        swallowing = {}
        for other in others:
            longer = [name for name in names_by_gene[other] if len(tokens(name)) > len(tokens(term))
                      and run in ' '.join(tokens(name))]
            if longer:
                swallowing[other] = longer[:3]
        candidates.append({'symbol': row['endpoint_id'], 'term': term,
                           'term_is_the_symbol': term == row['endpoint_id'],
                           'other_genes_sharing_the_run': others[:8],
                           'other_genes_with_a_longer_name': swallowing})

OUTPUT.write_text(json.dumps({'candidates': candidates}, indent=1))
swallowed = [c for c in candidates if c['other_genes_with_a_longer_name']]
print(f"terms that occur in another gene's name at all: {len(candidates)}")
print(f"  of them, inside a strictly longer name of another gene: {len(swallowed)}")
print(f"  distinct endpoints affected: {len({c['symbol'] for c in swallowed})}")
print(f"  of those, the term is the symbol itself: {sum(1 for c in swallowed if c['term_is_the_symbol'])}")
print()
for entry in swallowed[:12]:
    other, names = next(iter(entry['other_genes_with_a_longer_name'].items()))
    print(f"  {entry['symbol']:9s} \"{entry['term'][:44]}\" sits inside {other}'s \"{names[0][:52]}\"")
