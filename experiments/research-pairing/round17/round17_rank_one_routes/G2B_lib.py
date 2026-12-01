"""Written by an AI model, not read by a person.

G2B_lib.py: common code of experiments/research-pairing/round17_rank_one_routes (round 17, sub-agent g2b).

The fibre curve C of the five forms at a ratio (m : n), in the affine parameter t:
    F0 = m^2 + n^2 t^2,  F8 = n^2 + m^2 t^2,  F4 = 2 S (t^2 + 1)   (the class of S (t^2 + 1)/2;  S = m^2 + n^2),
    L = (m+n)^2 (t-1)^2 + (m-n)^2 (t+1)^2 = 2 (S t^2 - 4 m n t + S),   U = L(-t) = 2 (S t^2 + 4 m n t + S).
C: y_i^2 = F_i(t) (i = 0, 8, 4, L, U) is a (Z/2)^5-cover of P^1 of genus 49; for a non-empty subset I of the five
forms Y_I: y^2 = prod_{i in I} F_i is a quotient of C, and Jac C ~ prod_I Jac Y_I (31 factors).
Involutions of P^1 permuting the forms:  iota: t -> -t (L <-> U),  tau: t -> 1/t (F0 <-> F8),  iota tau.
In x = t^2:  F0 = m^2 + n^2 x,  F8 = n^2 + m^2 x,  F4 = 2S (x + 1),  LU = 4 (S^2 x^2 + (2 S^2 - 16 m^2 n^2) x + S^2).

The elliptic curves with two maps of the kind (x, 1/x) (all models  y^2 = cubic or quartic in x = t^2):
    Ea :  y^2 = F0 F8 F4 (x)                  maps  x = t^2 (from Y_084)   and  x = 1/t^2 (from Y_084)
    Bp :  y^2 = F0 LU (x)          ("E+-")    maps  x = t^2 (from Y_0LU)   and  x = 1/t^2 (from Y_8LU / iota h)
    Bm :  w^2 = x F0 LU (x)        ("E-+")    maps  x = t^2 (Y_0LU/iota h) and  x = 1/t^2 (from Y_8LU / iota)
    P04:  w^2 = x F0 F4 (x)                   maps  x = t^2 (Y_04/iota h)  and  x = 1/t^2 (from Y_84 / iota h)
    D2 :  y^2 = F0 F4 LU (x)                  maps  x = t^2 (Y_04LU/iota)  and  x = 1/t^2 (from Y_84LU / iota)
Needs cypari2 (PARI as a library).  No Sage.
"""
from math import gcd
import cypari2

pari = cypari2.Pari()
pari.allocatemem(600 * 10 ** 6, silent=True)
pari.default('parisizemax', 1500 * 10 ** 6)
NAMES = ('0', '8', '4', 'L', 'U')


def ratio(r, s, typ):
    """The exceptional ratio of the pair (r, s): 'sq' (m^2 + n^2 = k^2) or 'tw' (m^2 + n^2 = 2 k^2), m > n > 0."""
    if typ == 'sq':
        m, n = r * r - s * s, 2 * r * s
    else:
        m, n = r * r + 2 * r * s - s * s, abs(r * r - 2 * r * s - s * s)
    g = gcd(m, n)
    m, n = m // g, n // g
    return max(m, n), min(m, n)


def partner(m, n):
    a, b = m + n, m - n
    g = gcd(a, b)
    return a // g, abs(b) // g


def pairs(rmax, rmin=2):
    return [(r, s) for r in range(rmin, rmax + 1) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2 == 1]


def forms_t(m, n):
    """The five forms as PARI polynomials in t."""
    t = pari('t')
    S = m * m + n * n
    return {'0': m * m + n * n * t ** 2, '8': n * n + m * m * t ** 2, '4': 2 * S * (t ** 2 + 1),
            'L': 2 * (S * t ** 2 - 4 * m * n * t + S), 'U': 2 * (S * t ** 2 + 4 * m * n * t + S)}


def forms_x(m, n):
    """The iota-invariant products as polynomials in x = t^2."""
    x = pari('x')
    S = m * m + n * n
    return {'0': m * m + n * n * x, '8': n * n + m * m * x, '4': 2 * S * (x + 1),
            'LU': 4 * (S * S * x ** 2 + (2 * S * S - 16 * m * m * n * n) * x + S * S)}


def jac_of(f, var='x'):
    """[a1, a2, a3, a4, a6] of the Jacobian of y^2 = f (f of degree 3 or 4 in var), by PARI's ellfromeqn."""
    y = pari('y')
    g = pari.subst(pari(f), pari(var), pari('x'))
    return pari.ellfromeqn(y ** 2 - g)


def xcurves(m, n):
    """The five curves with the pair of maps (x, 1/x), as quartic/cubic polynomials in x (curve y^2 = poly)."""
    x = pari('x')
    F = forms_x(m, n)
    return {'Ea': F['0'] * F['8'] * F['4'], 'Bp': F['0'] * F['LU'], 'Bm': x * F['0'] * F['LU'],
            'P04': x * F['0'] * F['4'], 'D2': F['0'] * F['4'] * F['LU']}


def minimal(a):
    E = pari.ellinit(a)
    red = pari('(E)->my(v);[ellminimalmodel(E,&v),v]')(E)
    return pari.ellinit(red[0]), red[1]
