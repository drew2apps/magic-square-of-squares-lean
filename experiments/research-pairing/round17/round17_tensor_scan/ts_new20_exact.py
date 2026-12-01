"""Written by an AI model, not read by a person.

Exact verification over Q (PARI through cypari2) of the tensors of new20_exact.json (degree 20, trivial
character; written by ts_new20_verify.py after rational reconstruction).  Nothing from ts_core.py is used.

For R = sum_k A_k dx^k dy^(20-k) / Den, Den = [(x^3-x)(y^3-y)((x+y)^3-4(x+y))]^10, and each of 23 charts
(t, s) -> (x, y) with s an indeterminate, the coefficient of dt^K ds^(20-K) is computed as an exact polynomial
in (t, s) over Q and its order in t is compared with the first-principles bound (z^2 = t on the cover):
    branch curve (cell line or exceptional line):  ord_t(c_K) >= -floor(K/2);     line at infinity:  ord_t(c_K) >= 0.
Charts: x-line c: (c + t, s); y-line c: (s, c + t); z-line c: (s, c - s + t); affine triple point (x0,y0):
(x0 + t, y0 + t s) and (x0 + t s, y0 + t); line at infinity (1/t, s/t); E_P1: (s, 1/t); E_P2: (1/t, s);
E_P3: (1/t, s - 1/t).  A tensor passing all of them is regular on V~ (the two charts at an affine triple point
cover the exceptional line; at P1, P2, P3 one chart covers it up to one point, which is enough for a pole order).
Also: (omega_4)^5, from the closed form of MOONSHOT_M3.md section 10.4 pulled back to the chart
(a = (y-x)/(y+x), b = 2/(x+y)), is an exact rational combination of the two tensors of the file, and eta20 is not
a multiple of it.  Negative control: eta20 with one coefficient changed fails.  Last item (tested at 4 points):
the ratio eta20/row1 is invariant under the group of order 8.  Two necessary conditions are also checked exactly:
the restriction to the centre line x + y = 0 (which carries curves of genus 1) is a constant times
(ds^2/(s^3-s))^10, and the restriction to the line x = y (which carries conics) is zero.
Run from the repository root:  python3 -I experiments/research-pairing/round17_tensor_scan/ts_new20_exact.py
Needs cypari2.  Last line: # matches / # DIFFERS against ts_new20_exact.txt.
"""
import json
import sys
from pathlib import Path

from cypari2 import Pari

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
pari = Pari()
pari.allocatemem(1500 * 10 ** 6)
M = 20
out = []
ok = True


def say(s):
    out.append(s)
    print(s, flush=True)


# variable priorities: x (local parameter, highest), then D, s, xx, yy, dX, dY
x = pari('x')
Dv, s, xx, yy, dX, dY = (pari(v) for v in ("D", "s", "xx", "yy", "dX", "dY"))
data = json.loads((HERE / 'new20_exact.json').read_text().split('\n', 1)[1])     # first line: authorship sentence


def numerators(d):
    """dict k -> PARI polynomial A_k(xx, yy)."""
    res = {}
    for k, mons in d.items():
        terms = []
        for ab, v in mons.items():
            a, b = ab.split(',')
            terms.append('%d*xx^%s*yy^%s' % (v, a, b))
        acc = pari(0)
        for st in range(0, len(terms), 400):
            acc = acc + pari('+'.join(terms[st:st + 400]).replace('+-', '-'))
        res[int(k)] = acc
    return res


CS, ZS = (0, 1, -1), (0, 2, -2)
AFF = [(0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
CHARTS = []          # (name, inf, branch, X, Y, Xt, Xs, Yt, Ys, order of Den in t)
for c in CS:
    CHARTS.append(('line x=%d' % c, False, True, c + x, s, 1, 0, 0, 1, 10))
    CHARTS.append(('line y=%d' % c, False, True, s, c + x, 0, 1, 1, 0, 10))
for c in ZS:
    CHARTS.append(('line x+y=%d' % c, False, True, s, c - s + x, 0, 1, 1, -1, 10))
for (x0, y0) in AFF:
    CHARTS.append(('E(%d,%d) chart 1' % (x0, y0), False, True, x0 + x, y0 + x * s, 1, 0, s, x, 30))
    CHARTS.append(('E(%d,%d) chart 2' % (x0, y0), False, True, x0 + x * s, y0 + x, s, x, 1, 0, 30))
CHARTS.append(('line at infinity', True, False, x, s * x, -x ** 2, 0, -s * x ** 2, x, -90))
CHARTS.append(('E_P1', True, True, s, x, 0, 1, -x ** 2, 0, -60))
CHARTS.append(('E_P2', True, True, x, s, -x ** 2, 0, 0, 1, -60))
CHARTS.append(('E_P3', True, True, x, s - x, -x ** 2, 0, x ** 2, 1, -60))


LEAD = []        # leading coefficients (in t) of the coefficient of ds^20 along the centre line x + y = 0


def check(A):
    """returns (number of conditions, list of violated (chart, K))."""
    bad, n = [], 0
    for (name, inf, branch, X, Y, Xt, Xs, Yt, Ys, oden) in CHARTS:
        U = Xt * Dv + Xs
        V = Yt * Dv + Ys
        F = pari(0)
        for k, Ak in A.items():
            ak = pari.subst(pari.subst(Ak, xx, X), yy, Y)
            F = F + ak * U ** k * V ** (M - k)
        for K in range(M + 1):
            cK = pari.polcoef(F, K, Dv)
            n += 1
            if cK == 0:
                continue
            if inf:
                o = -int(pari.poldegree(cK, x))
            else:
                o = int(pari.valuation(cK, x))
            if name == 'line x+y=0' and K == 0:
                LEAD.append(pari.polcoef(cK, o, x))
            if 2 * (o - oden) + (K if branch else 0) < 0:
                bad.append((name, K))
    return n, bad


A1 = numerators(data['row1'])
A2 = numerators(data['eta20'])
n1, bad1 = check(A1)
say('row1: %d exact conditions in %d charts, violated: %d' % (n1, len(CHARTS), len(bad1)))
n2, bad2 = check(A2)
say('eta20: %d exact conditions in %d charts, violated: %d' % (n2, len(CHARTS), len(bad2)))
ok &= not bad1 and not bad2
Ac = dict(A2)
k0 = sorted(Ac)[len(Ac) // 2]
Ac[k0] = Ac[k0] + xx ** 5 * yy ** 6
n3, bad3 = check(Ac)
say('negative control (eta20 with x^5 y^6 added to the numerator A_%d): violated: %s' % (k0, 'yes' if bad3 else 'NO'))
ok &= bool(bad3)

# ---- restriction to the centre line E = 0 (x + y = 0), which carries the 16 known curves of genus 1 -----------
# a regular tensor restricts to a constant times the 10th power of (ds)^2/(s(s^2-1)) there, so the ratio of the
# restrictions of eta20 and row1 must be a constant: a necessary condition, and the value of eta20/row1 on these
# curves.
ratio = LEAD[1] / LEAD[0]
const = pari.deriv(ratio, s) == 0 and pari.deriv(ratio, x) == 0 and pari.deriv(ratio, Dv) == 0
say('restrictions to the centre line x + y = 0: the coefficients of ds^20 at t = 0 are constants times '
    '(s^3 - s)^10 / (s^3 - s)^20 for row1 and for eta20: %s, %s; their ratio eta20/row1 is a constant: %s; value %s'
    % (pari.deriv(LEAD[0] / (s ** 3 - s) ** 10, s) == 0, pari.deriv(LEAD[1] / (s ** 3 - s) ** 10, s) == 0, const,
       ratio if const else '-'))
ok &= bool(pari.deriv(LEAD[0] / (s ** 3 - s) ** 10, s) == 0) and bool(pari.deriv(LEAD[1] / (s ** 3 - s) ** 10, s) == 0)
ok &= bool(const)

# ---- restriction to the line alpha = 0 (x = y), whose preimage contains conics (rational curves) ---------------
# a regular tensor vanishes on rational curves: sum_k A_k(s, s) must be identically zero (direction dx = dy).
van = [sum((pari.subst(pari.subst(Ak, xx, s), yy, s) for Ak in A.values()), pari(0)) == 0 for A in (A1, A2)]
gen = [sum((pari.subst(pari.subst(Ak, xx, s), yy, 2 * s + 3) * 2 ** (M - k) for k, Ak in A.items()), pari(0)) == 0
       for A in (A1, A2)]
say('restriction to the tangent lift of the line x = y (alpha = 0): identically zero for row1: %s, for eta20: %s; '
    'control, the general line y = 2x + 3: identically zero: %s, %s' % (van[0], van[1], gen[0], gen[1]))
ok &= all(van) and not any(gen)

# ---- omega_4^5 ------------------------------------------------------------------------------------------------
a = (yy - xx) / (yy + xx)
b = 2 / (xx + yy)
da = pari.deriv(a, xx) * dX + pari.deriv(a, yy) * dY
db = pari.deriv(b, xx) * dX + pari.deriv(b, yy) * dY
u0 = a * db - b * da
num = (u0 ** 4 - a ** 2 * db ** 4 - b ** 2 * da ** 4 - 3 * (a ** 2 + b ** 2) * da ** 2 * db ** 2
       + 4 * a * b * da * db * (da ** 2 + db ** 2) + 3 * da ** 2 * db ** 2)
DD = (1 - a ** 2) * (1 - b ** 2) * (1 - (a - b) ** 2) * (1 - (a + b) ** 2)
w4 = num / DD
den4 = ((xx ** 3 - xx) * (yy ** 3 - yy) * ((xx + yy) ** 3 - 4 * (xx + yy))) ** 2
N4 = w4 * den4
is_poly = pari.denominator(N4) == 1
N20 = N4 ** 5
R1 = sum((Ak * dX ** k * dY ** (M - k) for k, Ak in A1.items()), pari(0))
R2 = sum((Ak * dX ** k * dY ** (M - k) for k, Ak in A2.items()), pari(0))
# solve N20 = c1 R1 + c2 R2 from the two "pivot" coefficients: R1 and R2 are echelon rows, so evaluate at points
pts = [(2, 3, 1, 5), (4, 7, 3, -2)]
ev = lambda P, pt: pari.subst(pari.subst(pari.subst(pari.subst(P, xx, pt[0]), yy, pt[1]), dX, pt[2]), dY, pt[3])
m11, m12, m21, m22 = ev(R1, pts[0]), ev(R2, pts[0]), ev(R1, pts[1]), ev(R2, pts[1])
v1, v2 = ev(N20, pts[0]), ev(N20, pts[1])
det = m11 * m22 - m12 * m21
c1 = (v1 * m22 - v2 * m12) / det
c2 = (m11 * v2 - m21 * v1) / det
ident = (N20 - c1 * R1 - c2 * R2) == 0
say('omega_4 pulled back to the chart is N4/[(x^3-x)(y^3-y)((x+y)^3-4(x+y))]^2 with a polynomial N4: %s; '
    'row1 and eta20 are linearly independent (their values at two points of the tangent bundle have a non-zero '
    'determinant): %s; (omega_4)^5 = c1*row1 + c2*eta20 exactly (identity of polynomials in x, y, dx, dy), with '
    'c1 = %s, c2 = %s: %s; c1 != 0, so eta20 is not a multiple of (omega_4)^5: %s'
    % (is_poly, det != 0, c1, c2, ident, c1 != 0))
ok &= bool(is_poly) and bool(ident) and bool(c1 != 0) and bool(det != 0)

# ---- the eighth symmetry alpha <-> beta: x -> (x+y-2)/(y-x), y -> (x+y+2)/(y-x) ---------------------------------
fv = lambda pt: ev(R2, pt) / ev(R1, pt)            # value of eta20/row1 at a point of the tangent bundle
xg = (xx + yy - 2) / (yy - xx)
yg = (xx + yy + 2) / (yy - xx)
dxg = pari.deriv(xg, xx) * dX + pari.deriv(xg, yy) * dY
dyg = pari.deriv(yg, xx) * dX + pari.deriv(yg, yy) * dY
vals = []
for pt in [(2, 3, 1, 5), (4, 7, 3, -2), (5, 2, 1, 1), (-3, 4, 2, 5)]:
    img = tuple(ev(q, pt) for q in (xg, yg, dxg, dyg))
    vals.append(fv(pt) == fv(img) and fv(pt) == fv((pt[1], pt[0], pt[3], pt[2]))
                and fv(pt) == fv((-pt[0], -pt[1], -pt[2], -pt[3])))
say('the function eta20/row1 on the tangent bundle takes the same value at a point and at its images under '
    'alpha <-> beta, alpha -> -alpha, beta -> -beta, at 4 points (tested, exact arithmetic): %s' % all(vals))
ok &= all(vals)

body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
txt = HERE / 'ts_new20_exact.txt'
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')
