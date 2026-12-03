#!/bin/bash
# Reruns an original reading script (q4.py and so on) against a chosen JSON, by giving it a `common.py` that
# loads that JSON instead of the hard-coded path. Usage: relayer1_rerun_old_scripts.sh <json> <script> [args]
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
sed "s#J=json.load(open('[^']*'))#J=json.load(open('$1'))#" "$here/common.py" > "$tmp/common.py"
grep -q "$1" "$tmp/common.py"
script="$2"; shift 2
python "$here/$script" "$tmp" "$@"
rm -rf "$tmp"
