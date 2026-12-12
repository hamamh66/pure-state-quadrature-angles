#!/bin/sh
set -eu
cd "$(dirname "$0")/Supplementary"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${CXX:-c++}" -std=c++17 -O3 verify.cpp -o "$tmp/verify"
python3 audit.py "$tmp/verify"
cd design
python3 checks.py
python3 phase_check.py
python3 summarize.py
python3 capcheck.py
