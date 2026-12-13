#!/bin/bash
# usage: mgrep.sh PMCID [regex] [maxchars]
F=/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_mechanistic/ft
R=${2:-"remain[s]? (unclear|unknown|elusive|a challenge|challenging|open|difficult|limited|largely)|not yet|open (question|problem|challenge)|limitation|future (work|research|stud|direction)|lack(s|ing)? |has not been|have not been|rarely|unclear|major challenge|key challenge|to our knowledge|no (systematic|comprehensive|consensus)"}
grep -iE "$R" $F/$1.sent.txt | grep -v -iE "Springer Nature remains|competing interest|funder" | cut -c1-${3:-520}
