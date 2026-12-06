"""z42: the local test at 2, by exhaustive enumeration with z42_local (own code).  Written by an AI model (z42), not
read by a person.  Experiment.
Part 1: the facts about Q_2(i) used (unit squares mod pi^5; rational classes; Hensel stability mod 2^j, j = 3..7;
        cls2 against a list of all squares modulo 2^7).
Part 2: every primitive (m0, n0) mod 2^N (N = 4: all pairs, not only projective representatives) against every
        primitive (u, v) mod 2^N; tau+ = (2,1,1,7), tau- = (2,1,14,2); the full allowed set over the 4^4 rational
        label tuples; dependence on (m0 : n0) mod 8.  N = 5, 6 on projective representatives."""
import sys, random
from itertools import product
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z42_local as Z

def part1():
    print('unit squares mod pi^5:', Z.SQ5)
    print('rational classes 1,2,3,6:', Z.RAT2, 'distinct:', len(set(Z.RAT2.values())) == 4)
    for d, e in ((5, 3), (7, 1), (14, 2), (-1, 1), (-3, 3), (10, 6), (-2, 2)):
        assert Z.cls2((d, 0), 10**6) == Z.RAT2[e], (d, e)
    print('5~3, 7~1, 14~2, -1~1, -3~3, 10~6, -2~2: ok')
    # Hensel stability: every unit whose residue mod pi^5 is a unit square is a square modulo 2^j
    for j in range(3, 8):
        M = 2**j
        sq = {((x * x - y * y) % M, (2 * x * y) % M) for x in range(M) for y in range(M)}
        bad = 0; units = 0
        for x in range(M):
            for y in range(M):
                if (x + y) % 2 == 0: continue
                units += 1
                a = Z._canon5(x, y) in [Z._canon5(*s) for s in Z.SQ5]
                b = (x, y) in sq
                bad += a != b
        print('mod 2^%d: %d units, square mod 2^%d <=> residue mod pi^5 in SQ5: %d disagreements' % (j, units, j, bad))
        assert bad == 0
    # cls2 against squares modulo 2^7
    M = 2**7; sq = {((x * x - y * y) % M, (2 * x * y) % M) for x in range(M) for y in range(M)}
    rnd = random.Random(42); tested = bad = 0
    for _ in range(20000):
        z = (rnd.randrange(-10**6, 10**6), rnd.randrange(-10**6, 10**6))
        if z == (0, 0): continue
        c = Z.cls2(z, 14)                     # z known exactly; use precision pi^14 = 2^7
        for d in (1, 2, 3, 6):
            dz = (d * z[0], d * z[1])
            # valuation of dz at pi
            x, y = dz; w = 0
            while (x + y) % 2 == 0 and w < 20: x, y = (x + y) // 2, (y - x) // 2; w += 1
            if w > 8: continue                 # the list mod 2^7 decides only for small valuation
            tested += 1
            is_sq_mod = ((dz[0] % M, dz[1] % M) in sq)
            mine = (c is not None and c == Z.RAT2[d])
            bad += is_sq_mod != mine
    print('cls2 against all squares mod 2^7: %d (z, d) tested, %d disagreements' % (tested, bad))
    assert bad == 0

TAUP, TAUM = (2, 1, 1, 7), (2, 1, 14, 2)

def run(N, reps):
    L = Z.Two(N); uvs = Z.primitive_pairs(2, N)
    labels = [Z.RAT2[d] for d in (1, 2, 3, 6)]
    names = {Z.RAT2[d]: d for d in (1, 2, 3, 6)}
    alltuples = list(product(labels, repeat=4))
    tp = tuple(L.rat(d) for d in TAUP); tm = tuple(L.rat(d) for d in TAUM)
    res = {}
    for (m0, n0) in reps:
        obs = sorted(set(Z.disc_obs(L, m0, n0, u, v) for u, v in uvs), key=repr)
        st = {}
        for t in alltuples:
            st[t] = Z.status(obs, tuple((x,) for x in t))
        und = sum(1 for s in st.values() if s == '?')
        allowed = frozenset(tuple(names[x] for x in t) for t, s in st.items() if s == 'pass')
        res[(m0, n0)] = (Z.status(obs, tp), Z.status(obs, tm), und, allowed)
    return res

T3 = {1: 3, 3: 1, 2: 6, 6: 2}
def orb(ts): return frozenset(set(ts) | {tuple(T3[x] for x in t) for t in ts})
EXPECTED = {('r', 0): orb([(2, 1, 1, 1), (2, 1, 2, 2)]), ('r', 4): orb([(2, 1, 1, 1), (2, 1, 2, 2)]),
            ('s', 0): orb([(1, 2, 1, 1), (1, 2, 2, 2)]), ('s', 4): orb([(1, 2, 1, 1), (1, 2, 2, 2)]),
            ('r', 1): orb([(1, 1, 2, 1), (2, 2, 2, 1)]), ('r', 7): orb([(1, 1, 1, 2), (2, 2, 1, 2)])}
OK = [True]
def report(N, res):
    bad = 0; und = 0; by8 = {}
    for (m0, n0), (sp, sm, u, al) in res.items():
        rule = 'pass' if m0 % 4 == 0 else 'fail'
        if sp != rule or sm != rule: bad += 1; print('  LL-2 MISMATCH', N, m0, n0, sp, sm)
        und += u > 0
        # class of (m0 : n0) mod 8, projectively: normalise
        if n0 % 2: k = ('r', m0 * pow(n0, -1, 8) % 8)
        else: k = ('s', n0 * pow(m0, -1, 8) % 8)
        by8.setdefault(k, set()).add(al)
    print('N = %d: %d ratio classes; tau+/tau- against "4 | m": %d mismatches; classes with an undecided tuple: %d'
          % (N, len(res), bad, und))
    nonuni = [k for k, s in by8.items() if len(s) > 1]
    table_ok = not nonuni and all(next(iter(s)) == EXPECTED.get(k, frozenset()) for k, s in by8.items())
    print('  table equal to LOCAL_LAW section 6 at 2 (with the orbit of the unit 3): %s' % table_ok)
    OK[0] &= table_ok and bad == 0 and und == 0
    print('  allowed set depends only on (m:n) mod 8: %s (%d classes mod 8; non-uniform: %s)' % (not nonuni, len(by8), nonuni))
    return by8

if __name__ == '__main__':
    part1()
    reps4 = Z.primitive_pairs(2, 4)            # every primitive pair, not only projective representatives
    r4 = run(4, reps4); by8 = report(4, r4)
    for k in sorted(by8):
        (al,) = by8[k] if len(by8[k]) == 1 else (None,)
        print('   ', k, sorted(al) if al is not None else 'NON-UNIFORM')
    for N in (5, 6):
        rN = run(N, Z.proj_reps(2, N)); byN = report(N, rN)
        same = all(byN[k] == by8[k] for k in by8) and set(byN) == set(by8)
        print('  tables at N = %d equal to those at N = 4: %s' % (N, same)); OK[0] &= same
    # levels 1..3 for the record
    for N in (1, 2, 3):
        rN = run(N, Z.proj_reps(2, N))
        print('N = %d: classes with tau+ undecided: %d of %d' % (N, sum(1 for v in rN.values() if v[0] == '?'), len(rN)))
    print('# matches' if OK[0] else '# DIFFERS'); sys.exit(0 if OK[0] else 1)
