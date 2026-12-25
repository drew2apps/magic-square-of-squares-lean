#!/bin/sh
# Written with Claude (an AI model). wall_r3: e = 1 census for 3e6 < r <= 1e7 in chunks (c4 of wall_r2, unchanged), 3 workers.
cd <workspace>/wall_r3
cat out/e1_1e7/chunks.txt | xargs -P 3 -L 1 sh -c 'f=out/e1_1e7/c4_e1_r${0}_${1}.log; if [ -s "$f" ] && grep -q "^census" "$f"; then exit 0; fi; WALL_SAVE=out/e1_1e7/surv_${0}_${1}.npy python3 -I code/c4_census_e1_crt.py 1000 $0 $1 > "$f" 2>&1'
echo ALLDONE > out/e1_1e7/DONE
