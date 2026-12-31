#!/bin/sh
# Run once, last thing before publishing. Writes the fingerprints of every file that must not change.
cd "$(dirname "$0")" && sha256sum ../RULES.md ../pool/pool.csv ../pool/pool.json ../pool/history_monthly.txt bands.py build_pool.py pick.py throw.py rivals.py read.py score.py prompt.md ../locked/ai_forecast.json > ../locked/SHA256SUMS && sha256sum -c ../locked/SHA256SUMS | grep -vc OK
