#!/bin/bash
# Written by an AI model (h1), not read by a person.  One special line per process, 300 s each.
cd "$(dirname "$0")"
echo "Written by an AI model (h1), not read by a person." > p5_singular.txt
for nm in 'cell (0, 0)' 'alpha=0' 'beta=0' 'alpha=beta' 'alpha=-beta' 'cell (1, 1)' 'cell (-1, -1)' 'cell (1, -1)' 'cell (-1, 1)' 'cell (1, 0)' 'cell (-1, 0)' 'cell (0, 1)' 'cell (0, -1)' 'control E+2alpha+5beta' 'control E+2alpha+7beta'; do
  ( ulimit -v 2500000; timeout 300 nice -n 5 sage-python p5_singular.py "$nm" >> p5_singular.txt 2>&1 ) || echo "$nm: TIMEOUT or error (300 s)" >> p5_singular.txt
done
