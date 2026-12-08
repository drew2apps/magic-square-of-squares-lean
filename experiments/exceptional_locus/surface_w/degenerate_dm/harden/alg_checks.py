# Written with Claude (an AI model). push4_harden: exact algebraic checks behind NONARCH_PROOFS.md (sympy).
# Release 0.9.2 (R092): exact algebraic checks (sympy) behind NONARCH_PROOFS.md, Propositions NA-1..3
# (alg_checks.log). Supports the LEDGER row "Theorem 108 and Theorem 108-rho" (section "The surface W", tier D);
# README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sympy as sp
s1, s2, t, y, e0 = sp.symbols('s1 s2 t y e0', nonzero=True)
I = sp.I
mu = s1/s2
# (1) alpha: (t, y) -> (mu/t, i*mu*y/t^2) maps D: e0 y^2 = s1^2 - s2^2 t^4 to itself
Dq = lambda T, Y: e0*Y**2 - (s1**2 - s2**2*T**4)
T2, Y2 = mu/t, I*mu*y/t**2
expr = sp.simplify(Dq(T2, Y2).subs(y, sp.sqrt((s1**2 - s2**2*t**4)/e0)))
print('(1) alpha is an automorphism of D:', expr == 0)
# alpha o iota^{-1}: t -> mu t  (iota: t -> 1/t)
print('(1b) alpha(1/t) =', sp.simplify(mu/(1/t)))
# (2) p | c_h: s1^2 = -s2^2 mod p. D'' (v'' = y2 t^2): e0 v''^2 = s1^2 t^4 - s2^2. Substituting s1^2 -> -s2^2:
A = sp.symbols('A')   # A stands for s2^2, s1^2 -> -A
Dt  = (-A) - A*t**4          # s1^2 - s2^2 t^4
Dtt = (-A)*t**4 - A          # s1^2 t^4 - s2^2
print('(2) p|c_h: D and D\'\' reductions equal:', sp.expand(Dt - Dtt) == 0)
# sigma(t, y) = (1/t, y/t^2) is an involution of Dred: e0 y^2 = -A(1 + t^4), fixed points t = +-1
Dred = lambda T, Y: e0*Y**2 + A*(1 + T**4)
yy = sp.sqrt(-A*(1 + t**4)/e0)
print('    sigma in Aut(D~):', sp.simplify(Dred(1/t, yy/t**2)) == 0)
# (3) p | ab: s1^2 = s2^2 mod p (A := s1^2 = s2^2). rescaled Y1^2 = A(1 - t^4), V''^2 = A(t^4 - 1): V'' = +-i Y1
Y1 = sp.sqrt(A*(1 - t**4))
print('(3) p|ab: (i Y1)^2 - A(t^4-1) =', sp.simplify((I*Y1)**2 - A*(t**4 - 1)))
D3 = lambda T, Y: Y**2 - A*(1 - T**4)
sig = lambda T, Y: (1/T, I*Y/T**2)
T1_, Y1_ = sig(t, Y1)
print('    sigma in Aut(D~):', sp.simplify(D3(T1_, Y1_)) == 0)
T2_, Y2_ = sig(T1_, Y1_)
print('    sigma^2 =', (sp.simplify(T2_), sp.simplify(Y2_/Y1)), '* Y1  (hyperelliptic involution)')
# (4) branch-point distances: mu^2 - mu^-2 = ab c_h / (s1 s2)^2
print('(4) mu^2 - mu^-2 - ab*c_h/(s1 s2)^2 =', sp.simplify(mu**2 - mu**-2 - (s1**2 - s2**2)*(s1**2 + s2**2)/(s1*s2)**2))
# (5) degrees: m = sum chi N(1 +- c alpha) = 8 Re(c alpha)
N = lambda z: sp.expand(z*sp.conjugate(z))
for c in (1, I):
    for alpha in (-1, I, -I):
        d = [N(1 + c*alpha), N(1 - c*alpha), N(-1 + c*alpha), N(-1 - c*alpha)]
        m = d[0] - d[1] - d[2] + d[3]
        print(f'(5) c={c}, alpha={alpha}: degrees on C+ = {d}, m = {m}, |g(x+)| = |m| L/4 = {abs(m)}/4 L')
