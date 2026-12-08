#!/bin/bash
# Written with Claude (an AI model). Tier D. run_class.py per class with a timeout. usage: LOG2B SCALE TO OUT classes...
L=$1; SC=$2; TO=$3; OUT=$4; shift 4
for c in "$@"; do
  timeout $TO python3 -I run_class.py $L $SC $c 2>/dev/null | grep '^{' >> $OUT || echo "{\"class\": \"$c\", \"error\": \"timeout_or_crash\"}" >> $OUT
done
