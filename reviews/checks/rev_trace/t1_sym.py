# Written with Claude (an AI model), agent REV_TRACE, 23 Dec 2026. Own derivation of the trace identity (sympy, exact).
# Setting: rational s1, s2; P = p1 + i p2 (any Gaussian, norm k); u a unit; h rational; sigma = x + i y.
#   t1 + i t2 := u*P*sigma^2/h ;  Z1 = s1 (t1+it2) + s2 (t1-it2),  Z2 = s1 (t1+it2) - s2 (t1-it2)
# If Z1 Z2 = d*gam^2 (d rational), W := sigma/conj(sigma), y := gam/(conj(u P) conj(sigma)^2 / h) satisfy
#   d y^2 = S1^2 W^4 - s2^2 with S1 = s1 * rho, rho = (uP)/(conj(uP)) ; and Q = (d S1^2 W^2, d^2 S1^2 W y) lies on
#   Y^2 = X^3 - (d s1 s2 rho)^2 X.  rho = k*lam^2 with lam = uP/k, so phi(X,Y) = (X/lam^2, Y/lam^3) lands on
#   E_m : Y^2 = X^3 - m^2 X, m = d s1 s2 k (over Q).  Kummer coordinates of phi(Q) (mod K*^2), then norms.
import sympy as sp
x, y, p1, p2, s1, s2, d, h = sp.symbols('x y p1 p2 s1 s2 d h', real=True)
I = sp.I
def cj(z): return sp.conjugate(z)
ok = True
for u in [1, I, -1, -I]:
    P = p1 + I*p2; k = p1**2 + p2**2; sig = x + I*y
    T = u*P*sig**2/h; Tb = cj(T)
    Z1 = s1*T + s2*Tb; Z2 = s1*T - s2*Tb
    rho = (u*P)/cj(u*P); S1 = s1*rho; W = sig/cj(sig)
    # y^2 * d = S1^2 W^4 - s2^2 with y = gam/(Tb/ (1)) : Z1 Z2 = Tb^2 (S1^2 W^4 - s2^2)
    e1 = sp.simplify(sp.expand(Z1*Z2 - Tb**2*(S1**2*W**4 - s2**2)))
    # Q on Y^2 = X^3 - (d S1 s2)^2 X : X = d S1^2 W^2, Y = d^2 S1^2 W yy with d yy^2 = S1^2W^4 - s2^2
    yy = sp.Symbol('yy'); X = d*S1**2*W**2; Y = d**2*S1**2*W*yy
    e2 = sp.simplify(sp.expand((Y**2 - (X**3 - (d*S1*s2)**2*X)).subs(yy**2, (S1**2*W**4 - s2**2)/d)))
    e2 = sp.simplify(Y**2 - X**3 + (d*S1*s2)**2*X); e2 = sp.simplify(e2.subs(yy, sp.sqrt((S1**2*W**4 - s2**2)/d)))
    lam = u*P/k; m = d*s1*s2*k
    e3 = sp.simplify(rho - k*lam**2)
    Xp = X/lam**2
    # Kummer coordinates of phi(Q) on E_m with roots (0, m, -m): Xp, Xp - m, Xp + m
    c2 = sp.simplify((Xp - m) - (d*S1*Z2/Tb)/lam**2)      # claim: X - d S1 s2 = d S1 Z2 / Tb
    c3 = sp.simplify((Xp + m) - (d*S1*Z1/Tb)/lam**2)
    # norms: N(d S1 Z2 / Tb / lam^2) = d^2 s1^2 N(Z2) / (N(T) N(lam)^2); N(T) = k N(sigma)^2/h^2; N(lam) = 1/k
    NT = sp.simplify(T*Tb - k*(x**2 + y**2)**2/h**2)
    Nrho = sp.simplify(rho*cj(rho) - 1)
    print('u =', u, ' Z1Z2 id:', e1 == 0, ' Q on curve:', e2 == 0, ' rho = k lam^2:', e3 == 0,
          ' X-m id:', c2 == 0, ' X+m id:', c3 == 0, ' N(T) id:', NT == 0, ' N(rho)=1:', Nrho == 0)
    ok &= all(z == 0 for z in [e1, e2, e3, c2, c3, NT, Nrho])
# Conclusion of norms (by hand from the identities): N(X') = d^2 N(S1)^2 N(W)^2 / N(lam)^4 = (d s1^2 k^2)^2 (square);
# N(X'-m) = d^2 s1^2 N(Z2) * k^2 * h^2 / (k N(sigma)^2) == k N(Z2) mod Q*^2 ; likewise N(X'+m) == k N(Z1).
print('ALL IDENTITIES:', ok)
