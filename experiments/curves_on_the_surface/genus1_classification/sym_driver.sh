#!/bin/bash
# Written by an AI model (g1e), not read by a person.
# Checkpointed driver for symbolic_check.py: one point per process, one log per point; restart = run again.
cd /home/claude/conductor/g1e
PY=/home/claude/conductor/flintenv/bin/python3
ulimit -v 5000000
for j in 0 1 2; do
  for pt in x=0 x=1 x=-1 y=0 y=1 y=-1 x+y=0 x+y=2 x+y=-2 alpha=0 alpha=beta alpha=-beta inf; do
    f="sym/sym_M${j}_${pt}.log"
    if [ -f "$f" ] && grep -q "generic support" "$f"; then continue; fi
    if [ "$j" = "0" ] && grep -q "^  $pt " symbolic_check_0_part1.log symbolic_check_0_part2.log 2>/dev/null; then continue; fi
    nice -n 10 timeout 7200 $PY symbolic_check.py $j "$pt" > "$f.tmp" 2>&1 && mv "$f.tmp" "$f"
  done
done
