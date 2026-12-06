#!/bin/sh
# Runs lf_frob.py at the 18 ratios of the repository's atoms_18 table (list copied from that output's headers).
for mn in 11165,7548 12201,7360 12204,9853 13348,3795 13899,1180 12703,2767 11792,3255 13000,12921 12833,7177 11423,713 12255,3808 13041,9680 12600,6031 13111,2369 12959,2287 11220,9499 13063,9247 11039,5400; do
  echo "=== ratio $mn"
  python3 lf_frob.py 239 $mn | tail -3
done
