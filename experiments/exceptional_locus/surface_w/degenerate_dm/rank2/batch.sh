#!/bin/bash
# Written with Claude (an AI model). Tier D. Run run_fibre.py on each fibre in a separate process with a timeout.
# usage: batch.sh LOG2B SCALE PER_FIBRE_TIMEOUT OUTFILE fibres...
L=$1; SC=$2; TO=$3; OUT=$4; shift 4
for f in "$@"; do
  timeout $TO python3 -I run_fibre.py $L $SC cert $f 2>/dev/null | grep '^{' >> $OUT || echo "{\"tau\": [${f%,*}, ${f#*,}], \"error\": \"timeout_or_crash\"}" >> $OUT
done
