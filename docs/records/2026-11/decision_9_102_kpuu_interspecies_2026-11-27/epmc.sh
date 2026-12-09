#!/bin/bash
# usage: epmc.sh PMID...  : fetch Europe PMC core record per PMID with the repository reader, 1 request a second
D=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/kpuu_9_102
cd /home/user/perturbation-symptom-modules
for p in "$@"; do
  PYTHONPATH=. python experiments/read_public_page.py --output-directory $D/pages "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:$p%20AND%20src:med&resultType=core&format=json" > $D/pages/_last_$p.log 2>&1
  tail -3 $D/pages/_last_$p.log
  sleep 1
done
