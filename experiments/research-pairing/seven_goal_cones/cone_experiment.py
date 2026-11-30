"""Written by an AI model, not read by a person.

Exact experiment in a genuine cone: (k, l) = (4, 4), support (4, 4), (4, -4), (3, 3), signs e2 = +1, e3 = +-1.
First step (7C-A): q^2 | F1(pi) with F1 = Re pi^4 +- Im pi^4 (the two factors of degree 4 of Im pi^16; the factors of
degree 1 and 2 are closed by the inequalities), and p^2 | F2(sigma) with F2 = Re sigma^8 +- Im sigma^8.
The cone is  q / 2^(1/4) <= p <= 3^(1/6) q^(4/3).
For every prime p = 1 mod 4 below PMAX: all primes q = 1 mod 4 with q^2 | F1(pi), q != p; for each such (p, q), both
choices of sigma and both e3:  v_p(F2(sigma)),  v_q(S_q) (statement 7G-W needs 14),  v_p(S_p) (needs 14),
and whether the relation holds.  Counts are per (p, q) or per (p, q, sigma, e3) as stated.
Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_cones/cone_experiment.py [PMAX]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from g7 import *
from hgfix import pari
print("Written by an AI model, not read by a person.")
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20000000
k = l = 4
lines = [(4, 4), (4, -4), (3, 3)]
def val(n, r):
    if n == 0: return 99
    v = 0
    while n % r == 0: n //= r; v += 1
    return v
npr = 0; pairs = []
for p in range(5, PMAX, 4):
    if not pari.isprime(p): continue
    npr += 1
    pi = gauss_prime(p); p4 = gpow(pi, 4)
    for F in (p4[0] + p4[1], p4[0] - p4[1]):
        f = pari.factor(abs(F))
        for i in range(len(f[0])):
            q, e = int(f[0][i]), int(f[1][i])
            if e >= 2 and q % 4 == 1 and q != p: pairs.append((p, q, e))
print("primes p = 1 mod 4 below", PMAX, ":", npr)
print("pairs (p, q) with q^2 | Re pi^4 +- Im pi^4:", len(pairs), " of which q^4 | :", sum(1 for x in pairs if x[2] >= 4))
incone = 0; hp1 = hp2 = 0; rel = 0; ntest = 0
dq = {}; dp = {}; cof = []
for p, q, e in pairs:
    # cone test, exact: q^4 <= 2 p^4 holds automatically (q^2 <= |F1| <= sqrt2 p^2); p^6 <= 3 q^8 ?
    inc = p**6 <= 3*q**8
    incone += inc
    pw = powers(gauss_prime(p), 16)
    s0 = gauss_prime(q)
    for sg in (s0, gconj(s0)):
        sw = powers(sg, 16)
        s8 = sw[8]; vF2 = max(val(s8[0] + s8[1], p), val(s8[0] - s8[1], p))
        if sg == s0:
            hp1 += vF2 >= 1; hp2 += vF2 >= 2
        for e3 in (1, -1):
            eps = (1, 1, e3); ntest += 1
            I, T0, T, X, Y = four_integers(pw, sw, k, l, lines, eps)
            rel += I == 0
            vq = val(T[1], q); vp = val(T0, p)       # S_q = T2 (index 1), S_p = T0
            dq[vq] = dq.get(vq, 0) + 1; dp[vp] = dp.get(vp, 0) + 1
            assert val(I, q) >= 2
print("pairs inside the cone (p^6 <= 3 q^8):", incone)
from math import log
top = sorted(pairs, key=lambda x: -log(x[1])/log(x[0]))[:5]
print("the five pairs with the largest log q / log p (the cone needs >= 3/4 - o(1)):", [(p, q, round(log(q)/log(p), 3)) for p, q, e in top])
print("pairs with p | F2(sigma) (some sign):", hp1, "  with p^2 | F2(sigma):", hp2)
print("tests (p, q, sigma, e3):", ntest, "  relation holds:", rel)
print("distribution of v_q(S_q) (a configuration needs exactly 14):", dict(sorted(dq.items())))
print("distribution of v_p(S_p) (a configuration needs exactly 14):", dict(sorted(dp.items())))
ok = rel == 0 and all(v <= 13 for v in dq) and len(pairs) > 0
print("# matches" if ok else "# DIFFERS")
