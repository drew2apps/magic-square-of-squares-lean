"""Written by an AI model, not read by a person.
Checks for NINE_TWO_PRIMES_ALL.md (all exact integer arithmetic; deterministic).
(1) Congruence (1) of Lemma H (the divisibility of M and M2 themselves is tested in nine_two_primes_check/): for U = e1*pi^{4k} + pibar^{4k} + e2*pi^{2(k+al)}*pibar^{2(k-al)}, the Gaussian integer
    Ubar*pibar^{2g} - (e1*pibar^{2g} + e2*pi^{2g})*U is divisible by pi^{4k-2g}  (g = k - al).
(2) Non-vanishing of M: for all admissible small coefficients, |k0 + k1 t| = 1 or |k0 + k1 t| = |1 + n t| with
    |t| = 1 forces Re t in a short list; none of those t is a point of Q(i) on the circle other than a root of
    unity, except when (k0 + k1 t) is +-(1 + n t) identically (then omega^j = +-1, excluded separately).
(3) End game: the inequalities of sections 4 and 5, and the primes p = 1 (mod 4) with p^2 | 2^n +- 1 for n <= 26.
Run: python3 -I experiments/research-pairing/nine_two_primes_all/lemma_h_check.py   (a few seconds)"""
from fractions import Fraction as Fr
from math import isqrt
import random
ok = True
def gmul(u, v): return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])
def gpow(u, n):
    r = (1, 0)
    for _ in range(n): r = gmul(r, u)
    return r
def gadd(*a): return (sum(x[0] for x in a), sum(x[1] for x in a))
def gsc(c, u): return (c*u[0], c*u[1])
def conj(u): return (u[0], -u[1])
def divides(d, u):            # Gaussian d | u ?
    n = d[0]*d[0] + d[1]*d[1]; w = gmul(u, conj(d)); return w[0] % n == 0 and w[1] % n == 0
# (1)
rnd = random.Random(20261128); tests = 0
primes = [(2, 1), (3, 2), (4, 1), (5, 2), (6, 1), (5, 4), (7, 2), (6, 5)]      # norms 5, 13, 17, 29, 37, 41, 53, 61
for _ in range(400):
    pi = rnd.choice(primes); pb = conj(pi); k = rnd.randint(1, 7); al = rnd.randint(0, k - 1); g = k - al
    e1, e2 = rnd.choice((1, -1)), rnd.choice((1, -1))
    U = gadd(gsc(e1, gpow(pi, 4*k)), gpow(pb, 4*k), gsc(e2, gmul(gpow(pi, 2*(k + al)), gpow(pb, 2*(k - al)))))
    lhs = gadd(gmul(conj(U), gpow(pb, 2*g)), gsc(-1, gmul(gadd(gsc(e1, gpow(pb, 2*g)), gsc(e2, gpow(pi, 2*g))), U)))
    ok &= divides(gpow(pi, 4*k - 2*g), lhs); tests += 1
print('(1) identity (a) on %d random cases: %s' % (tests, ok))
# (2) |k0 + k1 t|^2 = k0^2 + k1^2 + 2 k0 k1 R,  |1 + n t|^2 = 2 + 2 n R,  R = Re t
def circle_point_in_Qi(R):       # is there t in Q(i), |t| = 1, Re t = R, t not a root of unity ?
    if abs(R) > 1: return False
    s = 1 - R*R                  # (Im t)^2
    num, den = s.numerator, s.denominator
    if isqrt(num)**2 != num or isqrt(den)**2 != den: return False
    return R not in (Fr(0), Fr(1), Fr(-1))       # roots of unity of Q(i): +-1, +-i
bad = []; cases = 0
# admissible (k0, k1): pattern BB has |k0| = 2, |k1| = 1; the mixed pattern has k0 in {+-1, +-3} and |k1| in {1, 2}
ADM = [(k0, k1) for k0 in (2, -2) for k1 in (1, -1)] + [(k0, k1) for k0 in (1, -1, 3, -3) for k1 in (1, -1, 2, -2)]
for (k0, k1) in ADM:
    if True:
        # |k0 + k1 t| = 1
        cases += 1; R = Fr(1 - k0*k0 - k1*k1, 2*k0*k1)
        if circle_point_in_Qi(R): bad.append(('=1', k0, k1, R))
        for n in (1, -1):
            cases += 1
            a = 2*k0*k1 - 2*n; b = 2 - k0*k0 - k1*k1         # a R = b
            if a == 0:
                if b == 0 and not (abs(k0) == 1 and k1 == k0*n): bad.append(('=|1+nt| identically', k0, k1, n))
                continue
            if circle_point_in_Qi(Fr(b, a)): bad.append(('=|1+nt|', k0, k1, n, Fr(b, a)))
print('(2) coefficient cases %d; cases where M could vanish: %s' % (cases, bad)); ok &= not bad
# (3) end game
def sq_primes(nmax):
    out = {}
    for n in range(1, nmax + 1):
        for v in (2**n - 1, 2**n + 1):
            p = 5
            while p*p <= v and p < 4000:
                if p % 4 == 1 and all(p % r for r in range(2, isqrt(p) + 1)) and v % (p*p) == 0: out.setdefault(p, []).append(n)
                p += 4
    return out
sp = sq_primes(26)
print('(3) primes p = 1 (mod 4), p < 4000, with p^2 | 2^n +- 1 for some n <= 26:', {p: sorted(set(v)) for p, v in sp.items()})
ok &= set(sp) == {5}
# for p >= 4000 and n <= 26: p^2 > 2^26 + 1 only if p > 8192; between 4000 and 8192 check directly
ok &= all((2**n - 1) % (p*p) and (2**n + 1) % (p*p) for p in range(4001, 8193, 2) for n in range(1, 27))
C = 7
lmax = max(l for l in range(1, 200) if 5**l <= 3*C*(4**l + 1))
print('    BB: largest l with 5^l <= %d*(4^l + 1): %d (so n <= %d)' % (3*C, lmax, 2*lmax)); ok &= 2*lmax <= 26
ks = [k for k in range(1, 50) if 25**k < C*(4**k + 1)]
print('    mixed: k with 25^k < %d*(4^k + 1): %s; for k = 1, 2^n +- 1 (n <= 2) is at most 5 < 25' % (C, ks)); ok &= ks == [1]
print('# matches' if ok else '# DIFFERS')
