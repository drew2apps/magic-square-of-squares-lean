#!/bin/bash
# Written by an AI model (ms), not read by a person. Runs atoms.py on the 18 rows of MS.md 12.1.
cd "$(dirname "$0")"   # 0.9.0: was the session's absolute path of item16/
for r in "11165 7548" "12201 7360" "12204 9853" "13348 3795" "13899 1180" "12703 2767" "11792 3255" "13000 12921" "12833 7177" "11423 713" "12255 3808" "13041 9680" "12600 6031" "13111 2369" "12959 2287" "11220 9499" "13063 9247" "11039 5400"; do
  nice -n 10 python3 atoms.py $r 2>&1 | grep -v 'stack size'
  echo "----"
done
