#!/bin/bash
# fix round 1: reads the Crossref record of each DOI with read_public_page.py (robots read first), retrying transient answers
cd /home/user/perturbation-symptom-modules/.claude/worktrees/land-partD-1208
O=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/after_run/fable_answers_1208/C_fix1_pages/crossref
while read pmid doi; do
  for try in 1 2 3 4; do
    out=$(timeout 60 env PYTHONPATH=. python experiments/read_public_page.py --output-directory $O "https://api.crossref.org/works/$doi" 2>&1)
    if echo "$out" | grep -q '"read": true'; then
      f=$(echo "$out" | grep -o '"saved_as": "[^"]*"' | cut -d'"' -f4)
      lic=$(python3 -I -c "import json,sys; m=json.load(open(sys.argv[1]))['message']; print(json.dumps([(l.get('URL'),l.get('content-version'),l.get('start',{}).get('date-parts')) for l in m.get('license',[])]), '| publisher:', m.get('publisher'))" "$f")
      echo "$pmid $doi READ $(basename $f) licence: $lic"; break
    else
      echo "$pmid $doi try $try: $(echo "$out" | grep -o '"reason": "[^"]\{0,90\}' | head -1) $(echo "$out" | grep -o '"status_code": [0-9]*')"; sleep 8
    fi
  done
  sleep 1
done <<'L'
8388268 10.1016/S0006-3495(93)81489-9
2174042 10.1016/s0021-9258(17)45404-4
16192278 10.1074/jbc.M506181200
8392539 10.1523/JNEUROSCI.13-07-03051.1993
8899638 10.1152/jn.1996.76.4.2691
31623868 10.1016/j.tins.2019.09.003
27212239 10.1016/j.cell.2016.04.051
24194475 10.1002/ajmg.a.36248
31102500 10.1002/ajmg.a.61168
27697925 10.1083/jcb.201601004
5461272 10.1126/science.167.3926.1749
6644300 10.1111/j.1471-4159.1983.tb00866.x
5061251 10.1126/science.175.4027.1269
3733473 10.1007/BF00508655
8891913 10.1016/0378-4347(96)00106-5
17045662 10.1016/j.bbamcr.2006.08.044
15016471 10.1016/j.neuint.2003.12.002
31944156 10.1080/10408444.2019.1692191
18565999 10.1113/jphysiol.2008.154468
18365245 10.1007/s00424-008-0489-2
21264516 10.1007/s10545-010-9268-2
10794676 10.1152/ajpcell.2000.278.5.C1019
10992006 10.1016/s0022-3565(24)38914-1
1117994 10.1038/254109a0
19793975 10.1523/JNEUROSCI.2014-09.2009
31692262 10.1111/febs.15123
30761734 10.1111/jipb.12790
9642673 10.1007/BF02815182
L
