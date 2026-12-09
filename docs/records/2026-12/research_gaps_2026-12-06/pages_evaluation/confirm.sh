#!/bin/bash
# Confirmation of bibliographic fields: Europe PMC REST search per PMID (1 request a second, backoff), then Crossref and OpenAlex per DOI for works PubMed does not hold. Reads go through experiments/read_public_page.py.
P=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_evaluation
cd /home/user/perturbation-symptom-modules
get(){ # name url outdir
  for wait in 2 10 20; do
    out=$(PYTHONPATH=. timeout 60 python experiments/read_public_page.py --output-directory $3 "$2" 2>&1 | tail -1)
    if echo "$out" | grep -q '"read": true'; then echo "$1 OK $(echo "$out" | grep -o '"saved_as": "[^"]*"')" >> $3/log.txt; return; else echo "$1 FAIL $(echo "$out" | cut -c1-260)" >> $3/log.txt; sleep $wait; fi
  done; }
for d in $DOIS; do
  get "crossref:$d" "https://api.crossref.org/works/$d" $P/xref; sleep 1
  get "openalex:$d" "https://api.openalex.org/works/https://doi.org/$d" $P/xref; sleep 1
done
for p in $PMIDS; do get $p "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:${p}%20AND%20SRC:MED&resultType=core&format=json" $P/epmc; sleep 1; done
echo CONFIRMDONE >> $P/epmc/log.txt
