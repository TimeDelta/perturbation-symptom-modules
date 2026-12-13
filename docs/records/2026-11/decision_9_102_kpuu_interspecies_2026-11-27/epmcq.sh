#!/bin/bash
# usage: epmcq.sh label 'url-encoded query' [pageSize]
D=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_passes_2026-11-27/kpuu_9_102
cd /home/user/perturbation-symptom-modules
PYTHONPATH=. python experiments/read_public_page.py --output-directory $D/pages "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=$2&resultType=lite&pageSize=${3:-40}&format=json" > $D/pages/_q_$1.log 2>&1
f=$(python3 -I -c "import json,sys;print(json.loads(open(sys.argv[1]).read().strip().splitlines()[-1])['saved_as'])" $D/pages/_q_$1.log)
python3 -I -c "
import json,sys
j=json.load(open(sys.argv[1]));print('HITS',j.get('hitCount'),sys.argv[1].split('/')[-1])
for r in j['resultList']['result']:
    print(r.get('pmid') or r.get('id'),'|',r.get('source'),'|',r.get('authorString','')[:40],'|',r.get('journalTitle'),r.get('pubYear'),'|',r.get('title','')[:150],'|',r.get('pmcid'))
" $f
