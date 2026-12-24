#!/bin/sh
# Run every test file (t<number>.js, so the sweep tools in this folder are left out), one at a time, and print a line each with how long it took. A file passes when it prints no
# line beginning FAIL and its last line says so: the newer files end "all passed", the older ones "fails 0 ...".
cd "$(dirname "$0")" || exit 1
pass=0; fail=0
for t in t[0-9]*.js; do
  start=$(date +%s)
  out=$(node "$t" 2>&1)
  took=$(( $(date +%s) - start ))
  last=$(printf '%s\n' "$out" | tail -1)
  bad=$(printf '%s\n' "$out" | grep -c '^FAIL')
  if [ "$bad" -eq 0 ] && { [ "$last" = "all passed" ] || printf '%s' "$last" | grep -q 'fails 0'; }; then
    printf 'ok   %-9s %3ds  %s\n' "$t" "$took" "$last"; pass=$((pass+1))
  else
    printf 'FAIL %-9s %3ds  %s\n' "$t" "$took" "$last"; printf '%s\n' "$out" | grep '^FAIL' | head -4; fail=$((fail+1))
  fi
done
if [ "$fail" -eq 0 ]; then echo "all $pass passed"; else echo "$fail of $((pass+fail)) failed"; fi
