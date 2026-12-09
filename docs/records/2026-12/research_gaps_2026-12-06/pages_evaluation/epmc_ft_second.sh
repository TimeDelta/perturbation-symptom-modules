#!/bin/bash
# waits for the first full-text job to write its converter (its last step), then fetches a second list; keeps one request at a time to the host
P=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_evaluation
until [ -f $P/xml2txt.py ]; do sleep 5; done
$P/epmc_ft.sh "$@"; python3 $P/x2t.py; echo ALLDONE
