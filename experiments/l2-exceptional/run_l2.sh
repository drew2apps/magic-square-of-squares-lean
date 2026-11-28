# L2: exc_search.c on a box X = Y = H in 16 parts, J at a time. Written by an AI model; not read by a person.
# usage: bash run_l2.sh EXE H J [--min2]   (EXE compiled from exc_search.c: gcc -O2 -Wall -o exc_search exc_search.c -lm)
# Writes part_k.txt in the current directory; a part already finished is skipped.
EXE=$1; H=$2; J=$3; OPT=$4
seq 0 15 | xargs -P "$J" -I{} sh -c 'test -s part_{}.txt && grep -q "^hits=" part_{}.txt || { s=$(date +%s); nice -n 5 "$0" "$1" "$1" {} 16 $2 > part_{}.tmp && mv part_{}.tmp part_{}.txt; echo "part {}: $(($(date +%s)-s)) s" >> times.txt; }' "$EXE" "$H" "$OPT"
