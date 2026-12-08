#!/bin/bash
# Written with Claude (an AI model). push4_twist census driver: fake 2-Selmer sets of W_k fibres, r <= R.
# Release 0.9.2 (R092): runs the twist census of twist_sel.py for four k up to a given r (hours). Supports the LEDGER
# row "The corner law, the twisted surfaces W_k and Lemma P" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
cd .
R=$1
for k in 5233 2753 3761 12377; do
  timeout 3000 python3 -I twist_sel.py $k 1 $R 200 census_k${k}_r${R}.jsonl > census_k${k}_r${R}.log 2>&1
done
