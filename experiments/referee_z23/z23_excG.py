"""Written by an AI model (z23), not read by a person.
Theorem G on actual points: at a square-type exceptional ratio the points t = +-1 (uv != 0) are four-form solutions,
so by Lemma C1 their delta08 is the class of a rational point of E_08 and must lie in the radical of Theta on S'
(my implementation of formula (3)); likewise G must never cover an exceptional ratio. Mutation: Theta without its
second product must fail somewhere. usage: python3 -I z23_excG.py X"""
import sys, math, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z, z23_g as G
X = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
def theta_mut(A, B, C, d, b):
    s = 1
    for p in Z.fac(B):
        if p == 2:
            if (C + A) % 8 == 0: s *= G.hilbert(d, b, 2)
        elif (C + A) % p == 0: s *= G.hilbert(d, b, p)
    return s
c = collections.Counter(); bad = []
for p in range(2, math.isqrt(X) + 2):
    for q in range(1, p):
        if (p - q) % 2 == 0 or math.gcd(p, q) != 1: continue
        a, b = p*p - q*q, 2*p*q; m, n = max(a, b), min(a, b)
        if m > X: continue
        for (x, y) in ((m, n), Z.partner(m, n)):
            s = G.side(x, y); c['sides'] += 1; c['G or E covers a side (must be 0)'] += s[0] is not None
        A, B, C = G.triple08(m, n); S = G.sprime(A, B, C)
        for (u, v) in ((1, 1), (1, -1)):
            d = Z.delta08(m, n, Z.tuple_of_point(m, n, u, v))
            c['trivial points t = +-1'] += 1
            inS = d in S; c['delta08 in S\''] += inS
            rad = inS and all(G.theta(A, B, C, d, bb) == 1 for bb in S)
            c['delta08 in the radical'] += rad
            if not rad: bad.append((m, n, u, v, d))
            c['mutated Theta: delta08 in the radical'] += inS and all(theta_mut(A, B, C, d, bb) == 1 for bb in S)
print('square-type ratios with legs <= %d:' % X, dict(c)); print('failures', bad[:5])
print('# matches' if not bad and c['G or E covers a side (must be 0)'] == 0 else '# DIFFERS')
