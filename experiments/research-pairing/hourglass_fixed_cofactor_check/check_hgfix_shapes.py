# Written by an AI model, not read by a person.
"""Review script 2(b), second part: hgfix.solve_fixed on weights that make its own shapes occur.

For every prime power p^k <= 700 and every case (q, l) of brute_lines.txt, take every weighted relation
den (x_a +- x_b) = num x_c of shape 2a or 2b (fx_common.py; shapes read off the valuations of the deviations at p
and q) whose weight is prime to q; no bound on the weight.  All weights from shape 2a are used; of the weights from
shape 2b (sorted), every third.  For each (p^k, weight): solve_fixed(p, k, coef3 = weight, qlist = {q: 3}) against
the complete brute-force set for that weight, and against hgm.solve_M(p^k, coef3 = weight) on shape 2a.
Last part: the default candidate list of solve_fixed (qlist = None, primes whose square divides Re or Im of pi^(2t)).
Its lemma concerns the two unweighted lines (k, l), (k, -l) of shape 2a and needs only den prime to q, so for every
(p^k, weight) above whose expected set has a shape-2a member, solve_fixed(p, k, coef3 = weight) with qlist = None
must return every expected shape-2a configuration (third line |n| = l, 0 < |n| < l or n = 0).
Run from the repository root:
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_hgfix_shapes.py"""
import sys, math, pathlib
from collections import defaultdict
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'hourglass_fixed_cofactor'))
sys.path.insert(0, str(HERE.parent / 'hourglass_fixed_prime_power'))
from fx_common import *
import hgm, hgfix
cases = load_cases(HERE / 'brute_lines.txt')
pp = prime_powers(cases); pk = {M: (p, k) for (M, p, k) in pp}
wa = defaultdict(set); wb = defaultdict(set)
for (M, q, l), L in cases.items():
    if l == 0 or M not in pk: continue
    p = pk[M][0]
    xs = [2*u*v for (u, v) in L]; vq = [val(x, q) for x in xs]; vp = [val(x, p) for x in xs]; n = len(xs)
    for a in range(n):
        for b in range(a+1, n):
            if vp[a] or vp[b]: continue
            for t in (xs[a] + xs[b], abs(xs[a] - xs[b])):
                for c in range(n):
                    if c == a or c == b: continue
                    g = math.gcd(t, xs[c]); nu = t//g; de = xs[c]//g
                    if nu % q == 0 or de % q == 0: continue
                    if vq[a] == 0 and vq[b] == 0: wa[M].add((nu, de))
                    elif vq[c] == 0 and vp[c] > 0 and (vq[a] == 0) != (vq[b] == 0): wb[M].add((nu, de))
need = {}
na = nb = 0
for M in pk:
    A = sorted(wa[M]); B = sorted(wb[M] - wa[M])[::3]
    need[M] = set(A) | set(B); na += len(A); nb += len(B)
print("weights used: from shape 2a", na, "; from shape 2b (every third)", nb, "of", sum(len(wb[M] - wa[M]) for M in pk))
R = defaultdict(list)
for (M, q, l), L in cases.items():
    if l == 0 or M not in pk: continue
    xs = [2*u*v for (u, v) in L]; n = len(xs); want = need[M]
    for a in range(n):
        for b in range(a+1, n):
            for s, t in ((1, xs[a] + xs[b]), (-1, abs(xs[a] - xs[b]))):
                for c in range(n):
                    if c == a or c == b: continue
                    g = math.gcd(t, xs[c]); lam = (t//g, xs[c]//g)
                    if lam in want: R[(M, lam)].append((q, l, a, b, c, s))
tot = dict((k, 0) for k in FKEYS); dflt = dict(calls=0, exp=0, found=0, pos=0, zero=0)
for (M, p, k) in pp:
    for lam in sorted(need[M]):
        En = compare_fixed(hgfix, hgm, cases, M, p, k, lam, R[(M, lam)], tot)
        E2a = {key: kind for key, kind in En.items() if kind.startswith('exp2a')}
        if not E2a: continue
        got = keys_fixed(hgfix, M, p, k, hgfix.solve_fixed(p, k, coef3=lam)[0]); dflt['calls'] += 1
        for key, kind in E2a.items():
            dflt['exp'] += 1; dflt['found'] += (key in got); dflt['pos'] += (kind == 'exp2a_pos'); dflt['zero'] += (kind == 'exp2a_zero')
            if key not in got: print("MISSING with the default candidate list:", p, k, lam, key, kind)
ok = print_fixed(tot)
print("  default candidate list (qlist = None): calls", dflt['calls'], "; expected shape-2a configurations", dflt['exp'],
      "(of which third line 0 < |n| < l:", dflt['pos'], ", n = 0:", dflt['zero'], "); found", dflt['found'])
ok &= dflt['exp'] == dflt['found'] and dflt['pos'] > 0 and dflt['zero'] > 0
ok &= all(tot[x] > 0 for x in ('exp2a_all', 'exp2a_pos', 'exp2a_zero', 'exp2b_pos', 'exp2b_zero'))
print("# matches" if ok else "# DIFFERS")
