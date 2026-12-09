#!/bin/bash
# Europe PMC REST search by DOI, 1 request a second with backoff (CLAUDE.md API pacing rule); records saved by read_public_page.py
G=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps; O=$G/pages_mechanistic/epmc
cd /home/user/perturbation-symptom-modules
for d in "$@"; do
  grep -q "^$d OK" $O/log.txt 2>/dev/null && continue
  for wait in 2 10 20; do
    out=$(PYTHONPATH=. timeout 60 python experiments/read_public_page.py --output-directory $O "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%22${d}%22&resultType=core&format=json" 2>&1 | tail -1)
    if echo "$out" | grep -q '"read": true'; then echo "$d OK $(echo "$out" | grep -o '"saved_as": "[^"]*"')" >> $O/log.txt; break; else echo "$d FAIL $(echo "$out" | cut -c1-200)" >> $O/log.txt; sleep $wait; fi
  done
  sleep 1
done
