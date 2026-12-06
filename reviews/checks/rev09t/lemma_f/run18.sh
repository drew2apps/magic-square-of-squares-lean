# Written by an AI model (REV09-T), not read by a person.
# Run with: sh run18.sh
# Runs lf_pieces_pari.py at the 18 ratios of atoms_18 (list from the headers of item16/atoms_18.out).
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "${TMPDIR:-/tmp}/rev09t_run" && cd "${TMPDIR:-/tmp}/rev09t_run"
for mn in 11165,7548 12201,7360 12204,9853 13348,3795 13899,1180 12703,2767 11792,3255 13000,12921 12833,7177 11423,713 12255,3808 13041,9680 12600,6031 13111,2369 12959,2287 11220,9499 13063,9247 11039,5400; do
  echo "=== ratio $mn"
  m=${mn%,*}; n=${mn#*,}
  nice -n 10 python3 -I "$HERE/lf_pieces_pari.py" $m $n 400 2>&1 | grep -v "stack size"
done
