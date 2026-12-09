#!/bin/bash
# Europe PMC full-text XML by PMCID via read_public_page.py, 1 request a second with backoff; then plain text by sentence beside it
G=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps; F=$G/pages_mechanistic/ft
cd /home/user/perturbation-symptom-modules
for p in "$@"; do
  [ -s $F/$p.sent.txt ] && continue
  for wait in 2 10 20; do
    out=$(PYTHONPATH=. timeout 90 python experiments/read_public_page.py --output-directory $F "https://www.ebi.ac.uk/europepmc/webservices/rest/$p/fullTextXML" 2>&1 | tail -1)
    if echo "$out" | grep -q '"read": true'; then s=$(echo "$out" | grep -o '"saved_as": "[^"]*"' | cut -d'"' -f4); echo "$p OK $s" >> $F/log.txt; python3 -I $G/mech_xml2sent.py "$s" > $F/$p.sent.txt; break; else echo "$p FAIL $(echo "$out" | cut -c1-200)" >> $F/log.txt; sleep $wait; fi
  done
  sleep 1
done
