# Written by an AI model (z37), not read by a person.
"""Spot check of (C2) near the top of its range with fc_mine.solve_unweighted (own code), M = p^k:
all p = 1 mod 4 prime in (P0, 10^9] and all prime powers p^k, k >= 2, in (10^8, 10^9].  Per p^k: no solution, and
the number of distinct q with sigma-bar^2 | kappa (some pair, sign, sigma) equals hgfix.solve_fixed's 'cands'.
Usage: python3 -I c2_spot.py P0"""
import sys, os, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fc_mine
from sympy import primerange, factorint
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'experiments', 'seven_squares', 'hourglass_fixed_prime_power'))   # integrator (run 15): was an absolute path
import hgfix
def pi_of(p):
    for b in range(1, math.isqrt(p) + 1):
        a2 = p - b*b; a = math.isqrt(a2)
        if a*a == a2: return (a, b)
def Wlist_pk(M):
    (p, k), = factorint(M).items(); pi = pi_of(p); pc = fc_mine.cj(pi); out = []
    for a in range(2*k + 1):
        w = fc_mine.mul(fc_mine.pw(pi, a), fc_mine.pw(pc, 2*k - a)); W = fc_mine.mul(w, w)
        if not (W[0] > 0 or (W[0] == 0 and W[1] > 0)): w = fc_mine.mul((0, 1), w); W = fc_mine.mul(w, w)
        assert fc_mine.nrm(w) == M*M; out.append((w, W))
    return out
fc_mine.Wlist = Wlist_pk
# count distinct q: wrap val_sigbar
qs_seen = set(); orig = fc_mine.val_sigbar
def vs(k, sb):
    v = orig(k, sb)
    if v >= 2: qs_seen.add(sb[0]**2 + sb[1]**2)
    return v
fc_mine.val_sigbar = vs
P0 = int(sys.argv[1]); t0 = time.time()
targets = [p for p in primerange(P0 + 1, 10**9 + 1) if p % 4 == 1]
for p in primerange(5, 31623):
    if p % 4 != 1: continue
    k = 2
    while p**k <= 10**9:
        if p**k > 10**8: targets.append(p**k)
        k += 1
n = 0; bad = 0; nsol = 0; tc = 0
for M in targets:
    qs_seen.clear()
    s, st = fc_mine.solve_unweighted(M); nsol += len(s)
    (p, k), = factorint(M).items()
    s2, st2 = hgfix.solve_fixed(p, k); nsol += len(s2)
    if len(qs_seen) != st2['cands']: bad += 1; print("DIFF", M, len(qs_seen), st2['cands'])
    n += 1; tc += len(qs_seen)
print(f"prime powers {n} (primes in ({P0}, 1e9]: {sum(1 for M in targets if M > 10**8 and factorint(M).popitem()[1] == 1)}), "
      f"candidate q total {tc}, solutions {nsol}, count differences {bad}, {time.time()-t0:.0f}s")
print("# matches" if bad == 0 and nsol == 0 else "# DIFFERS")
