#!/bin/bash
# usage: ft.sh <tool-result file> ; writes pages_evaluation/<PMCID>.txt (full text via PubMed connector) and prints path + sha256
D=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_evaluation
for f in "$@"; do id=$(jq -r '.articles[0].identifiers.pmcid' "$f"); { jq -r '.articles[0]|"SOURCE: PubMed connector full-text tool, read 6 December 2026\nPMCID: \(.identifiers.pmcid) PMID: \(.identifiers.pmid) DOI: \(.doi)\nTITLE: \(.title)\n\nABSTRACT\n\(.abstract)\n\nFULL TEXT\n\(.full_text)"' "$f"; } | fold -s -w 200 > $D/$id.txt; echo "$id $(wc -c < $D/$id.txt) bytes sha256 $(sha256sum $D/$id.txt | cut -c1-16)"; done
