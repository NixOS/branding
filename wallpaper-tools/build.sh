#!/usr/bin/env bash
# Generate, optimise and tidy one wallpaper. Args: <out.svg> <width> <height> [crop]
# Needs python3 and svgo on PATH.
set -euo pipefail
here="$(dirname "$0")"
out="$1"
raw="$here/raw-$(basename "$out")"
python3 -I "$here/make.py" "$raw" '#4c566a' '#2e3440' "$2" "$3" "${4:-}"
PATH_PRECISION=1 svgo --quiet --config "$here/svgo.config.mjs" -i "$raw" -o "$out"
# svgo trims comment text; put the comment's opening and closing back on lines of their own.
python3 -I -c '
import sys
p = sys.argv[1]
s = open(p).read()
assert s.count("<!--") == 1 and s.count("-->") == 1
s = s.replace("\n<!--", "\n  <!--\n    ").replace("-->", "\n  -->")
open(p, "w").write(s)
' "$out"
