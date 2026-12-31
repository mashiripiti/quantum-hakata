#!/bin/sh
# Run once, last thing before publishing. Writes the fingerprints of every file that must not change.
cd "$(dirname "$0")" && sha256sum ../RULES.md ../pool/pool.csv ../pool/pool.json ../pool/history_monthly.txt ../pool/falls.csv ../pool/hakata.dmn ../lean/Hakata.lean ../lean/Falls.lean ../lean/Questions.lean ../lean/Reading.lean ../lean/Axioms.lean ../lean/lean-toolchain bands.py build_pool.py pick.py throw.py read.py score.py > ../locked/SHA256SUMS && sha256sum -c ../locked/SHA256SUMS | grep -vc OK
