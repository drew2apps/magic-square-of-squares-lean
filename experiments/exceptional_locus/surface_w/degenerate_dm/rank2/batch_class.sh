#!/bin/bash
# Written with Claude (an AI model). Tier D. run_class.py per class with a timeout. usage: LOG2B SCALE TO OUT classes...
# Release 0.9.2 (R092): runs run_class.py on the 147 survivor classes. Supports the LEDGER row "Searches and censuses
# of W" (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this
# folder.
L=$1; SC=$2; TO=$3; OUT=$4; shift 4
for c in "$@"; do
  timeout $TO python3 -I run_class.py $L $SC $c 2>/dev/null | grep '^{' >> $OUT || echo "{\"class\": \"$c\", \"error\": \"timeout_or_crash\"}" >> $OUT
done
