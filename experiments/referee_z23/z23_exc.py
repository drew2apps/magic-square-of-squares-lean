"""Written by an AI model (z23), not read by a person.

Falsification test of Theorem E on actual rational points: every exceptional ratio (m^2+n^2 a square or twice a
square) has four-form solutions (t = +-1, resp. t = 0, oo), so Cand must be non-empty on it and on its partner, and the
delta08 of each trivial point must lie in Cand. Also: mutated (deliberately wrong) variants of Cand must be caught.
usage: python3 -I z23_exc.py X   (legs <= X)"""
import sys, math, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z

X = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
c = collections.Counter()
ratios = set()
for p in range(2, math.isqrt(2 * X) + 2):
    for q in range(1, p):
        if (p - q) % 2 == 0 or math.gcd(p, q) != 1:
            continue
        a, b = p * p - q * q, 2 * p * q
        m, n = max(a, b), min(a, b)
        if m <= X:
            ratios.add((m, n))            # square type
        M, N = a + b, abs(a - b)
        if M <= X:
            ratios.add((M, N))            # twice-square type (partner of a square type)
muts = ['v2flip', 'mod8plus', 'q3', 'free35', 'noq']
bad = []
for (m, n) in sorted(ratios):
    assert Z.exceptional(m, n) and Z.h2(m, n), (m, n)
    C = m * m + n * n
    sq = math.isqrt(C) ** 2 == C
    c['square type' if sq else 'twice-square type'] += 1
    pts = [(1, 1), (1, -1)] if sq else [(0, 1), (1, 0)]
    K = Z.cand(m, n)
    KP = Z.cand(*Z.partner(m, n))
    c['Cand non-empty on ratio and partner'] += bool(K) and bool(KP)
    for (u, v) in pts:
        F = Z.four_forms(m, n, u, v)
        assert all(Z.is_square(x) and x > 0 for x in F), (m, n, u, v, F)
        t = Z.tuple_of_point(m, n, u, v)
        d08 = Z.delta08(m, n, t)
        M, N = Z.partner(m, n)
        U, V = u + v, u - v
        g = math.gcd(U, V); U //= g; V //= g
        tp = Z.tuple_of_point(M, N, U, V)
        dLU = Z.delta08(M, N, tp)
        # unscaled partner (m+n, m-n) at (u+v, u-v): gamma0' = gammaL, gamma8' = conj(gammaU), so (d0', d8') = (dL, dU)
        tq = Z.tuple_of_point(m + n, m - n, u + v, u - v)
        c['partner (d0,d8) = (dL,dU)'] += (tq[0], tq[1]) == (t[2], t[3])
        c['points'] += 1
        ok = d08 in K and dLU in KP
        c['delta08 in Cand and deltaLU in Cand(partner)'] += ok
        if not ok:
            bad.append((m, n, u, v, t, d08, K, dLU, KP))
    for mu in muts:
        c['mutation %s excludes this exceptional ratio' % mu] += Z.theorem_E(m, n, mu)
print('legs <= %d: %d exceptional ratios' % (X, len(ratios)))
for k, v in sorted(c.items()):
    print('  %s: %d' % (k, v))
print('failures:', bad[:10])
ok = not bad and c['Cand non-empty on ratio and partner'] == len(ratios) and c['partner (d0,d8) = (dL,dU)'] == c['points']
print('# matches' if ok else '# DIFFERS')
