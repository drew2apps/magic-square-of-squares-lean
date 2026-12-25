# REV_PARITY. Written with Claude (an AI model), 23 Dec 2026. Tier D.
# (1) F5: P8- = (Re F)^2 + (Im F)^2, F = r^4 - (2+2i) r^3 s - (2+4i) r^2 s^2 + (2+2i) r s^3 + s^4; Res(Re F, Im F).
# (2) Spot check that G+- generate M4a^{+-ab}(Q)/tors on rank-1 twists (ellrank upper bound 1; heights).
import sympy as sp, sys, math, cypari2
sys.path.insert(0, '.')
from rp_curves import coeffs
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
r, s = sp.symbols('r s', real=True); I = sp.I
F = r**4 - (2+2*I)*r**3*s - (2+4*I)*r**2*s**2 + (2+2*I)*r*s**3 + s**4
ReF, ImF = sp.expand(sp.re(sp.expand(F))), sp.expand(sp.im(sp.expand(F)))
P8m = r**8 - 4*r**7*s + 4*r**6*s**2 + 28*r**5*s**3 + 6*r**4*s**4 - 28*r**3*s**5 + 4*r**2*s**6 + 4*r*s**7 + s**8
print('P8- = ReF^2 + ImF^2:', sp.expand(ReF**2 + ImF**2 - P8m) == 0)
x = sp.Symbol('x')
for c in range(3):
    f1 = sp.Poly(sp.expand(ReF.subs(r, r + c*s)), r, s); f2 = sp.Poly(sp.expand(ImF.subs(r, r + c*s)), r, s)
    if f1.coeff_monomial(r**4) != 0 and f2.coeff_monomial(r**4) != 0: break
print('lead coeffs (c =', c, '):', f1.coeff_monomial(r**4), f2.coeff_monomial(r**4))
R = sp.resultant(sp.expand(f1.as_expr().subs({r: x, s: 1})), sp.expand(f2.as_expr().subs({r: x, s: 1})), x)
print('Res(Re F, Im F) =', R, sp.factorint(abs(int(R))))
out = []
for (R_, S_) in [(2, 1), (4, 1), (8, 1), (11, 4), (20, 9), (6, 1), (10, 3), (12, 5)]:
    C = coeffs(R_, S_); a = R_*R_ + 2*R_*S_ - S_*S_; b = R_*R_ - 2*R_*S_ - S_*S_; ab = a*b; N = R_*R_ + S_*S_
    G = {1: [24*(R_**4 + S_**4)*ab**2, 108*(R_*R_ - S_*S_)*N**4*ab**2], -1: [12*(R_**4 + 6*R_*R_*S_*S_ + S_**4)*ab**2, 216*R_*S_*N**4*ab**2]}
    for e in (1, -1):
        E = pari.ellinit(C[('M4a', e)])
        Em = pari.ellminimalmodel(E)
        rk = pari.ellrank(E)
        lo, hi = int(rk[0]), int(rk[1])
        if hi != 1 or lo != 1: out.append(((R_, S_), e, 'rank bounds', lo, hi)); continue
        pts = rk[3]
        if len(pts) == 0: out.append(((R_, S_), e, 'no point returned', lo, hi)); continue
        try:
            sat = pari.ellsaturation(E, pts, 200); P0 = sat[0] if len(sat) else pts[0]; tag = 'sat200'
        except Exception:
            P0 = pts[0]; tag = 'unsat'
        hgen = pari.ellheight(E, P0); hG = pari.ellheight(E, G[e])
        out.append(((R_, S_), e, tag, 'h(G)/h(gen) =', round(float(hG/hgen), 6)))
for o in out: print(o)
