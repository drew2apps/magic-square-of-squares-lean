# Written by an AI model (the conductor), not read by a person.
# Independent check (sympy, not PARI) of PRIME2_NOTE Step 1: E' = D^(2ab), E'' = K^(2b*mn), E08 = L, ELU = L^(-1),
# with the models of models.gp. Isomorphic over Q(m,n) iff j equal and c6/c6' a square times (u^6) -- we test
# j-equality and that c6(E)*c6(F) is a square in Q(m,n)[...] up to sign check via factor_list.
import sympy as sp
m, n, X = sp.symbols('m n X')
a, b = m**2 - n**2, m**2 + n**2
def cubic_model(c):  # y^2 = c3 X^3 + c2 X^2 + c1 X + c0  ->  [0, c2, 0, c1 c3, c0 c3^2]
    c0, c1, c2, c3 = c
    return (0, c2, 0, c1*c3, c0*c3**2)
def inv(A):
    a1, a2, a3, a4, a6 = A
    b2 = a1**2 + 4*a2; b4 = 2*a4 + a1*a3; b6 = a3**2 + 4*a6
    c4 = b2**2 - 24*b4; c6 = -b2**3 + 36*b2*b4 - 216*b6
    return sp.expand(c4), sp.expand(c6)
def even_to_cubic(f):  # f even polynomial in t of degree 6 -> coefficients in X = t^2
    t = sp.Symbol('t'); P = sp.Poly(sp.expand(f(t)), t)
    co = [P.coeff_monomial(t**k) for k in range(0, 7)]
    assert all(sp.simplify(co[k]) == 0 for k in (1, 3, 5))
    return (co[0], co[2], co[4], co[6])
def even4_to_quad_cubic(f):  # f even degree 4 in t -> y^2 = quadratic in X; return as cubic? (handled separately)
    raise NotImplementedError
f0 = lambda t: m**2 + n**2*t**2; f8 = lambda t: n**2 + m**2*t**2
fL = lambda t: (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2; fU = lambda t: (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2
f4 = lambda t: 2*(m**2+n**2)*(t**2+1)
def legendre_form(e1, e2, e3, d=1):  # y^2 = (x-d e1)(x-d e2)(x-d e3)
    s1 = e1+e2+e3; s2 = e1*e2+e1*e3+e2*e3; s3 = e1*e2*e3
    return (0, -d*s1, 0, d*d*s2, -d**3*s3)
def same(A, B):
    c4a, c6a = inv(A); c4b, c6b = inv(B)
    j_eq = sp.simplify(c4a**3*(c4b**3 - c6b**2) - c4b**3*(c4a**3 - c6a**2)) == 0
    r = sp.factor(sp.cancel(c6a / c6b))
    _, fl = sp.factor_list(sp.numer(r) * sp.denom(r))
    sq = all(e % 2 == 0 for _, e in fl) and sp.factor_list(sp.numer(r)*sp.denom(r))[0] > 0
    return j_eq, sq, r
Ep = cubic_model(even_to_cubic(lambda t: f0(t)*f8(t)*f4(t)))
Epp = cubic_model(even_to_cubic(lambda t: fL(t)*fU(t)*f4(t)))
D = legendre_form(0, -m**2, n**2, 2*a*b)
K_tw = None
d = 2*b*m*n
K = (0, -4*m*n*d, 0, b**2*d**2, 0)          # y^2 = x(x^2 - 4mn x + b^2) twisted by d: x -> x/d
L = legendre_form(0, a**2, b**2); Lm = legendre_form(0, a**2, b**2, -1)
print("E' vs D^(2ab):", same(Ep, D)[:2])
print("E'' vs K^(2b mn):", same(Epp, K)[:2])
print("ELU (x(x-4m^2n^2)(x-b^2)) vs L^(-1):", same(legendre_form(0, 4*m**2*n**2, b**2), Lm)[:2])
for name, A, B in (("E'", Ep, D), ("E''", Epp, K), ("ELU", legendre_form(0, 4*m**2*n**2, b**2), Lm)):
    r = same(A, B)[2]; c = sp.factor_list(sp.numer(r)*sp.denom(r))[0]
    print(name, 'constant of c6 ratio:', c, 'square:', sp.sqrt(c).is_rational)
