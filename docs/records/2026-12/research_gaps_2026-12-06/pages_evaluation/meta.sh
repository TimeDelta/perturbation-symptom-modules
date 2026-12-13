#!/bin/bash
# usage: meta.sh list|abs <pmid...>   reads all saved pubmed_meta_batch*.json
D=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_evaluation
if [ "$1" = list ]; then jq -r '.articles[]|"\(.identifiers.pmid) | \(.publication_date.year) | \(.journal.title? // .journal|tostring|.[0:40]) | \(.title|.[0:170]) | \(.identifiers.pmc // "-")"' $D/pubmed_meta_batch${2:-*}.json
else shift; for p in "$@"; do jq -r --arg p $p '.articles[]|select(.identifiers.pmid==$p)|"=== \($p) | \(.title) | \(.journal.title? // .journal|tostring) \(.publication_date.year) | doi:\(.doi) pmc:\(.identifiers.pmc // "-") | \(.article_types|tostring)\n\(.abstract|tostring)\n"' $D/pubmed_meta_batch*.json | head -c 4000; done; fi
