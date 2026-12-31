#!/bin/sh
# Lean checks every proof, then reads every possible fall of every question. The Python and JavaScript twins must print the same 9,600 lines.
set -e
cd "$(dirname "$0")"; T=$(mktemp -d)
python3 build_lean.py > /dev/null && git diff --exit-code ../lean
cd ../lean; export LEAN_PATH=.
for f in Hakata Falls Questions; do lean -o $f.olean $f.lean; done
lean Axioms.lean | tee "$T/axioms"
if grep -E "sorryAx|ofReduceBool|trustCompiler" "$T/axioms"; then echo "A proof has a gap."; exit 1; fi
[ "$(grep -c "Hakata\." "$T/axioms")" = "$(grep -c "^#print" Axioms.lean)" ]
lean --run Reading.lean table > "$T/lean"
cd ../code; python3 read.py table > "$T/python"; node read.js table > "$T/js"
cmp "$T/lean" "$T/python"; cmp "$T/lean" "$T/js"; [ "$(wc -l < "$T/lean")" -eq 9600 ]
echo "Lean, Python and JavaScript give the same reading in all $(wc -l < "$T/lean") cases."
