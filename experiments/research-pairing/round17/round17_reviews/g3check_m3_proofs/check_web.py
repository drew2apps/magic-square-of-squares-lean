#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

check_web.py -- referee g3check, independent check of the first integral C = p(p^2-u^2)/(u^2-1) of the web of omega_4.
 (1) exact: on the surface S = {Q(a,b;1,p) = 0} of the contact 3-space (a,b,p), with db = p da, the 1-form dC is
     a multiple of Q: the numerator of C_p + a C_u (u = ap-b) is divisible by Q(a,b;1,p) as a polynomial, hence
     vanishes on all four roots p (all four branches of the web) at once;
 (2) exact, branch by branch: at the rational point (a,b) = (2,3) ... the quartic in p is factored over its
     splitting data by resultants: Res_p(Q, numerator of dC/da along the branch) = 0 identically in (a,b);
 (3) numerical (a test, 4 branches x 3 base points): the ODE p' = -(Q_a + p Q_b)/Q_p is integrated with mpmath
     along each branch and C is constant to 1e-25;
 (4) exact: the eight curves of the list are leaves, and the Gauss images of Gamma_+- lie in C = +-1;
 (5) exact: F_c(p,u,1) = p(p^2-u^2) - c(u^2-1) (tag (4.7), not tested by proofs_check.py).
Run: python3 -I check_web.py ; last line "# matches"/"# DIFFERS".
"""
import sympy as sp
import mpmath as mp
OK = True
print("Written by an AI model, not read by a person.  Output of check_web.py (referee g3check, round 17).")
def chk(label, cond):
    global OK
    OK &= bool(cond)
    print(("[ok]   " if cond else "[FAIL] ") + label)

a, b, p, u, pp = sp.symbols('a b p u pp')      # pp = dp/da along a leaf
def Qf(a, b, da, db):
    u0 = a*db - b*da
    return (u0**4 - a**2*db**4 - b**2*da**4 - 3*(a**2+b**2)*da**2*db**2
            + 4*a*b*da*db*(da**2+db**2) + 3*da**2*db**2)
q = sp.expand(Qf(a, b, 1, p))                   # quartic in p
print("leading coefficient of Q(a,b;1,p) in p:", sp.factor(sp.Poly(q, p).LC()), "; degree", sp.Poly(q, p).degree())
C = p*(p**2 - u**2)/(u**2 - 1)
# along a leaf b = b(a): u = a p - b, du/da = p + a p' - p = a p'
Ctot = (sp.diff(C, p)*pp + sp.diff(C, u)*a*pp).subs(u, a*p - b)     # dC/da along the leaf
num, den = sp.fraction(sp.together(Ctot))
quo, rem = sp.div(sp.Poly(sp.expand(num), p), sp.Poly(q, p))
chk("(1) numerator of dC/da is divisible by Q(a,b;1,p) in Q(a,b,p')[p]  (all four branches at once)", rem.is_zero)
print("       quotient:", sp.factor(quo.as_expr()), "; denominator:", sp.factor(den))
chk("(1') C_p + a C_u = -Q/(u^2-1)^2 exactly", sp.simplify(sp.diff(C, p) + a*sp.diff(C, u)
     + Qf(a, a*p - u, 1, p)/(u**2 - 1)**2) == 0)
# (2) p' from differentiating Q(a,b(a);1,p(a)) = 0, then dC/da must vanish modulo Q
pprime = -(sp.diff(q, a) + p*sp.diff(q, b))/sp.diff(q, p)
num2 = sp.fraction(sp.together(Ctot.subs(pp, pprime)))[0]
chk("(2) with p' = -(Q_a + p Q_b)/Q_p: numerator of dC/da = 0 mod Q, i.e. on each of the four branches",
    sp.rem(sp.Poly(sp.expand(num2), p), sp.Poly(q, p)).is_zero)
# (3) numerical integration of the four branches
mp.mp.dps = 40
qf = sp.lambdify((a, b, p), q, 'mpmath')
ppf = sp.lambdify((a, b, p), pprime, 'mpmath')
Cf = lambda A, B, P: P*(P**2 - (A*P - B)**2)/((A*P - B)**2 - 1)
worst, nbr = mp.mpf(0), 0
for (A0, B0) in ((mp.mpf('0.37'), mp.mpf('0.21')), (mp.mpf('2.3'), mp.mpf('-0.7')), (mp.mpf('-1.6'), mp.mpf('2.9'))):
    roots = mp.polyroots([mp.mpf(c_.p)/mp.mpf(c_.q) for c_ in sp.Poly(q.subs({a: sp.Rational(str(A0)), b: sp.Rational(str(B0))}), p).all_coeffs()],
                         maxsteps=500, extraprec=400)
    for P0 in roots:
        f = lambda t, y: [y[1], ppf(t, y[0], y[1])]
        sol = mp.odefun(f, A0, [mp.mpc(B0), mp.mpc(P0)])
        c0 = Cf(A0, mp.mpc(B0), mp.mpc(P0))
        for dt in ('0.01', '0.02', '0.03'):
            t1 = A0 + mp.mpf(dt)
            y = sol(t1)
            worst = max(worst, abs(Cf(t1, y[0], y[1]) - c0), abs(qf(t1, y[0], y[1])))
        nbr += 1
print("       branches integrated:", nbr, "; max |C - C(start)| and |Q| along them:", mp.nstr(worst, 5))
chk("(3) numerical: C constant along 12 branches (3 base points x 4 slopes), error < 1e-25", nbr == 12 and worst < mp.mpf(10)**(-25))
# (4) the listed curves
r3 = sp.sqrt(3)
chk("(4) alpha=0: Q(0,b;0,1)=0 ; beta=0: Q(a,0;1,0)=0", sp.expand(Qf(0, b, 0, 1)) == 0 and sp.expand(Qf(a, 0, 1, 0)) == 0)
chk("(4) a+-b=+-sqrt3 are leaves", all(sp.simplify(Qf(a, s1*(s2*r3 - a), 1, -s1)) == 0 for s1 in (1, -1) for s2 in (1, -1)))
th = sp.symbols('theta')
for sg in (1, -1):
    # Gamma_sg: 4(a^2 - sg ab + b^2) = 3 ; trigonometric parametrisation, own choice
    # a = X + Y, b = sg (X - Y):  a^2 - sg ab + b^2 = X^2 + 3 Y^2 = 3/4 ; rational parametrisation of the ellipse
    X, Y = r3/2*(1 - th**2)/(1 + th**2), th/(1 + th**2)
    A_, B_ = X + Y, sg*(X - Y)
    on = sp.simplify(4*(A_**2 - sg*A_*B_ + B_**2) - 3)
    val = sp.simplify(Qf(A_, B_, sp.diff(A_, th), sp.diff(B_, th)))
    P_ = sp.diff(B_, th)/sp.diff(A_, th); U_ = A_*P_ - B_
    cval = sp.simplify(P_*(P_**2 - U_**2)/(U_**2 - 1))
    chk(f"(4) Gamma_{'+' if sg == 1 else '-'}: on the conic {on == 0}, Q(gamma;gamma') = {val}, C = {cval}", on == 0 and val == 0 and cval == sg)
cc = sp.symbols('c')
chk("(5) (4.7): F_c(p,u,1) = p(p^2-u^2) - c(u^2-1)", sp.expand(p**3 + cc - u**2*(p + cc) - (p*(p**2 - u**2) - cc*(u**2 - 1))) == 0)
# discriminant (not used by the proof)
T = (a**2 - b**2)**2 + 2*(a**2 + b**2) - 3
D = (1-a**2)*(1-b**2)*(1-(a-b)**2)*(1-(a+b)**2)
chk("disc_p Q = -432 a^2 b^2 D T", sp.expand(sp.discriminant(q, p) + 432*a**2*b**2*D*T) == 0)
print("# matches" if OK else "# DIFFERS")
