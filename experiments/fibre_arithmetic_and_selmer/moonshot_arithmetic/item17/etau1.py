# Written by an AI model (ms), not read by a person.
# Round 11, item 2: E_tau1 at (12204,9853).  tau-coordinate s = (t-1)/(t+1), t = (1+s)/(1-s).
# f08L(s) = (1-s)^6 F0 F8 FL((1+s)/(1-s)) = g(s^2), g cubic: atom 08L/t : y^2 = g(X), X = s^2.
# f08U(s) = (1-s)^6 F0 F8 FU((1+s)/(1-s)) = gU(s^2); check gU(X) = X^3 g(1/X), so 08U/ti : y^2 = X gU(X) = X^4 g(1/X)
# is y^2 = g(Z), Z = 1/X.  Weierstrass: Y^2 = X^3 + c2 X^2 + c1 c3 X + c0 c3^2 with X_W = c3 X (map 1), X_W = c3/s^2 (map 2).
import sys, json, cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
m, n = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (12204, 9853)
t, s, x = pari('t'), pari('s'), pari('x')
S = m*m + n*n
F0 = m**2 + n**2*t**2; F8 = n**2 + m**2*t**2
FL = (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2; FU = (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2
def mob(f): 
    r = pari.simplify(pari.subst(f, t, (1+s)/(1-s)) * (1-s)**6); assert pari.subst(r, s, -s) == r; return r
gL = pari.substpol(mob(F0*F8*FL), s**2, x); gU = pari.substpol(mob(F0*F8*FU), s**2, x)
assert pari.simplify(gU - x**3 * pari.subst(gL, x, 1/x)) == 0, "gU != X^3 g(1/X)"
c3, c2, c1, c0 = (int(pari.polcoef(gL, k, 'x')) for k in (3, 2, 1, 0))
ainv = [0, c2, 0, c1*c3, c0*c3*c3]
E = pari.ellinit(ainv); Em = pari.ellminimalmodel(E)
tors = pari.elltors(E)
res = dict(pair=[m, n], c=[c3, c2, c1, c0], palindromic=(c0 == c3 and c1 == c2), ainv=ainv,
           minimal=[int(Em[k]) for k in range(5)], conductor=str(pari.ellglobalred(Em)[0]), torsion=str(tors[1]),
           tors_gens=str(tors[2]))
for eff in (0, 1, 2, 4):
    rk = pari.ellrank(Em, eff); res['ellrank_eff%d' % eff] = [int(rk[0]), int(rk[1])]
    res['points'] = str(rk[3])
isos = [pari.ellinit(c) for c in pari.ellisomat(Em, 0, 1)[0]]
res['isogeny_class_size'] = len(isos)
lo, hi = 0, 99
for eff in (0, 1, 2, 4, 6):
    for F in isos:
        rk = pari.ellrank(F, eff); lo = max(lo, int(rk[0])); hi = min(hi, int(rk[1]))
res['rank_over_class'] = [lo, hi]
print(json.dumps(res), flush=True)
