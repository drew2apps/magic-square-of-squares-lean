"""Written by an AI model (g2), not read by a person.
Exact (b, r, genus) of the components of V over a RATIONAL plane curve given by a parametrisation
phi(t) = (E(t), alpha(t), beta(t)) (polynomials over Q or Q(i), no common factor, birational onto the image).
Odd points: irreducible factors (over the given field) of l_c o phi with odd multiplicity, plus t = infinity when
d - deg(l_c o phi) is odd.  b = total degree of the distinct odd factors (+1 for infinity); r = affine F_2-rank of
the u_c over the basis of factors (equal to the rank over the roots, the u_c being unions of Galois orbits).
genus = 1 + 2^(r-2) (b - 4) (M3-12, Lemma lem:genera).  Also a birationality test (fibre of a random point)."""
import sympy as sp
from fractions import Fraction as Fr
t = sp.symbols('t')
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]

def affine_rank(vecs):
    v0 = vecs[0]; rows = [v ^ v0 for v in vecs[1:]]; rows = [r for r in rows if r]; rank = 0
    while rows:
        piv = max(rows); rank += 1; hb = piv.bit_length() - 1
        rows = [r ^ piv if (r >> hb) & 1 else r for r in rows if r != piv]; rows = [r for r in rows if r]
    return rank

def normalise(phi):
    """clear denominators, remove common factor"""
    phi = [sp.together(sp.sympify(f)) for f in phi]
    den = sp.lcm([sp.denom(f) for f in phi])
    phi = [sp.expand(sp.cancel(f * den)) for f in phi]
    g = sp.gcd_list(phi)
    return [sp.expand(sp.cancel(f / g)) for f in phi]

def birational(phi, ext, t0=sp.Rational(7, 3)):
    v0 = [f.subs(t, t0) for f in phi]
    cr = [sp.expand(phi[1] * v0[2] - phi[2] * v0[1]), sp.expand(phi[2] * v0[0] - phi[0] * v0[2]),
          sp.expand(phi[0] * v0[1] - phi[1] * v0[0])]
    g = sp.gcd_list([c for c in cr if c != 0], extension=ext) if any(c != 0 for c in cr) else None
    return sp.Poly(g, t).degree() == 1 if g is not None else False

def invariants(phi, ext=None):
    phi = normalise(phi)
    d = max(sp.Poly(f, t).degree() for f in phi)
    factors = []; u = {}
    for c in CELLS:
        f = sp.expand(phi[0] + c[0] * phi[1] + c[1] * phi[2])
        if f == 0: return None   # a cell line
        P = sp.Poly(f, t)
        mask = 0
        if (d - P.degree()) % 2 == 1:
            if 'inf' not in factors: factors.append('inf')
            mask |= 1 << factors.index('inf')
        fl = sp.factor_list(f, t, extension=ext) if ext else sp.factor_list(f, t)
        for q, e in fl[1]:
            if e % 2 == 1:
                qm = sp.Poly(q, t).monic().as_expr()
                qm = sp.expand(qm)
                key = None
                for k, fk in enumerate(factors):
                    if fk != 'inf' and sp.expand(fk - qm) == 0: key = k
                if key is None: factors.append(qm); key = len(factors) - 1
                mask |= 1 << key
        u[c] = mask
    b = sum(1 if fk == 'inf' else sp.Poly(fk, t).degree() for fk in factors)
    r = affine_rank([u[c] for c in CELLS])
    g = 1 + Fr(2 ** r, 4) * (b - 4)
    return dict(d=d, b=b, r=r, genus=g)

if __name__ == '__main__':
    # controls: alpha = 0 (E = 1, alpha = 0? -> parametrise the line alpha = 0 as (1, 0, t)): genus 0
    print('alpha=0:', invariants([1, 0, t]))
    print('alpha=beta:', invariants([1, t, t]))
    print('general line (1, 2t+1/3, 5t - 2/7):', invariants([1, 2 * t + sp.Rational(1, 3), 5 * t - sp.Rational(2, 7)]))
    # Gamma_+ : 4(al^2 - al be + be^2) = 3E^2 : rational point (E, al, be) = (2, 1, 2)?  4(1 - 2 + 4) = 12 = 3*4 ok
    # parametrise through (2,1,2): lines through it
    E, al, be, m = sp.symbols('E al be m')
    Q = 4 * (al**2 - al * be + be**2) - 3 * E**2
    # point P0 = (2, 1, 2); direction (0, 1, m): P0 + s*(0,1,m), solve for s != 0
    s = sp.symbols('s')
    expr = sp.expand(Q.subs({E: 2, al: 1 + s, be: 2 + s * m}))
    sol = sp.solve(sp.cancel(expr / s), s)[0]
    phi = [2, 1 + sol, 2 + sol * m]
    print('Gamma_+:', invariants([sp.sympify(f).subs(m, t) for f in phi]))
