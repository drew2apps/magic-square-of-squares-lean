"""Written by an AI model, not read by a person.

Check of the one-line fix asked for by review z41 (finding F1): seven_cyclotomic/update_residual.normal_form must keep
the third sign of a support of shape 2a.  This script does not import update_residual.py (importing it would start
the round-12 run); it re-states the patched function and compares it, on every sign pattern of every support of the
round-10 residual list, with seven_goal_eliminations/elim7.normal_form (round 13b, written independently by a
sub-agent, with assertions on the shape of the list).  It also counts on how many patterns the round-12 function
(third sign put to +1) differs.  Run from the repository root:  python3 -I experiments/seven_squares/review_fixes_rounds_12_13/check_normal_form.py
"""
import sys, re, ast
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'seven_goal_eliminations'))
sys.path.insert(0, str(HERE.parent / 'seven_cyclotomic'))
from elim7 import normal_form as nf_13b
print("Written by an AI model, not read by a person.")

def nf_patched(k, l, vecs, eps, fam, third=True):
    a, b, c = vecs; ea, eb, ec = eps
    if fam.startswith('2a'):
        return '2a', (c[0], abs(c[1])), (1, ea*eb, ea*ec if third else 1)
    if a[1] == -l: a, b, c = (a[0], -a[1]), (b[0], -b[1]), (c[0], -c[1])
    assert a == (k, l) and b[0] == k and abs(c[1]) == l, (k, l, vecs)
    m3, e3 = (c[0], ec) if c[1] == l else (-c[0], -ec)
    return '2b', (b[1], m3), (1, ea*eb, ea*e3)

lines = (HERE.parent / 'seven_two_primes' / 'residual_k6_l6.txt').read_text().splitlines()
n = same = old_diff = sup = sup2a = 0
ok = True
for ln in lines:
    f = [x.strip() for x in ln.split('|')]
    if len(f) < 4 or not re.match(r'^\d+ \d+$', f[0]): continue
    k, l = map(int, f[0].split()); fam = f[2]
    if 'side' in fam: continue                      # side supports do not go through the pinch step
    vecs = [ast.literal_eval(v) for v in re.findall(r'\(-?\d+, -?\d+\)', f[1])]
    sup += 1; sup2a += fam.startswith('2a')
    for eps in [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]:
        n += 1
        try: ref = nf_13b(k, l, vecs, eps, fam)
        except AssertionError: ok = False; print('shape assertion failed', k, l, vecs, fam); continue
        new = nf_patched(k, l, vecs, eps, fam)
        same += (new == ref)
        old_diff += (nf_patched(k, l, vecs, eps, fam, third=False) != ref)
print(f"non-side supports in the round-10 residual list: {sup} ({sup2a} of shape 2a); sign patterns: {n}")
print(f"patched normal form equal to elim7.normal_form: {same} of {n}")
print(f"round-12 normal form (third sign +1) different from it: {old_diff} of {n} (all on shape 2a, third sign -1 after normalisation)")
print('# matches' if ok and same == n and old_diff > 0 else '# DIFFERS')
