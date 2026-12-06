"""Written by an AI model, not read by a person.

CK2_h1.py (hostile review of Theorem M2-U, items 3 (per ratio) and 5): hypothesis (H1) in practice, and the finite
list checked ratio by ratio in exact rational arithmetic.  Run from the repository root after CK2_table.py
(about 2 minutes):

    python3 -I experiments/research-pairing/moonshot_m2_check/CK2_h1.py

Needs cypari2.  Imports nothing from the repository.

Part S (30 ratios: 15 of each type with PARI rank bound 1, spread over r <= 120).  With P = G (square type) or
P = R (twice-square type; R the explicit half of Gd, CK2_algebra.py A4):
  S1  torsion: gcd of #E(F_q) over the good primes 5 <= q < 400 is 4, so E(Q)_tors = E[2] (the reduction is injective
      on torsion prime to q; 4 divides the order because E[2] is rational).
  S2  l = 2: P is not in 2E(Q) + E[2]: the class of P in (Q*/Q*^2)^3 (x - e_i, with the usual replacement at
      x = e_i) is none of the four classes of E[2].  (Injectivity of the 2-descent map on E(Q)/2E(Q): quoted.)
  S3  l = 3, 5, 7, 11, 13, 17, 19: a good prime q with l || #E(F_q) and (#E(F_q)/l) P != O mod q.  Then P is not
      in l E(Q) + E[2] (the map Q -> (N/l) Q mod q kills l E(Q) and E[2]).  Search over q < 20000.
  Reported: the number of ratios where each test succeeds; then the same for ALL ratios with rank bound 1
  (part S-all; 1,835 expected).  What this does NOT give: saturation at l > 19 (that
  needs a lower bound for the height, as ea_dm.py does), and the rank bound itself is PARI's ellrank, not the
  repository's exact descent.
Part D (every ratio with rank bound 1 and r <= 120, from CK2_table.jsonl; 1,835 expected).  Exact rationals
  (PARI ellmul over Q on the integral model): for the 7 pairs (a, a') (square type, multiples of G) and the 17
  pairs (b, b') (twice-square type, multiples of Gd): X(aG) X(a'G) != c^2.  Also: for which odd a <= 11
  (resp. b <= 12) is X/c a non-zero rational square (i.e. aG = phi1(t) for a rational t)?  Expected: a = 1 only
  (t = 1), resp. none (b >= 1).
  This is the specialisation of the 24 polynomials at the actual ratios: an identity or a rational root of F
  at one of these ratios would show up here.
Last line "# matches" if S1-S3 succeed at all 30 ratios and part D finds no equality.
"""
import sys, json
from math import gcd
from pathlib import Path
import cypari2
HERE = Path(__file__).resolve().parent
pari = cypari2.Pari(); pari.allocatemem(600 * 10 ** 6, silent=True)
sys.set_int_max_str_digits(0)
ok = True
rows = [json.loads(l) for l in open(HERE / 'CK2_table.jsonl')]
LSQ = [(a, b) for a in range(1, 14, 2) for b in range(1, a, 2) if a * a - b * b < 48]
LTW = [(a, b) for a in range(1, 14) for b in range(1, a) if a * a - b * b < 24]
assert len(LSQ) == 7 and len(LTW) == 17


def setup(d):
    m, n, typ = d['m'], d['n'], d['typ']; k = d['r'] ** 2 + d['s'] ** 2
    S = m * m + n * n; c = 2 * S * m * m * n * n
    e = [-c, -2 * S * m ** 4, -2 * S * n ** 4]
    ai = [0, -(e[0] + e[1] + e[2]), 0, e[0] * e[1] + e[0] * e[2] + e[1] * e[2], -e[0] * e[1] * e[2]]
    if typ == 'sq':
        P = (c, 2 * c * k ** 3); half = P
    else:
        P = (0, 2 * c * m * n * k)
        s1, s2, s3 = 2 * k * m * n, 2 * k * m * m, 2 * k * n * n
        half = (s1 * s2 + s1 * s3 + s2 * s3, (s1 + s2) * (s1 + s3) * (s2 + s3))
    for (x, y) in (P, half):
        assert y * y == (x - e[0]) * (x - e[1]) * (x - e[2])
    return c, e, ai, P, half


def core(x):
    return int(pari.core(x))


def cls(x, e):
    out = []
    for i in range(3):
        if x == e[i]:
            j, k = [u for u in range(3) if u != i]
            out.append(core((e[i] - e[j]) * (e[i] - e[k])))
        else:
            out.append(core(x - e[i]))
    return tuple(out)


# ---------------------------------------------------------------- part S
sel = []
for typ in ('sq', 'tw'):
    R1 = [d for d in rows if d['typ'] == typ and d['hi'] == 1]
    sel += [R1[(i * len(R1)) // 15 + 3] for i in range(15)]
PR = [3, 5, 7, 11, 13, 17, 19]


def sat(d):
    c, e, ai, P, half = setup(d)
    D = 16 * ((e[0] - e[1]) * (e[0] - e[2]) * (e[1] - e[2])) ** 2
    out = {}
    g = 0
    for q in pari.primes([5, 400]):
        q = int(q)
        if D % q == 0:
            continue
        g = gcd(g, int(pari.ellcard(pari.ellinit(ai, q))))
    out['tors'] = g == 4
    tcls = {(1, 1, 1)} | {cls(e[i], e) for i in range(3)}
    out[2] = cls(half[0], e) not in tcls
    out['neg'] = (d['typ'] == 'sq') or (cls(P[0], e) == (1, 1, 1))      # negative control: Gd = 2R has the trivial class
    todo = set(PR)
    for q in pari.primes([5, 20000]):
        if not todo:
            break
        q = int(q)
        if D % q == 0:
            continue
        Eq = pari.ellinit(ai, q)
        N = int(pari.ellcard(Eq))
        for l in list(todo):
            if N % l or (N // l) % l == 0:
                continue
            Qm = pari.ellmul(Eq, [pari.Mod(half[0], q), pari.Mod(half[1], q)], N // l)
            if len(Qm) == 2:                      # not the point at infinity [0]
                todo.discard(l)
    for l in PR:
        out[l] = l not in todo
    return out


ALL1 = [d for d in rows if d['hi'] == 1]
RES = {(d['r'], d['s'], d['typ']): sat(d) for d in ALL1}
for label, grp in (('S', sel), ('S-all', ALL1)):
    cnt = {key: sum(1 for d in grp if RES[(d['r'], d['s'], d['typ'])][key]) for key in ['tors', 2] + PR}
    N0 = len(grp)
    if label == 'S':
        print('S. 30 ratios (r, s, type): %s' % [(d['r'], d['s'], d['typ']) for d in sel])
    else:
        print('S-all. the same three tests at every ratio with rank bound 1, r <= 120 (%d ratios):' % N0)
    print('%s1. gcd of #E(F_q), good q < 400, equals 4 (torsion = E[2]): %d of %d' % (label, cnt['tors'], N0))
    print('%s2. G (resp. R) not in 2E(Q) + E[2] (2-descent class not a torsion class): %d of %d' % (label, cnt[2], N0))
    print('%s3. G (resp. R) not in l E(Q) + E[2], certified by a prime q < 20000: %s' % (label, ', '.join('l = %d: %d of %d' % (l, cnt[l], N0) for l in PR)))
    ok = ok and cnt['tors'] == N0 and cnt[2] == N0 and all(cnt[l] == N0 for l in PR)
neg = sum(1 for d in ALL1 if d['typ'] == 'tw' and RES[(d['r'], d['s'], d['typ'])]['neg'])
print('S-all2, negative control: the class of Gd = 2R is trivial (the test of S2 calls it divisible) at %d of %d twice-square ratios' % (neg, sum(1 for d in ALL1 if d['typ'] == 'tw')))
ok = ok and neg == sum(1 for d in ALL1 if d['typ'] == 'tw')

# ---------------------------------------------------------------- part D
for typ, LST in (('sq', LSQ), ('tw', LTW)):
    R1 = [d for d in rows if d['typ'] == typ and d['hi'] == 1]
    need = sorted({a for pr in LST for a in pr})
    eq = 0; sqmult = {}; ntest = 0
    for d in R1:
        c, e, ai, P, half = setup(d)
        E = pari.ellinit(ai)
        X = {a: pari.ellmul(E, P, a)[0] for a in need}
        for (a, b) in LST:
            ntest += 1
            if X[a] * X[b] == c * c:
                eq += 1; print('EQUALITY', d['r'], d['s'], typ, a, b)
        for a in need:
            q = X[a] / c
            if q > 0 and pari.issquare(q):
                sqmult[a] = sqmult.get(a, 0) + 1
    print('D. %s: %d ratios with rank bound 1; X(aP) X(a\'P) = c^2 for a listed pair: %d of %d tests; multiples a with X(aP)/c a non-zero square: %s' % (
        typ, len(R1), eq, ntest, sqmult if sqmult else 'none'))
    ok = ok and eq == 0 and (sqmult == {1: len(R1)} if typ == 'sq' else not sqmult)
print('# matches' if ok else '# DIFFERS')
