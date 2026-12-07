"""Check that the tensor pp_1 is omega_4^6, with omega_4 the 4-differential of the companion paper [Car-RC]
(its equation (eta4hom)), up to a non-zero rational constant.

In the chart x = (E - alpha)/beta, y = (E + alpha)/beta, beta = 1, u = dy/dx, eta_4 = const * Nt / ((x + y) D) dx^4,
with Nt(x, y, u) the numerator of (eta4hom) and D the product of the nine cell lines in the chart. So
eta_1 = N_1 dx^24 / D^12 equals lambda * eta_4^6 if and only if (x + y)^6 N_1 = lambda' * Nt^6 * D^6 as polynomials.
Exact integer arithmetic on dictionaries; SymPy is used only to expand the small polynomial Nt.

    python3 -I eta1check.py TENSORS
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction
import sympy as sp
import minors as MN
from regtriple import WK


def mul3(a, b):
    r = {}
    for k1, c1 in a.items():
        for k2, c2 in b.items():
            k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2])
            r[k] = r.get(k, 0) + c1 * c2
    return {k: v for k, v in r.items() if v}


def pow3(a, n):
    r = {(0, 0, 0): 1}
    for _ in range(n):
        r = mul3(r, a)
    return r


def main():
    names, T = MN.load_tensors(sys.argv[1])
    x, y, u = sp.symbols('x y u')
    E, al, be = (x + y) / 2, (y - x) / 2, sp.Integer(1)
    dE, dal, dbe = (1 + u) / 2, (u - 1) / 2, sp.Integer(0)          # coefficients of dx
    w0, w1, w2 = al * dbe - be * dal, be * dE - E * dbe, E * dal - al * dE
    Nt = (E**2 * w0**4 - al**2 * w1**4 - be**2 * w2**4 - 3 * (al**2 + be**2) * w1**2 * w2**2
          - 4 * al * be * w1 * w2 * (w1**2 + w2**2) + 3 * E**2 * w1**2 * w2**2)
    # the denominator E^2 prod_{c != 0} l_c is a constant multiple of (x + y) D; the constant is printed
    prod = sp.Integer(1)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            if (i, j) != (0, 0):
                prod *= E + i * al + j * be
    D = (x**3 - x) * (y**3 - y) * ((x + y)**3 - 4 * (x + y))
    print('E^2 prod l_c / ((x+y) D) =', sp.simplify(E**2 * prod / ((x + y) * D)))
    NtP = sp.Poly(sp.expand(Nt * 2**8), x, y, u)            # integer coefficients
    Ntd = {m: int(c) for m, c in NtP.terms()}
    assert all(c == int(c) for c in NtP.coeffs())
    Dd = {m: int(c) for m, c in sp.Poly(sp.expand(D), x, y, u).terms()}
    rhs = mul3(pow3(Ntd, 6), pow3(Dd, 6))
    q = T[0]
    N1 = {}
    for k in range(25):
        for (a, b), c in RT_mul(WK[k], q[k]).items():
            N1[(a, b, 24 - k)] = c
    lhs = mul3(pow3({(1, 0, 0): 1, (0, 1, 0): 1}, 6), N1)
    if set(lhs) != set(rhs):
        print('supports differ: pp_1 is NOT a multiple of omega_4^6')
        return
    ratios = {Fraction(lhs[m], rhs[m]) for m in lhs}
    print(f'{len(lhs)} monomials; ratio lhs/rhs constant: {len(ratios) == 1}; ratio = {ratios.pop() if len(ratios) == 1 else "-"}')


def RT_mul(a, b):
    from regtriple import pmul
    return pmul(a, b)


if __name__ == '__main__':
    main()
