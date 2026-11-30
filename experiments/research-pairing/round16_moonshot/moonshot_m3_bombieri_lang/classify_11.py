"""Written by an AI model, not read by a person.

M3: classification of the irreducible curves of bidegree (1,1) on the base B = P^1 x P^1 (x = m/n, t = u/v) whose
preimage in X_exc or in X5 has components of genus <= 1 (i.e. b <= 4 in the formula g = 1 + 2^(r-2)(b - 4) of
xexc_curves/XEXC_CURVES.md).  The reduction to the finite lists below is the written argument of MOONSHOT_M3.md,
section 4 (Theorem M3-7); the step T2 (no curve on which both forms of one type are even) is t2_systems.py.
This script enumerates, exactly over Q(zeta_24):
  T1   curves through three of the 16 triple points (one on each of three of the four fibres x = +-i, t = +-i);
  T3   curves through one of the four points Q = (+-i, +-i) and two points taken among the eight triple points of
       the two other fibres and the 32 crossing points of D_{0,8} with D_{L,U}     (needed for X5; contains the
       lists T3 and part of T4 needed for X_exc);
  T4   curves through two of the points Q and one of the 32 crossing points;
  T6   in each of the two pencils through two points Q: the members on which one form of {F0, F8} and one form
       of {L, U} are even (tangent to both graphs, or through both crossing points of the two graphs);
and computes b on X5 and on X_exc for each, with analyse() of xexc_curves/xc_common.py (PARI, exact).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/classify_11.py
Needs cypari2 (not Sage).  Run time about 2 minutes.
"""
import itertools
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True                                  # leave no __pycache__ in the other folder
sys.path.insert(0, str(HERE.parent / 'xexc_curves'))
import xc_common as xc                                            # noqa: E402

pari = xc.pari
X, ONE, I, TPOL = xc.X, xc.ONE, xc.I, xc.TPOL
ZERO = 0 * ONE
INF = 'oo'
ok = True
out = []


def pt(x, t):
    """homogeneous coordinates ((x0, x1), (t0, t1)), x = x1/x0."""
    def h(c):
        return (ZERO, ONE) if c is INF else (ONE, c * ONE)
    return (h(x), h(t))


def curve_through(points):
    """the bilinear forms a xt + b x + c t + d through the points: basis of the kernel (list of 4-tuples)."""
    rows = []
    for (x0, x1), (t0, t1) in points:
        rows.append([x1 * t1, x1 * t0, x0 * t1, x0 * t0])
    M = pari.matrix(len(rows), 4, [e for r in rows for e in r])
    K = pari.matker(M)
    return [[K[i, j] for i in range(4)] for j in range(len(K))]


def key_of(coef):
    lead = next(e for e in coef if e != 0)
    return tuple(str(pari.lift(e / lead)) for e in coef)


def b_of(coef):
    """(b on X5, b on X_exc, genus on X5, genus on X_exc) of  a xt + b x + c t + d = 0, i.e. t = -(b x + d)/(a x + c)."""
    a, b, c, d = coef
    res = xc.analyse(X, 1, -(b * X + d), a * X + c, nf=True)
    assert not res['zero']
    return res['X5']['b'], res['Xexc']['b'], res['X5']['g'], res['Xexc']['g']


# ---- the special points ---------------------------------------------------------------------------------------
GR = {}
for name, s in (('+', I), ('-', -I)):
    GR['0' + name] = (s, ZERO, ZERO, ONE)
    GR['8' + name] = (ZERO, s, ONE, ZERO)
    GR['L' + name] = (ONE - s, ONE + s, ONE + s, ONE - s)
    GR['U' + name] = (ONE - s, -(ONE + s), ONE + s, -(ONE - s))


def graph_form(k):
    """t = (A x + B)/(C x + D)  as the bilinear form  C xt - A x + D t - B."""
    A, B, C, D = GR[k]
    return [C, -A, D, -B]


def on_form(coef, p):
    (x0, x1), (t0, t1) = p
    a, b, c, d = coef
    return a * x1 * t1 + b * x1 * t0 + c * x0 * t1 + d * x0 * t0 == 0


TRIPLE = {}          # fibre name -> list of (point, type)
for sx in (I, -I):
    TRIPLE[('x', str(pari.lift(sx)))] = [(pt(sx, ONE), '08'), (pt(sx, -ONE), '08'), (pt(sx, ZERO), 'LU'), (pt(sx, INF), 'LU')]
    TRIPLE[('t', str(pari.lift(sx)))] = [(pt(ONE, sx), '08'), (pt(-ONE, sx), '08'), (pt(ZERO, sx), 'LU'), (pt(INF, sx), 'LU')]
# check: each triple point lies on exactly two of the eight graphs, of the stated type
for fib, lst in TRIPLE.items():
    for p, typ in lst:
        on = sorted(k for k in GR if on_form(graph_form(k), p))
        ok &= (len(on) == 2 and {on[0][0], on[1][0]} == set(typ))
QPTS = [pt(a, b) for a in (I, -I) for b in (I, -I)]
for p in QPTS:
    ok &= not any(on_form(graph_form(k), p) for k in GR)

NODES = []
for k in ('0+', '0-', '8+', '8-'):
    for l in ('L+', 'L-', 'U+', 'U-'):
        A, B, C, D = GR[k]
        A2, B2, C2, D2 = GR[l]
        q = (A * X + B) * (C2 * X + D2) - (A2 * X + B2) * (C * X + D)
        assert int(pari.poldegree(q, X)) == 2
        roots = pari.nfroots(TPOL, pari.lift(q))
        assert len(roots) == 2
        for r in roots:
            xr = pari.Mod(r, TPOL)
            den = C * xr + D
            assert den != 0
            NODES.append(pt(xr, (A * xr + B) / den))
ok &= (len(NODES) == 32 and len({str(p) for p in NODES}) == 32)
out.append('special points: 16 triple points on the four fibres, 4 points (+-i, +-i), %d crossing points of '
           'D_{0,8} with D_{L,U} (distinct: %d)' % (len(NODES), len({str(p) for p in NODES})))

# ---- self-test on known curves ------------------------------------------------------------------------------
known = {'t = x': ([ZERO, ONE, -ONE, ZERO], (8, 10)), 't = -1/x': ([ONE, ZERO, ZERO, ONE], (8, 10))}
for nm, (coef, want) in known.items():
    got = b_of(coef)[:2]
    out.append('self-test %s: b on (X5, X_exc) = %s (xexc_curves reports %s)' % (nm, got, want))
    ok &= (got == want)

# ---- enumeration ------------------------------------------------------------------------------------------------
SEEN = {}


def run(label, triples):
    stats = Counter()
    hist5, histe = Counter(), Counter()
    low = []
    for pts in triples:
        stats['point sets'] += 1
        ker = curve_through(pts)
        if len(ker) != 1:
            stats['not a unique curve (skipped: the points lie on a fibre)'] += 1
            continue
        coef = ker[0]
        a, b, c, d = coef
        if a * d - b * c == 0:
            stats['reducible (skipped)'] += 1
            continue
        k = key_of(coef)
        if k in SEEN:
            res = SEEN[k]
        else:
            if any(all(on_form(graph_form(g), p) for p in pts) for g in GR):
                # the curve is one of the eight branch graphs
                res = 'branch'
            else:
                res = b_of(coef)
            SEEN[k] = res
        if res == 'branch':
            stats['is a branch graph (b = 12, genus 17 / 33: xexc_curves)'] += 1
            continue
        stats['irreducible curves examined (with repetition)'] += 1
        hist5[res[0]] += 1
        histe[res[1]] += 1
        if res[0] <= 4 or res[1] <= 4:
            low.append((k, res))
    out.append('%s:' % label)
    for kk in sorted(stats):
        out.append('    %s: %d' % (kk, stats[kk]))
    out.append('    b on X5   : %s' % dict(sorted(hist5.items())))
    out.append('    b on X_exc: %s' % dict(sorted(histe.items())))
    out.append('    curves with b <= 4 on X5 or X_exc: %d' % len(low))
    return low


fibs = sorted(TRIPLE)
low_all = []
t1 = []
for three in itertools.combinations(fibs, 3):
    for choice in itertools.product(*[TRIPLE[f] for f in three]):
        t1.append([c[0] for c in choice])
low_all += run('T1 (three triple points on three of the four fibres)', t1)

t3 = []
for q in QPTS:
    (x0, x1), (t0, t1_) = q
    sx = str(pari.lift(-x1))
    st = str(pari.lift(-t1_))
    pool = [c[0] for c in TRIPLE[('x', sx)]] + [c[0] for c in TRIPLE[('t', st)]] + NODES
    for p1, p2 in itertools.combinations(pool, 2):
        t3.append([q, p1, p2])
low_all += run('T3 (one point Q and two of the 8 + 32 special points off its fibres)', t3)

t4 = []
for q1, q2 in ((QPTS[0], QPTS[3]), (QPTS[1], QPTS[2])):
    for p in NODES:
        t4.append([q1, q2, p])
low_all += run('T4 (two points Q and one crossing point)', t4)

# ---- T6: the two pencils through two points Q ----------------------------------------------------------------
lam = pari('lam')


def disc_on_pencil(k, pen):
    aa, bb, cc, dd = pen
    A, B, C, D = GR[k]
    return (aa * D + bb * C - cc * B - dd * A)**2 - 4 * (aa * C - cc * A) * (bb * D - dd * B)


PENS = {'through (i,i), (-i,-i):  t = (lam x + 1)/(-x + lam)': (lam * ONE, ONE, -ONE, lam * ONE),
        'through (i,-i), (-i,i):  t = (lam x + 1)/(x - lam)': (lam * ONE, ONE, ONE, -lam * ONE)}
t6_curves = []
for nm, pen in PENS.items():
    aa, bb, cc, dd = pen
    for q in QPTS:
        pass
    det = aa * dd - bb * cc
    even = {}
    for j in '08LU':
        g = pari.gcd(disc_on_pencil(j + '+', pen), disc_on_pencil(j + '-', pen))
        gd = int(pari.poldegree(g, lam)) if g != 0 else -1
        even[j] = gd
    out.append('T6, pencil %s: det = %s; degree in lam of gcd(disc+, disc-) for F0, F8, L, U: %s'
               % (nm, pari.lift(det), [even[j] for j in '08LU']))
    ok &= all(v == 0 for v in even.values())
# members through both crossing points of a form: t = x (F0, L), t = -1/x (F8, U) in the first pencil;
# t = -x (F0, U), t = 1/x (F8, L) in the second (lam = oo and lam = 0)
for nm, coef in (('t = x', [ZERO, ONE, -ONE, ZERO]), ('t = -1/x', [ONE, ZERO, ZERO, ONE]),
                 ('t = -x', [ZERO, ONE, ONE, ZERO]), ('t = 1/x', [ONE, ZERO, ZERO, -ONE])):
    res = b_of(coef)
    out.append('T6, member %s: b on (X5, X_exc) = (%d, %d), genus (%d, %d)' % ((nm,) + res))
    if res[0] <= 4 or res[1] <= 4:
        low_all.append((nm, res))

out.append('distinct irreducible (1,1)-curves examined in all: %d' % len([v for v in SEEN.values() if v != 'branch']))
vals = [v for v in SEEN.values() if v != 'branch']
out.append('smallest b over all of them: X5 %d, X_exc %d' % (min(v[0] for v in vals), min(v[1] for v in vals)))
out.append('curves with b <= 4 (genus <= 1) on X5 or on X_exc: %d' % len(low_all))
for k, res in low_all:
    out.append('    %s  %s' % (k, res))
print('\n'.join(out))
print('# matches' if ok and not low_all else '# DIFFERS')
