#!/usr/bin/env bash
# Render each SVG with the librsvg Noctalia links, then dump raw RGB for analysis.
set -uo pipefail
cd "$(dirname "$0")" || exit
rsvg=/nix/store/hbr878lpbvawd9f1gy5jbz6la1rnlhr1-librsvg-2.63.0/bin/rsvg-convert
mkdir -p out
for svg in "$@"; do
  name=$(basename "$svg" .svg)
  if "$rsvg" "$svg" -o "out/$name.png" 2>"out/$name.err"; then
    magick "out/$name.png" -alpha off -depth 8 "rgb:out/$name.rgb"
    echo "$name: ok $(magick identify -format '%wx%h' "out/$name.png")"
  else
    echo "$name: FAILED: $(cat "out/$name.err")"
  fi
done
