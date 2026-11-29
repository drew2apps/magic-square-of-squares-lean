"""Written by an AI model, not read by a person.
Review of NINE_TWO_PRIMES_ALL.md sections 4 and 5: the numerical end games, redone independently, and the note's
inequalities run on the range k, l <= 124 where N9's Theorem 124 needed the factor table of 2^n +- 1 (n <= 248).

 (1) Primes p with p^2 | 2^n - 1 or 2^n + 1 for some 1 <= n <= 26.  Proof by exhaustion: p^2 <= 2^26 + 1 gives
     p <= 8192; for every prime p <= 8192, p^2 | 2^n +- 1 with n <= 26
     iff 2^n = +-1 (mod p^2) for some n <= 26 (tested directly).  Expected among p = 1 (mod 4): only 5 (n = 10, 20).
 (2) (5/4)^l <= 21 (1 + 4^-l) iff l <= 13;  (25/4)^k < 7 (1 + 4^-k) iff k = 1  (monotonicity gives all l, k).
 (3) Pattern BB, k, l <= 124: every (k, l, g, h, p, q), p != q, admitted by the first step (p^{2g} | 2^n +- 1 with
     n = 2l / gcd(h, 2l), q^{2h} | 2^n' +- 1 with n' = 2k / gcd(g, 2k); table n9_copy/fs2_primes_248.txt, N9's exact
     table) is tested against the note's four inequalities  q^{2l} <= 3 p^{2k},  p^{2k} <= 3 q^{2l},
     p^{2k-2g} <= 7 q^h,  q^{2l-2h} <= 7 p^g.  Expected: none survives (N9 closed these by 187,392 exact evaluations).
 (4) Pattern mixed-pi, k <= 124 (any l): every (k, g, j, h, q) admitted at sigma (q^{2h} | 2^n' +- 1,
     n' = j / gcd(j, 2k), j in {g, 2k - g}) against  p^{2g} < q^h  and  p^{2k-2g} <= 7 q^h  for the smallest possible
     p (5, or 13 if q = 5).  Expected: none survives.
Run from the repository root:  python3 -I experiments/research-pairing/nine_two_primes_check/check_endgame.py  (a few seconds)
"""
import sys, pathlib
from math import gcd, isqrt
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent
ok = True

# (1)
def is_prime(n):
    if n < 2: return False
    return all(n % r for r in range(2, isqrt(n) + 1))
def order(a, m):
    x, n = a % m, 1
    while x != 1: x = x * a % m; n += 1
    return n
bound = isqrt(2**26 + 1); assert bound == 8192 and (bound + 1)**2 > 2**26 + 1
hits = {}
small_ord = {}
for p in range(3, bound + 1, 2):
    if not is_prime(p): continue
    q2 = p * p; x = 1
    for n in range(1, 27):
        x = x * 2 % q2
        if x == 1 or x == q2 - 1: hits.setdefault(p, []).append((n, '-' if x == 1 else '+'))
    o = next((j for j in range(1, 53) if pow(2, j, q2) == 1), None)     # the order of 2 mod p^2 if it is <= 52
    if o is not None: small_ord[p] = o
    # consistency: p^2 | 2^n +- 1 with n <= 26 implies ord | 2n <= 52
    assert (p in hits) <= (o is not None)
print('(1) primes p <= 8192 with p^2 | 2^n +- 1 for some n <= 26 (all residues mod 4):', hits)
print('    primes p <= 8192 with ord of 2 mod p^2 at most 52:', small_ord)
h1 = {p: v for p, v in hits.items() if p % 4 == 1}
ok &= h1 == {5: [(10, '+'), (20, '-')]}
w = {p: order(2, p) for p in (1093, 3511)}
wief = all(pow(2, w[p], p * p) == 1 for p in w)      # then the order mod p^2 equals the order mod p
print('    among p = 1 (mod 4): %s;  ord of 2 mod 1093 = %d, mod 3511 = %d, and these are the orders mod p^2: %s'
      % (h1, w[1093], w[3511], wief))
ok &= wief and w == {1093: 364, 3511: 1755}
# (2)
A = [l for l in range(1, 400) if 5**l <= 21 * (4**l + 1)]
B = [k for k in range(1, 400) if 25**k < 7 * (4**k + 1)]
print('(2) l with 5^l <= 21 (4^l + 1): 1..%d;   k with 25^k < 7 (4^k + 1): %s' % (max(A), B))
ok &= A == list(range(1, 14)) and B == [1]
ok &= Fr(5, 4)**14 > 21 * (1 + Fr(1, 4**14)) and Fr(25, 4)**2 > 7 * (1 + Fr(1, 16))   # then monotone: lhs grows, rhs falls
# with the sharper constant 5 of pattern BB (|k0| + |k1| = 3):
A5 = [l for l in range(1, 400) if 5**l <= 15 * (4**l + 1)]
print('    (with the constant 5 that pattern BB really has: l <= %d)' % max(A5))

# (3), (4): N9's table
def load(path):
    tab = {}
    for line in open(path):
        parts = line.split(); p = int(parts[0][2:])
        for x in parts[1:]:
            lhs, v = x.split(':v='); tab.setdefault(p, {})[int(lhs[2:-2])] = int(v)
    return tab
TAB = load(HERE / 'n9_copy' / 'fs2_primes_248.txt')
# spot-check the table against direct arithmetic (it is N9's file): every entry, and no missing entry for these primes
for p, d in TAB.items():
    for n in range(1, 249):
        v = max(next(e for e in range(0, 50) if (2**n - 1) % p**(e + 1)), next(e for e in range(0, 50) if (2**n + 1) % p**(e + 1)))
        assert (d.get(n, 0) == v) if v >= 2 else (n not in d), (p, n)
def adm(n, gap): return [p for p, d in TAB.items() if d.get(n, 0) >= 2 * gap]
K = 124
cand = surv = 0
for l in range(1, K + 1):
    for h in range(1, l + 1):
        n = 2 * l // gcd(h, 2 * l)
        Pn = {p: d[n] for p, d in TAB.items() if n in d}
        if not Pn: continue
        for k in range(1, K + 1):
            for g in range(1, min(k, max(Pn.values()) // 2) + 1):
                P = adm(n, g)
                Q = adm(2 * k // gcd(g, 2 * k), h)
                for p in P:
                    for q in Q:
                        if p == q: continue
                        cand += 1
                        if q**(2*l) <= 3 * p**(2*k) and p**(2*k) <= 3 * q**(2*l) and p**(2*k - 2*g) <= 7 * q**h \
                           and q**(2*l - 2*h) <= 7 * p**g:
                            surv += 1
print('(3) BB, k, l <= %d: tuples (k, l, g, h, p, q) admitted by the first step: %d; surviving the four inequalities: %d'
      % (K, cand, surv))
ok &= surv == 0 and cand > 0
cand = surv = 0
for k in range(1, K + 1):
    for g in range(1, k + 1):
        for j in {g, 2*k - g}:
            if not 1 <= j <= 2*k - 1: continue
            n2 = j // gcd(j, 2 * k)
            for q, d in TAB.items():
                for h in range(1, d.get(n2, 0) // 2 + 1):
                    cand += 1
                    p = 13 if q == 5 else 5
                    if p**(2*g) < q**h and p**(2*k - 2*g) <= 7 * q**h: surv += 1
print('(4) mixed-pi, k <= %d: tuples (k, g, j, h, q) admitted at sigma: %d; surviving p^{2g} < q^h and p^{2k-2g} <= 7 q^h: %d'
      % (K, cand, surv))
ok &= surv == 0 and cand > 0
print('# matches' if ok else '# DIFFERS')
