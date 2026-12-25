"""Count every term the synonym repair added, on its own, at item 38(g)'s December ceiling.

One term at a time in the same query shape the endpoint search uses, so that each added term's
contribution to its endpoint's count can be read directly. 117 terms, one request a second with
backoff, measured 25 December 2026 at the ceiling 2026-12-20.
"""
import csv, json, sys, time, urllib.error
from datetime import date
from pathlib import Path

sys.path.insert(0, 'runs/study_volume_38g')
import fetch_endpoint_study_volume as fetcher

CEILING = date(2026, 12, 20)
OUTPUT = Path('/tmp/claude-0/s/913315976081/scratchpad/synonym_repair_1225/term_counts_2026-12-20.json')

terms = [(row['symbol'], row['term']) for row in csv.DictReader(
    open('/tmp/claude-0/s/913315976081/scratchpad/synonym_repair_1225/added_terms.tsv',
         encoding='utf-8', newline=''), delimiter='\t')]

counted = []
for position, (symbol, term) in enumerate(terms, start=1):
    query = fetcher.build_endpoint_query([term], CEILING)
    seconds_to_wait = 1.0
    count = None
    for attempt in range(6):
        try:
            count = int(fetcher.request_europe_pmc(query)['hitCount'])
            break
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as refusal:
            if attempt == 5:
                break
            seconds_to_wait *= 2
            print(f"    service answered {getattr(refusal, 'code', 'timeout')};"
                  f" waiting {seconds_to_wait:.0f}s", flush=True)
            time.sleep(seconds_to_wait)
    counted.append({'symbol': symbol, 'term': term, 'count_on_its_own': count})
    print(f"[{position}/{len(terms)}] {symbol:9s} {count if count is not None else 'UNREAD':>9} {term[:70]}",
          flush=True)
    OUTPUT.write_text(json.dumps({'ceiling': CEILING.isoformat(), 'measured_utc_date': '2026-12-25',
                                  'terms': counted}, indent=1))
    time.sleep(1.1)
print("written")
