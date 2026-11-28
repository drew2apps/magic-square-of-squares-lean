"""Written by an AI model (z23), not read by a person.
Three-form solutions (F0, F8, L squares; U not imposed) from brute3: at an H2 ratio, Theorem E's ratio side uses only
F0, F8 and L, so Cand(m, n) must be non-empty and delta08 must lie in it. Also counts non-trivial points."""
import sys, math, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z
c = collections.Counter(); bad = []; nontriv = collections.Counter()
for l in open(sys.argv[1]):
    m, n, u, v = map(int, l.split())
    F0, F8, L, U = Z.four_forms(m, n, u, v)
    assert Z.is_square(F0) and Z.is_square(F8) and Z.is_square(L) and L > 0
    c['three-form points'] += 1
    c['U square too'] += Z.is_square(U)
    c['exceptional ratio'] += Z.exceptional(m, n)
    triv = (u, v) in ((1, 1), (-1, 1), (0, 1))
    if not triv: nontriv[(m, n)] += 1
    if not Z.h2(m, n):
        c['not H2'] += 1; continue
    c['H2'] += 1
    t = Z.tuple_of_point(m, n, u, v)
    K = Z.cand(m, n)
    ok = Z.delta08(m, n, t) in K
    c['delta08 in Cand(m,n)'] += ok
    if not ok: bad.append((m, n, u, v, t, K))
    c['non-exceptional H2 ratio with a three-form point'] += not Z.exceptional(m, n)
print(dict(c)); print('ratios with non-trivial points:', len(nontriv), sorted(nontriv)[:15])
print('failures:', bad[:10], len(bad)); print('# matches' if not bad else '# DIFFERS')
