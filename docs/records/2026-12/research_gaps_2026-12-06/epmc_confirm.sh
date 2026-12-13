#!/bin/bash
# Europe PMC confirmation of bib fields: one request per PMID, 1 a second, backoff on transient answers (CLAUDE.md, API pacing rule).
cd /home/user/perturbation-symptom-modules
O=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_nosology/epmc
for p in "$@"; do
  for wait in 2 10 20; do
    out=$(timeout 60 python experiments/read_public_page.py --output-directory $O "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:${p}%20AND%20SRC:MED&resultType=core&format=json" 2>&1 | tail -1)
    if echo "$out" | grep -q '"read": true'; then echo "$p OK $(echo "$out" | grep -o '"saved_as": "[^"]*"')" >> $O/log.txt; break; else echo "$p FAIL $(echo "$out" | cut -c1-160)" >> $O/log.txt; sleep $wait; fi
  done
  sleep 1
done
echo DONE2 >> $O/log.txt
