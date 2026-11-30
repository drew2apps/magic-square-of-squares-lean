"""Written by an AI model, not read by a person.

Test of the divisibility part of statement 7G-W on planted solutions.  The problem itself has no known solution, so
the third line is weighted by the rational number nu = num/den that makes the relation hold; the proof of 7G-W
(Step B of Theorem FC) goes through for integer weights (den, den, num) and gives
    p^(4k-2j) | S_p   and   q^(4l-2h) | S_q,
S_p, S_q the weighted oriented sums of e_a Re(G_a^2).  Supports: shape 2a with an interior third line and shape 2b
(two lines full at each prime, the third at depth j >= 1 resp. h >= 1).
Negative control: with weights (1, 1, 1) (no relation) the same divisibilities are counted; they should be rare.
Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_cones/web_planted.py
"""
import sys, pathlib
from math import gcd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from g7 import *
from hgfix import configs_2a, configs_2b, EPS

print("Written by an AI model, not read by a person.")
PR = [5, 13, 17, 29, 37, 41, 53]
n = 0; good = 0; ctrl = 0; ctrl_n = 0; skipped = 0
for p in PR:
    for q in PR:
        if p == q: continue
        pw = powers(gauss_prime(p), 16); sw = powers(gauss_prime(q), 16)
        for k in range(1, 5):
            for l in range(1, 5):
                cfgs = [c for c in configs_2a(k, l) if abs(c[2][0]) < k and abs(c[2][1]) < l] + configs_2b(k, l)
                for lines in cfgs:
                    j, h = depth(k, l, lines)
                    # which line is not full at p / at q
                    np_ = [a for a in range(3) if abs(lines[a][0]) < k]; nq_ = [a for a in range(3) if abs(lines[a][1]) < l]
                    if len(np_) != 1 or len(nq_) != 1: skipped += 1; continue
                    for eps in EPS:
                        I, T0, T, X, Y = four_integers(pw, sw, k, l, lines, eps)
                        if X[2] == 0: skipped += 1; continue
                        num, den = -(X[0] + X[1]), X[2]
                        g = gcd(num, den); num //= g; den //= g
                        w = (den, den, num)
                        assert four_integers(pw, sw, k, l, lines, eps, w)[0] == 0
                        Sp = oriented_sum(pw, sw, k, l, lines, eps, 'p', w); Sq = oriented_sum(pw, sw, k, l, lines, eps, 'q', w)
                        n += 1
                        if Sp % p**(4*k-2*j) == 0 and Sq % q**(4*l-2*h) == 0: good += 1
                        Sp1 = oriented_sum(pw, sw, k, l, lines, eps, 'p'); Sq1 = oriented_sum(pw, sw, k, l, lines, eps, 'q')
                        ctrl_n += 1
                        if I != 0 and (Sp1 % p**(4*k-2*j) == 0 or Sq1 % q**(4*l-2*h) == 0): ctrl += 1
print("planted (weighted) solutions:", n, " with both divisibilities:", good, " (skipped supports/patterns:", skipped, ")")
print("control, weights (1,1,1), relation not zero:", ctrl_n, " with one of the two divisibilities:", ctrl)
ok = n == good and n > 10000
print("# matches" if ok else "# DIFFERS")
