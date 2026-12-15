#!/usr/bin/env bash
set -euo pipefail
H=/tmp/SERIES_BOOK_VI
date -u --iso-8601=seconds
cd "$H/IL34"
for stem in replay module_check boundary_check reset_check
do
 python "$stem.py" | diff -u "$stem.out" -
 sha256sum "$stem.py" "$stem.out"
done
cd "$H/univ34"
python verify.py |diff -u verify.out -
sha256sum verify.py verify.out
date -u --iso-8601=seconds
echo PASS
