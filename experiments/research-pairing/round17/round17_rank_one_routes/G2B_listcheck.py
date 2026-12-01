"""Written by an AI model, not read by a person.

G2B_listcheck.py: the finite lists of G2B-2, G2B-3, G2B-4 evaluated ratio by ratio, in exact rational arithmetic,
at every pair of the data files where PARI's rank bound for the route's curve is 1 (a second check of the
polynomial computations of G2B_sections.py, which are done once over Q(T)).  Run from the repository root:

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_listcheck.py > .../G2B_listcheck.txt

W :  m^2 X4 = n^2 X2,  m^2 X2 = n^2 X4,  X2 X4 = m^4,  X2 X4 = n^4       (X_j = X(j G_W))
B+, B-:  X(b Q0) X(b' Q0) = c^2 for the 13 pairs b > b' >= 1, b^2 - b'^2 < 20
D :  X(a G) + X(a' G) = A for the 13 pairs a > a' >= 1, a^2 - a'^2 < 20
Also for V (G2B-1 needs no list; this is a look at what the theorem excludes): for odd a = 3, 5, 7, 9 the point
a G is phi_1(t_a) with t_a rational and F0(t_a), F4(t_a) squares (asserted); the "equation" is: F8(t_a) is a square.
Printed: the number of (curve, equation) tests and the number of equations that hold (must be 0).
Needs cypari2 and the data files G2B_ranks_data/K_*.jsonl.  Deterministic.  About 2 minutes.
"""
print('Written by an AI model, not read by a person.')
import sys
import json
from fractions import Fraction as Fr
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2B_lib as G  # noqa: E402
import G2B_routes as RT  # noqa: E402
pari = G.pari
rows = {}
for f in sorted((HERE / 'G2B_ranks_data').glob('K_*.jsonl')):
    for line in f.read_text().splitlines():
        j = json.loads(line); rows[(j['r'], j['s'])] = j
ok = True
LIST = RT.pair_list('any', 19.999)
for name in ('W', 'B+', 'B-', 'D', 'V'):
    curves = tests = holds = 0
    for (r, s), row in sorted(rows.items()):
        if row[name].get('hi') != 1:
            continue
        curves += 1
        R = RT.route(name, r, s)
        m, n = R['mn']
        a2, a4, a6 = R['E']
        E = pari.ellinit([0, a2, 0, a4, a6])
        P = [pari(Fr(R['G'][0]).numerator) / Fr(R['G'][0]).denominator, pari(Fr(R['G'][1]).numerator) / Fr(R['G'][1]).denominator]
        if name == 'W':
            X2 = pari.ellmul(E, P, 2)[0]; X4 = pari.ellmul(E, P, 4)[0]
            eqs = [m * m * X4 - n * n * X2, m * m * X2 - n * n * X4, X2 * X4 - m ** 4, X2 * X4 - n ** 4]
        elif name == 'V':
            # a odd: a G has the class of G, so X(a G) = 2 n^2 t^2 with t rational and F0(t), F4(t) squares (the
            # points of y^2 = F0 F4); G2B-1 says F8(t) is then not a square unless a = 1.  eq = 0 iff F8(t_a) is a square.
            eqs = []
            for a in (3, 5, 7, 9):
                q = pari.ellmul(E, P, a)[0] / (2 * n * n)
                assert q > 0 and pari.issquare(q), 'X(aG)/(2 n^2) is not a square'
                F0 = m * m + n * n * q; F8 = n * n + m * m * q
                assert pari.issquare(F0) and pari.issquare(2 * (q + 1)), 'F0 or F4 not a square at t_a'
                eqs.append(0 if pari.issquare(F8) else 1)
        else:
            X = {}
            Q = P
            X[1] = P[0]
            for a in range(2, 11):
                Q = pari.elladd(E, Q, P); X[a] = Q[0]
            if name == 'D':
                eqs = [X[a] + X[b] - R['A'] for (a, b) in LIST]
            else:
                c = n * n * (pari(m * m + n * n) / 2) ** 2
                eqs = [X[a] * X[b] - c * c for (a, b) in LIST]
        tests += len(eqs); holds += sum(1 for e in eqs if e == 0)
    print('%-2s: %d curves of rank bound 1, %d (curve, equation) tests, equations that hold: %d' % (name, curves, tests, holds))
    ok = ok and holds == 0 and curves > 0
print('# matches' if ok else '# DIFFERS')
