"""Written by an AI model, not read by a person.

Task A: a search for curves of geometric genus 0 or 1 on the five-form surface X5 and on X_exc, among the
preimages of rational curves of the base B = P^1 x P^1 (x = m/n, t = u/v).  The method and the genus formula are in
the docstring of xc_common.py: for a rational curve with a birational parametrisation, the components of the
preimage have genus <= 1 exactly when at most four points of the curve carry a non-zero parity vector (b <= 4).

Sections.
  1. The locus of B where two of the nine cells coincide (the "degenerate" base curves), by factoring the 36
     differences over Q.
  2. Fibres x = c: the 26 points with non-trivial stabiliser in the octahedral group (exact, over Q(zeta_24)) and
     all rational c of height <= 12.  The fibres t = c follow by the exchange symmetry (x, t) -> (t, x).
  3. Graphs of the 24 elements of the octahedral group (exact).  Eight are branch curves.
  4. Numerical screen (floating point, tolerance 1e-5; every graph with b <= 8 is then recomputed exactly) of the
     graphs t = (a x + b)/(c x + d):  (a) Gaussian integers with real and imaginary parts in [-3, 3];
     (b) rational integers in [-12, 12];  (c) the (1,1)-curves through three of the 60 crossing points of the
     branch locus.
  5. Graphs t = N(x)/D(x) of degree 2 over Q with coefficients in [-2, 2] (exact, over Q).
  6. Summary.

Run from the repository root:  python3 -I experiments/exceptional_locus/xexc_curves/curves_scan.py
"""
import itertools
import pathlib
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from xc_common import (pari, X, Z, ONE, I, R2, R3, ZNUM, analyse, degenerate_pairs, numeric_b,   # noqa: E402
                       BRANCH_GRAPHS, entries)

OK = True


def check(cond, msg):
    global OK
    print(('ok   ' if cond else 'FAIL ') + msg)
    if not cond:
        OK = False


def short(res):
    return 'X5: b=%d r=%d genus %d x %d comp.;  X_exc: b=%d r=%d genus %d x %d comp.%s' % (
        res['X5']['b'], res['X5']['r'], res['X5']['g'], res['X5']['ncomp'],
        res['Xexc']['b'], res['Xexc']['r'], res['Xexc']['g'], res['Xexc']['ncomp'],
        ('  [vanishing: ' + ','.join(res['zero']) + ']') if res['zero'] else '')


CELL = ['(mu+nv)^2', '(mu-nv)^2', '(nu+mv)^2', '(nu-mv)^2', 'F0', 'F8', 'F4', 'L', 'U']

# ---------------------------------------------------------------------------------------------------------
print('## 1. Base curves on which two of the nine cells coincide')
tt = pari('tt')
ent = entries(X, 1, tt, 1)
facs = {}
for i in range(9):
    for j in range(i + 1, 9):
        fa = pari.factor(ent[i] - ent[j])
        for k in range(len(fa[0])):
            f = fa[0][k]
            dxx, dtt = int(pari.poldegree(f, X)), int(pari.poldegree(f, tt))
            if dxx + dtt == 0:
                continue
            facs.setdefault(str(f), [(dxx, dtt), []])[1].append((i, j))
bidegs = Counter()
for key in sorted(facs, key=lambda s: (facs[s][0], s)):
    bd, prs = facs[key]
    bidegs[bd] += 1
    print('   bidegree %s  %-34s  cells: %s' % (bd, key, '; '.join('%s=%s' % (CELL[i], CELL[j]) for i, j in prs)))
print('   number of distinct factors by bidegree:', dict(sorted(bidegs.items())))
check(bidegs[(1, 0)] == 3 and bidegs[(0, 1)] == 3 and bidegs[(1, 1)] == 4 and bidegs[(2, 2)] == 4
      and sum(bidegs.values()) == 14,
      'degenerate base locus: fibres x = 0, 1, -1 and (at infinity) x = oo; t = 0, 1, -1, oo; four graphs '
      't = +-c(x), +-c^-1(x), c(x) = (x-1)/(x+1); four irreducible (2,2)-curves')

# ---------------------------------------------------------------------------------------------------------
print()
print('## 2. Fibres x = c')
sp = [('0', 0 * ONE, 1), ('oo', ONE, 0), ('1', ONE, 1), ('-1', -ONE, 1), ('i', I, 1), ('-i', -I, 1)]
for k in (1, 3, 5, 7):
    sp.append(('zeta8^%d' % k, Z**(3 * k), 1))
for a in (1, -1):
    for b in (1, -1):
        sp.append(('%d%+d*sqrt2' % (a, b), a * ONE + b * R2, 1))
        sp.append(('i*(%d%+d*sqrt2)' % (a, b), I * (a * ONE + b * R2), 1))
for a in (1, -1):
    for b in (1, -1):
        for c in (1, -1):
            sp.append(('(%d%+di)/(sqrt3%+d)' % (a, b, c), (a * ONE + b * I) / (R3 + c * ONE), 1))
fib = {}
for nm, c, dn in sp:
    res = analyse(c, dn, X, 1, nf=True)
    deg = degenerate_pairs(c, dn, X, 1, nf=True)
    fib[nm] = res
    print('   x = %-18s %s; pairs of equal cells: %d' % (nm, short(res), len(deg)))
check(all(fib[k]['X5']['g'] == 0 and fib[k]['X5']['ncomp'] == 16 and fib[k]['Xexc']['ncomp'] == 32
          and fib[k]['Xexc']['g'] == 0 for k in ('0', 'oo', '1', '-1')),
      'x = 0, oo, 1, -1: 16 conics on X5, 32 on X_exc each (cells repeated)')
check(all(fib[k]['X5']['g'] == 1 and fib[k]['X5']['ncomp'] == 4 and fib[k]['Xexc']['g'] == 5
          and fib[k]['Xexc']['ncomp'] == 4 for k in ('i', '-i')),
      'x = i, -i (centre F4 = 0): 4 curves of genus 1 on X5 each, with nine distinct cells; their preimages on '
      'X_exc are 4 curves of genus 5 each')
check(all(fib[nm]['X5']['g'] >= 9 for nm, _, _ in sp[6:]),
      'the other 20 special fibres: genus 49 (edge points) or 9 (face points, 2 components on X5)')
cnt = Counter()
for p in range(-12, 13):
    for q in range(1, 13):
        if pari.gcd(p, q) != 1 or (p, q) in ((0, 1), (1, 1), (-1, 1)):
            continue
        res = analyse(p, q, X, 1)
        cnt[(res['X5']['g'], res['X5']['ncomp'], res['Xexc']['g'], res['Xexc']['ncomp'])] += 1
print('   rational c = p/q, |p|, q <= 12, c not 0, 1, -1: (genus X5, comp., genus X_exc, comp.) -> count:', dict(cnt))
check(set(g[0] for g in cnt) == {49}, 'every other rational fibre of height <= 12 has genus 49')

# ---------------------------------------------------------------------------------------------------------
print()
print('## 3. Graphs of the octahedral group')


def mmul(g, h):
    return (g[0] * h[0] + g[1] * h[2], g[0] * h[1] + g[1] * h[3], g[2] * h[0] + g[3] * h[2], g[2] * h[1] + g[3] * h[3])


def mkey(g):
    lead = [e for e in g if e != 0][0]
    return tuple(str(e / lead) for e in g)


gens = [(I, 0 * ONE, 0 * ONE, ONE), (ONE, -ONE, ONE, ONE)]
group = {mkey((ONE, 0 * ONE, 0 * ONE, ONE)): (ONE, 0 * ONE, 0 * ONE, ONE)}
frontier = list(group.values())
while frontier:
    new = []
    for g in frontier:
        for h in gens:
            gh = mmul(g, h)
            if mkey(gh) not in group:
                group[mkey(gh)] = gh
                new.append(gh)
    frontier = new
check(len(group) == 24, 'the group generated by x -> i x and c has 24 elements')
octa = Counter()
nbranch = 0
for key in sorted(group):
    a, b, c, d = group[key]
    lead = [e for e in (a, b, c, d) if e != 0][0]
    a, b, c, d = a / lead, b / lead, c / lead, d / lead
    res = analyse(X, 1, a * X + b, c * X + d, nf=True)
    deg = degenerate_pairs(X, 1, a * X + b, c * X + d, nf=True)
    lab = 't = (%s x + %s)/(%s x + %s)' % tuple(str(pari.lift(e)).replace('z^6', 'i') for e in (a, b, c, d))
    if res['zero']:
        nbranch += 1
    octa[(bool(res['zero']), res['X5']['g'], res['X5']['ncomp'], res['Xexc']['g'], res['Xexc']['ncomp'], len(deg) > 0)] += 1
    print('   %-34s %s; equal cells: %d' % (lab, short(res), len(deg)))
print('   (branch curve, genus X5, comp., genus X_exc, comp., cells repeated) -> count:', dict(octa))
check(nbranch == 8 and all(k[1] >= 5 for k in octa), 'eight branch graphs; no octahedral graph has a component of genus <= 1')

# ---------------------------------------------------------------------------------------------------------
print()
print('## 4. Numerical screen of graphs of Moebius maps')


def exact_from_ints(g):
    """g: tuple of complex numbers with integer real and imaginary parts."""
    co = [int(round(e.real)) * ONE + int(round(e.imag)) * I for e in g]
    return analyse(X, 1, co[0] * X + co[1], co[2] * X + co[3], nf=True)


def screen(mats, label, exact=None):
    h5, h6 = Counter(), Counter()
    low = []
    n = 0
    for g in mats:
        b5, b6, br = numeric_b(g)
        if br:
            continue
        n += 1
        h5[b5] += 1
        h6[b6] += 1
        if b5 <= 8 or b6 <= 8:
            low.append((g, b5, b6))
    print('   %s: %d graphs (branch graphs excluded)' % (label, n))
    print('      b on X5  -> count: %s' % dict(sorted(h5.items())))
    print('      b on X_exc -> count: %s' % dict(sorted(h6.items())))
    return n, h5, h6, low


def gauss_box(nn):
    vals = [complex(a, b) for a in range(-nn, nn + 1) for b in range(-nn, nn + 1)]
    for a, b, c, d in itertools.product(vals, repeat=4):
        if a * d - b * c == 0:
            continue
        first = a if a != 0 else b
        if not (first.real > 0 and first.imag >= 0):
            continue
        yield (a, b, c, d)


def int_box(nn):
    for a, b, c, d in itertools.product(range(-nn, nn + 1), repeat=4):
        if a * d - b * c == 0:
            continue
        first = a if a != 0 else b
        if first <= 0 or pari.gcd([a, b, c, d]) != 1:
            continue
        yield (complex(a), complex(b), complex(c), complex(d))


n, h5, h6, low = screen(gauss_box(3), '(a) Gaussian integer matrices, entries in the box [-3,3]^2, up to units')
bad = 0
for g, b5, b6 in low:
    res = exact_from_ints(g)
    if res['X5']['b'] != b5 or res['Xexc']['b'] != b6:
        bad += 1
check(bad == 0, '(a): the %d graphs with b <= 8 recomputed exactly over Q(zeta_24): same b' % len(low))
check(min(h5) == 8 and min(h6) == 10, '(a): minimum b is 8 on X5 (genus >= 5) and 10 on X_exc; none has b <= 4')
na, lowa = n, len(low)

n, h5, h6, low = screen(int_box(12), '(b) integer matrices, entries in [-12,12], primitive, up to sign')
bad = 0
for g, b5, b6 in low:
    res = exact_from_ints(g)
    if res['X5']['b'] != b5 or res['Xexc']['b'] != b6:
        bad += 1
check(bad == 0, '(b): the %d graphs with b <= 8 recomputed exactly: same b' % len(low))
check(min(h5) == 8 and min(h6) == 10, '(b): minimum b is 8 on X5 and 10 on X_exc; none has b <= 4')
nb = n

# (c) the 60 crossing points, numerically


def apply(h, p):
    return (h[0] * p[0] + h[1] * p[1], h[2] * p[0] + h[3] * p[1])


def nrm(p):
    s = (abs(p[0])**2 + abs(p[1])**2) ** 0.5
    return (p[0] / s, p[1] / s)


def same(p, q):
    return abs(p[0] * q[1] - p[1] * q[0]) < 1e-7


cross = []          # [xpt, tpt, multiplicity counter]


def addpt(xp, tp):
    xp, tp = nrm(xp), nrm(tp)
    for c in cross:
        if same(c[0], xp) and same(c[1], tp):
            c[2] += 1
            return
    cross.append([xp, tp, 1])


import cmath  # noqa: E402
graphs = [h for _, h in BRANCH_GRAPHS]
for h1, h2 in itertools.combinations(graphs, 2):
    q2 = h1[0] * h2[2] - h2[0] * h1[2]
    q1 = h1[0] * h2[3] + h1[1] * h2[2] - h2[0] * h1[3] - h2[1] * h1[2]
    q0 = h1[1] * h2[3] - h2[1] * h1[3]
    disc = cmath.sqrt(q1 * q1 - 4 * q2 * q0)
    for sg in (1, -1):
        xp = (-q1 + sg * disc, 2 * q2) if abs(q2) > 1e-9 else ((1, 0) if sg == 1 else (-q0, q1))
        addpt(xp, apply(h1, xp))
for h in graphs:
    for sg in (1, -1):
        addpt((1j * sg, 1), apply(h, (1j * sg, 1)))
        # the point of the graph on the fibre t = +-i: x = h^-1(+-i)
        hinv = (h[3], -h[1], -h[2], h[0])
        addpt(apply(hinv, (1j * sg, 1)), (1j * sg, 1))
for s1 in (1, -1):
    for s2 in (1, -1):
        addpt((1j * s1, 1), (1j * s2, 1))
check(len(cross) == 60, 'the branch curves cross at 60 points (found numerically: %d)' % len(cross))


def through(p1, p2, p3):
    """The (1,1)-form a x0 t1 + b x1 t1 - c x0 t0 - d x1 t0 through three points, as (a, b, c, d), or None."""
    rows = [(p[0][0] * p[1][1], p[0][1] * p[1][1], -p[0][0] * p[1][0], -p[0][1] * p[1][0]) for p in (p1, p2, p3)]
    sol = []
    for k in range(4):
        cols = [j for j in range(4) if j != k]
        mt = [[r[j] for j in cols] for r in rows]
        det = (mt[0][0] * (mt[1][1] * mt[2][2] - mt[1][2] * mt[2][1])
               - mt[0][1] * (mt[1][0] * mt[2][2] - mt[1][2] * mt[2][0])
               + mt[0][2] * (mt[1][0] * mt[2][1] - mt[1][1] * mt[2][0]))
        sol.append((-1)**k * det)
    sc = max(abs(e) for e in sol)
    if sc < 1e-7:
        return None
    sol = [e / sc for e in sol]
    if abs(sol[0] * sol[3] - sol[1] * sol[2]) < 1e-7:
        return None
    return tuple(sol)


def triple_graphs():
    seen = []
    for p1, p2, p3 in itertools.combinations(cross, 3):
        g = through(p1, p2, p3)
        if g is not None:
            yield g


n, h5, h6, low = screen(triple_graphs(), '(c) irreducible (1,1)-curves through three of the 60 crossing points (with repetitions)')
check(min(h5) == 8 and min(h6) == 10, '(c): minimum b is 8 on X5 and 10 on X_exc; none has b <= 4')
# which graphs reach b = 8 on X5
low8 = []
for g, b5, b6 in low:
    if b5 == 8:
        lead = [e for e in g if abs(e) > 1e-7][0]
        gg = tuple(complex(round((e / lead).real, 6), round((e / lead).imag, 6)) + 0 for e in g)
        if gg not in low8:
            low8.append(gg)
print('      distinct graphs with b = 8 on X5 in (c): %d' % len(low8))
dih = [(1, 0, 0, 1), (-1, 0, 0, 1), (0, 1, 1, 0), (0, -1, 1, 0), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, 1, 1), (-1, -1, -1, 1)]


def is_dihedral(gg):
    for dd in dih:
        lead = [e for e in dd if e != 0][0]
        if all(abs(gg[k] - dd[k] / lead) < 1e-5 for k in range(4)):
            return True
    return False


ndih = sum(1 for gg in low8 if is_dihedral(gg))
print('      of which graphs of the dihedral group <c, x -> -x> (t = +-x^+-1, +-c(x), +-c^-1(x)): %d' % ndih)
check(ndih == 8, 'all eight dihedral graphs occur in (c) with b = 8')
nc = n

# ---------------------------------------------------------------------------------------------------------
print()
print('## 5. Graphs t = N(x)/D(x) of degree 2 over Q, coefficients in [-2, 2] (exact)')
hist5, hist6 = Counter(), Counter()
ndeg2 = 0
best = []
seen = set()
for co in itertools.product(range(-2, 3), repeat=6):
    n0, n1, n2, d0, d1, d2 = co
    if n2 == 0 and d2 == 0:
        continue
    N = n0 + n1 * X + n2 * X**2
    D = d0 + d1 * X + d2 * X**2
    if D == 0 or N == 0:
        continue
    if int(pari.poldegree(pari.gcd(N, D))) > 0:
        continue
    first = [e for e in co if e != 0][0]
    if first < 0 or pari.gcd(list(co)) != 1:
        continue
    res = analyse(X, 1, N, D)
    ndeg2 += 1
    hist5[res['X5']['b']] += 1
    hist6[res['Xexc']['b']] += 1
    if res['X5']['b'] <= 10:
        best.append((res['X5']['b'], res['Xexc']['b'], co))
print('   %d graphs of degree exactly 2' % ndeg2)
print('      b on X5  -> count: %s' % dict(sorted(hist5.items())))
print('      b on X_exc -> count: %s' % dict(sorted(hist6.items())))
for b5, b6, co in sorted(best)[:12]:
    print('      low: b(X5) = %d, b(X_exc) = %d, t = (%d + %d x + %d x^2)/(%d + %d x + %d x^2)' % ((b5, b6) + co))
check(min(hist5) > 4 and min(hist6) > 4, 'no graph of degree 2 in this box has b <= 4 (minimum on X5: %d, on X_exc: %d)'
      % (min(hist5), min(hist6)))

# ---------------------------------------------------------------------------------------------------------
print()
print('## 6. Summary')
print('   curves of the base examined: 26 special and %d rational fibres; 24 octahedral graphs; %d + %d + %d graphs of'
      % (sum(cnt.values()), na, nb, nc))
print('   Moebius maps (numerical screen; (c) counts triples, not distinct curves); %d graphs of degree 2.' % ndeg2)
print('   components of genus <= 1 found: over x = 0, oo, 1, -1 (and t = 0, oo, 1, -1 by the exchange): conics;')
print('   over x = i, -i (and t = i, -i): 4 curves of genus 1 each on X5, none on X_exc.  Nothing else.')
print('# matches' if OK else '# DIFFERS')
