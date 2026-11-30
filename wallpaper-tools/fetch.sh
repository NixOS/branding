#!/usr/bin/env bash
set -euo pipefail
dir="$(dirname "$0")/src"
mkdir -p "$dir"
curl -sSfLo "$dir/simple-dark-gray.svg" "https://raw.githubusercontent.com/louwers/branding/b74b2f86ed3a1c23672ed418089c99a27798ac17/wallpapers/simple-dark-gray.svg"
wc -c "$dir/simple-dark-gray.svg"
