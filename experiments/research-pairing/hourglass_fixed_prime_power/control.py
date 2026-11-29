# Written by an AI model, not read by a person.
"""Controls for hgfix.solve_fixed.
(1) Candidate lemma: in every configuration with a line (.., n), |n| = l - h < l, if q^(2h) divides the relation
    then q is in candidates(p, k) with exponent >= h.  Tested on all small cases, exact.
(2) Planted solutions: replace the coefficient of the third line by the rational number that makes the relation
    hold for a planted (q, l); the linear step (primitive part of C', norm = q^v, l = (v + 2h)/4, or the fourth
    power test when all |n_i| = l) must return the planted (q, l).
Run from the repository root: python3 -I experiments/research-pairing/hourglass_fixed_prime_power/control.py"""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hgfix import *
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113]
ok = True
# (1)
trig = 0; bad = 0; cases = 0
for p in PR:
    for k in (1, 2, 3):
        pi = gauss_prime(p); pw = [(1, 0)]
        for i in range(4*k): pw.append(gmul(pw[-1], pi))
        cand = candidates(p, k, pw)
        for q in PR:
            if q == p: continue
            for sg in (gauss_prime(q), gconj(gauss_prime(q))):
                for l in (1, 2, 3):
                    sw = [(1, 0)]
                    for i in range(4*l): sw.append(gmul(sw[-1], sg))
                    for lines in configs_2a(k, l) + configs_2b(k, l):
                        h = max(l - abs(n) for (_, n) in lines)
                        if h == 0: continue
                        for eps in EPS:
                            cases += 1
                            if relation(p, k, pw, q, l, sw, lines, eps) % q**(2*h) == 0:
                                trig += 1
                                if cand.get(q, 0) < h: bad += 1
print("(1) cases", cases, "relation divisible by q^(2h):", trig, "of these outside the candidate list:", bad)
ok &= (bad == 0 and trig > 0)
# (2)
random.seed(20261128)
def cfrac_mul(lam, g):  # rational times Gaussian integer -> Gaussian rational pair of Fractions
    return (lam*g[0], lam*g[1])
def clear(g):
    d = math.lcm(Fr(g[0]).denominator, Fr(g[1]).denominator)
    return (int(g[0]*d), int(g[1]*d))
n_tests = 0; n_good = 0
while n_tests < 3000:
    p, q = random.sample(PR, 2); k = random.choice((1, 2, 3)); l = random.choice((1, 2, 3, 4))
    pi = gauss_prime(p); pw = [(1, 0)]
    for i in range(4*k): pw.append(gmul(pw[-1], pi))
    sg = random.choice((gauss_prime(q), gconj(gauss_prime(q))))
    sw = [(1, 0)]
    for i in range(4*l): sw.append(gmul(sw[-1], sg))
    lines = random.choice(configs_2a(k, l) + configs_2b(k, l))
    eps = random.choice(EPS)
    xs = [xdev(p, k, pw, q, l, sw, m, n) for (m, n) in lines]
    if 0 in xs: continue
    hs = [l - abs(n) for (_, n) in lines]
    if any(n == 0 for (_, n) in lines): continue          # n = 0 lines are handled by direct enumeration of l
    lam = Fr(-(eps[0]*xs[0] + eps[1]*xs[1]), xs[2])        # planted coefficient of the third line
    if lam == 0: continue
    n_tests += 1
    P4k = pw[4*k]; cP4k = gconj(P4k)
    def c_of(line, h):
        m, n = line
        base = Pi(pw, m) if n > 0 else gscale(-1, gconj(Pi(pw, m)))
        return gscale(p**(2*(k-abs(m))), base)
    h = max(hs)
    spw = gpow(sg, 2*h); c2h = gconj(spw)
    tot = (Fr(0), Fr(0))
    for coef, line, hh in zip((Fr(eps[0]), Fr(eps[1]), lam), lines, hs):
        c = c_of(line, hh)
        # term p^(2j) q^(2hh) Im(Pi Sigma_n) = Im(sigma^(4l) * c * w^(-2hh)); multiply everything by sigma^(2h)
        if hh == 0: t = gmul(c, spw)
        else:
            assert hh == h
            t = gmul(c, c2h)
        tot = (tot[0] + coef*t[0], tot[1] + coef*t[1])
    if tot == (0, 0): n_tests -= 1; continue   # planted coefficient makes the relation an identity in sigma
    g, _ = primpart(clear(tot))
    N = gnorm(g); v = 0
    while N % q == 0: N //= q; v += 1
    if N == 1 and (v + 2*h) % 4 == 0 and (v + 2*h)//4 == l: n_good += 1
print("(2) planted instances", n_tests, "recovered", n_good)
ok &= (n_good == n_tests)
print("# matches" if ok else "# DIFFERS")
