# Written by an AI model (REV09-T), not read by a person.
# Independent check of tier_c_w2 Theorem 1 (E_08's 2-Selmer matrix rule): own implementation of the rule from the
# text of Theorem 1, compared with PARI 2.17 `ellrank` (dim Sel2 = 2 + R + s) on the Jacobian of y^2 = F0 F8 built by
# PARI's `ellfromeqn` (so E_08 ~= L is also exercised), on a new sample: all m <= 80 and 600 random ratios m < 10^6
# (seed 20261205). Negative control: the rule without its fourth equation (4 | mn) must disagree somewhere.
import random, sys, cypari2
from math import gcd
pari = cypari2.Pari(); pari.allocatemem(10**9)
def leg(r, l):  # additive Legendre symbol: 0 if r is a nonzero square mod l
    return 0 if pow(r % l, (l - 1) // 2, l) == 1 else 1
def odd_primes(n):
    return [int(p) for p in pari.factor(abs(n))[0] if int(p) != 2] if abs(n) > 1 else []
def rank2(rows, ncols):
    basis = []  # rows as int bitmasks; gaussian elimination
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r: basis.append(r)
    return len(basis)
def rule(m, n, drop4=False):
    a, b = m*m - n*n, m*m + n*n
    P = odd_primes(m*n); Q = odd_primes(b)
    S1 = [s for s in odd_primes(a) if s % 4 == 1]
    eps = 1 if (m*n) % 4 == 0 else 0
    # unknown order: [gamma'] (if eps) + x_q + z_p + y_s; beta is free (contributes +1)
    idx = {}; k = 0
    if eps: idx['g'] = k; k += 1
    for q in Q: idx[('x', q)] = k; k += 1
    for p in P: idx[('z', p)] = k; k += 1
    for s in S1: idx[('y', s)] = k; k += 1
    rows = []
    for p in P:
        r = 0
        for q in Q: r |= leg(q, p) << idx[('x', q)]
        for s in S1: r |= leg(s, p) << idx[('y', s)]
        rows.append(r)
    for q in Q:
        r = 0
        if eps: r |= leg(2, q) << idx['g']
        for p in P: r |= leg(p, q) << idx[('z', p)]
        for s in S1: r |= leg(s, q) << idx[('y', s)]
        rows.append(r)
    for s in S1:
        r = 0
        for q in Q: r |= leg(q, s) << idx[('x', q)]
        if eps: r |= leg(2, s) << idx['g']
        for p in P: r |= leg(p, s) << idx[('z', p)]
        rows.append(r)
    if eps and not drop4:
        r = 0
        for q in Q:
            if q % 8 == 5: r |= 1 << idx[('x', q)]
        for s in S1:
            if s % 8 == 5: r |= 1 << idx[('y', s)]
        rows.append(r)
    N = 1 + k
    return N - rank2(rows, k)
def pari_sel(m, n):
    E = pari.ellinit(pari.ellfromeqn(pari(f'y^2 - ({m}^2 + {n}^2*x^2)*({n}^2 + {m}^2*x^2)')))
    E = pari.ellminimalmodel(E)
    # sanity: E_08 ~= L: same j-invariant and isomorphic over Q (ellisomat-free check: compare minimal models)
    L = pari.ellminimalmodel(pari.ellinit([0, -((m*m - n*n)**2 + (m*m + n*n)**2), 0, (m*m - n*n)**2*(m*m + n*n)**2, 0]))
    iso = list(E[:5]) == list(L[:5])
    res = pari.ellrank(E)
    return 2 + int(res[1]) + int(res[2]), iso
random.seed(20261205)
pairs = [(m, n) for m in range(2, 81) for n in range(1, m) if gcd(m, n) == 1 and (m - n) % 2 == 1]
while len(pairs) < len([0 for m in range(2, 81) for n in range(1, m) if gcd(m, n) == 1 and (m - n) % 2 == 1]) + 600:
    m = random.randrange(1000, 10**6); n = random.randrange(1, m)
    if gcd(m, n) == 1 and (m - n) % 2 == 1: pairs.append((m, n))
mism = 0; noniso = 0; dist = {}; neg_caught = 0; neg_tested = 0
for (m, n) in pairs:
    d_rule = rule(m, n)
    d_pari, iso = pari_sel(m, n)
    if not iso: noniso += 1
    if d_rule != d_pari:
        mism += 1; print('MISMATCH', m, n, d_rule, d_pari)
    dist[d_rule] = dist.get(d_rule, 0) + 1
    if (m * n) % 4 == 0:
        neg_tested += 1
        if rule(m, n, drop4=True) != d_pari: neg_caught += 1
print(f'ratios {len(pairs)}; rule vs PARI ellrank mismatches: {mism}; dims: {dict(sorted(dist.items()))}')
print(f'minimal model of ellfromeqn(F0 F8) equal to that of L: {len(pairs) - noniso}/{len(pairs)}')
print(f'negative control (drop the 4|mn equation): disagrees on {neg_caught}/{neg_tested} ratios with 4|mn')
print('RESULT', 'PASS' if mism == 0 and noniso == 0 and neg_caught > 0 else 'FAIL')
