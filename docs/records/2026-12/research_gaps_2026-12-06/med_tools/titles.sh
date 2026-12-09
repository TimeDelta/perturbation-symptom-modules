#!/bin/bash
# usage: titles.sh [n]  -> list titles of nth most recent metadata result (default 1)
cd /root/.claude/projects/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/tool-results/
f=$(ls -t mcp-PubMed-get_article_metadata-*.txt | sed -n "${1:-1}p")
jq -r '.articles[] | "\(.identifiers.pmid) | \(.identifiers.pmc // "-") | \(.publication_date.year // .publication_date) | \(.journal.iso_abbreviation // .journal.title // .journal) | \(.title)"' $f
