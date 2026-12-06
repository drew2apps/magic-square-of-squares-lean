#!/usr/bin/env bash
# Written by an AI model (i21, run 21, release 0.8.4), not read by a person. Not part of the delivery round17.tgz.
#
# Runs round17_tensor_scan/ts_summary.py in the layout it was written for, from the repository's own files, and
# exits 0 only if its last line is "# matches". ts_summary.py (delivered, unchanged) looks for round 16's scans at
# HERE.parent / 'round16_moonshot' (its line 139), i.e. with round17_tensor_scan/ directly under research-pairing/;
# here it lies one folder deeper, under round17/, so run in place it compares 0 of the 130 orbits and prints
# "# DIFFERS" (README.md, "Running the scripts from this place"). This wrapper copies the files the script reads into
# a temporary directory with the original layout, runs the copy there, and deletes the directory: no file of the
# repository is written (the script writes ts_summary.txt only when it is missing, and the copy has it).
#
# Run from anywhere (Python 3, no package needed):
#     bash experiments/curves_on_the_surface/round17/run_ts_summary.sh             # the summary, last line "# matches"
#     bash experiments/curves_on_the_surface/round17/run_ts_summary.sh --negative  # two controls that must print "# DIFFERS"
# Controls (--negative): (1) the round-16 scans left out, as in the repository's layout; (2) one regular dimension of
# round 16's sd_scan_m8.txt changed in the copy (section E must disagree). Each must end in "# DIFFERS".
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"          # experiments/curves_on_the_surface/round17
RP="$(dirname "$HERE")"                                         # experiments/curves_on_the_surface (since 0.9.0; was experiments/research-pairing)
SCAN="$HERE/round17_tensor_scan"
R16="$RP/round16_moonshot/moonshot_m3_bombieri_lang"
PY="${PYTHON:-python3}"

# The files ts_summary.py reads: its own folder's results_trivial/all/all_b/p2.jsonl and ts_summary.txt, and the
# four round-16 scans of section E.
SCAN_FILES=(ts_summary.py ts_summary.txt results_trivial.jsonl results_all.jsonl results_all_b.jsonl results_p2.jsonl)
R16_FILES=(sd_scan_m345.txt sd_scan_m6.txt sd_scan_m7.txt sd_scan_m8.txt)

layout() {   # $1 = temporary root; $2 = "with" or "without" the round-16 scans
    mkdir -p "$1/research-pairing/round17_tensor_scan"
    for f in "${SCAN_FILES[@]}"; do cp "$SCAN/$f" "$1/research-pairing/round17_tensor_scan/"; done
    if [ "$2" = with ]; then
        mkdir -p "$1/research-pairing/round16_moonshot/moonshot_m3_bombieri_lang"
        for f in "${R16_FILES[@]}"; do cp "$R16/$f" "$1/research-pairing/round16_moonshot/moonshot_m3_bombieri_lang/"; done
    fi
}

run() {      # $1 = temporary root; prints the script's output, returns its last line in $LAST
    local out
    out="$("$PY" -I -B "$1/research-pairing/round17_tensor_scan/ts_summary.py")"
    printf '%s\n' "$out"
    LAST="$(printf '%s\n' "$out" | tail -n 1)"
}

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

if [ "${1:-}" = "--negative" ]; then
    fail=0
    layout "$TMP/n1" without
    run "$TMP/n1" > /dev/null
    echo "control 1 (no round-16 scans, the repository's layout): $LAST"
    [ "$LAST" = "# DIFFERS" ] || fail=1
    layout "$TMP/n2" with
    f8="$TMP/n2/research-pairing/round16_moonshot/moonshot_m3_bombieri_lang/sd_scan_m8.txt"
    # change the regular dimension of the first orbit line of m = 8 (0 -> 1 or 1 -> 0)
    "$PY" -I -B - "$f8" <<'EOF'
import re, sys
p = sys.argv[1]
L = open(p).read().split('\n')
for i, l in enumerate(L):
    m = re.match(r'(m = \d+, T = \{.*\} \(orbit of \d+\): d0 = \d+, regular on V~: )(\d+)(.*)$', l)
    if m:
        L[i] = m.group(1) + ('1' if m.group(2) == '0' else '0') + m.group(3)
        break
else:
    sys.exit('no orbit line found in ' + p)
open(p, 'w').write('\n'.join(L))
EOF
    run "$TMP/n2" > /dev/null
    echo "control 2 (one regular dimension of round 16's m = 8 scan changed): $LAST"
    [ "$LAST" = "# DIFFERS" ] || fail=1
    if [ "$fail" = 0 ]; then echo "negative controls: 2 of 2 print # DIFFERS"; else echo "negative controls FAILED"; exit 1; fi
    exit 0
fi

layout "$TMP/p" with
run "$TMP/p"
[ "$LAST" = "# matches" ]
