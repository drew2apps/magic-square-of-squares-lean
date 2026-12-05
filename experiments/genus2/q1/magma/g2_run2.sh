#!/bin/zsh
# Written by an AI model (g2), not read by a person. Mac-side runner (as g2_run.sh).
cd /Users/drew/rh-replay/mss/magma_open
for f in "$@"; do
  python3 ask.py g2_raw.txt "$f" > "$f.out" 2>&1
  sleep 60
done
echo RUN-DONE
