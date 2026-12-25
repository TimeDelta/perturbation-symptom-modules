"""Count how often each possibly-misleading longer phrase appears, to size the containment fault.

A containment only costs an endpoint records where the longer phrase is itself written in titles and
abstracts. This counts each such phrase alone, in item 38(g)'s query shape at the December ceiling,
and sets it beside the endpoint's own count from the 20 December file.
"""
import csv, json, sys, time, urllib.error
from datetime import date
from pathlib import Path

sys.path.insert(0, 'runs/study_volume_38g')
import fetch_endpoint_study_volume as fetcher

SCRATCH = Path('runs/study_volume_38g/containment_check_2026-12-25')
CEILING = date(2026, 12, 20)
OUTPUT = SCRATCH / 'swallowing_counts.json'

endpoint_count = {row['endpoint_id']: int(row['counted_records']) for row in csv.DictReader(
    open('runs/study_volume_38g/endpoint_study_volume_2026-12-20.csv', encoding='utf-8', newline=''))}

kept = json.loads((SCRATCH / 'filtered.json').read_text())['kept']
jobs = []
for entry in kept:
    for other, names in entry['misleading_names'].items():
        jobs.append({'symbol': entry['symbol'], 'term': entry['term'],
                     'other_gene': other, 'other_name': names[0]})

measured = []
if OUTPUT.exists():
    measured = json.loads(OUTPUT.read_text())['measured']
    print(f'resuming from {len(measured)} phrases already counted', flush=True)
already_counted = {(entry['symbol'], entry['other_name']) for entry in measured}
for position, job in enumerate(jobs, start=1):
    if (job['symbol'], job['other_name']) in already_counted:
        continue
    query = fetcher.build_endpoint_query([job['other_name']], CEILING)
    seconds_to_wait, count = 1.0, None
    for attempt in range(6):
        try:
            count = int(fetcher.request_europe_pmc(query)['hitCount']); break
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError):
            if attempt == 5: break
            seconds_to_wait *= 2
            time.sleep(seconds_to_wait)
    own = endpoint_count.get(job['symbol'], 0)
    measured.append({**job, 'other_name_count': count, 'endpoint_count_20_december': own,
                     'share_of_the_endpoint': None if not own or count is None else count / own})
    if position % 25 == 0 or count and count > 200:
        print(f"[{position}/{len(jobs)}] {job['symbol']:9s} {str(count):>7} for \"{job['other_name'][:50]}\"",
              flush=True)
    OUTPUT.write_text(json.dumps({'ceiling': CEILING.isoformat(), 'measured': measured}, indent=1))
    time.sleep(1.1)
OUTPUT.with_name("DONE_containment_2026-12-25").write_text(
    f"phrases={len(measured)}\nceiling={CEILING.isoformat()}\n")
print("written")
