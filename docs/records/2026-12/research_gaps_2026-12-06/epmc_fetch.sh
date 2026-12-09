#!/bin/bash
# Europe PMC REST confirmation of PubMed fields; paced, backs off on transient answers (CLAUDE.md, provider API rule)
D=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps
O=$D/pages_genetic/epmc; mkdir -p $O; cd /home/user/perturbation-symptom-modules
for p in "$@"; do
  [ -s $O/$p.log ] && grep -q '"read": true' $O/$p.log && continue
  for wait in 2 5 10 10 10; do
    PYTHONPATH=. python experiments/read_public_page.py --output-directory $O "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:$p%20AND%20SRC:MED&format=json&resultType=core" > $O/$p.log 2>&1
    grep -q '"read": true' $O/$p.log && break
    sleep $wait
  done
  sleep 1.5
done
echo done
