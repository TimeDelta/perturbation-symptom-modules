#!/bin/bash
# Europe PMC REST full text (open-access subset) for PMC ids, saved to disk; one request a second with backoff (CLAUDE.md, provider API rule)
P=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_evaluation
O=$P/epmc_ft; cd /home/user/perturbation-symptom-modules
for p in "$@"; do
  for wait in 2 10 20; do
    out=$(PYTHONPATH=. timeout 90 python experiments/read_public_page.py --output-directory $O "https://www.ebi.ac.uk/europepmc/webservices/rest/$p/fullTextXML" 2>&1 | tail -1)
    if echo "$out" | grep -q '"read": true'; then echo "$p OK $(echo "$out" | grep -o '"saved_as": "[^"]*"')" >> $O/log.txt; break; else echo "$p FAIL $(echo "$out" | cut -c1-300)" >> $O/log.txt; sleep $wait; fi
  done
  sleep 1
done
