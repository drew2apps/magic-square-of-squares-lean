"""Written by an AI model, not read by a person.

M2c_uniform.py (third follow-up): Demjanenko-Manin on E_a made uniform in the ratio.  Run from the repository root:

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2c_uniform.py [sections | data]

E_a: Y^2 = (X + c)(X + 2 S m^4)(X + 2 S n^4), c = 2 S m^2 n^2, over Q(T), T = r/s; phi1 = (c t^2, .), phi2 = (c/t^2, .).
Square type (m, n) = (T^2 - 1, 2T), section G = (c, 2 c k^3) (t = 1), k = T^2 + 1.
Twice-square type (m, n) = (T^2 + 2T - 1, T^2 - 2T - 1), section Gd = (0, 2 c m n k) (t = 0); Gd = 2R, R a section.

Part "sections" (exact, over Q(T)):
  S1  the Shioda height <P, P> of G and of Gd from 4P (which meets every fibre in its identity component, the
      fibres being I_4 and I_0^*):  <P, P> = (2 chi + 2 (4P . O)) / 16,  chi = 4,  (Q . O) = half the number of
      poles of x(Q) on the minimal model, counted over P^1.
  S2  the X-coordinates of aG (a odd <= 11), resp. bGd (b <= 12), and for each pair of the lists
        square type:        (a, a') odd, a > a' >= 1, a^2 - a'^2 < 48
        twice-square type:  b > b' >= 1, b^2 - b'^2 < 24
      the polynomial F = numerator of X_a X_a' - c^2: that it is not zero, its degree, its rational roots T0, and
      for each root outside the bad fibres whether X_a(T0)/c(T0) is a rational square t^2 and what the five forms
      say at t (NR_lib.classify_t).
Part "data" (PARI floats; the bounds B, U are those of scripts/census/second_descent/exact_last_pair.height_bounds, i.e.
Silverman 1990, Theorem 1.1 doubled, recomputed here in floating point and checked against ea_dm.py's printed
value at (3111,560) and (3671,2551)):  for every pair r <= 120, both types, when PARI's upper bound for the rank is 1:
  K = (B + U + 2 log c) / hhat(G)  (resp. hhat(Gd)), the proved inequality B + U + 2 log c <= 82 log M + C
  (M = max(r, s); C = 32.08, resp. 47.3), hhat/log M, divisibility of G (resp. of R = Gd/2) by the primes <= 13
  modulo torsion.  The same for 300 further pairs with 120 < r <= 500 (every 160th pair) to see the trend of K.
Needs cypari2.  Deterministic.  "sections": about 10 minutes; "data": about 10 minutes.
"""
import sys
import json
from math import gcd, log
from fractions import Fraction as Fr
from pathlib import Path
import cypari2
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'nine_ratios_routes'))
import NR_lib  # noqa: E402
pari = cypari2.Pari()
pari.allocatemem(900 * 10 ** 6, silent=True)
pari.default('parisizemax', 1500 * 10 ** 6)
T = pari('T')
mode = sys.argv[1] if len(sys.argv) > 1 else 'sections'
ok = True


def family(typ):
    if typ == 'sq':
        m, n = T ** 2 - 1, 2 * T
    else:
        m, n = T ** 2 + 2 * T - 1, T ** 2 - 2 * T - 1
    k = T ** 2 + 1
    S = m * m + n * n; c = 2 * S * m * m * n * n
    e = [-c, -2 * S * m ** 4, -2 * S * n ** 4]
    ai = [-(e[0] + e[1] + e[2]), e[0] * e[1] + e[0] * e[2] + e[1] * e[2], -e[0] * e[1] * e[2]]
    P = [c, 2 * c * k ** 3] if typ == 'sq' else [pari(0) * T, 2 * c * m * n * k]
    return m, n, c, ai, P


def deg(f):
    if f == 0:
        return -1
    return int(pari.poldegree(f, T)) if f.type() == 't_POL' else 0


if mode == 'sections':
    LISTS = {'sq': [(a, b) for a in range(3, 12, 2) for b in range(1, a, 2) if a * a - b * b < 48],
             'tw': [(a, b) for a in range(2, 13) for b in range(1, a) if a * a - b * b < 24]}
    for typ in ('sq', 'tw'):
        m, n, c, ai, P = family(typ)
        E = pari.ellinit([0, ai[0], 0, ai[1], ai[2]])
        assert pari.ellisoncurve(E, P)
        # S1: Shioda height from 4P on the minimal model  y^2 = x^3 - 27 c4 x - 54 c6,  x = (36 X + 12 a2)/u^2
        c4 = E[9]; c6 = E[10]
        fa = pari.factor(pari.gcd(c4, c6)); u = pari(1)
        for i in range(len(fa[0])):
            g = fa[0][i]
            if g.type() == 't_POL' and deg(g) > 0:
                kk = min(int(pari.valuation(c4, g)) // 4, int(pari.valuation(c6, g)) // 6)
                u = u * g ** kk
        c4m = c4 / u ** 4; c6m = c6 / u ** 6
        N = max(-(-deg(c4m) // 4), -(-deg(c6m) // 6))
        Q4 = pari.ellmul(E, P, 4)
        x = (36 * Q4[0] + 12 * ai[0]) / u ** 2
        num = pari.numerator(x); den = pari.denominator(x)
        poles = deg(den) + max(0, deg(num) - deg(den) - 2 * N)
        assert poles % 2 == 0
        hh = Fr(2 * N + poles, 16)
        print('%s: chi = N = %d; (4P . O) = %d; Shioda height <P, P> = %s for P = %s' % (typ, N, poles // 2, hh, 'G' if typ == 'sq' else 'Gd'))
        if typ == 'tw':
            # Gd = (0, .) and -e_i = c, 2 S m^4, 2 S n^4 are the squares of s1 = 2 k m n, s2 = 2 k m^2, s3 = 2 k n^2
            k = T ** 2 + 1
            s1, s2, s3 = 2 * k * m * n, 2 * k * m * m, 2 * k * n * n
            assert s1 * s1 == c and s2 * s2 == 4 * k * k * m ** 4
            half = False
            for sg2 in (1, -1):
                for sg3 in (1, -1):
                    xr = s1 * sg2 * s2 + s1 * sg3 * s3 + sg2 * s2 * sg3 * s3
                    y2 = xr ** 3 + ai[0] * xr ** 2 + ai[1] * xr + ai[2]
                    if pari.issquare(y2):
                        yr = pari('(q)->my(y);issquare(q,&y);y')(y2)
                        D2 = pari.ellmul(E, [xr, yr], 2)
                        if D2[0] == P[0]:
                            half = True
            print('    Gd = 2R with R a section over Q(T) (explicit halving, checked by doubling): %s; <R, R> = %s' % (half, hh / 4))
            ok = ok and half
        # S2
        need = sorted({a for pr in LISTS[typ] for a in pr})
        X = {}
        for a in need:
            X[a] = pari.ellmul(E, P, a)[0]
        print('%s: degrees in T of X(aP) (numerator, denominator): %s' % (typ, {a: (deg(pari.numerator(X[a])), deg(pari.denominator(X[a]))) for a in need}))
        Dfac = pari.numerator(E.disc())
        allroots = {}
        for (a, b) in LISTS[typ]:
            F = pari.numerator(X[a] * X[b] - c * c)
            if F == 0:
                ok = False; print('%s (%d, %d): IDENTITY' % (typ, a, b)); continue
            F = F / pari.content(F)
            roots = [rr for rr in pari.nfroots(None, F)]
            info = []
            for t0 in roots:
                if pari.subst(Dfac, T, t0) == 0:
                    info.append('%s: bad fibre' % t0); continue
                r_, s_ = int(pari.numerator(t0)), int(pari.denominator(t0))
                mm = abs(int(pari.subst(m, T, t0) * s_ ** 2)); nn = abs(int(pari.subst(n, T, t0) * s_ ** 2))
                g = gcd(mm, nn); mm //= g; nn //= g
                q = pari.subst(X[a], T, t0) / pari.subst(c, T, t0)
                if q > 0 and pari.issquare(q):
                    tt = pari.sqrt(q) if False else pari('(q)->my(y);issquare(q,&y);y')(q)
                    tfr = Fr(int(pari.numerator(tt)), int(pari.denominator(tt)))
                    cl = NR_lib.classify_t(max(mm, nn), min(mm, nn), tfr)
                    info.append('%s: ratio (%d, %d), t^2 = X/c is a square, t = %s: five forms: %s' % (t0, max(mm, nn), min(mm, nn), tfr, cl))
                    if cl == 'SOLUTION':
                        print('SOLUTION FOUND', typ, a, b, t0, tfr)
                else:
                    info.append('%s: ratio (%d, %d), X/c not a square: no point' % (t0, max(mm, nn), min(mm, nn)))
                allroots.setdefault(str(t0), []).append((a, b))
            print('%s (%2d, %2d): F is not zero, degree %d, rational roots: %s' % (typ, a, b, deg(F), '; '.join(info) if info else 'none'))
            sys.stdout.flush()
        print('%s: the set Z of rational roots over all %d pairs: %s' % (typ, len(LISTS[typ]), sorted(allroots)))
    print('# matches' if ok else '# DIFFERS')
    sys.exit(0)

# ---------------------------------------------------------------------------------------------------- data


def curve(mm, nn, typ):
    S = mm * mm + nn * nn; c = 2 * S * mm * mm * nn * nn
    e = [-c, -2 * S * mm ** 4, -2 * S * nn ** 4]
    a2, a4, a6 = -(e[0] + e[1] + e[2]), e[0] * e[1] + e[0] * e[2] + e[1] * e[2], -e[0] * e[1] * e[2]
    E = pari.ellinit([0, a2, 0, a4, a6])
    if typ == 'sq':
        k = pari.sqrtint(S); P = [c, 2 * c * k ** 3]
    else:
        k = pari.sqrtint(S // 2); P = [0, 2 * c * mm * nn * k]
    # B + U + 2 log c: the formula of exact_last_pair.height_bounds, in floating point
    D = int(E.disc()); c4 = int(E[9]); b2 = 4 * a2
    j = Fr(c4 ** 3, D); jsize = max(abs(j.numerator), j.denominator)
    lp = lambda x: max(0.0, log(x))
    lg = lambda x: float(pari.log(pari(x) * pari('1.')))
    common = lg(abs(D)) / 6 + (lg(abs(j.numerator)) - lg(j.denominator) if abs(j) > 1 else 0.0) / 6 + max(0.0, lg(abs(b2)) - log(12)) + log(2)
    Bd = 2 * common + lg(jsize) / 12 + 1.946 + 2.14 + 2 * lg(c)
    return E, P, Bd


def analyse(r, s, typ):
    if typ == 'sq':
        mm, nn = r * r - s * s, 2 * r * s
    else:
        mm, nn = r * r + 2 * r * s - s * s, abs(r * r - 2 * r * s - s * s)
    E, P, Bd = curve(mm, nn, typ)
    red = pari('(E)->my(v);[ellminimalmodel(E,&v),v]')(E)
    Em = pari.ellinit(red[0]); Pm = pari.ellchangepoint(P, red[1])
    hi = int(pari.ellrank(Em)[1])
    if hi != 1:
        return None
    hG = float(pari.ellheight(Em, Pm))
    if typ == 'sq':
        div = [p for p in (3, 5, 7, 11, 13) if pari.ellisdivisible(Em, Pm, p)]
        if pari.ellisdivisible(Em, Pm, 2):
            div.append(2)
    else:
        R = pari('(E,P)->my(Q);if(ellisdivisible(E,P,2,&Q),Q,0)')(Em, Pm)
        assert R != 0
        div = [p for p in (3, 5, 7, 11, 13) if pari.ellisdivisible(Em, R, p)]
        tg = pari.elltors(Em)[2]
        tp = [pari('[0]'), tg[0], tg[1], pari.elladd(Em, tg[0], tg[1])] if len(tg) == 2 else [pari('[0]')] + list(tg)
        if any(pari.ellisdivisible(Em, pari.elladd(Em, R, Tt), 2) for Tt in tp):
            div.append(2)
    M = max(r, s)
    return {'K': Bd / hG, 'Bd': Bd, 'h': hG, 'div': div, 'M': M}


chk = curve(3111, 560, 'sq')[2]; chk2 = curve(3671, 2551, 'tw')[2]
print('# check against ea_dm.py: B + U + 2 log c = %.3f at (3111,560) (ea_dm.py: 301.160), %.3f at (3671,2551) (ea_dm.py: 315.601)' % (chk, chk2))
ok = ok and abs(chk - 301.160) < 0.01 and abs(chk2 - 315.601) < 0.01
CONST = {'sq': 32.08, 'tw': 47.3}; THR = {'sq': 48.0, 'tw': 24.0}; SLOPE = {'sq': 2.0, 'tw': 4.0}
pairs = [(r, s) for r in range(2, 121) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2 == 1]
big = [(r, s) for r in range(121, 501) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2 == 1][::160]
left25 = None
txt = (HERE / 'M2_closure_r120.txt').read_text()
import re
line = [l for l in txt.splitlines() if 'least upper bound' in l][0]
left25 = set([(int(a_), int(b_)) for a_, b_ in re.findall(r'\((\d+), (\d+), \d+\)', line)] + [(56, 5)])
for label, plist in (('r <= 120', pairs), ('sample 120 < r <= 500', big)):
    stats = {t: {'n': 0, 'Kmax': 0.0, 'Kmin': 1e9, 'viol': 0, 'div': 0, 'hyp': 0, 'dmin': 1e9, 'dmax': -1e9, 'bviol': 0, 'Kbig': []} for t in ('sq', 'tw')}
    covered = set()
    for (r, s) in plist:
        for typ in ('sq', 'tw'):
            A = analyse(r, s, typ)
            if A is None:
                continue
            st = stats[typ]; st['n'] += 1
            st['Kmax'] = max(st['Kmax'], A['K']); st['Kmin'] = min(st['Kmin'], A['K'])
            st['viol'] += A['K'] >= THR[typ]
            if A['K'] >= THR[typ]:
                st['Kbig'].append((r, s, round(A['K'], 1)))
            st['div'] += bool(A['div'])
            st['bviol'] += A['Bd'] > 82 * log(A['M']) + CONST[typ]
            d = A['h'] - SLOPE[typ] * log(A['M'])
            st['dmin'] = min(st['dmin'], d); st['dmax'] = max(st['dmax'], d)
            if A['K'] < THR[typ] and not A['div']:
                st['hyp'] += 1; covered.add((r, s))
    print('## %s: %d pairs' % (label, len(plist)))
    for typ in ('sq', 'tw'):
        st = stats[typ]
        print('%s: rank upper bound 1 at %d ratios; K in [%.2f, %.2f] (threshold %g): K >= threshold at %d %s; section divisible by a prime <= 13 modulo torsion at %d;' % (
            typ, st['n'], st['Kmin'], st['Kmax'], THR[typ], st['viol'], st['Kbig'][:8], st['div']))
        print('    B + U + 2 log c > 82 log M + %.2f at %d; hhat - %g log M in [%.2f, %.2f]; hypotheses of M2-U (rank 1, K < threshold, no divisibility found) at %d' % (
            CONST[typ], st['bviol'], SLOPE[typ], st['dmin'], st['dmax'], st['hyp']))
        ok = ok and st['bviol'] == 0
    print('pairs with the hypotheses at one of the two ratios: %d of %d' % (len(covered), len(plist)))
    if label == 'r <= 120':
        print('of the 25 pairs left by the rank-0 routes: %d' % len(covered & left25))
    sys.stdout.flush()
print('# matches' if ok else '# DIFFERS')
