# Written by an AI model, not read by a person.
"""End-to-end control of hgfix.solve_fixed: plant a solution by weighting the third line with the rational number
that makes the relation hold for a random (q, l) and a random configuration, then run solve_fixed (same code
path as the sweep; the prime q is supplied because the candidate lemma is for weights +-1 only, and is tested
separately in control.py) and require that the planted (q, l, configuration, signs) is among its solutions.
Run from the repository root: python3 -I experiments/research-pairing/hourglass_fixed_prime_power/control_e2e.py"""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hgfix import *
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113]
random.seed(11282026)
n = 0; good = 0; by_shape = {}
while n < 1500:
    p, q = random.sample(PR, 2); k = random.choice((1, 2, 3)); l = random.choice((1, 2, 3, 4))
    pi = gauss_prime(p); pw = [(1, 0)]
    for i in range(4*k): pw.append(gmul(pw[-1], pi))
    sg = random.choice((gauss_prime(q), gconj(gauss_prime(q))))
    sw = [(1, 0)]
    for i in range(4*l): sw.append(gmul(sw[-1], sg))
    c2a = configs_2a(k, l); c2b = configs_2b(k, l)
    shape = random.choice(('2a', '2b')) if c2b else '2a'
    lines = random.choice(c2a if shape == '2a' else c2b)
    eps = random.choice(EPS)
    xs = [xdev(p, k, pw, q, l, sw, m, nn) for (m, nn) in lines]
    lam = Fr(-(eps[0]*xs[0] + eps[1]*xs[1]), eps[2]*xs[2])
    if lam == 0: continue
    # skip plants where the weighted relation is an identity in sigma (possible only for weights other than +-1)
    coef3 = (lam.numerator, lam.denominator)
    sols, st = solve_fixed(p, k, coef3=coef3, qlist={q: l})
    hit = [s for s in sols if s[2] == q and s[3] == l and s[4] == sg and s[5] == lines and s[6] == eps]
    ident = all(relation(p, k, pw, q, l, [gpow(t, i) for i in range(4*l+1)], lines, eps, coef3) == 0
                for t in [gauss_prime(r) for r in PR if r not in (p, q)][:3])
    if ident: continue
    n += 1; good += bool(hit)
    key = shape + (' n=0' if any(nn == 0 for (_, nn) in lines) else '') + (' all|n|=l' if all(abs(nn) == l for (_, nn) in lines) else '')
    by_shape[key] = by_shape.get(key, [0, 0]); by_shape[key][0] += 1; by_shape[key][1] += bool(hit)
print("planted", n, "found by solve_fixed", good)
for kk in sorted(by_shape): print("  ", kk, by_shape[kk])
print("# matches" if good == n else "# DIFFERS")
