"""Written by an AI model, not read by a person.

check_2_independence.py (reviewer g1xcheck).  Exact over Q, own engine.
(1) F = eta_20 / omega_4^5 (omega_4^5 built here from the closed form of M3 10.4) at three rational points of the
    tangent bundle: not constant  =>  eta_20 is not a multiple of omega_4^5.
(2) F on the tangent lift of the centre line E = 0 (x + y = 0, dx = -dy) at four points: the constant c.
(3) parity of eta_20 under the Klein group (x <-> y; (x,y) -> (-x,-y)) by evaluation at 3 points.
(4) item 4 of the brief: omega_3 (character T = four corner lines) at the node over (0:0:1), where two lines of T
    pass (n_p = 2): pole orders of the blow-up coefficients c_K against floor(K/2) (parity rule) and
    floor((K+2)/2) (rule G1X-1); omega_3 is regular there (its square is: first-principles orders printed).
Run: python3 -I check_2_independence.py <path to new20_exact.json>
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from check_common import *

path = sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parent.parent / 'tensor_scan_copy' / 'new20_exact.json')
ok = True
eta = load_json_tensor(path, 'eta20')
w4 = to_chart0(omega_ab(4))
w45 = w4.power(5).common_den(chart0_lines(10))
Fe, Fw = eta.F(), w45.F()
ev = lambda F, a, b, d: pari.subst(sub2(F, pari(a), pari(b)), D, pari(d))
vals = []
for a, b, d in (('2', '3', '1/2'), ('5', '-8', '3'), ('1/3', '4', '-2')):
    v = ev(Fe, a, b, d) / ev(Fw, a, b, d)
    vals.append(v)
    print('(1) F(x=%s, y=%s, dx/dy=%s) = %s' % (a, b, d, v))
ok &= len(set(str(v) for v in vals)) == 3
print('(1) F takes %d distinct values at 3 points: eta_20 is not a constant multiple of omega_4^5: %s' % (len(set(str(v) for v in vals)), len(set(str(v) for v in vals)) > 1))
# the centre line x + y = 0 is a branch line: both numerators (over Den^10) vanish on it to order 10; take the
# leading coefficients in f = x + y of the restriction to the direction dx = -dy
Ge = sub2(pari.subst(Fe, D, -1), x, w - x)      # y = f - x, f = w
Gw = sub2(pari.subst(Fw, D, -1), x, w - x)
ve, vw = val(Ge, w), val(Gw, w)
le, lw = pari.polcoef(Ge, ve, w), pari.polcoef(Gw, vw, w)
print('(2) order in f = x + y of the numerators restricted to the tangent direction of the centre line: eta_20: %d, omega_4^5: %d' % (ve, vw))
ratio = le / lw
print('(2) ratio of the leading coefficients (a rational function of x): %s' % ratio)
ok &= ve == vw == 10 and str(ratio) == '-70108146911061867127'
print('(2) constant, equal to -70108146911061867127:', str(ratio) == '-70108146911061867127')
print('(2) leading coefficient of omega_4^5 there, divided by (x^3 - x)^10 * const:', pari.poldegree(lw / (x**3 - x)**10, x) <= 0 if pari.type(lw / (x**3 - x)**10) != 't_RFRAC' else 'not of this form', '(so omega_4^5 restricts to const * (dx^2/(x^3-x))^10 up to the other factors of Den)')
rx = pari.subst(sub2(Fe, x, x), D, 1)
rw = pari.subst(sub2(Fw, x, x), D, 1)
gen = pari.subst(sub2(Fe, x, 2 * x + 3), D, pari('1/2'))
print('(2b) restriction of the numerators to the tangent lift of the line x = y (alpha = 0): eta_20 identically 0: %s, omega_4^5 identically 0: %s; control, the line y = 2x + 3: eta_20 identically 0: %s' % (rx == 0, rw == 0, gen == 0))
ok &= rx == 0 and rw == 0 and gen != 0
# (3) Klein parity: sigma: x<->y, dx<->dy : F(x,y,D) -> D^20 F(y,x,1/D);  nu: F(-x,-y,D) (dx^k dy^(20-k) invariant, Den invariant: degree 90 even?)
a, b, d = pari('2'), pari('3'), pari('1/2')
s1 = ev(Fe, '3', '2', '2') * d**20 / ev(Fe, '2', '3', '1/2')
s2 = ev(Fe, '-2', '-3', '1/2') / ev(Fe, '2', '3', '1/2')
print('(3) eta_20(sigma p)/eta_20(p) (numerators) = %s ; eta_20(nu p)/eta_20(p) (numerators; Den has even degree) = %s' % (s1, s2))

# (4) omega_3: eta' with omega_3 = eta' * sqrt(x y (x+y-2)(x+y+2)), T = {x, y, x+y-2, x+y+2}
a_, b_ = x, y
u0 = a_ - b_ * D
F3 = u0**3 - a_ + b_ * D**3
lines8 = [[1 - a_, 1], [1 + a_, 1], [1 - b_, 1], [1 + b_, 1], [1 - (a_ - b_), 1], [1 + (a_ - b_), 1], [1 - (a_ + b_), 1], [1 + (a_ + b_), 1]]
t3 = Tensor(3, [pari.polcoef(F3, k, D) for k in range(4)], lines8, [1 - a_, 1 + a_, b_])
t3 = chg(t3, y - x, pari(2) + 0 * x, x + y)
# sqrt((1-a^2)(1-b^2)) = sqrt(4 x y (x+y-2)(x+y+2)) / (x+y)^2 : two more powers of (x+y) in the denominator
found = False
for le in t3.lines:
    if prop(le[0], x + y) is not None:
        le[1] += 2
        found = True
if not found:
    t3.lines.append([x + y, 2])
print('(4) eta\' = omega_3 / sqrt(xy(x+y-2)(x+y+2)): denominator', [(str(l), e) for l, e in t3.lines])


def blow_orders(t, pt):
    """plane blow-up chart x = x0 + t, y = y0 + t s: order in t of the coefficient of dt^K ds^(m-K)."""
    m = t.m
    X, Y = pt[0] + w, pt[1] + w * s
    G = pari(0)
    for k in range(m + 1):
        G = G + sub2(t.N[k], X, Y) * D**k * (s * D + w)**(m - k)
    vden = sum(e * val(sub2(l, X, Y), w) for l, e in t.lines)
    return [val(pari.polcoef(G, K, D), w) - vden for K in range(m + 1)]


Tset = [x, y, x + y - 2, x + y + 2]
w32 = to_chart0(omega_ab(6))
for px, py, idx in triple_points(w32):
    P = orig_point(w32, (px, py))
    npt = sum(1 for l in Tset if sub2(l, px, py) == 0)
    o = blow_orders(t3, (px, py))
    poles = [-v if v < INF // 2 else None for v in o]
    g1x = all(poles[K] is None or poles[K] <= (K + npt) // 2 for K in range(4))
    par = all(poles[K] is None or poles[K] <= (K + npt % 2) // 2 for K in range(4))
    sq = min(v for v, e in node_orders(w32, (px, py), idx))
    print('(4) node over %s: n_p = %d; pole orders of c_K (K=0..3; None = the coefficient is 0) of eta\' in the plane blow-up: %s; allowed by G1X-1: %s -> %s; allowed by the parity rule: %s -> %s; first principles (omega_3^2 in the chart (z,h)): min order %d -> omega_3 %s'
          % (P, npt, poles, [(K + npt) // 2 for K in range(4)], 'pass' if g1x else 'fail', [(K + npt % 2) // 2 for K in range(4)], 'pass' if par else 'fail', sq, 'regular' if sq >= 0 else 'has a pole'))
    ok &= (g1x == (sq >= 0))
    if P == (0, 0, 1):
        ok &= (not par) and sq >= 0
print('# matches' if ok else '# DIFFERS')
