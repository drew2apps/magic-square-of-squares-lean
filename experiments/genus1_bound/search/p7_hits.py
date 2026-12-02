"""Written by an AI model (g1c), not read by a person.
The 12 non-D4-invariant hits of quartic_b0.py at p = 7: singular points over F_49, and D4-orbit structure."""
import itertools
p = 7
# F_49 = F_7[i]/(i^2+1)  (x^2+1 irreducible mod 7)
def mul(a, b): return ((a[0]*b[0] - a[1]*b[1]) % p, (a[0]*b[1] + a[1]*b[0]) % p)
def add(a, b): return ((a[0]+b[0]) % p, (a[1]+b[1]) % p)
def smul(c, a): return ((c*a[0]) % p, (c*a[1]) % p)
ZERO, ONE = (0, 0), (1, 0)
F49 = [(x, y) for x in range(p) for y in range(p)]
MONO = [(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)]
hits_txt = """2*E**4 + 6*E**2*al**2 + 6*E**2*be**2 + al**2*be**2
E**4 + 2*E**3*al + 6*E**2*al**2 + 5*E*al**3 + 2*al**4 + al**2*be**2 + be**4
E**4 + 5*E**3*al + 6*E**2*al**2 + 2*E*al**3 + 2*al**4 + al**2*be**2 + be**4
5*E**4 + 5*E**2*al**2 + 5*E**2*be**2 + al**4 + 5*al**2*be**2 + be**4
5*E**4 + 3*E**3*al + 5*E**2*al**2 + 5*E**2*be**2 + 4*E*al**3 + 3*E*al*be**2 + al**4 + 2*al**2*be**2 + be**4
5*E**4 + 4*E**3*al + 5*E**2*al**2 + 5*E**2*be**2 + 3*E*al**3 + 4*E*al*be**2 + al**4 + 2*al**2*be**2 + be**4
4*E**4 + 6*E**2*al**2 + 6*E**2*be**2 + al**4 + 5*al**2*be**2 + be**4
4*E**4 + E**3*be + 3*E**2*be**2 + 6*E*be**3 + 4*al**4 + 4*al**2*be**2 + be**4
5*E**4 + 4*E**3*al + 3*E**3*be + 4*E**2*al**2 + 6*E**2*al*be + 4*E**2*be**2 + 2*E*al**3 + 6*E*al**2*be + E*al*be**2 + 5*E*be**3 + al**4 + 2*al**2*be**2 + be**4
5*E**4 + 3*E**3*al + 3*E**3*be + 4*E**2*al**2 + E**2*al*be + 4*E**2*be**2 + 5*E*al**3 + 6*E*al**2*be + 6*E*al*be**2 + 5*E*be**3 + al**4 + 2*al**2*be**2 + be**4
5*E**4 + 3*E**3*be + 5*E**2*al**2 + 5*E**2*be**2 + 3*E*al**2*be + 4*E*be**3 + al**4 + 2*al**2*be**2 + be**4
5*E**4 + 4*E**3*be + 5*E**2*al**2 + 5*E**2*be**2 + 4*E*al**2*be + 3*E*be**3 + al**4 + 2*al**2*be**2 + be**4
5*E**4 + 4*E**3*al + 4*E**3*be + 4*E**2*al**2 + E**2*al*be + 4*E**2*be**2 + 2*E*al**3 + E*al**2*be + E*al*be**2 + 2*E*be**3 + al**4 + 2*al**2*be**2 + be**4
5*E**4 + 3*E**3*al + 4*E**3*be + 4*E**2*al**2 + 6*E**2*al*be + 4*E**2*be**2 + 5*E*al**3 + E*al**2*be + 6*E*al*be**2 + 2*E*be**3 + al**4 + 2*al**2*be**2 + be**4
4*E**4 + 6*E**3*be + 3*E**2*be**2 + E*be**3 + 4*al**4 + 4*al**2*be**2 + be**4"""
import sympy as sp
E, al, be = sp.symbols('E al be')
hits = []
for line in hits_txt.splitlines():
    P = sp.Poly(sp.sympify(line, locals={'E': E, 'al': al, 'be': be}), E, al, be)
    hits.append({m: int(c) % p for m, c in zip(P.monoms(), P.coeffs())})
def evalF(F, x):
    tot = ZERO
    for (a, b, c), coef in F.items():
        term = (coef, 0)
        for _ in range(a): term = mul(term, x[0])
        for _ in range(b): term = mul(term, x[1])
        for _ in range(c): term = mul(term, x[2])
        tot = add(tot, term)
    return tot
def deriv(F, k):
    D = {}
    for m, coef in F.items():
        if m[k] > 0:
            mm = list(m); mm[k] -= 1
            D[tuple(mm)] = (D.get(tuple(mm), 0) + coef * m[k]) % p
    return D
pts = []
for a in F49:
    for b in F49:
        pts.append((ONE, a, b))
for b in F49:
    pts.append((ZERO, ONE, b))
pts.append((ZERO, ZERO, ONE))
for idx, F in enumerate(hits):
    grads = [deriv(F, k) for k in range(3)]
    sing = [x for x in pts if all(evalF(G, x) == ZERO for G in grads)]
    print('hit %2d: singular points over F_49: %d %s' % (idx, len(sing), sing[:4]))
