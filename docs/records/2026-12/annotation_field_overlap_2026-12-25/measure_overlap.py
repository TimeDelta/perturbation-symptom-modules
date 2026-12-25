"""Does Europe PMC's gene annotation find records the title-and-abstract name search misses,
or the same ones?

For each sampled gene endpoint this asks for three counts at item 38(g)'s 24 December ceiling:
  names_only        the 20 December query form: the endpoint's names inside TITLE_ABS
  annotation_only   GENE_PROTEIN for the approved symbol, alone
  union             the 24 December query form, which ORs the two
The three give the overlap exactly: overlap = names_only + annotation_only - union, because the
service counts a record matching both sides of an OR once. Measured 25 December 2026, a separate
measurement from the registered run, whose committed counts this does not touch.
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


def query_for_named_group(named_group: str) -> str:
    """The same query the pinned fetcher builds, with the OR group supplied directly, so that
    an annotation-only group can be asked for. Checked against the fetcher below."""
    return (
        f"({named_group})"
        f' AND (SRC:"MED" OR SRC:"PPR")'
        f' AND PUB_TYPE:"Journal Article"'
        f" AND (FIRST_PDATE:[1946-01-01 TO {CEILING.isoformat()}])"
    )


def counted_records_for(query: str) -> int:
    """One request, retrying a busy or failed service as the registered backoff does."""
    seconds_to_wait = SECONDS_BETWEEN_REQUESTS
    for attempt in range(6):
        try:
            return int(pinned_fetcher.request_europe_pmc(query)['hitCount'])
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as refusal:
            status = getattr(refusal, 'code', 'timeout')
            if attempt == 5:
                raise
            seconds_to_wait *= 2
            print(f"    service answered {status}; waiting {seconds_to_wait:.0f}s", flush=True)
            time.sleep(seconds_to_wait)
    raise AssertionError("unreachable")


committed_counts = {row['endpoint_id']: row for row in csv.DictReader(
    open(PINNED_FETCHER_DIRECTORY / 'endpoint_study_volume_2026-12-24.csv', newline='', encoding='utf-8'))
    if row['endpoint_kind'] == 'gene'}

def title_abs_terms(query: str) -> list[str]:
    return re.findall(r'TITLE_ABS:"([^"]+)"', query)

symbol_searched, symbol_held_back = [], []
for endpoint_id, row in committed_counts.items():
    group = symbol_searched if endpoint_id in title_abs_terms(row['query_sent']) else symbol_held_back
    group.append(endpoint_id)

def sample_by_percentile(endpoint_ids: list[str], how_many: int) -> list[str]:
    """A spread over the committed counts, taken at fixed positions so nothing is picked by eye."""
    ordered = sorted(endpoint_ids, key=lambda key: int(committed_counts[key]['counted_records']))
    positions = [round(index * (len(ordered) - 1) / (how_many - 1)) for index in range(how_many)]
    return [ordered[position] for position in dict.fromkeys(positions)]

sample = ([(endpoint_id, 'symbol searched') for endpoint_id in sample_by_percentile(symbol_searched, 6)]
          + [(endpoint_id, 'held back by [P 21]') for endpoint_id in sample_by_percentile(symbol_held_back, 4)])

measurements = []
for endpoint_id, group in sample:
    committed_query = committed_counts[endpoint_id]['query_sent']
    names = title_abs_terms(committed_query)
    names_group = " OR ".join(f'TITLE_ABS:"{name}"' for name in names)
    annotation_group = f'GENE_PROTEIN:"{endpoint_id}"'
    union_query = query_for_named_group(f"{names_group} OR {annotation_group}")
    assert union_query == committed_query, (union_query, committed_query)

    names_only = counted_records_for(query_for_named_group(names_group))
    time.sleep(SECONDS_BETWEEN_REQUESTS)
    annotation_only = counted_records_for(query_for_named_group(annotation_group))
    time.sleep(SECONDS_BETWEEN_REQUESTS)
    union = counted_records_for(union_query)
    time.sleep(SECONDS_BETWEEN_REQUESTS)

    overlap = names_only + annotation_only - union
    measurements.append({
        'endpoint_id': endpoint_id, 'group': group, 'names_only': names_only,
        'annotation_only': annotation_only, 'union': union, 'overlap': overlap,
        'committed_count': int(committed_counts[endpoint_id]['counted_records']),
        'share_of_names_only_also_annotated': None if not names_only else overlap / names_only,
        'share_of_union_found_only_by_annotation': None if not union else (union - names_only) / union,
    })
    print(f"  {endpoint_id:8s} ({group:19s}) names {names_only:7d}  annotation {annotation_only:7d}"
          f"  union {union:7d}  overlap {overlap:7d}", flush=True)

Path('/tmp/claude-0/s/913315976081/scratchpad/annotation_overlap_1225/overlap_2026-12-25.json').write_text(
    json.dumps({'measured_utc_date': '2026-12-25', 'ceiling': CEILING.isoformat(),
                'measurements': measurements}, indent=1))
print("\nwritten")
