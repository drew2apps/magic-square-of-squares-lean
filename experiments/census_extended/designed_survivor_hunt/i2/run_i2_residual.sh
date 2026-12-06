#!/bin/bash
# I2 residual tuples on the ratios that need a good prime (N workers, default 1), then the merge
cd "$(dirname "$0")"
export G1_DIR=${G1_DIR:-$MSS_REPO/experiments/census_extended/stress_test_and_degenerate_types/g1} G2_DIR=${G2_DIR:-$MSS_REPO/experiments/census_extended/stress_test_and_degenerate_types/g2} H4_DIR=${H4_DIR:-$([ -d ../../phantoms_and_survivor_hunt/h4 ] && echo ../../phantoms_and_survivor_hunt/h4 || echo ../h4)}
N=${N:-1}
for i in $(seq 0 $((N-1))); do
  ( ulimit -v ${MEMKB:-5000000}; t=$SECONDS; nice -n ${NICE:-10} python3 i2_residual.py i2_needgood_list.txt $i $N --write 2> >(grep -v 'stack size' > err_res_$i.txt); echo "i2_residual worker $i of $N exit=$? $((SECONDS - t)) s" >> times.txt ) &
done
wait
python3 i2_residual.py --merge $N --write 2> >(grep -v 'stack size' > err_res_merge.txt); echo "i2_residual merge exit=$?" >> times.txt
