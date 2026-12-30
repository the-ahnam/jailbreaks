#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -B build.py
python3 -B lineage.py | diff -u lineage.tsv -
python3 -B check.py
node check.js
