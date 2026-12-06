#!/bin/bash
# Written by an AI model (ft, run 21), not read by a person.
# Reruns every committed output of scripts/census/g1_full/rank_fisher_theta4*.py, and of the Fisher descents they build on,
# with the commands of .github/workflows/ci.yml (jobs census-support and quick), plus `rank_fisher_theta4_norm.py
# --obstruction` (docs/OUTPUTS.md; no CI job). Run from anywhere, in the pinned environment of REPRODUCE.md, section 2
# (Python 3.13; pip install -r scripts/census/g1_full/requirements.txt python-flint==0.9.0 sympy==1.14.0 numpy==2.5.5).
# One line per step: name, seconds, exit code, SAME/DIFF against the committed file after CI's filter. Writes nothing
# in the tree (outputs go to a temporary directory, kept and printed at the end). About 10 minutes on 2 cores.
set -u
cd "$(dirname "$0")/../../../.." || exit 2
G=$PWD/scripts/census/g1_full
OUT=$(mktemp -d)
export SYMPY_GROUND_TYPES=gmpy PYTHONDONTWRITEBYTECODE=1
fail=0
step() {  # step NAME COMMITTED FILTER ARGS...  (FILTER: ci = 2>/dev/null | grep -v 'PARI stack'; plain; local)
  local name=$1 committed=$2 filt=$3; shift 3
  local s0=$(date +%s.%N)
  (cd "$G" && python3 "$@" > "$OUT/$name.out" 2> "$OUT/$name.err"); local rc=$?
  local secs=$(python3 -c "print(round($(date +%s.%N) - $s0, 1))")
  case $filt in
    ci)    grep -v 'PARI stack' "$OUT/$name.out" > "$OUT/$name.f" ;;
    plain) cp "$OUT/$name.out" "$OUT/$name.f" ;;
    local) grep -v 'PARI stack' "$OUT/$name.out" | grep -v '^rank_fisher5_local.py: local points' > "$OUT/$name.f" ;;
  esac
  local r=SAME
  if [ "$committed" = "-" ]; then
    [ "$(grep -c 'equal to the committed hint: True' "$OUT/$name.out")" = 2 ] || r=DIFF
  else
    cmp -s "$OUT/$name.f" "$G/$committed" || r=DIFF
  fi
  [ $rc = 0 ] && [ $r = SAME ] || fail=1
  printf '%-40s %7ss  exit %s  %s\n' "$name" "$secs" "$rc" "$r"
}
for s in rank_fisher_theta4 rank_fisher_theta4_k4 rank_fisher_theta4_k6 rank_fisher_theta4_recheck rank_fisher_theta4_control; do
  step "$s" "$s.txt" ci "$s.py"
done
step rank_fisher_theta4_negative rank_fisher_theta4_negative.txt ci rank_fisher_theta4.py --negative
step rank_fisher_theta4_order rank_fisher_theta4_order.txt plain rank_fisher_theta4_order.py
step rank_fisher_theta4_order_negative rank_fisher_theta4_order_negative.txt plain rank_fisher_theta4_order.py --negative
for s in rank_fisher rank_fisher5 rank_second; do
  step "$s" "$s.txt" ci "$s.py"
  step "${s}_negative" "${s}_negative.txt" ci "$s.py" --negative
done
step rank_fisher5_local rank_fisher5_local.txt ci rank_fisher5_local.py
step rank_fisher5_local_negative rank_fisher5_local_negative.txt local rank_fisher5_local.py --negative
for n in 72,65 920,129 760,39; do t=$(echo $n | tr , _)
  step "gen_$t" "rank_fisher_theta4_gen_$t.txt" ci rank_fisher_theta4_gen.py $n
  step "gen_${t}_negative" "rank_fisher_theta4_gen_${t}_negative.txt" ci rank_fisher_theta4_gen.py $n --negative
done
step gen_631_71_Eprime rank_fisher_theta4_gen_631_71_Eprime.txt ci rank_fisher_theta4_gen.py 631,71 "--side=E'"
step gen_631_71_Eprime_negative rank_fisher_theta4_gen_631_71_Eprime_negative.txt ci rank_fisher_theta4_gen.py 631,71 "--side=E'" --negative
for s in rank_fisher_theta4_gen_control rank_fisher_theta4_gen_recheck rank_fisher_theta4_gen_order rank_fisher_theta4_gen_weil; do
  step "$s" "$s.txt" ci "$s.py"
done
step rank_fisher_theta4_gen_order_negative rank_fisher_theta4_gen_order_negative.txt plain rank_fisher_theta4_gen_order.py --negative
step gen_945_248_Eprime rank_fisher_theta4_gen_945_248_Eprime.txt ci rank_fisher_theta4_gen.py 945,248 "--side=E'"
step gen_945_248_Eprime_negative rank_fisher_theta4_gen_945_248_Eprime_negative.txt ci rank_fisher_theta4_gen.py 945,248 "--side=E'" --negative
step rank_fisher_theta4_norm rank_fisher_theta4_norm.txt ci rank_fisher_theta4_norm.py
step rank_fisher_theta4_norm_find - plain rank_fisher_theta4_norm.py --find
step rank_fisher_theta4_norm_obstruction rank_fisher_theta4_norm_obstruction.txt ci rank_fisher_theta4_norm.py --obstruction
echo "outputs in $OUT"
[ $fail = 0 ] && echo "ALL SAME" || echo "SOME STEP DIFFERS OR FAILED"
exit $fail
