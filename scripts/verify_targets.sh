#!/usr/bin/env bash
# Written by an AI model (vb, run 21; the warning on lean_rank/.lake/build and the count of answers by i21 after the
# review REF21), not read by a person.
#
# First-hand check of the census closures and the capstone (docs/VERIFIED_BUILD.md): build, from source, only the
# import closure of lean_rank/scripts/VerifiedTargets.lean (Lean v4.36.0; Mathlib v4.36.0 from Mathlib's own cache;
# M. Stoll's EllipticCurves 2164fb5 and the 88 modules of this repository that the targets import compiled here),
# then run that file (its `example`s restate each target's statement; its `#print axioms` lines print each target's
# axioms) and compare its output byte for byte with the committed lean_rank/scripts/axioms_targets.txt.
#
# usage:  bash scripts/verify_targets.sh [EXPECTED]        (from any directory; EXPECTED defaults to the committed file)
# needs:  elan (https://github.com/leanprover/elan; it installs the toolchain of lean_rank/lean-toolchain), git, curl,
#         network for the dependencies and Mathlib's cache; about 10 GB of disk and 12 GB of memory (GitHub's runner,
#         LEAN_NUM_THREADS=2: 24 min, peak 10.5 GB in use plus 1.8 GB of swap, lean_rank/.lake 8.6 GB; run
#         47010938105, docs/VERIFIED_BUILD.md).
# env:    LEAN_NUM_THREADS   threads per Lean process (default 2, as in CI; more is faster and needs more memory)
#         VERIFY_NO_CACHE=1  do not run `lake exe cache get`: Mathlib is then compiled from source too (hours)
#         MATHLIB_CACHE_GET_URL  as for `lake exe cache get` (default here https://cache.mathlib.org/mathlib4, the URL
#                            that lean-action ba3fdfe, the action of this repository's CI, sets)
# exit:   0 the output equals EXPECTED; 1 it differs (a unified diff is printed) or VerifiedTargets.lean failed;
#         2 a build step failed or a tool is missing.
set -uo pipefail
ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
EXP=${1:-$ROOT/lean_rank/scripts/axioms_targets.txt}
[ -f "$EXP" ] || { echo "verify_targets: no expected file $EXP"; exit 2; }
EXP=$(cd "$(dirname "$EXP")" && pwd)/$(basename "$EXP")
command -v lake > /dev/null || { echo "verify_targets: lake not found (install elan: https://github.com/leanprover/elan)"; exit 2; }
cd "$ROOT/lean_rank" || exit 2
[ -d .lake/build ] && echo "verify_targets: lean_rank/.lake/build exists: lake replays what it holds; for a check from source use a fresh clone"
export LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-2}
if [ -z "${MATHLIB_CACHE_GET_URL+x}" ]; then export MATHLIB_CACHE_GET_URL=https://cache.mathlib.org/mathlib4; fi
# the modules VerifiedTargets.lean imports: lake builds them and everything they import, nothing else of lean_rank/
MODS=$(sed -n 's/^import \(LeanRank\.[A-Za-z0-9_.]*\)[[:space:]]*$/\1/p' scripts/VerifiedTargets.lean)
[ -n "$MODS" ] || { echo "verify_targets: no imports found in scripts/VerifiedTargets.lean"; exit 2; }
GT=0; if /usr/bin/time -v -o /dev/null true > /dev/null 2>&1; then GT=1; fi   # GNU time: peak memory of each step
step() {  # step NAME CMD...: run, time, stop on failure
  local n=$1; shift; local s r tf; s=$(date +%s); tf="${TMPDIR:-/tmp}/verify_targets_$n.time"
  echo "== verify_targets: $n: $*"
  if [ $GT = 1 ]; then /usr/bin/time -v -o "$tf" "$@"; r=$?; else "$@"; r=$?; fi
  if [ $r = 0 ]; then
    echo "== verify_targets: $n: done in $(( $(date +%s) - s )) s$( [ $GT = 1 ] && grep -h 'Maximum resident' "$tf" | sed 's/^[[:space:]]*/; /')"
  else
    echo "== verify_targets: $n FAILED (exit $r) after $(( $(date +%s) - s )) s"; exit 2
  fi
}
T0=$(date +%s)
echo "== verify_targets: $(git -C "$ROOT" log -1 --format='commit %H' 2>/dev/null || echo 'not a git checkout'); LEAN_NUM_THREADS=$LEAN_NUM_THREADS"
echo "== verify_targets: sha256 of VerifiedTargets.lean and EXPECTED: $(sha256sum scripts/VerifiedTargets.lean "$EXP" 2>/dev/null | cut -c1-16 | tr '\n' ' ' || shasum -a 256 scripts/VerifiedTargets.lean "$EXP" | cut -c1-16 | tr '\n' ' ')"
step version lake --version
if [ "${VERIFY_NO_CACHE:-0}" != 1 ]; then step cache lake exe cache get; fi
# shellcheck disable=SC2086
step build lake build $MODS
OUT=$(mktemp "${TMPDIR:-/tmp}/verified_targets.XXXXXX")
s=$(date +%s)
if lake env lean scripts/VerifiedTargets.lean > "$OUT" 2>&1; then rc=0; else rc=$?; fi
echo "== verify_targets: lake env lean scripts/VerifiedTargets.lean: exit $rc, $(( $(date +%s) - s )) s, $(wc -l < "$OUT") lines of output"
echo "== verify_targets: in all $(( $(date +%s) - T0 )) s"
if [ $rc = 0 ] && cmp -s "$EXP" "$OUT"; then
  echo "VERIFY OK: the output of VerifiedTargets.lean equals $EXP byte for byte ($(grep -c -E 'depends on axioms|does not depend on any axioms' "$OUT") #print axioms answers)"
  rm -f "$OUT"; exit 0
fi
if [ $rc = 0 ]; then echo "VERIFY FAILED: the output of VerifiedTargets.lean differs from $EXP; the diff:"; else echo "VERIFY FAILED: lake env lean scripts/VerifiedTargets.lean exit $rc (must be 0); diff of $EXP and its output:"; fi
diff -u "$EXP" "$OUT"
echo "(output kept in $OUT)"
exit 1
