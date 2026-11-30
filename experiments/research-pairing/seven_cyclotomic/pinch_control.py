"""Written by an AI model, not read by a person.

Control of the elimination in pinch.py with planted solutions: for random Gaussian primes pi, sigma and a random
support, weight the third line by the rational number that makes the relation hold, and take the (rational)
cofactors r1 = F1(pi)/N(sigma)^(2h), r2 = F2(sigma)/N(pi)^(2j) of a pair of factors with deg F1 * deg F2 = 16 j h.
The elimination must return the planted point (tau, rho) = (Im pi / Re pi, Im sigma / Re sigma).
Run from the repository root:  python3 -I experiments/research-pairing/seven_cyclotomic/pinch_control.py
"""
import sys, pathlib, random
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'hourglass_fixed_prime_power'))
import pinch
from pinch import case_data, factor_polys, pinch_polys, admissible_points, a, b
from hgfix import gauss_prime, gpow, gconj, xdev
random.seed(12281130)
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97]
CASES = [('2a', 2, 4, (1, 3)), ('2a', 4, 2, (3, 1)), ('2a', 3, 4, (2, 3)), ('2a', 2, 4, (-1, 3)), ('2b', 3, 3, (-2, -2)), ('2b', 2, 2, (1, -1)), ('2a', 2, 2, (1, 1))]
n = 0; good = 0; skipped = 0
for shape, k, l, data in CASES:
    for trial in range(6):
        eps = random.choice([(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)])
        (nq, sq, h), (npp, sp_, j), base, lines = case_data(shape, k, l, data, eps)
        pairs = [(F1, F2) for d1, _, F1 in factor_polys(nq, sq) for d2, _, F2 in factor_polys(npp, sp_) if d1*d2 == 16*j*h]
        if not pairs: skipped += 1; continue
        F1, F2 = random.choice(pairs)
        p, q = random.sample(PR, 2)
        pi = gauss_prime(p); sg = random.choice((gauss_prime(q), gconj(gauss_prime(q))))
        if random.random() < 0.5: pi = gconj(pi)
        pw = [gpow(pi, i) for i in range(4*k+1)]; sw = [gpow(sg, i) for i in range(4*l+1)]
        xs = [xdev(p, k, pw, q, l, sw, m, nn) for (m, nn) in lines]
        lam = Fr(-(eps[0]*xs[0] + eps[1]*xs[1]), eps[2]*xs[2])
        if lam == 0: skipped += 1; continue
        v1 = int(F1.as_expr().subs({a: pi[0], b: pi[1]})); v2 = int(F2.as_expr().subs({a: sg[0], b: sg[1]}))
        r1 = Fr(v1, q**(2*h)); r2 = Fr(v2, p**(2*j))
        d1, Rp, U, V = pinch_polys(k, l, lines, eps, F1, F2, h, j, coef3=(lam.numerator, lam.denominator))
        const = r1**(4*j)*r2**d1
        pts = admissible_points(Rp, U, V, const)
        n += 1
        target = (Fr(pi[1], pi[0]), Fr(sg[1], sg[0]))
        hit = pts is not None and target in pts
        good += hit
        if not hit: print("MISSED", shape, k, l, data, eps, p, q, pts)
print("planted", n, "recovered", good, "skipped (no factor pair of the right degrees)", skipped)
print("# matches" if n >= 20 and good == n else "# DIFFERS")
