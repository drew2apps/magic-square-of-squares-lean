# Written by an AI model (ms), not read by a person.
# Controls and side conditions for the S4 claim of galois_web.py.
from sympy import symbols, factor, discriminant, gcd, Poly, factor_list, expand, rem, sqrt, Rational, nroots
a,b,p,z,t = symbols('a b p z t')
G = a**4 - 2*a**2*b**2 + 2*a**2 + b**4 + 2*b**2 - 3
cells = [1 + i*a + j*b for i in (-1,0,1) for j in (-1,0,1) if (i,j)!=(0,0)]
# (1) G coprime to every cell line and to a, b: restrict to the line and check non-zero
for L in cells + [a, b]:
    # parametrise the line L=0
    if Poly(L, b).degree() == 1:
        bb = [s for s in __import__('sympy').solve(L, b)][0]
        r = expand(G.subs(b, bb))
    else:
        aa = __import__('sympy').solve(L, a)[0]; r = expand(G.subs(a, aa))
    assert r != 0, L
print("G restricted to each of the 8 non-centre cell lines and to a=0, b=0: non-zero (G shares no factor with them)")
print("G squarefree? disc wrt a non-zero:", discriminant(G, a) != 0)
print("G over Q factors as:", factor_list(G))
# (2) positive control (D4): x^4 - t has Galois group D4 over Q(t): resolvent cubic must be reducible
def resolvent(Pp, x):
    P = Poly(Pp, x); co = [c/P.LC() for c in P.all_coeffs()]
    _, c3, c2, c1, c0 = co
    return expand(z**3 - c2*z**2 + (c1*c3 - 4*c0)*z - (c1**2 + c0*c3**2 - 4*c0*c2))
print("control D4: resolvent of x^4 - t factors:", factor_list(resolvent(p**4 - t, p)))
# (3) negative control (S4 generic): x^4 + x + t
print("control S4: resolvent of x^4 + x + t:", factor_list(resolvent(p**4 + p + t, p)), " disc:", factor(discriminant(p**4+p+t, p)))
# (4) specialisations of the web quartic at random rational points: Galois group over Q via PARI polgalois
import cypari2; pari = cypari2.Pari()
u = a*p - b
Q = expand(2*a*p*u*(p**2-1) + (u**2-1)*(u**2-3*p**2))
import random; random.seed(1)
cnt = {}
for k in range(300):
    a0 = Rational(random.randint(-50,50), random.randint(1,50)); b0 = Rational(random.randint(-50,50), random.randint(1,50))
    q = Poly(expand(Q.subs({a:a0, b:b0})), p)
    if q.degree() < 4: continue
    den = 1
    for c in q.all_coeffs(): den = __import__('sympy').ilcm(den, c.q)
    coeffs = [int(c*den) for c in q.all_coeffs()]
    f = pari('Pol(%s)' % str(coeffs).replace(' ',''))
    fl = pari.factor(f)
    degs = tuple(sorted(int(pari.poldegree(fl[0][i])) for i in range(len(fl[0]))))
    if degs == (4,):
        g = pari.polgalois(f); key = ('irr', int(g[0]))
    else:
        key = ('red', degs)
    cnt[key] = cnt.get(key, 0) + 1
print("300 random rational points: (irreducible, order of Galois group) or (reducible, degrees):", cnt)
