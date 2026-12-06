"""Written by an AI model (z23), not read by a person.
Reads the output of brute4 (m n u v of four-form solutions) and checks: the four forms are squares (exact), whether
the point is trivial (t in {0, +-1, oo}), the ratio is exceptional, Cand non-empty on both sides, delta08 in Cand,
deltaLU (from the partner point) in Cand(partner); also the five-form condition F4 = 2C(u^2+v^2) square.
usage: python3 -I z23_brute_check.py FILE..."""
import sys, math, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z
c = collections.Counter(); odd = []
ratios = set()
for fn in sys.argv[1:]:
    for l in open(fn):
        m, n, u, v = map(int, l.split())
        for (uu, vv) in ((u, v), (-u, v)):
            F = Z.four_forms(m, n, uu, vv)
            assert all(Z.is_square(x) and x > 0 for x in F)
            c['solutions (with the sign of u)'] += 1
            ratios.add((m, n))
            triv = (uu, vv) in ((1, 1), (-1, 1), (0, 1))
            c['trivial t'] += triv
            c['ratio exceptional'] += Z.exceptional(m, n)
            if not Z.h2(m, n):
                c['ratio without H2 (impossible)'] += 1; odd.append((m, n, uu, vv)); continue
            K, KP = Z.cand(m, n), Z.cand(*Z.partner(m, n))
            t = Z.tuple_of_point(m, n, uu, vv)
            M, N = Z.partner(m, n); U, V = uu + vv, uu - vv; g = math.gcd(U, V); U //= g; V //= g
            tp = Z.tuple_of_point(M, N, U, V)
            ok = Z.delta08(m, n, t) in K and Z.delta08(M, N, tp) in KP
            c['delta08, deltaLU in Cand'] += ok
            if not ok or not triv:
                odd.append((m, n, uu, vv, t, K, KP))
            C = m * m + n * n
            c['also F4 square (five-form)'] += Z.is_square(2 * C * (uu * uu + vv * vv))
print('distinct ratios:', len(ratios), dict(c))
print('non-trivial or failing:', odd[:20], len(odd))
