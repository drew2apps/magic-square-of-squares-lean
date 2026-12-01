"""Written by an AI model, not read by a person.

Exact verification over Q (PARI through cypari2) of the tensors of new24_exact.json (degree 24, trivial
character; written by ts_new24_lift.py).  Nothing from ts_core.py is used.

Part 1 (regularity).  For every tensor R = sum_k W_k Q_k dx^k dy^(24-k) / Den of the file and each of 26 charts
(t, s) -> (x, y), with s an indeterminate, the coefficient c_K of dt^K ds^(24-K) is computed as an exact polynomial
and its order in t is compared with the first-principles bound (z^2 = t on the cover):
    2 ord_t(c_K) + K >= 0 along a branch curve (cell line or exceptional line),   ord_t(c_K) >= 0 along the line
    at infinity.     (ord_t of Den is computed from the nine lines in the same chart, not entered by hand.)
Charts: x-line c: (c + t, s); y-line c: (s, c + t); z-line c: (s, c - s + t); affine triple point (x0,y0):
(x0 + t, y0 + t s) and (x0 + t s, y0 + t); line at infinity (1/t, s/t); and at each of P1, P2, P3 both charts of the
blow-up:  E_P1: (s, 1/t) and (s, s/t);  E_P2: (1/t, s) and (s/t, s);  E_P3: (1/t, s - 1/t) and (s/t, s - s/t)
(the second chart is written in the coordinate 1/s' of the standard second chart u = t s', v = t, so that the
maps stay polynomial; it differs from the standard one only by the choice of the coordinate along E).
Part 2 (records).  For every tensor: the restriction to the tangent lift of the centre line x + y = 0 (coefficient
of ds^24 at t = 0; must be a constant times (s^3-s)^12 / (s^3-s)^24), whether it vanishes on the tangent lift of
x = y (alpha = 0) and of the line at infinity (beta = 0).
Part 3 (the eigenspace (+,+)).  (omega_4)^6 and omega_4 * eta_20 (closed form of omega_4; eta_20 from
new20_exact.json) are written as exact rational combinations of pp_1..pp_9 (identity of polynomials in
x, y, dx, dy); a complement of 7 of the pp_j is chosen; the constants of Part 2 relative to (omega_4)^6 are
printed, with a basis of the tensors vanishing on the lift of the centre line.
Run from the repository root:  python3 -I experiments/research-pairing/round17_tensor_scan/ts_new24_exact.py [b]
(no argument: new24_exact.json, the eigenspaces (+,+) and (-,-), about 15 minutes; argument b: new24_exact_b.json,
the eigenspaces (+,-) and (-,+), Parts 1 and 2 only).  Needs cypari2.
Last line: # matches / # DIFFERS against ts_new24_exact.txt (ts_new24_exact_b.txt).
"""
import json
import sys
from pathlib import Path

from cypari2 import Pari

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
pari = Pari()
pari.allocatemem(1800 * 10 ** 6)
M, PEXP = 24, 12
out = []
ok = True


def say(s_):
    out.append(s_)
    print(s_, flush=True)


x = pari('x')
Dv, s, xx, yy, dX, dY = (pari(v) for v in ("D", "s", "xx", "yy", "dX", "dY"))
MODE = sys.argv[1] if len(sys.argv) > 1 else ''      # '' : new24_exact.json;  'b' : new24_exact_b.json
SUFFIX = '' if MODE == '' else '_' + MODE
data = json.loads((HERE / ('new24_exact%s.json' % SUFFIX)).read_text().split('\n', 1)[1])
names = sorted(data['tensors'], key=lambda n: (['pp', 'pm', 'mp', 'mm'].index(n[:2]), int(n[3:])))


def poly2(mons):
    terms = ['%d*xx^%s*yy^%s' % ((v,) + tuple(ab.split(','))) for ab, v in mons.items()]
    acc = pari(0)
    for st in range(0, len(terms), 400):
        acc = acc + pari('+'.join(terms[st:st + 400]).replace('+-', '-'))
    return acc


def numerators(Q):
    """dict k -> A_k = W_k Q_k."""
    return {int(k): (xx ** 3 - xx) ** (PEXP - int(k) // 2) * (yy ** 3 - yy) ** (PEXP - (M - int(k)) // 2) * poly2(q)
            for k, q in Q.items()}


CS, ZS = (0, 1, -1), (0, 2, -2)
AFF = [(0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
LINES = [xx - c for c in CS] + [yy - c for c in CS] + [xx + yy - c for c in ZS]
CHARTS = []          # (name, inf, branch, X, Y, Xt, Xs, Yt, Ys); in "inf" charts x stands for 1/t
for c in CS:
    CHARTS.append(('line x=%d' % c, False, True, c + x, s, 1, 0, 0, 1))
    CHARTS.append(('line y=%d' % c, False, True, s, c + x, 0, 1, 1, 0))
for c in ZS:
    CHARTS.append(('line x+y=%d' % c, False, True, s, c - s + x, 0, 1, 1, -1))
for (x0, y0) in AFF:
    CHARTS.append(('E(%d,%d) chart 1' % (x0, y0), False, True, x0 + x, y0 + x * s, 1, 0, s, x))
    CHARTS.append(('E(%d,%d) chart 2' % (x0, y0), False, True, x0 + x * s, y0 + x, s, x, 1, 0))
CHARTS.append(('line at infinity', True, False, x, s * x, -x ** 2, 0, -s * x ** 2, x))
CHARTS.append(('E_P1 chart 1', True, True, s, x, 0, 1, -x ** 2, 0))
CHARTS.append(('E_P1 chart 2', True, True, s, s * x, 0, 1, -s * x ** 2, x))
CHARTS.append(('E_P2 chart 1', True, True, x, s, -x ** 2, 0, 0, 1))
CHARTS.append(('E_P2 chart 2', True, True, s * x, s, -s * x ** 2, x, 0, 1))
CHARTS.append(('E_P3 chart 1', True, True, x, s - x, -x ** 2, 0, x ** 2, 1))
CHARTS.append(('E_P3 chart 2', True, True, s * x, s - s * x, -s * x ** 2, x, s * x ** 2, 1 - x))


def order(P, inf):
    return -int(pari.poldegree(P, x)) if inf else int(pari.valuation(P, x))


ODEN = {}
for (name, inf, branch, X, Y, Xt, Xs, Yt, Ys) in CHARTS:
    ODEN[name] = PEXP * sum(order(pari.subst(pari.subst(l, xx, X), yy, Y), inf) for l in LINES)


def check(A):
    """returns (conditions, violated, leading coefficient on the centre line, vanishes at infinity)."""
    bad, n, lead, vinf = [], 0, None, None
    for (name, inf, branch, X, Y, Xt, Xs, Yt, Ys) in CHARTS:
        U = Xt * Dv + Xs
        V = Yt * Dv + Ys
        F = pari(0)
        for k, Ak in A.items():
            F = F + pari.subst(pari.subst(Ak, xx, X), yy, Y) * U ** k * V ** (M - k)
        for K in range(M + 1):
            cK = pari.polcoef(F, K, Dv)
            n += 1
            if cK != 0:
                o = order(cK, inf)
                if 2 * (o - ODEN[name]) + (K if branch else 0) < 0:
                    bad.append((name, K))
            if K == 0 and name == 'line x+y=0':
                lead = pari.polcoef(cK, ODEN[name], x)
            if K == 0 and name == 'line at infinity':
                vinf = bool(cK == 0) or order(cK, inf) - ODEN[name] >= 1
    return n, bad, lead, vinf


A = {}
LEADS, tot_bad = {}, 0
for nm in names:
    A[nm] = numerators(data['tensors'][nm])
    n, bad, lead, vinf = check(A[nm])
    tot_bad += len(bad)
    LEADS[nm] = lead
    q = lead / (s ** 3 - s) ** 12
    isconst = pari.deriv(q, s) == 0
    vdiag = sum((pari.subst(pari.subst(Ak, xx, s), yy, s) for Ak in A[nm].values()), pari(0)) == 0
    ok &= not bad and bool(isconst) and bool(vdiag) and bool(vinf)
    say('%s: %d exact conditions in %d charts, violated: %d; centre line: coefficient of ds^24 at t = 0 is a '
        'constant times (s^3-s)^12/(s^3-s)^24: %s; zero on the lift of x = y: %s; zero on the lift of the line at '
        'infinity: %s' % (nm, n, len(CHARTS), len(bad), bool(isconst), bool(vdiag), bool(vinf)))
# negative control
nm0 = names[0]
Ac = dict(A[nm0])
k0 = sorted(Ac)[len(Ac) // 2]
Ac[k0] = Ac[k0] + xx ** 5 * yy ** 6
n3, bad3, _, _ = check(Ac)
say('negative control (%s with x^5 y^6 added to the numerator A_%d): violated: %s' % (nm0, k0, 'yes' if bad3 else 'NO'))
ok &= bool(bad3)

# ---- Part 3: omega_4^6 and omega_4 * eta_20 inside the eigenspace (+,+) ---------------------------------------
pp = [nm for nm in names if nm.startswith('pp')]
if not pp:
    # a file without the eigenspace (+,+): only record that the restrictions to the centre line vanish
    zero = [nm for nm in names if LEADS[nm] == 0]
    say('restriction to the lift of the centre line is zero for: %s (of %d tensors)' % (zero, len(names)))
    ok &= len(zero) == len(names)
    body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
    txt = HERE / ('ts_new24_exact%s.txt' % SUFFIX)
    if not ok:
        print('# DIFFERS')
    elif not txt.exists():
        txt.write_text(body + '# matches\n')
        print('# matches')
    else:
        print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')
    sys.exit(0)
R = {nm: sum((Ak * dX ** k * dY ** (M - k) for k, Ak in A[nm].items()), pari(0)) for nm in pp}
a = (yy - xx) / (yy + xx)
b = 2 / (xx + yy)
da = pari.deriv(a, xx) * dX + pari.deriv(a, yy) * dY
db = pari.deriv(b, xx) * dX + pari.deriv(b, yy) * dY
u0 = a * db - b * da
num = (u0 ** 4 - a ** 2 * db ** 4 - b ** 2 * da ** 4 - 3 * (a ** 2 + b ** 2) * da ** 2 * db ** 2
       + 4 * a * b * da * db * (da ** 2 + db ** 2) + 3 * da ** 2 * db ** 2)
DD = (1 - a ** 2) * (1 - b ** 2) * (1 - (a - b) ** 2) * (1 - (a + b) ** 2)
N4 = num / DD * ((xx ** 3 - xx) * (yy ** 3 - yy) * ((xx + yy) ** 3 - 4 * (xx + yy))) ** 2
d20 = json.loads((HERE / 'new20_exact.json').read_text().split('\n', 1)[1])
E20 = sum((poly2(mons) * dX ** int(k) * dY ** (20 - int(k)) for k, mons in d20['eta20'].items()), pari(0))
TARGETS = {'omega_4^6': N4 ** 6, 'omega_4*eta_20': N4 * E20}
pts = [(2, 3, 1, 5), (4, 7, 3, -2), (5, 2, 1, 1), (-3, 4, 2, 5), (3, 7, 1, -1), (-2, 5, 3, 1), (6, -1, 2, 3),
       (7, 2, -1, 4), (-4, -7, 5, 2)]
ev = lambda P, pt: pari.subst(pari.subst(pari.subst(pari.subst(P, xx, pt[0]), yy, pt[1]), dX, pt[2]), dY, pt[3])
d = len(pp)
Mat = pari.matrix(d, d, [ev(R[nm], pts[i]) for i in range(d) for nm in pp])
indep = pari.matdet(Mat) != 0
ok &= bool(indep)
say('pp_1..pp_%d are linearly independent (determinant of their values at %d points of the tangent bundle is not '
    'zero): %s' % (d, d, bool(indep)))
COEF = {}
for tname, Tg in TARGETS.items():
    rhs = pari.matrix(d, 1, [ev(Tg, pts[i]) for i in range(d)])
    c = pari.matsolve(Mat, rhs)
    cs = [c[0][i] for i in range(d)]
    ident = (Tg - sum((cs[i] * R[pp[i]] for i in range(d)), pari(0))) == 0
    ok &= bool(ident)
    COEF[tname] = cs
    say('%s = sum_j c_j pp_j exactly (identity of polynomials in x, y, dx, dy): %s; c = %s'
        % (tname, bool(ident), [str(v) for v in cs]))
# complement: 7 of the pp_j independent of the two monomials
chosen = []
rows = [COEF['omega_4^6'], COEF['omega_4*eta_20']]
for j in range(d):
    e = [1 if i == j else 0 for i in range(d)]
    trial = rows + [e]
    if int(pari.matrank(pari.matrix(len(trial), d, [v for r_ in trial for v in r_]))) == len(trial):
        rows = trial
        chosen.append(pp[j])
    if len(rows) == d:
        break
say('a basis of the eigenspace (+,+): omega_4^6, omega_4*eta_20 and the complement %s' % chosen)
ok &= len(rows) == d
# centre-line constants relative to omega_4^6
lead6 = sum((COEF['omega_4^6'][i] * LEADS[pp[i]] for i in range(d)), pari(0))
lead_we = sum((COEF['omega_4*eta_20'][i] * LEADS[pp[i]] for i in range(d)), pari(0))
cst = {nm: LEADS[nm] / lead6 for nm in names}
say('centre line, constants relative to omega_4^6 (value of tensor/omega_4^6 on the lifts of the curves over '
    'x + y = 0): omega_4*eta_20: %s; %s' % (lead_we / lead6, '; '.join('%s: %s' % (nm, cst[nm]) for nm in names)))
ok &= lead6 != 0 and all(pari.deriv(v, s) == 0 for v in cst.values())
ker = ['omega_4*eta_20 - (%s)*omega_4^6' % (lead_we / lead6)] + \
      ['%s - (%s)*omega_4^6' % (nm, cst[nm]) if cst[nm] != 0 else nm for nm in chosen] + \
      [nm for nm in names if not nm.startswith('pp')]
nz_other = [nm for nm in names if not nm.startswith('pp') and cst[nm] != 0]
say('tensors of the %d-dimensional space vanishing on the lift of the centre line: dimension %d, basis: %s'
    % (len(names), len(names) - 1 if not nz_other else -1, '; '.join(ker)))
ok &= not nz_other

body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
txt = HERE / ('ts_new24_exact%s.txt' % SUFFIX)
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')
