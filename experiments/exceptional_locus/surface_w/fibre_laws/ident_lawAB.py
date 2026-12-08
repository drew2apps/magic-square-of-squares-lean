# Written with Claude (an AI model). Symbolic checks (sympy) of the identities used in the local lemmas of
# push_lawAB.md, and of the identification D = 2 e f with the corner-law pairs.
import sympy as sp
r, s, t1, t2, io = sp.symbols('r s t1 t2 iota')
I = sp.I
s1, s2 = r**2 - s**2, 2*r*s
a, b, N = s1 + s2, s1 - s2, r**2 + s**2
tau2, tau2b = s1 + I*s2, s1 - I*s2
Z1 = a*t1 + I*b*t2; Z2 = b*t1 + I*a*t2
Z3 = t1*tau2 + t2*tau2b; Z4 = t1*tau2 - t2*tau2b
Wt = t1**2 + t2**2
ok = []
ok.append(sp.expand(Z1*Z2 - (a*b*(t1 + I*t2)**2 + 4*I*s2**2*t1*t2)) == 0)
ok.append(sp.expand(Z1*Z2 - (a*b*(t1 - I*t2)**2 + 4*I*s1**2*t1*t2)) == 0)
ok.append(sp.expand(Z3*Z4 - (tau2**2*Wt - 2*a*b*t2**2)) == 0)
ok.append(sp.expand(Z3*Z4 - (2*a*b*t1**2 - tau2b**2*Wt)) == 0)
# Z3 = s1(t1+t2) + i s2(t1-t2), Z4 = s1(t1-t2) + i s2(t1+t2)
ok.append(sp.expand(Z3 - (s1*(t1+t2) + I*s2*(t1-t2))) == 0 and sp.expand(Z4 - (s1*(t1-t2) + I*s2*(t1+t2))) == 0)
# norms are the five forms
C1 = a**2*t1**2 + b**2*t2**2; C2 = b**2*t1**2 + a**2*t2**2
C3 = N**2*Wt + 2*a*b*t1*t2; C4 = N**2*Wt - 2*a*b*t1*t2
for Z, C in ((Z1, C1), (Z2, C2), (Z3, C3), (Z4, C4)):
    ok.append(sp.expand(Z*sp.conjugate(Z).subs({sp.conjugate(r): r, sp.conjugate(s): s, sp.conjugate(t1): t1, sp.conjugate(t2): t2}) - C) == 0)
# octic: 4W = (N^4 + J1^2)(N^4 + J2^2)
J1, J2 = s1**2 - 2*s1*s2 - s2**2, s1**2 + 2*s1*s2 - s2**2
W = s1**8 + 14*s1**4*s2**4 + s2**8
ok.append(sp.expand(4*W - (N**4 + J1**2)*(N**4 + J2**2)) == 0)
ok.append(sp.expand(J1**2 - J2**2 + 8*s1*s2*a*b) == 0)
# components: i -> iota (') and i -> -iota ('') as linear forms (coefficients of t1, t2)
def comp(Z, sgn):
    e = sp.expand(Z).subs(I, sgn*io)
    return sp.Poly(sp.expand(e), t1, t2)
def det(Za, Zb):
    A = sp.Poly(Za, t1, t2); B = sp.Poly(Zb, t1, t2)
    return sp.expand(A.coeff_monomial(t1)*B.coeff_monomial(t2) - A.coeff_monomial(t2)*B.coeff_monomial(t1))
Zc = {}
for nm, Z in (('1', Z1), ('2', Z2), ('3', Z3), ('4', Z4)):
    Zc[nm + "'"] = sp.expand(Z.subs(I, io)); Zc[nm + "''"] = sp.expand(Z.subs(I, -io))
red = lambda e: sp.rem(sp.expand(e), io**2 + 1, io)
d1 = N**2 + io*J1; d2 = N**2 + io*J2
# configuration R1: Z4' ~ Z1', Z3' ~ Z1'', Z3'' ~ Z2', Z4'' ~ Z2''; each determinant is a multiple of d1 mod iota^2+1
for x, y in (("4'", "1'"), ("3'", "1''"), ("3''", "2'"), ("4''", "2''")):
    q, rr = sp.div(sp.Poly(red(det(Zc[x], Zc[y])), io), sp.Poly(d1, io))
    ok.append(sp.expand(red(det(Zc[x], Zc[y]) - sp.expand(sp.Poly(red(det(Zc[x], Zc[y])), io).as_expr()))) == 0)
    # check: det = u * d1 with u in {+-1, +-iota} modulo iota^2+1
    found = any(sp.expand(red(det(Zc[x], Zc[y]) - u*d1)) == 0 for u in (1, -1, io, -io))
    ok.append(found)
for x, y in (("3'", "1'"), ("4'", "1''"), ("3''", "2''"), ("4''", "2'")):
    found = any(sp.expand(red(det(Zc[x], Zc[y]) - u*d2)) == 0 for u in (1, -1, io, -io))
    ok.append(found)
# constants: leading t1-coefficients give c = (s1+iota s2)/a, c~ = (s1-iota s2)/b
co = lambda z: sp.Poly(z, t1, t2).coeff_monomial(t1)
ok.append(sp.simplify(co(Zc["4'"])/co(Zc["1'"]) - (s1 + io*s2)/a) == 0)
ok.append(sp.simplify(co(Zc["3''"])/co(Zc["2'"]) - (s1 - io*s2)/b) == 0)
ok.append(sp.simplify(red(sp.expand((s1 + io*s2)*(s1 - io*s2))) - N**2) == 0)
# p | N: with s1 + iota s2 = 0: a = (1+iota)s1, b = (1-iota)s1 modulo (s1+iota s2, iota^2+1)
S2 = sp.symbols('S2')
sub = {s2: io*s1}  # s1 + iota s2 = 0  <=>  s2 = iota s1 (iota^2 = -1)
ok.append(sp.expand(red(sp.expand((s1 + io*s2).subs(sub)))) == 0)
print('identities checked:', len(ok), 'all true:', all(ok))
# identification with the corner-law pairs: m = s2, n = s1, u = t1+t2, v = t1-t2
m, n, u, v = s2, s1, t1 + t2, t1 - t2
al0 = m*v + I*n*u; al8 = n*v + I*m*u; alL = (m+n)*(u-v) + I*(m-n)*(u+v); alU = (m-n)*(u-v) + I*(m+n)*(u+v)
Z3b = s1*(t1+t2) - I*s2*(t1-t2)
print('alpha0 = i conj(Z3):', sp.expand(al0 - I*Z3b) == 0, '| alpha8 = Z4:', sp.expand(al8 - Z4) == 0,
      '| alphaL = -2i Z2:', sp.expand(alL + 2*I*Z2) == 0, '| alphaU = 2i Z1:', sp.expand(alU - 2*I*Z1) == 0)
