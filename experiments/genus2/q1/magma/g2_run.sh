#!/bin/zsh
# Written by an AI model (g2), not read by a person. Mac-side runner: one Magma calculator request per file, in order,
# 60 s pause after each (inside the conductor's lease, held by agent g2 for the whole run).
cd /Users/drew/rh-replay/mss/magma_open
for f in "$@"; do
  python3 ask.py g2_raw.txt "$f" > "$f.out" 2>&1
  sleep 60
done
echo RUN-DONE
