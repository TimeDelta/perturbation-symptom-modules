"""Collect what Europe PMC's gene annotation field returns for each symbol item 38(g)'s
`[P 21]` holds back from the title-and-abstract search, so that a pass on Fable can judge
whether those records are about the gene.

`[P 21]` searches a gene whose symbol is an ordinary English word, or one or two characters
long, by its approved name alone, on a list written by rule before the run. Amendment item 56
of 25 December 2026 puts that same symbol back into the query through `GENE_PROTEIN`, which
the overlap measurement beside this script found returns records sharing almost nothing with
the name search for ANG (two records of 1,597) while sharing 96 per cent of them for CDK5RAP2.
This collects, per symbol, the two counts and the earliest ten records of the annotation side,
and makes no judgement about them: that is the appraisal the record names.

Ten symbols the search does use are collected the same way, as controls.
Run from the repository root. Europe PMC is asked at one request a second, doubling after a
refusal, as item 38(g) registers.
"""
import csv, json, re, sys, time, urllib.error
from datetime import date
from pathlib import Path

PINNED_FETCHER_DIRECTORY = Path('/home/user/perturbation-symptom-modules/runs/worktrees/'
                                'study_volume_2026-12-24/runs/study_volume_38g')
sys.path.insert(0, str(PINNED_FETCHER_DIRECTORY))
import fetch_endpoint_study_volume as pinned_fetcher

CEILING = date(2026, 12, 24)
SECONDS_BETWEEN_REQUESTS = 1.0
RECORDS_PER_SYMBOL = 10
OUTPUT_PATH = Path('docs/records/2026-12/annotation_field_overlap_2026-12-25/annotation_hits_2026-12-25.json')


def query_for_named_group(named_group: str) -> str:
    return (f"({named_group})"
            f' AND (SRC:"MED" OR SRC:"PPR")'
            f' AND PUB_TYPE:"Journal Article"'
            f" AND (FIRST_PDATE:[1946-01-01 TO {CEILING.isoformat()}])")


def ask_europe_pmc(query: str, page_size: int = 1) -> dict:
    seconds_to_wait = SECONDS_BETWEEN_REQUESTS
    for attempt in range(6):
        try:
            answer = pinned_fetcher.request_europe_pmc(query, page_size=page_size)
            time.sleep(SECONDS_BETWEEN_REQUESTS)
            return answer
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as refusal:
            if attempt == 5:
                raise
            seconds_to_wait *= 2
            print(f"    service answered {getattr(refusal, 'code', 'timeout')};"
                  f" waiting {seconds_to_wait:.0f}s", flush=True)
            time.sleep(seconds_to_wait)
    raise AssertionError("unreachable")


committed = {row['endpoint_id']: row for row in csv.DictReader(
    open(PINNED_FETCHER_DIRECTORY / 'endpoint_study_volume_2026-12-24.csv', newline='', encoding='utf-8'))
    if row['endpoint_kind'] == 'gene'}

def title_abs_terms(query: str) -> list[str]:
    return re.findall(r'TITLE_ABS:"([^"]+)"', query)

held_back = [key for key, row in committed.items() if key not in title_abs_terms(row['query_sent'])]
searched = [key for key, row in committed.items() if key in title_abs_terms(row['query_sent'])]
ordered_searched = sorted(searched, key=lambda key: int(committed[key]['counted_records']))
controls = [ordered_searched[round(index * (len(ordered_searched) - 1) / 9)] for index in range(10)]

collected = []
for position, symbol in enumerate(held_back + controls, start=1):
    group = 'held back by [P 21]' if symbol in held_back else 'symbol searched (control)'
    names = title_abs_terms(committed[symbol]['query_sent'])
    names_only = int(ask_europe_pmc(query_for_named_group(
        " OR ".join(f'TITLE_ABS:"{name}"' for name in names)))['hitCount'])
    annotation_answer = ask_europe_pmc(query_for_named_group(f'GENE_PROTEIN:"{symbol}"'),
                                       page_size=RECORDS_PER_SYMBOL)
    records = [{'id': result.get('id'), 'source': result.get('source'), 'pmid': result.get('pmid'),
                'doi': result.get('doi'), 'title': result.get('title'),
                'journal': result.get('journalTitle'), 'year': result.get('pubYear')}
               for result in annotation_answer['resultList']['result']]
    collected.append({
        'symbol': symbol, 'group': group, 'approved_names_searched': names,
        'names_only_count': names_only,
        'annotation_only_count': int(annotation_answer['hitCount']),
        'committed_union_count': int(committed[symbol]['counted_records']),
        'earliest_annotation_records': records,
    })
    print(f"[{position}/{len(held_back) + len(controls)}] {symbol:9s} {group:26s}"
          f" names {names_only:8d}  annotation {collected[-1]['annotation_only_count']:8d}", flush=True)
    OUTPUT_PATH.write_text(json.dumps(
        {'collected_utc_date': '2026-12-25', 'ceiling': CEILING.isoformat(),
         'records_per_symbol': RECORDS_PER_SYMBOL, 'symbols': collected}, indent=1))

print(f"\nwritten to {OUTPUT_PATH}: {len(collected)} symbols")
