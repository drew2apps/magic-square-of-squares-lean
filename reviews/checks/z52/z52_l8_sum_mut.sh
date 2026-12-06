#!/bin/bash
# Written by an AI model (z52), not read by a person.
# z52: mutation tests of experiments/seven_squares/fixed_cofactor_sweeps_extended/l8_sum.py on copies of its data/ folder (in a temporary directory).
# usage (repository root): bash reviews/checks/z52/z52_l8_sum_mut.sh      Each line: exit code of l8_sum.py, the mutation, its first FAIL line.
R=$(pwd); S=$R/experiments/seven_squares/fixed_cofactor_sweeps_extended/l8_sum.py; W=$(mktemp -d)
t() { rm -rf $W/d; cp -r $R/experiments/seven_squares/fixed_cofactor_sweeps_extended/data $W/d; eval "$2"; python3 -I -B $S $W/d > $W/out 2>&1; rc=$?; echo "rc=$rc  $1  $(grep -m1 FAIL $W/out | cut -c1-90)$(grep -m1 -o 'Error.*' $W/out | cut -c1-60)"; }
t 'unchanged' ':'
t 'block removed' 'rm $W/d/hc1/sweep_47000000_48000000.txt'
t 'flagged=1 in a block' 'sed -i "s/flagged=0/flagged=1/" $W/d/hc1/sweep_61000000_62000000.txt'
t 'A4 line added' 'echo "A4 61000001 1 2 3 4 5 6 1 1 7" >> $W/d/hc1/sweep_61000000_62000000.txt'
t 'hi changed in file' 'sed -i "s/hi=62000000/hi=61999999/" $W/d/hc1/sweep_61000000_62000000.txt'
t 'block renamed (gap+overlap)' 'mv $W/d/hc1/sweep_61000000_62000000.txt $W/d/hc1/sweep_61000000_62500000.txt; sed -i "s/hi=62000000/hi=62500000/" $W/d/hc1/sweep_61000000_62500000.txt'
t 'extra overlapping half block' 'sed "s/hi=11000000/hi=10500000/" $W/d/hc1/sweep_10000000_11000000.txt > $W/d/hc1/sweep_10000000_10500000.txt'
t 'hc2 part missing' 'rm $W/d/hc2/k1_50000000000_60000000000_1.txt'
t 'hc2 deferred=1' 'sed -i "s/deferred=0/deferred=1/" $W/d/hc2/k1_50000000000_60000000000_1.txt'
t 'hc2 sols=1' 'sed -i "s/sols=0/sols=1/" $W/d/hc2/k1_20000000000_30000000000_0.txt'
t 'hc2 part header 0/2 -> 1/2' 'sed -i "s#part=0/2#part=1/2#" $W/d/hc2/k1_20000000000_30000000000_0.txt'
t 'k2 fourth=1 (not an event for k >= 2)' 'sed -i "s/fourth=0/fourth=1/" $W/d/hc2/k2_1e9_1e11.txt'
t 'k2 sols=1' 'sed -i "s/sols=0/sols=1/" $W/d/hc2/k2_1e9_1e11.txt'
t 'SOL line added to a k1 file' 'echo "SOL 1 2 3 4 5 6 7" >> $W/d/hc2/k1_20000000000_30000000000_0.txt'
rm -rf $W
