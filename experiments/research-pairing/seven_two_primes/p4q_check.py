"""Written by an AI model, not read by a person.

The finite computation in the proof of Theorem P4 of SEVEN_TWO_PRIMES.md (e = p^4 q).  Exact; no PARI.
Run from the repository root (1 s):
    python3 -I experiments/research-pairing/seven_two_primes/p4q_check.py

(1) For (k, alpha) = (4, 3), e1 = +1 (cos-sin type): gcd(P, Pstar) is z^2 + z + 1 (e3 = +1) or z^2 - z + 1 (e3 = -1),
    and the cofactors P/G, Pstar/G have resultant +-1 (so the cofactor form U' has content 1 for every pi).
(2) The values of the cyclotomic forms: N_c = pi^4 + e3 pi^2 pibar^2 + pibar^4 equals (3m^2 - n^2)(m^2 - 3n^2) for
    e3 = +1 and (m^2 - 4mn + n^2)(m^2 + 4mn + n^2) for e3 = -1 (formal identities, checked on a grid), and
    U = N_c * U' with U' = X^6 - e3 X^5 Y + e3 X^3 Y^3 - e3 X Y^5 + Y^6 reduced ... (the script computes U' by exact
    division and checks U = N_c U' on a grid).
(3) |N_c| <= 11 with m > n > 0 coprime of opposite parity: the complete list (the factorisations of (2) make this a
    finite search: 3m^2 - n^2 <= 11 resp. m^2 + 4mn + n^2 <= 11).
(4) For each pi of the list and every prime q = 1 (mod 4) with N(pi)^4/2 <= q < N(pi)^4: is the relation
    eps_a Im G_a^2 + eps_b Im G_b^2 + eps_c Im G_c^2 = 0 solvable for the support (4,1),(4,-1),(3,+-1), any signs,
    either orientation of sigma?  Also, independently of the proof: all x1 + x2 = x3 among the 13 values of
    e = 5^4 q for every prime q = 1 (mod 4) below 5^8.
"""
import sys
from math import gcd
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "sunit_r2"))
import s7lib as L  # noqa: E402
from s2lib import x_table  # noqa: E402

ok = True
z = sp.symbols("z")
cof = {}
for e3 in (1, -1):
    P = sp.Poly(z ** 8 + e3 * z ** 7 + 1, z)
    Ps = sp.Poly(z ** 8 + e3 * z + 1, z)
    G = sp.gcd(P, Ps)
    Pq, r1 = sp.div(P, G)
    Psq, r2 = sp.div(Ps, G)
    res = int(sp.resultant(Pq, Psq))
    good = (G == sp.Poly(z ** 2 + e3 * z + 1, z)) and r1.is_zero and r2.is_zero and abs(res) == 1
    ok = ok and good
    cof[e3] = [(int(c), int(mon[0])) for mon, c in Pq.terms()]
    print("(1) e3 = %+d: gcd(P, P*) = %s, cofactor P/G = %s, Res(P/G, P*/G) = %d: %s"
          % (e3, G.as_expr(), Pq.as_expr(), res, good))

n2 = 0
for (m, n) in L.primitive_gauss(40):
    pi, pb = (m, n), (m, -n)
    for e3 in (1, -1):
        Nc = L.gadd(L.gadd(L.gpow(pi, 4), L.gscale(e3, L.gmul(L.gpow(pi, 2), L.gpow(pb, 2)))), L.gpow(pb, 4))
        pred = (3 * m * m - n * n) * (m * m - 3 * n * n) if e3 == 1 else (m * m - 4 * m * n + n * n) * (m * m + 4 * m * n + n * n)
        U = L.gadd(L.gadd(L.gpow(pi, 16), L.gpow(pb, 16)), L.gscale(e3, L.gmul(L.gpow(pi, 14), L.gpow(pb, 2))))
        Up = (0, 0)
        for c, i in cof[e3]:
            Up = L.gadd(Up, L.gscale(c, L.gmul(L.gpow(pi, 2 * i), L.gpow(pb, 2 * (6 - i)))))
        n2 += 1
        if not (Nc == (pred, 0) and U == L.gscale(pred, Up) and gcd(abs(Up[0]), abs(Up[1])) == 1):
            ok = False
print("(2) N_c is the stated product, U = N_c U', content of U' = 1: %d cases (pi, e3), all hold: %s" % (n2, ok))

small = []
for m in range(2, 12):
    for n in range(1, m):
        if gcd(m, n) != 1 or (m + n) % 2 == 0:
            continue
        v1 = (3 * m * m - n * n) * (m * m - 3 * n * n)
        v2 = (m * m - 4 * m * n + n * n) * (m * m + 4 * m * n + n * n)
        if abs(v1) <= 11:
            small.append((m, n, 1, v1))
        if abs(v2) <= 11:
            small.append((m, n, -1, v2))
print("(3) primitive (m, n), m > n > 0, with |N_c| <= 11 (3m^2 - n^2 <= 11 forces m <= 2; m^2 + 4mn + n^2 >= 13):",
      small)
if small != [(2, 1, 1, 11)]:
    ok = False

SIGNS = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]
tested = hits = 0
for (m, n, e3, v) in small:
    pi = (m, n)
    p = m * m + n * n
    for q in L.primes_1mod4(p ** 4):
        if q == p or 2 * q < p ** 4:
            continue
        sg = L.gauss_prime(q)
        for s in (sg, L.gconj(sg)):
            for c in ((3, 1), (3, -1)):
                vecs = [(4, 1), (4, -1), c]
                for eps in SIGNS:
                    tot = 0
                    for (al, be), e in zip(vecs, eps):
                        g = L.gmul(L.gmul(L.gpow(pi, 2 * (4 + al)), L.gpow(L.gconj(pi), 2 * (4 - al))),
                                   L.gmul(L.gpow(s, 2 * (1 + be)), L.gpow(L.gconj(s), 2 * (1 - be))))
                        tot += e * g[1]
                    tested += 1
                    hits += (tot == 0)
print("(4) pi = 2 + i: %d cases (q in [5^4/2, 5^4), orientation, third vector, signs) tested, solutions: %d" % (tested, hits))
allq = [q for q in L.primes_1mod4(5 ** 8) if q != 5]
h2 = 0
for q in allq:
    vals = sorted(abs(v) for v in x_table((2, 1), L.gauss_prime(q), 4, 1).values())
    st = set(vals)
    for a in range(len(vals)):
        for b in range(a, len(vals)):
            if vals[a] + vals[b] in st:
                h2 += 1
print("    independent: e = 5^4 q, all %d primes q = 1 (mod 4) below 5^8, all x1 + x2 = x3 among the %d values: %d"
      % (len(allq), len(vals), h2))
if hits or h2:
    ok = False
print("# matches" if ok else "# DIFFERS")
