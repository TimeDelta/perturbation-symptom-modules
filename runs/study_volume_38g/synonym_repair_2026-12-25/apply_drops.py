"""Apply the Fable pass's drop list to item 38(g)'s synonym repair, re-query and splice.

The owner ruled on 25 December 2026 that terms naming a disease or phenotype are dropped ("Yes"),
and then that terms naming another gene or a generic activity or protein class are dropped on the
same footing ("Yes"). This rebuilds the extended endpoint list with only the terms the pass judged to
name the gene or its product, re-queries the symbols that still carry an added term, and splices the
result into a copy of the 20 December counts.

A symbol left with no added term reverts to its approved name alone, which is exactly the query the
20 December run used, so its row is restored from that file byte for byte rather than re-measured:
re-measuring would only add the index's drift to a row whose question has not changed.
"""
import csv, hashlib, io, json, subprocess, sys
from pathlib import Path

SCRATCH = Path('/tmp/claude-0/s/913315976081/scratchpad/synonym_repair_1225')
REPORT = Path('docs/records/2026-12/hgnc_synonym_terms_2026-12-25.md')
ENDPOINT_LIST = Path('runs/study_volume_38g/endpoint_list.csv')
KEPT_LIST = Path('runs/study_volume_38g/endpoint_list_2026-12-25.csv')
DECEMBER = Path('runs/study_volume_38g/endpoint_study_volume_2026-12-20.csv')
SPLICED = Path('runs/study_volume_38g/endpoint_study_volume_2026-12-25_synonyms.csv')

def drops_from_report() -> set[tuple[str, str]]:
    """Read the pass's own list, which it writes as SYMBOL<tab>TERM under a fixed heading."""
    lines = REPORT.read_text(encoding='utf-8').split('\n')
    start = next(index for index, line in enumerate(lines) if line.strip() == '## Terms to drop')
    dropped = set()
    for line in lines[start + 1:]:
        if line.startswith('## '):
            break
        if '\t' in line:
            symbol, term = line.split('\t', 1)
            dropped.add((symbol.strip(), term.strip()))
    return dropped

dropped = drops_from_report()
added_by_symbol = {entry['symbol']: entry['terms_added']
                   for entry in json.loads((SCRATCH / 'extension_summary.json').read_text())['extended']}
print(f"terms the pass drops: {len(dropped)} of 117")

endpoints = list(csv.DictReader(ENDPOINT_LIST.open(encoding='utf-8', newline='')))
fieldnames = list(endpoints[0].keys())
kept_count, emptied = {}, []
for row in endpoints:
    symbol = row['endpoint_id']
    if symbol not in added_by_symbol:
        continue
    kept = [term for term in added_by_symbol[symbol] if (symbol, term) not in dropped]
    kept_count[symbol] = kept
    if kept:
        row['query_terms'] = '|'.join(row['query_terms'].split('|') + kept)
    else:
        emptied.append(symbol)

with KEPT_LIST.open('w', encoding='utf-8', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(endpoints)
to_query = sorted(symbol for symbol, kept in kept_count.items() if kept)
print(f"symbols keeping an added term, to re-query: {len(to_query)}")
print(f"symbols left with no added term, restored from 20 December: {len(emptied)} {emptied}")

subset = SCRATCH / 'endpoints_kept.csv'
with subset.open('w', encoding='utf-8', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows([row for row in endpoints if row['endpoint_id'] in set(to_query)])

counts_path = SCRATCH / 'counts_kept_2026-12-20.csv'
if not counts_path.exists():
    print("querying...", flush=True)
    subprocess.run([sys.executable, '-I', 'runs/study_volume_38g/fetch_endpoint_study_volume.py',
                    '--endpoints', str(subset), '--output', str(counts_path),
                    '--last-publication-date', '2026-12-20',
                    '--seconds-between-requests', '1.0'], check=True)

december_bytes = DECEMBER.read_bytes()
december_lines = december_bytes.split(b'\r\n')
new_lines = counts_path.read_bytes().split(b'\r\n')
assert new_lines[0] == december_lines[0], 'headers differ'

def endpoint_id_of(line_bytes):
    return next(csv.reader(io.StringIO(line_bytes.decode('utf-8'))))[0] if line_bytes.strip() else None

replacement = {endpoint_id_of(line): line for line in new_lines[1:] if line.strip()}
spliced = [december_lines[0]] + [replacement.get(endpoint_id_of(line), line) for line in december_lines[1:]]
SPLICED.write_bytes(b'\r\n'.join(spliced))
sha = hashlib.sha256(SPLICED.read_bytes()).hexdigest()
print(f"rows replaced: {len(replacement)}")
print(f"spliced sha256: {sha}")

before = {row['endpoint_id']: int(row['counted_records'])
          for row in csv.DictReader(DECEMBER.open(encoding='utf-8', newline=''))}
after = {row['endpoint_id']: int(row['counted_records'])
         for row in csv.DictReader(SPLICED.open(encoding='utf-8', newline=''))}
changed = [(key, before[key], after[key]) for key in sorted(after) if after[key] != before[key]]
print(f"rows differing from 20 December: {len(changed)}")
(SCRATCH / 'after_drops.json').write_text(json.dumps(
    {'dropped_terms': sorted(f"{s}\t{t}" for s, t in dropped), 'kept_terms': kept_count,
     'emptied': emptied, 'spliced_sha256': sha,
     'changed': [{'symbol': s, 'before': b, 'after': a} for s, b, a in changed]}, indent=1))
for symbol, old, now in changed:
    print(f"  {symbol:9s} {old:9d} -> {now:9d}  {'x%.1f' % (now/old) if old else 'from 0'}")
