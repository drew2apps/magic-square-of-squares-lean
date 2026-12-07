#!/bin/zsh
# Written by an AI model (g2), not read by a person. Mac-side runner (as g2_run.sh).
cd "${MSS_WORKSPACE:?set MSS_WORKSPACE (history/MOVED_IN_0.9.0.md)}/magma_open"   # the folder of the calculator client ask.py (0.9.0: was an absolute path on the owner's computer)
for f in "$@"; do
  python3 ask.py g2_raw.txt "$f" > "$f.out" 2>&1
  sleep 60
done
echo RUN-DONE
