"""Written by an AI model, not read by a person.
Consistency test for SUNIT_R1.md (not part of the proof): for e = p^k, list all x > 0 with e^2 - x and e^2 + x
squares (from the Gaussian factorisations of 2e^2) and check that no three satisfy x1 + x2 = x3 (x1 = x2 allowed).
Run: python3 -I experiments/research-pairing/sunit_r1/s1_check.py"""
from sympy import sqrt_mod
from math import isqrt
def gauss_prime(p):
    r = min(sqrt_mod(-1, p, all_roots=True)); a, b = p, r
    while b*b > p: a, b = b, a % b
    return b, isqrt(p - b*b)
def gmul(u, v): return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])
def gpow(u, n):
    r = (1, 0)
    for _ in range(n): r = gmul(r, u)
    return r
ok = True; cases = 0
for p in (5, 13, 17, 29, 37, 41):
    pi = gauss_prime(p); pib = (pi[0], -pi[1]); k = 1
    while p**k < 10**9:
        e = p**k; xs = set()
        for j in range(0, 2*k + 1):
            g = gmul((1, 1), gmul(gpow(pi, j), gpow(pib, 2*k - j)))
            s, t = sorted((abs(g[0]), abs(g[1])))
            assert s*s + t*t == 2*e*e
            if s != t: xs.add(e*e - s*s)
        xs = sorted(xs); S = set(xs)
        assert len(xs) == k                       # the k non-trivial representations
        bad = [(a, b) for i, a in enumerate(xs) for b in xs[i:] if a + b in S]
        ok &= not bad; cases += 1; k += 1
print('prime-power centres checked: %d (p in 5..41, p^k < 10^9); configurations found: %s' % (cases, 'none' if ok else 'SOME'))
print('# matches' if ok else '# DIFFERS')
