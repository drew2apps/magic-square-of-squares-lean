"""Written by an AI model (z41), not read by a person.

Planted-solution control for the z41 pinch elimination (review z41).  For a support of the round-12 pinch list, a
sign pattern, random Gaussian primes pi | p, sigma | q (random orientations) and a pinched pair of factors
(d1 d2 = 16 j h), weight the third line by the rational lam that makes the relation vanish, read off the rational
cofactors r1 = F1(pi)/q^(2h), r2 = F2(sigma)/p^(2j), and require that z41lib.rational_points returns the planted
point (tau, rho) = (Im pi/Re pi, Im sigma/Re sigma).  Also checks R(tau, rho) a^(4k) c^(4l) = the integer relation.
Deterministic (fixed seed).
"""
import sys, pathlib, random
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z41lib as Z
P = Z.P
random.seed(4141)
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113]
def two_sq(p):
    for a in range(1, int(p**0.5) + 1):
        b2 = p - a*a; b = int(round(b2**0.5))
        if b*b == b2 and b > 0: return (a, b)
def ev(F, a, b): return int(P.subst(P.subst(F, Z.A, a), Z.B, b))
CASES = [(2, 4, [(2, -4), (2, 4), (1, -3)]), (4, 2, [(4, -2), (4, 2), (3, -1)]), (3, 4, [(3, -4), (3, 4), (2, -3)]),
         (4, 3, [(4, -3), (4, 3), (3, -2)]), (3, 3, [(3, 3), (3, -2), (2, -3)]), (2, 2, [(2, -2), (2, 2), (1, -1)])]
EPS = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]
n = good = idchk = 0
for k, l, lines in CASES:
    for trial in range(2):
        eps = random.choice(EPS)
        sq = Z.step_data(k, l, lines, eps, 'q'); sp = Z.step_data(k, l, lines, eps, 'p')
        (Nq, s_q, h), (Np, s_p, j) = sq, sp
        pairs = sorted([(f1, f2) for f1 in Z.factors(Nq, s_q) for f2 in Z.factors(Np, s_p) if f1[0]*f2[0] == 16*j*h],
                       key=lambda x: (x[0][0], x[1][0], str(x[0][2]), str(x[1][2])))     # independent of PARI's factor order
        if not pairs: continue
        (d1, L1, F1, c1), (d2, L2, F2, c2) = random.choice(pairs)
        p, q = random.sample(PR, 2)
        a, b = two_sq(p); c, d = two_sq(q)
        if random.random() < 0.5: b = -b
        if random.random() < 0.5: d = -d
        x12 = Z.int_relation(p, q, (a, b), (c, d), k, l, lines, (eps[0], eps[1], 0))
        x3 = Z.int_relation(p, q, (a, b), (c, d), k, l, lines, (0, 0, eps[2]))
        if x3 == 0: continue
        lam = Fr(-x12, x3)
        # identity check of the relation polynomial
        Rel1 = Z.relation(k, l, lines, eps)
        val = P.subst(P.subst(Rel1, Z.T, P(f"{b}/{a}")), Z.R, P(f"{d}/{c}")) * a**(4*k) * c**(4*l)
        idchk += int(val) == Z.int_relation(p, q, (a, b), (c, d), k, l, lines, eps)
        Rel = Z.relation(k, l, lines, eps, w3=(lam.numerator, lam.denominator))
        r1 = Fr(ev(F1, a, b), q**(2*h)); r2 = Fr(ev(F2, c, d), p**(2*j))
        S = Z.pinch_system(F1, F2, d1, j, h, r1**(4*j) * r2**d1)
        pts = Z.rational_points(Rel, S)
        n += 1
        hit = pts is not None and (Fr(b, a), Fr(d, c)) in pts
        good += hit
        print(f"{k} {l} {lines} {eps} p={p} q={q} pi=({a},{b}) sigma=({c},{d}) degrees {d1},{d2} lam={lam} r1={r1} r2={r2}: "
              f"{'recovered' if hit else 'MISSED'}; points {pts}")
print("planted", n, "recovered", good, "relation identity", idchk, "of", n)
print("# matches" if n >= 6 and good == n and idchk == n else "# DIFFERS")
